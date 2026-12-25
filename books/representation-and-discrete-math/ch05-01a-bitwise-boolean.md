# Bab 5.1 A — Operasi bit, aljabar Boolean, dan kode Gray

Di Principles of Computation kita memakai bit untuk mewakili kebenaran logis dan simbol. Di domain ini kita akan memberikan makna yang lebih operasional: bit-bit dalam satu kata berlebar tetap dapat dipilih, diperiksa, diubah, dan dijadikan representasi objek.

Fokusnya adalah matematika representasi dan pembuktian. Kita belum mendesain transistor, mengukur latensi instruksi, atau menulis implementasi bahasa C. Ketiga tujuan tersebut memerlukan konsep dan aturan tambahan.

**Prasyarat:** bilangan biner, komplemen dua, himpunan, logika proposisi, fungsi, dan kombinatorika. Dasar tabel kebenaran dari PCO tidak dihitung ulang sebagai kompetensi; di sini tabel dipakai untuk sintesis representasi dan operasi yang baru.

## RDI05.01 — Operasi bitwise, mask dan ekstraksi field

### Kata bit dan lebar tetap

Kata bit (*bit word*) adalah tuple bit yang memiliki panjang tertentu. Dalam bab ini kita gunakan indeks 0 untuk bit paling kanan, yaitu bit dengan bobot $2^0$. Untuk lebar w≥1,

```math
x=(x_{w-1}\ldots x_1x_0),\qquad x_i\in\{0,1\}.
```

Jika diinterpretasikan sebagai bilangan unsigned, nilainya

```math
\operatorname{val}_u(x)=\sum_{i=0}^{w-1}x_i2^i.
```

Kata 1010 pada lebar empat memiliki nilai unsigned 10. Jika diinterpretasikan sebagai komplemen dua, nilainya −6. Pola bit sama, tetapi interpretasi berbeda.

Lebar adalah bagian dari tipe representasi. Kata empat bit 0011 dan kata delapan bit 00000011 mempunyai nilai unsigned sama, tetapi operasi komplemen bitnya berbeda karena jumlah posisi yang dibalik berlainan.

Kita gunakan notasi matematika $\operatorname{AND},\operatorname{OR},\operatorname{XOR},\operatorname{NOT}$ atau simbol $\land,\lor,\oplus,\neg$. Untuk kata, operator bekerja pada posisi sejajar.

### Empat operasi dasar

Bitwise berarti operasi *bit per bit*. Jika dua kata x,y memiliki lebar sama w:

| Operator | Definisi pada indeks i |
|---|---|
| AND | 1 jika $x_i=y_i=1$ |
| OR (inklusif) | 1 jika minimal salah satu bernilai 1 |
| XOR (eksklusif) | 1 jika tepat satu bernilai 1 |
| NOT | mengganti setiap bit x dengan kebalikannya |

Pada bilangan Boolean tunggal XOR sama dengan penjumlahan modulo 2. Tetapi XOR kata tidak sama dengan penjumlahan bilangan kata modulo $2^w$, karena penjumlahan bilangan mempunyai mekanisme carry.

Contoh kata empat bit:

| Operasi | Hasil |
|---|---|
| 1010 AND 1100 | 1000 |
| 1010 OR 1100 | 1110 |
| 1010 XOR 1100 | 0110 |
| NOT 1010 | 0101 |

Cek dengan interpretasi unsigned: $10+12=22$, bila disimpan dalam empat bit menjadi 6. Kebetulan XOR juga 6 pada pasangan ini. Itu bukan identitas umum. Misalnya $3+1=4$, tetapi $0011\oplus0001=0010$ (nilai 2).

Komplemen lebar tetap dapat dituliskan sebagai $M_w-x$, dengan $M_w=2^w-1$, karena

```math
\sum_i(1-x_i)2^i
=\sum_i2^i-\sum_i x_i2^i
=(2^w-1)-x
```

untuk interpretasi unsigned. Dengan lebar delapan, NOT 00000011 adalah 11111100, nilai 252. Pada lebar empat, NOT 0011 adalah 1100, nilai 12.

Membandingkan dua kata (menghasilkan satu nilai kebenaran) tidak identik dengan membandingkan setiap bit sebagai mask. Contoh, $x=y$ secara keseluruhan benar atau salah, sedangkan NOT(x XOR y) mengembalikan pola 1 tepat pada posisi bit yang sama.

### Pergeseran (shift)

Pergeseran logis ke kiri sebanyak s posisi, untuk 0≤s<w, memindahkan bit ke indeks lebih tinggi, membuang bit yang keluar dari lebar, mengisi sisi kanan dengan 0. Nilai unsigned hasil

```math
\operatorname{shl}_w(x,s)=(2^s x)\bmod2^w.
```

Pergeseran logis ke kanan membuang s bit rendah dan mengisi bagian tinggi dengan 0:

```math
\operatorname{shr}_w(x,s)=\left\lfloor\frac{x}{2^s}\right\rfloor.
```

Pada model matematika, kita dapat memperluas definisi pergeseran logis bagi s≥w dengan hasil semua nol. Implementasi ISA dan bahasa pemrograman dapat memilih aturan berbeda. Kita sengaja membedakan model dan implementasi.

Contoh x=10110110 (lebar 8, nilai unsigned 182):

- Bergeser kiri 2: 11011000, nilai 216, karena 728 modulo 256 adalah 216.
- Bergeser kanan logis 2: 00101101, nilai 45.
- Bergeser kanan aritmetis 2: 11101101, nilai komplemen dua −19.

Pergeseran aritmetis ke kanan menyalin bit tanda ke posisi tinggi yang baru. Untuk komplemen dua dan pergeseran 0≤s<w, nilai hasilnya $\lfloor x_s/2^s\rfloor$, dengan $x_s$ nilai bertanda semula. Contoh 182 sebagai signed 8-bit adalah −74. Pembagian −74/4=−18,5; floor adalah −19. Ini tidak sama dengan pembulatan ke nol −18.

Pergeseran bukan rotasi. Rotasi melingkar memindahkan bit yang keluar kembali ke sisi lain. Rotasi kiri s pada w bit (ambil s modulo w) untuk 0<s<w bisa dibangun dari pergeseran kiri dan kanan:

```math
\operatorname{rol}_w(x,s)=
\operatorname{shl}_w(x,s)\lor
\operatorname{shr}_w(x,w-s).
```

Dua bagian menempati posisi terpisah. Untuk s=0 hasil langsung x agar tidak perlu menggeser sebanyak w pada implementasi yang melarangnya.

### Contoh aturan ISA, bukan asumsi universal

Spesifikasi resmi RISC-V RV32I (K19, versi 20240411 §§1.4.1–2) mendefinisikan operasi AND/OR/XOR per bit dan pergeseran SLL/SRL/SRA. Pada RV32I, jumlah pergeseran register diambil dari lima bit rendah register pemberi jumlah geser. Jadi nilai 32 sebagai jumlah geser register pada RV32I menghasilkan jumlah aktual 0 (bukan hasil semua nol).

Instruksi immediate pergeseran menggunakan field lima bit sesuai formatnya. Logical immediate ANDI, ORI, XORI menggunakan immediate 12 bit yang mengalami sign extension sebelum operasi. Misalnya immediate −1 menjadi seluruh bit 1 dan XORI dengannya membalik semua bit register.

Ini contoh mengapa kita tidak boleh menyamakan model pergeseran total dengan aturan suatu ISA, apalagi aturan bahasa C. Jika bahasa memiliki promosi tipe atau aturan shift di luar rentang, itu merupakan materi domain sistem pemrograman berikutnya.

Kita juga tidak menyimpulkan bahwa AND, XOR, atau shift selalu mempunyai latensi tetap pada semua prosesor hanya dari definisi ISA.

### Mask: memilih posisi, bukan nilai keseluruhan

*Mask* berarti penutup atau pola pemilih. Mask m adalah kata bit dengan bit 1 pada posisi yang ingin dipilih.

Pada lebar delapan, ambil

```text
x = 10110110
m = 00001111
```

Operasi x AND m menghasilkan 00000110, karena mask mempertahankan empat bit rendah dan mengosongkan sisanya.

Untuk suatu posisi i, mask satu bit adalah $2^i$.

- Menguji bit i: $(x\land2^i)\ne0$.
- Menetapkan bit i menjadi 1: $x\lor2^i$.
- Menghapus bit i menjadi 0: $x\land\neg 2^i$.
- Membalik bit i: $x\oplus2^i$.

Komplemen mask selalu relatif pada lebar w. Sebagai contoh mask 00000100 mempunyai komplemen 11111011 pada lebar delapan.

Jika x=10110110, menghapus bit 2 memberi 10110010; menetapkan bit 0 menghasilkan 10110111; membalik bit 4 menghasilkan 10100110.

Untuk mask umum m, operasi tersebut berlaku serempak pada semua bit 1 mask. Posisi lain tetap.

Uji bahwa setidaknya satu bit terpilih m aktif adalah $(x\land m)\ne0$. Uji bahwa **semua** bit terpilih aktif adalah $(x\land m)=m$. Untuk mask kosong m=0, uji 'semua' benar secara hampa, dan uji 'ada' salah. Jangan menggabungkan dua uji ini.

### Field, ekstraksi dan penggantian

*Field* adalah daerah posisi bit dengan makna tertentu di dalam kata. Untuk field panjang k≥1 mulai dari offset s (indeks rendah), syarat $0\le s$ dan $s+k\le w$.

Mask k bit rendah adalah $2^k-1$; mask field di posisi asli:

```math
m_{s,k}=(2^k-1)2^s.
```

Untuk mengekstrak nilai field,

```math
\operatorname{extract}(x,s,k)
=\operatorname{shr}_w(x,s)\land(2^k-1).
```

Pergeseran membawa field ke posisi rendah, mask menghapus bit lain.

Contoh x=10110110, s=2,k=3. Bit 4,3,2 adalah 101 (nilai 5). Geser kanan 2 menjadi 00101101 lalu AND dengan 00000111 menjadi 00000101.

Untuk mengganti field dengan nilai v yang memenuhi $0\le v<2^k$, kita perlu mengosongkan field lama sebelum menggabungkan field baru:

```math
x'=(x\land\neg m_{s,k})\lor(v2^s).
```

Jika v terlalu besar, formula dapat mengubah bit di luar field. Tetapkan kebijakan eksplisit: tolak nilai tersebut, atau potong dengan mask k bit rendah sebelum menggeser (jika format memang mendefinisikan truncation). Dua kebijakan itu berbeda secara semantik.

Contoh x=10110110, s=2,k=3, ingin isi 010 (nilai 2). Mask field 00011100, komplemen 11100011. X yang dikosongkan menjadi 10100010. Gabungkan $2\ll2=00001000$, hasil 10101010.

Verifikasi dua properti:

- Ekstraksi field x' memberi v.
- Untuk setiap bit di luar field, x' sama dengan x.

Bukti posisi demi posisi: di dalam field, mask komplemen nol sehingga bagian lama dihapus; v yang memenuhi batas hanya menulis bit field. Di luar field, komplemen mask satu dan bagian v nol, sehingga bit asli dipertahankan. Kedua properti membuktikan perubahan hanya pada posisi yang dimaksud.

Untuk k=w, mask $2^w-1$ adalah semua satu dan s=0. Rumus matematika ini valid, tetapi jangan membuat mask dengan shift sebanyak w pada tipe w-bit tanpa membaca aturan bahasa/ISA. Untuk k=0, jika format mengizinkan field kosong, mask nol dan ekstraksi 0 bisa didefinisikan secara terpisah.

### Field tidak kontigu dan urutan byte

Field bisa terdiri dari beberapa rentang bit terpisah. Untuk mengambilnya, ekstrak setiap rentang menurut offset masing-masing, lalu posisikan ke indeks hasil yang tepat. Penggabungan OR sah hanya jika rentang hasil tidak tumpang tindih.

Contoh: format kata delapan bit menyimpan field tiga bit dengan dua bit rendah field pada posisi 0–1 dan bit tinggi field pada posisi 7. Ambil x=10010110. Dua bit rendah x adalah 10, bit 7 adalah 1, sehingga nilai field 110 (6). Kita tidak bisa mengambil mask sederhana 111 dari salah satu rentang.

Urutan bit dalam notasi kata tidak sama dengan urutan byte di memori. Mask dipakai terhadap nilai kata setelah dibaca; endianness menentukan bagaimana byte membentuk kata tersebut. Jika kita menafsirkan urutan byte salah sebelum ekstraksi, hasil field juga salah.

## RDI05.02 — Aljabar Boolean sebagai aljabar himpunan bit

### Mengubah himpunan menjadi mask secara tepat

Misalkan semesta berhingga $U=\{0,\ldots,w-1\}$. Setiap subset $A\subseteq U$ mempunyai mask $\chi_A$ dengan bit i bernilai 1 bila i anggota A.

Pemetaan A→χ_A adalah bijeksi. Inversnya: ambil seluruh indeks dengan bit 1.

Operasi himpunan berhubungan tepat dengan operasi bitwise:

```math
\begin{aligned}
\chi_{A\cap B}&=\chi_A\land\chi_B,\\
\chi_{A\cup B}&=\chi_A\lor\chi_B,\\
\chi_{U\setminus A}&=\neg\chi_A,\\
\chi_{A\triangle B}&=\chi_A\oplus\chi_B.
\end{aligned}
```

Segitiga Δ menandai symmetric difference (beda simetris), yakni unsur yang berada pada tepat salah satu himpunan.

Bukti kesetaraan pertama: untuk setiap indeks i, i berada dalam irisan iff berada dalam A dan B. Ini tepat definisi AND. Karena berlaku semua indeks, kedua mask sama. Tiga operasi lain dibuktikan dengan argumen keanggotaan masing-masing.

Kita memperoleh isomorfisme aljabar: bukan hanya banyak elemen sama, tetapi juga setiap operasi yang disebutkan dipertahankan ketika berpindah representasi.

Contoh w=6, A={0,2,5}, B={1,2,4}.

```text
A = 100101
B = 010110
```

Irisan {2} menjadi 000100. Gabungan {0,1,2,4,5} menjadi 110111. Beda simetris {0,1,4,5} menjadi 110011.

Kemunculan bit 0 pada x tidak berarti indeksnya tidak ada di semesta. Ia hanya berarti indeks tidak berada pada subset A. Komplemen selalu bergantung pada semesta dan lebar.

### Hukum Boolean dan pembuktian dengan bit

Nama Boolean berasal dari George Boole, pengembang aljabar logika. Hukum yang sudah dikenal dalam logika proposisi berlaku juga posisi demi posisi pada mask.

| Hukum | Bentuk pada kata |
|---|---|
| Komutatif | $A\land B=B\land A$ |
| Asosiatif | $(A\lor B)\lor C=A\lor(B\lor C)$ |
| Idempoten | $A\land A=A$, $A\lor A=A$ |
| Identitas (AND) | $A\land\mathbf{1}=A$ |
| Identitas (OR) | $A\lor\mathbf{0}=A$ |
| Komplemen | $A\land\neg A=\mathbf{0}$, $A\lor\neg A=\mathbf{1}$ |
| Absorpsi | $A\lor(A\land B)=A$ |
| Distribusi | $A\land(B\lor C)=(A\land B)\lor(A\land C)$ |

$\mathbf{1}$ berarti kata berisi semua bit 1, bukan nilai angka 1 kecuali pada lebar satu. $\mathbf{0}$ berarti kata seluruh nol.

Hukum dual diperoleh dengan menukar AND/OR dan seluruh satu/seluruh nol (serta menjaga aturan komplemen sesuai identitas). Misalnya dual absorpsi di atas adalah $A\land(A\lor B)=A$.

Hukum De Morgan:

```math
\neg(A\land B)=\neg A\lor\neg B,\qquad
\neg(A\lor B)=\neg A\land\neg B.
```

Bukti posisi: bila bit A dan B dua-duanya 1, negasi AND bernilai 0; jika tidak, salah satu negasi bernilai 1. Maka ruas kiri pertama sama dengan ruas kanan. Hukum kedua dapat dibuktikan dengan cara serupa atau melalui dual.

Konsep dualitas bukan sama dengan operasi membalik seluruh bit di dalam nilai tanpa menyesuaikan operator. Perubahan bentuk ekspresi harus mempertahankan hubungan aljabarnya.

### XOR, aljabar modulo dua dan keterbatasan analogi

Untuk bit, operasi XOR sama dengan jumlah dalam lapangan $\mathbb F_2$, sedangkan AND sama dengan perkalian dalam lapangan tersebut. Maka pada kata lebar w, bila kita menafsirkan setiap bit secara terpisah, XOR dan AND juga membentuk operasi koordinat.

Identitas:

```math
A\oplus A=\mathbf0,\quad
A\oplus\mathbf0=A,\quad
(A\oplus B)\oplus B=A.
```

Selain itu AND berdistribusi atas XOR karena pada setiap koordinat perkalian modulo 2 mendistribusikan penjumlahan.

Tetapi penjumlahan biasa modulo $2^w$ tidak bekerja terpisah pada koordinat. Jadi dari fakta XOR adalah tambah modulo dua per bit, kita tidak boleh menyimpulkan bahwa XOR kata sama dengan tambah modulo $2^w$.

Perbedaan ini akan digunakan dalam kode koreksi galat: penjumlahan antarvektor kode biner memakai XOR, bukan aritmetika bilangan bulat dengan carry.

### Predikat himpunan menggunakan mask

Subset $A\subseteq B$ jika dan hanya jika $A\cap B=A$, sehingga representasinya memenuhi $a\land b=a$.

Himpunan A,B lepas jika dan hanya jika $a\land b=0$.

Beda $A\setminus B$ direpresentasikan $a\land\neg b$.

Contoh: mask izin diperlukan m=00101101, mask izin tersedia x=10111101. Apakah seluruh izin yang diminta tersedia? Hitung x AND m =00101101, tepat m; semua izin tersedia. Jika x=10111001, hasil 00101001 berbeda, bit posisi 2 tidak terpenuhi.

Mask ini hanya contoh himpunan abstrak. Sistem izin produksi memiliki aturan komposisi akses, konteks, dan identitas yang lebih luas daripada sekadar pengujian mask.

### Identitas menghapus bit satu paling rendah

Untuk $x>0$ unsigned, bit 1 terendah terletak pada posisi j. Pola bit rendahnya adalah 1 di posisi j diikuti j nol. Pada x−1, posisi j menjadi 0 dan semua posisi di bawahnya menjadi 1, posisi lebih tinggi tidak berubah.

Maka

```math
x\land(x-1)
```

menghapus tepat bit 1 paling rendah dan mempertahankan seluruh bit 1 yang lebih tinggi.

Contoh x=10110000 (176); x−1=10101111 (175); AND=10100000. Ulangi identitas sampai x nol: jumlah iterasi tepat bobot bit 1 awal.

Untuk x>0, x adalah pangkat dua jika dan hanya jika $x\land(x-1)=0$. Karena x mempunyai tepat satu bit 1 bila dan hanya bila menghapus bit 1 terendah membuatnya nol. Kondisi x>0 penting: nol tidak mewakili pangkat dua, meskipun formula pada matematika dengan interpretasi modulo tertentu dapat memberi nol juga.

Dalam model komputasi word-RAM (kata lebar tetap, operasi dasar dihitung sebagai satu langkah abstrak), prosedur penghapusan iteratif membutuhkan sejumlah operasi yang sebanding dengan banyak bit 1. Ini bukan pengukuran waktu nyata; instruksi khusus popcount, biaya loop, lebar kata, dan mikroarsitektur dapat mengubah analisis implementasi.

### Jembatan historis ke rangkaian relai

Pada K9, Shannon 1938 §II reprint pp472–476, aljabar Boolean dipakai untuk menganalisis rangkaian sakelar dua-terminal. Ia memilih konvensi *hindrance* (hambatan abstrak): 1 berarti jalur terbuka dan 0 berarti jalur tertutup.

Dalam konvensi itu, rangkaian seri terbuka bila minimal salah satu sakelar terbuka, sehingga operasi seri berkorespondensi OR; rangkaian paralel terbuka bila kedua cabang terbuka, sehingga operasi paralel berkorespondensi AND.

Jika yang dikodekan justru 'terhubung' dengan 1, interpretasi menjadi seri = AND, paralel = OR.

Kedua sistem konsisten dengan hukum De Morgan melalui perubahan konvensi. Jangan menyimpulkan seri secara universal berarti AND tanpa menyatakan apa yang dikodekan dengan 1.

Sumber p476 memiliki notasi absorpsi dual (15b) yang tercetak dengan tanda plus alih-alih kesetaraan, sedangkan bentuk benar $X(X+Y)=X$. Kita gunakan bentuk yang diperiksa langsung pada setiap bit. Ini contoh alasan membaca dan memverifikasi formula, bukan menyalinnya otomatis.

## RDI05.03 — Tabel kebenaran, sintesis dan batas penyederhanaan

### Dari spesifikasi ke fungsi bit

Sintesis berasal dari Yunani *synthesis*, menyatukan. Di sini artinya membangun ekspresi operasi Boolean yang memenuhi spesifikasi input-output.

Sebuah fungsi $f:\{0,1\}^n\to\{0,1\}$ memberikan tepat satu output pada setiap tuple input. Tabel lengkapnya mempunyai $2^n$ baris. Jika fungsi memiliki k bit output, ada k kolom keluaran; kita dapat mensintesis tiap kolom atau mencari subekspresi yang dapat dipakai bersama.

Kita tidak belajar ulang sekadar bagaimana mengisi tabel kebenaran PCO. Pertanyaannya sekarang: bagaimana menghasilkan ekspresi *dari* tabel, membuktikan ekspresi itu sama fungsi, dan menilai biaya bentuk yang berbeda.

### Bentuk jumlah hasil kali (DNF/SOP)

Untuk setiap baris input yang membuat f=1, buat sebuah minterm, yaitu AND dari seluruh literal (variabel atau negasinya) yang tepat benar pada baris tersebut.

Contoh: tiga input a,b,c. Output 1 tepat pada 001,011,111.

- Baris 001: $(\neg a)\land(\neg b)\land c$.
- Baris 011: $(\neg a)\land b\land c$.
- Baris 111: $a\land b\land c$.

Minterm benar tepat di baris asalnya karena setiap literal memaksa satu komponen. Gabungkan ketiganya dengan OR.

```math
f=(\neg a\land\neg b\land c)
\lor(\neg a\land b\land c)
\lor(a\land b\land c).
```

Ini disjunctive normal form (DNF), atau *sum of products* (SOP). Kata sum dan product merujuk OR dan AND Boolean, bukan penjumlahan dan perkalian numerik biasa.

Sederhanakan dua suku pertama:

```math
(\neg a\land c)\land(\neg b\lor b)
=\neg a\land c.
```

Maka $f=(\neg a\land c)\lor(a\land b\land c)$, lalu faktorisasi $c\land(\neg a\lor(a\land b))$. Menggunakan distribusi OR atas AND, $\neg a\lor(a\land b)=(\neg a\lor a)\land(\neg a\lor b)=\neg a\lor b$. Akhirnya

```math
f=c\land(\neg a\lor b).
```

Fungsi tetap benar hanya pada tiga baris yang ditentukan.

### Bentuk hasil kali jumlah (CNF/POS)

Untuk setiap baris f=0, buat maxterm, yaitu OR literal yang salah tepat pada baris tersebut. Bila nilai a pada baris nol adalah 1, literal yang membuat OR tetap salah adalah negasi a. Bila nilai a adalah 0, gunakan a.

Contoh f salah pada 10 dan 11, benar pada 00 dan 01. Dua maxterm untuk baris salah:

- Untuk 10: $\neg a\lor b$.
- Untuk 11: $\neg a\lor\neg b$.

AND keduanya, lalu distribusi memberi $\neg a\lor(b\land\neg b)=\neg a$.

DNF dan CNF kanonik selalu dapat dibangun dari tabel. Jika semua output nol, OR kosong ditafsirkan 0; semua output satu, AND kosong ditafsirkan 1. Ini menghindari kasus khusus yang membingungkan.

Dalam banyak bidang, CNF juga berarti bentuk klausa pada teori logika. Di sini kita menggunakannya untuk implementasi fungsi bit, bukan membahas ulang reduksi SAT.

### Dekomposisi Shannon

Untuk memisahkan fungsi menurut nilai satu bit a, definisikan fungsi sisa $f_0(\mathbf{x})=f(0,\mathbf{x})$ dan $f_1(\mathbf{x})=f(1,\mathbf{x})$.

Maka

```math
f(a,\mathbf{x})
=(\neg a\land f_0(\mathbf{x}))
\lor(a\land f_1(\mathbf{x})).
```

Cek a=0: suku pertama aktif, suku kedua nol. Cek a=1: sebaliknya. Bentuk dual yang benar adalah

```math
f=(a\lor f_0)\land(\neg a\lor f_1).
```

Ini dekomposisi Shannon (K9 §II p475). Dengan memilih bit selanjutnya, operasi dapat diulang hingga semua fungsi sisa konstanta 0 atau 1. Ini memberikan metode sintesis alternatif untuk DNF dan CNF.

Perhatikan analogi Taylor yang disebut sumber p475 tidak memerlukan pembuktian analitik di sini; Boolean hanya mempunyai dua nilai. Sumber menyatakan semua fungsi dengan turunan kontinu dapat diekspansi Taylor, yang terlalu luas (seperti contoh fungsi datar di Kalkulus II). Dekomposisi Shannon tetap sah berdasarkan dua kasus bit, terlepas dari analogi tersebut.

### Basis gerbang lengkap dan bentuk ekuivalen

Sebuah operasi NAND berarti NOT(AND), dan NOR berarti NOT(OR).

Dengan hanya NAND, kita dapat membentuk:

```math
\begin{aligned}
\neg a&=\operatorname{NAND}(a,a),\\
a\land b&=\operatorname{NAND}(t,t),\quad
t=\operatorname{NAND}(a,b),\\
a\lor b&=\operatorname{NAND}(\neg a,\neg b).
\end{aligned}
```

Karena AND, OR, NOT dapat membentuk DNF untuk fungsi sebarang, NAND saja cukup secara ekspresivitas. Untuk NOR, konstruksi dual berlaku.

Kelengkapan ekspresif tidak berarti setiap rangkaian NAND memiliki jumlah gerbang, kedalaman, atau energi yang paling kecil. Bentuk ekspresi dapat diubah tanpa mengubah fungsi, namun biaya implementasi bisa berubah.

### Penyederhanaan dan model biaya

Misalkan sebuah fungsi dua keluaran memerlukan

```math
f_1=(a\land b)\lor c,\qquad
f_2=(a\land b)\lor d.
```

Jika dihitung terpisah, subekspresi a AND b dibuat dua kali. Jika tersedia model rangkaian dengan fan-out yang mengizinkan satu hasil dipakai lebih dari sekali, buat t=a AND b, lalu dua OR. Jumlah operasi gerbang berbeda dapat berkurang.

Kita dapat mengukur:

- Jumlah literal dalam formula.
- Jumlah gerbang dengan basis yang ditentukan.
- Kedalaman jalur ketergantungan terpanjang.
- Jumlah keluaran yang dihasilkan.

Ukuran tersebut tidak identik. Sebuah pohon formula berbeda dari DAG (graf berarah asiklik) yang berbagi subekspresi. Misalnya sebuah formula dengan sembilan kemunculan variabel dapat mempunyai rangkaian bersama yang lebih kecil.

Untuk n masukan, tabel lengkap 2^n baris. Menulis DNF kanonik dari semua baris positif dapat membutuhkan hingga $n2^n$ literal. Bentuk itu menjamin kebenaran, bukan minimalitas.

Argumen keterbatasan: fungsi parity n-bit benar pada setiap input yang mempunyai jumlah 1 ganjil. Mengubah satu input selalu mengubah parity. Jika sebuah suku AND dalam DNF benar pada suatu input parity 1 tetapi tidak menyebut satu variabel, kita dapat membalik variabel tersebut dan suku tetap benar, walaupun parity menjadi 0. Maka setiap suku sah DNF harus memaksa seluruh n variabel, dan hanya dapat menutupi satu baris.

Ada $2^{n-1}$ baris dengan parity 1 (toggle bit terakhir memberi bijeksi genap/ganjil), sehingga DNF untuk parity memerlukan minimal $2^{n-1}$ minterm. Sebaliknya rantai XOR n input membutuhkan n−1 operasi XOR; pohon XOR seimbang mempunyai kedalaman sekitar $\lceil\log_2 n\rceil$. Ini contoh nyata bahwa bentuk normal dapat jauh lebih besar daripada basis operasi lain.

### Half adder dan full adder

Adder berarti penjumlah. Half adder menerima dua bit a,b dan menghasilkan bit sum s serta carry c, dengan makna bilangan $a+b=s+2c$. Karena a,b hanya 0 atau 1, kita dapat memeriksa empat baris:

| a | b | s | c |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Maka $s=a\oplus b$, $c=a\land b$.

Full adder juga menerima carry masuk k. Ia menghasilkan

```math
s=a\oplus b\oplus k,\qquad
c=(a\land b)\lor(k\land(a\oplus b)).
```

Bukti: half adder pertama memberi $a+b=p+2u$, dengan p=a XOR b, u=a AND b. Half adder kedua memberi $p+k=s+2v$, dengan v=p AND k. Maka $a+b+k=s+2(u+v)$. U dan v tidak mungkin keduanya satu karena u=1 mengimplikasikan p=0. Karena itu $u+v=u\lor v=c$. Identitas bilangan terbukti.

Bentuk carry ekuivalen adalah majority $(a\land b)\lor(a\land k)\lor(b\land k)$, karena carry harus 1 iff sekurang-kurangnya dua dari tiga masukan satu. Ini fungsi logis, bukan mayoritas probabilistik.

### Menyusun penjumlahan banyak bit

Untuk dua kata w-bit, tetapkan carry awal $c_0=0$. Pada posisi i,

```math
s_i=a_i\oplus b_i\oplus c_i,\qquad
c_{i+1}=(a_i\land b_i)\lor((a_i\oplus b_i)\land c_i).
```

Final carry $c_w$ menjadi bit w hasil penuh. Jika hasil tetap w-bit unsigned, $c_w$ dibuang (hasil modulo $2^w$).

Bukti penjumlahan penuh: dari identitas full adder di tiap posisi,

```math
2^i(a_i+b_i+c_i)=2^is_i+2^{i+1}c_{i+1}.
```

Jumlahkan untuk i=0,...,w−1. Suku carry interior saling batal. Karena c0=0, hasil

```math
\operatorname{val}_u(a)+\operatorname{val}_u(b)
=\operatorname{val}_u(s)+2^wc_w.
```

Dengan carry awal 1, persamaan penuh menambahkan 1 pada ruas kiri.

Contoh 1011 (11) + 0110 (6) menghasilkan 10001 (17). Pada lebar empat hanya bagian rendah 0001 (1), final carry 1. XOR kedua kata 1101 (13), bukan jumlah penuh maupun bagian rendah.

Model ripple-carry mengalirkan carry dari satu posisi ke berikutnya. Jika setiap operasi bit biner bernilai satu gerbang abstrak, full adder dengan subekspresi p dipakai bersama mempunyai dua XOR, dua AND, satu OR. Untuk w tahap, jumlah gerbang $O(w)$ dan rantai carry terdalam $O(w)$. Itu belum berarti hardware nyata mempunyai biaya detik yang sama.

K6 Problems 3.5–3.6 pp63–65 membahas generalisasi adder dan penyusunan dengan prekomputasi. Sebagai alternatif matematik, definisikan $g_i=a_i\land b_i$, $p_i=a_i\oplus b_i$, lalu carry berikut $g_i\lor(p_i\land c_i)$.

Gabungan dua rentang carry dapat diringkas sebagai pasangan $(G,P)$ yang memetakan carry masuk c ke $G\lor(P\land c)$. Jika rentang bawah memiliki pasangan $(G_1,P_1)$ dan rentang atas $(G_2,P_2)$, komposisinya

```math
(G_2\lor(P_2\land G_1),\ P_2\land P_1).
```

Buktikan dengan substitusi c ke fungsi bawah, lalu hasil ke fungsi atas dan distribusikan. Karena berasal dari komposisi fungsi, operasi ini asosiatif. Pohon penggabungan seimbang bisa menghitung carry akhir dengan kedalaman $O(\log w)$ dalam model gerbang berbatas fan-in; jaringan prefix menghitung semua carry memakai hasil antar-rentang. Biaya jumlah gerbang dan pengkabelan bergantung pada desain. Perbedaan work dan kedalaman tidak boleh dipadatkan menjadi pernyataan mutlak bahwa semua mesin dua kali/eksponensial lebih cepat.

Detail arsitektur adder dan pengukuran fisik disimpan untuk domain arsitektur komputer.

## RDI05.04 — Kode Gray dan jarak transisi

### Mengapa urutan biner tidak selalu cocok?

Dalam kode biner biasa dengan empat bit, dari angka 7 ke 8 terjadi

```text
0111 -> 1000
```

Empat bit berubah. Jika kita hanya ingin representasi urutan nilai yang sedikit berbeda pada posisi bit, ini bukan urutan terbaik.

Kode Gray adalah pengodean yang mengurutkan pattern bit sehingga dua nilai berurutan berbeda pada satu posisi. Nama berasal dari Frank Gray. Kita fokus pada binary-reflected Gray code (BRGC). Sumber K27 adalah slide kuliah Princeton COS226 yang benar-benar menyediakan konstruksi tersebut; makalah atau paten asli Gray tidak diklaim dibaca penuh.

Untuk BRGC tiga bit, urutan adalah

| Nilai | Biner biasa | Gray |
|---:|---|---|
| 0 | 000 | 000 |
| 1 | 001 | 001 |
| 2 | 010 | 011 |
| 3 | 011 | 010 |
| 4 | 100 | 110 |
| 5 | 101 | 111 |
| 6 | 110 | 101 |
| 7 | 111 | 100 |

Pindah dari 3 ke 4 dalam Gray mengubah 010→110, satu bit. Angka yang diwakili tetap berurutan, tetapi interpreting pola Gray sebagai bilangan unsigned biasa tidak memberi nilai semula. Diperlukan decoder Gray.

### Konstruksi refleksi dan sifat siklik

Mulai urutan satu bit $G_1=(0,1)$. Untuk membangun $G_w$:

- Ambil $G_{w-1}$ dan tambahkan prefiks 0 pada setiap kode.
- Ambil $G_{w-1}$ dengan urutan dibalik dan tambahkan prefiks 1.
- Sambung keduanya.

Semua $2^w$ kode berbeda: dua bagian memiliki prefiks berbeda; dalam setiap bagian tidak ada duplikasi menurut langkah induktif.

Di dalam setiap bagian, kode bertetangga berbeda satu bit dari sifat induktif. Di sambungan, pola bawah pada kode terakhir bagian 0 sama dengan pola bawah kode pertama bagian 1 (karena urutan dibalik), sehingga hanya prefiks berubah. Pada sambungan melingkar dari kode terakhir bagian 1 ke kode pertama bagian 0, pola bawah juga sama (kode pertama dari urutan lama). Maka jarak satu juga berlaku secara siklik.

Bukti ini berlaku setiap w≥1. Untuk w=0, hanya ada satu kata kosong; tidak ada dua kode berbeda yang harus bertetangga.

Princeton K27 slides 30–32 menggunakan refleksi untuk menghasilkan seluruh subset sehingga hanya satu elemen yang berubah per langkah. Ini mengilustrasikan bahwa Gray bukan bilangan acak, melainkan urutan terstruktur yang dapat dibuktikan.

### Pengodean langsung dengan XOR dan shift

Untuk bilangan x dalam rentang $0\le x<2^w$, Gray dapat dihitung melalui

```math
g=x\oplus\operatorname{shr}_w(x,1).
```

Pandang bit-bit:

```math
g_{w-1}=x_{w-1},\qquad
g_i=x_{i+1}\oplus x_i\quad (0\le i<w-1).
```

Contoh x=13, biner 1101 pada lebar empat. Geser kanan menjadi 0110. XOR 1011, yaitu kode Gray dari 13.

Mengapa ini sama dengan konstruksi refleksi?

Separuh awal x memiliki bit paling tinggi 0; bit Gray tertinggi 0 dan pola sisanya persis Gray dari w−1 bit bawah. Separuh kedua x memiliki bit atas 1. Pada bit Gray tepat di bawah prefiks, 1 di-XOR dengan bit tertinggi dari bagian bawah; bit Gray lainnya mengikuti hubungan yang sama dengan bagian bawah. Ini sama dengan mengodekan komplemen bit bagian bawah, karena untuk dua bit bertetangga, membalik keduanya tidak mengubah XOR, sedangkan bit paling tinggi bagian bawah berubah. Komplemen bagian bawah bernilai $2^{w-1}-1-u$ ketika u bertambah; urutan tersebut persis refleksi. Dengan induksi dari w=1, rumus XOR sama dengan BRGC.

Bukti tetangga langsung: bila x kurang dari $2^w-1$, penambahan satu mengubah semua bit 1 rendah berturutan menjadi nol dan bit nol pertama berikutnya menjadi satu. Jadi $d=x\oplus(x+1)$ berisi blok 1 dari indeks 0 sampai j, dengan j jumlah bit 1 berturutan di ujung rendah. Selisih Gray

```math
g(x)\oplus g(x+1)=d\oplus(d\gg1)
```

hanya satu bit 1 pada indeks j karena semua bit 1 rendah lain saling membatalkan. Pada wrap-around x dari seluruh 1 ke 0, g(x) hanya memiliki bit tertinggi satu dan g(0) nol, jadi juga satu perubahan.

### Decoder Gray

Karena $g_{w-1}=x_{w-1}$, kita dapat memulihkan bit asli dari yang paling tinggi ke rendah:

```math
x_{w-1}=g_{w-1},\qquad
x_i=g_i\oplus x_{i+1}.
```

Secara eksplisit, setiap bit biner adalah XOR prefix dari semua bit Gray pada indeks i sampai w−1.

Kita dapat menuliskannya pada kata:

```math
x=g\oplus(g\gg1)\oplus\cdots\oplus(g\gg(w-1)).
```

Bukti: di posisi i, semua suku shift mengambil g_i,g_{i+1},...,g_{w-1}. Substitusi relasi g dengan x membuat bit-bit tengah muncul dua kali dan saling membatalkan, menyisakan x_i.

Contoh g=1011. Bit biner dari kiri: 1, $1\oplus0=1$, $1\oplus1=0$, $0\oplus1=1$; hasil 1101, yakni 13.

Ada bentuk yang lebih cepat dalam model operasi kata: mulai x=g, lakukan $x\leftarrow x\oplus(x\gg1)$ kemudian shift 2, 4, 8, ... selama kurang dari w. Setelah shift 1, tiap posisi telah menyimpan XOR dua bit asal. Setelah shift 2, dua blok ukuran dua digabungkan, sehingga empat bit asal. Induksi menunjukkan setelah tahap shift $2^j$ akumulasi mencakup sampai $2^{j+1}$ bit. Ketika rentang mencakup w, seluruh prefix tersedia. Jumlah tahap $O(\log w)$ dalam model perkataan; tidak berarti konstanta waktu fisik.

### Menggunakan Gray untuk subset berubah satu demi satu

Misalkan subset posisi 0..w−1 dikodekan sebagai mask. Dalam urutan Gray, transisi antara dua subset bertetangga mengubah satu keanggotaan. Jika setiap elemen mempunyai bobot, jumlah bobot subset dapat diperbarui dengan menambah atau mengurangi satu bobot alih-alih menghitung ulang seluruh subset.

Namun jumlah subset yang harus diperiksa masih $2^w$. Gray mengurangi jumlah perubahan tiap langkah, bukan jumlah objek yang dienumerasi. Jika sebuah algoritma membutuhkan semua subset, kompleksitas eksponensial dalam jumlah subset tidak hilang.

Jangan juga menyimpulkan bahwa BRGC meningkatkan semua bentuk deteksi galat. Setiap kata w-bit muncul sebagai suatu kode Gray. Jika satu bit di balik, hasil masih kode Gray valid bagi angka lain. Jarak minimum dari seluruh codebook Gray adalah satu, sehingga ia tidak menangkap kesalahan satu bit secara umum.

Gray memperkecil jarak Hamming **antara nilai bertetangga dalam urutan**, bukan memperbesar jarak minimum antara kode yang mungkin.

Sebagai contoh g(0)=0000 dan g(15)=1000 hanya berbeda satu bit karena adjacency siklik, tetapi bilangan biasa 0 dan 15 berbeda jauh. Jadi satu kesalahan bit bisa menyebabkan perubahan nilai yang besar.

Penggunaan Gray pada sensor posisi dijelaskan di K27 sebagai alasan struktur transisi satu bit menarik. Ini bukan jaminan bahwa sensor fisik selalu bebas galat atau perpindahan beruntun tidak pernah tumpang tindih; klaim tersebut memerlukan model waktu, sinkronisasi, dan pengukuran tersendiri.

## Latihan bertingkat

Untuk seluruh operasi kata, nyatakan lebar. Pada pergeseran yang tidak diberi spesifikasi ISA, gunakan model matematika.

### Tingkat A — Operasi kata dan mask

**1.** Hitung AND, OR dan XOR antara 0110 dan 1011, lebar 4.

**2.** Hitung NOT 001101 pada lebar 6. Hitung nilai unsigned hasilnya.

**3.** Bandingkan NOT dari nilai unsigned 3 jika lebar 4 dan lebar 8.

**4.** Hitung XOR dan jumlah modulo 16 dari 0111 dan 0011. Apakah sama?

**5.** Pada lebar 8, hitung 11010011 geser kiri logis 3 dan kanan logis 3.

**6.** Tafsirkan kata soal 5 sebagai komplemen dua dan geser aritmetis kanan 3. Hitung nilai signed.

**7.** Rotasi kiri dua posisi pada kata empat bit 1101. Bandingkan shift kiri logis.

**8.** Dalam RV32I, jumlah shift diperoleh dari lima bit rendah register jumlah geser. Berapa jumlah aktual jika register memuat nilai 35? Bandingkan model pergeseran total pada kata 32 bit.

**9.** Uji apakah bit 3 aktif pada 10110010, lebar 8. Beri mask dan hasil AND.

**10.** Pada kata soal 9, tetapkan bit 0, hapus bit 5, dan balik bit 7 (ketiga operasi independen pada kata asal).

**11.** Untuk mask m=01000101 dan x=11001001, apakah ada bit mask aktif? Apakah semua bit mask aktif?

**12.** Ekstrak field panjang 3 mulai offset 3 dari 11010110.

**13.** Ganti field s=2,k=4 pada 11010110 dengan nilai 3. Tunjukkan mask dan hasil.

**14.** Pada soal 13, bagaimana bila nilai baru 16? Jelaskan kebijakan yang berbeda.

**15.** Empat bit hasil berasal dari dua bit rendah suatu kata 8-bit dan dua bit tinggi. Dua bit tinggi ditempatkan sebagai bit 3 dan 2 hasil. Ambil field dari x=10111001.

**16.** Pada lebar 8, tentukan mask field untuk s=0,k=8. Mengapa rumus matematis sah tetapi ekspresi shift dalam implementasi harus diperiksa?

### Tingkat B — Representasi himpunan

Gunakan semesta indeks 0..5 dan mask dibaca paling kanan indeks 0.

**17.** Untuk A={1,2,4}, B={0,2,5}, tulis mask, irisan, gabungan, dan beda simetris.

**18.** Hitung mask komplemen A dari soal 17; jelaskan arti bit 1.

**19.** Bagaimana membuktikan representasi mask dan himpunan berhingga saling membalik?

**20.** Buktikan absorpsi $A\land(A\lor B)=A$ dengan operasi himpunan.

**21.** Hitung dua ruas De Morgan untuk kata A=001101, B=101011 pada lebar enam.

**22.** Periksa apakah subset mask 000101 dimuat dalam mask 011011.

**23.** Periksa apakah A=100010 dan B=010101 saling lepas.

**24.** Jelaskan perbedaan $\mathbf1$ sebagai identitas AND dan angka unsigned 1 pada lebar 8.

**25.** Hitung 11010000 AND (11010000−1). Ulangi sampai nol; berapa bobot Hamming awal?

**26.** Tentukan apakah unsigned 64 dan 72 pada lebar 8 merupakan pangkat dua melalui uji bit.

**27.** Buktikan identitas $(A\oplus B)\oplus B=A$ pada setiap posisi.

**28.** Dalam konvensi Shannon '1 = jalur terbuka', apakah dua kontak seri dengan hambatan x=0,y=1 memberi hasil 0 atau 1? Bagaimana dua kontak paralel?

### Tingkat C — Sintesis

**29.** Fungsi dua input a,b bernilai 1 tepat pada 01 dan 10. Tulis DNF kanonik dan kenali operator ringkas.

**30.** Fungsi dua input bernilai 0 tepat pada 00 dan 11. Tulis CNF kanonik.

**31.** Fungsi tiga input a,b,c benar pada 100,101,110,111. Tulis ekspresi sederhana dan jelaskan melalui minterm.

**32.** Tulis DNF untuk fungsi benar pada 000,011,110. Apakah jumlah tiga minterm tersebut dapat langsung disatukan menjadi satu minterm yang menghapus variabel? Beri alasan.

**33.** Buktikan dekomposisi Shannon dengan kasus a=0 dan a=1.

**34.** Gunakan dekomposisi Shannon terhadap a pada $f=(a\land b)\lor(\neg a\land c)$. Tentukan f0,f1.

**35.** Bentuk operator NOT dan OR menggunakan hanya NAND, dan jelaskan verifikasi.

**36.** Bentuk operator AND dengan hanya NOR.

**37.** Mengapa DNF parity 4 input memerlukan delapan minterm? Bandingkan dengan rantai XOR.

**38.** Yang dioptimalkan adalah banyak gerbang dengan subekspresi bersama. Dua keluaran $f_1=(a\land b)\lor c$ dan $f_2=(a\land b)\lor d$. Hitung jumlah gerbang abstrak jika dihitung terpisah dan jika berbagi subekspresi.

**39.** Tentukan keluaran half adder untuk a=1,b=1. Berikan relasi numerik.

**40.** Full adder a=1,b=0,c_in=1 memberikan sum dan carry apa?

**41.** Jumlahkan 1101 dan 0101 menggunakan carry per kolom. Tunjukkan hasil penuh serta bagian rendah.

**42.** Dalam model pasangan ringkasan carry, komposisikan rentang bawah (G1,P1)=(0,1) dan atas (G2,P2)=(1,0). Beri carry keluaran untuk kedua carry masuk.

### Tingkat D — Gray

**43.** Buat seluruh urutan Gray dua bit dengan konstruksi refleksi, dan periksa sifat siklik.

**44.** Enkode 10 menjadi Gray lebar 4 dengan rumus XOR-shift.

**45.** Dekode Gray 1110 menjadi biner lebar 4 dan nilai unsigned.

**46.** Enkode dua nilai 7 dan 8 ke Gray lebar 4, hitung posisi yang berubah.

**47.** Buktikan bahwa pada urutan BRGC w-bit, nilai terakhir dan awal berbeda tepat satu bit untuk w≥1.

**48.** Bandingkan Hamming distance antara biner 0111→1000 dan Gray dari angka yang sama.

**49.** Jelaskan mengapa perubahan satu bit pada kode Gray tidak selalu terdeteksi sebagai kesalahan, dengan contoh konkret.

**50.** Jika memakai urutan Gray untuk mengunjungi seluruh subset 12 elemen dan menyimpan suatu jumlah bobot, berapa banyak subset dikunjungi dan berapa perubahan elemen pada setiap transisi? Apakah kompleksitas enumerasi jumlah objek turun dari eksponensial?

## Evaluasi bab

Setiap butir 4 poin: 1 definisi/model, 2 langkah dan bukti, 1 hasil. Target 32/40 dan minimal 3 poin pada E2, E3, E6, E9.

**E1.** Ambil x=10101101 lebar 8. Hitung shift kanan logis dua, shift kanan aritmetis dua, dan rotasi kiri dua. Jelaskan nilai signed hasil aritmetis.

**E2.** Buktikan formula penggantian field dengan mask, kemudian ganti field k=3,s=1 pada 11100101 dengan 010 dan verifikasi bit lain tidak berubah. Bahas nilai baru 8.

**E3.** Buktikan bijeksi mask subset dan pelestarian irisan, gabungan, komplemen dan XOR. Jelaskan peran lebar kata.

**E4.** Untuk x=10101000, lakukan penghapusan bit 1 terendah berulang, lalu buktikan mengapa hasil nol setelah sejumlah langkah sama dengan bobot awal.

**E5.** Fungsi tiga input bernilai 1 pada 010,011,110,111. Bentuk DNF kanonik dan sederhanakan. Berikan dekomposisi Shannon terhadap a.

**E6.** Buktikan batas DNF parity n-input dan bandingkan dengan jaringan XOR seimbang berdasarkan jumlah gerbang dan kedalaman, bukan latency hardware.

**E7.** Tunjukkan formula full adder melalui dua half adder dan buktikan identitas jumlah w-bit lewat pembatalan carry.

**E8.** Jumlahkan dua kata 8-bit 01011111 dan 10100101, tuliskan carry akhir, bagian rendah, dan perbedaan terhadap XOR.

**E9.** Buktikan konstruksi refleksi BRGC serta hubungan rumus XOR-shift (dengan decoder pembalikan prefix). Enkode angka 11 dan dekode ulang.

**E10.** Jelaskan perbedaan Gray sebagai kode transisi dan kode koreksi/deteksi galat. Berikan contoh satu perubahan bit Gray yang menyebabkan nilai angka jauh berubah.

## Pembahasan latihan

### Tingkat A

**1.** AND 0010, OR 1111, XOR 1101. Periksa posisi sejajar pada pasangan.

**2.** NOT memberi 110010, nilainya $32+16+2=50$. Atau $2^6-1-13=50$.

**3.** Pada lebar 4, 0011→1100, nilai 12; pada lebar 8, 00000011→11111100, nilai 252. Lebar menentukan jumlah bit yang dibalik.

**4.** XOR 0111 dengan 0011 =0100 (4). Jumlah 7+3 modulo 16 =10 =1010. Tidak sama karena carry.

**5.** Geser kiri tiga: 10011000; geser kanan logis tiga: 00011010. Pada geser kiri bit atas yang keluar dibuang; pada geser kanan logis tiga posisi atas diisi nol.

**6.** 11010011 adalah $211-256=-45$. Geser kanan aritmetis tiga memberi 11111010, nilai −6, yaitu $\lfloor-45/8\rfloor$. Bukan pembulatan ke nol.

**7.** Rotasi 1101 ke kiri 2 menghasilkan 0111, karena dua bit yang keluar (11) kembali ke kanan. Shift logis kiri 2 menghasilkan 0100. Operasinya berbeda.

**8.** 35 mempunyai lima bit rendah bernilai 3, sehingga jumlah aktual RV32I=3. Model pergeseran logis total pada kata 32 bit yang didefinisikan s≥w sebagai nol akan menghasilkan nol ketika s=35. Karena itu aturan ISA tidak boleh disimpulkan dari model total tersebut.

**9.** Bit 3 mask 00001000. AND dengan 10110010 memberi 00000000, maka bit tidak aktif.

**10.** Tetapkan bit 0 memberi 10110011. Hapus bit 5 (mask komplemen 11011111) memberi 10010010. Balik bit 7 dengan XOR 10000000 memberi 00110010.

**11.** AND =01000001. Non-nol berarti ada bit yang diminta aktif. Tetapi hasil berbeda dari m=01000101 karena bit 2 tidak aktif; tidak semua aktif.

**12.** Shift kanan tiga memberi 00011010. AND 00000111 memberi 00000010. Isi field nilai 2 (010).

**13.** s=2,k=4 memberi mask 00111100, komplemen 11000011. Kosongkan x menjadi 11000010; v=3 bergeser dua menjadi 00001100. OR memberi 11001110. Pemeriksaan: shift dua, mask 1111, hasil 0011 (3).

**14.** Field empat bit hanya memuat nilai 0..15. Nilai 16 tidak pas. Jika format menolak nilai terlalu besar, lakukan penolakan tanpa mengubah kata. Jika format eksplisit memakai truncation, ambil 16 AND 15=0 dan tulis nol pada field. Tidak boleh bergeser nilai 16 langsung karena dapat merusak bit di luar mask.

**15.** Bit tinggi x=10, bit rendah x=01. Field hasil 1001 (9). Ini penggabungan dua rentang, bukan satu field berturut.

**16.** Secara matematika $2^8-1=255$, mask 11111111. Menghitung $(1\ll8)-1$ pada tipe/ISA tertentu yang hanya memuat delapan bit atau tidak mengizinkan s≥w bisa menghasilkan perilaku berbeda; gunakan konstanta semua satu, tipe yang lebih lebar, atau formula yang telah disesuaikan aturan implementasi.

### Tingkat B

**17.** A=010110, B=100101. Irisan=000100, yakni {2}; gabungan=110111, yakni {0,1,2,4,5}; beda simetris=110011, yakni {0,1,4,5}.

**18.** NOT A=101001. Indeks bit 1 adalah {0,3,5}, unsur semesta yang tidak termasuk A.

**19.** Kirim setiap subset A ke $w$ bit indikator keanggotaan. Untuk setiap mask, ambil subset indeks bit bernilai 1. Operasi maju dan mundur saling membalik karena tiap indeks mempunyai tepat satu nilai indikator.

**20.** Irisan A dengan A∪B sama A: setiap anggota A pasti berada pada gabungan; setiap anggota irisan pasti berada pada A. Maka keduanya mempunyai elemen sama. Pemetaan mask mempertahankan irisan dan gabungan, memberikan identitas bitwise.

**21.** AND A,B=001001; NOT=110110. NOT A=110010 dan NOT B=010100; OR=110110. OR A,B=101111; NOT=010000. NOT A AND NOT B=010000. Kedua hukum terverifikasi.

**22.** AND 000101 dengan 011011 memberi 000001, bukan 000101. Bit posisi 2 pada subset yang diminta absen dari mask kedua.

**23.** AND=000000, jadi saling lepas.

**24.** Identitas AND adalah 11111111: tidak menghapus bit mana pun. Angka 1 ditulis 00000001 dan jika dipakai sebagai mask AND, ia hanya mempertahankan bit 0.

**25.** Nilai awal 208, kurangi satu 207=11001111. AND=11000000 (192). Berikut: 192 AND 191 (10111111)=10000000; 128 AND 127=00000000. Tiga iterasi, bobot awal 3.

**26.** 64=01000000; 63=00111111; AND=0, jadi 64 pangkat dua. 72=01001000; 71=01000111; AND=01000000 nonnol, jadi bukan pangkat dua.

**27.** Pada setiap posisi, jika B_i=0 maka XOR dua kali dengan nol tidak berubah; jika B_i=1 maka XOR membalik bit dua kali dan kembali ke awal. Berlaku di seluruh indeks, jadi kata sama. Alternatif: asosiativitas, A XOR (B XOR B)=A XOR 0=A.

**28.** Pada konvensi 1=open, seri adalah OR, hasil 1 karena satu kontak terbuka. Paralel adalah AND, hasil 0 karena satu jalur tetap tertutup (terhubung). Bila konvensi diganti 1=terhubung, interpretasi operasi tertukar.

### Tingkat C

**29.** DNF $(\neg a\land b)\lor(a\land\neg b)$, yaitu XOR.

**30.** Maxterm untuk 00: $(a\lor b)$; untuk 11: $(\neg a\lor\neg b)$. CNF berupa AND dua maxterm, juga XOR.

**31.** Semua baris positif memiliki a=1, sedangkan b,c bebas. DNF $a\land(\neg b\land\neg c\lor\neg b\land c\lor b\land\neg c\lor b\land c)$. Di dalam kurung mencakup semua kombinasi b,c sehingga 1. Hasil a.

**32.** DNF $(\neg a\land\neg b\land\neg c)\lor(\neg a\land b\land c)\lor(a\land b\land\neg c)$. Setiap dua baris positif berjarak Hamming dua, sehingga tidak ada pasangan yang hanya berbeda satu variabel dan dapat digabung melalui satu literal bebas. Satu minterm dengan variabel terhapus akan merangkum sebuah kubus masukan, tidak dapat tepat mencakup tiga baris saja. Ini bukan klaim bahwa seluruh bentuk aljabar lain tidak bisa disederhanakan.

**33.** Untuk a=0, $(\neg a\land f_0)\lor(a\land f_1)$ menjadi $f_0$, sama f(0,...). Untuk a=1, menjadi $f_1$, sama f(1,...). Semua kemungkinan a tertangani, jadi identitas.

**34.** Dengan a=0, f0=c. Dengan a=1, f1=b. Maka ekspresi asal hanyalah bentuk Shannon untuk kedua fungsi sisa.

**35.** NOT a=NAND(a,a). Untuk OR, gunakan NAND(NAND(a,a),NAND(b,b)). Menurut De Morgan, negasi dari $\neg a\land\neg b$ adalah $a\lor b$.

**36.** NOT a=NOR(a,a). AND a,b=NOR(NOR(a,a),NOR(b,b)), dari negasi $(\neg a\lor\neg b)$.

**37.** Parity 1 pada tepat delapan dari enam belas baris. Jika suatu suku DNF mengabaikan satu input, mengubah bit itu tidak memengaruhi suku tetapi membalik parity. Maka semua suku harus memuat empat literal dan menutupi satu baris saja. Minimal delapan minterm. Rantai XOR 4 input membutuhkan 3 operasi XOR dan pohon dua tingkat juga 3 XOR, dengan kedalaman 2.

**38.** Terpisah, tiap keluaran satu AND dan satu OR: total 4 gerbang. Bersama, satu AND untuk t dan dua OR: total 3. Asumsi fan-out yang memungkinkan t dibaca kedua keluaran.

**39.** s=0,c=1. Relasi a+b=2, dan s+2c=2.

**40.** a+b+c_in=2. Sum XOR tiga bit =0; carry=1, karena dua input bernilai 1.

**41.** Dari bit 0: 1+1+0 memberi s0=0,c1=1. Bit 1: 0+0+1 memberi s1=1,c2=0. Bit 2: 1+1+0 memberi s2=0,c3=1. Bit 3: 1+0+1 memberi s3=0,c4=1. Bagian rendah 0010, hasil penuh 10010 (18).

**42.** G=$1\lor(0\land0)=1$, P=$0\land1=0$. Ringkasan memberi carry keluaran 1 untuk masukan 0 maupun 1.

### Tingkat D

**43.** Dasar 0,1. Prefiks 0 pada urutan maju memberi 00,01. Prefiks 1 pada urutan balik memberi 11,10. Semua tetangga 00→01→11→10 berbeda satu bit, dan 10→00 juga satu bit.

**44.** Biner 1010, geser kanan 0101. XOR=1111. Gray dari 10 adalah 1111.

**45.** Decode dari kiri: bit tinggi 1, kedua $1\oplus1=0$, ketiga $0\oplus1=1$, terakhir $1\oplus0=1$. Biner 1011, nilai 11.

**46.** 7=0111, geser 0011, Gray 0100. 8=1000, geser 0100, Gray 1100. Perubahan pada posisi 3 saja.

**47.** Dari konstruksi refleksi, kode pertama seluruh nol. Kode terakhir mempunyai prefiks 1 dan bagian bawah sama dengan kode pertama dari urutan panjang w−1 (seluruh nol). Jadi kode terakhir hanya bit tertinggi satu. Keduanya berbeda tepat satu posisi.

**48.** Biner 0111→1000, empat posisi berbeda. Gray 0100→1100 berbeda satu posisi. Ini jarak untuk transisi nilai yang berurutan, bukan jaminan jarak untuk semua pasangan kode.

**49.** Semua 16 pattern empat bit adalah Gray sah. Jika Gray 1100 (angka 8) mengalami pembalikan bit tertinggi, hasil 0100 (angka 7), masih sah, sehingga format Gray sendiri tidak mendeteksi. Bahkan perubahan satu bit dapat mengubah dari 0 ke 15, karena Gray 0000→1000.

**50.** Ada $2^{12}=4096$ subset. Setiap pasangan bertetangga pada urutan Gray mengubah tepat satu keanggotaan. Pembaruan jumlah bobot bisa menjadi satu penjumlahan atau pengurangan, tetapi masih ada 4096 objek (umum $2^n$). Waktu enumerasi semua objek tidak menjadi subeksponensial hanya dari pemilihan urutan.

## Pembahasan evaluasi

**E1.** x=10101101 memiliki nilai unsigned 173 dan signed −83. Shift kanan logis dua memberi 00101011 (43). Shift kanan aritmetis dua memberi 11101011, signed −21 (floor −83/4). Rotasi kiri dua: shift kiri 10110100, dua bit tinggi yang keluar kembali jadi dua bit rendah 10, sehingga hasil 10110110.

**E2.** Mask m=(2^3−1)2¹=00001110. Formula $x'=(x\land\neg m)\lor(v2^s)$: di dalam field bit lama nol akibat AND dengan komplemen mask, OR memberi bit v; di luar field bagian v nol karena v<2^k dan mask komplemen 1, jadi bit asal dipertahankan. Pada x=11100101, kosongkan field dengan 11110001 memberi 11100001. v=2 bergeser satu menjadi 00000100. Hasil 11100101. Pada soal ini field lama memang 010, sehingga hasil tidak berubah; ekstraksi shift kanan satu dan mask 111 memverifikasi v=2. Nilai 8 tidak muat dalam tiga bit. Tolak atau potong menjadi nol hanya jika format mengizinkan.

**E3.** Pemetaan χ_A mencatat 1 pada indeks anggota A dan nol lainnya. Setiap mask memberikan subset dengan indeks bit 1, sehingga kedua arah saling membalik. Keanggotaan irisan adalah kondisi 'kedua', gabungan 'minimal satu', komplemen 'bukan anggota dalam semesta', beda simetris 'tepat satu'; ini sama dengan definisi AND, OR, NOT, XOR. Kesetaraan berlaku tiap koordinat. Lebar w menentukan semesta; mengubah w mengubah arti komplemen dan identitas semua 1.

**E4.** x=10101000. AND x−1 memberi 10100000; berikutnya 10000000; terakhir 00000000. Tiga langkah. Dalam representasi unsigned nonnol, x mempunyai bit 1 paling rendah pada posisi j, semua bawah nol. Pengurangan satu mengganti bit j menjadi nol dan semua bawah menjadi satu, bit atas tetap. AND mengosongkan j dan mempertahankan bit satu di atas, sehingga bobot berkurang tepat satu. Ulang hingga bobot 0; jumlah langkah sama dengan bobot awal.

**E5.** Minterm:
$(\neg a\land b\land\neg c)\lor(\neg a\land b\land c)\lor(a\land b\land\neg c)\lor(a\land b\land c)$.
Faktorkan b, lalu semua kombinasi a,c memberi 1, hasil b. Dekomposisi Shannon a: f0=b dan f1=b. Bentuk $(\neg a\land b)\lor(a\land b)=b$.

**E6.** Parity membalik output bila satu masukan dibalik. Suatu suku AND dari DNF yang benar pada baris positif tetapi menghilangkan variabel x akan tetap benar ketika x dibalik, kontradiksi dengan perubahan parity. Maka setiap suku yang benar memuat semua variabel dan hanya mencakup satu baris. Parity mempunyai $2^{n-1}$ baris benar bagi n≥1, dibuktikan dengan membalik satu bit; DNF perlu minimal sejumlah itu. XOR tree n masukan menggunakan n−1 operasi XOR dan kedalaman $\lceil\log_2n\rceil$ jika dibuat seimbang. Perbandingan tergantung basis gerbang, model kedalaman, dan asumsi fan-out; tidak membuktikan waktu fisik tertentu.

**E7.** Half adder pertama $a+b=p+2u$ dengan p=a XOR b, u=a AND b. Half kedua $p+c=s+2v$ dengan s=p XOR c dan v=p AND c. u dan v tidak dapat keduanya satu, maka carry baru $u\lor v$ dan $a+b+c=s+2c'$. Kalikan relasi kolom i dengan $2^i$, jumlahkan dari 0 sampai w−1. Seluruh carry interior muncul di kedua sisi dan saling batal, menghasilkan $A+B+c_0=S+2^wc_w$. Untuk carry awal nol, ini tepat penjumlahan unsigned penuh.

**E8.** Nilai 01011111=95 dan 10100101=165. Jumlah penuh 260=100000100₂; carry akhir 1, bagian rendah 00000100. XOR=11111010 (250). XOR tidak memasukkan carry sehingga hasilnya berbeda.

**E9.** Rekursi refleksi memberi prefiks berbeda pada dua paruh dan tidak ada duplikasi oleh induksi. Dalam paruh, jarak satu diwarisi; antarparuh memakai suffix sama karena refleksi; penutup siklik memakai suffix awal sama juga. Formula langsung g=x XOR (x>>1) memberi bit atas x atas, setiap bit lain XOR dua bit biner bersebelahan. Pada paruh bit atas 0, ini sama dengan Gray bagian bawah. Pada paruh bit atas 1, XOR bit tertinggi bagian bawah terbalik dan dua bit lain XOR tetap; itu identik dengan encoding komplemen bagian bawah, yakni urutan balik. Karena dasar sama, kedua konstruksi identik. Decoder memulihkan bit atas x=g dan rekursi $x_i=g_i\oplus x_{i+1}$; karena XOR terhadap bit yang sama mengembalikan semula, decoder unik. Angka 11=1011, shift kanan 0101, Gray 1110. Dekode bit biner dari kiri: 1,0,1,1. Hasil 11.

**E10.** Gray bertujuan mengecilkan perubahan antara indeks bertetangga. Karena semua pattern w-bit sah, jarak minimum keseluruhan codebook hanya satu, sehingga kesalahan satu bit bisa menghasilkan codeword sah lain. Contoh 0000 pada Gray empat bit menandai 0; balik bit tertinggi ke 1000, Gray itu menandai 15. Tidak ada indikator kesalahan dalam format. Kode deteksi/koreksi menambah pembatas atau redundansi agar sejumlah kata tidak sah dan codeword berjauhan. Unit berikut mengukur jarak tersebut secara formal.

## Sumber dan batas

- [K6] Lehman, Leighton, Meyer, [*Mathematics for Computer Science*, 18 Mei 2015](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), §§3.3–3.4 pp48–55, Problems 3.5–3.6 pp63–65 serta 3.13–3.16 pp69–70, aktual. DNF/CNF, identitas Boolean, basis gerbang, half/full adder dan gagasan penggabungan paralel digunakan sebagai dasar teknik sintesis.
- [K9] Claude E. Shannon, [*A Symbolic Analysis of Relay and Switching Circuits* (1938)](https://www.cs.virginia.edu/~evans/greatworks/shannon38.pdf), §II reprint pp472–476, dibaca secara visual (PDF halaman 2–6). Konvensi 1=open, dualitas, ekspansi Shannon (10a/b), koreksi analogi Taylor p475 dan absorpsi (15b) p476 dinyatakan jelas.
- [K19] [RISC-V Unprivileged ISA 20240411, RV32I v2.1](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), §§1.4.1–1.4.2, aktual: aturan logical immediate, shift dan operasi bitwise register; bukan klaim aturan bahasa C atau latency.
- [K27] [Princeton COS 226, Fall 2010, Combinatorial Search](https://www.cs.princeton.edu/courses/archive/fall10/cos226/lectures/99CombinatorialSearch.pdf), slide 30–32 aktual, refleksi Gray, enumerasi subset dan konteks sensor. Tidak mengklaim paten asli Gray dibaca penuh. Rumus encode/decode XOR dan pembuktian jarak adalah derivasi pedagogis.
- PCO membahas logika dasar dan mesin abstrak; unit ini menerapkan representasi kata berlebar, operasi field, isomorfisme mask, sintesis biaya, dan kode transisi, tanpa mengklaim ulang unit PCO. Materi fisika sakelar dan implementasi perangkat keras nanti dipelajari pada domain arsitektur komputer.

**Checklist:** Saya bisa membedakan nilai kata dan pattern bit, memodifikasi field tanpa merusak posisi lain, memetakan himpunan ke mask, menyintesis fungsi Boolean dari spesifikasi, membuktikan carry, dan mengode/dekode Gray serta memahami batasnya.

