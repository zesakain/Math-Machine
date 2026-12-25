# Bab 5.1 B — Jarak kode, koreksi galat, dan representasi keadaan

Kode bukan hanya cara memadatkan informasi. Ia juga dapat memasukkan redundansi (kelebihan struktur terencana) untuk mendeteksi bahwa informasi berubah, memulihkan data di bawah asumsi galat tertentu, atau memastikan sebuah kata bit merepresentasikan keadaan yang benar.

Dalam bab ini kita mempelajari model matematis galat substitusi bit: sejumlah posisi bit dibalik, tetapi panjang kata tidak berubah. Kehilangan bit, penyisipan, galat analog, serangan aktif, dan waktu peralihan fisik membutuhkan model lain.

## RDI05.05 — Jarak Hamming dan batas deteksi galat

### Kumpulan kata kode

Sebuah pesan adalah elemen dalam suatu himpunan M. Pengodean panjang tetap e memetakan setiap pesan ke kata panjang n:

```math
e:M\to\{0,1\}^n.
```

Agar pesan dapat dipulihkan tanpa galat, e harus injektif. Himpunan citranya $C=e(M)$ disebut codebook atau himpunan kata kode sah.

Jika M berukuran $2^k$, maka $|C|=2^k$ dan k≤n. Dalam bahasa kode blok biner, parameter $(n,k)$ menandai panjang kata kode dan jumlah bit informasi, jika pesan memang berupa seluruh string k-bit. Parameter itu tidak sendirinya menjamin bahwa kode linier atau mampu mengoreksi galat.

Sebagai contoh, encode satu bit menjadi 000 bila pesan 0, dan 111 bila pesan 1. Hanya dua dari delapan kata panjang tiga sah. Kata lainnya menjadi redundansi yang memungkinkan pendeteksian dan koreksi.

### Jarak Hamming

Jarak Hamming dinamai dari Richard Hamming. Untuk dua kata dengan panjang sama, jaraknya adalah banyak posisi yang berbeda.

```math
d_H(x,y)=|\{i:x_i\ne y_i\}|.
```

Setara dengan bobot bit dari XOR:

```math
d_H(x,y)=\mathrm{wt}(x\oplus y).
```

Bobot Hamming $\mathrm{wt}(z)$ adalah jumlah bit 1 pada z. Pada contoh x=101100 dan y=111010, XOR=010110, memiliki tiga bit 1. Jadi d_H=3.

Jarak Hamming merupakan metrik pada kata-kata dengan panjang tetap:

- Tidak negatif, dan nol tepat ketika kedua kata sama.
- Simetris karena perbedaan posisi tidak bergantung arah.
- Memenuhi ketaksamaan segitiga $d_H(x,z)\le d_H(x,y)+d_H(y,z)$.

Bukti segitiga: setiap posisi yang berbeda antara x dan z harus berbeda antara x dan y atau antara y dan z (atau keduanya). Maka indikator perbedaan x,z pada setiap posisi tidak melebihi jumlah dua indikator lain. Jumlahkan semua indikator; hasilnya ketaksamaan di atas.

Untuk panjang berbeda, metrik ini tidak didefinisikan tanpa suatu aturan ekstensi. Mengganti simbol, menyisipkan simbol dan menghapus simbol adalah model galat yang berbeda.

### Jarak minimum codebook

Misalkan C mempunyai setidaknya dua kata kode. Jarak minimumnya

```math
d_{\min}(C)=\min_{\substack{u,v\in C\\u\ne v}}d_H(u,v).
```

Untuk codebook $\{000,111\}$, jarak minimum 3. Untuk codebook seluruh kata tiga bit, jarak minimum 1.

Jika C hanya punya satu kata, komunikasi tidak mempunyai ambiguitas pesan di dalam codebook, dan rumus minimum atas pasangan kosong tidak terdefinisi secara biasa. Kita tidak menggunakan rumus d_min pada kasus ini tanpa konvensi terpisah.

Dalam kode biner linier, codebook adalah subruang dari $\mathbb F_2^n$; XOR dari dua kata sah kembali sah. Maka

```math
d_{\min}(C)=\min_{\substack{c\in C\\c\ne0}}\mathrm{wt}(c).
```

Bukti: untuk setiap pasangan berbeda, x XOR y ialah kata kode nonnol dan bobotnya sama jarak keduanya. Sebaliknya setiap kata kode nonnol berjarak bobotnya dari kata nol, yang juga sah. Kedua himpunan nilai jarak minimum sama. Ini hanya berlaku untuk kode linier (atau setiap codebook yang tertutup terhadap XOR dan mengandung nol).

### Galat dan deteksi

Model galat: pengirim mengirim c∈C. Kanal membalik posisi yang ditandai 1 pada vektor galat e, sehingga penerima melihat

```math
r=c\oplus e.
```

Jumlah galat adalah $\mathrm{wt}(e)=d_H(c,r)$. Decoder deteksi memeriksa apakah r∈C.

Jika jumlah galat berada dari 1 sampai d_min−1, r tidak mungkin kata kode sah lain: bila sah, jaraknya dari c kurang dari jarak minimum. Maka sekurang-kurangnya satu status 'kode tidak sah' dapat memicu deteksi.

Conversely, ada dua kata sah pada jarak d_min. Membalik posisi yang membedakan keduanya mengubah c menjadi kata sah lain tepat setelah d_min galat. Penerima yang hanya melihat r tidak bisa mengetahui apakah r dikirim langsung atau hasil kerusakan c. Jadi batas jaminan deteksi melalui keanggotaan adalah d_min−1.

Perhatikan perbedaan antara 'dapat mendeteksi **hingga** t perubahan arbitrer' dan 'terkadang mendeteksi lebih dari t'. Jarak minimum memberi jaminan terburuk; beberapa pola galat di luar batas tetap terdeteksi, sementara beberapa lainnya tidak.

### Koreksi dan bola Hamming

Bola Hamming radius t di sekitar kata c adalah kumpulan semua kata yang berjarak paling banyak t dari c.

Decoder koreksi t galat harus dapat membedakan bola dari tiap codeword: jika sebuah r berada dalam dua bola, ia bisa berasal dari dua pesan berbeda dengan jumlah galat yang masih dibolehkan.

Jika $d_{\min}\ge2t+1$, bola-bola tersebut lepas. Andaikan r berjarak ≤t dari c1 dan c2 berbeda. Ketaksamaan segitiga memberi $d_H(c_1,c_2)\le2t$, kontradiksi.

Jika $d_{\min}\le2t$, ambil dua codeword yang mencapai jarak minimum d. Pada posisi yang sama, biarkan r sama. Pada d posisi yang berbeda, pilih sebagian untuk mengikuti c1 dan sisanya c2, sehingga jarak ke masing-masing paling besar t (misalnya bagi posisi itu sedekat mungkin separuh). Maka terdapat r di kedua bola. Koreksi t arbitrary flips tidak mungkin dijamin.

Jadi syarat perlu dan cukup adalah

```math
d_{\min}\ge2t+1,\qquad
t_{\max}=\left\lfloor\frac{d_{\min}-1}{2}\right\rfloor.
```

K28 p2 menyatakan formula koreksi dengan pecahan $(d_{\min}-1)/2$; jumlah galat harus bilangan bulat, sehingga perlu floor. Pada p5, syarat kode t-error-correcting yang dicantumkan sebagai jarak 2t+1 perlu dibaca sebagai minimal 2t+1, tidak harus tepat sama.

### Batas jumlah codeword

Bola radius t pada kata biner panjang n berisi

```math
B(n,t)=\sum_{i=0}^{t}\binom ni,\qquad 0\le t\le n.
```

Alasannya: kata pada jarak i diperoleh dengan memilih tepat i posisi untuk dibalik, masing-masing pilihan menghasilkan kata berbeda.

Jika C mengoreksi t galat, bola lepas dan seluruhnya berada dalam ruang $2^n$ kata. Maka

```math
|C|\sum_{i=0}^{t}\binom ni\le2^n.
```

Untuk |C|=$2^k$ dan t=1,

```math
2^k(1+n)\le2^n
\quad\Longleftrightarrow\quad
2^{n-k}\ge n+1.
```

Ini batas bola Hamming. Jika semua bola tepat mengisi seluruh ruang, kode disebut perfect untuk radius tersebut. Kesetaraan pada batas jumlah tidak otomatis membuktikan eksistensi kode; kita harus memberikan konstruksi dengan jarak yang benar.

Contoh untuk k=4, candidate n=6 tidak cukup untuk koreksi satu galat karena $2^{6-4}=4<7$. n=7 memungkinkan secara batas karena $2^{7-4}=8=7+1$. Hamming (7,4) akan membuktikan bahwa batas bisa dicapai.

### Deteksi dan koreksi bukan fungsi yang sama

Misalkan codebook {000,111}, r=011. Kata sah terdekat adalah 111 pada jarak satu, sedangkan 000 pada jarak dua.

Jika kita diberi janji maksimal satu galat, decoder benar mengembalikan 111. Jika sebenarnya dua galat terjadi dari pesan 000, hasil r yang sama muncul dan decoder terdekat akan salah mengembalikan 111.

Jadi kemampuan koreksi satu tidak berarti penerima selalu mengenali ketika telah terjadi dua galat. Pilih model:

- Hanya deteksi: r yang bukan kata kode ditolak, tidak mengklaim memperbaiki.
- Koreksi berbatas: ubah ke kata kode yang unik dalam radius yang dijamin.
- Koreksi-dan-deteksi tambahan: perlu redundansi/aturan tambahan yang memungkinkan membedakan pola di luar radius.

Secara umum, untuk koreksi hingga t dan deteksi (menolak) pola galat dengan jumlah antara t+1 dan u, decoder dapat memakai bola radius t jika $d_{\min}\ge t+u+1$. Alasannya: suatu kata diterima yang berjarak ≤u dari codeword asal dan ≤t dari codeword berbeda akan menyebabkan kedua codeword berjarak ≤u+t, dilarang syarat. Jika jarak lebih kecil dari batas, dapat dipilih pola di jalur terpendek yang membuat ambiguitas antara 'perlu memperbaiki' dan 'perlu menolak', selama u≥t. Untuk u=2,t=1, jarak minimum 4 cukup.

Ini menjelaskan mengapa kode berjarak 3 dapat mengoreksi satu **atau** mendeteksi dua jika hanya memeriksa keanggotaan, tetapi tidak sekaligus menjamin pembedaan dua galat ketika menjalankan koreksi satu.

## RDI05.06 — Paritas, pengulangan dan kode koreksi Hamming

### Bit paritas

Paritas (*parity*) berarti ganjil atau genap. Tambahkan satu bit p pada data $m_1,\ldots,m_k$ agar bobot seluruh kata menjadi genap:

```math
p=m_1\oplus\cdots\oplus m_k.
```

Misalnya data 1011 memiliki tiga bit 1, sehingga p=1. Kata lengkap (data lalu p) adalah 10111, bobot 4 genap.

Penerima menghitung XOR seluruh bit. Jika hasil 1, terjadi galat dengan bobot ganjil karena membalik satu bit mengubah paritas.

Jika jumlah bit dibalik genap, paritas tidak berubah. Maka kode paritas genap mempunyai jarak minimum 2 untuk k≥1: tidak ada dua kata sah berjarak 1, tetapi kata nol dan kata dengan tepat satu bit data satu (beserta bit paritas satu) berjarak 2.

Akibatnya kode mendeteksi segala pola satu galat dan sebenarnya setiap pola bobot ganjil. Tetapi dua galat tidak terdeteksi. Paritas tidak memberi informasi posisi galat: dua kesalahan satu bit berbeda menghasilkan indikator yang sama, yaitu 1.

### Kode pengulangan dan mayoritas

Kode pengulangan panjang r untuk satu bit mengirim $0^r$ atau $1^r$. Jarak minumnya r.

Jika r=3, kode mengoreksi satu galat dengan mayoritas: kata diterima memiliki sedikitnya dua bit yang masih benar. Jika r=5, mengoreksi dua galat.

Untuk panjang genap r=4, pada dua galat bisa terjadi ikatan dua nol dan dua satu, sehingga koreksi dua arbitrer tidak mungkin. Batasnya floor((4−1)/2)=1.

Jika kita mengodekan setiap dari k bit informasi secara independen dengan pengulangan tiga kali, panjang total 3k dan jumlah codeword $2^k$. Jarak minimum 3. Kode keseluruhan menjamin koreksi satu galat total; dapat saja mengoreksi banyak galat yang tersebar paling banyak satu per blok. Tidak otomatis mengoreksi dua galat yang terkumpul dalam satu blok.

Laju kode $R=k/n$ mengukur proporsi bit informasi per bit kode. Untuk pengulangan tiga, R=1/3. Kita akan membuat kode yang memiliki laju lebih tinggi untuk koreksi satu galat sambil tetap memakai struktur linier.

### Matriks pengecekan paritas

Gunakan lapangan biner $\mathbb F_2$: jumlah adalah XOR dan perkalian bit adalah AND. Sebuah matriks $H$ dengan r baris dan n kolom menentukan himpunan

```math
C=\{c\in\mathbb F_2^n:Hc=0\}.
```

Kita menggunakan c sebagai vektor kolom dan H berukuran r×n. K28 MIT memakai konvensi vektor baris dan matriks pengecekan n×r (perkalian $cH$). Keduanya setara dengan transposisi, tetapi tidak boleh mencampur dimensi.

Himpunan C adalah kernel H dan merupakan subruang. Jika rank H=r, dimensinya $n-r$, jumlah kata kode $2^{n-r}$. Kita bisa memilih $k=n-r$ bit informasi asal setelah menentukan cara encoding yang injektif.

Jika kanal mengirim c dan menerima $y=c+e$ (penjumlahan dalam lapangan biner), definisikan syndrome

```math
s=Hy=H(c+e)=He.
```

Istilah syndrome dari Yunani *syndromē*, kejadian yang datang bersama. Pada kode ini syndrome adalah vektor indikator pola pelanggaran persamaan paritas.

Jika e hanya membalik satu bit i, e=e_i (vektor basis dengan 1 pada i), sehingga $s=He_i$ persis kolom ke-i matriks H.

Untuk koreksi satu galat, kolom-kolom H harus nonnol dan saling berbeda; jika ada kolom nol, pembalikan posisi itu tidak terdeteksi. Jika dua kolom identik, dua galat satu bit di posisi masing-masing tidak dapat dibedakan.

Jika r bit syndrome tersedia, ada $2^r-1$ syndrome nonnol, jadi jumlah posisi maksimum untuk koreksi satu galat adalah $2^r-1$.

### Konstruksi Hamming (7,4)

Pilih r=3 sehingga tersedia tujuh vektor nonnol tiga bit. Bentuk H dengan kolom ke-i merupakan biner dari i untuk i=1,...,7, ditulis dari nilai bit rendah ke tinggi sebagai baris:

```math
H=\begin{pmatrix}
1&0&1&0&1&0&1\\
0&1&1&0&0&1&1\\
0&0&0&1&1&1&1
\end{pmatrix}.
```

Baris pertama memeriksa posisi 1,3,5,7 (angka dengan bit bernilai 1 pada posisi terendah); kedua posisi 2,3,6,7; ketiga posisi 4,5,6,7.

Konvensi posisi kode dari kiri ke kanan bernomor 1 sampai 7 pada bab ini. Bit syndrome kita tulis sebagai $(s_1,s_2,s_4)$ sesuai baris H. Nilai indeks galat adalah $s_1+2s_2+4s_4$. Jangan membaca tuple tersebut sebagai digit biner berurutan MSB ke LSB tanpa membalik urutan.

Kita gunakan posisi 1,2,4 untuk paritas, posisi 3,5,6,7 untuk data. Misal empat data d1,d2,d3,d4. Kata kode berbentuk

```math
c=(p_1,p_2,d_1,p_4,d_2,d_3,d_4)^{\mathsf T}.
```

Supaya Hc=0, harus

```math
\begin{aligned}
p_1&=d_1\oplus d_2\oplus d_4,\\
p_2&=d_1\oplus d_3\oplus d_4,\\
p_4&=d_2\oplus d_3\oplus d_4.
\end{aligned}
```

Setiap data empat bit bebas menentukan paritas secara unik. Maka tabel kode memiliki 16 kata berbeda. Tiga kolom posisi 1,2,4 membentuk matriks identitas tiga, sehingga rank(H)=3 dan dimensi kernel 7−3=4, sesuai.

Kita dapat menulis matriks generator G berukuran 7×4 untuk konvensi kolom:

```math
G=\begin{pmatrix}
1&1&0&1\\
1&0&1&1\\
1&0&0&0\\
0&1&1&1\\
0&1&0&0\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
```

Dari definisi paritas, HG=0; baris data 3,5,6,7 membentuk identitas, sehingga G injektif. Semua pesan menghasilkan kata sah, dan jumlahnya sama dengan kardinalitas kernel, jadi citra G tepat C.

### Contoh encoding dan decoding

Pesan data $(d_1,d_2,d_3,d_4)=(1,0,1,1)$.

```math
\begin{aligned}
p_1&=1\oplus0\oplus1=0,\\
p_2&=1\oplus1\oplus1=1,\\
p_4&=0\oplus1\oplus1=0.
\end{aligned}
```

Maka kata kode c dalam urutan posisi 1..7 adalah 0110011.

Pemeriksaan:

- Posisi 1,3,5,7: 0 XOR 1 XOR 0 XOR 1 =0.
- Posisi 2,3,6,7: 1 XOR 1 XOR 1 XOR 1 =0.
- Posisi 4,5,6,7: 0 XOR 0 XOR 1 XOR 1 =0.

Andaikan posisi 5 dibalik (0 menjadi 1), kata diterima 0110111.

Syndrome dihitung dari baris H:

```math
s_1=1,\qquad s_2=0,\qquad s_4=1.
```

Indeks $1+2\cdot0+4\cdot1=5$. Balik kembali bit 5. Kata kode diperoleh dan posisi 3,5,6,7 menghasilkan data 1011.

Jika syndrome nol dan model menjamin paling banyak satu galat, kata tidak rusak. Tanpa jaminan itu, syndrome nol hanya berarti kata yang diterima berada di kernel H; beberapa pola galat banyak bit juga punya syndrome nol.

Catatan K28, pp4–5: langkah 'syndrome nol berarti tidak ada galat' memerlukan asumsi satu-galat yang sedang dibahas pada sumber. Kita nyatakan asumsi tersebut setiap kali menggunakannya.

### Bukti jarak minimum Hamming (7,4)

Setiap error vector berbobot satu mempunyai syndrome kolom H nonnol, sehingga bukan codeword nonnol dalam kernel. Setiap vektor berbobot dua menghasilkan XOR dua kolom berbeda; hasil tidak nol, sehingga juga bukan codeword.

Maka jarak minimum sekurang-kurangnya 3, menggunakan karakterisasi jarak minimum kode linier.

Ada vektor berbobot tiga yang sah, yaitu bit satu pada posisi 1,2,3. Kolom 1 XOR kolom 2 = kolom 3; XOR ketiganya nol. Maka jarak minimum tepat 3.

Bola radius satu di sekitar 16 codeword masing-masing mempunyai 8 kata. Karena jarak minimum 3, bola-bola lepas. Total $16\cdot8=128=2^7$. Jadi kode Hamming (7,4) sempurna untuk radius satu. Setiap kata diterima mempunyai tepat satu codeword pada jarak nol atau satu.

Ini juga menerangkan keterbatasan decoder: tidak ada kata di luar semua bola yang dapat langsung ditolak sebagai 'terlalu jauh', sebab seluruh ruang habis terbagi.

### Bentuk umum keluarga Hamming

Untuk r≥2, ambil semua $2^r-1$ kolom biner r-bit nonnol yang berbeda. Setiap vektor satu galat memiliki syndrome unik, sehingga t=1 dapat dikoreksi. Matriks H memiliki kolom basis untuk setiap posisi $2^j$ (j=0,...,r−1), maka rank r.

Parameter:

```math
n=2^r-1,\qquad k=n-r,\qquad
R=\frac{k}{n}=1-\frac{r}{2^r-1}.
```

Kode ini mempunyai d_min=3, karena untuk r≥2 terdapat kolom berbeda u,v dan u XOR v nonnol yang juga menjadi kolom, menghasilkan kata nonnol berbobot 3.

Bola satu galat berukuran n+1=2^r. Banyak codeword $2^{n-r}$, sehingga total volume $2^n$. Kode perfect untuk satu galat. Contoh r=4 memberi $(15,11)$.

Laju mendekati 1 ketika r bertambah, tetapi jaminan galat tetap satu per blok. Kita tidak boleh menyatakan bahwa laju tinggi berarti persentase galat yang dapat dikoreksi tinggi. Koreksi satu dari n menjadi proporsi yang makin kecil, walaupun toleransi satu posisi berapa pun tetap sah.

### Dua galat yang menipu decoder Hamming

Gunakan kata c=0000000 (sah). Balik bit posisi 1 dan 2. Hasil r=1100000, syndrome kolom 1 XOR kolom 2=kolom 3. Decoder satu galat akan membalik posisi 3, memperoleh 1110000 yang sah namun salah.

Bila tujuannya hanya deteksi, syndrome r nonnol dan dua galat terdeteksi. Bila decoder langsung memperbaiki, ia tidak mengetahui bahwa syndrome berasal dari XOR dua kolom alih-alih satu kolom.

Inilah miscorrection (koreksi salah). Perfect radius satu berarti semua kata bertetangga dengan satu codeword, bukan berarti decoder bisa membedakan setiap pola galat arbitrer.

### Extended Hamming: SECDED

Tambahkan satu bit overall parity pada codeword Hamming (7,4) agar seluruh delapan bit berbobot genap. Ini disebut extended Hamming (8,4).

Jarak minimum menjadi 4: kata nonnol dari kode asal minimal berbobot 3. Jika bobot asal ganjil, bit tambahan menambah satu; jika bobot asal genap, bobotnya sudah setidaknya 4. Terdapat kata asal berbobot 3 yang menjadi kata baru berbobot 4. Karena extended code linier, jarak minimum tepat 4.

Singkatan SECDED berarti *single-error correction, double-error detection*, koreksi satu galat, deteksi dua galat tanpa mengoreksi salah, jika model menjamin maksimal dua galat. Gunakan syndrome s dari tujuh posisi asal, dan E yaitu paritas keseluruhan delapan bit:

| Syndrome s | E | Interpretasi dengan asumsi ≤2 flip | Tindakan |
|---|---:|---|---|
| nol | 0 | tidak ada galat | terima |
| nonnol | 1 | satu galat di posisi asal | balik posisi syndrome |
| nol | 1 | satu galat di bit ekstra | balik bit ekstra |
| nonnol | 0 | dua galat | tandai gagal, jangan koreksi |

Mengapa baris terakhir? Dua flip memberi E=0. Jika keduanya pada tujuh posisi asal, XOR dua kolom berbeda nonnol. Jika satu pada posisi asal dan satu pada bit ekstra, syndrome kolom posisi asal nonnol. Maka dua galat selalu menghasilkan syndrome nonnol E=0.

Tiga atau lebih flip berada di luar janji. Contoh tiga flip dapat menghasilkan E=1 dan syndrome yang mengundang koreksi salah. Empat flip yang merupakan beda codeword bisa lolos dengan kedua pemeriksaan nol. Jangan menggunakan tabel untuk klaim koreksi/deteksi tak berbatas.

Konstruksi extended ini merupakan pengayaan yang diturunkan dari hasil d_min dan paritas. K28 menyajikan Hamming satu galat, bukan klaim bahwa semua teknologi ECC memakai tepat format contoh.

## RDI05.07 — Pengodean keadaan binary, one-hot dan keadaan tidak sah

### Keadaan abstrak vs representasinya

Mesin keadaan yang telah dipelajari pada PCO memiliki himpunan keadaan Q serta aturan transisi. Pada tahap representasi, kita memilih fungsi injektif

```math
e:Q\to\{0,1\}^w.
```

Tidak semua pola bit harus memiliki arti keadaan sah. Kata $z$ valid jika $z\in e(Q)$.

Sebuah decoder pada domain valid $\mathrm{dec}:e(Q)\to Q$ memenuhi $\mathrm{dec}(e(q))=q$. Untuk pola di luar e(Q), kita perlu menentukan kebijakan: gagal, keadaan galat, pemulihan ke reset, atau tindakan lain yang benar menurut spesifikasi.

Ini bukan materi baru tentang bagaimana DFA mengenali bahasa; yang baru adalah memilih representasi konkret, menghitung jumlah kode tidak sah, dan membuktikan bahwa operasi bit mewakili transisi abstrak.

### Binary encoding

Jika jumlah keadaan $N\ge1$, kode minimal panjang tetap membutuhkan $w=\lceil\log_2N\rceil$ bit. Bukti batas bawah: terdapat hanya $2^w$ pola bit; injeksi tidak mungkin bila $2^w<N$. Batas tercapai dengan memberi ID 0,...,N−1 dan mengodekannya secara biner.

Untuk N=1, secara matematis w=0 (satu kata kosong); implementasi fisik atau format mungkin memilih setidaknya satu bit. N=0 tidak digunakan sebagai mesin yang memiliki keadaan awal.

Contoh lima keadaan Q={Idle,Load,Process,Wait,Done}, kode 000,001,010,011,100. Tiga pattern 101,110,111 tidak sah.

Dengan kode berurutan ini, predikat valid adalah nilai unsigned kurang dari 5. Tetapi jika pemetaan memakai pattern yang dipilih tidak berurutan (misalnya Gray tertentu), predikat valid harus memeriksa himpunan kode yang sebenarnya. Tidak dapat selalu memakai batas angka N.

### One-hot encoding

One-hot berarti tepat satu bit menyala. Untuk N keadaan, gunakan N bit. Kode keadaan q_i adalah vektor basis: 1 pada posisi i, 0 pada seluruh posisi lain.

Untuk contoh empat keadaan A,B,C,D, satu konvensi ialah A=0001, B=0010, C=0100, D=1000.

Jumlah pola valid N, jumlah pola tidak valid $2^N-N$. Predikat valid ialah $\mathrm{wt}(z)=1$. Dengan identitas penghapusan bit rendah, untuk kata unsigned, valid juga jika $z\ne0$ dan $z\land(z-1)=0$.

Dua kode one-hot berbeda memiliki jarak Hamming tepat 2: bit aktif lama menjadi nol, bit aktif baru menjadi satu. Karena itu setiap flip satu bit menyebabkan zero-hot (semua mati) atau multi-hot (lebih dari satu aktif) sehingga dapat terdeteksi melalui predikat valid.

One-hot tidak dengan sendirinya mengoreksi satu galat. Contoh r=0000 dapat berasal dari semua kode one-hot melalui satu flip, sehingga decoder tidak bisa mengetahui keadaan sebelumnya.

Dua flip bisa mengubah satu kode one-hot sah menjadi kode lain, dengan menghapus satu posisi dan mengaktifkan satu lainnya.

Binary minimal cenderung memakai lebih sedikit bit; one-hot dapat menyederhanakan pembacaan kondisi 'berada pada keadaan tertentu' menjadi membaca satu bit. Kita tidak menyatakan satu lebih cepat dalam seluruh hardware. Sekalipun ukuran tabel, jumlah bit, dan logika abstrak dapat dihitung, biaya implementasi bergantung arsitektur dan teknologi.

### Menentukan transisi sebagai fungsi pada kode

Ambil mesin abstrak empat keadaan dengan input u∈{0,1}. Jika u=0, keadaan tetap. Jika u=1, pindah A→B→C→D→A.

Dengan binary encoding A=00, B=01, C=10, D=11, transisi pada u=1 adalah inkremen modulo 4; pada u=0 tetap. Misalkan bit kode $z_1,z_0$. Formula

```math
z'_0=z_0\oplus u,\qquad
z'_1=z_1\oplus(z_0\land u).
```

Ini half-adder dua posisi dengan carry yang sama. Cek untuk D=11,u=1: bit rendah 1 XOR 1=0, carry z0 AND u=1, bit tinggi 1 XOR 1=0, hasil A.

Untuk one-hot A=0001,B=0010,C=0100,D=1000, transisi u=1 adalah rotasi melingkar kiri satu; u=0 tetap. Untuk semua kode valid, kedua representasi menjalankan transisi abstrak yang sama.

Untuk input yang sah, rotasi mempertahankan bobot satu. Namun pola zero-hot tetap nol, pola multi-hot tetap mempunyai bobot semula. Rotasi saja tidak memperbaiki keadaan tidak sah; perlu pemeriksaan dan kebijakan penanganan.

### Contoh tiga keadaan dan root recovery

Gunakan keadaan A,B,C dengan aturan u=0 tetap, u=1 A→B→C→A. Pilihan binary A=00,B=01,C=10, pola 11 tidak sah. Kita mendefinisikan jika kode 11 muncul, transisi berikutnya menuju A dan memberi indikator fault=1, untuk setiap u.

Berikut tabel spesifikasi representasi lengkap:

| Kode kini | u | Kode berikut | fault saat ini |
|---|---:|---|---:|
| 00 | 0 | 00 | 0 |
| 00 | 1 | 01 | 0 |
| 01 | 0 | 01 | 0 |
| 01 | 1 | 10 | 0 |
| 10 | 0 | 10 | 0 |
| 10 | 1 | 00 | 0 |
| 11 | 0 | 00 | 1 |
| 11 | 1 | 00 | 1 |

Tabel mencakup semua 8 kombinasi kode/input. Indikator fault=$z_1\land z_0$.

Kebijakan recovery ke A berarti mengembalikan **representasi valid**, bukan berarti memulihkan keadaan abstrak yang ada sebelum galat. Bila perangkat sebelumnya di C atau B lalu rusak ke 11, kita tidak dapat menyimpulkan keadaan sebelumnya dari kode 11. Reset mungkin membuang informasi penting. Kebijakan harus disepakati menurut kebutuhan sistem.

Dalam desain yang harus menahan output aman sepanjang keadaan rusak, aturan output perlu mencakup keadaan tidak sah, bukan hanya transisi berikutnya.

K28b (MIT 6.004 S17 Ch6 annotated slides) menunjukkan desain yang memasukkan pemetaan kondisi unused state ke keadaan awal. Kita menjadikan hal itu kebijakan eksplisit dan memberi indikator fault, bukan menyatakan bahwa mengatur reset selalu benar untuk setiap kebutuhan.

### Jangan menganggap semua don’t-care aman

Don’t-care dalam tabel sintesis berarti spesifikasi tidak peduli output untuk baris tertentu. Alat penyederhanaan dapat memilih 0 atau 1 sesuai biaya. Ini berbeda dari baris yang harus menghasilkan fault=1 dan next state A.

Misalkan pola 11 dinyatakan tak peduli sebab tidak reachable dalam model ideal. Ekspresi hasil sintesis bisa memetakan 11 ke 11, atau kode sah yang lain, atau output tak diinginkan; semuanya memenuhi spesifikasi yang memang tidak memberikan syarat pada 11.

Jika kita menuntut pemulihan, baris itu bukan don’t-care. Kita harus menguji hasil yang sesuai kebijakan.

Lebih jauh, 'keadaan tidak sah' berbeda dari 'keadaan sah tetapi tidak terjangkau dari initial state'. Pola yang merepresentasikan q memang sah, meski jalur input dari q0 tidak pernah mencapai q. Pertanyaan legalitas representasi dan pertanyaan reachability adalah dua predikat terpisah.

## RDI05.08 — Invarian representasi dan batas jumlah keadaan

### Properti yang harus dipertahankan

Invarian berasal dari Latin *invarians*, tidak berubah. Dalam model program atau mesin, ini adalah properti yang benar pada keadaan awal dan tetap benar setelah setiap transisi yang diizinkan.

Definisikan V(z) sebagai 'z kode valid'. Misalkan s adalah transisi representasi $F(z,u)$, sedangkan $\delta(q,u)$ transisi abstrak. Untuk implementasi sah, kita menginginkan:

- **Basis:** kode reset $z_0=e(q_0)$ valid.
- **Penutupan:** untuk setiap z valid dan input u sah, $F(z,u)$ valid.
- **Kebenaran representasi:** $F(e(q),u)=e(\delta(q,u))$.

Syarat ketiga lebih kuat dari penutupan; sebuah implementasi yang selalu kembali ke A valid, tetapi mungkin tidak menjalankan mesin abstrak yang dimaksud.

Kita dapat menambahkan output abstraction: jika O(z,u) merupakan fungsi keluaran representasi dan out(q,u) keluaran abstrak, tuntut $O(e(q),u)=\operatorname{out}(q,u)$ selama z valid.

Bukti keseluruhan melalui induksi panjang jejak input: awal cocok; bila kode pada langkah t sama e(q_t), maka kode berikut $F(e(q_t),u_t)=e(\delta(q_t,u_t))=e(q_{t+1})$. Output sama karena kondisi output. Maka semua jejak yang diizinkan cocok dengan model abstrak.

Jika model memperbolehkan galat di dalam representasi antara langkah-langkah, basis/step ideal tidak cukup. Kita harus memperluas relasi transisi untuk memasukkan galat serta membuktikan properti penanganan yang benar. Invarian dalam model ideal tidak otomatis menjamin keadaan fisik tidak rusak.

### Contoh invarian field yang saling terikat

Sebuah kata 4-bit mengodekan dua keadaan sistem: p=bit 0 menunjukkan 'proses aktif', r=bit 1 menunjukkan 'hasil siap'. Bit 2 dan 3 harus nol. Aturan logis $r=1$ hanya jika p=0 (contoh proses selesai sebelum hasil tersedia).

Tentukan valid bila:

- Bit cadangan 2,3 nol.
- $(p\land r)=0$.

Maka kode valid dalam urutan bit 3..0 adalah 0000,0001,0010. Pola 0011 dilarang walaupun setiap field secara terpisah mempunyai nilai biner yang sah.

Operasi mulai proses harus menetapkan p=1 dan r=0 dalam satu transisi abstrak. Operasi selesai proses menetapkan p=0 dan r=1. Operasi membaca hasil berlaku sesuai spesifikasi dan dapat menghapus r. Jika masing-masing perubahan dilakukan tanpa mempertimbangkan invarian pasangan, pattern perantara 0011 atau keadaan yang salah mungkin muncul pada model langkah yang lebih halus.

Kita perlu menyatakan pada tingkat mana keadaan diamati: jika suatu perubahan merupakan satu transisi abstrak atomik, tahap internal tidak menjadi keadaan yang diamati. Implementasi nyata yang dapat diamati antaroperasi memerlukan mekanisme sinkronisasi/tata cara update yang sesuai. Bab ini membuktikan relasi state abstrak saja; tidak memberikan jaminan concurrency produksi tanpa model tambahan.

### Batas jumlah keadaan pada gabungan field

Representasi w bit hanya memiliki $2^w$ pattern. Jika V adalah predikat valid, jumlah keadaan yang benar-benar dapat direpresentasikan $|\{z:V(z)\}|$, tidak lebih dari $2^w$.

Contoh sebelumnya memiliki tiga keadaan valid dari 16 pattern (dua bit cadangan nol, dan satu dari empat kombinasi dua bit lain tidak sah).

Jika dua subsistem punya $N_1$ dan $N_2$ keadaan sah, product state abstrak paling banyak $N_1N_2$, jika semua pasangan boleh dianggap kondisi sistem. Jika ada syarat keterkaitan, sebagian pasangan dapat mustahil atau tidak terjangkau.

Contoh dua field memakai kode minimal bagi mesin 5 dan 3 keadaan (lebar 3 dan 2), gabungan lebar 5. Ada 32 pattern kata tetapi hanya 15 kombinasi valid bila kedua keadaan bebas. Jika gabungan direpresentasikan secara indeks tunggal, 15 kondisi itu dapat disimpan dalam 4 bit, walaupun ekstraksi/transisi bisa lebih rumit.

Ini batas cardinality, bukan teorema bahwa selalu lebih bijak melakukan packing minimal. Pemisahan field memudahkan akses independen dan bisa mempertahankan struktur tertentu; representasi padat mengurangi ruang. Pilih sesuai kebutuhan, kemudian validasi operasi.

### Lebar input tidak menentukan jumlah keadaan

Sebuah mesin dengan w bit state yang membaca m bit input per langkah memiliki paling banyak $2^w$ state pattern. Lebar input menentukan banyak label input yang dapat dipilih, sampai $2^m$, bukan jumlah state.

Untuk tabel transisi naif yang mencakup seluruh pattern state dan input, jumlah baris adalah $2^{w+m}$. Jika keluaran memiliki k bit plus w next-state bit, tabel penuh memakai $2^{w+m}(w+k)$ bit dalam model tabel literal.

Contoh N=5 keadaan, w=3, m=2, k=1. Ada 32 baris kemungkinan, masing-masing empat bit output; tabel 128 bit. Dari 32 baris, 5×4=20 baris berawal dari state sah; sisanya 12 memerlukan kebijakan untuk pattern invalid. One-hot untuk lima keadaan memakai w=5, tabel literal menjadi jauh lebih besar, tetapi one-hot bisa menghasilkan logika langsung yang lebih sederhana daripada tabel literal. Ukuran tabel bukan satu-satunya biaya.

### Reachability, pengujian berhingga dan batas bukti

Jika mesin deterministik diketahui paling banyak N state dan kita tahu seluruh transisi, setiap keadaan yang reachable memiliki lintasan terpendek dari q0 dengan paling banyak N−1 langkah. Bukti: bila lintasan terpendek mengandung keadaan berulang, segmen siklus dapat dihapus sehingga lintasan lebih pendek. Karena itu lintasan terpendek mengunjungi paling banyak N keadaan berbeda.

Kita dapat memeriksa penutupan invarian pada seluruh state reachable menggunakan penelusuran graf sampai tidak ada state baru, atau secara simbolis dengan bukti induksi.

Namun pengujian kotak hitam dengan hanya input/output tidak otomatis mengungkap identitas state internal. K28b Ch6 menyebut bahwa dengan batas K dan reset, mencoba seluruh input K-langkah akan melewati semua state reachable. Fakta tentang kunjungan itu benar, tetapi jika kata 'menemukan perilaku' diartikan bahwa seluruh perilaku masa depan sudah dapat diidentifikasi dari output uji panjang K saja, klaim tersebut terlalu kuat. Kita bedakan cakupan state dari pembuktian kesetaraan perilaku.

Contoh dua mesin unary Moore masing-masing tiga keadaan:

- Mesin A mempunyai siklus tiga keadaan dengan keluaran 0,0,1, lalu berulang.
- Mesin B mulai pada state keluaran 0, lalu menuju siklus dua keadaan berkeluaran 0,1 bergantian.

Dari waktu 0 hingga 3, keduanya memberi 0,0,1,0. Pada waktu 4, A memberi 0 tetapi B memberi 1. Maka pengamatan sampai tiga langkah tidak cukup membuktikan kedua mesin setara, walaupun masing-masing memiliki hanya tiga state.

Untuk **membandingkan dua mesin deterministik lengkap yang diketahui** dengan m dan n keadaan, kita dapat menggunakan graf produk pasangan state. Perbedaan output, jika ada, ditemukan pada suatu pasangan reachable. Setiap pasangan reachable dapat dicapai dengan kata panjang ≤mn−1. Jadi bagi Moore, membandingkan output setelah seluruh kata sepanjang maksimal mn−1 cukup; bagi Mealy, cek juga keluaran transisi berikut untuk setiap input, sehingga panjang maksimal mn cukup. Ini batas cukup, bukan selalu minimal.

Jika dua mesin memiliki keadaan hidden, antarmuka berbeda, atau input selain alfabet yang ditetapkan, hasil di atas tidak dapat langsung diterapkan. Dan bila tidak ada batas state sama sekali, setiap kumpulan tes berhingga mungkin gagal menjangkau perilaku yang baru muncul setelah lebih banyak langkah.

### Menyimpulkan desain representasi

Pemilihan binary minimal mengurangi jumlah bit dan dapat mengurangi ukuran tabel. One-hot menambah jumlah bit tetapi memberi kondisi per-state sederhana serta deteksi semua satu-flip pada pattern ideal yang benar. Gray mengurangi perubahan bit bagi transisi yang urutannya cocok, tetapi tidak otomatis melakukan deteksi. Hamming menyediakan redundansi dengan batas koreksi tertentu, sehingga dapat dipakai untuk melindungi suatu kata data jika model galat sesuai.

Kita membedakan empat tujuan:

1. Kapasitas representasi cukup untuk membedakan keadaan.
2. Predikat legalitas jelas untuk seluruh pattern.
3. Transisi dan output sesuai semantik serta mempertahankan invarian.
4. Bila ada model galat, deteksi/pemulihan memiliki jaminan yang didefinisikan dan diuji terhadap model tersebut.

Tidak ada satu kode yang otomatis memenuhi keempatnya hanya dengan nama 'binary', 'Gray', 'one-hot', atau 'Hamming'.

## Latihan bertingkat

Pada setiap kata bit, gunakan urutan posisi sebagaimana dinyatakan. Untuk Hamming (7,4), posisi 1..7 ditulis dari kiri ke kanan, paritas pada 1,2,4. Syndrome $(s_1,s_2,s_4)$ dipetakan ke indeks $s_1+2s_2+4s_4$.

### Tingkat A — Metrik dan batas

**1.** Hitung jarak Hamming 110010 dan 100111.

**2.** Hitung bobot Hamming 00101101. Apa jaraknya dari 00000000?

**3.** Hitung jarak minimum codebook $\{0000,0011,1100,1111\}$.

**4.** Untuk kode dengan jarak minimum 5, berapa maksimum flip yang dijamin terdeteksi jika hanya menguji keanggotaan? Berapa maksimum flip yang dijamin dikoreksi?

**5.** Untuk jarak minimum 4, apakah koreksi dua galat selalu mungkin? Jelaskan melalui ketaksamaan bola.

**6.** Buktikan ketaksamaan segitiga jarak Hamming dengan memeriksa posisi berbeda.

**7.** Untuk n=5 dan t=1, hitung ukuran bola Hamming. Untuk t=2?

**8.** Apakah kode dengan 16 kata panjang 6 dapat mengoreksi satu galat? Gunakan batas volume.

**9.** Untuk jumlah data k=5, apakah n=8 cukup menurut batas Hamming koreksi satu? Bagaimana n=9? Apakah jawaban 'cukup menurut batas' otomatis membuktikan eksistensi?

**10.** Pada kode linier, mengapa jarak minimum cukup dihitung dari kata kode nonnol terhadap nol? Berikan alasan ketertutupan.

**11.** Codebook {000,111}, penerima 101. Kata mana yang dipilih decoder terdekat? Jika asalnya 000 dan galat dua, apa masalahnya?

### Tingkat B — Paritas, Hamming, dan SECDED

**12.** Tambahkan paritas genap di akhir data 11010. Hitung paritasnya.

**13.** Jika satu bit data pada kata soal 12 berubah, bagaimana hasil XOR keseluruhan? Bagaimana jika tepat dua bit berubah?

**14.** Kode pengulangan lima bit untuk satu data. Berapa t yang dijamin dikoreksi? Berapa laju?

**15.** Pesan 10 diulang tiga kali per bit. Tulis kata kode. Terima 100001, lakukan majority per blok. Apakah hasil pasti benar terhadap pesan asal? Hitung galat aktual.

**16.** Dalam Hamming (7,4), enkode data 1100.

**17.** Pada kata kode soal 16, balik bit posisi 6. Hitung syndrome dan dekode.

**18.** Apakah 1010101 merupakan kata kode Hamming sah? Gunakan persamaan paritas. Bila bukan, dan model maksimal satu galat, posisi mana yang dibalik?

**19.** Tunjukkan vektor dengan bit 1 pada posisi 1,2,3 adalah kata kode sah.

**20.** Tunjukkan matriks H mempunyai rank 3 dan kode berisi 16 kata.

**21.** Untuk r=4, hitung parameter Hamming n,k dan laju.

**22.** Untuk kode Hamming dengan 31 bit, berapa jumlah bit pengecekan r, dan berapa bit informasi?

**23.** Jelaskan mengapa kolom nol dalam H membuat satu galat tidak terdeteksi.

**24.** Jelaskan mengapa dua kolom sama dalam H membuat lokasi satu galat ambigu.

**25.** Dari kata nol, terjadi flip lokasi 2 dan 5 pada Hamming (7,4). Berapa syndrome indeks dan tindakan decoder satu galat? Apakah outputnya benar?

**26.** Dari kode Hamming extended (8,4) nol, balik posisi ekstra saja. Tentukan syndrome asal dan overall parity serta tindakan.

**27.** Pada extended (8,4) nol, balik posisi 3 dan 4. Hitung syndrome dan overall parity, lalu tindakan yang benar.

**28.** Pada extended (8,4) nol, balik tiga posisi 1,2,3. Apa hasil syndrome dan overall parity? Jika memakai aturan SECDED walaupun janji ≤2 dilanggar, apa yang terjadi?

**29.** Buktikan jarak minimum extended Hamming (8,4) tepat 4 tanpa menghafal parameter.

**30.** Berapa total volume bola Hamming radius satu untuk Hamming (15,11)? Apakah perfect?

### Tingkat C — Pengodean state

**31.** Mesin memiliki 9 keadaan abstrak. Berapa minimum bit kode biner tetap dan berapa pattern tidak sah jika semua keadaan dipakai?

**32.** Untuk 9 keadaan one-hot, berapa bit dan pattern tidak sah?

**33.** Kode one-hot lebar 5: klasifikasikan 00100,00000,00011 sebagai valid atau tidak, dan alasan.

**34.** Buktikan bahwa satu flip selalu mengubah kode one-hot sah menjadi kode tidak sah, tetapi tidak memberi koreksi unik.

**35.** Berikan contoh satu flip pada binary encoding empat keadaan yang tidak dapat dideteksi lewat legalitas representasi.

**36.** Misal mesin lima keadaan dikodekan dengan 000,010,011,101,111. Apakah predikat integer <5 benar untuk memvalidasi pattern? Beri kontra-contoh.

**37.** Dalam mesin tiga keadaan A=00,B=01,C=10, u=1 memajukan A→B→C→A, u=0 menahan state. Dari A, jalankan urutan input 1,0,1,1. Tulis jejak kode.

**38.** Gunakan kebijakan kode 11 memulihkan ke A dengan fault=1. Bila mesin membaca input 0 saat code 11, apa kode berikut dan indikator fault? Apakah itu mengoreksi keadaan asal?

**39.** Mesin empat keadaan A=0001,B=0010,C=0100,D=1000 one-hot, u=1 rotasi kiri. Mulai C dan input 1,1,0,1. Tulis jejak.

**40.** Jika format yang sama mendapat pattern 0011 dan terus melakukan rotasi, apakah menjadi valid? Jelaskan secara aljabar.

### Tingkat D — Invarian dan batas state

**41.** Pada model dua field p dan r dari bab, klasifikasikan 0000,0001,0010,0011,0100.

**42.** Sebuah operasi selalu memetakan seluruh state valid menjadi 0000. Apakah itu cukup membuktikan operasi menjalankan mesin abstrak yang dimaksud? Berikan alasan.

**43.** Nyatakan tiga syarat basis, penutupan, dan kecocokan semantik representasi. Buktikan bahwa kecocokan jejak mengikuti induksi.

**44.** Dua subsistem memiliki 6 dan 5 keadaan valid. Berapa batas maksimum kombinasi? Berapa bit jika masing-masing disimpan dalam field minimal, dan berapa bit jika gabungan memakai indeks minimal?

**45.** Mesin dengan 6 keadaan mempunyai 3 bit state dan 2 bit input. Jika output 3 bit dan next state 3 bit, berapa baris tabel naif dan berapa total bit tabel? Berapa baris state/input yang valid?

**46.** Untuk mesin lengkap berhingga maksimal 12 keadaan, berapa panjang lintasan terpendek maksimum yang diperlukan untuk mencapai satu keadaan reachable? Buktikan.

**47.** Bedakan kode state tidak sah dan kode sah yang tidak terjangkau dari initial. Buat contoh mesin dengan satu keadaan sah tetapi tidak reachable.

**48.** Dua Moore machine diketahui mempunyai 3 dan 4 keadaan. Berapa batas cukup panjang kata untuk menemukan perbedaan output jika ada? Jelaskan graf produk.

**49.** Mengapa menguji semua kata input hingga panjang K, bagi suatu mesin tersembunyi dengan maksimal K keadaan, tidak selalu membuktikan kesetaraan perilakunya dengan mesin usulan? Berikan kontra-contoh tiga keadaan.

**50.** Bandingkan binary minimal, one-hot, Gray dan Hamming berdasarkan kapasitas, legalitas dan model galat. Jangan mengasumsikan satu paling cepat.

## Evaluasi bab

Setiap butir 4 poin: 1 konsep/model, 2 langkah/bukti, 1 hasil. Target 32/40 dan minimal 3 poin pada E1, E3, E5, E6, E9.

**E1.** Buktikan syarat koreksi t galat arbitrer $d_{\min}\ge2t+1$ dengan dua arah melalui bola Hamming. Turunkan batas jumlah codeword.

**E2.** Untuk 8 pesan berbeda yang diwakili seluruh string data 3-bit, uji apakah panjang kode 5 memungkinkan koreksi satu galat menurut batas volume. Uji juga panjang 6, dan jelaskan perbedaan syarat perlu vs konstruksi yang benar.

**E3.** Bangun matriks Hamming (7,4) dengan kolom biner 1..7, bukti rank dan jarak minimum tepat 3, lalu jelaskan syndrome satu galat.

**E4.** Enkode data 0110. Balik bit posisi 7, hitung syndrome, koreksi, dan ekstrak pesan. Semua indeks harus sesuai konvensi.

**E5.** Perlihatkan contoh dua galat yang menipu decoder Hamming (7,4). Kemudian perluas ke extended Hamming (8,4), hitung syndrome dan overall parity untuk pola yang sama dan jelaskan tindakan.

**E6.** Buktikan jarak minimum extended Hamming (8,4) adalah 4 dan jelaskan empat baris aturan SECDED di bawah asumsi maksimal dua flip. Berikan satu contoh tiga galat yang tidak boleh dianggap terjamin dikoreksi.

**E7.** Mesin enam keadaan abstrak memakai encoding biner berurutan dan memiliki satu bit input, dua bit output. Hitung lebar minimal, pola invalid, dan ukuran tabel penuh. Ulang untuk one-hot (jumlah baris saja) dan bahas trade-off.

**E8.** Untuk mesin tiga keadaan yang ditetapkan dalam bab, turunkan rumus Boolean next-state dua bit dari tabel dengan pemulihan 11→00. Tentukan output fault. Periksa seluruh jenis input ketika state 11.

**E9.** Buktikan kecocokan representasi dan trace melalui induksi, dan berikan satu kontra-contoh implementasi yang mempertahankan invarian legalitas tetapi gagal semantik.

**E10.** Dua mesin Mealy diketahui lengkap dan deterministik, masing-masing memiliki 5 dan 6 keadaan. Buktikan bahwa kata pembeda bila ada mempunyai panjang paling banyak 30. Bedakan hasil ini dari cakupan state tunggal dengan batas 5 atau 6.

## Pembahasan latihan

### Tingkat A

**1.** XOR 110010 dengan 100111 memberi 010101, bobot 3. Jadi jarak 3.

**2.** Kata memiliki empat bit 1. XOR dengan nol menghasilkan kata itu sendiri, jadi jarak 4.

**3.** Jarak 0000 ke 0011 adalah 2. Codebook linier (tertutup XOR), dan setiap kata nonnol berbobot 2 atau 4, maka jarak minimum 2.

**4.** Deteksi hingga $5-1=4$ flip arbitrer melalui keanggotaan. Koreksi hingga $\lfloor(5-1)/2\rfloor=2$.

**5.** Tidak. Jika ada dua codeword berjarak 4, ambil kata yang mengikuti dua posisi dari codeword pertama dan dua posisi dari kedua pada bagian yang berbeda. Ia berjarak dua dari keduanya; decoder tidak dapat menjamin koreksi dua galat.

**6.** Jika x_i≠z_i, paling tidak salah satu kondisi x_i≠y_i atau y_i≠z_i harus benar; jika keduanya salah, x_i=y_i=z_i, kontradiksi. Jadi indikator kiri paling besar jumlah indikator kanan. Jumlahkan semua indeks untuk memperoleh $d_H(x,z)\le d_H(x,y)+d_H(y,z)$.

**7.** Radius satu: $\binom50+\binom51=1+5=6$. Radius dua menambahkan $\binom52=10$, hasil 16.

**8.** Volume yang dibutuhkan $16(1+6)=112$, lebih dari $2^6=64$. Mustahil.

**9.** Untuk n=8,k=5, perlu $2^{3}=8\ge9$, salah. Untuk n=9,k=5, $2^{4}=16\ge10$, benar. Ini hanya syarat perlu; harus dibuat codebook dengan jarak minimum setidaknya tiga untuk membuktikan keberadaan.

**10.** Kode linier mengandung nol dan tertutup XOR. Untuk dua kata berbeda c1,c2, XOR nonnol berada di C dan bobotnya sama jarak. Sebaliknya setiap kata nonnol memiliki jarak dari nol yang sama dengan bobotnya. Maka menghitung minimum bobot nonnol sudah cukup.

**11.** 101 berjarak 1 dari 111 dan 2 dari 000. Decoder memilih 111. Jika asal 000 dengan flip posisi 1 dan 3, decoder salah. Janji maksimum satu galat telah dilanggar.

### Tingkat B

**12.** Data 11010 mempunyai tiga bit 1; p=1, hasil 110101 dengan empat bit 1.

**13.** XOR seluruh kata awal 0. Satu flip menukar XOR ke 1; dua flip mengembalikannya menjadi 0. Paritas menangkap semua flip berjumlah ganjil, bukan genap.

**14.** Jarak antara 00000 dan 11111 adalah 5, sehingga t_max=2. Laju informasi satu bit per lima bit kode, R=1/5.

**15.** Kode untuk data 10 adalah 111000. Kata diterima 100001: blok 100 mayoritas 0, blok 001 mayoritas 0; decoder menghasilkan 00. Asal 111000 berubah pada posisi 2,3,6, yaitu tiga galat, termasuk dua dalam blok pertama. Batas satu per blok dilanggar; tidak ada jaminan benar.

**16.** Data 1100: $p_1=1\oplus1\oplus0=0$, $p_2=1\oplus0\oplus0=1$, $p_4=1\oplus0\oplus0=1$. Urutan 1..7: 0111100.

**17.** Posisi 6 semula 0, menjadi 1; kata diterima 0111110. Syndrome dari satu flip adalah kolom 6 yaitu $(0,1,1)$ (urutan s1,s2,s4), indeks 0+2+4=6. Balik posisi 6, peroleh 0111100; data posisi 3,5,6,7 =1100.

**18.** 1010101 memiliki bit 1 pada posisi 1,3,5,7. XOR indeks $1\oplus3\oplus5\oplus7=0$ (direpresentasikan sebagai tiga bit). Semua persamaan H terpenuhi, sehingga sah. Dengan asumsi maksimal satu flip, tidak ada bit yang perlu dibalik. Data posisi 3,5,6,7 adalah 1101.

**19.** Kolom 1=(1,0,0), kolom 2=(0,1,0), kolom 3=(1,1,0). XOR ketiga memberi nol, sehingga vektor 1110000 berada di kernel H.

**20.** Kolom 1,2,4 adalah tiga vektor basis, jadi rank≥3 dan hanya ada tiga baris, sehingga rank=3. Teorema rank-nullity memberi dimensi kernel 7−3=4; ruang biner berdimensi empat mempunyai $2^4=16$ vektor.

**21.** r=4 memberi n=$2^4-1=15$, k=15−4=11. R=11/15.

**22.** n=31=$2^5-1$, maka r=5, k=31−5=26.

**23.** Jika kolom i nol, error e_i mempunyai syndrome $He_i=0$, sehingga hasil r juga berada dalam kernel H. Uji legalitas tidak menangkap perubahan itu.

**24.** Bila kolom i dan j sama, syndrome error tunggal e_i identik dengan e_j. Penerima tidak bisa menentukan lokasi mana yang salah dari syndrome. Selain itu $e_i+e_j$ berada dalam kernel dan berbobot dua, menurunkan jarak minimum.

**25.** Syndrome indeks $2\oplus5=7$. Decoder satu galat akan membalik posisi 7, sehingga menghasilkan kata sah dengan bit 1 pada 2,5,7. Karena asal nol, koreksi salah; dua galat bukan bagian janji decoder.

**26.** Tujuh bit asli tetap semua nol, syndrome nol. Paritas keseluruhan E=1 karena bit tambahan menjadi satu. Tabel SECDED dengan asumsi ≤2 mengoreksi bit tambahan, pulih ke nol.

**27.** Syndrome indeks $3\oplus4=7$ nonnol; dua flip memberi overall parity E=0. Tindakan tandai galat dua bit dan jangan mengoreksi.

**28.** Syndrome $1\oplus2\oplus3=0$; overall parity E=1 karena tiga flip. Aturan untuk asumsi ≤2 akan salah menafsirkan sebagai satu galat pada bit tambahan dan membaliknya. Hasil memiliki bit 1 pada 1,2,3,8 dan sah secara extended tetapi salah. Ini contoh kegagalan bila janji dilanggar.

**29.** Setiap kata kode asal nonnol berbobot minimal 3, dan ada satu berbobot 3. Tambahan paritas membuat seluruh bobot genap: bobot 3 menjadi 4, bobot 4 tetap 4, bobot lebih besar tetap ≥4. Maka bobot minimum extended tepat 4. Extended linier karena paritas adalah XOR, sehingga jarak minimum sama bobot nonnol minimum.

**30.** Ada $2^{11}$ codeword dan bola radius satu berukuran 16. Volume $2^{11}\cdot16=2^{15}$. Karena jarak minimum 3, bola lepas; volume sama seluruh ruang, jadi perfect.

### Tingkat C

**31.** $2^3=8<9\le16=2^4$. Minimum 4 bit, pattern tidak sah 16−9=7.

**32.** One-hot memakai 9 bit, total 512 pattern, valid 9, tidak sah 503.

**33.** 00100 valid karena tepat satu bit 1; 00000 tidak sah karena tidak ada bit aktif; 00011 tidak sah karena dua bit aktif.

**34.** Kode sah tepat satu bit aktif. Membalik bit aktif menghasilkan semua nol; membalik bit mati menghasilkan dua bit aktif. Keduanya tidak sah. Tetapi semua nol dapat berasal dari pembalikan bit aktif berbagai kode yang berbeda; koreksi tidak unik secara umum untuk N≥2.

**35.** Empat keadaan memakai seluruh 00,01,10,11. Flip bit dari 00 menjadi 01 menghasilkan kode sah lain; uji legalitas tidak mendeteksi.

**36.** Predikat <5 menerima 100 (4) yang bukan anggota daftar sah; ia menolak 101 (5) dan 111 (7) yang justru sah. Gunakan predikat keanggotaan set kode yang benar.

**37.** Mulai 00(A); u=1 ke 01(B); u=0 tetap 01; u=1 ke 10(C); u=1 ke 00(A). Jejak 00,01,01,10,00.

**38.** Berikutnya 00(A), fault=1. Tindakan ini memulihkan kode sah menurut kebijakan, bukan memperoleh keadaan asal yang hilang. Beberapa kemungkinan asal dapat menghasilkan pattern 11 akibat galat.

**39.** Mulai 0100(C); u=1 →1000(D); u=1 →0001(A); u=0 tetap 0001; u=1 →0010(B). Jejak 0100,1000,0001,0001,0010.

**40.** Tidak. Rotasi permutasi indeks, sehingga bobot Hamming tetap 2. Semua kode one-hot sah berbobot satu. Pattern 0011 dan seluruh rotasinya tetap invalid, kecuali ditangani oleh aturan yang bukan sekadar rotasi.

### Tingkat D

**41.** 0000 valid; 0001 valid dengan p=1,r=0; 0010 valid dengan p=0,r=1; 0011 tidak sah karena p dan r sama-sama 1; 0100 tidak sah karena bit cadangan indeks 2 bernilai 1.

**42.** Tidak. Operasi memelihara legalitas tetapi mungkin merusak semantik. Misalnya keadaan abstrak punya aturan tetap saat u=0. Jika berada pada B yang sah tetapi operasi selalu menuju A, penutupan berlaku namun kecocokan transisi gagal.

**43.** Basis $z_0=e(q_0)$; penutupan $V(z)\implies V(F(z,u))$ untuk input u sah; kecocokan $F(e(q),u)=e(\delta(q,u))$. Basis induksi memberi keadaan awal cocok. Jika pada langkah t, $z_t=e(q_t)$, maka $z_{t+1}=F(e(q_t),u_t)=e(q_{t+1})$. Maka setiap langkah cocok. Tambahkan kondisi kesamaan output untuk menyimpulkan jejak observasi cocok. Kecocokan dengan delta sah juga mengimplikasikan penutupan.

**44.** Kombinasi maksimum 6×5=30. Field minimal butuh 3+3=6 bit. Indeks gabungan perlu $\lceil\log_2 30\rceil=5$ bit. Perbedaan satu bit berasal dari menghilangkan ruang tak terpakai pada setiap field; tidak menjamin decoding lebih sederhana.

**45.** Tabel mencakup $2^{3+2}=32$ baris. Tiap baris enam output bit, total 192 bit. Baris dengan state sah ada $6\cdot2^2=24$; sisanya 8 berasal dari pattern invalid dan memerlukan keputusan spesifikasi.

**46.** Paling banyak 11 langkah, karena lintasan terpendek ke keadaan reachable tidak mempunyai state berulang. Jika berulang, hapus segmen yang mulai dan berakhir pada state sama; determinisme menjamin eksekusi lanjutan mencapai state tujuan yang sama. Maka lintasan lebih pendek, kontradiksi. Maksimal 12 state berbeda berarti maksimal 11 sisi.

**47.** Kode sah e(q) berarti q anggota himpunan state abstrak, tidak harus dapat dicapai. Contoh mesin A,B,C dengan start A dan semua input mempertahankan A; B dan C tetap merupakan state sah dengan transisi diri, tetapi unreachable. Jika encoding 00,01,10, pattern 11 invalid karena tidak mewakili state mana pun.

**48.** Graf produk memiliki paling banyak $3\cdot4=12$ pasangan state. Jika suatu pasangan berbeda output reachable, lintasan terpendek kepadanya memiliki paling banyak 11 transisi. Untuk Moore, output dapat dibaca langsung dari pasangan itu; cukup kata panjang maksimal 11, termasuk kata kosong. Ini batas cukup bukan minimal.

**49.** Mesin A dengan siklus tiga state keluaran 0,0,1 memiliki jejak 0,0,1,0,0,...; mesin B dengan awal 0 lalu siklus dua state 0,1 memberi 0,0,1,0,1,.... Keduanya identik sampai tiga transisi, tetapi berbeda di waktu empat. Cakupan seluruh state tidak sama dengan mengetahui bagaimana tiap jalur lanjutan berperilaku atau mengidentifikasi state dari output. Tes berhingga dengan batas harus dirancang sesuai pertanyaan equivalence.

**50.** Binary minimal memakai $\lceil\log_2N\rceil$ bit; pattern tak sah mungkin tersedia atau tidak, tanpa jaminan deteksi flip. One-hot memakai N bit, legal iff bobot satu, mendeteksi satu flip tapi tidak memperbaikinya unik. Gray mengurutkan kode supaya nilai berurutan berbeda satu bit, tidak menyediakan deteksi bila semua pattern sah. Hamming menambah redundansi dan memberi koreksi satu flip arbitrer per blok (extended dapat mendeteksi dua dengan asumsi), tetapi memerlukan encoding/pemeriksa syndrome. Waktu dan biaya tergantung desain, bukan nama format.

## Pembahasan evaluasi

**E1.** Bila d_min≥2t+1, bola radius t untuk dua codeword berbeda tidak beririsan: jika r berada dalam keduanya, segitiga memberi jarak codeword ≤2t, kontradiksi. Jadi decoder dapat menemukan codeword yang unik untuk semua galat yang diizinkan. Sebaliknya bila jarak minimum d≤2t, pilih pasangan codeword berjarak d, dan buat r yang pada d posisi berbeda memilih sebagian dari masing-masing, sehingga kedua jarak ≤t. Decoder menerima kata sama untuk dua pesan yang mungkin, koreksi terjamin mustahil. Bola berisi $\sum_{i=0}^t\binom ni$ kata. Karena semua bola lepas dan terdapat $2^n$ pattern, $|C|\sum_{i=0}^{t}\binom ni\le2^n$.

**E2.** Untuk k=3,n=5, volume $8(1+5)=48>2^5=32$, mustahil. Untuk n=6, volume $8(1+6)=56\le64$, tidak melanggar batas. Akan tetapi ketaksamaan perlu saja tidak membuktikan codebook d_min≥3 ada. Untuk membuktikan eksistensi, misalnya kita bisa memakai Hamming (7,4) yang dipendekkan satu posisi informasi: pilih subcode dengan satu bit informasi selalu nol dan hapus posisi itu. Delapan kata tersisa panjang enam, dan jarak antar codeword tidak berubah karena posisi yang dihapus sama nol pada semua kata. Dengan demikian contoh konstruksi n=6 memang ada.

**E3.** Kolom-kolom H dalam urutan 1..7 adalah $(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1),(0,1,1),(1,1,1)$, dengan urutan rendah ke tinggi. Kolom 1,2,4 basis sehingga rank=3. Kernel dimensi empat. Tidak ada vektor bobot 1 dalam kernel karena kolom nonnol; tidak ada bobot 2 karena kolom berbeda. Vector 1110000 sah karena kolom 1+2+3=0 (XOR). Jadi d_min=3. Jika y=c+e_i, syndrome Hy=Hc+He_i=kolom i, sehingga indeks i diperoleh dan bit dapat dikoreksi di bawah model ≤1 galat.

**E4.** Pesan $(0,1,1,0)$. Paritas $p_1=0\oplus1\oplus0=1$, $p_2=0\oplus1\oplus0=1$, $p_4=1\oplus1\oplus0=0$. Urutan kode $(p_1,p_2,d_1,p_4,d_2,d_3,d_4)=1100110$. Flip posisi 7 memberi 1100111. Syndrome kolom 7=(1,1,1), indeks 7. Balik lagi posisi 7 mendapatkan kode awal; baca posisi 3,5,6,7, menghasilkan 0110.

**E5.** Dari nol, balik posisi 1 dan 2 sehingga kata diterima 1100000. Syndrome 1 XOR 2 =3. Decoder satu galat membalik posisi 3 menjadi 1110000, codeword sah lain. Salah karena dua galat. Dalam extended, jika bit tambahan semula nol dan tetap nol, syndrome asli masih indeks 3 tetapi overall parity E=0 akibat dua flip. Tabel SECDED menandai error dua bit dan tidak memperbaiki. Redundansi ekstra memberi informasi yang membedakan dua flip dari satu flip di posisi 3.

**E6.** Kode asal linier punya jarak minimum 3 dan codeword berbobot 3. Bit paritas keseluruhan adalah XOR semua bit asal, sehingga bobot extended genap; semua kata nonnol berbobot minimal 4, dan kata asal bobot 3 memperoleh tambahan satu, tepat 4. Jadi jarak min 4. Di bawah ≤2 flip, s=0,E=0 berarti tanpa galat. s≠0,E=1 berarti satu flip di 7 bit asli, indeks s dikoreksi. s=0,E=1 berarti hanya bit tambahan terbalik. s≠0,E=0 berarti dua flip, tandai tidak dapat dikoreksi. Tiga flip posisi 1,2,3 dari nol menghasilkan s=0,E=1; decoder yang menerapkan aturan di luar model akan membalik bit tambahan dan salah. Karena janji ≤2 dilanggar, tidak ada jaminan pemulihan.

**E7.** Enam state membutuhkan 3 bit, pola invalid 8−6=2. Dengan satu input, tabel memiliki $2^{3+1}=16$ baris. Kolom output 2 dan next state 3, jadi 5 bit per baris, tabel 80 bit. One-hot 6 bit state: $2^{6+1}=128$ baris bila memakai tabel literal seluruh pattern. One-hot dapat menyediakan satu bit indikator per state sehingga bentuk gerbang dapat lebih sederhana; biaya tabel naif tidak menentukan kinerja fisik.

**E8.** Baca tabel A=00, B=01, C=10, 11→00. Next bit rendah 1 tepat pada input (z1,z0,u)=(0,0,1) dan (0,1,0). Jadi $z'_0=\neg z_1\land(z_0\oplus u)$. Next bit tinggi 1 tepat pada (0,1,1) dan (1,0,0), sehingga

```math
z'_1=(\neg z_1\land z_0\land u)
\lor(z_1\land\neg z_0\land\neg u).
```

Fault=$z_1\land z_0$. Untuk 11, faktor $\neg z_1$ dan $\neg z_0$ mematikan seluruh suku pada kedua output next-state, sehingga 00 bagi u=0 dan u=1; fault=1. Ini cocok dengan kedua baris invalid.

**E9.** Basis $z_0=e(q_0)$. Untuk semua q dan input u, tuntut $F(e(q),u)=e(\delta(q,u))$. Induksi pada panjang input: jika $z_t=e(q_t)$, definisi transisi memberi $z_{t+1}=F(e(q_t),u_t)=e(\delta(q_t,u_t))=e(q_{t+1})$. Jadi setiap state representasi cocok dan valid. Bila output juga cocok pada tiap pasangan state/input, seluruh trace output cocok. Kontra-contoh implementasi selalu memetakan semua state ke A yang sah; invarian legalitas benar tetapi transisi mesin abstrak B→C tidak dilakukan.

**E10.** Graf produk pasangan state memiliki paling banyak $5\cdot6=30$ pasangan. Jika dua Mealy machine berbeda, ada suatu keadaan pasangan reachable dan input yang membuat output transisi berbeda. Ambil lintasan terpendek menuju pasangan tersebut; lintasan tidak perlu mengulangi pasangan sehingga panjang maksimal 29. Tambahkan input pembeda, memberi kata panjang paling banyak 30. Batas 5−1 atau 6−1 hanya menjamin jangkauan state pada satu mesin, bukan pasangan state dari dua mesin yang membaca input sama. Pemeriksaan graf produk adalah masalah berbeda dari mengunjungi semua state satu mesin.

## Sumber, koreksi dan batas pembuktian

- [K28] MIT 18.200, Spring 2024, [Lecture 21–22, Linear Error-Correcting Codes](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/mit18_200_s24_lec21-22.pdf), bagian aktual LinCodes pp1–5: kode linier, jarak/weight, Hamming biner, generator, parity check, syndrome dan perfect codes. Kita memakai konvensi vektor kolom (sumber vektor baris), sehingga matriks ditransposisikan secara konsisten. Koreksi formula pp2,5: jumlah galat yang dapat dikoreksi harus floor((d−1)/2), syarat t-error correction adalah d≥2t+1, dan syndrome nol hanya mengimplikasikan tidak ada error jika asumsi error yang sesuai dipenuhi. Konstruksi kode linier memerlukan pemetaan pesan injektif, bukan sekadar linear.
- [K28b] MIT 6.004 Spring 2017, [Annotated Slides Ch6, Finite State Machines](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c6/c6s1/), bagian aktual pengodean state, unused state, reset, ukuran tabel state, product state dan reachability. Klaim pengamatan K-step dibatasi: mengunjungi state bukan berarti mengetahui kesetaraan perilaku dari output eksternal selama K langkah saja. Kontra-contoh dan batas product diberikan eksplisit. One-hot serta invarian adalah pengembangan pedagogis berdasarkan aljabar boolean dan cardinality di bab ini; bukan klaim semua implementasi sama. 
- [K6] Lehman–Leighton–Meyer, *Mathematics for Computer Science* 2015, §§5.4,9.2–9.4 sebagai prasyarat state/invarian dan jalur; logika formal dan DFA telah dibahas di PCO. 
- Konstruksi paritas, extended Hamming SECDED, contoh decoder, invarian dan evaluasi orisinal. Tidak mengklaim membaca makalah Hamming asli yang lengkap. Tidak ada klaim keamanan kriptografis atau galat hardware aktual; model terikat pada flip simbol biner dan asumsi state diskret.

**Checklist:** Saya dapat mengukur Hamming distance, membuktikan batas deteksi/koreksi, menghitung paritas dan syndrome, menjelaskan batas SECDED, memilih pengodean state dan aturan invalid, serta membuktikan invarian representasi dan batas kombinasi keadaan.

