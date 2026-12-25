# Bab 2.1 — Abstraksi, representasi, informasi dan mesin penghitung

Di bab sebelumnya kita menyusun mesin abstrak dan menanyakan bagaimana benda fisik menjalankan transisinya. Sekarang hadapkan satu pertanyaan: bagaimana benda itu membawa nilai yang hendak dihitung?

Enam kotak dapat diwakili oleh angka enam, enam garis pada kertas, atau pola tiga lampu. Ketiganya berbeda sebagai benda, tetapi dapat mewakili objek matematika sama. Hubungan tersebut harus kita definisikan.

**Prasyarat:** fungsi, injektivitas, himpunan, logaritma, induksi, dan beda hingga. Kita memperkenalkan kapasitas pengodean; representasi integer bertanda, floating-point, Unicode, kompresi dan data mesin secara mendalam disediakan dalam domain Representation of Information.

## PCO02.01 — Abstraksi, objek dan pembawa representasi

### Memilih apa yang relevan

Perhatikan dua roda dengan tiga takik. Roda pertama berwarna merah, dan roda kedua berwarna perak. Jika aturan putarnya sama, fungsi yang kita pelajari mungkin tidak perlu membedakan warna.

**Abstraksi** berasal dari Latin *abstrahere*, menarik atau memisahkan sesuatu. Dalam matematika dan komputasi, abstraksi berarti memilih atribut yang diperlukan untuk menyatakan struktur atau persoalan, dan mengabaikan rincian lain selama pembuangan itu tidak mengubah kesimpulan yang diinginkan.

Himpunan keadaan abstrak $\{0,1,2\}$ dapat mewakili tiga posisi roda. Indeks 0 bukan warna roda, jari-jari, atau jumlah gram material. Ia adalah label keadaan yang dipakai dalam spesifikasi.

Abstraksi yang baik juga menyatakan batas: warna mungkin tidak relevan, tetapi keausan takik yang membuat dua posisi tidak dapat dibedakan merupakan masalah implementasi.

### Tiga tingkat pembicaraan

| Tingkat | Objek contoh | Pertanyaan |
|---|---|---|
| Abstrak | Nilai matematika $2$ | Aturan apa yang ingin dihitung? |
| Representasi | Pola AA atau BA | Bagaimana nilai disandikan? |
| Fisik | Dua sakelar dengan posisi tertentu | Bagaimana pola dibuat, diubah dan dibaca? |

Pola 010 dapat dimaknai sebagai urutan tiga simbol, bilangan dua dalam basis biner, atau tiga posisi aktuator. Tanpa konvensi pembacaan, pola itu sendiri tidak menentukan interpretasi.

Ambil himpunan keadaan fisik sah $P$ dan data abstrak $D$. Pemetaan pembacaan $A:P\to D$ menyatukan keadaan fisik yang diperlakukan sama untuk tujuan tertentu. Misalnya semua roda dengan penunjuk di takik pertama dibaca sebagai 0, terlepas dari perbedaan warna atau goresan kecil.

Dua keadaan fisik yang dibaca sebagai data sama belum tentu identik. Namun jika pengelompokan dipakai untuk mengklaim komputasi tertentu, transisi pada kondisi sah harus menghormati pengelompokan tersebut.

### Noncontoh

Tentukan data abstrak sebagai paritas jumlah putaran. Roda dengan 2 dan 4 putaran mempunyai paritas sama. Untuk pertanyaan apakah putaran genap setelah satu kali putaran lagi, keduanya menghasilkan jawaban sama.

Untuk pertanyaan apakah jumlah putaran sekarang lebih dari tiga, paritas tidak cukup: dua kasus itu memberi jawaban berlainan. Tidak ada fungsi atas satu bit paritas yang benar pada kedua keadaan. Maka tingkat abstraksi harus dipilih sesudah mengetahui pengamatan dan operasi yang diperlukan.

**Epistemologi.** Mengabaikan rincian adalah klaim bersyarat terhadap spesifikasi, bukan hukum bahwa rincian fisik tidak pernah penting. K2a Chalmers §2 menghubungkan struktur formal dengan kelompok keadaan fisik dan transisi kausal yang sesuai. Contoh roda dan paritas di sini disusun orisinal.

## PCO02.02 — Simbol, alfabet, kata dan makna

**Simbol** dari Yunani *symbolon*, tanda pengenal, adalah unsur yang dapat dibedakan dari unsur lain dalam himpunan tanda yang ditetapkan. **Alfabet**, dari nama huruf Yunani alpha dan beta, dalam teori komputasi adalah himpunan berhingga tak kosong $\Sigma$ yang anggotanya simbol. Contoh $\Sigma=\{A,B,C\}$.

Kata atau string adalah urutan berhingga simbol dari alfabet. Kata CAB dan ABC tidak sama karena urutan berbeda, meskipun keduanya mengandung tiga simbol yang sama. Panjang kata CAB adalah 3. Kata kosong ditulis $\varepsilon$, panjangnya nol; ia bukan simbol tambahan.

Himpunan semua kata panjang tepat $n$ ditulis $\Sigma^n$. Jika alfabet memiliki $m$ simbol, setiap posisi memberi $m$ pilihan. Prinsip perkalian memberi

```math
|\Sigma^n|=m^n.
```

Untuk $n=0$, hanya ada kata kosong, sesuai dengan $m^0=1$. Himpunan seluruh kata berhingga adalah $\Sigma^*=\bigcup_{n\ge0}\Sigma^n$. Walaupun alfabet berhingga, himpunan kata tak berhingga; setiap kata individual tetap berhingga.

**Konkatenasi** (Latin *catena*, rantai) adalah penggabungan urutan. Jika $u=AB$ dan $v=CA$, maka $uv=ABCA$, sedangkan $vu=CAAB$. Konkatenasi asosiatif, sebab menempelkan tiga urutan tidak mengubah urutan akhir; tidak selalu komutatif.

**Sintaks** (Yunani *syntaxis*, susunan) berkaitan dengan bentuk dan aturan pembentukan ekspresi. **Semantik** (Yunani *semantikos*, yang berkaitan dengan pengertian tanda) adalah interpretasi atau makna.

Misalkan empat kata AA, AB, BA, BB digunakan sebagai kode warna. Semua sah secara sintaks, tetapi arti masing-masing baru ada setelah konvensi diberikan. Bila seorang pembaca menafsirkan AB sebagai merah dan orang kedua sebagai hijau, sintaks sama tetapi interpretasi berbeda.

Mesin dapat menjalankan aturan simbol tanpa mengetahui maknanya bagi manusia. Mengubah AB menjadi BA dapat didefinisikan serta diuji tanpa mengetahui warna yang diwakilinya. Pertanyaan tentang pemahaman manusia atau kognisi lebih luas daripada definisi komputasi formal di sini.

K1 Turing §1 memakai simbol pada petak pita dalam aturan formal. K4 Shannon, Pendahuluan dan §1, membedakan pilihan pesan dan pembawa sinyal.

## PCO02.03 — Pengodean, pembacaan balik dan ambiguitas

### Dua fungsi

Kita ingin menyimpan empat data $\{0,1,2,3\}$ dengan alfabet $\{A,B\}$.

| Data | Kode |
|---:|---|
| 0 | AA |
| 1 | AB |
| 2 | BA |
| 3 | BB |

Pengodean (*encoding*) ialah fungsi $E:D\to C$ dari data menuju kode. Pembacaan balik (*decoding*) ialah fungsi $R:E(D)\to D$ pada kode sah. Syarat perjalanan pulang-pergi:

```math
R(E(d))=d\quad\text{untuk semua }d\in D.
```

Tidak harus semua kata alfabet menjadi kode sah. Kode dapat mempunyai pola cadangan yang menandakan data tak sah atau tidak dipakai.

### Teorema pembacaan balik

Jika $R(E(d))=d$ untuk semua $d$, maka $E$ harus injektif. Sebab jika $E(a)=E(b)$, terapkan $R$:

```math
a=R(E(a))=R(E(b))=b.
```

Sebaliknya, jika $E$ injektif, setiap pola pada gambar $E(D)$ mempunyai tepat satu prapeta. Definisikan $R(c)$ sebagai prapeta itu. Maka $R(E(d))=d$.

Bukti ini tentang fungsi, bukan jaminan bahwa sensor fisik selalu membaca pola tanpa kesalahan. Bila dua kondisi fisik berbeda salah terbaca sama padahal spesifikasi perlu membedakannya, realisasi pengodeannya gagal.

### Panjang tetap dan panjang variabel

Untuk enam data, dua simbol biner panjang dua hanya memberi empat kode. Tidak ada pengodean injektif seluruh enam data. Panjang tiga memberi delapan kode; dua dapat dicadangkan.

Panjang variabel membawa masalah baru. Misalkan $E(a)=A$, $E(b)=AB$, $E(c)=B$. Ketiga kode berbeda secara individual, tetapi aliran AB dapat berarti $b$ atau $ac$. Injektivitas simbol tunggal tidak menjamin pemecahan urutan unik.

Salah satu solusi adalah kode **bebas-prefiks** (*prefix-free*): tidak ada kata kode yang menjadi awalan kata kode lain. Contoh A, BA, BB. Baca aliran sah dari awal hingga memperoleh kata kode pertama. Tidak ada kata kode lebih panjang yang berawalan kata itu. Kemudian ulangi proses untuk sisa aliran.

Bukti unik: jika dua pemecahan memiliki kata pertama berbeda, kata pertama yang lebih pendek harus menjadi awalan yang lebih panjang, kontradiksi. Hapus kata pertama sama dan gunakan induksi pada panjang aliran yang tersisa. Kita mengizinkan hanya kata kode panjang positif, sebab kode kosong dapat disisipkan tanpa menambah panjang aliran.

Sumber K4 Pendahuluan dan §1 menempatkan pengodean dan rekonstruksi pesan pada dua sisi saluran. Bukti injektivitas dan bebas-prefiks di atas diturunkan dari fungsi; teori kode optimal disimpan untuk domain berikutnya.

## PCO02.04 — Kesetaraan representasi dan operasi yang dilestarikan

### Penerjemahan tanpa mengubah nilai

Gunakan kode $E_1$ dari tabel bagian 2.3 dan kode kedua $E_2$ dengan 0→BB, 1→BA, 2→AB, 3→AA. Keduanya injektif, dengan pembacaan balik masing-masing $R_1,R_2$.

Definisikan penerjemah

```math
T=E_2\circ R_1.
```

Artinya baca nilai menurut kode pertama, kemudian kodekan menurut kode kedua. Implementasi fisik boleh menggunakan tabel langsung yang menghasilkan fungsi sama.

Bukti:

```math
T(E_1(d))=E_2(R_1(E_1(d)))=E_2(d).
```

Invers pada gambar kode kedua adalah $E_1\circ R_2$. Kedua kode ekuivalen dalam arti mempertahankan seluruh nilai dan dapat diterjemahkan balik. Mereka tidak harus identik secara fisik atau mempunyai biaya sama.

### Komutasi operasi

Ambil fungsi $f(d)=(d+1)\bmod4$. Suatu operasi pada kode $\widehat f$ dinilai benar jika

```math
\widehat f(E(d))=E(f(d)).
```

Dua jalan memberi hasil sama: hitung dahulu pada data lalu kodekan, atau kodekan dahulu lalu jalankan operasi kode. Hubungan ini disebut diagram komutatif.

Pada kode pertama, tabel operasi ialah AA→AB→BA→BB→AA. Pada kode kedua, BB→BA→AB→AA→BB. Tabel berbeda sebagai pola tetapi mewakili fungsi matematika yang sama.

Jika $\widehat f=E\circ f\circ R$ pada gambar sah, komutasi mengikuti $R(E(d))=d$. Sebaliknya jika komutasi berlaku, operasi pada kode sah ditentukan unik; cara pelaksanaannya dapat berbeda.

### Abstraksi banyak-ke-satu

Tidak semua pemetaan abstraksi membutuhkan rincian asli. Contoh $A(n)=n\bmod2$, yang mengabaikan besar bilangan. Kapan operasi $f$ memiliki operasi terinduksi pada paritas?

Syarat perlu dan cukup:

```math
A(x)=A(y)\Longrightarrow A(f(x))=A(f(y)).
```

Jika syarat berlaku, definisikan $\overline f(A(x))=A(f(x))$. Definisi tidak bergantung pada wakil $x$, sehingga sah. Jika syarat gagal, satu nilai abstrak menuntut dua keluaran berbeda, sehingga tidak ada fungsi terinduksi demikian.

Contoh $f(n)=n+1$: paritas bertukar, jadi operasi pada kelas paritas cukup. Noncontoh $g(n)=\lfloor n/2\rfloor$. Bilangan 0 dan 2 sama-sama genap, tetapi $g(0)=0$ dan $g(2)=1$ memiliki paritas berbeda.

K2a §2 menyediakan motivasi hubungan formal dan konkret; argumen fungsi terinduksi di sini merupakan derivasi matematika, bukan klaim bahwa setiap penyamaan fisik otomatis valid.

## PCO02.05 — Informasi sebagai jumlah kemungkinan dan ketidakpastian

### Kapasitas pengodean

$n$ posisi biner bebas memiliki $2^n$ pola. Agar $M$ data berbeda dapat dikodekan dengan panjang tetap, harus berlaku $2^n\ge M$.

Ambil logaritma basis dua:

```math
n\ge\log_2 M.
```

Karena panjang harus bulat, minimum adalah $\lceil\log_2 M\rceil$. Lambang $\lceil x\rceil$ membulatkan ke bilangan bulat terkecil yang tidak kurang dari $x$.

Untuk 10 pilihan, tiga posisi memberi 8 pola tidak cukup. Empat posisi memberi 16 pola, cukup untuk menetapkan kode berbeda bagi seluruh 10 pilihan.

**Bit** adalah singkatan dari binary digit, istilah yang dalam Shannon (1948) dikreditkan kepada J. W. Tukey. Dalam teori informasi satu bit adalah satuan logaritma basis dua; pada perangkat digital istilah juga dipakai untuk satu posisi biner. Kedua pengertian berkaitan tetapi perlu membedakan kapasitas, ketidakpastian dan panjang fisik.

Mengapa logaritma? Jika sistem pertama mempunyai $M$ kemungkinan dan yang kedua $N$ pilihan bebas, total kombinasi $MN$. Maka

```math
\log_2(MN)=\log_2 M+\log_2 N.
```

Jika dua posisi biner harus sama, hanya AA dan BB yang sah. Kapasitas pilihan menjadi satu bit walaupun panjang kodenya dua posisi.

Dua pesan dengan panjang sama bisa mempunyai makna sangat berbeda. Ukuran jumlah pilihan atau ketidakpastian tidak mengukur kebenaran, nilai estetika ataupun kegunaan pesan.

### Entropi Shannon

Bila kejadian bersifat diskret dengan probabilitas $p_i\ge0$ dan $\sum_i p_i=1$, entropinya didefinisikan

```math
H=-\sum_{i:p_i>0}p_i\log_2 p_i.
```

Kontribusi peluang nol diberi nilai nol melalui limit $p\log p\to0$ saat $p\downarrow0$.

Jika satu kejadian pasti, $H=-\log_2 1=0$. Jika empat kejadian sama peluangnya, masing-masing $1/4$:

```math
H=-4\cdot\tfrac14\log_2(1/4)=2.
```

Untuk peluang $3/4,1/4$, entropi kira-kira 0,811 bit. Nilai pecahan ini bukan sebagian sakelar, melainkan ukuran rata-rata ketidakpastian distribusi.

### Batas entropi

Untuk $M$ nilai yang mungkin, $0\le H\le\log_2 M$. Batas bawah mengikuti $p_i\le1$ sehingga $-p_i\log_2 p_i\ge0$.

Gunakan ketaksamaan kalkulus $\ln x\le x-1$ untuk $x>0$. Terapkan kepada $x=1/(Mp_i)$ untuk setiap peluang positif:

```math
\sum_{i:p_i>0}p_i\ln\!\left(\frac1{Mp_i}\right)
\le\sum_{i:p_i>0}\left(\frac1M-p_i\right)
=\frac{k}{M}-1\le0,
```

dengan $k$ banyaknya peluang positif. Kiri sama dengan $H\ln2-\ln M$. Kesamaan memerlukan $k=M$ dan $p_i=1/M$ untuk semua $i$, yakni distribusi seragam.

K4 Shannon Pendahuluan dan §6 memberi ukuran logaritmik dan entropi beserta sifatnya. Bukti batas memakai fondasi kalkulus kita. Kita tidak menyamakan entropi dengan panas fisik, panjang kode individual, atau makna manusiawi. Teorema pengodean dan hubungan fisik dibahas terpisah.

## PCO02.06 — Mesin beda hingga sebagai jembatan matematika dan komputasi

### Bisakah penjumlahan menghasilkan kuadrat?

Computer History Museum menjelaskan prinsip Difference Engine Babbage: metode beda hingga dapat menghasilkan tabel polinomial dengan penjumlahan berulang. Desain Difference Engine No. 2 memiliki penyimpanan untuk tujuh orde beda dan nilai 31 digit. Ini perangkat khusus dengan batas kapasitas, bukan komputer universal.

Kita mempelajari model matematika tiga register, tanpa mengklaim membangun replika.

**Register** di sini berarti tempat yang menyimpan suatu nilai agar bisa dipakai pada operasi berikutnya; pemakaian teknis ini berkembang dari makna pencatatan atau penyimpanan rekaman. Ambil $F$ (nilai fungsi), $D$ (beda pertama maju), dan $C$ (beda kedua).

Untuk $f(n)=n^2$,

```math
f(n+1)-f(n)=2n+1,
```

```math
[f(n+2)-f(n+1)]-[f(n+1)-f(n)]=2.
```

Keadaan awal $(F,D,C)=(0,1,2)$. Satu transisi **serentak** dengan nilai lama:

```math
(F,D,C)\longmapsto(F+D,D+C,C).
```

Kedua ruas kanan memakai keadaan sebelum langkah.

| $n$ | $F$ | $D$ | $C$ |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 2 |
| 1 | 1 | 3 | 2 |
| 2 | 4 | 5 | 2 |
| 3 | 9 | 7 | 2 |
| 4 | 16 | 9 | 2 |
| 5 | 25 | 11 | 2 |

### Bukti induksi

Klaim $F_n=n^2,D_n=2n+1,C_n=2$ untuk semua $n\ge0$. Benar pada nol. Bila benar di $n$, transisi memberi

```math
F_{n+1}=n^2+2n+1=(n+1)^2,
```

```math
D_{n+1}=2n+1+2=2(n+1)+1.
```

$C$ tetap. Induksi membuktikan klaim untuk domain matematika. Dalam perangkat fisik, langkah hanya valid selama register dapat menyimpan nilainya dan transisi sesuai spesifikasi.

Ubah awal menjadi $(0,3,2)$. Aturan yang sama menghasilkan $F=0,3,8,15,24,35,\ldots$. Kini $F_n=n^2+2n,D_n=2n+3$. Pembuktian induksi serupa. Aturan tidak berubah; nilai awal membawa informasi berbeda mengenai polinomial.

### Mengapa urutan pembaruan penting?

Jika operator menulis $D\leftarrow D+C$ terlebih dahulu, lalu $F\leftarrow F+D$ memakai $D$ baru, dari $(0,1,2)$ hasilnya $(3,3,2)$, bukan $(1,3,2)$.

Museum memakai konvensi beda mundur dari nilai sebelumnya ke nilai saat ini; dengan definisi itu menaikkan beda dahulu dapat benar. Definisikan $B_n=f(n)-f(n-1)$. Untuk kuadrat, $B_0=-1$ setelah memperluas rumus ke $n=-1$. Mulai $(F,B,C)=(0,-1,2)$, perbarui $B\leftarrow B+C$, kemudian $F\leftarrow F+B$. Hasil pertama $F=1$.

Dua metode benar dengan definisi berbeda. Kesalahan terjadi bila definisi beda maju dicampur dengan urutan pembaruan beda mundur.

### Orde lebih tinggi

Untuk polinomial $f$ berderajat $k$, $\Delta f(n)=f(n+1)-f(n)$ berderajat paling besar $k-1$. Pangkat tertinggi saling hapus: koefisien pangkat $k$ pada $f(n+1)$ dan $f(n)$ sama. Ulangi hingga $k$ kali dan beda menjadi konstan.

Simpan $V_j(n)=\Delta^j f(n)$ untuk $j=0,\ldots,k$. Definisi beda memberi

```math
V_j(n+1)=V_j(n)+V_{j+1}(n),\qquad j<k.
```

Register terakhir tetap. Bila memperbarui langsung dalam satu array, kerjakan dari indeks 0 menuju $k-1$ agar sumber berikutnya belum berubah, atau gunakan salinan nilai lama.

Untuk $f(n)=n^3$, nilai awal 0,1,8,27 memberi beda pertama 1,7,19; beda kedua 6,12; beda ketiga 6. Register awal $(0,1,6,6)$, langkah berikutnya $(1,7,12,6)$ lalu $(8,19,18,6)$.

### Batas kapasitas

Jika register hanya memuat 0–99, kuadrat pada $n=9$ menghasilkan $(81,19,2)$, sah. Langkah selanjutnya meminta nilai 100. Tanpa kebijakan overflow yang jelas, langkah itu tidak valid. Kebijakan modulo 100 akan menghasilkan 0, yaitu $n^2\bmod100$, bukan kuadrat biasa.

Mesin tetap yang hanya melakukan transisi ini adalah mekanisme khusus. Kemampuan mengubah nilai awal bukan bukti kemampuannya membaca setiap program atau mensimulasikan setiap mesin Turing.

K5 Computer History Museum, Principle of the Difference Engines, menjelaskan prinsip dan konvensi beda mundur. Seluruh contoh di atas adalah rancangan matematika orisinal dengan konvensi beda maju yang dinyatakan; bukan hasil uji perangkat fisik.

## Latihan bertingkat

**1.** Roda dengan 8 dan 10 putaran. Bila abstraksi hanya paritas, apa nilai abstrak keduanya?

**2.** Apakah abstraksi soal 1 cukup untuk menjawab apakah putaran lebih dari sembilan?

**3.** Jika dua voltase dibaca sebagai nilai logis sama, apakah keduanya pasti identik secara fisik?

**4.** Untuk alfabet empat simbol, hitung banyak kata sepanjang tiga.

**5.** Berapa banyak kata kosong di $\Sigma^0$?

**6.** Jika $u=AB,v=CC$, tuliskan $uv$ dan $vu$.

**7.** Kode biner panjang tetap untuk lima nilai: berapa panjang minimum dan pola cadangan?

**8.** Jika dua nilai berbeda disandikan AB, bisakah decoder benar untuk keduanya?

**9.** Kode A, BA, BB masing-masing bermakna $x,y,z$. Pecahkan aliran ABABBA.

**10.** Untuk kode A, AB, B, berikan dua pemecahan berbeda aliran ABAB.

**11.** Apakah AA, AB, BA, BB bebas-prefiks?

**12.** Mengapa kode kosong bermasalah dalam aliran kode tanpa pemisah?

**13.** Terjemahkan BA dari kode pertama ke kode kedua pada bagian 2.4.

**14.** Terjemahkan AA dari kode kedua ke pertama.

**15.** Terapkan $f(d)=(d+1)\bmod4$ pada kode pertama BB.

**16.** Jika operasi kode selalu menghasilkan AA, berikan penyangkal untuk klaim ia merealisasikan $f$ soal 15.

**17.** Jika $A(n)=n\bmod3,f(n)=n+2$, apakah operasi terinduksi ada? Berikan tabel.

**18.** Jika $A(n)$ adalah paritas dan $g(n)=\lfloor n/2\rfloor$, berikan penyangkal selain 0 dan 2.

**19.** Berapa posisi biner minimal untuk 17 nilai?

**20.** Berapa pola cadangan bagi soal 19?

**21.** Sistem pertama memiliki delapan pilihan bebas dan kedua empat pilihan bebas. Berapa kapasitas gabungan dalam bit?

**22.** Empat simbol biner harus sama. Berapa pola sah dan informasi seragamnya?

**23.** Hitung entropi peluang $(1/2,1/4,1/4)$.

**24.** Hitung entropi $(1,0,0)$, dan bedakan dari panjang kode aktual.

**25.** Jalankan empat transisi dari keadaan maju $(0,1,2)$.

**26.** Dari $(0,3,2)$, hitung $F_4,D_4$ dengan rumus dan periksa jejak.

**27.** Dari $(0,1,2)$, jika operator memperbarui $D$ dahulu dan memakai nilai barunya untuk $F$, hitung hasil satu langkah.

**28.** Tentukan register awal untuk $f(n)=2n^2+3n+1$.

**29.** Gunakan penjumlahan menghitung $F_1,F_2,F_3$ pada soal 28.

**30.** Tentukan empat register awal beda maju $f(n)=n^3$.

**31.** Jalankan dua transisi soal 30, periksa $F_2$.

**32.** Jika register hanya memuat 0–49, untuk kuadrat hingga indeks berapa seluruh register sah?

**33.** Bila semua register dihitung modulo 10, berapa $F_4$ model kuadrat?

**34.** Apakah mengganti register awal menjadi $(0,3,2)$ mengubah aturan transisi?

**35.** Berikan model beda mundur untuk kuadrat dan urutan pembaruannya.

**36.** Buktikan polinomial linear cukup memakai dua register.

## Pembahasan latihan

**1.** Keduanya 0 (genap).

**2.** Tidak. Delapan dan sepuluh memberi jawaban ambang berbeda.

**3.** Tidak. Klasifikasi hanya menyamakan untuk tugas abstrak tertentu.

**4.** $4^3=64$.

**5.** Satu, $\varepsilon$.

**6.** ABCC dan CCAB, berbeda.

**7.** Tiga posisi, $4<5\le8$. Cadangan tiga pola.

**8.** Tidak. Satu pola tak dapat memberi dua keluaran deterministik.

**9.** A, BA, BB, A, yaitu $x,y,z,x$.

**10.** AB AB atau A B A B.

**11.** Ya, panjangnya sama dan polanya berbeda.

**12.** Simbol berkode kosong dapat disisipkan tanpa mengubah aliran, sehingga pemecahan tidak unik.

**13.** BA pertama mewakili 2, diterjemahkan AB.

**14.** AA kedua mewakili 3, menjadi BB.

**15.** BB berarti 3, hasil 0 sehingga AA.

**16.** AA mewakili 0 sehingga harus menjadi AB, bukan AA.

**17.** Ya, kongruensi modulo tiga dipertahankan oleh penjumlahan dua. Tabel 0→2,1→0,2→1.

**18.** 4 dan 6 sama-sama genap; hasil lantai pembagian 2 dan 3 berbeda paritas.

**19.** Lima posisi, $16<17\le32$.

**20.** $32-17=15$.

**21.** $\log_2(8\cdot4)=5$ bit.

**22.** AAAA dan BBBB, dua pola, informasi satu bit.

**23.** $-\tfrac12(-1)-\tfrac14(-2)-\tfrac14(-2)=1{,}5$ bit.

**24.** Entropi nol. Protokol tetap dapat mengalokasikan pola sehingga panjang kode aktual tidak harus nol.

**25.** $(1,3,2)$, $(4,5,2)$, $(9,7,2)$, $(16,9,2)$.

**26.** $F_4=24,D_4=11$. Jejak F: 0,3,8,15,24 dan D: 3,5,7,9,11.

**27.** $(3,3,2)$ karena memakai D baru.

**28.** $f(0)=1,f(1)=6$, beda pertama 5, beda kedua 4. Awal $(1,5,4)$.

**29.** Keadaan $(6,9,4)$, $(15,13,4)$, $(28,17,4)$, sehingga F adalah 6,15,28.

**30.** Nilai awal 0,1,8,27 memberi register $(0,1,6,6)$.

**31.** $(1,7,12,6)$ dan $(8,19,18,6)$, sesuai $2^3=8$.

**32.** Pada $n=7$ keadaan $(49,15,2)$ sah. Langkah berikutnya meminta 64, jadi indeks terakhir 7.

**33.** $16\bmod10=6$. Jejak F modular 0,1,4,9,6.

**34.** Tidak. Aturan sama; data awal berbeda.

**35.** Mulai $(F,B,C)=(0,-1,2)$ dengan beda mundur dan dukungan bilangan bertanda. Perbarui B dahulu dengan C, lalu F dengan B baru.

**36.** Jika $f(n)=an+b$, beda pertama konstan a. Mulai $(F,D)=(b,a)$, transisi $(F+D,D)$. Induksi memberi $F_n=b+na$.

## Evaluasi penguasaan

**E1.** Berikan dua keadaan fisik berbeda dengan abstraksi sama dan pertanyaan yang memerlukan membedakannya.

**E2.** Alfabet lima simbol: hitung kata sepanjang empat, panjang nol, dan panjang paling banyak dua.

**E3.** Buktikan syarat injektivitas dari pembacaan balik tepat.

**E4.** Rancang tiga kode panjang berbeda tetapi bebas-prefiks, dan buktikan pemecahan unik.

**E5.** Buktikan penerjemah $T=E_2\circ R_1$ mempertahankan nilai.

**E6.** Apakah $A(n)=n\bmod4$ dan $f(n)=3n+1$ memberikan operasi terinduksi? Buktikan dan buat tabel.

**E7.** Berapa panjang kode biner tetap minimal untuk 65 nilai dan pola cadangan?

**E8.** Hitung entropi delapan kejadian sama peluang dan satu kejadian pasti, serta jelaskan satuannya.

**E9.** Tentukan register awal $3n^2+n+4$, lalu jalankan tiga langkah.

**E10.** Buktikan rumus $F_n$ dan $D_n$ soal E9 dengan induksi.

**E11.** Jika kapasitas setiap register 0–63, hingga indeks berapa semua register E9 sah?

**E12.** Jelaskan mengapa Difference Engine bukan komputer universal; bedakan bukti matematika dan uji fisik.

## Pembahasan evaluasi

**E1.** Misalnya lampu merah menyala dan lampu biru menyala, keduanya dibaca ON. Abstraksi itu tidak membedakan pertanyaan warna.

**E2.** $5^4=625$; satu kata kosong; $1+5+25=31$ kata panjang maksimal dua.

**E3.** Jika $E(a)=E(b)$ maka $R(E(a))=R(E(b))$. Karena fungsi balik tepat, $a=b$, sehingga pengodean injektif.

**E4.** A, BA, BBA adalah contoh. Tidak ada yang merupakan awalan kata lain. Pada titik pemecahan berbeda pertama, salah satu kata pertama akan menjadi awalan yang lain, kontradiksi. Hapus kata sama dan ulangi hingga habis.

**E5.** $T(E_1(d))=E_2(R_1(E_1(d)))=E_2(d)$. Pemetaan balik pada gambar adalah $E_1\circ R_2$.

**E6.** $x\equiv y\pmod4$ menyebabkan $3x+1\equiv3y+1\pmod4$. Tabel 0→1,1→0,2→3,3→2.

**E7.** Tujuh posisi, $64<65\le128$. Cadangan 63.

**E8.** Seragam delapan kejadian memberi $\log_2 8=3$ bit. Kejadian pasti memberi nol. Basis dua menentukan satuan bit.

**E9.** $F=4,D=4,C=6$. Langkah $(8,10,6)$, $(18,16,6)$, $(34,22,6)$.

**E10.** Klaim $F_n=3n^2+n+4,D_n=6n+4,C=6$. Benar pada nol. Jika benar pada n, $F_{n+1}=3n^2+7n+8=3(n+1)^2+(n+1)+4$, dan $D_{n+1}=6n+10=6(n+1)+4$.

**E11.** Pada $n=4$, $(56,28,6)$ sah. Pada $n=5$, F meminta 84. Karena register meningkat atau tetap, indeks terbesar 4.

**E12.** Difference Engine menghitung keluarga tabel dengan aturan khusus dan batas penyimpanan; mengubah nilai awal bukan bukti universalitas. Induksi menjamin tabel dalam model. Fisik memerlukan verifikasi penjumlahan, kapasitas, representasi, urutan serta toleransi.

Target penguasaan 10/12; E3, E6 dan E10 wajib dapat dijelaskan sendiri. Bila salah urutan register, tulis ulang ruas kanan dengan indeks keadaan lama.

## Referensi yang dipakai langsung

- K1 Turing, *On Computable Numbers*, §§1–2 hlm.231–233, [teks asli](https://theory.stanford.edu/~trevisan/cs172-07/turing36.pdf).
- K2a Chalmers, *A Computational Foundation for the Study of Cognition*, [teks penulis §2](https://consc.net/papers/computation.html). Penulis menjelaskan bahwa §2 juga dimuat pada artikel K2 tahun 1994; tidak mencampurkan pagination kedua versi.
- K4 Shannon, *A Mathematical Theory of Communication*, 1948, [reprint dengan koreksi](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), Pendahuluan, Part I §§1,6 (halaman reprint 1–4 dan 10–12). Kapasitas, pesan, pengodean dan entropi; bukan penuntasan seluruh teori informasi.
- K5 [Computer History Museum, How it Works](https://www.computerhistory.org/babbage/howitworks), bagian Principle of the Difference Engines. Konvensi beda mundur museum dan beda maju model kita dibedakan; contoh, derivasi dan seluruh soal disusun orisinal.

- Rujukan etimologi: [abstraction](https://www.etymonline.com/word/abstraction), [syntax](https://www.etymonline.com/word/syntax), [entropy](https://www.etymonline.com/word/entropy). Asal istilah bukan bukti sifat matematis.

Berikutnya: logika diskret, relasi, graf transisi, keterjangkauan, invarian dan terminasi.
