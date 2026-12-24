# Bab 4.1 A — Independensi, ruang bagian, basis, dan dimensi

Dalam bab sebelumnya kita telah menghitung solusi sistem dan invers. Sekarang kita akan memahami struktur yang berada di balik perhitungan: bagaimana menentukan arah yang tidak berulang, dan bagaimana sekumpulan arah dapat menjadi sistem koordinat baru.

**Rujukan utama:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, §1.5 halaman cetak 31–38 dan §2.4 halaman 62–69 (PDF 37–44 dan 68–75). Semua halaman serta latihan kedua bagian dibaca. Contoh dan latihan berikut merupakan susunan original. Vektor, span, sistem homogen, dan variabel bebas merujuk pada LA01.

## LA04.01 — Dependensi dan vektor yang dapat dihilangkan

### Pertanyaan tentang arah yang terulang

Misalkan kita memiliki beberapa vektor $v_1,\ldots,v_k\in\mathbb R^n$. Apakah semua vektor itu diperlukan untuk membangun kombinasi linear mereka? Atau adakah satu vektor yang bisa dibuat dari vektor sisanya?

Keluarga vektor disebut **independen linear** apabila persamaan

```math
c_1v_1+\cdots+c_kv_k=0_n
```

hanya mungkin bila $c_1=\cdots=c_k=0$.

Keluarga itu disebut **dependen linear** apabila terdapat koefisien yang tidak semuanya nol dan tetap menghasilkan vektor nol.

Kata *dependen* berasal dari Latin *dependere*, bergantung; *independen* berarti tidak bergantung. Dalam bahasa matematika, yang dinilai ialah keberadaan hubungan linear nontrivial, bukan sekadar kemiripan visual.

Definisi ini berlaku untuk semua vektor dalam ruang yang sama. Jika jumlah komponen berbeda, terlebih dahulu diperlukan aturan pengenalan ruang yang sesuai; tanpa itu, kombinasi linear yang ditanyakan tidak didefinisikan.

### Hubungan antara dependensi dan redundansi

**Teorema.** Suatu keluarga berhingga yang tidak kosong dependen linear jika dan hanya jika paling tidak satu anggotanya dapat ditulis sebagai kombinasi linear dari anggota lain.

Misalkan keluarga tersebut dependen. Maka ada koefisien $c_i$ yang tidak semuanya nol dengan

```math
\sum_{i=1}^k c_iv_i=0.
```

Pilih satu indeks $j$ dengan $c_j\ne0$. Pindahkan suku lainnya ke ruas kanan, lalu bagi dengan $c_j$.

```math
v_j=-\sum_{i\ne j}\frac{c_i}{c_j}v_i.
```

Artinya, $v_j$ dapat dibuat dari anggota lain.

Untuk arah sebaliknya, jika $v_j=\sum_{i\ne j}a_iv_i$, pindahkan $v_j$ ke ruas kanan sehingga

```math
\sum_{i\ne j}a_iv_i-v_j=0.
```

Koefisien $v_j$ adalah $-1$, pasti bukan nol. Maka hubungan tersebut nontrivial dan keluarga dependen.

Istilah **redundan** berarti berlebih dari yang diperlukan. Jika suatu vektor merupakan kombinasi dari vektor lain, menghapusnya tidak mengubah span. Setiap kombinasi yang menggunakan vektor itu dapat disusun ulang dengan mengganti vektor tersebut oleh kombinasinya.

Sebaliknya, jika menghapus satu vektor tidak mengubah span, vektor yang dihapus harus berada dalam span sisanya. Ini adalah alasan tepat mengapa ia redundan.

### Jangan mengatakan setiap anggota redundan

Ambil $u=(1,0)$, $v=(2,0)$ dan $w=(0,1)$.

Hubungan $2u-v=0$ menunjukkan dependensi. Kita boleh menghapus $u$ atau $v$ tanpa kehilangan arah horizontal. Namun $w$ tidak dapat dibuat dari $u,v$, karena semua kombinasi keduanya mempunyai komponen kedua nol.

Jadi keluarga dependen hanya menjamin **ada** anggota redundan, bukan setiap anggota.

Jika sebuah vektor nol terdapat dalam keluarga, keluarga pasti dependen. Berikan koefisien satu kepada vektor nol dan nol kepada anggota lain. Hasilnya tetap nol, tetapi koefisien tidak semuanya nol.

Keluarga satu vektor tak nol independen karena $cv=0$ memaksa $c=0$. Keluarga satu vektor nol dependen. Keluarga kosong independen menurut definisi: tidak ada daftar koefisien nontrivial dalam keluarga kosong.

Konvensi terakhir diperlukan agar teori basis ruang nol konsisten.

## LA04.02 — Uji eliminasi dan tafsir geometris

### Menjadikan hubungan linear sebagai sistem

Susun vektor sebagai kolom matriks

```math
A=[\,v_1\;\cdots\;v_k\,].
```

Keluarga independen tepat ketika $Ax=0$ hanya mempunyai solusi trivial. Karena sistem homogen selalu konsisten, yang perlu dilihat adalah keberadaan variabel bebas.

1. Bentuk matriks kolom dengan $n$ baris dan $k$ kolom.
2. Lakukan eliminasi baris.
3. Jika setiap kolom memiliki pivot, keluarga independen.
4. Jika ada kolom tanpa pivot, keluarga dependen; kita dapat memperoleh hubungan nontrivial dengan menetapkan variabel bebas tak nol.

Matriks augmented dengan kolom nol boleh ditulis, tetapi tidak diperlukan untuk menghitung pivot koefisien.

### Contoh independen

Ambil $v_1=(1,2,0)$, $v_2=(2,5,1)$ dan $v_3=(0,1,2)$.

```math
A=\begin{bmatrix}1&2&0\\2&5&1\\0&1&2\end{bmatrix}.
```

Kurangi baris kedua dengan dua kali baris pertama, lalu kurangi baris ketiga dengan baris kedua baru.

```math
\begin{bmatrix}1&2&0\\0&1&1\\0&0&1\end{bmatrix}.
```

Ada tiga pivot. Sistem homogen hanya memberi nol, jadi ketiga vektor independen.

### Contoh dependen di ruang berdimensi lebih tinggi

Misalkan $u=(1,0,2,-1)$, $v=(0,1,1,3)$, dan $w=(2,-1,3,-5)$.

```math
A=\begin{bmatrix}1&0&2\\0&1&-1\\2&1&3\\-1&3&-5\end{bmatrix}.
```

Eliminasi $R_3\leftarrow R_3-2R_1-R_2$ dan $R_4\leftarrow R_4+R_1-3R_2$ menghasilkan dua baris nol.

Sistem homogen yang tersisa adalah $x_1+2x_3=0$ dan $x_2-x_3=0$. Dengan memilih $x_3=1$, diperoleh $x=(-2,1,1)^T$.

Oleh karena itu $-2u+v+w=0$ atau $w=2u-v$. Tiga vektor di $\mathbb R^4$ dapat dependen walaupun jumlah vektor lebih kecil daripada jumlah komponennya.

### Banyak vektor melebihi ruang koordinat

Jika kita memiliki $k\gt n$ vektor di $\mathbb R^n$, matriks kolom hanya bisa mempunyai paling banyak $n$ pivot karena setiap pivot memerlukan baris berbeda. Sedikitnya satu kolom tidak menjadi pivot, sehingga keluarga dependen.

Ini adalah batas maksimum ukuran keluarga independen, bukan jaminan bahwa sembarang $n$ vektor independen.

### Tafsir geometri

Dua vektor tak nol di $\mathbb R^2$ atau $\mathbb R^3$ dependen tepat ketika keduanya berada pada garis yang sama melalui asal, atau salah satunya kelipatan skalar yang lain.

Jika kedua vektor termasuk nol, kita harus menyatakan hubungan kelipatan dengan hati-hati: salah satu dapat menjadi kelipatan yang lain, tidak harus vektor pertama kelipatan vektor kedua dalam setiap urutan.

Tiga vektor di $\mathbb R^3$ dependen jika dan hanya jika ketiganya termuat dalam suatu bidang melalui asal. Jika ketiganya hanya menjangkau garis atau titik nol, tetap ada suatu bidang melalui asal yang memuatnya.

Sebaliknya, tiga vektor independen di $\mathbb R^3$ tidak mungkin termuat dalam bidang melalui asal. Bidang semacam itu dapat dijangkau dua arah independen; tiga vektor di dalamnya harus mempunyai hubungan linear. Bukti umum tentang ukuran keluarga dalam span akan diberikan pada LA04.07.

## LA04.03 — Subkeluarga, perluasan, dan perubahan kombinasi

### Subkeluarga

Jika sebuah keluarga dependen, setiap keluarga yang memuatnya juga dependen. Gunakan hubungan nontrivial lama dan isi semua koefisien anggota baru dengan nol.

Jika sebuah keluarga independen, setiap subkeluarganya independen. Sebab hubungan nontrivial pada subkeluarga dapat diperpanjang dengan nol menjadi hubungan pada keluarga semula, kontradiksi.

Kebalikan kedua kalimat tidak berlaku secara umum. Subkeluarga independen dapat berada dalam keluarga dependen.

### Menambahkan arah baru

Misalkan $v_1,\ldots,v_k$ independen dan $w$ tidak termasuk span mereka. Kita buktikan $v_1,\ldots,v_k,w$ independen.

Ambil sembarang hubungan

```math
c_1v_1+\cdots+c_kv_k+dw=0.
```

Jika $d\ne0$, kita dapat menyelesaikan hubungan untuk $w$, sehingga $w$ menjadi kombinasi vektor lama. Ini bertentangan dengan asumsi. Karena itu $d=0$.

Dengan $d=0$, hubungan tersisa adalah kombinasi nol dari vektor lama yang independen, sehingga semua $c_i=0$.

Maka hubungan trivial merupakan satu-satunya kemungkinan. Teorema terbukti.

Sebaliknya, jika $w$ berada dalam span lama, keluarga yang diperluas dependen. Hal ini merupakan teorema redundansi dari LA04.01.

### Independen berpasangan belum cukup

Ambil $e_1=(1,0,0)$, $e_2=(0,1,0)$, dan $w=(1,1,0)$.

Setiap pasangan independen karena tidak ada dua vektor yang saling kelipatan. Tetapi $e_1+e_2-w=0$, sehingga seluruh keluarga dependen.

Mengecek semua pasangan tidak menjamin independensi untuk tiga atau lebih anggota.

### Mengubah vektor dengan jumlah dan selisih

Andaikan $u,v$ independen. Ambil hubungan

```math
a(u+v)+b(u-v)=0.
```

Dengan distributivitas,

```math
(a+b)u+(a-b)v=0.
```

Independensi memberi $a+b=0$ dan $a-b=0$. Jumlahkan kedua persamaan: $2a=0$, sehingga $a=0$ dan $b=0$.

Maka $u+v$ dan $u-v$ independen. Secara geometri, keduanya menjangkau arah yang sama seperti pasangan awal karena

```math
u=\frac{(u+v)+(u-v)}2,\qquad
v=\frac{(u+v)-(u-v)}2.
```

Ekspresi tersebut juga membuktikan bahwa keluarga awal dan keluarga baru memiliki span yang sama. Jika pasangan baru dependen, pasangan awal tidak mungkin independen (kontraposisi teorema).

### Jumlah kumulatif

Misalkan $v_1,\ldots,v_k$ independen. Definisikan

```math
w_i=v_1+\cdots+v_i.
```

Jika $\sum_i c_iw_i=0$, koefisien $v_k$ adalah $c_k$. Independensi keluarga $v$ memaksa $c_k=0$.

Koefisien $v_{k-1}$ adalah $c_{k-1}+c_k$, sehingga $c_{k-1}=0$. Lanjutkan mundur sampai $c_1=0$.

Jadi keluarga jumlah kumulatif independen. Ia juga mempunyai span sama, karena $v_1=w_1$ dan $v_i=w_i-w_{i-1}$ untuk $i\ge2$.

Perhatikan bahwa bukti menggunakan struktur koefisien, bukan hanya menghitung jumlah vektor.

### Audit domain pembuktian

Sumber R5a §1.5 memberikan latihan tentang penalaran yang keliru ketika suatu identitas indeks bilangan bulat didiferensiasi terhadap indeks itu. Pelajaran umumnya: aturan yang valid pada satu domain tidak otomatis berlaku pada domain lain.

Contoh original: $m$ merupakan bilangan bulat positif, dan $m^2$ adalah jumlah $m$ suku yang masing-masing bernilai $m$. Kita tidak boleh memperlakukan banyaknya suku sebagai konstan sambil mendiferensiasi terhadap $m$ sebagai variabel real. Identitas itu dinyatakan hanya untuk bilangan bulat positif, sehingga tidak menentukan turunan terhadap variabel real. Bahkan jika kita memilih perpanjangan real $f(x)=x^2$, hasil turunannya $2x$, bukan jumlah $x$ buah suku yang diturunkan satu per satu.

Dalam aljabar linear, kesalahan domain serupa terjadi jika kita menjumlahkan vektor dengan dimensi berbeda, atau menggunakan pembagian dengan koefisien tanpa memastikan koefisiennya bukan nol.

## LA04.04 — Ruang bagian: apa yang tetap berada di dalam?

### Definisi ruang bagian

Kata **ruang bagian** (*subspace*) menggabungkan gagasan ruang dan awalan *sub-* dari Latin, di bawah. Di sini kita mengartikan ruang bagian sebagai himpunan vektor yang tetap menjadi ruang vektor dengan operasi yang diwarisi.

Suatu $H\subseteq\mathbb R^n$ merupakan ruang bagian jika

- $H$ memuat vektor nol.
- Jika $u,v\in H$, maka $u+v\in H$.
- Jika $u\in H$ dan $c\in\mathbb R$, maka $cu\in H$.

Dua syarat terakhir disebut **ketertutupan terhadap operasi**: hasil operasi tidak keluar dari himpunan. Ini bukan ketertutupan topologis, yang kelak didefinisikan melalui limit.

Jika kita mengganti syarat nol dengan syarat himpunan tidak kosong, kedua bentuk definisi ekuivalen. Pilih satu $u$ dari himpunan, dan pilih skalar nol. Ketertutupan skalar memberi $0u=0\in H$.

Himpunan kosong tidak dapat menjadi ruang bagian. Tanpa syarat tidak kosong atau nol, dua syarat ketertutupan dapat benar secara vakum karena tidak ada anggota yang bisa diuji.

### Uji satu langkah

Syarat-syarat tadi ekuivalen dengan: $H$ tidak kosong dan untuk setiap $u,v\in H$ serta $a,b\in\mathbb R$,

```math
au+bv\in H.
```

Arah pertama mengikuti ketertutupan skalar dan penjumlahan. Arah sebaliknya memakai $a=b=1$ untuk penjumlahan, dan $a=c,b=0$ untuk penskalaan. Dengan $a=b=0$, diperoleh vektor nol.

### Contoh ruang bagian

Himpunan $H$ yang terdiri dari semua $(x,y,z)\in\mathbb R^3$ dengan $x-2y+z=0$ adalah ruang bagian.

Nol memenuhi persamaan. Untuk $u=(u_1,u_2,u_3)$ dan $v=(v_1,v_2,v_3)$ dalam $H$,

```math
\begin{aligned}
&(au_1+bv_1)-2(au_2+bv_2)+(au_3+bv_3)\\
&=a(u_1-2u_2+u_3)+b(v_1-2v_2+v_3)=0.
\end{aligned}
```

Jadi setiap kombinasi linear tetap memenuhi persamaan.

Lebih umum, himpunan solusi persamaan linear homogen $Ax=0$ adalah ruang bagian: nol termasuk, dan $A(au+bv)=aAu+bAv=0$.

Ruang $\mathbb R^n$ sendiri dan himpunan $\{0_n\}$ juga merupakan ruang bagian. Jangan menyamakan $\{0_n\}$, yang berisi satu anggota, dengan himpunan kosong.

### Lawan contoh

Himpunan $x+y=3$ di $\mathbb R^2$ tidak memuat nol, sehingga bukan ruang bagian. Ia adalah garis afin, yaitu translasi dari garis homogen. Jika $p$ merupakan salah satu titik dan $H=\{(x,y):x+y=0\}$, maka garis itu adalah $p+H$.

Secara umum, untuk ruang bagian $H$ dan $p\notin H$, himpunan $p+H$ tidak memuat nol. Jika nol termasuk, maka $0=p+h$ untuk $h\in H$, jadi $p=-h\in H$, kontradiksi. Jika $p\in H$, justru $p+H=H$.

Himpunan semua $(x,y)$ dengan $xy=0$ memuat nol dan tertutup terhadap penskalaan. Namun $(1,0)$ dan $(0,1)$ termasuk, sedangkan jumlah $(1,1)$ tidak. Jadi bukan ruang bagian.

Bola padat satuan memuat nol, tetapi skalar dua kali vektor satuan membawa kita keluar. Kerucut dengan hanya faktor tak negatif juga gagal ketika dikalikan skalar negatif.

Grafik $y=x^2$ memuat nol. Titik $(1,1)$ ada di grafik, namun $(2,2)$, dua kali titik itu, bukan anggota grafik. Jadi memuat nol saja belum cukup.

### Garis dan bidang melalui asal

Garis dengan vektor arah tak nol $u$ melalui asal ialah $\{tu:t\in\mathbb R\}$. Kombinasi dari $su$ dan $tu$ masih kelipatan $u$; garis itu ruang bagian.

Bidang melalui asal dengan dua arah independen $u,v$ terdiri dari semua $su+tv$, dengan $s,t$ real. Kombinasi linear dua anggotanya juga berbentuk demikian, sehingga bidang merupakan ruang bagian.

## LA04.05 — Span sebagai ruang bagian terkecil

Untuk keluarga $v_1,\ldots,v_k$, span didefinisikan sebagai semua kombinasi linear keluarga tersebut.

```math
S=\left\{\sum_{i=1}^k c_iv_i:c_i\in\mathbb R\right\}.
```

Ambil nol dengan memilih semua koefisien nol. Jika $x,y\in S$, kita dapat menuliskan $x=\sum_i a_iv_i$ dan $y=\sum_i b_iv_i$.

Untuk setiap skalar $c,d$,

```math
cx+dy=\sum_i(ca_i+db_i)v_i\in S.
```

Maka span adalah ruang bagian.

Kata terkecil di sini berarti terkecil terhadap relasi inklusi, bukan panjang fisik atau banyak anggota.

**Teorema.** $\operatorname{Span}\{v_1,\ldots,v_k\}$ adalah ruang bagian terkecil yang memuat semua vektor tersebut.

Setiap $v_i$ termasuk span karena dapat dipilih koefisien satu pada posisi $i$. Span sendiri ruang bagian sebagaimana dibuktikan.

Sekarang misalkan $H$ adalah sembarang ruang bagian yang memuat semua $v_i$. Ketertutupan terhadap penskalaan memberi setiap $c_iv_i\in H$. Ketertutupan penjumlahan berulang memberi $\sum_i c_iv_i\in H$. Jadi $S\subseteq H$.

Inilah makna terkecil: setiap ruang bagian yang memuat keluarga awal pasti memuat span-nya.

Untuk keluarga kosong, kita mendefinisikan kombinasi kosong sebagai nol; span keluarga kosong adalah $\{0_n\}$. Ini cocok dengan fakta bahwa setiap ruang bagian memuat nol.

### Contoh span dan noncontoh

Ambil $u=(1,0,2)$ dan $v=(0,1,-1)$. Span keduanya adalah

```math
\{(s,t,2s-t):s,t\in\mathbb R\}.
```

Himpunan tersebut sama dengan semua solusi $2x-y-z=0$. Karena setiap $(x,y,z)$ yang memenuhi persamaan memiliki $z=2x-y$, representasi $s=x,t=y$ selalu dapat digunakan.

Jangan menyamakan span dengan himpunan yang hanya berisi vektor pembentuk. Himpunan berhingga $\{u,v\}$ umumnya gagal tertutup terhadap kombinasi linear.

Jangan pula menyamakan span dengan kombinasi yang koefisiennya hanya tak negatif atau berjumlah satu. Batas koefisien tersebut menentukan objek lain, seperti kerucut, kombinasi afin, atau kombinasi konveks. Jika koefisien bebas real, barulah ia span linear.

## LA04.06 — Basis dan koordinat yang unik

### Dua syarat basis

Keluarga $B=(b_1,\ldots,b_p)$ di ruang bagian $H$ disebut basis $H$ apabila

- vektor-vektor $B$ independen linear;
- span $B$ sama dengan $H$.

Kata **basis** berasal dari Yunani *basis*, pijakan atau fondasi. Basis adalah fondasi koordinat: cukup untuk membangun semua vektor ruang, dan tidak mempunyai arah yang berulang.

Kedua syarat harus diperiksa. Sebuah keluarga yang menjangkau ruang tetapi dependen memiliki representasi yang tidak unik. Sebuah keluarga yang independen tetapi tidak menjangkau ruang tidak dapat mewakili semua anggota.

### Keunikan koordinat

Karena $B$ menjangkau $H$, setiap $v\in H$ dapat ditulis $v=\sum_i c_ib_i$.

Jika $v$ juga sama dengan $\sum_i d_ib_i$, kurangkan kedua ekspresi.

```math
0=v-v=\sum_i(c_i-d_i)b_i.
```

Independensi memberi $c_i=d_i$ untuk setiap $i$. Maka representasi unik.

Daftar koefisien tersebut disebut koordinat $v$ terhadap basis $B$,

```math
[v]_B=\begin{bmatrix}c_1\\\vdots\\c_p\end{bmatrix}.
```

Urutan basis penting. Jika kita menukar dua vektor basis, posisi kedua koordinat ikut ditukar. Vektor geometris $v$ tetap sama.

### Contoh koordinat

Ambil basis $B=((2,1),(1,1))$ dari $\mathbb R^2$. Ketika $a(2,1)+b(1,1)=0$, persamaan $2a+b=0$ dan $a+b=0$ memaksa $a=b=0$, jadi independen. Untuk sembarang $(x,y)$, koefisien $a=x-y,b=2y-x$ memenuhi kedua komponen. Jadi span-nya seluruh $\mathbb R^2$.

Untuk $v=(7,4)$, kita mendapat $a=3$ dan $b=1$:

```math
[v]_B=(3,1)^T.
```

Jika basis ditulis terbalik $B'=((1,1),(2,1))$, maka $[v]_{B'}=(1,3)^T$.

Sebaliknya, jika $[w]_B=(-2,5)^T$, maka $w=-2(2,1)+5(1,1)=(1,3)$.

Koordinat basis bukan selalu koordinat standar.

### Basis standar

Di $\mathbb R^n$ terdapat keluarga standar $(e_1,\ldots,e_n)$, masing-masing memiliki satu komponen satu dan komponen lainnya nol.

Setiap $x=(x_1,\ldots,x_n)^T$ sama dengan $\sum_i x_ie_i$. Jika $\sum_i c_ie_i=0$, maka masing-masing komponen $c_i=0$. Jadi keluarga itu basis.

Koordinat terhadap basis standar adalah daftar komponen vektor biasa.

Ruang nol $\{0_n\}$ memiliki basis kosong: span kombinasi kosong adalah nol, dan keluarga kosong independen. Keluarga yang berisi satu vektor nol tidak independen, sehingga bukan basis ruang nol.

### Koordinat dan eliminasi simultan

Ambil $B=((1,0,1),(0,1,1),(1,1,0))$. Susun menjadi matriks kolom.

```math
M=\begin{bmatrix}1&0&1\\0&1&1\\1&1&0\end{bmatrix}.
```

Operasi $R_3\leftarrow R_3-R_1-R_2$ memberi baris ketiga $(0,0,-2)$. Ada tiga pivot. Maka $M$ invertibel; setiap vektor di $\mathbb R^3$ mempunyai tepat satu koordinat, sehingga $B$ basis.

Jika ingin mencari koordinat beberapa vektor sekaligus, susun mereka sebagai ruas kanan berbeda dalam augmented, sebagaimana LA01.11.

Untuk $v=(3,2,1)$ dan $w=(1,4,3)$, eliminasi yang sama memberi ruas kanan ketiga masing-masing $-4$ dan $-2$. Maka koefisien ketiga masing-masing $2$ dan $1$. Substitusi balik memberi

```math
[v]_B=(1,0,2)^T,\qquad [w]_B=(0,3,1)^T.
```

Periksa dengan kombinasi vektor basis asal.

## LA04.07 — Keberadaan basis dan makna dimensi

### Membangun basis tanpa menebak

Apakah setiap ruang bagian $H\subseteq\mathbb R^n$ memiliki basis? Definisi saja belum memastikan keberadaannya.

Mulai dari keluarga kosong. Jika span-nya belum sama dengan $H$, pilih $v_1\in H$ yang belum tercakup. Selanjutnya, bila span dari vektor yang telah dipilih masih belum sama dengan $H$, pilih lagi sebuah $v$ di $H$ di luar span tersebut.

Teorema LA04.03 memastikan bahwa keluarga tetap independen di setiap langkah.

Karena keluarga independen di $\mathbb R^n$ tidak bisa mempunyai lebih daripada $n$ anggota, proses harus berhenti setelah paling banyak $n$ pilihan. Jika pada tahap itu masih ada vektor di luar span, kita dapat menambahkan anggota ke-$n+1$, kontradiksi.

Pada saat berhenti, keluarga independen dan span-nya $H$. Ini membuktikan keberadaan basis, termasuk untuk $H=\{0_n\}$ ketika proses selesai sebelum memilih apa pun.

Prosedur ini merupakan argumen konstruktif keberadaan, bukan algoritma numerik efisien jika $H$ hanya diberikan secara abstrak. Jika ruang diberikan oleh daftar pembentuk atau persamaan, metode eliminasi dapat digunakan untuk menemukan basis.

### Lemma pembanding ukuran

Andaikan $H$ dijangkau oleh $q$ vektor $u_1,\ldots,u_q$, tanpa perlu mengasumsikan independensi. Kita buktikan bahwa setiap keluarga $r$ vektor di $H$ dengan $r\gt q$ dependen.

Tuliskan $v_j=\sum_{i=1}^q a_{ij}u_i$, karena setiap $v_j$ berada dalam span keluarga pembentuk. Ambil matriks koefisien $A=(a_{ij})$ berukuran $q\times r$.

Karena $r\gt q$, sistem homogen $Ax=0$ memiliki solusi tak nol $x=(x_1,\ldots,x_r)^T$. Dengan demikian,

```math
\begin{aligned}
\sum_{j=1}^r x_jv_j
&=\sum_{j=1}^r x_j\sum_{i=1}^q a_{ij}u_i\\
&=\sum_{i=1}^q\left(\sum_{j=1}^r a_{ij}x_j\right)u_i\\
&=0.
\end{aligned}
```

Koefisien $x_j$ tidak semuanya nol, jadi keluarga $v_j$ dependen.

Untuk $q=0$, ruang yang dijangkau adalah $\{0_n\}$; setiap keluarga tidak kosong di dalamnya berisi nol dan dependen. Jadi kasus kosong juga tercakup tanpa memerlukan matriks dengan nol baris.

### Dimensi tidak bergantung pilihan basis

Kata **dimensi** berasal dari Latin *dimensio*, pengukuran. Definisi kita adalah banyak vektor dalam suatu basis.

Mengapa ini merupakan definisi yang baik? Misalkan $B$ dan $C$ dua basis dari $H$, masing-masing mempunyai $p$ dan $q$ anggota.

Jika $p\gt q$, keluarga $B$ independen di ruang yang dijangkau oleh $q$ vektor dari $C$. Lemma pembanding menyatakan $B$ dependen, kontradiksi. Dengan bertukar peran, $q\gt p$ juga mustahil.

Jadi $p=q$. Banyak anggota basis tidak berubah ketika kita mengganti basis. Kita menulis $\dim H=p$.

Basis standar memperlihatkan $\dim\mathbb R^n=n$. Basis kosong memperlihatkan $\dim\{0_n\}=0$.

### Konsekuensi praktis

Jika $\dim H=p$, keluarga independen di $H$ tidak boleh memiliki lebih dari $p$ anggota. Sebaliknya, keluarga yang menjangkau $H$ harus memiliki paling sedikit $p$ anggota, karena basis $H$ independen.

Jika suatu keluarga di $H$ memiliki tepat $p$ anggota dan independen, keluarga itu adalah basis. Jika belum menjangkau $H$, kita dapat menambahkan satu vektor di luar span untuk membentuk keluarga independen dengan $p+1$ anggota, kontradiksi.

Jika suatu keluarga dengan tepat $p$ anggota menjangkau $H$, ia juga basis. Jika dependen, satu anggota redundan dapat dihapus tanpa mengubah span. Hasilnya keluarga pembentuk dengan $p-1$ anggota, yang mustahil.

Terakhir, jika $W\subseteq H$ adalah ruang bagian, basis $W$ merupakan keluarga independen di $H$. Maka $\dim W\le\dim H$. Jika dimensinya sama, basis $W$ mempunyai ukuran maksimal di $H$, sehingga juga basis $H$ dan $W=H$.

### Contoh basis ruang bagian

Misalkan $H=\operatorname{Span}\{u,v,w\}$ dengan $u=(1,2,0,1)$, $v=(0,1,2,-1)$ dan $w=(2,3,-2,3)$.

Perhatikan $w=2u-v$, sehingga $H=\operatorname{Span}\{u,v\}$. Pasangan $u,v$ independen: komponen pertama memaksa koefisien $u$ nol, lalu komponen kedua memaksa koefisien $v$ nol.

Jadi $(u,v)$ basis $H$ dan $\dim H=2$, walaupun $H$ berada dalam $\mathbb R^4$. Koordinat $w$ terhadap basis ini adalah $(2,-1)^T$.

**Catatan sumber:** R5a p32 menggunakan contoh hubungan satu anggota dengan anggota lain; untuk keluarga dependen, anggota yang dapat diisolasi harus memiliki koefisien nonnol, dan tidak semua anggota wajib redundan. Definisi ruang bagian p63 memerlukan syarat tidak kosong agar argumen menggunakan skalar nol sah. Pembuktian keberadaan basis sebelum definisi dimensi melengkapi argumen p64. Teori ruang koordinat dan basis ini hanya untuk ruang bagian berdimensi hingga dalam lingkup sekarang.

## Latihan bertingkat

### A — Dependensi dan uji pivot

1. Apakah keluarga satu vektor $(0,0)$ independen?
2. Apakah keluarga satu vektor $(2,-1,0)$ independen?
3. Uji $(3,-2,1)$ dan $(-6,4,-2)$.
4. Uji $(1,2,-1)$ dan $(3,6,-2)$.
5. Uji $(1,0),(0,1),(2,3)$ tanpa eliminasi.
6. Uji tiga vektor $(1,2,3,0,1),(0,1,0,2,1),(0,0,0,0,0)$.
7. Apakah pertanyaan independensi untuk $(1,2,3)$ dan $(4,5)$ terdefinisi sebagai tertulis?
8. Uji $(1,2,0),(2,3,0),(1,0,1)$ melalui pivot.
9. Uji $(1,0,1,2),(0,2,1,-1),(2,-2,1,5)$ dan cari hubungan.
10. Apakah lima vektor di $\mathbb R^4$ dapat independen?
11. Apakah tiga vektor di $\mathbb R^3$ selalu independen?
12. Uji empat vektor $(1,0,0,0),(2,3,0,0),(1,2,4,0),(0,1,2,-1)$.
13. Uji empat vektor $(1,0,0,0),(0,1,0,0),(0,0,1,0),(2,3,4,0)$.
14. Berikan keluarga dependen dengan anggota yang tidak redundan.

### B — Pembuktian dan perluasan

15. Jika $u,v$ independen, buktikan bahwa $2u+v$ dan $u$ independen.
16. Jika $u+v,u-v$ dependen, buktikan $u,v$ dependen melalui kontraposisi.
17. Jika $u,v,w$ independen, buktikan $u,u+v,u+v+w$ independen.
18. Berikan contoh tiga vektor yang setiap pasangan independen tetapi ketiganya dependen.
19. Buktikan bahwa menambah anggota baru pada keluarga dependen tidak dapat membuat keluarga independen.
20. Buktikan bahwa menghapus anggota dari keluarga independen tetap menghasilkan keluarga independen.
21. Jika $B$ independen dan $w\in\operatorname{Span}(B)$, apakah $B$ dapat diperluas menjadi keluarga independen dengan menambah $w$?
22. Jika $u=(1,1,0), v=(0,1,1)$, tunjukkan bahwa $w=(0,0,1)$ berada di luar span lalu simpulkan independensi keluarga.
23. Jika identitas berlaku untuk setiap bilangan bulat $n$, apakah hasil diferensiasi terhadap $n$ sebagai variabel real otomatis sah? Jelaskan.

### C — Uji ruang bagian

24. Apakah $\{(x,y,z):x+y+z=2\}$ ruang bagian?
25. Apakah $\{(x,y,z):x^2+y^2+z^2\le4\}$ ruang bagian?
26. Apakah $\{(x_1,\ldots,x_5):x_2-3x_5=0\}$ ruang bagian?
27. Apakah $\{(x_1,\ldots,x_4):x_3=0\}$ ruang bagian?
28. Apakah $\{(x,y):xy=2\}$ ruang bagian?
29. Apakah $\{(x,y):xy=0\}$ ruang bagian? Tunjukkan uji yang gagal.
30. Apakah $\{(x,y,z):x=3y=-z\}$ ruang bagian?
31. Apakah $\{(t,t^2,0):t\in\mathbb R\}$ ruang bagian? Apakah memuat nol?
32. Buktikan bahwa setiap garis melalui asal dalam $\mathbb R^2$ adalah ruang bagian.
33. Buktikan bahwa setiap bidang melalui asal dalam $\mathbb R^3$ adalah ruang bagian.
34. Apakah $\{(x,y):x\ge0\}$ ruang bagian?
35. Apakah himpunan kosong memenuhi definisi ruang bagian?
36. Jelaskan perbedaan span $\{u,v\}$ dan himpunan $\{u,v\}$.

### D — Basis, koordinat, dan dimensi

37. Buktikan bahwa $(1,2),(2,1)$ merupakan basis $\mathbb R^2$.
38. Untuk basis latihan 37, tentukan koordinat $(5,4)$ dan $(1,0)$.
39. Jika $[w]_B=(3,-2)^T$ pada basis latihan 37, tentukan $w$.
40. Tentukan koordinat $(4,-3,1)$ dalam basis standar $\mathbb R^3$.
41. Apakah $(1,0),(0,1),(1,1)$ basis $\mathbb R^2$? Apakah ia menjangkau ruang?
42. Apakah $(1,0)$ saja merupakan basis $\mathbb R^2$? Apakah ia independen?
43. Tentukan basis dan dimensi dari span $(1,2,1),(0,1,3),(2,3,-1)$, serta koordinat vektor ketiga terhadap basis tersebut.
44. Ambil basis $((1,0,1),(0,1,0),(1,1,0))$. Verifikasi basis dan cari koordinat $(3,2,1)$ dan $(2,4,0)$ secara simultan.
45. Apa basis dan dimensi $\{0_5\}$?
46. Jika $\dim H=4$, bisakah lima vektor di $H$ independen?
47. Jika $\dim H=3$, bisa dua vektor menjangkau $H$?
48. Jika $\dim H=2$, jelaskan mengapa dua vektor independen di $H$ membentuk basis.
49. Buktikan jika $W\subseteq H$ dan $\dim W=\dim H$, maka $W=H$.
50. Jika ruang bagian dibangkitkan oleh empat vektor dependen, buktikan dimensinya tidak melebihi tiga.

## Evaluasi mandiri

E1. Tentukan apakah $(0,0),(1,2)$ dependen dan apakah kedua anggotanya redundan.

E2. Uji $(1,0,1),(2,1,0),(3,1,1)$ serta berikan hubungan nontrivial.

E3. Buktikan bahwa keluarga independen dapat diperluas dengan vektor di luar span tanpa kehilangan independensi.

E4. Jelaskan mengapa $x+y=0$ mendefinisikan ruang bagian, sedangkan $x+y=5$ tidak.

E5. Tunjukkan bahwa $\operatorname{Span}\{(1,2,0),(0,1,1)\}$ merupakan ruang bagian terkecil yang memuat kedua vektor tersebut.

E6. Buktikan keunikan representasi suatu vektor terhadap basis berurutan.

E7. Ambil $B=((2,0,1),(0,1,-1),(1,0,0))$. Verifikasi basis dan cari koordinat $(4,3,2)$.

E8. Untuk $H=\{(x,y,z):z=2x+y\}$, tentukan basis dan dimensi.

E9. Buktikan mengapa setiap ruang bagian dari $\mathbb R^n$ memiliki basis dengan jumlah anggota paling banyak $n$.

E10. Bila $q$ vektor menjangkau $H$, mengapa $q+1$ vektor di $H$ selalu dependen? Gunakan sistem homogen, lalu simpulkan semua basis berukuran sama.

## Pembahasan latihan

### A

1. Dependen karena $1\cdot0=0$ merupakan kombinasi nontrivial.
2. Independen karena vektor bukan nol, sehingga pengali yang menghasilkan nol harus nol.
3. Dependen; vektor kedua $-2$ kali pertama.
4. Independen. Dua komponen pertama menuntut faktor tiga, tetapi komponen ketiga seharusnya $-3$, bukan $-2$.
5. Dependen; $2(1,0)+3(0,1)-(2,3)=0$.
6. Dependen karena anggota ketiga nol.
7. Tidak, karena keduanya berada di ruang koordinat berbeda.
8. Matriks kolom $\begin{bmatrix}1&2&1\\2&3&0\\0&0&1\end{bmatrix}$. Operasi $R_2-2R_1$ memberi baris kedua $(0,-1,-2)$, sehingga tiga pivot, independen.
9. Vektor ketiga adalah dua kali pertama dikurangi kedua. Hubungan $2u-v-w=0$ membuktikan dependensi.
10. Tidak; paling banyak empat pivot.
11. Tidak. Misalnya dua vektor dapat sama atau salah satu nol.
12. Matriks kolom sudah segitiga atas dengan diagonal $1,3,4,-1$, semuanya tidak nol. Ada empat pivot, independen.
13. Dependen; vektor terakhir $2e_1+3e_2+4e_3$.
14. $(1,0),(2,0),(0,1)$ dependen tetapi vektor terakhir tidak dapat dibuat dari dua vektor lain.

### B

15. Jika $a(2u+v)+bu=0$, maka $(2a+b)u+av=0$. Independensi memberi $a=0$, lalu $b=0$.
16. Jika $u,v$ independen, materi membuktikan $u+v,u-v$ independen. Kontraposisinya memberi klaim.
17. Jika $au+b(u+v)+c(u+v+w)=0$, koefisien berturut-turut $a+b+c,b+c,c$. Independensi memaksa $c=0,b=0,a=0$.
18. $(1,0),(0,1),(1,1)$. Setiap pasangan nonkollinear, namun salah satu jumlah dua lainnya.
19. Hubungan nontrivial lama tetap berlaku setelah menambahkan koefisien nol untuk semua anggota baru.
20. Jika subkeluarga memiliki hubungan nontrivial, perluas dengan koefisien nol pada anggota yang dihapus. Ini bertentangan dengan independensi keluarga awal.
21. Tidak. $w$ bergantung pada anggota lama, sehingga keluarga baru dependen.
22. Jika $w=au+bv$, komponen pertama memaksa $a=0$ dan komponen kedua $b=0$. Komponen ketiga kemudian nol, bukan satu. Jadi $w$ di luar span. Pasangan $u,v$ independen, maka keluarga diperluas independen.
23. Tidak. Identitas pada domain diskret tidak dengan sendirinya menentukan turunan terhadap variabel real; perpanjangan real dan syarat diferensiabilitas harus ditetapkan.

### C

24. Tidak, vektor nol tidak memenuhi ruas kanan dua.
25. Tidak, misalnya $(2,0,0)$ termasuk, tetapi dua kali vektor tersebut berada di luar.
26. Ya. Nol memenuhi persamaan homogen. Kombinasi linear dua solusi memberi ruas kiri kombinasi dua nol.
27. Ya. Komponen ketiga tetap nol dalam kombinasi linear.
28. Tidak, nol tidak termasuk.
29. Tidak. $(1,0)$ dan $(0,1)$ termasuk, tetapi jumlah $(1,1)$ tidak memenuhi.
30. Ya. Dengan $y=t$, bentuknya $(3t,t,-3t)$, yakni span satu vektor.
31. Memuat nol karena $t=0$. Bukan ruang bagian: $(1,1,0)$ termasuk, tetapi $(2,2,0)$ tidak.
32. Setiap garis melalui asal memiliki bentuk $tu$ dengan $u$ tak nol. Nol diperoleh saat $t=0$; kombinasi dua kelipatan $u$ masih kelipatan $u$.
33. Bidang tersebut dibangkitkan dua arah bebas $u,v$; bentuknya $su+tv$. Kombinasi linear dua anggota masih berbentuk demikian, dan nol ada.
34. Tidak, skalar $-1$ membawa $(1,0)$ keluar.
35. Tidak, karena tidak memuat nol. Syarat ketertutupan saja yang gagal menyingkirkan himpunan kosong secara vakum.
36. Span berisi semua kombinasi linear, sedangkan $\{u,v\}$ hanya berisi vektor yang dituliskan.

### D

37. Matriks $\begin{bmatrix}1&2\\2&1\end{bmatrix}$ mereduksi menjadi $\begin{bmatrix}1&2\\0&-3\end{bmatrix}$. Dua pivot memberi independensi dan invertibilitas; keluaran mencakup semua $\mathbb R^2$.
38. Untuk $(x,y)$, persamaan $a+2b=x,\ 2a+b=y$ memberi $a=(2y-x)/3,\ b=(2x-y)/3$. Maka koordinat $(5,4)$ adalah $(1,2)^T$, dan koordinat $(1,0)$ adalah $(-1/3,2/3)^T$.
39. $3(1,2)-2(2,1)=(-1,4)$.
40. $(4,-3,1)^T$.
41. Bukan basis karena dependen, meskipun dua anggota pertama menjangkau seluruh ruang.
42. Bukan basis karena hanya menjangkau garis horizontal. Ia independen.
43. Vektor ketiga sama dengan dua kali pertama dikurangi kedua. Kedua vektor pertama independen karena komponen pertama memaksa koefisien pertama nol, lalu komponen kedua memaksa koefisien kedua nol. Basis dua vektor pertama, dimensi dua, koordinat vektor ketiga $(2,-1)^T$.
44. Matriks kolom $\begin{bmatrix}1&0&1\\0&1&1\\1&0&0\end{bmatrix}$. Operasi $R_3-R_1$ memberi pivot ketiga $-1$; seluruh kolom pivot, jadi basis. Untuk ruas kanan $(3,2,1)$ dan $(2,4,0)$, baris ketiga baru memberi $-2,-2$. Koefisien ketiga pada keduanya adalah dua, sehingga hasil koordinat $(1,0,2)^T$ dan $(0,2,2)^T$.
45. Basis kosong, dimensi nol.
46. Tidak, melebihi ukuran basis.
47. Tidak. Jika dua vektor menjangkau $H$, lemma pembanding akan membuat setiap tiga vektor di dalam $H$ dependen, padahal basis memiliki tiga anggota independen.
48. Jika belum menjangkau, ambil satu vektor di luar span. Keluarga tiga vektor independen di ruang berdimensi dua mustahil.
49. Basis $W$ independen di $H$ dan mempunyai jumlah anggota sama dengan dimensi $H$, sehingga ia juga basis $H$. Span keduanya sama.
50. Hapus anggota redundan; tiga anggota tersisa masih menjangkau ruang. Lemma pembanding memberi dimensi paling besar tiga.

## Pembahasan evaluasi

E1. Dependen, sebab vektor nol merupakan anggota. Vektor nol dapat dihapus tanpa mengubah span. Tetapi $(1,2)$ tidak bisa dihapus tanpa kehilangan garis yang dibangkitkannya.

E2. Vektor ketiga sama dengan jumlah dua pertama. Hubungan dengan koefisien $(1,1,-1)$ menghasilkan nol.

E3. Untuk hubungan $\sum_i c_iv_i+dw=0$, jika $d\ne0$, kita dapat menuliskan $w$ sebagai kombinasi linear keluarga awal, kontradiksi. Jadi $d=0$, dan independensi awal memaksa semua $c_i=0$.

E4. Himpunan homogen memuat nol dan ruas kiri dari kombinasi linear tetap merupakan kombinasi ruas kiri nol. Himpunan kedua tidak memuat nol.

E5. Span memuat nol dan tertutup terhadap kombinasi linear, sebagaimana diperoleh dari distribusi koefisien. Setiap ruang bagian yang memuat kedua vektor harus memuat semua kombinasi linearnya, sehingga memuat span tersebut.

E6. Basis menjamin keberadaan melalui sifat menjangkau. Jika dua daftar koefisien menghasilkan vektor sama, selisihnya memberi hubungan nol. Independensi memaksa setiap selisih koefisien nol; daftar sama.

E7. Dalam persamaan $a(2,0,1)+b(0,1,-1)+c(1,0,0)=(x,y,z)$, persamaan kedua memberi $b=y$, ketiga memberi $a=z+y$, dan pertama memberi $c=x-2(z+y)$. Solusi unik tersedia untuk setiap ruas kanan, sehingga basis. Untuk $(4,3,2)$, koordinat $(5,3,-6)^T$. Verifikasi $5(2,0,1)+3(0,1,-1)-6(1,0,0)=(4,3,2)$.

E8. $H=\{x(1,0,2)+y(0,1,1):x,y\in\mathbb R\}$. Kedua vektor menjangkau $H$ dan independen dari komponen pertama serta kedua. Basis berisi kedua vektor, dimensi dua.

E9. Mulai keluarga kosong. Selama belum menjangkau ruang, pilih vektor di luar span. Setiap pilihan mempertahankan independensi. Lebih dari $n$ anggota independen di $\mathbb R^n$ tidak mungkin, maka proses harus berhenti dengan keluarga yang menjangkau $H$. Itu basis; untuk ruang nol proses langsung selesai.

E10. Nyatakan setiap $v_j$, $j=1,\ldots,q+1$, sebagai kombinasi dari $q$ vektor pembentuk. Matriks koefisien mempunyai $q$ baris dan $q+1$ kolom. Ada solusi homogen tak nol; memakai koefisien itu pada $v_j$ memberi kombinasi nol nontrivial. Jika dua basis memiliki ukuran berbeda, basis yang lebih besar independen tetapi dijangkau oleh basis yang lebih kecil, kontradiksi.

## Cek penguasaan

Anda seharusnya dapat membedakan satu vektor redundan dari suatu keluarga dependen, membuktikan syarat ruang bagian dengan kombinasi linear, dan menemukan basis tanpa hanya memilih banyaknya vektor.

Jika masih bingung tentang keberadaan basis dan makna dimensi, ulangi E9–E10: di situlah definisi dimensi memperoleh dasar pembuktian, bukan sekadar intuisi ruang fisik.
