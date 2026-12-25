# Bab 1.1 A — Dari pola bit ke bilangan

Pada Principles of Computation kita sudah belajar bahwa keadaan mesin dapat direpresentasikan melalui berbagai medium. Kini kita mempelajari bagaimana bilangan dan simbol disusun menjadi pola berhingga.

Bayangkan empat lampu. Masing-masing memiliki dua keadaan yang dapat dibedakan. Ada enam belas pola. Tetapi sebuah pola belum mengatakan apakah ia merupakan bilangan, huruf, instruksi, atau empat pilihan terpisah.

Kita perlu menentukan interpretasinya.

## RDI01.01 — Bit, pola, nilai dan kapasitas representasi

### Objek berbeda dari pembawa

Kata 1011 merupakan rangkaian simbol. Kita dapat menyimpannya melalui empat kartu, empat posisi register, atau empat sinyal berurutan.

Kata *bit* merupakan pemendekan *binary digit*, digit biner. Shannon dalam makalah 1948 mengaitkan istilah ini dengan John Tukey. Pada PCO kita telah belajar ukuran informasi; di sini satu bit menyediakan dua pilihan diskret.

Bit bukan tegangan tertentu. Perangkat konkret harus menentukan bagaimana keadaan fisik dibaca, termasuk batas tegangan dan waktu pembacaan. Kita tidak menduga detail kelistrikan dari simbol matematika.

Pola 1011 sebagai bilangan unsigned empat bit mewakili 11. Sebagai signed two's complement empat bit, pola yang sama mewakili −5. Kita akan menurunkan interpretasi kedua di Bab 2.

Polanya sama. Nilainya berbeda karena fungsi interpretasinya berbeda.

### Kata panjang tetap

Definisikan:

```math
\mathcal B_n=\{0,1\}^n.
```

Himpunan ini memuat semua kata biner panjang n. Kata 0101 termasuk $\mathcal B_4$, bukan $\mathcal B_3$. Ada satu kata kosong dalam $\mathcal B_0$.

Bukti jumlah pola:

1. Untuk n=0 ada satu kata, yaitu $2^0$.
2. Setiap kata panjang n mempunyai dua perluasan berbeda: tambahkan 0 atau 1.
3. Perluasan dari kata awal berbeda tidak bertabrakan.
4. Maka jumlah kata panjang n+1 ialah dua kali jumlah sebelumnya.

Induksi memberikan:

```math
|\mathcal B_n|=2^n.
```

Jika ingin mengodekan M objek berbeda tanpa ambiguitas menggunakan lebar tetap, diperlukan n dengan $2^n\ge M$, karena sebuah fungsi injektif tidak bisa memetakan lebih banyak objek ke pola lebih sedikit.

Untuk M≥1, nilai n minimal adalah:

```math
n=\lceil\log_2 M\rceil.
```

Langit-langit $\lceil x\rceil$ berarti bilangan bulat terkecil yang tidak lebih kecil dari x.

Contoh 37 keadaan: 5 bit memberi 32 pola, kurang. 6 bit memberi 64, cukup, menyisakan 27 pola. Pola sisa dapat dianggap tidak sah atau cadangan.

Satu objek hanya membutuhkan nol bit untuk pembedaan dalam model ideal. Implementasi dapat memilih tetap menggunakan satu slot karena bentuk format. Itu keputusan berbeda.

### Bit, byte, octet, word

*Octet* merujuk pada delapan unsur. Dalam protokol yang menuntut tepat delapan bit, istilah octet membantu menghindari ambiguitas byte.

Dalam bab ini byte berarti delapan bit kecuali dinyatakan lain. C memungkinkan ukuran byte yang ditentukan implementasi; detail standar bahasa dibahas nanti.

Nibble lazimnya empat bit. Word dapat berarti satu kata simbol atau satuan yang terkait dengan arsitektur; tidak selalu sama panjang antarperangkat.

Dalam RV32I versi 2.1 (spesifikasi RISC-V 20240411), register general-purpose berlebar 32 bit. Ini fakta spesifikasi arsitektur, bukan pernyataan jumlah transistor yang digunakan untuk menyimpan satu bit.

Satu octet memiliki 256 pola. Tiga octet memiliki 24 bit dan $2^{24}$ pola. Tidak berarti satu register 32 bit selalu menyimpan 32 karakter.

### Bobot, posisi dan keadaan fisik

Untuk numeral biner sepanjang n, kita menomori digit dari sisi kanan, mulai dari 0.

*Most significant bit* (MSB) adalah posisi berbobot terbesar. *Least significant bit* (LSB) adalah posisi berbobot terkecil. Ini menyangkut interpretasi nilai, bukan sejak awal menentukan alamat memori atau urutan pengiriman byte.

Kata 00101 dan 101 berbeda panjang sebagai data. Jika keduanya diinterpretasikan unsigned, nilai sama. Dalam format jaringan atau record tetap, panjang dapat penting.

**Batas pengetahuan.** Kapasitas $2^n$ merupakan model ketika setiap kombinasi bit tersedia dan dapat dibedakan. Perangkat nyata dapat mempunyai pola terlarang atau kondisi pembacaan yang gagal. Tidak ada kesimpulan tentang energi, latensi atau reliabilitas dari kapasitas bit saja.

## RDI01.02 — Sistem posisional dan nilai suatu digit

### Mengapa posisi mengubah arti?

Bilangan desimal 302 berarti:

```math
302=3\cdot10^2+0\cdot10^1+2\cdot10^0.
```

Digit 3 mempunyai bobot ratusan, 0 bobot puluhan, dan 2 bobot satuan.

Istilah *radix* berasal dari Latin yang berarti akar atau dasar. Dalam sistem posisional, radix adalah basis.

Untuk bilangan bulat b≥2, digit yang sah bernilai 0 sampai b−1. Nilai kata n digit adalah:

```math
V_b(d_{n-1}\cdots d_1d_0)=\sum_{i=0}^{n-1}d_i b^i.
```

Huruf d_i adalah nilai digit. Glyph pencetak digit tidak harus sama dengan nilai desimal satu karakter. Dalam heksadesimal kita memakai A sampai F untuk nilai 10 sampai 15.

### Membaca numeral

Contoh:

```math
\begin{aligned}
101101_2
&=1\cdot2^5+0\cdot2^4+1\cdot2^3\\
&\quad+1\cdot2^2+0\cdot2+1\\
&=32+8+4+1=45.
\end{aligned}
```

Numeral $304_5=3\cdot25+4=79$. Namun $305_5$ tidak sah karena digit 5 bukan anggota alfabet digit basis 5.

Numeral $\mathrm{2C}_{16}=2\cdot16+12=44$.

Nilai abstrak 44 dapat ditulis dengan numeral yang berbeda sesuai basis. Notasi basis menyatakan bagaimana digit ditafsirkan.

### Nilai maksimum lebar tetap

Jika setiap digit bernilai b−1:

```math
\begin{aligned}
V_{\max}
&=(b-1)\sum_{i=0}^{n-1}b^i\\
&=(b-1)\frac{b^n-1}{b-1}\\
&=b^n-1.
\end{aligned}
```

Empat bit biner mempunyai nilai maksimum 15, bukan 16. Jumlah pola adalah 16 karena interval memuat nol hingga lima belas.

### Keunikan representasi

Andaikan dua kata panjang n berbeda memiliki nilai sama. Pilih j, posisi tertinggi dengan digit berbeda.

Selisih mutlak kontribusi posisi j minimal $b^j$. Seluruh posisi lebih rendah dapat memberi selisih paling besar:

```math
(b-1)\sum_{i=0}^{j-1}b^i=b^j-1.
```

Karena bagian bawah lebih kecil dari selisih minimal bagian atas, pembatalan total mustahil. Nilai kedua kata berbeda.

Ada $b^n$ kata panjang n, dan tepat $b^n$ nilai dalam interval 0 hingga $b^n-1$. Fungsi nilai bijektif: setiap nilai mendapatkan tepat satu kata panjang n.

Jika lebar tidak ditetapkan, nol di depan dapat ditambahkan tanpa mengubah nilai. Bentuk numeral kanonis membuang nol depan, dengan pengecualian numeral nol sendiri tetap ditulis 0.

### Membandingkan dua kata

Bukti posisi tertinggi tadi menjelaskan perbandingan leksikografis. Untuk numeral panjang sama, jika alfabet digit disusun menurut nilainya, digit pertama yang berbeda dari kiri langsung menentukan perbandingan nilai.

Contoh: 01111 lebih kecil dari 10000 karena digit berbobot tertinggi berbeda.

Syarat lebar sama penting. Teks "9" dan "10" dalam urutan karakter biasa dapat menghasilkan urutan berlawanan dengan urutan nilai 9<10.

Maka pengurutan teks tidak otomatis merupakan pengurutan numerik. Kita harus mengetahui alfabet, basis, dan format panjangnya.

## RDI01.03 — Konversi basis dengan pembagian Euclid dan Horner

### Dari bilangan menuju digit

Teorema pembagian di K6 §8.1.2 menyatakan bahwa setiap N bilangan bulat dan b>0 memiliki pasangan unik q,r:

```math
N=bq+r,\qquad 0\le r<b.
```

r adalah sisa Euclidean. Untuk N≥0 dan b≥2, ketika N positif kita mempunyai q<N. Pengulangan pembagian pasti mencapai nol.

Mengapa sisa pertama adalah digit terendah? Semua bobot digit di atas posisi 0 adalah kelipatan b. Ketika dibagi b, yang tersisa hanyalah digit posisi 0.

### Konversi 173 ke biner

| Bilangan berjalan | Hasil bagi 2 | Sisa |
|---:|---:|---:|
| 173 | 86 | 1 |
| 86 | 43 | 0 |
| 43 | 21 | 1 |
| 21 | 10 | 1 |
| 10 | 5 | 0 |
| 5 | 2 | 1 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

Digit diperoleh dari yang terendah ke tertinggi. Baca sisa terbalik:

```math
173_{10}=10101101_2.
```

Cek: 128+32+8+4+1=173.

### Bukti invarian

Tetapkan $q_0=N$ dan setiap langkah menggunakan:

```math
q_i=bq_{i+1}+r_i.
```

Setelah k putaran:

```math
N=b^kq_k+\sum_{i=0}^{k-1}r_i b^i.
```

Pada k=0, q_0=N dan jumlah kosong adalah nol.

Substitusi $q_k=bq_{k+1}+r_k$ pada invarian menghasilkan:

```math
\begin{aligned}
N
&=b^k(bq_{k+1}+r_k)+\sum_{i=0}^{k-1}r_i b^i\\
&=b^{k+1}q_{k+1}+\sum_{i=0}^{k}r_i b^i.
\end{aligned}
```

Induksi membuktikan invariant. Karena q_i bilangan asli menurun selama positif, akhirnya q_k nol; suku pertama hilang. Sisa-sisa tepat menjadi digit N.

Kasus N=0 membutuhkan aturan mencetak satu digit 0. Karena tidak ada putaran pembagian positif, tanpa aturan khusus hasil dapat berupa urutan kosong.

### Membaca digit dengan Horner

Untuk membaca numeral dari kiri ke kanan, tidak perlu menghitung setiap pangkat secara terpisah.

```math
V_b(d_3d_2d_1d_0)=(((d_3b+d_2)b+d_1)b+d_0).
```

Mulailah A=0. Untuk setiap digit d, perbarui $A=bA+d$.

Contoh $341_5$:

| Digit | A lama × 5 + digit | A baru |
|---:|---|---:|
| 3 | 0×5+3 | 3 |
| 4 | 3×5+4 | 19 |
| 1 | 19×5+1 | 96 |

Invarian: setelah k digit dibaca, A adalah nilai prefiks k digit. Membaca digit selanjutnya mengalikan nilai prefiks dengan b, lalu menambah digit baru. Jadi sifat dipertahankan.

Untuk panjang n, metode melakukan n perkalian dan n penjumlahan menurut hitungan operasi abstrak. Bila nilai prefiks tumbuh, biaya operasi bit tidak harus tetap. Jangan menganggap metode O(n) operasi berarti selalu n siklus CPU.

### Pseudocode

```text
baca(digit, b):
    jika b < 2: tolak
    A = 0
    untuk d dari kiri ke kanan:
        jika d < 0 atau d >= b: tolak
        A = b*A + d
    kembalikan A

tulis(N, b):
    jika N < 0 atau b < 2: tolak
    jika N == 0: kembalikan [0]
    L = []
    selama N > 0:
        q,r = pembagian_Euclid(N,b)
        tambahkan r ke L
        N = q
    kembalikan urutan L terbalik
```

Ini pseudocode bilangan asli tanpa batas representasi mesin; bukan program C, bukan klaim pengujian compiler. Digit tidak boleh di luar alfabet. Jika input numeral kosong tidak diperbolehkan oleh format, pembaca format harus menolak sebelum fungsi nilai.

Bentuk balik:

```math
\operatorname{baca}(\operatorname{tulis}(N,b),b)=N.
```

Menulis kembali suatu kata dengan nol depan mungkin menghasilkan bentuk lebih pendek. Identitas nilai tidak selalu identitas bentuk teks.

Sisa Euclidean untuk N negatif juga terdefinisi. Misalnya:

```math
-17=5(-4)+3.
```

Sisa Euclidean adalah 3. Operator remainder dalam beberapa bahasa menggunakan konvensi berbeda untuk bilangan negatif. Bab C nanti menjelaskan aturan bahasa yang tepat; jangan mengandalkan kebiasaan satu operator pada semua bahasa.

## RDI01.04 — Panjang numeral dan pengelompokan basis pangkat

### Jumlah digit

Jika N>0 dan panjang numeral kanonis adalah k, digit paling tinggi tidak nol, sehingga:

```math
b^{k-1}\le N<b^k.
```

Karena logaritma basis b>1 meningkat:

```math
k=\lfloor\log_bN\rfloor+1.
```

Lantai $\lfloor x\rfloor$ berarti bilangan bulat terbesar yang tidak melampaui x.

Untuk N=0, kita gunakan aturan khusus panjang 1; logaritma nol tidak terdefinisi.

Jangan mencampurnya dengan jumlah bit untuk M objek. Nilai 16 memerlukan 5 bit karena $16=2^4$. Namun 16 objek dapat dikodekan dalam 4 bit memakai indeks 0 sampai 15.

### Mengelompokkan biner menjadi oktal atau heksadesimal

Hexadecimal berarti basis 16=$2^4$. Satu digit hex dapat memuat tepat empat bit.

Octal berarti basis 8=$2^3$. Satu digit oktal memuat tepat tiga bit.

Contoh kata biner 101101101. Kelompok dari kanan menjadi empat bit, tambahkan nol di paling kiri jika perlu:

- 0001 bernilai 1
- 0110 bernilai 6
- 1101 bernilai 13, yaitu D

Hasil $\mathrm{16D}_{16}$. Cek nilai desimal $256+96+13=365$.

Untuk oktal, kelompok tiga: 101, 101, 101. Hasil $555_8$.

Buktinya, jika blok k bit memiliki nilai e_j dan blok bernomor dari kanan, maka:

```math
\sum_{j=0}^{m-1}e_j2^{kj}
=\sum_{j=0}^{m-1}e_j(2^k)^j.
```

Itu definisi tepat numeral basis $2^k$. Untuk basis 10 yang bukan pangkat dua, pengelompokan bit tetap tidak langsung memberi digit desimal.

### Numeral versus format lebar tetap

Hex dump menampilkan setiap octet sebagai dua digit hex. Bila nilai octet adalah 5, bentuk 05 mempertahankan dua digit format.

RFC 4648 Base16 memetakan setiap octet menjadi dua simbol alfabet hex. Berbeda dari konversi bilangan biasa yang dapat membuang nol depan: urutan octet harus dapat direkonstruksi termasuk panjangnya.

Jika format register mengharuskan lebar 32 bit, integer 5 dapat disajikan dalam delapan digit hex sebagai 00000005. Jika hanya membahas nilai matematika, numeral 5 cukup.

Tidak setiap tulisan hex memberikan ukuran data, byte order, jenis data, atau batas. Kita akan menentukan bagian-bagian ini secara terpisah.

## Latihan berjenjang

1. Berapa pola tiga bit?
2. Berapa pola sepuluh bit?
3. Berapa bit tetap minimum untuk 13 simbol?
4. Berapa bit minimum untuk 130 simbol dan pola tidak terpakainya?
5. Berapa bit ideal minimum untuk satu objek?
6. Berapa pola dari dua octet?
7. Apakah 0011 dan 11 sama sebagai kata? Sebagai numeral?
8. Mengapa MSB bukan alamat memori?
9. Berapa nilai $101011_2$?
10. Berapa nilai $1100100_2$?
11. Berapa nilai $2103_4$?
12. Berapa nilai $403_7$?
13. Berapa nilai $\mathrm{7B}_{16}$?
14. Berapa nilai $\mathrm{A0F}_{16}$?
15. Apakah $128_8$ sah?
16. Berapa nilai maksimum 5 digit basis 3?
17. Berapa nilai maksimum 12 bit unsigned?
18. Bandingkan $10011_2$ dengan $01111_2$ tanpa menghitung total desimal.
19. Ubah 37 ke biner.
20. Ubah 72 ke biner.
21. Ubah 255 ke biner.
22. Ubah 64 ke basis 3.
23. Ubah 143 ke basis 5.
24. Ubah 173 ke heksadesimal.
25. Ubah 488 ke oktal.
26. Baca $314_6$ dengan Horner.
27. Baca $\mathrm{3E9}_{16}$ dengan Horner.
28. Baca $12012_3$ dengan Horner.
29. Mengapa algoritma pembagian menghasilkan digit dari kanan ke kiri?
30. Bagi −17 dengan 5 memakai sisa Euclidean.
31. Jumlah digit biner minimum untuk 511?
32. Jumlah digit biner minimum untuk 512?
33. Berapa bit minimum untuk 512 objek?
34. Kelompokkan $111010110101_2$ dalam hex.
35. Kelompokkan $10011011_2$ dalam oktal.
36. Ubah $\mathrm{29D}_{16}$ menjadi 12 bit.
37. Ubah $745_8$ menjadi 9 bit.
38. Mengapa pengelompokan tiga bit tidak langsung menjadi satu digit desimal?
39. Tuliskan 7 dalam delapan digit hex.
40. Berapa bit minimum untuk membedakan 1000 keadaan?

## Evaluasi penguasaan

E1. Buktikan bahwa terdapat $b^n$ kata panjang n atas alfabet b simbol, dan nyatakan batas model kapasitas.

E2. Buktikan nilai maksimum n digit basis b dan keunikan nilai setiap kata panjang tetap.

E3. Konversi 203 ke basis 2 dengan pembagian, lalu cek menggunakan Horner.

E4. Konversi 374 ke basis 7 dengan pembagian dan cek nilai.

E5. Buktikan invariant algoritma pembagian dan terminasi.

E6. Jelaskan mengapa numeral 1000 dalam basis 2 dan 10 memiliki panjang sama tetapi nilai berbeda.

E7. Konversi $\mathrm{3AD}_{16}$ ke biner, kemudian oktal, dan cek desimal.

E8. Bandingkan kebutuhan bit 256 objek dan numeral bilangan 256.

E9. Berikan contoh dua bentuk numeral yang nilainya sama, tetapi bentuk asal tidak dapat dipulihkan. Bagaimana memperbaiki spesifikasi?

E10. Bedakan fakta matematis kapasitas bit, lebar register dalam spesifikasi RV32I dan klaim daya atau transistor.

## Pembahasan latihan

1. 8.
2. 1024.
3. 4 bit, karena 8<13≤16.
4. 8 bit, karena 128<130≤256; 126 pola sisa.
5. 0.
6. $2^{16}=65536$.
7. Berbeda panjang sebagai kata, sama nilai 3 sebagai numeral unsigned.
8. MSB menyatakan posisi dengan bobot terbesar, bukan lokasi penyimpanan.
9. 43.
10. 100.
11. $2\cdot64+1\cdot16+3=147$.
12. $4\cdot49+3=199$.
13. $7\cdot16+11=123$.
14. $10\cdot256+15=2575$.
15. Tidak, 8 bukan digit basis 8.
16. $3^5-1=242$.
17. $2^{12}-1=4095$.
18. 10011 lebih besar.
19. $100101_2$.
20. $1001000_2$.
21. $11111111_2$.
22. $2101_3=54+9+1$.
23. $1033_5=125+15+3$.
24. $\mathrm{AD}_{16}$.
25. $750_8=448+40$.
26. Prefiks 3,19,118. Hasil 118.
27. Prefiks 3,62,1001. Hasil 1001.
28. Prefiks 1,5,15,46,140. Hasil 140.
29. Sisa pembagian b merupakan koefisien posisi 0, lalu hasil bagi memindahkan bobot lainnya satu posisi.
30. $-17=5(-4)+3$. q=−4, r=3.
31. 9.
32. 10.
33. 9.
34. 1110 1011 0101, $\mathrm{EB5}_{16}$.
35. 010 011 011, $233_8$.
36. 0010 1001 1101.
37. 111 100 101.
38. Tiga bit memberi delapan nilai, bukan sepuluh. Basis 10 bukan pangkat 2.
39. 00000007.
40. 10 bit.

## Pembahasan evaluasi

E1. Basis n=0 ada satu kata. Jika n posisi memberi $b^n$ kata, setiap kata dapat diperpanjang dengan b simbol, menghasilkan $b^{n+1}$ kata berbeda. Induksi memberi hasil. Ini kapasitas maksimum bila setiap pilihan dapat diwakili dan dibedakan; kondisi fisik mungkin membatasi.

E2. Semua digit maksimum b−1 memberi jumlah $(b-1)\sum_{i=0}^{n-1}b^i=b^n-1$. Untuk dua kata berbeda, posisi tertinggi j yang berbeda memberi selisih minimal $b^j$; digit rendah hanya dapat membatalkan maksimal $b^j-1$. Maka nilai tidak sama.

E3. 203→101 sisa1→50 sisa1→25 sisa0→12 sisa1→6 sisa0→3 sisa0→1 sisa1→0 sisa1. Terbalik menjadi 11001011. Horner: 1,3,6,12,25,50,101,203.

E4. $374=7(53)+3$, $53=7(7)+4$, $7=7(1)+0$, $1=7(0)+1$. Jadi $1043_7=343+28+3=374$.

E5. Basis k=0 memberi N=q_0. Substitusi $q_k=bq_{k+1}+r_k$ pada $N=b^kq_k+\sum_{i<k}r_ib^i$ memberi invariant k+1. Selama q positif, hasil bagi b≥2 lebih kecil. Bilangan asli tidak dapat turun tanpa akhir, sehingga akhirnya q=0 dan hasil digit tepat N.

E6. Basis biner memberi $1\cdot2^3=8$. Basis desimal memberi $1\cdot10^3=1000$. Tulisan sama tidak menentukan basis.

E7. $\mathrm{3AD}_{16}$ = 0011 1010 1101. Kelompok tiga: 001 110 101 101, $1655_8$. Nilai $3\cdot256+10\cdot16+13=941$; oktal $512+384+40+5=941$.

E8. 256 objek dapat dipetakan ke 0 sampai 255, delapan bit. Bilangan 256 merupakan $2^8$ sehingga posisi bobot 256 dibutuhkan, sembilan bit.

E9. 00101 dan 101 keduanya bernilai 5. Numeral kanonis menghasilkan 101 dan kehilangan panjang. Simpan panjang asli atau pakai lebar tetap yang dinyatakan dalam format.

E10. $2^n$ merupakan kapasitas pola ideal. RV32I menetapkan lebar 32 bit dan interpretasi instruksi tertentu. Jumlah transistor, waktu akses dan konsumsi daya memerlukan implementasi fisik dan karakteristik perangkat; tidak dapat diturunkan dari lebar saja.

## Rujukan dan batas cakupan

- K6 Lehman–Leighton–Meyer, [*Mathematics for Computer Science*, revisi 18 Mei 2015](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), §8.1.2 hlm.245–246 dan Problem 3.5 hlm.63–64 actual. Teorema pembagian, sisa Euclidean dan perbedaan kata/representasi. Bukti numeral, Horner, soal dan semua contoh disusun orisinal.
- K4 Shannon (1948), Pendahuluan, istilah bit dan Tukey; bagian telah dibaca dalam PCO. Kapasitas pola tetap tidak menghitung ulang pembahasan entropi.
- K19 [RISC-V Unprivileged ISA 20240411, RV32I v2.1 §1.1](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), actual; lebar register dan interpretasi abstrak. Detail arsitektur disediakan dalam domain berikutnya.
- K20 Simon Josefsson, [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html), Oktober 2006, §§4,6,8 actual. Pengelompokan Base-N octet dan perbedaan dengan numeral kanonis; pembahasan lengkap padding nanti.
- K18 Petzold edisi pertama (2000): scan unggahan tidak dapat ditransfer atau dibaca lengkap, hanya sampel resmi Bab 3 yang telah diaudit pada PCO. Ch7–9 dan Ch15 tetap alokasi rencana, tidak dianggap sumber aktual untuk bab ini.
- Pseudocode menjelaskan algoritma matematis. Perhitungan contoh dan konversi diuji independen dengan JavaScript BigInt, bukan eksekusi program pada perangkat keras.
