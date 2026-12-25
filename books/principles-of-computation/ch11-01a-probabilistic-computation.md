# Bab 11.1 A — Komputasi yang menggunakan pilihan dan peluang

Sebelumnya kita mempelajari mesin deterministik dan nondeterministik. Sekarang kita membedakan pilihan logis, pilihan acak, dan pelaksanaan beberapa pekerjaan secara bersamaan.

Sebuah algoritme probabilistik boleh menghasilkan keputusan berbeda pada masukan yang sama karena bit acaknya berbeda. Namun, kita tetap harus mampu membuktikan sesuatu tentang keputusan itu: peluang salah, biaya, atau keduanya.

## PCO11.01 — Cabang nondeterministik, acak dan paralel

### Tiga model, tiga pertanyaan

Bayangkan ada empat sertifikat calon, bernomor 00, 01, 10, dan 11. Pemeriksa hanya menerima 10.

Dalam nondeterminisme, pertanyaan penerimaan adalah apakah terdapat cabang menerima. Karena calon 10 ada, mesin nondeterministik menerima. Tidak ada distribusi probabilitas yang diberikan.

Dalam komputasi acak, ambil dua bit acak independen yang adil. Peluang tepat memilih 10 adalah $1/4$. Jika algoritme menerima hanya ketika sertifikat terpilih benar, peluang menerimanya $1/4$.

Dalam komputasi paralel, empat pekerja dapat memeriksa keempat calon dan menggabungkan hasil dengan OR. Jika masing-masing pemeriksaan memerlukan biaya $t$, kerja total empat pemeriksaan adalah $4t$ ditambah kerja penggabungan. Waktu berlalu dapat lebih kecil jika tersedia cukup pekerja, tetapi kerja tidak menjadi nol.

Istilah *paralel* berasal dari bahasa Yunani *parallēlos*, berjalan di samping satu sama lain. Model paralel mengukur pekerjaan yang bisa berlangsung bersamaan mengikuti ketergantungan data. Detail DAG dan jadwal dibahas setelah bab ini.

Nondeterminisme bukan cara gratis memperbanyak prosesor. Pohon kemungkinan adalah objek matematis, dan menerima berarti ada saksi. Mesin yang mewujudkan pencarian semua $2^n$ calon tetap harus membayar biaya sesuai model yang dipakai.

### Mengapa mencoba acak tidak menyelesaikan semua pencarian NP

Jika tepat satu dari $2^n$ sertifikat benar, satu tebakan seragam berhasil dengan peluang $2^{-n}$. Dengan $r$ tebakan independen, peluang paling sedikit satu benar adalah

```math
1-(1-2^{-n})^r.
```

Dari batas gabungan, peluang tersebut paling besar $r2^{-n}$. Jika $r$ polinomial dalam panjang $n$, batasnya menuju nol.

Ini tidak membuktikan setiap masalah NP mustahil mempunyai algoritme acak efisien. Kita hanya membuktikan keterbatasan strategi menebak sertifikat secara seragam pada contoh tersebut. Strategi lain bisa memanfaatkan struktur masalah.

## PCO11.02 — Mesin probabilistik dan kelas galat

### Dari bit adil menuju distribusi

Probabilitas berasal dari Latin *probabilitas*, berkaitan dengan sesuatu yang dapat diterima atau dipercaya. Dalam matematika, maknanya diberikan persis oleh ukuran peluang pada himpunan kejadian, bukan tingkat keyakinan tanpa alasan.

Sebuah mesin Turing probabilistik (PTM) memiliki langkah pilihan acak. Untuk model dasarnya, setiap pilihan menghasilkan bit nol atau satu dengan peluang masing-masing $1/2$, independen dari semua pilihan sebelumnya.

Secara ekuivalen, ia mendapat pita bit acak yang hanya dibaca. Jika mesin selalu berhenti dalam paling banyak $t(n)$ langkah, ia membaca paling banyak $t(n)$ bit. Kita dapat memberikan tepat $r(n)$ bit dengan $r(n)$ batas polinomial yang cukup, dan mengabaikan sisanya. Semua string sepanjang $r(n)$ sama mungkin. Untuk masukan $x$,

```math
\Pr[M(x)=1]
=\frac{\#\{u\in\{0,1\}^{r(n)}:M(x;u)=1\}}{2^{r(n)}}.
```

Cara ini menjelaskan mengapa cabang yang berhenti lebih dini harus mendapat peluang sesuai panjang bit yang dipakai. Kita tidak boleh memberi bobot sama kepada daun pohon keputusan jika kedalamannya berbeda.

Contoh: mesin berhenti menerima bila bit pertama 0. Bila bit pertama 1, mesin membaca bit kedua dan menerima tepat bila bit itu 0. Pohon punya tiga daun: dua menerima dan satu menolak. Peluangnya bukan $2/3$, tetapi

```math
\frac12+\frac14=\frac34.
```

### Galat satu sisi dan dua sisi

Misalkan bahasa $L$ tetap, dan keluaran 1 berarti menerima.

Kelas RP (*randomized polynomial time*) terdiri atas bahasa yang diputus oleh PTM waktu terburuk polinomial dengan:

```math
x\in L\implies\Pr[M(x)=1]\ge\frac12,
\qquad
x\notin L\implies\Pr[M(x)=1]=0.
```

Untuk masukan tidak, tidak pernah terjadi penerimaan salah. Pada masukan ya, mesin boleh menolak salah. Ambang $1/2$ adalah konvensi yang dapat diperkuat dengan pengulangan.

Kelas coRP menggunakan galat arah sebaliknya:

```math
x\in L\implies\Pr[M(x)=1]=1,
\qquad
x\notin L\implies\Pr[M(x)=1]\le\frac12.
```

Kelas BPP (*bounded-error probabilistic polynomial time*, galat terbatas) mengizinkan kesalahan di kedua sisi dengan jarak tetap dari peluang tebak $1/2$:

```math
x\in L\implies\Pr[M(x)=1]\ge\frac23,
\qquad
x\notin L\implies\Pr[M(x)=1]\le\frac13.
```

Waktu terburuk polinomial harus berlaku pada setiap pita acak, bukan hanya pada pita yang menghasilkan keputusan benar.

Pada RP dan coRP, "tidak pernah salah" untuk sisi tertentu berarti probabilitas kesalahan nol. Karena jumlah string acak berhingga dalam waktu terbatas, ini sama dengan tidak adanya string yang menghasilkan kesalahan di sisi tersebut.

Contoh: untuk memeriksa apakah suatu kotak berisi sedikitnya separuh benda merah, mengambil satu benda acak saja belum memberi algoritme RP untuk pertanyaan itu. Satu benda merah bisa ditemukan meski jumlah merah kurang dari separuh. Galat di sisi tidak belum tentu nol. Slogan "acak tetapi biasanya benar" tidak cukup untuk mengklasifikasikan algoritme.

### ZPP dan perbedaan waktu harapan

ZPP (*zero-error probabilistic polynomial time*) dapat didefinisikan melalui algoritme probabilistik tanpa kesalahan dengan waktu harapan polinomial, berhenti dengan peluang satu. Waktu terburuknya tidak harus terbatas polinomial.

Sebagai ilustrasi, ulangi lemparan dua bit adil sampai muncul 00. Peluang berhasil setiap putaran $1/4$. Harapan jumlah putaran empat. Tidak ada batas tetap pada jumlah putaran: selalu ada probabilitas positif bahwa putaran ke-$1000$ belum berhasil. Namun peluang tidak berhenti selamanya adalah nol.

Ada hubungan:

```math
ZPP=RP\cap coRP.
```

**Bukti arah ZPP ke irisan.** Misalkan algoritme benar saat berhenti dan $\mathbb E[T(x)]\le p(n)$ untuk polinomial $p$. Jalankan sampai $\lceil 2p(n)\rceil$ langkah. Ketaksamaan Markov memberi peluang belum selesai paling besar $1/2$. Jika habis batas waktu, keluarkan 0: pada masukan tidak, algoritme tidak pernah menerima, dan pada masukan ya peluang menerima sedikitnya $1/2$. Ini RP. Jika keluaran saat habis waktu diubah menjadi 1, diperoleh coRP.

**Arah irisan ke ZPP.** Punya algoritme RP $A$ dan coRP $B$ bagi bahasa sama. Dalam satu putaran, jalankan keduanya dengan bit acak segar. Jika $A$ menerima, keluarkan 1 dengan pasti benar. Jika $B$ menolak, keluarkan 0 dengan pasti benar. Bila keduanya tidak memberikan keputusan pasti, ulangi.

Pada masukan ya, $A$ memberi keputusan pasti dengan peluang sedikitnya $1/2$ dan $B$ tidak akan menolak. Pada masukan tidak, $B$ memberi keputusan pasti dengan peluang sedikitnya $1/2$ dan $A$ tidak akan menerima. Peluang kegagalan berturut-turut setelah $k$ putaran paling besar $2^{-k}$, maka harapan jumlah putaran paling besar dua. Biaya tiap putaran polinomial, sehingga waktu harapan polinomial dengan galat nol.

### Relasi kelas

Dengan mengabaikan bit acak, pemutus deterministik polinomial adalah ZPP. Pengulangan tetap dapat menguatkan ambang RP dan coRP hingga memenuhi BPP, seperti akan kita buktikan.

```math
P\subseteq ZPP\subseteq RP\subseteq NP,\qquad
ZPP\subseteq coRP\subseteq coNP,
\qquad RP\cup coRP\subseteq BPP.
```

Bukti $RP\subseteq NP$: untuk masukan ya ada string bit acak yang menghasilkan penerimaan; panjang string itu polinomial. Pemeriksa menggunakan string tersebut sebagai sertifikat. Pada masukan tidak, tidak ada string penerima. Untuk coRP tukar peran ya dan tidak dan gunakan komplemen.

BPP tertutup terhadap komplemen dengan menukar keluaran penerimaan dan penolakan. Tidak diketahui apakah BPP sama dengan P secara umum. Tidak diketahui juga apakah NP terkandung dalam BPP atau sebaliknya. Jangan menyatakan bahwa peluang kecil merupakan bukti bahwa bahasa tidak dapat diputus.

## PCO11.03 — Amplifikasi probabilitas dan batas sumber daya

### Menguatkan keberhasilan satu sisi

Amplifikasi berasal dari bahasa Latin *amplificare*, memperbesar. Yang kita perbesar adalah keberhasilan yang telah memiliki batas peluang tertentu, bukan membuat hasil yang semula tidak diketahui menjadi pasti tanpa bukti.

Untuk RP, ulangi $k$ kali secara independen dan terima bila sedikitnya satu pengulangan menerima. Pada masukan tidak, setiap pengulangan menolak, maka galat tetap nol. Pada masukan ya, probabilitas semua menolak paling besar

```math
(1/2)^k.
```

Untuk coRP, gunakan AND: terima hanya jika semua menerima. Kesalahan pada masukan tidak paling besar $2^{-k}$, sedangkan masukan ya tetap selalu menerima.

Untuk target galat $\delta\in(0,1)$, cukup pilih $k=\lceil\log_2(1/\delta)\rceil$. Sebagai contoh galat di bawah $1/100$ tercapai dengan tujuh pengulangan, karena $2^{-7}=1/128$.

Pengulangan harus menggunakan bit independen. Jika semua putaran memakai string acak sama, semua keluaran mungkin sama; pengulangan tidak memperkecil galat.

### Mayoritas untuk galat dua sisi

Dalam BPP, kita tidak boleh mengambil OR: pada masukan tidak, sedikit penerimaan salah dapat menyebabkan seluruh hasil salah. Kita juga tidak boleh mengambil AND tanpa alasan. Gunakan mayoritas dari sejumlah ganjil putaran independen.

Misalkan $X_i$ adalah indikator galat pada putaran ke-$i$. Untuk masukan yang tetap, $\Pr[X_i=1]\le1/3$. Jika keputusan mayoritas salah, jumlah galat $X=\sum_i X_i$ sedikitnya $k/2$.

Kita dapat membuktikan penurunan eksponensial melalui Markov pada peubah nonnegatif $2^X$:

```math
\begin{aligned}
\Pr[X\ge k/2]
&=\Pr[2^X\ge 2^{k/2}]\\
&\le \frac{\mathbb E[2^X]}{2^{k/2}}.
\end{aligned}
```

Karena $X_i$ bernilai nol atau satu,

```math
\mathbb E[2^{X_i}]=1+\Pr[X_i=1]\le\frac43.
```

Independensi memberi hasil kali harapan:

```math
\Pr[X\ge k/2]\le
\left(\frac{4}{3\sqrt2}\right)^k.
```

Konstanta $4/(3\sqrt2)<1$, sebab kuadratnya $8/9$. Jadi pilih $k$ ganjil yang memenuhi

```math
k\ge \frac{\log(1/\delta)}
{\log(3\sqrt2/4)}.
```

Untuk galat paling banyak $1/16$, batas tersebut cukup dengan 49 putaran (karena $(8/9)^{49/2}<1/16$). Ini batas konservatif, bukan jumlah minimum pengulangan.

Jika waktu satu putaran $p(n)$, amplifikasi membutuhkan $O(kp(n)+k)$ langkah pada model biaya yang wajar; pada mesin pita, overhead penyimpanan pencacah memberi faktor polinomial tambahan. Untuk $\delta=2^{-n}$, jumlah putaran $O(n)$ dan waktu tetap polinomial. Bila $\delta$ jauh lebih kecil, misalnya $2^{-2^n}$, jumlah pengulangan dari batas ini dapat eksponensial; tidak semua tuntutan presisi gratis.

### Menutup kelas dan mengaudit perubahan galat

RP dan coRP masing-masing dapat diubah menjadi mesin dengan galat paling banyak $1/3$ memakai dua pengulangan, sehingga berada di BPP.

Jika $A,B\in BPP$, kita dapat memutus $A\cap B$ dengan menjalankan algoritme untuk keduanya setelah galat masing-masing diperkuat sampai paling banyak $1/6$. Ambil AND. Bila kedua keputusan benar, hasil AND juga benar. Peluang sedikitnya satu salah paling besar $1/6+1/6=1/3$ berdasarkan batas gabungan. Bukti untuk gabungan memakai OR dengan alasan sama. Tidak perlu independensi antara dua algoritme untuk batas gabungan, tetapi pengulangan internal untuk amplifikasi memang perlu independensi yang telah ditetapkan.

### Enumerasi bit acak dan batas ruang

PTM waktu terburuk polinomial membaca paling banyak $r(n)$ bit acak, dengan $r$ polinomial. Pemeriksa deterministik dapat menjalankan mesin untuk setiap string bit dan menghitung banyak penerimaan. Kita tidak perlu menyimpan semua string sekaligus.

Untuk BPP, terima bila lebih dari setengah string memberikan keluaran menerima. Celah antara $1/3$ dan $2/3$ memastikan keputusan benar. Simpan string panjang $r$, pencacah $r+1$ bit dan konfigurasi simulasi yang memerlukan ruang polinomial. Dengan demikian

```math
BPP\subseteq PSPACE.
```

Waktu enumerasi dapat eksponensial. Argumen tersebut bukan pembuktian $BPP\subseteq P$.

Jika sebuah mesin memakai sumber acak yang tidak independen, sumber itu harus dimodelkan tersendiri. Pembuktian berdasarkan bit adil independen tidak otomatis berlaku pada pengukuran keluaran generator tertentu. Kita membedakan ideal matematis dan implementasi fisik.

## PCO11.04 — Fingerprint polinomial dan pengujian identitas

### Membandingkan representasi tanpa ekspansi

Fingerprint berarti sidik jari: ringkasan pendek yang digunakan untuk membedakan objek. Dalam pembahasan ini, ringkasan adalah nilai polinomial pada titik acak. Kita membuktikan peluang tabrakan, bukan menduga bahwa objek berbeda pasti memiliki nilai berbeda di setiap titik.

Ambil polinomial $P$ dan $Q$ di atas medan $F$. Ingin diketahui apakah keduanya identik, yakni koefisien setiap monomial sama. Dengan $D=P-Q$, pertanyaannya menjadi apakah $D$ polinomial nol.

Sebagai contoh dalam $\mathbb F_7$ (bilangan modulo tujuh),

```math
P(x)=(x+1)^2,\qquad Q(x)=x^2+2x+1.
```

Keduanya identik. Nilai mereka sama di setiap $x$. Untuk polinomial berbeda $P(x)=x^2$ dan $Q(x)=x$, nilai pada $x=0$ dan $x=1$ tetap sama. Jadi kesamaan satu hasil evaluasi tidak membuktikan identitas.

### Batas akar dan Schwartz–Zippel

Untuk satu variabel, polinomial bukan nol berderajat $d$ pada medan mempunyai paling banyak $d$ akar berbeda. Bukti: jika $a$ akar, teorema faktor memberi $(x-a)$ sebagai pembagi; ulangi untuk setiap akar berbeda. Lebih dari $d$ akar akan menghasilkan pembagi berderajat lebih tinggi daripada polinomial, mustahil.

Untuk beberapa variabel, derajat total berarti maksimum jumlah pangkat pada monomial yang koefisiennya bukan nol. Misalnya $x^3y^2+xy+2$ berderajat total lima.

**Lemma Schwartz–Zippel.** Jika $D\in F[x_1,\ldots,x_m]$ bukan nol dan derajat totalnya paling banyak $d$, dan setiap $a_i$ dipilih secara independen seragam dari himpunan berhingga tak kosong $S\subseteq F$, maka

```math
\Pr[D(a_1,\ldots,a_m)=0]\le\frac d{|S|}.
```

Jika pecahan di kanan melebihi satu, batas itu tetap benar tetapi tidak informatif.

Buktikan melalui induksi atas banyak variabel. Kasus satu variabel mengikuti batas akar.

Untuk langkah induksi, tuliskan

```math
D=\sum_{j=0}^k
D_j(x_1,\ldots,x_{m-1})x_m^j,\qquad D_k\ne0.
```

Derajat total $D_k$ paling banyak $d-k$. Menurut hipotesis induksi, peluang bahwa koefisien teratas menjadi nol setelah memilih $a_1,\ldots,a_{m-1}$ paling besar $(d-k)/|S|$.

Jika koefisien teratas tidak nol, polinomial tersisa pada satu variabel berderajat $k$, sehingga peluang nol saat memilih $a_m$ paling besar $k/|S|$. Pada kejadian koefisien teratas nol, batasi peluang lanjutan dengan satu. Gabungan kedua kejadian memberi

```math
\Pr[D(a)=0]\le
\frac{d-k}{|S|}+\frac{k}{|S|}
=\frac d{|S|}.
```

Kasus polinomial konstan tak nol mempunyai peluang nol sama dengan nol, sesuai batas $d=0$.

### Algoritme PIT dan arah galat

PIT adalah *polynomial identity testing*, pengujian apakah polinomial yang disajikan secara ringkas identik nol. Misalkan derajat total dibatasi $d$ dan evaluasi polinomial pada titik dapat dilakukan dalam waktu polinomial dalam ukuran representasi. Pilih $S$ berukuran paling sedikit $3d$ untuk $d>0$.

- Jika evaluasi bukan nol, jawab "tidak identik nol". Ini pasti benar.
- Jika evaluasi nol, jawab "identik nol". Jika polinomial sebenarnya bukan nol, peluang jawaban salah paling besar $1/3$.

Jadi bahasa identitas nol memiliki galat coRP dalam model yang menyediakan evaluasi, medan dan pemilihan titik dengan biaya yang dinyatakan. Bahasa bukan nol memiliki galat RP. Jika derajat $d=0$, evaluasi sekali sudah cukup.

Penting: polinomial bisa memiliki derajat eksponensial dalam ukuran rangkaian aritmetika yang memakai pemangkatan berulang lewat perkalian. Batas ukuran bit medan dan biaya evaluasi harus dihitung. Kita tidak membuktikan PIT umum dengan sekadar memperlakukan bilangan atau medan arbitrer sebagai operasi unit-cost. Contoh berikut memiliki derajat terikat polinomial dan medan terbangun secara eksplisit.

### Mengambil sampel medan tanpa bias

Untuk medan prima $\mathbb F_q$, bit acak sebanyak $k=\lceil\log_2 q\rceil$ memberi bilangan dalam $[0,2^k-1]$. Mengambil sisa modulo $q$ menghasilkan distribusi tidak seragam jika $q$ tidak membagi $2^k$.

Contoh $q=5$: tiga bit memberikan delapan hasil; setelah modulo lima, residu 0,1,2 masing-masing muncul dua kali, 3,4 masing-masing sekali.

Ada beberapa solusi yang sah:

1. Gunakan medan GF$(2^k)$ yang disajikan oleh polinomial irreducible berderajat $k$ atas GF$(2)$; setiap string $k$ bit adalah satu unsur berbeda. Pastikan medannya memang disediakan atau dibangun dengan biaya yang diperhitungkan.
2. Gunakan himpunan bagian $S$ yang ukurannya pangkat dua dalam medan prima cukup besar. Ambil $2^k\ge3d$ terkecil, lalu pilih prima $q\ge2^k$. Teorema Bertrand menjamin adanya prima di bawah $2\cdot2^k$ untuk $2^k>1$. Dengan $d$ yang polinomial dalam ukuran masukan, pencarian prima melalui uji pembagi hingga akar juga berbiaya polinomial, walaupun bukan metode paling cepat. Pilih $S=\{0,\ldots,2^k-1\}$; tepat $k$ bit memberikan distribusi seragam.
3. Lakukan rejection sampling: jika bilangan $k$ bit di luar $0,\ldots,q-1$, coba lagi. Ini memberi sebaran seragam saat berhasil, dengan peluang gagal per tebakan kurang dari $1/2$. Untuk waktu terburuk polinomial, batasi jumlah percobaan dan tangani kegagalan eksplisit. Pada PIT identitas, bila pengambilan sampel gagal, jawab "identik" agar masukan identik tetap selalu diterima; tambahkan peluang gagal ke batas galat. Jangan mengklaim prosedur mencoba tanpa batas memenuhi syarat BPP waktu terburuk.

Skema himpunan bagian memanfaatkan versi lemma Schwartz–Zippel untuk sembarang himpunan $S\subseteq F$, sehingga tidak perlu memilih dari seluruh medan.

### Program bercabang yang membaca setiap bit sekali

Sebuah branching program adalah DAG dengan simpul internal berlabel variabel, dua busur keluar bertanda 0 dan 1, serta daun menerima atau menolak. Pada penetapan Boolean, ikuti tepat satu busur sesuai nilai variabel sampai daun. Program read-once (ROBP) tidak membaca variabel yang sama dua kali sepanjang satu lintasan dari akar ke daun; urutan baca boleh berbeda antarlintasan.

Mengapa pengujian ekuivalensi sekadar mencoba penetapan Boolean acak bisa lambat? Ambil fungsi yang hanya benar pada kata semua satu dan fungsi konstan nol. Pada $m$ bit, probabilitas menemukan perbedaan pada satu sampel seragam hanya $2^{-m}$. Kita ingin fingerprint yang memakai struktur program.

Arithmetisasi adalah pengubahan struktur logis menjadi ekspresi aljabar. Untuk simpul berlabel $x_i$, definisikan nilai polinomialnya dari anak 0 dan anak 1:

```math
P_v=(1-x_i)P_{v_0}+x_iP_{v_1}.
```

Daun menerima bernilai 1, daun menolak bernilai 0. Pada titik Boolean, faktor $1-x_i$ dan $x_i$ memilih tepat satu cabang, sehingga polinomial memberikan keluaran logis yang sama.

Jika setiap jalur read-once, setiap produk faktor sepanjang lintasan memuat tiap variabel paling banyak satu kali. Ekspansi jumlah produk lintasan menuju daun menerima menghasilkan polinomial multilinear (pangkat tiap variabel paling banyak satu), berderajat total paling banyak $m$. DAG dapat dievaluasi dari daun ke akar dalam waktu polinomial tanpa menuliskan ekspansinya.

Contoh program menguji $x$, jika 0 langsung menolak; jika 1 menguji $y$ dan menerima tepat jika $y=0$. Polinomialnya $x(1-y)$. Program kedua menguji $y$ dahulu, jika 1 menolak; jika 0 menguji $x$ dan menerima tepat jika $x=1$. Polinomialnya $(1-y)x$; keduanya identik.

Untuk program yang membaca $x$ dua kali sepanjang lintasan, mungkin muncul $x(1-x)$ yang bernilai nol untuk semua titik Boolean tetapi bukan polinomial nol. Karena itu batas read-once penting.

### Mengapa multilinearitas memadai

Kita buktikan polinomial multilinear ditentukan unik oleh nilainya pada semua titik Boolean, selama medan memiliki $0\ne1$.

Andaikan polinomial multilinear $D$ bernilai nol pada semua titik Boolean. Untuk satu variabel, $D=a+bx$. Evaluasi di 0 memberi $a=0$, evaluasi di 1 memberi $b=0$.

Untuk langkah induksi, tulis

```math
D(x_1,\ldots,x_m)=
A(x_1,\ldots,x_{m-1})
+x_mB(x_1,\ldots,x_{m-1}).
```

Pada semua titik Boolean dengan $x_m=0$, $A$ bernilai nol, jadi $A$ polinomial nol berdasarkan induksi. Pada semua titik dengan $x_m=1$, $A+B=B$ juga bernilai nol, jadi $B$ nol. Maka $D$ polinomial nol.

Dua ROBP ekuivalen jika dan hanya jika dua polinomial multilinear akar identik. Selisihnya memiliki derajat total paling banyak jumlah variabel $m$. Dengan memilih medan dan himpunan sampel sesuai batas $3m$, evaluasi DAG dan lemma Schwartz–Zippel memberi algoritme coRP untuk ekuivalensi ROBP; komplemennya (ketidakekuivalenan) ada di RP. Dalam konstruksi ini, $m$ tidak melebihi ukuran eksplisit gabungan program setelah menomori ulang variabel yang benar-benar muncul.

Untuk DAG dengan penggabungan jalur, rekursi anak di atas adalah benar karena penetapan Boolean memilih satu cabang. Jangan menyimpulkan operasi OR sembarang pada aritmetisasi selalu boleh diganti dengan penjumlahan: untuk dua bit yang keduanya satu, $1+1$ tidak selalu sama dengan satu. Faktor pemilih diperlukan.

## Kredit sumber

- Michael Sipser, MIT OpenCourseWare, 18.404J Theory of Computation, Fall 2020, [Lecture 23](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/44f3286933ae429ff3cd163e8181ee46_MIT18_404f20_lec23.pdf), PDF pp. 2–4 dan 5–10: mesin probabilistik, BPP, pengulangan, program bercabang dan masalah ekuivalensi.
- [Lecture 24](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/cbfe4302bc8bfa4dca3c3bfcfd4661a8_MIT18_404f20_lec24.pdf), PDF pp. 3–10: multilinearitas, evaluasi DAG, identitas polinomial di medan berhingga dan batas derajat.
- [Lecture 14](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/45e2fd621349cfd7c9faf93a6ba134a3_MIT18_404f20_lec14.pdf), PDF pp. 3–6: hubungan nondeterminisme dan sertifikat NP.

Definisi RP/coRP/ZPP, bukti amplifikasi, detail sampling, contoh dan latihan dirumuskan mandiri sebagai pengembangan pedagogis atas sumber. Kita tidak menganggap semua cabang komputasi adalah peluang, dan tidak mengklaim bahwa PIT umum telah diselesaikan secara deterministik dalam waktu polinomial.

## Latihan bertingkat

### Pilihan dan probabilitas

1. NTM mempunyai delapan cabang, satu menerima. Apakah masukan diterima?
2. PTM memilih salah satu dari delapan cabang itu secara seragam. Berapa peluang menerima?
3. Jika satu dari $2^{10}$ calon sertifikat benar, berapa peluang satu tebakan seragam berhasil?
4. Berikan batas atas peluang sukses tiga tebakan pada soal 3.
5. Jika dua tebakan independen pada masalah dengan satu dari empat calon benar, berapa peluang sedikitnya satu berhasil?
6. Empat pekerja memeriksa empat calon; tiap pemeriksaan memerlukan 15 langkah. Berapa kerja total sebelum penggabungan?
7. Mesin menerima bila dua bit pertama berbeda. Hitung peluangnya.
8. Mesin menerima bila bit pertama 1; bila 0, baca dua bit tambahan dan terima hanya bila keduanya 0. Berapa peluang menerima?
9. Mengapa banyak daun menerima dibagi banyak daun keseluruhan tidak selalu merupakan peluang menerima?
10. Sebuah mesin mempunyai batas tujuh bit acak. Berapa string sama mungkin yang bisa dipakai untuk menghitung peluang secara tepat?

### Kelas galat

11. Untuk masukan ya, PTM menerima paling sedikit $0{,}7$, dan masukan tidak tidak pernah diterima. Kelas mana dari RP, coRP, BPP yang terjamin?
12. Untuk masukan ya selalu menerima, masukan tidak diterima paling banyak $0{,}4$. Apakah definisi langsung coRP dipenuhi?
13. Ulangi soal 12: apakah definisi langsung BPP dengan ambang $1/3$ dipenuhi oleh mesin yang sama?
14. Masukan ya diterima paling sedikit $0{,}8$, masukan tidak diterima paling banyak $0{,}2$. Kelas yang dijamin langsung?
15. Pada mesin BPP, apakah satu cabang menerima membuktikan masukan ya?
16. Pada mesin RP, apakah satu cabang menerima membuktikan masukan ya?
17. Pada mesin coRP, apakah satu cabang menolak membuktikan masukan tidak?
18. Untuk mesin yang selalu benar tetapi waktu terburuk tak terbatas, jika waktu harapan polinomial dan berhenti hampir pasti, definisi kelas mana terpenuhi?
19. Ulangi percobaan dengan peluang sukses $1/8$ sampai berhasil. Berapa harapan jumlah putaran?
20. Waktu harapan algoritme tanpa galat 120 langkah. Dengan Markov, batas peluang melebihi 480 langkah?
21. Jelaskan cara membuat mesin RP dari algoritme tanpa galat dengan cutoff dua kali batas waktu harapan.
22. Jika sebuah bahasa berada di RP, mengapa ia juga berada di NP?
23. Jika $L\in BPP$, jelaskan mesin untuk $\overline L$.

### Amplifikasi

24. Mesin RP menerima masukan ya paling sedikit $1/2$. Berapa batas galat setelah empat putaran independen dengan OR?
25. Untuk coRP, mesin menerima masukan tidak paling banyak $1/2$. Berapa batas peluang menerima salah setelah enam putaran dengan AND?
26. Berapa putaran RP minimal berdasarkan batas $2^{-k}$ agar galat paling banyak $1/1000$?
27. Apakah tujuh putaran yang memakai string acak persis sama dapat menjamin galat $2^{-7}$?
28. Jika BPP mempunyai peluang salah tepat $1/3$, hitung peluang mayoritas salah dari tiga ulangan independen.
29. Hitung $\mathbb E[2^X]$ untuk indikator galat $X$ dengan peluang salah $1/5$.
30. Hitung kuadrat konstanta $4/(3\sqrt2)$.
31. Buktikan konstanta itu kurang dari satu.
32. Untuk target galat $2^{-n}$, berapa laju pertumbuhan jumlah putaran mayoritas menurut batas eksponensial bab ini?
33. Dua algoritme BPP untuk bahasa berbeda masing-masing diperkuat sehingga peluang salah paling banyak $1/10$. Beri batas galat hasil OR.
34. Apakah batas gabungan itu menuntut kedua algoritme independen?
35. Sebuah PTM selalu menggunakan paling banyak $r=n^2$ bit acak; berapa string yang perlu dienumerasi untuk keputusan deterministik dengan menghitung peluang penerimaan?
36. Berapa bit cukup untuk menyimpan hitungan penerimaan lengkap soal 35?
37. Apakah enumerasi tersebut menunjukkan BPP berada di P? Mengapa?

### Polinomial dan sampling

38. Dalam $\mathbb F_7$, hitung $3^2+5$.
39. Dalam $\mathbb F_7$, berapa akar berbeda polinomial $x(x-1)(x-3)$?
40. Tentukan derajat total $x^4y^2+xy^3+2$ di $\mathbb F_7$.
41. Tentukan derajat total polinomial konstan tak nol.
42. Polinomial bukan nol mempunyai derajat total lima; ukuran $S$ tujuh belas. Berapa batas peluang evaluasi nol?
43. Untuk derajat total paling banyak empat, berapa ukuran minimum $S$ agar batas Schwartz–Zippel paling besar $1/3$?
44. Jika polinomial bukan nol dan derajatnya dua, $S$ berukuran delapan, berapa batas peluang salah dari dua pengujian independen yang menyatakan identitas hanya bila kedua evaluasi nol?
45. Untuk medan $\mathbb F_3$, ambil dua bit lalu residu modulo tiga. Hitung distribusi residu.
46. Dengan dua bit dan rejection sampling untuk $\mathbb F_3$, berapa peluang dua percobaan gagal berturut-turut?
47. Untuk derajat $d=7$, tentukan pangkat dua minimum yang tidak lebih kecil dari $3d$, jumlah bit sampler dan satu prima yang dapat dipakai.
48. Mengapa pengujian identitas memakai galat coRP, bukan RP, dengan label "identik" sebagai jawaban ya?

### Program bercabang

49. Program menguji $x$, menerima pada cabang 0, menolak pada cabang 1. Tuliskan polinomial akar.
50. Program menguji $x$, cabang 0 memeriksa $y$ dan menerima hanya bila $y=1$, cabang 1 langsung menolak. Tuliskan polinomial.
51. Bandingkan polinomial $x+y-xy$ dan $1-(1-x)(1-y)$. Identik atau tidak?
52. Berikan contoh polinomial bukan nol yang bernilai nol pada semua titik Boolean satu variabel.
53. Apakah polinomial soal 52 multilinear? Jelaskan.
54. Dua ROBP memiliki $m=20$ variabel berbeda total. Ambil $S$ berukuran 64. Berapa batas peluang evaluasi sama jika program tidak ekuivalen?
55. Jelaskan alasan evaluasi DAG tidak memerlukan ekspansi semua produk lintasan.

## Evaluasi mandiri

Nilai empat poin per soal, target 32/40. Utamakan alasan probabilitas, batas biaya dan arah galat, bukan sekadar jawaban numerik.

E1. Ada tepat tiga sertifikat benar di antara 64 calon. Bandingkan semantik penerimaan NTM, peluang PTM satu tebakan, dan batas atas peluang empat tebakan independen. Apakah ini membuktikan semua algoritme acak gagal?

E2. Mesin menggunakan bit pertama. Jika 0, tolak; jika 1, gunakan bit kedua dan terima jika 1; jika bit kedua 0, gunakan bit ketiga dan terima jika 1. Hitung peluang menerima dengan menghitung string panjang tiga dan melalui pohon berbobot.

E3. Berikan bukti $ZPP=RP\cap coRP$, menyebut perbedaan waktu harapan dan waktu terburuk serta perlakuan cutoff.

E4. Mesin BPP memiliki galat $1/3$ terburuk. Untuk lima ulangan independen, hitung peluang mayoritas salah tepat pada kasus ketika peluang salah tiap ulangan tepat $1/3$. Mengapa menggunakan ambang lima ulangan masih menghasilkan mesin waktu polinomial?

E5. Buktikan batas amplifikasi $(4/(3\sqrt2))^k$ dengan Markov dan independensi. Apa yang rusak bila seluruh putaran memakai bit acak yang sama?

E6. Mesin BPP membaca paling banyak $5n^2$ bit dan bekerja dalam ruang $q(n)$ polinomial. Bangun pemutus deterministik ruang polinomial dan jelaskan alasan biaya waktunya tidak otomatis polinomial.

E7. Dalam $\mathbb F_{11}$, ambil polinomial selisih $D(x,y)=x^2(y+1)+xy$ dan $S=\{0,1,\ldots,7\}$. Hitung derajat total, batas galat PIT, dan batas galat setelah tiga ulangan independen. Apakah pemilihan dari $S$ dapat dilakukan dengan bit adil tanpa bias?

E8. Buktikan langkah induksi Schwartz–Zippel untuk polinomial dua variabel $D(x,y)=A(x)y^k+\cdots$ berderajat total $d$ dan $A$ bukan nol. Nyatakan dua kejadian yang dibatasi.

E9. Program pertama menerima bila $x=0$ dan $y=1$ atau bila $x=1$ dan $z=1$. Program kedua membaca $x$ terlebih dahulu lalu memeriksa $y$ atau $z$ sesuai hasil. Nyatakan asumsi bahwa program pertama adalah ekspresi logis, program kedua berupa ROBP; tunjukkan polinomial multilinear yang benar. Apakah cukup satu pasangan nilai acak yang sama untuk membuktikan ekuivalensi?

E10. Seseorang mengatakan: "Ambil bilangan acak 4 bit lalu residu modulo 13 pasti seragam. Evaluasi nol sekali berarti polinomial identik nol. Setelah mencoba sampai berhasil tanpa batas, algoritme pasti waktu terburuk polinomial." Koreksi ketiga klaim dan beri strategi pengambilan sampel yang sah untuk uji identitas satu sisi.

## Kunci latihan

### Pilihan dan probabilitas

1. Ya; semantik penerimaan NTM bersifat eksistensial.
2. $1/8$.
3. $1/1024$.
4. Dengan batas gabungan, $3/1024$.
5. $1-(3/4)^2=7/16$.
6. $4\cdot15=60$ langkah kerja.
7. Dua dari empat pilihan (01,10), jadi $1/2$.
8. $1/2+(1/2)(1/4)=5/8$.
9. Daun pada kedalaman berbeda memiliki peluang berbeda; rantai $k$ bit tertentu memiliki peluang $2^{-k}$. Hitung bobot daun, bukan hanya jumlahnya.
10. $2^7=128$ string.

### Kelas galat

11. RP terjamin dan langsung memenuhi BPP karena $0{,}7\ge2/3$, sisi tidak nol. coRP tidak terjamin karena masukan ya boleh ditolak.
12. Ya; masukan tidak diterima paling banyak $0{,}4\le1/2$, masukan ya selalu diterima.
13. Tidak terjamin secara langsung karena $0{,}4>1/3$. Dengan dua ulangan AND, batas salah $0{,}16<1/3$, sehingga bahasa ada di BPP.
14. BPP langsung. RP dan coRP tidak terjamin karena galat mungkin muncul pada kedua sisi.
15. Tidak; masukan tidak masih dapat diterima salah.
16. Ya; penerimaan salah pada masukan tidak mustahil.
17. Ya; penolakan salah pada masukan ya mustahil.
18. ZPP.
19. $1/(1/8)=8$ putaran.
20. $\Pr[T>480]\le120/480=1/4$.
21. Jalankan sampai dua kali batas waktu harapan, lalu jika belum selesai, tolak. Peluang timeout paling banyak $1/2$ oleh Markov, penerimaan salah tetap nol pada masukan tidak.
22. Pilih string acak yang menerima sebagai sertifikat. Panjangnya polinomial dan verifikasi deterministik berupa simulasi satu eksekusi. Pada masukan tidak tidak ada sertifikat penerima.
23. Pakai mesin yang sama dan tukar keluaran 0 dan 1. Galat pada masing-masing sisi tetap paling banyak $1/3$.

### Amplifikasi

24. $(1/2)^4=1/16$.
25. $(1/2)^6=1/64$.
26. Sepuluh, karena $2^9=512<1000\le1024=2^{10}$.
27. Tidak; pengulangan yang berkorelasi sempurna dapat memiliki peluang salah awal yang sama untuk semua putaran.
28. Mayoritas salah bila dua atau tiga galat:

```math
\binom32(1/3)^2(2/3)+(1/3)^3
=\frac7{27}.
```

29. $2(1/5)+1(4/5)=6/5$.
30. $16/(9\cdot2)=8/9$.
31. Kuadrat $8/9<1$ dan konstanta positif.
32. $O(n)$, karena $\log(1/\delta)=n\log2$ dan penyebut logaritma konstanta tetap.
33. Paling banyak $1/10+1/10=1/5$. Jika keduanya benar, OR benar.
34. Tidak; batas gabungan berlaku tanpa independensi.
35. $2^{n^2}$.
36. $n^2+1$ bit untuk menghitung hingga $2^{n^2}$ inklusif.
37. Tidak; jumlah string dapat eksponensial. Enumerasi dengan memori yang dipakai ulang membuktikan batas ruang polinomial.

### Polinomial dan sampling

38. $14\bmod7=0$.
39. Tiga, yaitu $0,1,3$, berbeda dalam medan tersebut.
40. Enam, dari monomial $x^4y^2$.
41. Nol.
42. $5/17<1/3$.
43. 12, sebab $4/12=1/3$.
44. $(2/8)^2=1/16$.
45. Angka 0,1,2,3 masing-masing peluang $1/4$; modulo tiga memberi residu 0 dengan peluang $1/2$, residu 1 dan 2 masing-masing $1/4$.
46. Satu percobaan gagal hanya pada angka 3, peluang $1/4$. Dua kegagalan independen: $1/16$.
47. $2^4=16<21\le32=2^5$. Pakai lima bit, misalnya $\mathbb F_{37}$ dengan $S=\{0,\ldots,31\}$.
48. Polinomial nol selalu menghasilkan nol sehingga masukan ya tak pernah ditolak. Polinomial bukan nol kadang bernilai nol, sehingga penerimaan salah hanya pada masukan tidak.

### Program bercabang

49. $(1-x)\cdot1+x\cdot0=1-x$.
50. $(1-x)y$.
51. Identik karena $1-(1-x)(1-y)=x+y-xy$.
52. $x(x-1)$; bernilai nol pada 0 dan 1, tetapi koefisien $x^2$ adalah satu.
53. Tidak, pangkat $x$ dua.
54. $20/64=5/16$.
55. Tarik nilai dari daun ke akar mengikuti urutan topologis terbalik. Setiap simpul dihitung sekali dari nilai dua anak. Banyak lintasan bisa eksponensial tetapi banyak simpul eksplisit terbatas oleh ukuran representasi.

## Kunci evaluasi

E1. NTM menerima karena ada sertifikat benar. PTM satu tebakan seragam menerima dengan peluang $3/64$. Empat tebakan mempunyai peluang berhasil paling besar $4(3/64)=3/16$; nilai tepatnya $1-(61/64)^4$. Ini batas untuk strategi tersebut, bukan bukti tidak adanya algoritme acak efektif lain.

E2. String panjang tiga yang diterima: 110,111,101, jadi $3/8$. Dalam pohon pilihan, cabang bit pertama 1 dan kedua 1 punya peluang $1/4$; cabang bit pertama 1, kedua 0, ketiga 1 punya peluang $1/8$. Jumlah $3/8$.

E3. Dari ZPP, jika waktu harapan paling banyak $p(n)$, cutoff $\lceil2p(n)\rceil$ memberi peluang belum selesai paling banyak $1/2$. Menolak ketika timeout memberi RP; menerima ketika timeout memberi coRP. Keputusan yang selesai benar karena galat nol. Sebaliknya, jika tersedia mesin RP dan coRP, jalankan keduanya dengan bit baru dalam tiap putaran. Penerimaan RP merupakan bukti ya dan penolakan coRP bukti tidak. Pada sisi mana pun keputusan pasti muncul dengan peluang minimal $1/2$ setiap putaran. Harapan putaran paling banyak dua; waktu harapan polinomial, berhenti hampir pasti, dan tidak pernah memberikan jawaban salah. Jadi ZPP.

E4. Tiga, empat atau lima galat menyebabkan mayoritas salah:

```math
\begin{aligned}
\Pr[\text{mayoritas salah}]&=
\binom53(1/3)^3(2/3)^2\\
&\quad+\binom54(1/3)^4(2/3)
+(1/3)^5\\
&=\frac{40+10+1}{243}=\frac{17}{81}.
\end{aligned}
```

Lima putaran adalah faktor tetap pada biaya, ditambah biaya penghitung mayoritas; keseluruhan polinomial.

E5. Untuk indikator galat $X_i$, $\mathbb E[2^{X_i}]\le4/3$. Dengan independensi, $\mathbb E[2^{\sum X_i}]=\prod\mathbb E[2^{X_i}]\le(4/3)^k$. Galat mayoritas mensyaratkan $\sum X_i\ge k/2$. Markov pada $2^{\sum X_i}$ memberi pembagian dengan $2^{k/2}$, menghasilkan $(4/(3\sqrt2))^k$. Jika semua putaran memakai bit sama, variabel galat berkorelasi dan faktorisasi harapan tidak berlaku; semua putaran mungkin salah sekaligus dengan peluang sebesar galat awal.

E6. Enumerasi $2^{5n^2}$ string, simulasikan mesin sekali per string, dan simpan jumlah penerimaan pada pencacah $5n^2+1$ bit. Berdasarkan celah BPP, lebih dari separuh menerima tepat untuk masukan ya. Ruang kerja $O(n^2+q(n))$ beserta overhead simulasi polinomial; waktu dapat eksponensial karena enumerasi.

E7. Ekspansi $D=x^2y+x^2+xy$ berderajat total tiga; koefisien teratas bukan nol dalam $\mathbb F_{11}$. Batas salah satu ulangan $3/8$. Tiga ulangan independen dengan keputusan identik bila semua evaluasi nol memberi batas $(3/8)^3=27/512$. $S$ berukuran delapan, sehingga tepat tiga bit memberi unsur seragam.

E8. Karena derajat total $d$, koefisien $A(x)$ mempunyai derajat paling banyak $d-k$. Dengan batas akar satu variabel, $\Pr[A(a)=0]\le(d-k)/|S|$. Kondisional pada $A(a)\ne0$, $D(a,y)$ adalah polinomial berderajat $k$, sehingga peluang $D(a,b)=0$ paling banyak $k/|S|$. Bagi kejadian nol menjadi bagian dengan $A(a)=0$ dan dengan $A(a)\ne0$. Jumlah batas paling besar $(d-k)/|S|+k/|S|=d/|S|$. Independensi memastikan distribusi $b$ tetap seragam setelah memilih $a$.

E9. Polinomialnya $(1-x)y+xz$. Pada $x=0$ nilainya $y$, pada $x=1$ nilainya $z$. Kedua peristiwa pemilih saling eksklusif, jadi penjumlahan benar pada Boolean. Polinomial multilinear ini sama dengan rekursi akar ROBP kedua. Untuk ekspresi logis yang dimaksud, kesetaraan dapat dibuktikan langsung dari dua kasus $x$, tetapi satu evaluasi acak yang sama saja tidak membuktikan identitas polinomial untuk dua program sembarang.

E10. Empat bit menghasilkan 16 angka sama mungkin; modulo 13, residu 0,1,2 muncul dua kali, sisanya sekali. Tidak seragam. Evaluasi nol pada satu titik bisa merupakan akar polinomial bukan nol; peluang kesalahan harus dibatasi melalui derajat dan ukuran himpunan. Percobaan berulang tanpa cutoff dapat mempunyai waktu harapan kecil namun tidak memiliki waktu terburuk terbatas. Strategi: pilih himpunan $S$ berukuran pangkat dua dalam medan yang cukup besar, sehingga bit acak memetakan satu-satu ke unsur $S$. Jika harus memakai rejection sampling pada $\mathbb F_{13}$, tetapkan cutoff untuk tiap koordinat, anggap kegagalan memilih sampel sebagai jawaban identik, dan tambahkan batas peluang kegagalan pada batas Schwartz–Zippel. Pilih cukup besar ukuran medan dan cutoff sehingga total galat tidak melebihi ambang yang dijanjikan.

