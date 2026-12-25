# Bab 11.1 C — Model kuantum dan batas simulasi klasik

Dalam komputasi probabilistik, suatu konfigurasi tertentu terjadi dengan peluang tertentu. Model kuantum juga menghasilkan peluang ketika diukur, tetapi cara mendapatkan peluang itu berbeda. Sebelum pengukuran, kita menggambarkan keadaan dengan amplitudo kompleks yang dapat saling menambah dan meniadakan.

Bagian ini mengembangkan model matematis ideal, bukan petunjuk membuat perangkat fisik kuantum. Kita menggunakan aljabar linear kompleks yang telah dipelajari sebelumnya.

## PCO11.07 — Keadaan kuantum, pengukuran dan gerbang

### Bit klasik, qubit dan amplitudo

Istilah *qubit* merupakan gabungan *quantum bit*. Satu bit klasik memiliki dua nilai 0 atau 1. Qubit memiliki dua keadaan basis yang dilambangkan

```math
|0\rangle=\begin{pmatrix}1\\0\end{pmatrix},
\qquad |1\rangle=\begin{pmatrix}0\\1\end{pmatrix}.
```

Notasi $|v\rangle$ disebut ket dalam notasi Dirac. Ini bukan operasi nilai mutlak; ket adalah notasi vektor. Keadaan murni qubit adalah vektor kompleks satuan:

```math
|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,
\qquad |\alpha|^2+|\beta|^2=1.
```

Koefisien $\alpha,\beta$ disebut amplitudo. Amplitudo bukan probabilitas: ia dapat negatif atau kompleks. Probabilitas pada pengukuran basis standar mengikuti aturan Born:

```math
\Pr(0)=|\alpha|^2,\qquad \Pr(1)=|\beta|^2.
```

Sebagai contoh, untuk

```math
|\psi\rangle=\frac{\sqrt3}{2}|0\rangle
+\frac{i}{2}|1\rangle,
```

peluang mengamati 0 adalah $3/4$ dan 1 adalah $1/4$.

Jika pengukuran menghasilkan 1, keadaan setelah pengukuran basis ideal adalah $|1\rangle$ (fase global bisa diabaikan). Pengukuran ulang langsung pada basis sama menghasilkan satu dengan pasti. Kita tidak membaca dua amplitudo sekaligus; kita memperoleh satu hasil acak menurut distribusi tersebut.

### Fase global dan relatif

Perkalian seluruh keadaan dengan $e^{i\theta}$ tidak mengubah probabilitas pengukuran, bahkan setelah menerapkan gerbang unitary apa pun. Karena linearitas,

```math
U(e^{i\theta}|\psi\rangle)
=e^{i\theta}U|\psi\rangle.
```

Kuadrat modulus setiap komponen tetap. Ini disebut fase global.

Fase relatif mengubah hubungan antara komponen. Bandingkan

```math
|+\rangle=\frac{|0\rangle+|1\rangle}{\sqrt2},
\qquad
|-\rangle=\frac{|0\rangle-|1\rangle}{\sqrt2}.
```

Keduanya memberikan peluang $1/2$ untuk tiap hasil dalam basis standar. Tetapi tidak ada satu fase global yang mengubah kedua komponen $|+\rangle$ menjadi $|-\rangle$. Kita akan melihat bahwa gerbang tertentu membedakannya secara deterministik.

### Gerbang uniter

Gerbang pada keadaan murni tertutup diwakili matriks uniter $U$, yaitu

```math
U^\dagger U=I,
```

dengan $U^\dagger=\overline U^{\,T}$, transpose konjugat. Jangan menggantinya dengan transpose biasa pada matriks kompleks.

Notasi bra $\langle\psi|$ merepresentasikan $(|\psi\rangle)^\dagger$. Norma dipertahankan:

```math
\|U|\psi\rangle\|^2
=\langle\psi|U^\dagger U|\psi\rangle
=\langle\psi|\psi\rangle=1.
```

Matriks uniter dapat dibalik, dengan invers $U^\dagger$.

Tiga gerbang dasar:

```math
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\quad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\quad
H=\frac1{\sqrt2}
\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
```

X menukar keadaan basis, Z membalik tanda komponen basis 1, dan H (Hadamard) mengubah basis standar menjadi basis plus/minus. Ketiganya uniter dan masing-masing kuadratnya $I$.

Hitung langsung:

```math
H|0\rangle=|+\rangle,\qquad H|1\rangle=|-\rangle.
```

Karena $H^2=I$, maka $H|+\rangle=|0\rangle$ dan $H|-\rangle=|1\rangle$. Jadi dua keadaan dengan distribusi ukur standar sama dapat dibedakan dengan menerapkan H dahulu.

### Interferensi

Interferensi berarti amplitudo untuk kemungkinan yang sama saling menambah sebelum kuadrat modulus diambil. Sebagai contoh,

```math
H Z H|0\rangle=H Z|+\rangle=H|-\rangle=|1\rangle.
```

Namun $HH|0\rangle=|0\rangle$. Jika kita beralih ke bit klasik acak setelah gerbang H pertama, fase relatif hilang. Dalam model kuantum, informasi fase menentukan interferensi berikutnya.

Inilah sebab sebuah sistem kuantum bukan sekadar menyimpan tabel probabilitas klasik dan mengacak setiap hasil secara langsung. Meski begitu, tidak berarti ia dapat mengeluarkan semua amplitudo melalui satu pengukuran.

### Beberapa qubit dan hasil kali tensor

Dua qubit memiliki basis $|00\rangle,|01\rangle,|10\rangle,|11\rangle$. Gunakan urutan tersebut. Keadaan gabungan

```math
|\psi\rangle=\sum_{a,b\in\{0,1\}}c_{ab}|ab\rangle,
\qquad \sum_{a,b}|c_{ab}|^2=1.
```

Jika qubit pertama berada dalam $\alpha|0\rangle+\beta|1\rangle$ dan kedua dalam $\gamma|0\rangle+\delta|1\rangle$, keadaan produk tensor:

```math
(\alpha|0\rangle+\beta|1\rangle)\otimes
(\gamma|0\rangle+\delta|1\rangle)
=\alpha\gamma|00\rangle+\alpha\delta|01\rangle+
\beta\gamma|10\rangle+\beta\delta|11\rangle.
```

Contoh $|+\rangle\otimes|1\rangle=(|01\rangle+|11\rangle)/\sqrt2$. Pengukuran keduanya memberi 01 atau 11, masing-masing peluang setengah.

Keadaan terbelit (entangled) adalah keadaan gabungan yang tidak dapat dituliskan sebagai satu produk keadaan subsistem. Contoh keadaan Bell:

```math
|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2.
```

Buktikan bukan produk. Jika dapat difaktorkan, $\alpha\gamma=1/\sqrt2$ dan $\beta\delta=1/\sqrt2$ memaksa keempat faktor bukan nol. Tetapi koefisien $|01\rangle=\alpha\delta$ harus nol. Kontradiksi.

Gerbang CNOT mempunyai kontrol qubit pertama dan target qubit kedua. Ia memetakan basis:

```math
|a,b\rangle\longmapsto|a,a\oplus b\rangle.
```

Ini permutasi basis, sehingga matriksnya uniter. Jika keadaan awal $|00\rangle$, terapkan H pada qubit pertama (gerbang $H\otimes I$), lalu CNOT:

```math
|00\rangle
\longmapsto\frac{|00\rangle+|10\rangle}{\sqrt2}
\longmapsto\frac{|00\rangle+|11\rangle}{\sqrt2}.
```

### Pengukuran parsial

Jika hanya qubit pertama diukur, peluang hasil $a$ adalah jumlah kuadrat modulus amplitudo dengan indeks pertama $a$:

```math
p(a)=\sum_b |c_{ab}|^2.
```

Bila $p(a)>0$, keadaan setelah hasil tersebut pada sistem gabungan adalah

```math
\frac{\sum_b c_{ab}|ab\rangle}{\sqrt{p(a)}}.
```

Normalisasi diperlukan karena proyeksi hanya menyisakan sebagian dari norma awal. Hasil dengan probabilitas nol tidak dapat digunakan sebagai penyebut.

Untuk Bell, peluang hasil 0 pada qubit pertama adalah $1/2$, lalu keadaan gabungan $|00\rangle$; untuk hasil 1, keadaan $|11\rangle$. Jadi hasil kedua selalu sama dengan hasil pertama pada basis ini.

Korelasi tersebut tidak merupakan komunikasi lebih cepat dari cahaya. Pengamat pada qubit kedua tanpa mengetahui hasil pertama tetap melihat distribusi 0/1 setengah-setengah. Bahkan operasi uniter $U$ pada qubit pertama tidak mengubah peluang lokal tertentu pada qubit kedua. Jika koefisien bagi hasil kedua $b$ ditulis sebagai vektor $v_b=(c_{0b},c_{1b})^T$, perubahan lokal memberi $Uv_b$, dengan norma yang sama. Maka

```math
p'(b)=\|Uv_b\|^2=\|v_b\|^2=p(b).
```

Jika pengamat pertama memilih melakukan pengukuran tanpa menyampaikan hasil, distribusi kedua juga adalah campuran kondisional yang menghasilkan probabilitas marginal semula menurut hukum probabilitas total. Hasil bersama bisa menunjukkan korelasi, tetapi komunikasi untuk membandingkan hasil tetap diperlukan.

## PCO11.08 — Sirkuit kuantum, BQP dan simulasi klasik

### Sirkuit yang boleh dihitung biayanya

Sirkuit kuantum adalah daftar gerbang yang bekerja pada register qubit, diikuti pengukuran pada qubit keluaran. Untuk model kelas kompleksitas, pilih himpunan gerbang terbatas efektif (misalnya himpunan universal yang gerbangnya bekerja pada paling banyak jumlah qubit konstan dan entri dapat dihitung hingga presisi yang dikehendaki dalam waktu polinomial terhadap jumlah bit presisi).

Ukuran sirkuit adalah jumlah gerbang dari himpunan tersebut; kedalaman jumlah lapisan gerbang yang tidak saling bertumpang tindih dan memenuhi ketergantungan. Jumlah qubit juga dihitung sebagai sumber daya.

Satu matriks uniter $2^m\times2^m$ sembarang pada $m$ qubit tidak otomatis dihitung sebagai satu gerbang, walaupun matriks itu secara matematis uniter. Deskripsinya dapat memiliki eksponensial banyak entri, bahkan parameter yang tidak bisa dihitung. Jika kita mengizinkan matriks semacam itu secara gratis, model biaya kehilangan makna.

Serupa dengan rangkaian klasik, sebuah sirkuit tetap hanya cocok untuk masukan panjang tertentu. Kelas waktu polinomial kuantum mempergunakan keluarga sirkuit seragam: pembuat deterministik polinomial mengeluarkan deskripsi $C_n$ dari $1^n$ (atau model ekuivalen yang efektif), dengan ukuran dan jumlah qubit polinomial.

### Kemampuan reversibel

Gerbang klasik OR biasa tidak dapat diterapkan sebagai operasi uniter dua input menuju satu output dengan membuang informasi lain. Banyak pasangan berbeda menghasilkan bit yang sama. Sebaliknya, gerbang Toffoli memetakan

```math
|a,b,c\rangle\longmapsto|a,b,c\oplus ab\rangle.
```

Jika bit target mula-mula nol, bit akhirnya bernilai AND dari $a,b$, sementara input tetap disimpan. Pemetaan basis ini satu-satu dan inversnya sama dengan dirinya. Gabungan X, CNOT dan Toffoli dapat mewujudkan rangkaian Boolean dengan ancilla (qubit bantuan) yang menyimpan hasil antara. Jumlah gerbang dan ancilla bertambah polinomial untuk perhitungan klasik berbatas waktu polinomial. Ancilla dapat dibersihkan dengan membalik langkah jika model membutuhkan kebersihan setelah hasil disalin ke register yang disiapkan; kita tidak memakai penghapusan tak reversibel sebagai gerbang uniter.

Untuk bit acak adil, siapkan $|+\rangle=H|0\rangle$. Jika segera diukur, hasil bit adil. Alternatif, siapkan register bit acak independen dalam keadaan superposisi seragam, gunakan sebagai kontrol perhitungan reversibel, lalu abaikan register itu ketika mengukur keluaran. Karena register menyimpan label bit acak yang ortogonal, peluang keluaran merupakan rata-rata di semua label, persis distribusi PTM klasik. Jadi model kuantum dapat menyimulasikan algoritme probabilistik pada batas biaya polinomial. Pilih himpunan gerbang yang menyertakan gerbang reversibel tersebut atau dapat mengaproksimasinya dengan galat cukup kecil.

### BQP

BQP (*bounded-error quantum polynomial time*) adalah kelas bahasa keputusan yang mempunyai keluarga sirkuit kuantum seragam berukuran polinomial, dengan peluang jawaban benar paling sedikit $2/3$ pada setiap masukan.

```math
x\in L\implies\Pr[\text{output}=1]\ge2/3,
\quad
x\notin L\implies\Pr[\text{output}=1]\le1/3.
```

Dua keputusan dapat diulang dengan register baru yang independen; pengukuran akhir mayoritas menurunkan galat secara eksponensial dengan bukti yang sama seperti BPP. Jadi konstanta $2/3$ bukan angka sakral; celah tetap dari $1/2$ dapat diperkuat.

Dari simulasi probabilistik tadi,

```math
P\subseteq BPP\subseteq BQP.
```

Kita belum mengetahui apakah inklusi $BPP\subseteq BQP$ ketat dalam pengertian seluruh bahasa. Algoritme kuantum tertentu memberi percepatan dibanding algoritme klasik yang diketahui, tetapi itu bukan secara umum batas bawah atas semua algoritme klasik. Hubungan $NP$ dengan $BQP$ sebagian besar terbuka; tidak boleh menyimpulkan setiap masalah NP-complete masuk atau tidak masuk BQP.

### Mengapa keadaan $2^m$ dimensi bukan keluaran $2^m$ bit

Keadaan $m$ qubit memerlukan $2^m$ amplitudo dalam representasi vektor penuh. Misalnya H pada tiap qubit awal memberi

```math
H^{\otimes m}|0^m\rangle
=2^{-m/2}\sum_{z\in\{0,1\}^m}|z\rangle.
```

Satu pengukuran basis menghasilkan salah satu string $z$ sepanjang $m$, setiap string berpeluang $2^{-m}$; tidak menghasilkan daftar seluruh string atau koefisiennya.

Jika perhitungan melakukan fungsi $f$ secara koheren pada superposisi input dengan register bantuan, keadaan akhir dapat menyimpan keterkaitan semua input dengan hasil masing-masing. Namun mengukur salah satu input dan hasil keluaran hanya memberi satu pasangan. Algoritme kuantum yang berhasil harus merancang interferensi atau struktur pengukuran agar sifat global yang diinginkan tampak dengan probabilitas cukup tinggi.

### Simulasi vektor penuh dalam waktu eksponensial

Andaikan ada $m=\operatorname{poly}(n)$ qubit, $T=\operatorname{poly}(n)$ gerbang, dan setiap gerbang bertindak pada paling banyak $k$ qubit tetap. Simulasi klasik dapat menyimpan vektor $2^m$ amplitudo. Untuk setiap gerbang, kelompokkan amplitudo dengan indeks qubit lain tetap, perbarui blok ukuran $2^k$ melalui perkalian matriks lokal. Biaya aritmetika per gerbang $O(2^m)$ karena $k$ konstanta.

Kita tidak mengasumsikan aritmetika kompleks presisi tak terbatas gratis. Ambil presisi polinomial yang cukup. Secara konseptual, aproksimasi setiap gerbang $\widetilde U_i$ dengan norma operator galat $\varepsilon$ dari $U_i$. Produk sebenarnya uniter, produk aproksimasi memiliki norma paling banyak $(1+\varepsilon)^T$. Rumus perbedaan produk secara teleskopik memberi batas norma galat kumulatif paling banyak

```math
T\varepsilon(1+\varepsilon)^{T-1}.
```

Jika $\varepsilon$ dipilih jauh lebih kecil daripada $1/T$, galat akhir dapat dibuat kecil dibanding celah penerimaan BQP. Pembulatan aritmetika tiap langkah juga dihitung: galat per komponen perlu lebih kecil karena ada $2^m$ komponen, tetapi jumlah bit presisi yang diperlukan tetap polinomial dalam $m,T$ dan logaritma kebalikan galat target. Dengan demikian probabilitas penerimaan dapat dihitung cukup akurat untuk membedakan ambang $1/3$ dan $2/3$ dalam waktu $2^{\operatorname{poly}(n)}$.

Maka $BQP\subseteq EXP$ untuk model gerbang efektif tersebut. Ini simulasi eksponensial, bukan simulasi polinomial umum.

### Ruang polinomial melalui jumlah lintasan

Bahkan ruang dapat diperbaiki tanpa menjanjikan waktu cepat. Amplitudo sebuah keadaan basis akhir adalah jumlah produk amplitudo transisi melalui semua lintasan basis.

Untuk gerbang lokal $k$ qubit, dari satu keadaan basis terdapat paling banyak $b=2^k$ kemungkinan keadaan basis setelah gerbang. Jadi terdapat paling banyak $b^T$ lintasan sepanjang $T$. Enumerasi lintasan secara mendalam menyimpan daftar pilihan, indeks basis $m$ bit, dan produk amplitudo transisi; penggunaan ruang polinomial karena $T,m$ polinomial.

Untuk menghitung amplitudo akhir $z$, jumlahkan kontribusi hanya lintasan yang berakhir pada $z$. Lalu hitung peluang penerimaan dengan menjumlahkan $|a_z|^2$ untuk semua $z$ yang bit keluarannya satu. Enumerasi $z$ juga hanya memerlukan $m$ bit pencacah.

Rincian presisi: jumlah suku per amplitudo paling banyak $b^T$, dan jumlah amplitudo yang dikuadratkan paling banyak $2^m$. Untuk galat probabilitas total konstan kecil, cukup gunakan presisi bit $O(T\log b+m+\log(T+1)+c)$ dengan konstanta yang cukup besar, sebab galat per suku yang dibatasi eksponensial kecil tetap memberikan galat total kecil setelah menjumlahkan banyak suku. Produk eksak tiap amplitudo lokal mempunyai modulus paling banyak satu. Setiap faktor dapat dihitung dengan presisi yang dibutuhkan pada model gerbang efektif, dan pembulatan produk/sum ditangani pada presisi yang sama dengan guard bits yang memadai. Tidak diperlukan daftar semua lintasan di memori.

Untuk lebih konkret, dengan galat per faktor $\eta$ dan modulus faktor eksak paling banyak satu, galat produk $T$ faktor dibatasi $T\eta(1+\eta)^{T-1}$ melalui teleskopik, ditambah $O(T\eta(1+\eta)^T)$ jika tiap operasi aritmetika dibulatkan dengan galat paling banyak $\eta$. Setelah $b^T$ suku, pilih $\eta\le 2^{-c}2^{-m}b^{-T}/(T+1)^2$ sehingga galat amplitudo paling banyak konstanta kecil kali $2^{-m}$. Karena amplitudo sebenarnya paling besar satu, galat kuadrat modulus paling banyak $2|\Delta|+|\Delta|^2$. Menjumlahkan $2^m$ hasil tetap memberi galat kecil, dan pencacah serta akumulator hanya membutuhkan bit polinomial. Akumulator sementara bisa sebesar $b^T$, tetapi bagian integer hanya $O(T\log b)$ bit.

Dengan itu, pemutus deterministik dapat menerima bila perkiraan peluang penerimaan lebih besar dari $1/2$, dengan galat aproksimasi di bawah $1/6$.

```math
P\subseteq BPP\subseteq BQP\subseteq PSPACE\subseteq EXP.
```

Kita telah memperoleh inklusi tersebut tanpa menganggap setiap keadaan kuantum bisa diukur sepenuhnya. Ruang polinomial diperoleh dengan menghitung ulang banyak lintasan, dan pengulangan tersebut bisa membutuhkan waktu eksponensial. Ini cukup menunjukkan model kuantum standar tidak melampaui batas komputabilitas Turing pada bahasa keputusan.

## PCO11.09 — Tesis Church–Turing biasa dan versi diperluas

### Tiga pernyataan yang berbeda

Tesis Church–Turing matematis menghubungkan gagasan informal prosedur efektif dengan model formal mesin Turing. Secara ringkas: setiap fungsi yang secara efektif dapat dihitung dapat dihitung oleh mesin Turing. Ekuivalensi formal antara model Turing, fungsi rekursif parsial dan lambda kalkulus adalah teorema; pengaitan seluruhnya dengan konsep informal prosedur efektif merupakan tesis, kecuali konsep informal itu diganti dengan aksioma formal tambahan.

Tesis tidak mengatakan semua fungsi matematis dapat dihitung. Justru adanya masalah berhenti yang tak terputus menunjukkan batas model. Tesis mengatakan bahwa fungsi yang dapat dihitung melalui prosedur efektif berada dalam batas tersebut.

Tesis Church–Turing versi efisiensi, sering disebut *Extended* atau *Strong Church–Turing Thesis* dalam konteks kompleksitas, menyatakan secara kasar bahwa setiap model komputasi yang wajar secara fisik dapat disimulasikan model klasik dengan overhead polinomial; versi probabilistik menggunakan mesin klasik acak sebagai pembanding. Terminologi tidak seragam antarpenulis, jadi selalu nyatakan formulasi yang dimaksud.

Tesis efisiensi berbeda dari tesis komputabilitas. Simulasi yang memerlukan $2^n$ langkah bagi perhitungan $n^2$ langkah masih dapat menghasilkan jawaban yang sama; ia menjaga komputabilitas, tetapi tidak menjaga efisiensi polinomial.

Dalam model kuantum standar di bagian sebelumnya, simulasi klasik waktu eksponensial dan ruang polinomial telah cukup untuk menunjukkan bahasa BQP dapat diputus secara klasik. Bila suatu hari terbukti $BQP\not\subseteq BPP$, itu akan menantang formulasi efisiensi probabilistik klasik. Bukti percepatan terhadap algoritme klasik terbaik yang diketahui saja tidak membuktikan pemisahan tersebut.

### Algoritme, model dan fisika

Tesis Church–Turing fisik menanyakan batas apa yang sungguh dapat dihitung melalui proses fisik. Kita perlu membedakan dugaan tentang semua evolusi alam dari dugaan tentang perangkat yang dapat digunakan untuk menghasilkan nilai fungsi. Piccinini 2015, Ch. 15–16, menekankan perbedaan tersebut; syarat keterbacaan, keterulangan, kemampuan memilih input, keberadaan perangkat dan reliabilitas akan dipelajari tersendiri.

Contoh: bila suatu simulasi klasik hanya dapat menghitung evolusi sistem kuantum dengan waktu eksponensial, terdapat kesenjangan efisiensi, tetapi bukan bukti bahwa sistem dapat memberi jawaban bagi masalah berhenti.

Sebuah "gerbang" yang mengembalikan jawaban HALT seketika dapat ditambahkan pada model abstrak sebagai oracle, namun ini asumsi sumber daya baru. Kita tidak membuktikan perangkat tersebut dapat dibangun. Hal yang sama berlaku bila suatu matriks ditetapkan mempunyai entri real yang berisi informasi tak terkomputasi: pengodean formal tidak dengan sendirinya memberi metode mempersiapkan, mengendalikan, dan membaca informasi itu.

Untuk membedakan klaim, tanyakan:

1. Apakah masalah memiliki spesifikasi input-output yang ditetapkan dahulu?
2. Apakah yang dipersoalkan keberadaan pemutus atau overhead waktu/ruang?
3. Apakah gerbang, data dan konstanta efektif serta biaya sumber dayanya telah ditetapkan?
4. Apakah kesimpulan adalah teorema dalam model, hasil eksperimen fisik, atau dugaan?
5. Apakah hambatan membandingkan algoritme tertentu atau semua algoritme yang sah?

Latihan ini menyiapkan cara berpikir untuk teori komputasi fisik. Tidak ada klaim tentang realisasi hiperkalkulator atau penyelesaian persoalan terbuka.

## Kredit sumber

- John Watrous, IBM Quantum Learning, [Single systems: Quantum information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information) dan [Multiple systems: Quantum information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/quantum-information): keadaan, inner product kompleks, pengukuran, tensor dan keadaan terbelit.
- IBM Quantum Learning, [Measuring computational cost](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms/quantum-algorithmic-foundations/measuring-computational-cost): himpunan gerbang, ukuran dan keluarga sirkuit.
- MIT OpenCourseWare, 6.845 Quantum Complexity Theory, Fall 2010, [Lecture 1](https://ocw.mit.edu/courses/6-845-quantum-complexity-theory-fall-2010/c333f002842c0443b3d88a19bcf2322a_MIT6_845F10_lec01.pdf), pp. 1–3: CT, efisiensi, amplitudo. Gunakan transpose konjugat untuk matriks kompleks; transpose biasa tidak memenuhi definisi uniter secara umum.
- MIT OpenCourseWare 6.845, [Lecture 4](https://ocw.mit.edu/courses/6-845-quantum-complexity-theory-fall-2010/59b32d603954c2f22a331ffb689706f3_MIT6_845F10_lec04.pdf), pp. 1–5: BQP, simulasi klasik dan inklusi ruang. Klaim yang tidak diturunkan mengenai P versus NP atau BQP tidak digunakan.
- Gualterio Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press 2015, Ch. 15 pp. 244–249, Ch. 16 pp. 271–273, Appendix p. 286: CT matematis dan fisik, batas epistemik dan status empiris; pembahasan terperinci menyusul.

Seluruh derivasi dan contoh pengantar disusun ulang. Fokus pada model sirkuit standar dan kelas keputusan; bukan algoritme kuantum khusus, fisika eksperimental, arsitektur perangkat atau koreksi galat tingkat lanjut.

## Latihan bertingkat

### Keadaan dan pengukuran

1. Apakah $(1,1)^T$ vektor keadaan qubit ternormalisasi?
2. Normalkan vektor soal 1.
3. Untuk keadaan $(3/5,4i/5)^T$, hitung peluang 0 dan 1.
4. Untuk $(1/2,\sqrt3/2)^T$, hitung peluang 1.
5. Apakah $|+\rangle$ dan $i|+\rangle$ ekuivalen hingga fase global?
6. Apakah $|+\rangle$ dan $|-\rangle$ ekuivalen hingga fase global?
7. Jika pengukuran keadaan soal 3 menghasilkan 1, apakah pengukuran ulang langsung pasti memberikan 1?
8. Untuk vektor $(i,1)^T/\sqrt2$, hitung probabilitas standar kedua hasil.
9. Tunjukkan $|\psi\rangle=(\sqrt2/2, -i\sqrt2/2)^T$ ternormalisasi.
10. Apakah amplitudo negatif berarti probabilitas negatif?

### Gerbang dan interferensi

11. Hitung $X|0\rangle$.
12. Hitung $Z|1\rangle$.
13. Hitung $H|0\rangle$.
14. Hitung $H|1\rangle$.
15. Hitung $H|+\rangle$.
16. Hitung $H|-\rangle$.
17. Hitung $Z|+\rangle$.
18. Hitung $HZH|1\rangle$.
19. Hitung $X^2$ dan $Z^2$.
20. Tunjukkan $H^\dagger H=I$.
21. Untuk matriks diagonal $U=\operatorname{diag}(1,i)$, hitung $U^\dagger$.
22. Uji apakah $U$ soal 21 uniter.
23. Apa hasil $U^TU$ untuk matriks yang sama? Apakah ini membuktikan transpose biasa tidak cukup?
24. Hitung $H(3|0\rangle+4|1\rangle)/5$ dan peluang 0.
25. Hitung $H(|0\rangle+i|1\rangle)/\sqrt2$ dan peluang 0 serta 1.

### Tensor, CNOT dan entanglement

26. Ekspansi $|0\rangle\otimes|+\rangle$.
27. Ekspansi $|-\rangle\otimes|1\rangle$.
28. Ekspansi $|+\rangle\otimes|+\rangle$.
29. Pada soal 28, berapa peluang 11?
30. Pada keadaan tiga qubit murni, berapa dimensi ruang vektor keadaan?
31. Pada keadaan lima qubit, berapa amplitudo pada representasi penuh?
32. Hitung CNOT pada $|10\rangle$.
33. Hitung CNOT pada $|11\rangle$.
34. Hitung CNOT pada $(|00\rangle+|10\rangle)/\sqrt2$.
35. Apakah hasil soal 34 merupakan keadaan produk? Jelaskan singkat.
36. Pada Bell, peluang mengamati 01 ketika kedua qubit diukur?
37. Untuk $|\psi\rangle=(|00\rangle+|01\rangle+|10\rangle)/\sqrt3$, berapa peluang mengukur 0 pada qubit pertama?
38. Apa keadaan setelah hasil 0 soal 37?
39. Pada soal 37, berapa peluang hasil 1 pada qubit kedua?
40. Jika pengukuran hasil pertama adalah 0, berapa peluang hasil kedua 1, pada soal 37?
41. Mengapa korelasi Bell tidak memungkinkan pengamat kedua mengetahui pilihan hasil pertama tanpa komunikasi?

### Sirkuit, kelas dan tesis

42. Toffoli diterapkan pada $|110\rangle$. Apa hasilnya?
43. Toffoli diterapkan lagi pada hasil soal 42. Apa hasilnya?
44. Mengapa fungsi klasik AND dari dua bit menjadi satu bit tidak bisa menjadi transformasi uniter dengan membuang semua input?
45. Berapa peluang masing-masing string setelah H diterapkan pada ketiga qubit awal nol?
46. Apakah pengukuran keadaan soal 45 mengeluarkan semua delapan string sekaligus?
47. Dua gerbang kuantum memakai pasangan qubit terpisah, tidak ada dependensi. Apakah keduanya dapat dimasukkan dalam satu lapisan ideal?
48. Jika rangkaian berukuran $n^4$ dan jumlah qubit $n^2$, keluarga seragam dengan galat $1/3$, kelas mana terpenuhi?
49. Mengapa BPP berada di BQP?
50. Jika $m=20$, berapa komponen vektor keadaan simulasi penuh?
51. Jika setiap dari lima gerbang lokal mempunyai paling banyak dua cabang basis dari suatu input basis, berapa lintasan kandidat paling banyak?
52. Mengapa simulasi path-sum bisa memakai ruang polinomial meski banyak lintasan eksponensial?
53. Apakah $BQP\subseteq PSPACE$ membuktikan simulasi klasik waktu polinomial?
54. Jika suatu algoritme kuantum polinomial mengungguli semua algoritme klasik yang saat ini diketahui, apakah terbukti $BQP\ne BPP$?
55. Bedakan klaim bahwa perhitungan memiliki simulasi Turing dan klaim bahwa simulasi itu berbiaya polinomial.

## Evaluasi mandiri

Sepuluh soal, masing-masing empat poin, target 32/40. Untuk jawaban numerik, tunjukkan langkah aljabar dan normalisasi.

E1. Keadaan qubit $(2+i)|0\rangle/\sqrt{10}+(1+2i)|1\rangle/\sqrt{10}$. Periksa normalisasi, probabilitas ukur dan keadaan kondisional setelah hasil 0 (abaikan fase global).

E2. Buktikan bahwa $H^2=I$ dengan perkalian matriks. Gunakan hasil itu untuk menjelaskan mengapa $HZH$ pada $|0\rangle$ menghasilkan $|1\rangle$ padahal pengukuran langsung setelah H pertama memberi distribusi adil.

E3. Matriks $S=\operatorname{diag}(1,i)$. Uji uniter menggunakan adjoint, hitung $S^2$, dan bandingkan keadaan $S|+\rangle$ dengan $|+\rangle$ hingga fase global dan distribusi standar.

E4. Dari $|00\rangle$, terapkan H pada qubit pertama dan CNOT kontrol pertama. Buktikan keadaan akhir bukan produk dan hitung peluang keempat hasil pengukuran lengkap.

E5. Keadaan dua qubit $|\psi\rangle=(2|00\rangle+|01\rangle+i|11\rangle)/\sqrt6$. Hitung peluang hasil pertama 0 dan 1. Berikan keadaan kondisional dalam kedua kasus. Hitung pula marginal peluang hasil kedua 1.

E6. Jelaskan mengapa melakukan X pada qubit pertama keadaan Bell mengubah korelasi hasil, tetapi tidak mengubah distribusi marginal qubit kedua. Hitung keadaan akhir dan semua peluang hasil gabungan.

E7. Buktikan secara konseptual bahwa algoritme BPP dapat dijalankan dalam model BQP: siapkan register acak, hitung fungsi keluaran klasik secara reversibel, lalu ukur output. Mengapa tidak diperlukan pengukuran semua amplitudo?

E8. Sebuah sirkuit memiliki $m=2n$ qubit dan $T=n^3$ gerbang lokal pada paling banyak dua qubit. Beri biaya aritmetika simbolik simulasi vektor penuh dan batas jumlah lintasan dasar path-sum. Jelaskan perbedaan penggunaan ruang.

E9. Untuk $T$ gerbang uniter yang didekati dengan galat norma paling banyak $\varepsilon$, buktikan batas galat produk $T\varepsilon(1+\varepsilon)^{T-1}$. Apa makna memilih galat yang cukup kecil dibanding celah BQP?

E10. Seorang rekan berkata: "Kuantum menyimpan semua nilai fungsi sekaligus, jadi dapat menyelesaikan masalah berhenti; jika simulasi klasik lambat, tesis Church–Turing pasti salah." Jelaskan tiga kesalahan dalam pernyataan tersebut.

## Kunci latihan

### Keadaan dan pengukuran

1. Tidak, normanya $\sqrt2$.
2. $(1,1)^T/\sqrt2$.
3. $9/25$ dan $16/25$.
4. $|\sqrt3/2|^2=3/4$.
5. Ya, faktor global $i=e^{i\pi/2}$.
6. Tidak; rasio komponen pertama satu, rasio komponen kedua minus satu.
7. Ya, setelah pengukuran standar ideal keadaan basis 1, hingga fase global.
8. $1/2$ dan $1/2$.
9. Kuadrat modulus kedua komponen $1/2$, jumlah satu.
10. Tidak. Probabilitas adalah kuadrat modulus yang nonnegatif.

### Gerbang dan interferensi

11. $|1\rangle$.
12. $-|1\rangle$.
13. $|+\rangle$.
14. $|-\rangle$.
15. $|0\rangle$.
16. $|1\rangle$.
17. $|-\rangle$.
18. $H|1\rangle=|-\rangle$, $Z|-\rangle=|+\rangle$, lalu $H|+\rangle=|0\rangle$.
19. Keduanya $I$.
20. H nyata simetris, sehingga $H^\dagger=H$. Perkalian memberi $\frac12\left(\begin{smallmatrix}2&0\\0&2\end{smallmatrix}\right)=I$.
21. $\operatorname{diag}(1,-i)$.
22. Ya, $U^\dagger U=\operatorname{diag}(1,(-i)i)=I$.
23. $U^TU=\operatorname{diag}(1,-1)\ne I$. Jadi transpose biasa bukan pengganti adjoint untuk matriks kompleks.
24. $H(3,4)^T/5=(7,-1)^T/(5\sqrt2)$. Peluang 0 adalah $49/50$.
25. Keadaan $(1+i,1-i)^T/2$. Masing-masing kuadrat modulus $2/4=1/2$.

### Tensor, CNOT dan entanglement

26. $(|00\rangle+|01\rangle)/\sqrt2$.
27. $(|01\rangle-|11\rangle)/\sqrt2$.
28. $(|00\rangle+|01\rangle+|10\rangle+|11\rangle)/2$.
29. $1/4$.
30. $2^3=8$.
31. $2^5=32$.
32. $|11\rangle$.
33. $|10\rangle$.
34. $(|00\rangle+|11\rangle)/\sqrt2$.
35. Bukan. Jika produk, dua koefisien diagonal tak nol memaksa semua faktor tak nol, tetapi koefisien silang nol.
36. Nol.
37. $1/3+1/3=2/3$.
38. Proyeksi dan normalisasi memberi $(|00\rangle+|01\rangle)/\sqrt2$.
39. Hanya amplitudo $|01\rangle$ yang memiliki bit kedua 1, jadi $1/3$.
40. Setelah hasil pertama 0, dua amplitudo yang tersisa sama besar, sehingga peluang 1 pada kedua adalah $1/2$.
41. Marginal pada qubit kedua tetap adil. Tanpa hasil yang dikirim, pengamat kedua tidak tahu mana hasil pengukuran pertama atau pilihan perlakuan lokal.

### Sirkuit, kelas dan tesis

42. $|111\rangle$, karena target nol menjadi $0\oplus(1\cdot1)=1$.
43. $|110\rangle$; Toffoli invers dirinya.
44. AND menggabungkan beberapa input berbeda ke output yang sama sehingga tidak invertibel. Uniter mempertahankan inner product dan dapat dibalik; gunakan register tambahan untuk menyimpan input dan menuliskan hasil.
45. Delapan string masing-masing peluang $1/8$.
46. Tidak, hanya satu hasil tiga bit.
47. Ya dalam model lapisan ideal, jika gerbang tidak berebut qubit dan tidak ada ketergantungan lain.
48. BQP, dengan syarat himpunan gerbang yang diperbolehkan dan pembuat keluarga polinomial.
49. Hasilkan bit acak melalui Hadamard dan komputasi reversibel menggunakan register tersebut. Distribusi keluaran sama dengan algoritme klasik acak dengan overhead polinomial.
50. $2^{20}=1048576$.
51. $2^5=32$.
52. Enumerasikan lintasan satu per satu dan simpan indeks, produk serta pencacah, bukan semua lintasan. Biaya waktu dapat eksponensial.
53. Tidak; ruang polinomial tidak berarti waktu polinomial.
54. Tidak. Mungkin ada algoritme klasik polinomial yang belum ditemukan.
55. Klaim pertama tentang keberadaan pemutus klasik yang benar dan berhenti, klaim kedua tentang besar sumber daya yang diperlukan. Simulasi eksponensial tetap memenuhi klaim pertama tetapi tidak klaim kedua.

## Kunci evaluasi

E1. Modulus kuadrat $2+i$ adalah $2^2+1^2=5$, sama dengan modulus kuadrat $1+2i$. Pembagi $\sqrt{10}$ memberi norma kuadrat $(5+5)/10=1$. Probabilitas 0 dan 1 masing-masing $1/2$. Jika 0, proyeksi dan normalisasi menghasilkan $(2+i)|0\rangle/\sqrt5$, ekuivalen hingga fase global dengan $|0\rangle$.

E2.

```math
H^2=\frac12
\begin{pmatrix}1&1\\1&-1\end{pmatrix}
\begin{pmatrix}1&1\\1&-1\end{pmatrix}
=\begin{pmatrix}1&0\\0&1\end{pmatrix}.
```

$H|0\rangle=|+\rangle$, $Z|+\rangle=|-\rangle$ dan $H|-\rangle=|1\rangle$. Gerbang Z mengubah fase relatif tanpa mengubah peluang standar saat itu. Gerbang H kedua mengubah interferensi sehingga hasil akhir pasti satu. Mengukur setelah H pertama menghilangkan fase koheren terkait keadaan awal; itu eksperimen berbeda.

E3. $S^\dagger=\operatorname{diag}(1,-i)$ dan $S^\dagger S=I$, jadi uniter. $S^2=\operatorname{diag}(1,-1)=Z$. Keadaan $S|+\rangle=(|0\rangle+i|1\rangle)/\sqrt2$, bukan fase global dari $|+\rangle$ karena rasio komponen berbeda. Distribusi standar kedua keadaan tetap $(1/2,1/2)$.

E4. Setelah H keadaan $(|00\rangle+|10\rangle)/\sqrt2$; CNOT mengubah $|10\rangle$ menjadi $|11\rangle$, sehingga akhir Bell. Jika produk $\alpha\gamma|00\rangle+\alpha\delta|01\rangle+\beta\gamma|10\rangle+\beta\delta|11\rangle$, nilai diagonal tak nol memaksa semua faktor bukan nol, kontradiksi dengan silang nol. Peluang masing-masing $00,01,10,11$ adalah $1/2,0,0,1/2$.

E5. Normalisasi $4+1+1=6$. Probabilitas pertama 0 ialah $5/6$, pertama 1 ialah $1/6$. Kondisional 0 memberi $(2|00\rangle+|01\rangle)/\sqrt5$. Kondisional 1 memberi $i|11\rangle$, ekuivalen $|11\rangle$ hingga fase global. Marginal kedua 1 berasal dari $|01\rangle$ dan $|11\rangle$, yaitu $1/6+1/6=1/3$.

E6. $(X\otimes I)(|00\rangle+|11\rangle)/\sqrt2=(|10\rangle+|01\rangle)/\sqrt2$. Peluang $00,01,10,11$ sekarang $0,1/2,1/2,0$. Hasil bit pertama dan kedua selalu berbeda (semula sama), tetapi qubit kedua tetap 0 atau 1 masing-masing peluang setengah. Pengamat lokal tidak bisa mendeteksi pilihan X dari distribusinya sendiri.

E7. Untuk $r$ bit acak, H pada register awal nol menyiapkan $2^{-r/2}\sum_u|u\rangle$. Simulasi reversibel mempertahankan label $u$ dan input, menghitung keluaran $f(x,u)$ ke register. Karena label berbeda ortogonal, probabilitas hasil output 1 adalah jumlah $2^{-r}$ bagi setiap $u$ dengan $f(x,u)=1$, tepat distribusi PTM. Ukuran polinomial karena algoritme klasik waktu polinomial mempunyai simulasi reversibel berukuran polinomial. Hanya qubit keluaran diukur. Tidak perlu membaca semua amplitudo.

E8. Biaya aritmetika vektor penuh $O(T2^m)=O(n^3 2^{2n})$ karena blok tiap gerbang berukuran paling banyak empat. Banyak lintasan dari satu keadaan basis awal paling banyak $4^T=4^{n^3}$. Vektor penuh menyimpan $2^m$ amplitudo sekaligus. Path-sum dapat menyimpan satu lintasan dalam $O(Tm)$ bit sebagai batas kasar label serta akumulator presisi polinomial, kemudian menghitung ulang lintasan lain. Ruang polinomial dicapai dengan biaya waktu besar; biaya bit perlu presisi yang telah dijelaskan.

E9. Untuk produk berurutan, tuliskan selisih sebagai jumlah $T$ suku teleskopik; setiap suku mempunyai satu faktor $\widetilde U_i-U_i$ dan faktor lain berupa produk sebagian uniter asli atau aproksimasi. Norma uniter asli satu, norma aproksimasi paling banyak $1+\varepsilon$ dari ketaksamaan segitiga. Submultiplikativitas norma memberi tiap suku paling banyak $\varepsilon(1+\varepsilon)^{T-1}$; jumlah memberi batas yang diminta. Galat keluaran yang cukup kecil memungkinkan memperkirakan probabilitas dengan kesalahan di bawah $1/6$, sehingga ambang $1/2$ memisahkan kasus ya (minimal $2/3$) dan tidak (maksimal $1/3$).

E10. (1) Representasi amplitudo mencakup banyak keadaan basis, tetapi pengukuran memberi satu hasil, bukan daftar semua nilai fungsi. Interferensi harus dirancang untuk menjawab sifat tertentu. (2) Model sirkuit standar efektif dapat disimulasikan secara klasik dalam ruang polinomial dan waktu eksponensial; tidak memberikan pemutus HALT. (3) Simulasi lambat berhubungan dengan tesis efisiensi, bukan tesis matematis tentang keberadaan prosedur efektif. Percepatan relatif terhadap algoritme yang diketahui pun bukan bukti pemisahan kelas umum. Pembahasan perangkat hiperkalkulasi fisik memerlukan argumen empiris dan batas keterbacaan, bukan sekadar formalitas amplitudo.

