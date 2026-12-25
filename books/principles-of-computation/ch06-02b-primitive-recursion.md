# Bab 6.2 B — Rekursi primitif dan pencarian minimal

Mesin register dan kalkulus lambda memberi cara menjalankan komputasi. Sekarang kita ingin mendefinisikan kelas fungsi komputabel tanpa memilih pita, register atau term sebagai titik awal.

Apakah kita dapat menyusun fungsi yang rumit dari beberapa fungsi sangat sederhana saja?

Kita akan memakai tiga fungsi dasar dan dua cara membentuk fungsi baru. Kemudian kita melihat mengapa diperlukan satu operasi tambahan.

## PCO06.11 — Rekursi primitif dan totalitas

### 1. Fungsi dasar sebagai bahan bangunan

Istilah *rekursi* berakar pada Latin *recurrere*, yaitu berjalan kembali. Definisi rekursif menentukan suatu nilai berdasarkan nilai sebelumnya dengan aturan yang diketahui.

Kita mulai dari bilangan asli:

```math
\mathbb N=\{0,1,2,\ldots\}.
```

Tiga fungsi dasar berikut didefinisikan untuk semua input yang diperbolehkan:

- Fungsi nol $Z(x)=0$.
- Fungsi penerus $S(x)=x+1$.
- Proyeksi $P_i^k(x_1,\ldots,x_k)=x_i$ untuk $1\le i\le k$.

Kita juga izinkan fungsi nol dengan aritas k, termasuk aritas nol, sebagai konvensi fungsi konstan. *Aritas* berarti banyak argumen fungsi.

Misalnya, fungsi proyeksi kedua dari tiga argumen mengembalikan hanya argumen kedua:

```math
P_2^3(7,4,9)=4.
```

Kita dapat membangun konstan 3 dari nol dan tiga penerus:

```math
C_3(x)=S(S(S(Z(x)))).
```

Ini bukan daftar semua fungsi yang sudah diketahui, melainkan basis minimal bagi definisi kelas.

### 2. Komposisi

Komposisi memasukkan keluaran beberapa fungsi ke fungsi berikutnya.

Misalkan g dan h menerima dua argumen, sedangkan F menerima dua hasil g dan h.

```math
K(x,y)=F(g(x,y),h(x,y)).
```

Contoh tanpa menggunakan penjumlahan umum: ambil $g=P_1^2$, $h=S\circ P_2^2$, dan $F=P_2^2$. Hasilnya:

```math
K(x,y)=P_2^2(x,S(y))=S(y)=y+1.
```

Semua fungsi yang masuk sudah total, berarti hasil komposisi juga total.

Kita bisa memperluas komposisi ke fungsi parsial. Dalam perluasan itu, tetapkan semantik ketat: seluruh g dan h harus terdefinisi dahulu, baru F diperiksa. Jika salah satu tidak memiliki nilai, hasil komposisi tidak terdefinisi.

Mengabaikan argumen pada fungsi luar tidak otomatis membuat fungsi parsial bagian dalam aman diabaikan.

### 3. Rekursi primitif

Misalkan:

```math
f:\mathbb N^k\to\mathbb N,\qquad
g:\mathbb N^{k+2}\to\mathbb N.
```

Kita definisikan fungsi baru h dengan satu parameter tambahan n. Tuliskan $\mathbf x=(x_1,\ldots,x_k)$.

```math
\begin{aligned}
h(\mathbf x,0)&=f(\mathbf x),\\
h(\mathbf x,n+1)&=g(\mathbf x,n,h(\mathbf x,n)).
\end{aligned}
```

Inilah rekursi primitif. Bagian pertama memberi nilai permulaan; bagian kedua memberi aturan membentuk nilai berikutnya.

Kita selalu merekursi parameter n menuju nol. Parameter $\mathbf x$ tetap.

Perhatikan urutan argumen g. Piccinini K17 p.280 memakai urutan $g(n,h,\mathbf x)$, sedangkan catatan K8 memakai $g(\mathbf x,n,h)$. Keduanya setara melalui proyeksi dan permutasi argumen. Bab ini memakai urutan kedua secara konsisten.

### 4. Mengapa h ada dan unik?

Untuk setiap $\mathbf x$ yang tetap, mulai dari $a_0=f(\mathbf x)$. Kemudian tentukan:

```math
a_{i+1}=g(\mathbf x,i,a_i).
```

Karena f dan g total, setiap langkah menghasilkan satu bilangan asli.

Untuk setiap n, definisikan $h(\mathbf x,n)=a_n$. Ini membangun nilai bersangkutan setelah berhingga banyak langkah.

Bukti unik menggunakan induksi pada n:

1. Basis. Setiap fungsi h yang memenuhi persamaan harus bernilai $f(\mathbf x)$ pada n=0.
2. Andaikan dua fungsi h dan h' bernilai sama pada n.
3. Kedua nilai pada n+1 menggunakan g dengan input identik, sehingga juga sama.

Maka dua fungsi itu berimpit untuk setiap n.

Bila f atau g parsial, persamaan dapat dibaca sebagai kesetaraan Kleene: kedua sisi sama-sama tidak terdefinisi atau sama-sama terdefinisi dan bernilai sama. Definisikan h melalui rangkaian nilai yang seluruh langkahnya terdefinisi; sekali suatu langkah tidak terdefinisi, setiap langkah selanjutnya pada parameter tetap itu juga tidak terdefinisi (komposisi ketat). Bukti keberadaan dan keunikan sama, dengan tambahan kasus tak terdefinisi.

### 5. Penjumlahan bukan bahan bawaan

Kita belum menganggap penjumlahan umum sebagai fungsi dasar. Buat dari penerus:

```math
\begin{aligned}
\operatorname{add}(x,0)&=x,\\
\operatorname{add}(x,n+1)&=S(\operatorname{add}(x,n)).
\end{aligned}
```

f adalah proyeksi pertama pada satu argumen. g mengambil nilai terakhir dari tiga argumen, lalu menerapkan penerus.

Induksi memberi:

```math
\operatorname{add}(x,n)=x+n.
```

Basis jelas. Jika add(x,n)=x+n, maka langkah berikutnya adalah x+n+1. Dengan demikian penjumlahan umum dibangun dari fungsi dasar.

### 6. Perkalian dan pangkat

Sekarang penjumlahan boleh dipakai karena telah dibangun.

```math
\begin{aligned}
\operatorname{mul}(x,0)&=0,\\
\operatorname{mul}(x,n+1)&=\operatorname{add}(\operatorname{mul}(x,n),x).
\end{aligned}
```

Induksi:

```math
\operatorname{mul}(x,n)=xn.
```

Perkalian memberi pangkat:

```math
\begin{aligned}
\operatorname{pow}(x,0)&=1,\\
\operatorname{pow}(x,n+1)&=\operatorname{mul}(\operatorname{pow}(x,n),x).
\end{aligned}
```

Dari definisi ini pow(x,n)=$x^n$, dengan konvensi pow(0,0)=1 karena hasil perkalian kosong.

Ketiga konstruksi memakai sejumlah operasi pembentukan yang berhingga. Walaupun nilai n dapat sangat besar, definisi program tetap berhingga.

### 7. Pendahulu, pengurangan terpotong dan predikat

Pendahulu yang total pada bilangan asli:

```math
\operatorname{pred}(0)=0,\qquad
\operatorname{pred}(n+1)=n.
```

Aturan langkah tidak membutuhkan nilai hasil sebelumnya; proyeksi cukup.

Pengurangan terpotong dibentuk melalui:

```math
\begin{aligned}
d(x,0)&=x,\\
d(x,n+1)&=\operatorname{pred}(d(x,n)).
\end{aligned}
```

Induksi memberi $d(x,n)=\max(x-n,0)$. Perhatikan dua kasus pada langkah induksi: jika x lebih dari n, pendahulu mengurangi selisih satu; jika x tidak lebih dari n, hasil sudah nol dan tetap nol.

Definisikan indikator nol:

```math
\operatorname{iszero}(0)=1,\qquad
\operatorname{iszero}(n+1)=0.
```

Ini rekursi primitif karena aturan permulaan konstan satu dan aturan langkah konstan nol.

Kita memperoleh predikat kesetaraan:

```math
\operatorname{eq}(x,y)=
\operatorname{iszero}(\operatorname{add}(d(x,y),d(y,x))).
```

Jika x=y, kedua pengurangan terpotong nol. Jika x berbeda dari y, salah satu positif. Jadi eq menghasilkan satu tepat saat kedua bilangan sama.

Dalam bab ini predikat karakteristik bernilai 1 untuk benar dan 0 untuk salah. Pada minimalisasi nanti kita akan menjelaskan konvensi pencarian nol yang berbeda.

### 8. Contoh nontrivial: jumlah berbatas dan faktorial

Misalkan fungsi $p(i)=2i+3$ sudah dibangun dari komposisi penjumlahan dan perkalian. Kita ingin jumlah n suku pertama:

```math
H(0)=0,\qquad H(n+1)=H(n)+p(n).
```

Hitung bertahap:

| n | H(n) |
|---:|---:|
| 0 | 0 |
| 1 | 3 |
| 2 | 8 |
| 3 | 15 |
| 4 | 24 |

Buktikan $H(n)=n(n+2)$.

Basis benar. Jika H(n)=n(n+2), maka:

```math
\begin{aligned}
H(n+1)&=n(n+2)+2n+3\\
&=n^2+4n+3\\
&=(n+1)(n+3).
\end{aligned}
```

Ini sesuai tepat dengan rumus pada n+1.

Faktorial:

```math
F(0)=1,\qquad F(n+1)=(n+1)F(n).
```

Aturan langkah menggunakan perkalian, penerus dan proyeksi. Semua telah tersedia. Maka F primitif rekursif.

Pemanggilan Fibonacci standar membutuhkan dua nilai sebelumnya. Itu bukan bentuk rekursi primitif satu hasil sebelumnya secara langsung. Namun pasangan keadaan berhingga bisa dikodekan sebagai bilangan dan diperbarui. Dengan proyeksi pasangan yang primitif rekursif, fungsi Fibonacci memasuki kelas yang sama. Peta pengodean yang eksplisit dibahas dalam Bab 7, bukan diasumsikan sembarang kode dapat didekode secara efektif.

### 9. Definisi kelas dan teorema totalitas

Kelas fungsi primitif rekursif, ditulis $\mathrm{PRIM}$, adalah kelas terkecil yang:

- berisi fungsi nol, penerus dan proyeksi;
- tertutup terhadap komposisi;
- tertutup terhadap rekursi primitif.

"Kelas terkecil" berarti hanya fungsi yang bisa dibangun dari bahan tersebut melalui sejumlah langkah pembentukan berhingga yang masuk. Kita tidak mengizinkan fungsi baru tanpa pembuktian konstruksi.

**Teorema.** Semua anggota PRIM total.

Bukti menggunakan induksi struktural pada konstruksi:

1. Fungsi dasar total.
2. Komposisi dari fungsi total selalu total.
3. Rekursi primitif dari f dan g total menyediakan nilai bagi setiap parameter n melalui induksi seperti di atas.

Karena setiap deskripsi dibangun berhingga langkah, tiga fakta ini mencakup semua anggota PRIM.

Perhatikan bahwa total tidak berarti efisien. Sebuah fungsi total mungkin membutuhkan lebih banyak operasi daripada yang dapat dilakukan komputer nyata.

### 10. Dari definisi ke program mesin

Bukti bahwa setiap anggota PRIM komputabel dapat dilakukan secara konstruktif.

Fungsi dasar dapat diimplementasikan mesin register. Untuk proyeksi, salin argumen yang tepat ke register hasil. Untuk penerus, tambah satu. Untuk nol, biarkan register hasil nol.

Untuk komposisi, alokasikan register kerja baru bagi tiap nilai hasil sementara; pertahankan salinan input asli. Jalankan setiap subprogram pada input yang dibutuhkan, kemudian masukkan semua hasil ke program fungsi luar.

Untuk rekursi primitif, simpan parameter tetap, n, indeks berjalan i dan nilai V. Jalankan program f sehingga V=f(parameter). Kemudian selama i<n, jalankan g pada parameter, i dan V; ganti V dengan hasil, lalu naikkan i.

Invarian di awal pemeriksaan:

```math
V=h(\mathbf x,i),\qquad 0\le i\le n.
```

Basis dipasok f. Jika i<n, program g memberikan $h(\mathbf x,i+1)$, sehingga invarian dipertahankan. Setelah n putaran, V adalah hasil yang diminta.

Semua subprogram total berdasarkan hipotesis induksi konstruksi. Maka setiap putaran selesai dan loop luar pun selesai.

## PCO06.12 — Minimalisasi tak berbatas dan fungsi parsial

### 1. Pencarian dengan batas dan tanpa batas

Kita sudah melihat bahwa semua fungsi PRIM total. Akan tetapi, mesin Turing dan register dapat terus berjalan tanpa berhenti. Kelas PRIM tidak dapat merepresentasikan fungsi parsial yang kadang tidak menghasilkan nilai.

Kita memerlukan operasi tambahan.

Minimalisasi berarti mencari nilai terkecil yang memenuhi syarat. Huruf Yunani $\mu$ sering dipakai sebagai lambang operator minimisasi.

Ambil predikat total $P(\mathbf x,t)$ yang bernilai 1 jika benar dan 0 jika salah.

```math
\mu t\,P(\mathbf x,t)
=\min\{t\in\mathbb N:P(\mathbf x,t)=1\}.
```

Nilai itu didefinisikan jika himpunannya tidak kosong. Bila kosong, hasil tidak terdefinisi.

Prosedur: mulai t=0, periksa P. Jika benar, kembalikan t. Jika salah, naikkan t dan ulangi.

Tidak ada batas jumlah iterasi yang telah diberikan sebagai parameter. Ini yang membedakan minimalisasi tak berbatas dari rekursi primitif yang mengulang sebanyak n.

### 2. Contoh pengurangan yang benar-benar parsial

Definisikan:

```math
s(x,y)=\min\{z\in\mathbb N:y+z=x\}.
```

Untuk x=7,y=4, kita memeriksa z=0,1,2,3.

Nilai y+z menjadi 4,5,6,7. Pada z=3, syarat benar. Jadi hasil 3.

Untuk x=4,y=7, setiap z bilangan asli membuat y+z minimal 7. Persamaan tidak pernah terpenuhi. Pencarian tidak berakhir.

Fungsi ini berbeda dari pengurangan terpotong d. Fungsi d(4,7)=0, sedangkan s(4,7) tidak terdefinisi.

Jika nilai tidak terdefinisi, itu bukan bilangan nol, bukan teks kosong, dan bukan sebuah nilai kesalahan kecuali kita membuat model yang secara khusus mengodekannya sebagai nilai.

### 3. Konvensi minimalisasi atas fungsi bernilai nol

Dalam teori rekursi, kita juga menggunakan fungsi bernilai bilangan asli, dengan nol sebagai keberhasilan.

Untuk fungsi parsial $q:\mathbb N^{k+1}\rightharpoonup\mathbb N$, definisikan:

```math
(\mu q)(\mathbf x)=t
```

jika dan hanya jika:

```math
q(\mathbf x,t)=0
\quad\text{dan}\quad
\forall i<t,\ q(\mathbf x,i)\downarrow\ \land\
q(\mathbf x,i)>0.
```

Simbol $\downarrow$ berarti terdefinisi. Simbol $\uparrow$ berarti tidak terdefinisi.

Syarat semua nilai sebelumnya terdefinisi penting. Kita tidak boleh melompati evaluasi yang tidak berhenti agar menemukan nol lebih besar.

Misalnya q(0)=2, q(1) tidak terdefinisi, q(2)=0. Nilai $\mu q$ tidak terdefinisi, bukan 2. Program pemeriksaan berurutan terhenti pada usaha menentukan q(1).

Jika P predikat total dengan benar=1, definisikan q=1−P. Sekarang q=0 tepat ketika P benar. Kedua konvensi setara untuk P total. Jangan mencampur tanda benar dan tanda nol.

### 4. Contoh akar integer dan pembagian

Misalkan kita mencari bilangan asli terkecil t yang kuadratnya minimal x. Definisikan:

```math
c(x)=\min\{t:t^2\ge x\}.
```

Untuk x=10, t=0,1,2,3 gagal, t=4 berhasil. Jadi c(10)=4.

Pencarian ini memang memakai minimalisasi tak berbatas sebagai operator. Tetapi sebenarnya ada batas yang dapat dihitung: t=x berhasil untuk setiap x asli (termasuk 0). Jadi c adalah total, dan dapat pula dibuat dengan pencarian berbatas yang primitif rekursif.

Tidak setiap fungsi yang ditulis memakai minimalisasi berada di luar PRIM. Operator merupakan cara mendefinisikan; hasil bisa memiliki definisi lain yang lebih sederhana.

Pembagian dengan penyebut y positif dapat ditulis:

```math
Q(x,y)=\min\{t:x<y(t+1)\}.
```

Untuk x=22, y=5, nilai $y(t+1)$ berturut-turut 5,10,15,20,25; pertama lebih dari 22 pada t=4.

Karena t terkecil, jika t>0 kita juga memiliki $yt\le x$. Untuk t=0, $0\le x$ berlaku langsung. Jadi:

```math
yt\le x<y(t+1).
```

Dengan y>0, hasil t adalah hasil bagi integer.

Jika y=0, syarat $x<0$ selalu salah untuk x asli. Fungsi parsial tidak terdefinisi. Untuk membuat versi total, kita dapat mendefinisikan secara eksplisit suatu nilai khusus pada y=0; bukan menganggap pembagian nol sah.

### 5. Mengapa pencarian berbatas tetap primitif rekursif?

Misalkan P predikat primitif rekursif. Kita ingin mencari t terkecil yang benar hingga batas b dan mengembalikan b+1 bila tidak ada.

Gunakan variabel hasil H dengan nilai awal sentinel b+1. Sentinel berarti belum menemukan hasil, dan berada di luar rentang kandidat 0 sampai b.

Untuk i=0 sampai b, lakukan aturan:

- Jika H masih sentinel dan P benar pada i, ubah H menjadi i.
- Selain itu pertahankan H.

Setiap aturan pemilihan bisa dibuat dengan aritmetika dari indikator r bernilai 0 atau 1:

```math
\operatorname{choose}(r,a,b)=ra+(1\ominus r)b.
```

Jika r=1 hasil a, jika r=0 hasil b.

Pemeriksaan kesetaraan H dengan sentinel sudah tersedia sebagai predikat primitif rekursif. Konjungsi dua indikator adalah perkalian.

Dengan demikian pembaruan H adalah fungsi PRIM; ulangi sebanyak b+1 menggunakan rekursi primitif. Hasil akhir dapat berupa t terkecil, atau sentinel jika tidak ada. Semua operasi total.

Untuk memperoleh minimalisasi tak berbatas, kita tidak selalu memiliki batas b yang dapat diketahui sebelumnya.

### 6. Kelas fungsi parsial rekursif

Definisikan kelas $\mathrm{REC}_{\mathrm{partial}}$ sebagai kelas yang dihasilkan dari fungsi dasar menggunakan komposisi, rekursi primitif dan minimalisasi tak berbatas.

Sumber K17 memperkenalkan minimalisasi predikat total; K8 memperluasnya ke fungsi parsial dengan konvensi pencarian nol ketat. Model umum menghasilkan kelas yang sama, melalui teorema bentuk normal; kita mempertahankan perbedaan definisi operator pada contoh.

Fungsi dalam kelas ini yang terdefinisi untuk setiap masukan disebut fungsi rekursif total.

Setiap fungsi primitif rekursif adalah rekursif total. Tetapi tidak semua fungsi rekursif total adalah primitif rekursif.

Kita dapat membuktikan pemisahan melalui argumen diagonal, tanpa membutuhkan pertumbuhan angka yang sangat besar.

Setiap fungsi PRIM satu argumen mempunyai deskripsi berhingga menggunakan fungsi dasar dan aturan pembentukan. Kita dapat mengurutkan semua deskripsi sah secara efektif:

```math
p_0,p_1,p_2,\ldots.
```

Aritas dan struktur sintaks dapat diperiksa dengan prosedur berhingga. Setiap deskripsi dapat dievaluasi secara efektif, karena aturan pembentukannya jelas dan rekursi primitif berhenti pada setiap input numerik.

Maka fungsi diagonal D didefinisikan dengan:

```math
D(n)=p_n(n)+1.
```

D total komputabel: temukan deskripsi ke-n, evaluasi pada n, tambah satu.

Jika D primitif rekursif, D akan muncul pada daftar di suatu indeks k. Akibatnya:

```math
D(k)=p_k(k)+1=D(k)+1.
```

Kontradiksi.

Maka D adalah fungsi total komputabel yang tidak PRIM. Ini menunjukkan batas PRIM tanpa mengatakan fungsi PRIM tidak berguna.

Kunci argumen: daftar deskripsi PRIM dapat dievaluasi secara total. Daftar semua program mesin Turing juga dapat dibentuk secara efektif, tetapi evaluasi keseluruhan tidak total; diagonal yang mengasumsikan semua program berhenti tidak valid.

### 6a. Fungsi Ackermann sebagai contoh klasik

K8 memberi contoh bernama Ackermann pada pp53–54. Definisi dua argumennya adalah:

```math
\begin{aligned}
A(0,n)&=n+1,\\
A(m+1,0)&=A(m,1),\\
A(m+1,n+1)&=A(m,A(m+1,n)).
\end{aligned}
```

Totalitas dapat dibuktikan melalui induksi ganda. Andaikan seluruh baris m terdefinisi untuk semua n. Basis baris m+1 adalah A(m,1), yang terdefinisi oleh asumsi. Jika A(m+1,n) terdefinisi, masukkan nilainya ke baris m; hasil berikutnya juga terdefinisi.

Beberapa baris pertama dapat dihitung:

```math
A(1,n)=n+2,\qquad
A(2,n)=2n+3,\qquad
A(3,n)=2^{n+3}-3.
```

Contohnya A(2,0)=A(1,1)=3; untuk tiap n, langkah berikutnya menambahkan dua melalui baris 1. Pada baris 3, aturan langkah menggandakan hasil lama dan menambah tiga. Induksi membuktikan rumus di atas.

Fungsi Ackermann dua argumen dikenal sebagai total komputabel yang tidak primitif rekursif. Pembuktian growth domination terhadap fungsi PRIM membutuhkan induksi atas kelas fungsi; kita tidak mengklaim membuktikan teorema itu hanya karena contoh angka terlihat sangat besar. Pemisahan kelas telah dibuktikan secara independen dengan diagonal D pada bagian sebelumnya.

### 7. Kesetaraan dengan komputabilitas mesin

Arah dari fungsi parsial rekursif menuju mesin dapat dibuktikan dengan induksi konstruksi.

Fungsi dasar, komposisi dan rekursi primitif sudah memiliki implementasi register. Operator minimalisasi dapat diterjemahkan menjadi loop: jalankan q pada kandidat t, periksa apakah hasil nol, ulangi jika positif.

Jika q tidak berhenti pada suatu kandidat, program pencarian menunggu tanpa akhir. Jika semua kandidat menghasilkan nilai positif, program terus mencari. Jika kandidat nol pertama akhirnya ditemukan, program berhenti dengan hasil yang benar.

Ini memelihara semantik fungsi parsial, termasuk kasus tidak terdefinisi.

Arah sebaliknya berasal dari pengodean konfigurasi mesin dan predikat riwayat berhingga. Kita memerlukan bukti bahwa pemeriksaan riwayat komputasi dapat dibuat primitif rekursif, kemudian mencari riwayat pertama yang mencapai keadaan akhir melalui minimalisasi, dan mengekstrak keluaran.

Strukturnya:

```math
f(\mathbf x)=
\operatorname{out}
\bigl(\mu t\,T(\mathbf x,t)\bigr).
```

Di sini T adalah predikat pemeriksa riwayat menurut kode yang ditentukan. Fungsi out adalah ekstraktor hasil yang efektif. Rumus ini belum merupakan bukti sampai pengodean, predikat dan out benar-benar didefinisikan. Itu tujuan Bab 7.2.

**Batas.** Kesetaraan kelas formal tidak memastikan kita dapat memutuskan apakah suatu program parsial sebenarnya total. Masalah tersebut berkaitan dengan ketakterputusan yang akan dipelajari.

## Latihan berjenjang

### Rekursi primitif

1. Hitung $P_3^4(8,2,9,1)$.
2. Tulis konstan 4 dengan fungsi nol dan penerus.
3. Apa aritas g pada rekursi primitif dengan dua parameter tetap?
4. Tulis fungsi $x+2$ tanpa rekursi.
5. Hitung add(5,3) melalui definisinya.
6. Hitung mul(4,3) melalui pengulangan.
7. Hitung pow(3,4).
8. Berapa pow(0,0) menurut definisi?
9. Hitung pred(0) dan pred(7).
10. Hitung d(3,5) dan d(9,2).
11. Hitung iszero(0) dan iszero(2).
12. Hitung eq(4,4) dan eq(4,6).
13. Tulis rekursi untuk $H(n)=5n$.
14. Definisikan jumlah $0^2+1^2+\cdots+(n-1)^2$ secara primitif rekursif.
15. Hitung jumlah pada soal 14 ketika n=5.
16. Hitung H(5) pada contoh $p(i)=2i+3$.
17. Hitung F(5) dengan definisi faktorial.
18. Mengapa rekursi dengan parameter n berhingga selalu memakai berhingga banyak putaran bila fungsi dasar/step total?
19. Apakah definisi $f(0)=2,\ f(n+1)=f(n+2)$ langsung berupa rekursi primitif?
20. Jelaskan beda totalitas dan efisiensi.
21. Mengapa komposisi tidak boleh menjalankan subprogram dengan register kerja yang masih berisi nilai sisa?
22. Untuk fungsi h dengan basis 4 dan step $h(n+1)=2h(n)$, tentukan h(3).
23. Jika f parsial gagal pada parameter x tertentu, apa hasil semua h(x,n) dari rekursi ketat?
24. Jika g hanya gagal ketika indeks i=2, sedangkan basis dan langkah 0,1 sah, untuk indeks mana h definisinya masih sah?
25. Jelaskan induksi konstruksi PRIM berbeda dari induksi pada input n.

### Minimalisasi

26. Hitung s(10,7).
27. Hitung s(3,6).
28. Hitung d(3,6) dan bandingkan dengan s(3,6).
29. Cari t terkecil dengan $3t\ge11$.
30. Cari t terkecil dengan $t^2\ge25$.
31. Cari t terkecil dengan $t^2\ge26$.
32. Jika q(0)=3, q(1)=2, q(2)=0, berapa $\mu q$?
33. Jika q(0)=3, q(1) tidak terdefinisi, q(2)=0, bagaimana $\mu q$?
34. Jika q(t)=t+1 untuk semua t, bagaimana $\mu q$?
35. Jika q(0)=0, apakah definisi memerlukan q(1) terdefinisi?
36. Hitung Q(25,6) melalui syarat x<y(t+1).
37. Hitung Q(2,5).
38. Mengapa Q(0,0) tidak terdefinisi dalam definisi ini?
39. Untuk P(t) benar jika t=8, pencarian berbatas b=5 memberi apa?
40. Dengan P yang sama, b=8 memberi apa?
41. Hitung choose(1,8,3) dan choose(0,8,3).
42. Beri contoh fungsi total yang dapat ditulis melalui minimalisasi dan pencarian berbatas.
43. Bila suatu fungsi total, apakah otomatis PRIM?
44. Apakah semua fungsi parsial rekursif total?
45. Bedakan $\mu P$ dengan benar=1 dan $\mu q$ dengan nol berhasil.
46. Jika daftar p_n mencakup semua PRIM, tunjukkan kontradiksi bila D=p_k.
47. Mengapa hal yang sama tidak otomatis mendefinisikan fungsi total melalui daftar semua mesin Turing?
48. Jika pencarian menemukan kandidat yang benar pada t=7, apa yang harus diketahui tentang kandidat sebelumnya dalam semantik q parsial?
49. Apa yang disimpan sebagai hasil dalam predikat riwayat komputasi?
50. Mengapa ekstraktor out penting dalam rumus bentuk normal?

## Evaluasi penguasaan

E1. Bentuk fungsi $r(x,y)=2x+y+1$ hanya melalui fungsi dasar yang sudah dibangun, komposisi dan fungsi add.

E2. Buat rekursi primitif untuk fungsi $G(n)=3^n+1$. Buktikan dengan induksi bahwa nilai benar dan total.

E3. Buktikan predikat eq dari fungsi d dan iszero bernilai benar tepat jika kedua argumen sama.

E4. Buktikan keberadaan dan keunikan rekursi primitif bila f dan g total. Jelaskan perluasan parsial melalui kesetaraan Kleene.

E5. Buktikan bahwa semua PRIM total menggunakan induksi pada konstruksi, serta berikan batas klaimnya.

E6. Definisikan fungsi parsial yang mengembalikan bilangan asli t terkecil dengan $5t=x$. Hitung pada x=20 dan x=21. Mengapa contoh ini parsial?

E7. Buat tabel fungsi q pada lima kandidat sehingga terdapat satu nol di kandidat 4 tetapi $\mu q$ tidak terdefinisi. Kemudian perbaiki satu nilai sehingga $\mu q$ menjadi 4.

E8. Rancang pencarian berbatas untuk bilangan asli terkecil t≤b dengan $t^2=x$, mengembalikan b+1 bila tidak ditemukan. Buktikan invarian dan totalitas.

E9. Buktikan diagonal total komputabel D tidak PRIM, dengan menjelaskan mengapa evaluasi daftar PRIM total tetapi daftar semua TM tidak.

E10. Jelaskan kedua arah teorema komputabel=parsial rekursif. Apa yang belum dibuktikan jika hanya menuliskan $f=\operatorname{out}\circ\mu T$?

## Pembahasan latihan

1. 9.
2. $S(S(S(S(Z(x)))))$.
3. Empat: dua parameter, indeks, nilai sebelumnya.
4. $S(S(P_1^1(x)))$.
5. 5,6,7,8; hasil 8.
6. 0,4,8,12; hasil 12.
7. $3^4=81$.
8. 1, karena basis definisi menganggap hasil perkalian kosong.
9. 0 dan 6.
10. 0 dan 7.
11. 1 dan 0.
12. 1 dan 0.
13. $H(0)=0$, $H(n+1)=H(n)+3$; penambahan 3 adalah tiga penerus.
14. $J(0)=0$, $J(n+1)=J(n)+\operatorname{mul}(n,n)$.
15. $0+1+4+9+16=30$.
16. $5(5+2)=35$.
17. 120, melalui 1,1,2,6,24,120.
18. Indeks naik dari 0 ke n. Setiap sublangkah total, dan ada n pembaruan.
19. Tidak; menggunakan indeks yang lebih besar, bukan nilai sebelumnya.
20. Total berarti setiap masukan memiliki hasil; tidak membatasi waktu atau memori ke ukuran tertentu.
21. Konvensi I/O mengharuskan register tertentu mulai nol atau berisi input yang tepat. Nilai sisa dapat merusak hasil; gunakan register segar atau bersihkan.
22. $4,8,16,32$, hasil 32.
23. Semua tak terdefinisi untuk parameter itu karena bahkan basis gagal.
24. h(x,0), h(x,1), h(x,2) masih sah. h(x,3) dan semua setelahnya gagal.
25. Induksi input membuktikan perilaku suatu rekursi; induksi konstruksi membuktikan semua deskripsi dari aturan pembentuk memiliki sifat yang sama.
26. 3.
27. Tak terdefinisi.
28. d=0, sedangkan s tak terdefinisi.
29. 4, karena 9<11≤12.
30. 5.
31. 6.
32. 2.
33. Tak terdefinisi; pencarian pada kandidat 1 tidak selesai.
34. Tak terdefinisi; semua nilai positif.
35. Tidak; t=0 telah memenuhi syarat, dan tidak ada kandidat sebelumnya.
36. 4, karena $6\cdot4=24\le25<30$.
37. 0, karena $2<5$.
38. Syarat $0<0(t+1)$ salah untuk semua t.
39. Sentinel 6, artinya tidak ada kandidat dalam 0–5.
40. 8.
41. 8 dan 3.
42. $c(x)$ yang mencari t dengan $t^2\ge x$; cukup periksa 0 sampai x.
43. Tidak. Diagonal D adalah kontra-contoh total komputabel non-PRIM.
44. Tidak, minimalisasi dapat tak terdefinisi.
45. Pada predikat karakteristik P, benar=1. Pada pencarian nol q, berhasil ketika q=0 dengan seluruh hasil sebelumnya positif dan terdefinisi. Untuk P total, q=1−P menghubungkan keduanya.
46. Jika $D=p_k$, maka $D(k)=p_k(k)+1=D(k)+1$, kontradiksi.
47. Evaluasi program ke-n pada n mungkin tidak pernah selesai; D tidak dijamin total.
48. Semua q pada kandidat kurang dari 7 wajib terdefinisi positif.
49. Predikat memeriksa apakah suatu kode menggambarkan sejarah yang sah, bukan mengembalikan hasil program langsung.
50. Kode riwayat adalah objek berbeda dari nilai keluaran. Ekstraktor membaca keluaran dari konfigurasi akhir yang benar.

## Pembahasan evaluasi

E1. Buat $a(x,y)=\operatorname{add}(P_1^2(x,y),P_1^2(x,y))$. Buat $b(x,y)=\operatorname{add}(a(x,y),P_2^2(x,y))$. Akhirnya $r=S\circ b$. Semua komponen fungsi dasar atau add yang telah dibangun dengan PR. Maka r adalah PRIM dan nilainya $2x+y+1$.

E2. Definisikan pow(3,n) melalui rekursi, basis 1 dan langkah perkalian 3. Komposisikan dengan S untuk G. Alternatif langsung: $G(0)=2$, $G(n+1)=3(G(n)\ominus1)+1$. Oleh induksi G(n)≥2 dan $G(n)=3^n+1$, sehingga pengurangan terpotong sama dengan pengurangan biasa. Setiap langkah fungsi total; induksi memberi totalitas.

E3. Jika x=y, d(x,y)=d(y,x)=0, sehingga iszero dari jumlahnya menghasilkan 1. Jika x>y, d(x,y)>0 dan d(y,x)=0; jumlah positif. Jika x<y, kebalikannya. Kedua kasus memberi 0. Seluruh operasi dalam PRIM, jadi eq adalah predikat PRIM.

E4. Untuk tiap parameter tetap, $a_0=f(\mathbf x)$ dan $a_{i+1}=g(\mathbf x,i,a_i)$ membangun urutan dengan tepat satu nilai pada tiap indeks karena f dan g total. Definisikan h(x,n)=a_n. Jika h' juga memenuhi persamaan, basis sama, dan kesamaan pada n memaksa kesamaan pada n+1; induksi memberi unik. Untuk f/g parsial, gunakan definisi nilai yang terdefinisi iff seluruh rantai hingga n terdefinisi. Kesetaraan Kleene memasukkan kasus dua sisi tidak terdefinisi dan bukti induksi berlaku dengan kasus tambahan.

E5. Fungsi dasar total. Komposisi dengan seluruh argumen total menghasilkan nilai yang terdefinisi. Rekursi primitif dengan f,g total menghasilkan hasil pada setiap parameter dan n berhingga dengan bukti E4. Semua fungsi PRIM adalah konstruksi berhingga dari tiga jenis itu. Induksi struktural menyelesaikan teorema. Totalitas tidak menjamin efisiensi atau bahwa semua fungsi total ada dalam PRIM.

E6. Definisikan $m(x)=\min\{t:5t=x\}$. Untuk 20, t=4. Untuk 21 tidak ada t asli dengan hasil 21, sehingga pencarian berlangsung tanpa batas. Predikat $5t=x$ total dan primitif rekursif, tetapi minimalisasinya tidak total.

E7. Ambil q(0)=2, q(1)=1, q(2) tak terdefinisi, q(3)=5, q(4)=0. Tidak ada nilai $\mu q$ karena kandidat 2 tidak berhasil diselesaikan. Jika ubah q(2)=3, semua kandidat lebih kecil dari 4 positif dan terdefinisi; $\mu q=4$.

E8. Ambil P(x,i)=eq(mul(i,i),x), predikat PRIM. Awal H=b+1. Pada indeks i dari 0 sampai b, bila H masih sentinel dan P=1, simpan i, selain itu H tidak berubah. Invarian setelah memeriksa i kandidat: H adalah indeks terkecil yang ditemukan dalam kandidat yang sudah diperiksa, atau sentinel jika belum ada. Basis sebelum pemeriksaan benar. Pada langkah berikutnya, hasil lama yang ditemukan lebih awal selalu dipertahankan; jika belum ada dan predikat benar, kandidat baru menjadi minimum; jika salah, sentinel dipertahankan. b+1 langkah selesai dan menghasilkan hasil spesifikasi. Tiga operator pembaruan adalah PRIM, sehingga konstruksi PRIM.

E9. Daftar deskripsi PRIM satu argumen dapat dienumerasi melalui panjang kata lalu urutan leksikografis, menyaring sintaks dan aritas sah. Untuk setiap deskripsi, evaluator menerapkan fungsi dasar dan operator pembentuk secara rekursif hingga berhingga; setiap rekursi numerik terbatas dan subfungsi total. Jadi algoritma menemukan deskripsi ke-n lalu menghitung p_n(n)+1 total. Jika D=p_k, pada k muncul kontradiksi $D(k)=D(k)+1$. Daftar mesin Turing dapat dienumerasi, tetapi eksekusi setiap program tidak dijamin selesai; evaluator gabungan parsial. Itu sebabnya diagonal PRIM tidak sama dengan klaim diagonal total atas semua program.

E10. Arah ke mesin dibuktikan dengan implementasi fungsi dasar, komposisi, rekursi primitif dan loop minimalisasi yang berhenti tepat ketika kandidat nol pertama yang sah ditemukan. Arah dari mesin membutuhkan pengodean konfigurasi dan riwayat, predikat T yang memeriksa data input, setiap transisi serta kondisi akhir, dan fungsi out yang mengekstrak keluaran riwayat yang sah. Bila kedua fungsi PRIM dan pencarian menemukan kode iff mesin berhenti, komposisi memberi fungsi parsial rekursif. Tanpa mengonstruksi atau mengutip tepat teorema bahwa T dan out PRIM, rumus saja belum membuktikan arah tersebut.

## Rujukan dan batas cakupan

- K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account* (2015), Appendix §2.1–2.2 hlm.279–281 (PDF unggahan hlm.290–292) actual. Fungsi dasar, komposisi, rekursi primitif, predikat karakteristik dan minimalisasi predikat.
- K8 Andrew Pitts dan Tobias Kohn, [*Computation Theory*](https://www.cl.cam.ac.uk/teaching/2021/CompTheory/comt-notes.pdf), Ch7 pp43–45, Ch8 pp47–54 actual. Ketatnya komposisi, kesetaraan Kleene, bukti keunikan rekursi, minimisasi parsial dan konstruksi mesin. Diagonal evaluator PRIM disajikan sebagai pengayaan pembuktian tersendiri.
- Soal, fungsi r, H, G, pencarian akar kuadrat, dan contoh parsial dibuat orisinal. Rumus standar add, mul, pow, pred, definisi μ dan fungsi rekursif memiliki atribusi sumber. Bukti pengodean riwayat dilanjutkan pada Bab 7.2; tidak diklaim selesai hanya dengan satu rumus.
