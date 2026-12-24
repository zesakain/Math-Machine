# Bab 3.1 A — Polinomial: mengenali struktur, mengelompokkan, menambah dan mengurangi

> **Tujuan:** sesudah bab ini kamu dapat membaca sebuah ekspresi aljabar sebagai kumpulan kontribusi yang teratur, menentukan apakah ekspresi itu polinomial, menentukan derajatnya, membedakan klasifikasi persamaan dari solusi, serta menulis ulang ekspresi tanpa kehilangan tanda atau syarat domain. Jangan buru-buru menghafal nama; kita menurunkannya dari aturan yang sudah kamu kuasai.

**Prasyarat:** [bahasa aljabar](ch01-01-language.md), [hukum operasi](ch01-02-operation-laws.md), [pangkat positif dan nol](ch02-03-exponents.md), [pangkat integer](ch02-03b-integer-powers.md), dan [pangkat rasional](ch02-03d-rational-powers.md). Variabel tanpa nilai tertentu bukan berarti tidak punya makna; kita akan memperlakukan huruf sebagai tempat bagi bilangan real, kecuali dinyatakan lain.

**Sumber akademik:** R2, Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §4.4 hlm. 214–221 dan §4.5 hlm. 221–227 (hingga heading §4.6). Seluruh teks dan jenis latihan/review diperiksa, dengan halaman 219–220, 223, 226–227 diperiksa visual.

Definisi dan urutan keterampilan diadaptasi dengan penjelasan, contoh, pembuktian, serta soal orisinal. Lihat [register sumber](../../REFERENCES.md). Perbedaan antara klasifikasi persamaan sebagaimana tertulis dan klasifikasi setelah normalisasi dijelaskan secara sengaja.

## 1. Dari saldo menuju ekspresi

Bayangkan suatu bengkel memiliki pesanan yang belum ditentukan. Harga satu pelat adalah $p$ satuan uang dan harga satu baut adalah $b$. Jika kita memesan empat pelat dan sembilan baut, ekspresi biaya adalah $4p+9b$. Bila kemudian ada biaya tetap 13 satuan uang, hasilnya $4p+9b+13$.

Kita tidak tahu harga saat ini, tetapi kita tahu persis hubungan biaya terhadap harga. Itulah alasan mempelajari ekspresi sebelum mempelajari penyelesaian persamaan. Ekspresi menyatakan cara menghitung; persamaan menyatakan sebuah hubungan kesetaraan yang ingin kita periksa.

Apabila pesanan kedua berisi dua pelat dan tiga baut, total biaya (tanpa biaya tetap) menjadi $(4p+9b)+(2p+3b)$. Ada enam pelat dan dua belas baut. Kita tidak dapat menggantinya dengan delapan belas pelat. Angka 18 adalah jumlah benda, bukan jumlah harga. Untuk biaya kita perlu memperhitungkan jenis kontribusi yang berbeda.

Sekarang anggap suatu panel persegi panjang mempunyai lebar $x$ dan tinggi $y$. Luas satu panel adalah $xy$, sedangkan luas suatu panel persegi dengan sisi $x$ adalah $x^2$. Lima kali luas persegi ditambah dua kali luas persegi panjang adalah $5x^2+2xy$. Keduanya mungkin secara kebetulan memiliki luas sama untuk nilai tertentu, misalnya $x=y$, tetapi rumusnya berbeda bila kita tidak menetapkan hubungan khusus.

**Epistemologi:** biaya dan luas adalah model, bukan hukum aljabar universal tentang benda fisik. Identitas $4p+2p=6p$ berlaku untuk semua nilai real, bahkan ketika $p$ negatif dan tidak cocok sebagai harga barang. Pembuktian identitas berasal dari distribusi. Model menentukan pilihan nilai yang masuk akal. Jangan menggunakan asumsi bahwa semua variabel adalah ukuran positif apabila soal tidak memintanya.

Tujuan tulisan berikutnya adalah mempertahankan perbedaan antara nilai sesaat dan hubungan yang berlaku untuk setiap pilihan nilai. Begitu perbedaan ini jelas, klasifikasi tidak lagi sekadar memberi nama berdasarkan bentuk huruf.

Kredit konteks pedagogis: R2 §4.5.2–4.5.5 hlm. 221–222 menggunakan besaran sejenis; contoh bengkel dan panel adalah model orisinal.

## 2. Definisi polinomial dan kartu istilah

### Apa yang dimaksud dengan satu suku?

Dalam suatu jumlah yang telah dibuka, setiap komponen bertanda yang dijumlahkan disebut **suku** (*term*). Misalnya $-8u^3+4uv-12$ memiliki tiga suku, yaitu $-8u^3$, $4uv$, dan $-12$. Tanda minus merupakan bagian dari suku. Sebaliknya, dalam $6(u+v)$, yang tampak pada tingkat luar ialah satu hasil kali: faktor $6$ dan faktor $(u+v)$. Setelah distribusi, kita membaca dua suku.

Pada $-8u^3$, $-8$ adalah **koefisien numerik** dan $u^3$ adalah bagian variabel. Pada $4uv$, koefisien numerik adalah $4$. Pada suku $-12$, koefisien numeriknya adalah seluruh bilangan $-12$, dan bagian variabelnya dapat dianggap $1$ (hasil kali kosong). Pada $-v$ koefisiennya $-1$; pada $v$ koefisiennya $1$.

Definisi formal yang kita perlukan:

- **Monomial** tak nol dalam peubah $x_1,\ldots,x_m$ adalah sebuah hasil kali bilangan real tak nol $c$ dengan pangkat integer tak negatif dari setiap peubah. Contoh $-2x^3y^2$, $\frac37 z$, dan $\sqrt2$.
- **Polinomial** (*polynomial*) adalah jumlah berhingga monomial, beserta polinomial nol (jumlah kosong). Koefisien boleh berupa bilangan real apa saja. Nol dan satu merupakan polinomial. Istilah "berhingga" penting; kita tidak sedang mempelajari deret tak hingga.
- Sebuah **suku konstan** mempunyai bagian variabel $1$. Dengan demikian $6$ adalah monomial berderajat nol; $0$ tidak dihitung sebagai monomial tak nol dalam klasifikasi kita.
- **Bentuk terurut/tereduksi** dalam satu peubah adalah jumlah yang sudah menggabungkan bagian variabel identik, menghapus suku berkoefisien nol, dan menulis pangkat dalam urutan menurun. Dalam beberapa peubah, gunakan urutan yang dinyatakan, misalnya derajat total menurun lalu urutan alfabet peubah untuk memecahkan seri. Urutan tidak mengubah polinomial.

Dalam satu peubah, bentuk tersebut bisa dinyatakan:

```math
P(x)=c_nx^n+c_{n-1}x^{n-1}+\cdots+c_1x+c_0,\qquad n\ge 0,\quad c_n\ne0.
```

Di sini $c_0,\ldots,c_n$ adalah bilangan real, bukan fungsi dari $x$. Masing-masing dapat bernilai nol kecuali koefisien terakhir $c_n$ yang menyatakan pangkat terbesar yang masih ada. Penulisan formal $x^0$ pada suku konstan berarti monomial konstan $1$ di semua $x$, termasuk nol.

Kita tidak sedang menetapkan nilai ekspresi numerik umum $0^0$. Jika sumber soal secara eksplisit menyatakan $x^0$ dengan syarat $x\ne0$ (seperti pada aturan pangkat sebelumnya), syarat itu tetap berlaku ketika menyederhanakan ekspresi tersebut. Perbedaan ini menjaga definisi formal polinomial dan domain fungsi asal.

### Istilah dan asal kata

| Istilah | Asal leksikal dan fungsi | Contoh serta batas |
|---|---|---|
| Polynomial | Unsur Yunani *poly-* (banyak) dengan akhir yang mengikuti binomial; H10 dan H24. | $3x^2-6$ tetap polinomial meski hanya dua suku. |
| Monomial | *mono-* berarti satu; H10, H19. | $6r^2t$ satu suku walaupun dua peubah. |
| Binomial | Latin *bi-* dan *nomen* (nama); melalui *binomium*, H24. | $x^5-2$ dua suku, bukan derajat dua. |
| Trinomial | *tri-* (tiga) dan akhiran -nomial yang mengikuti binomial; H24. | $x^9+2x+3$ tiga suku, bukan derajat tiga. |
| Degree (derajat) | Riwayat kata berkaitan dengan tingkatan atau langkah, H10. | Derajat $x^4y^2$ adalah 6 jika kedua peubah diperhitungkan. |
| Linear | Berasal dari kata tentang garis, H10. | $2x-4$ derajat 1; dalam linear algebra kelak kita akan membedakan polinomial linear dengan peta yang mempertahankan penjumlahan. |
| Quadratic | Berkaitan dengan persegi/kuadrat, H18. | $2x^2-7$ derajat 2, dan $xy$ juga memiliki derajat total 2. |
| Cubic | Berkaitan dengan cube, melalui Latin *cubus* dari Yunani *kybos*, H24. | $x^3+8$ derajat 3. |
| Coefficient | Asal dalam gagasan berkontribusi bersama, H21. | Koefisien $-5$ pada $-5x^2$; bukan $x^2$. |
| Like terms | Secara harfiah suku sejenis: bagian variabel identik; R2 §4.5. | $x^2y$ dan $yx^2$ sejenis, tetapi $xy^2$ tidak. |

Arti historis membantu mengingat; arti formal di ataslah yang menentukan status suatu objek. Misalnya, istilah binomial tidak berbicara tentang dua huruf. $12x^{11}-4$ hanya mempunyai satu variabel namun merupakan binomial. $abc$ memiliki tiga variabel tetapi hanya satu suku.

**Dasar pengetahuan:** definisi merupakan pilihan matematika yang membuat hukum berikut sistematis. Istilah tidak membuktikan hukum; hukum diperoleh dari operasi real yang telah dibahas. Kredit: R2 §4.4.2–4.4.3 hlm. 214–217; [H10, H18, H19, H21, H24](../../REFERENCES.md).

## 3. Mengenali polinomial tanpa terjebak tampilan

Periksa apakah bagian variabel merupakan hasil kali pangkat integer tak negatif. Selanjutnya periksa apakah ada jumlah sejumlah berhingga suku. Bilangan tetap yang kompleks bentuk tulisannya boleh menjadi koefisien asal merupakan real yang terdefinisi. Misalnya $\frac{7}{11}x^4$ dan $\sqrt5\,x$ adalah polinomial real. Larangan pembagian oleh variabel tidak sama dengan larangan pecahan.

| Ekspresi | Klasifikasi dan alasan |
|---|---|
| $-\frac{11}{4}x^5y^2$ | Ya: koefisien rasional, pangkat 5 dan 2. |
| $8-3r^2+4r$ | Ya: tiga monomial. |
| $7x^{-2}+3x$ | Tidak sebagai bentuk polinomial: pangkat negatif. Domain $x\ne0$. |
| $\frac{2}{t+8}$ | Tidak: pembagi bergantung pada $t$; $t\ne-8$. |
| $9\sqrt{q}$ | Tidak sebagai polinomial dalam $q$: pangkat $1/2$, $q\ge0$. |
| $\frac{\sqrt{13}}{5}$ | Ya: konstanta real, derajat nol. |
| $(2x-3)+6x$ | Ya: jumlah dapat dibuka dan digabungkan. |
| $\frac{x^2+9x}{x}$ | Ekspresi asal rasional dengan $x\ne0$; pada domain itu sama dengan $x+9$. |
| $s^{2}+s^{-1}-s^{-1}$ | Asal bukan bentuk polinomial dan $s\ne0$; bernilai $s^2$ pada domain asal. |
| $3^x$ | Bukan polinomial dalam $x$: variabel berada sebagai eksponen. |

Jangan membuang domain apabila penyederhanaan menghilangkan penyebut. Kita dapat menulis $\frac{x^2+9x}{x}=x+9$ jika $x\ne0$. Di titik nol ekspresi kiri tidak terdefinisi, sedangkan polinomial kanan terdefinisi. Polinomial kanan merupakan perluasan dari ekspresi tersebut, bukan fungsi yang secara otomatis mempunyai domain asal yang sama.

**Contoh dan noncontoh terbalik:** setiap polinomial merupakan ekspresi aljabar, tetapi tidak semua ekspresi aljabar merupakan polinomial. Pernyataan pertama mengikuti definisi, bukan dari menguji ribuan ekspresi. Untuk menolak pernyataan sebaliknya, cukup $1/x$: pembagian oleh peubah menghasilkan ekspresi aljabar dengan pembatasan domain yang tidak memenuhi bentuk polinomial.

Bahkan jika pembagi dapat dibuktikan tidak nol untuk semua real, misalnya $x^2+1$, pembagian oleh pembagi itu tidak otomatis polinomial. Contoh $1/(x^2+1)$: untuk membuktikan secara lengkap bahwa ini tidak bisa sama dengan polinomial, nanti kita gunakan teorema derajat hasil kali pada Bab 3.1 B. Untuk bab ini kita hanya perlu mengenali bahwa tulisan itu rasional dan tidak berbentuk jumlah monomial.

**Pilih peubah secara eksplisit.** Ekspresi $ax^2+2x+6$ dapat diperlakukan sebagai polinomial dalam $x$ dengan parameter $a$ tetap. Jika $a=0$, derajatnya 1; jika $a\ne0$, derajatnya 2. Apabila $a$ dan $x$ keduanya merupakan peubah bebas, derajat totalnya 3. Dengan $k$ tetap, $t^k$ baru merupakan monomial langsung dalam $t$ bila $k$ integer tak negatif. Tidak perlu mengganti simbol huruf dengan angka untuk memahami syarat ini.

Kredit: R2 §4.4.2 dan latihan konseptual hlm. 220; analisis domain dan parameter merupakan pengembangan orisinal dari hukum pangkat Bab 2.3.

## 4. Dua sumbu klasifikasi: jumlah suku dan derajat

### Hitung jumlah suku yang berbeda setelah penggabungan

Polinomial tak nol dengan satu, dua, tiga suku disebut monomial, binomial, trinomial. Empat suku atau lebih tetap disebut polinomial (tidak perlu memberi nama khusus). Polinomial nol memiliki nol suku tak nol. Periksa $3x^2-2x^2+5x^2$: setelah digabung, koefisien 6, satu suku. Menghitung tiga simbol pangkat sebagai tiga suku final akan salah. Sebaliknya $x^2+x+2$ tidak dapat digabung menjadi satu suku karena bagian variabel berbeda.

### Menentukan derajat setiap suku

Untuk $cx^r$ dengan $c\ne0$, derajat dalam $x$ adalah $r$. Koefisien tidak memengaruhi derajat. Misalnya $9^5x^2$ tetap berderajat 2 walaupun 9 juga memiliki eksponen 5. Untuk $-12x^2y^6z$, tuliskan eksponen implisit $z^1$; derajat totalnya $2+6+1=9$, sementara derajat masing-masing peubah berturut-turut 2, 6, dan 1. Jika suatu peubah tidak muncul, eksponen formal adalah nol.

Kita mendefinisikan derajat total monomial $cx_1^{e_1}\cdots x_m^{e_m}$ sebagai:

```math
\deg(cx_1^{e_1}\cdots x_m^{e_m})=e_1+\cdots+e_m\quad(c\ne0).
```

Mengapa jumlah eksponen? Karena kita menghitung seluruh banyaknya faktor variabel dalam perkalian: $x^2y^6z=(x\cdot x)(y\cdots y)z$. Pemilihan definisi ini nanti memberikan sifat derajat produk dan membantu menerangkan perilaku penskalaan secara seragam. Derajat terhadap $x$ sendiri hanya menghitung faktor $x$. Derajat bukan banyak suku, bukan nilai ekspresi dan bukan jumlah koefisien.

**Contoh penskalaan:** $M(x,y)=5x^2y^3$. Jika $x$ dan $y$ masing-masing dikalikan $t$, maka

```math
M(tx,ty)=5(tx)^2(ty)^3=5t^{2+3}x^2y^3=t^5M(x,y).
```

Ini sebuah identitas dari hukum pangkat. Karena derajat total adalah 5, penskalaan seragam memberi faktor $t^5$. Ketika peubah berupa dimensi geometris, satuan dan makna fisik bergantung pada model; penalaran aljabar sendiri tidak menganggap semua peubah sejenis.

### Menentukan derajat polinomial

Derajat total polinomial tak nol merupakan derajat terbesar di antara suku tak nol setelah penggabungan. Untuk polinomial satu peubah $P(x)$ terurut, derajatnya $n$ dari bentuk di §2. Suku dengan derajat $n$ disebut suku utama, dan $c_n$ koefisien utama.

Jika beberapa peubah memiliki derajat total sama, sebut semua suku dengan derajat total terbesar; “suku utama” tunggal bergantung pada urutan monomial yang dipilih, bukan sekadar derajat. Kita tidak memerlukan pemilihan urutan formal untuk bab ini.

| Bentuk tereduksi | Jumlah suku, jenis | Derajat |
|---|---|---|
| $-8$ | 1, monomial konstan | 0 |
| $4z$ | 1, monomial linear | 1 |
| $-5+3x^4$ | 2, binomial | 4 |
| $x^2+7x-3$ | 3, trinomial kuadratik | 2 |
| $-r^7+3r^3+4r+8$ | 4, polinomial | 7 |
| $2xy^4-3x^2y^3$ | 2, binomial | 5, masing-masing suku derajat 5 |
| $4xy^2+9z^8-5z$ | 3, trinomial | 8 |

Istilah linear (1), kuadratik (2), kubik (3) merujuk pada derajat, sedangkan derajat 4 atau lebih dapat disebut dengan bilangan derajatnya. Polinomial konstan tak nol memiliki derajat 0. Pada buku ini polinomial nol **tidak mempunyai derajat**; dalam teori lain ditemukan konvensi $-\infty$ untuk membantu rumus. Jangan menyamakan nol dengan konstanta tak nol ketika mengambil maksimum. Suatu ekspresi yang tampak berderajat 12 dapat menjadi nol setelah koefisiennya dibatalkan.

Contoh $8q^{12}+5q^3-8q^{12}+2$: dua suku terbesar lenyap, sehingga $5q^3+2$ adalah binomial kubik, derajat 3, koefisien utama 5. Atau $4x^4-4x^4=0$; maksimum atas koleksi suku tak nol kosong tidak tersedia.

Kredit: R2 §4.4.3 hlm. 215–217, latihan hlm. 218–220. Derajat per peubah dan alasan skala adalah pengembangan orisinal.

## 5. Persamaan polinomial: dua cara melaporkan derajat

Ekspresi tidak berkata benar atau salah. Persamaan menyatakan bahwa dua ekspresi memiliki nilai sama. Persamaan $x^3-5x=8$ adalah persamaan dengan ruas polinomial; tujuan klasifikasi adalah mengenali struktur, bukan menyelesaikannya.

R2 §4.4.4 hlm. 217 mendefinisikan derajat persamaan berdasarkan derajat tertinggi aras kedua ruas sebagaimana dinyatakan. Ini berguna sebagai pengamatan awal. Namun karena kita dapat mengubah ruas dengan operasi setara, **derajat bentuk tertulis** dan **derajat bentuk nol tereduksi** harus dibedakan. Kita akan melaporkan keduanya ketika berbeda. Bentuk baku untuk analisis ialah:

```math
L=R\quad\Longleftrightarrow\quad L-R=0.
```

Buktinya sederhana: tambah invers aditif $-R$ pada kedua ruas. Jika $L=R$, diperoleh $L+(-R)=R+(-R)=0$. Sebaliknya, jika $L-R=0$, tambah $R$ pada kedua ruas dan gunakan asosiativitas/identitas, sehingga $L=R$. Ini kesetaraan logis pada domain kedua ruas; kita tidak membagi dengan ekspresi yang mungkin nol.

| Persamaan | Derajat tertulis | Bentuk nol tereduksi dan derajat efektif |
|---|---:|---|
| $4x-13=7$ | 1 | $4x-20=0$, linear |
| $y=2x^2-11$ | 2 | $-2x^2+y+11=0$, kuadratik total |
| $7u^3+3u=4u^2-1$ | 3 | $7u^3-4u^2+3u+1=0$, kubik |
| $2r^5+2r=3r^2-6$ | 5 | $2r^5-3r^2+2r+6=0$, derajat 5 |
| $6xy+3x-4=6xy+y$ | 2 | $3x-y-4=0$, linear |
| $9a^6+a=9a^6+a$ | 6 | $0=0$, identitas, tanpa derajat efektif |
| $x^2+8=x^2+5$ | 2 | $3=0$, kontradiksi; polinomial selisih derajat 0 |
| $u^2v^3=10$ | 5 | $u^2v^3-10=0$, derajat total 5 |

Mengapa derajat efektif bermanfaat? Jika kedua ruas memiliki struktur derajat tinggi yang sama, kita boleh menghilangkannya dengan pengurangan. Mengklasifikasikan bentuk tertulis tidak salah menurut definisi R2; tetapi bila kamu hendak memilih metode untuk menyelesaikan persamaan, gunakan bentuk nol yang telah digabung.

Derajat tidak menentukan solusi atau gambar grafik secara lengkap. $y=x^2$ dan $y=-x^2+7$ memiliki derajat sama tetapi bentuk/bukaan/lokasi berbeda. Bahkan $x^2+y^2=1$ dan $xy=1$ memiliki derajat total 2 tetapi himpunan solusi bidang yang berbeda. Jadi jangan menafsirkan petunjuk R2 tentang jenis grafik sebagai jaminan satu bentuk grafik untuk semua polinomial yang sama derajat. Geometri dan grafik kita pelajari sistematis di Bab 4 dan geometri sekolah.

Lebih hati-hati lagi, persamaan $(x-4)^2=0$ dan $x-4=0$ ekuivalen sebagai kondisi nol pada real, tetapi derajat bentuk nol masing-masing 2 dan 1. Derajat merupakan sifat polinomial atau representasi persamaan, tidak ditentukan oleh himpunan solusi saja.

Kredit: R2 §4.4.4–4.4.8 hlm. 217–220. Pembeda bentuk tertulis vs setelah pengurangan, identitas dan kontradiksi, serta batas grafik adalah elaborasi orisinal.

## 6. Suku sejenis: alasan matematis untuk menggabungkan

Kalau $cM$ dan $dM$ mempunyai bagian variabel identik $M$, distribusi mengatakan:

```math
cM+dM=(c+d)M,\qquad cM-dM=(c-d)M .
```

Ini bukan tebakan. Sifat distributif perkalian terhadap penjumlahan sudah dikenalkan sebagai hukum operasi real. Untuk pengurangan, tulis $-dM=(-d)M$, sehingga $cM+(-d)M=(c-d)M$. Perhatikan bahwa yang dijumlahkan adalah koefisien. Pangkat tetap.

**Contoh perlahan.** Sederhanakan $7x^3-4y^2+2x^3+3y^2-x^3-6$.

- Tandai kelompok $x^3$: $7$, $2$, dan $-1$.
- Tandai kelompok $y^2$: $-4$, $3$.
- Suku konstan $-6$ tetap berdiri sendiri.
- Gunakan komutativitas dan asosiativitas untuk memindahkan dan mengelompokkan, tanpa kehilangan tanda:
  

```math
\begin{aligned}
&7x^3+2x^3-x^3-4y^2+3y^2-6\\
&=(7+2-1)x^3+(-4+3)y^2-6\\
&=8x^3-y^2-6.
\end{aligned}
```

Pangkat $x^3$ tidak berubah karena penjumlahan banyaknya $x^3$ berbeda dari mengalikan $x^3$. Jika kita mengalikan $x^3x^3$, barulah pangkat menjadi 6. Bedakan penjumlahan dan perkalian. $x^2+x^3$ bukan $x^5$: pada $x=2$, kiri 4+8=12 dan kanan 32. Satu kontracontoh cukup menolak identitas universal.

**Peubah beberapa:** $6x^2y+7yx^2-4xy^2$ menjadi $13x^2y-4xy^2$. Dua suku pertama sejenis karena $yx^2=x^2y$ (komutativitas). Suku terakhir bukan sejenis: eksponen $x$ dan $y$ dipertukarkan. Kesamaan derajat total 3 tidak menjamin kesamaan bagian variabel.

**Peubah dan kapitalisasi:** $2A+5a$ tidak otomatis $7a$. Huruf $A$ dan $a$ adalah peubah berbeda, kecuali suatu soal menetapkan hubungan $A=a$. Penulisan $6xy3$ dapat berarti $6\cdot x\cdot y\cdot3=18xy$ jika angka 3 ditulis sejajar, bukan eksponen; pakai $6xy^3$ untuk pangkat agar tidak rancu. Kita menormalisasi hasil kali konstanta, faktor huruf, dan eksponen berulang sebelum menggabungkan suku.

**Eksponen nol eksplisit:** dengan $z\ne0$, $5x^2z^0-3x^2+9z$ menjadi $2x^2+9z$, tetap pada syarat $z\ne0$. Dengan $w\ne0$, $w^0-8w^0+7w^0=0$ pada syarat tersebut, sekalipun ekspresi hasil tertulis nol. Hilangnya sebuah huruf dalam hasil tidak menghapus pembatasan nilai asal.

### Representasi tabel koefisien

Sederhanakan $3a^2b-4b+5ab^2-7a^2b+9b+5-2ab^2$.

| Bagian variabel (pangkat a,b) | Koefisien sebelum gabung | Jumlah |
|---|---|---:|
| $a^2b$ (2,1) | 3, -7 | -4 |
| $ab^2$ (1,2) | 5, -2 | 3 |
| $b$ (0,1) | -4, 9 | 5 |
| $1$ (0,0) | 5 | 5 |

Hasil $-4a^2b+3ab^2+5b+5$. Ini menunjukkan bahwa suku sejenis didefinisikan oleh seluruh daftar eksponen, bukan oleh derajat total. Tabel juga membedakan tempat yang kosong (koefisien nol implisit) dari koefisien tak nol yang perlu disimpan.

**Teorema penjumlahan derajat:** jika $P,Q$ polinomial dan $P+Q$ tidak nol, derajatnya tidak melebihi maksimum derajat $P,Q$ (abaikan salah satu jika nol). Bukti: penggabungan tidak menciptakan bagian variabel baru; setiap bagian variabel berasal dari $P$ atau $Q$.

Koefisien yang menjadi nol dihapus. Maka derajat tertinggi tidak mungkin melebihi derajat terbesar asal. Jika derajat $P\ne\deg Q$ dan keduanya tak nol, suku berderajat lebih tinggi milik satu sisi tidak dapat dibatalkan oleh sisi lain; derajat jumlah sama dengan maksimum. Jika derajat sama, hasil mungkin turun atau tetap. Untuk selisih ganti $Q$ dengan $-Q$.

Kredit: R2 §4.5.2–4.5.7 hlm. 221–222 dan hlm. 224–225; tabel dan teorema merupakan pengembangan dari hukum distribusi.

## 7. Membuka kurung dengan distribusi dan tanda

Tidak semua suku sejenis terlihat dalam tulisan asal. Tentukan dulu tindakan terhadap kelompok. Tanda tambah di depan kurung bermakna perkalian dengan $1$ atau penjumlahan langsung kelompok; tanda minus di depan kurung adalah perkalian dengan $-1$. 

```math
\begin{aligned}
+(a+b)&=1(a+b)=a+b,\\
-(a+b)&=(-1)(a+b)=-a-b,\\
-(a-b)&=-a+b.
\end{aligned}
```

Baris terakhir sering membingungkan. Yang negatif bukan hanya $a$; faktor $-1$ juga dikalikan $-b$. Karena hasil kali dua bilangan negatif menghasilkan positif, hasilnya $-a+b$. Bukan $-a-b$. Jika faktor adalah $-6$, setiap suku di dalam dikalikan $-6$; tidak cukup mendistribusikan ke suku pertama.

**Contoh 1:** $5(2x-3)+4-x$.

```math
\begin{aligned}
5(2x-3)+4-x &=10x-15+4-x\\
&=(10-1)x+(-15+4)\\
&=9x-11.
\end{aligned}
```

**Contoh 2:** $(7x^2-3x+8)-(5x^2+4x-6)$.

```math
\begin{aligned}
&7x^2-3x+8-5x^2-4x+6\\
&=(7-5)x^2+(-3-4)x+(8+6)\\
&=2x^2-7x+14.
\end{aligned}
```

Pada langkah pertama seluruh suku ruas kedua berubah tanda. Cara kedua adalah menuliskan kedua polinomial dalam kolom, kemudian kurangi koefisien setiap pangkat: koefisien $x^2$: $7-5=2$; $x$: $-3-4=-7$; konstanta: $8-(-6)=14$. Keduanya memberikan hasil identik karena hukum distribusi.

**Contoh 3: kelompok bersarang.** Sederhanakan $4[2u-3(1-2u)]+5$.

```math
\begin{aligned}
4[2u-3(1-2u)]+5
&=4[2u-3+6u]+5\\
&=4[8u-3]+5\\
&=32u-12+5\\
&=32u-7.
\end{aligned}
```

Kerjakan kelompok terdalam lebih dulu; sederhanakan isinya sebelum mendistribusikan faktor luar. Tidak wajib memakai urutan ini bila kamu membuktikan langkah setara, tetapi ini prosedur yang kecil kemungkinan salah.

**Contoh 4: faktor monomial.** Sederhanakan $3xy(2x-y+4)-4x^2y+xy^2$.

```math
\begin{aligned}
&6x^2y-3xy^2+12xy-4x^2y+xy^2\\
&=(6-4)x^2y+(-3+1)xy^2+12xy\\
&=2x^2y-2xy^2+12xy.
\end{aligned}
```

Distribusi diterapkan dulu, kemudian hukum produk pangkat untuk setiap huruf, kemudian penggabungan. Perkalian umum dua polinomial kita bahas di Bab 3.1 B; contoh ini hanya memakai perkalian satu monomial dengan kelompok dan review hukum pangkat sebelumnya.

**Contoh 5: beberapa kurung identik.** $4(3r-2s+1)-7(3r-2s+1)$. Satu jalan dengan membuka dua kurung. Jalan lebih pendek: anggap $M=3r-2s+1$, sehingga $4M-7M=-3M=-9r+6s-3$. Keduanya benar. Jadi tidak setiap pemecahan memerlukan ekspansi secara langsung. R2 mengajarkan membuka kurung untuk memperoleh bentuk tereduksi; bentuk faktorisasi sementara dapat membantu melihat struktur.

**Uji terhadap kesalahan:** jika seseorang menulis $-(x^2-3)=-x^2-3$, substitusi $x=0$ menghasilkan $3=-3$, salah. Uji satu atau beberapa nilai bisa menemukan ketidaksamaan, tetapi tidak membuktikan identitas. Identitas yang benar dibuktikan oleh distribusi, bukan karena dua hasil kebetulan sama untuk nilai yang kita coba.

Kredit: R2 §4.5.8–4.5.12 hlm. 222–227, termasuk variasi faktor $1$, faktor numerik negatif, monomial multipeubah, kurung ganda, urutan menurun dan review.

## 8. Strategi, bukti singkat, dan pemeriksaan

### Prosedur dari membaca sampai jawaban

1. Tentukan peubah yang dianggap bebas; catat domain dari pembagian, pangkat negatif atau pangkat nol eksplisit. Jangan mengubah domain di tengah proses.
2. Tandai operasi tingkat luar. Apakah ini jumlah, hasil kali, persamaan, atau bentuk lain? Pada persamaan tandai masing-masing ruas.
3. Buka kelompok yang menghalangi penggabungan menggunakan distribusi; tangani tanda minus sebagai faktor $-1$. Terapkan hukum pangkat hanya pada hasil kali faktor dengan basis yang sama.
4. Ubah setiap suku menjadi koefisien bertanda kali bagian variabel yang terurut. Jika $A$ dan $a$ berbeda, jangan menyatukannya.
5. Kumpulkan koefisien berdasarkan bagian variabel identik. Hitung jumlah tepat, hapus kelompok yang koefisiennya nol.
6. Tuliskan hasil dengan urutan menurun menurut pangkat atau total derajat. Jika ada seri, pilih urutan konsisten. Laporkan jumlah suku, derajat dan koefisien hanya setelah bentuk direduksi.
7. Bila berupa persamaan, buat selisih ruas (jika perlu) untuk menemukan derajat bentuk efektif; jangan menyelesaikan dengan membagi variabel tanpa syarat.
8. Periksa kewajaran: jumlah derajat, tanda, domain; substitusi sederhana sebagai pemeriksaan, bukan bukti.

Misalnya $2x^3(x+2)-x^2(2x^2+3x)+5x^3-7$. Pada tingkat pertama ada empat kontribusi. Buka hasil kali:

```math
2x^4+4x^3-2x^4-3x^3+5x^3-7
=6x^3-7.
```

Suku $x^4$ hilang. Pada $x=1$, asal $6-5+5-7=-1$ dan hasil $6-7=-1$. Pemeriksaan ini bagus, namun kita mengetahui kesetaraan untuk setiap real karena setiap langkah merupakan hukum operasi.

### Apa yang sedang dibuktikan, dan apa yang tidak

Kita telah menurunkan aturan penggabungan dan distribusi dari hukum dasar; kita belum membuktikan seluruh teori keunikan polinomial sebagai fungsi. Secara formal kita mengenali polinomial melalui daftar koefisien berhingga, sehingga bentuk tereduksi unik menurut daftar tersebut.

Untuk mengidentifikasi dua polinomial dari kesamaan nilai pada semua real, bukti membutuhkan sifat tambahan (kelak teorema tentang banyak akar). Kita tidak boleh berargumen bahwa dua polinomial sama hanya karena pada tiga masukan hasilnya sama.

Sebagai contoh, $P(x)=0$ dan $Q(x)=x^3-x$ sama-sama nol saat $x=-1,0,1$, tetapi pada $x=2$, $Q(2)=6$. Menebak identitas dari beberapa titik adalah dugaan empiris. Bukti simbolik menguji seluruh domain. Untuk sekarang, apabila dua hasil reduksi memiliki daftar koefisien yang sama, keduanya mewakili polinomial formal yang sama.

### Kesalahan yang perlu kamu waspadai

| Jika jawabanmu berbentuk | Periksa kembali |
|---|---|
| $3x^2+4x^3=7x^5$ | Pangkat tidak dijumlahkan dalam operasi tambah. |
| $-(4x-7)=-4x-7$ | Distribusi $-1$ pada suku negatif. |
| $x^6-x^6=0$ derajat 6 | Derajat ditentukan setelah pembatalan. |
| $3a^2b$ disebut trinomial | Jumlah faktor atau peubah bukan jumlah suku. |
| $6x^2y$ dan $-3xy^2$ digabung | Sama derajat total tidak berarti eksponen per variabel sama. |
| $\frac{x^2}{x}=x$ tanpa syarat | Pembagi nol tidak tiba-tiba menjadi sah. |
| $x^2+y=x^2+4$ disebut efektif kuadratik | Kurangkan kedua ruas lalu klasifikasikan. |
| Polinomial nol disebut derajat 0 | Tidak ada suku tak nol; konvensi berbeda dari konstanta tak nol. |

Bab ini tidak meminta kecepatan mental. Kerjakan dengan tabel jika itu membantu. Rasa percaya diri muncul ketika kamu bisa memahami alasan tanda dan perubahan eksponen, bukan hanya meniru bentuk jawaban.

Kredit: R2 §§4.4–4.5, hlm. 214–227. Prosedur serta batas keunikan dan uji substitusi adalah pengembangan orisinal.

## 9. Latihan bertingkat
Kerjakan tanpa melihat pembahasan. Pada A–D, tulis langkah koefisien atau distribusi; hasil akhir saja bukan latihan bukti. Pada persamaan, sebutkan derajat tertulis dan efektif. Anggap semua peubah real, dengan domain pembatasan eksplisit sebagaimana dinyatakan.

### A. Mengenali bentuk, koefisien, jumlah suku dan derajat

1. Klasifikasikan $-13x$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
2. Klasifikasikan $17$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
3. Klasifikasikan $-9a^{5}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
4. Klasifikasikan $x^{9}-13$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
5. Klasifikasikan $3r^{6}+8r-4$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
6. Klasifikasikan $-x^{3}+8x^{4}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
7. Klasifikasikan $5xy^{3}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
8. Klasifikasikan $3a^{2}b^{3}-8ab^{5}+12$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
9. Klasifikasikan $-2u^{9}v^{3}w$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
10. Klasifikasikan $4x^{2}y^{4}+8x^{5}y-2z^{10}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
11. Klasifikasikan $\frac{7}{9}x^{3}-2y^{2}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
12. Klasifikasikan $-8c^{5}+0$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
13. Klasifikasikan $0$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
14. Klasifikasikan $u^{4}-u^{4}+3$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
15. Klasifikasikan $3^{4}x^{2}+2^{6}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
16. Klasifikasikan $2xy\cdot 6z^{2}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
17. Klasifikasikan $9abb^{3}c^{2}-7b$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
18. Klasifikasikan $6x^{2}y^{0}+3y$ setelah direduksi; tentukan derajat total dan semua koefisien numerik (anggap peubah berpangkat nol eksplisit tidak nol).
19. Klasifikasikan $8r^{5}s^{0}t^{2}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik (anggap peubah berpangkat nol eksplisit tidak nol).
20. Klasifikasikan $2q^{7}-3q^{7}+2q^{3}-q^{3}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.

### B. Persamaan menurut dua konvensi derajat

21. Klasifikasikan $4x-11=9$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
22. Klasifikasikan $z=7$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
23. Klasifikasikan $y=-3x+8$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
24. Klasifikasikan $4r^{2}-5=3r+9$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
25. Klasifikasikan $x^{3}-2x=6x^{2}+1$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
26. Klasifikasikan $3z^{4}-2=y^{2}$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
27. Klasifikasikan $r^{5}-4r=r^{2}+7$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
28. Klasifikasikan $y^{3}=x^{9}-7$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
29. Klasifikasikan $2x^{2}y^{3}=5$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
30. Klasifikasikan $6xy+4x-7=6xy-2y$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
31. Klasifikasikan $7x^{4}+6x=7x^{4}+3x$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
32. Klasifikasikan $r^{9}+4=r^{9}+4$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
33. Klasifikasikan $m^{3}+8=m^{3}+6$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
34. Klasifikasikan $3x^{2}+y^{2}=xy+10$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
35. Klasifikasikan $a^{2}b^{3}c^{2}d^{0}=-7abb^{2}b^{3}$ berdasarkan derajat kedua ruas dan bentuk nol efektif ($d\ne0$).
36. Klasifikasikan $x^{2}-u=u^{2}+x^{2}$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
37. Klasifikasikan $a^{8}=2a^{4}-5a^{9}$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
38. Klasifikasikan $4t=9t$ berdasarkan derajat kedua ruas dan bentuk nol efektif.

### C. Pengelompokan suku sejenis

39. Gabungkan suku sejenis dalam $r+8r$.
40. Gabungkan suku sejenis dalam $4u-13u$.
41. Gabungkan suku sejenis dalam $-6y+10y-7y$.
42. Gabungkan suku sejenis dalam $7h-3h+2h$.
43. Gabungkan suku sejenis dalam $-a+8a-a$.
44. Gabungkan suku sejenis dalam $9xy-2yx$.
45. Gabungkan suku sejenis dalam $-3x^{2}y+7yx^{2}-6xy^{2}$.
46. Gabungkan suku sejenis dalam $4a^{4}-7a^{3}+3a^{4}+2a^{3}$.
47. Gabungkan suku sejenis dalam $x^{2}-8x+4x^{2}+8x-2$.
48. Gabungkan suku sejenis dalam $2x^{3}-7x^{2}+3x-8-8x^{3}+2x^{2}-9x+4$.
49. Gabungkan suku sejenis dalam $9y-7x+12xy-8-y+6x+2-3xy$.
50. Gabungkan suku sejenis dalam $x^{5}-x^{5}+4x^{2}-4x^{2}$.
51. Gabungkan suku sejenis dalam $5x^{2}y^{0}+8x^{2}y-9x^{2}y+1$ (peubah berpangkat nol eksplisit tidak nol).
52. Gabungkan suku sejenis dalam $a^{0}+3a^{0}-9a^{0}$ (peubah berpangkat nol eksplisit tidak nol).
53. Gabungkan suku sejenis dalam $8x^{0}-3x^{0}+5x^{0}-2x^{0}$ (peubah berpangkat nol eksplisit tidak nol).
54. Gabungkan suku sejenis dalam $-7a^{2}b^{2}c+3ab^{2}c^{0}+4ab^{2}+5a^{2}b^{2}c$ (peubah berpangkat nol eksplisit tidak nol).
55. Gabungkan suku sejenis dalam $11d^{3}r+8d^{3}r-4d^{2}r-5d^{3}r+2d^{2}r+4-8$.
56. Gabungkan suku sejenis dalam $6A-4a+2a-9A$.
57. Gabungkan suku sejenis dalam $-2w^{3}+3w^{2}+8w-7w^{3}-4w^{2}$.
58. Gabungkan suku sejenis dalam $3x^{2}y^{3}+2y^{3}x^{2}-4x^{3}y^{2}$.
59. Gabungkan suku sejenis dalam $2^{5}ab^{3}+3^{3}ab^{3}-6a^{3}b$.
60. Gabungkan suku sejenis dalam $x^{3}+7x+5$.
61. Gabungkan suku sejenis dalam $8x^{4}-4x^{2}+6x-5+2x^{4}-6x+3$.
62. Gabungkan suku sejenis dalam $-8r^{5}+4r^{5}-9r^{4}+2r^{4}$.
63. Gabungkan suku sejenis dalam $-u^{4}+2v^{2}-u^{4}-7v^{2}$.
64. Gabungkan suku sejenis dalam $a+b-a-b$.

### D. Distribusi, tanda dan kurung bersarang

65. Buka kelompok seperlunya dan sederhanakan $7\left(x+2\right)+4x$.
66. Buka kelompok seperlunya dan sederhanakan $5\left(a-6\right)+9$.
67. Buka kelompok seperlunya dan sederhanakan $y-8\left(y+3\right)$.
68. Buka kelompok seperlunya dan sederhanakan $-9\left(3b-2\right)$.
69. Buka kelompok seperlunya dan sederhanakan $2a-9c+6\left(a-c\right)$.
70. Buka kelompok seperlunya dan sederhanakan $8x-2x+3\left(4x+5\right)-2\left(x-7\right)$.
71. Buka kelompok seperlunya dan sederhanakan $3z+7ab-9z+4\left(2-ab-z\right)$.
72. Buka kelompok seperlunya dan sederhanakan $\left(a-6\right)\cdot 7+3a+42$.
73. Buka kelompok seperlunya dan sederhanakan $-4\left(2a-3b+1\right)+7\left(2a-3b+1\right)$.
74. Buka kelompok seperlunya dan sederhanakan $3\left(4x^{2}+y\right)-8\left(4x^{2}+y\right)$.
75. Buka kelompok seperlunya dan sederhanakan $1\left(5x-13\right)+4x+1$.
76. Buka kelompok seperlunya dan sederhanakan $3y+8-2y$.
77. Buka kelompok seperlunya dan sederhanakan $1\left(7+3a^{2}-9a\right)+4a^{2}+2a$.
78. Buka kelompok seperlunya dan sederhanakan $1\left(2x-7b+8a^{2}b+1\right)+1\left(5b-9x+3a^{2}b\right)$.
79. Buka kelompok seperlunya dan sederhanakan $-\left(4x+3\right)$.
80. Buka kelompok seperlunya dan sederhanakan $-\left(2x-9y\right)$.
81. Buka kelompok seperlunya dan sederhanakan $4\left(3x+2x^{2}\right)-5\left(x^{2}-6x\right)$.
82. Buka kelompok seperlunya dan sederhanakan $x\left(x-9\right)+3\left(2x^{2}+5x-2\right)$.
83. Buka kelompok seperlunya dan sederhanakan $A\left(A+9\right)+3\left(2A^{2}+7a-2\right)$.
84. Buka kelompok seperlunya dan sederhanakan $b\left(3b^{3}-4b^{2}+2b-8\right)+4b^{3}-7b$.
85. Buka kelompok seperlunya dan sederhanakan $-5a+a\left(a-7\right)$.
86. Buka kelompok seperlunya dan sederhanakan $x-4x\left(x^{2}-3x+12\right)$.
87. Buka kelompok seperlunya dan sederhanakan $ab\left(2a-9\right)-3a^{2}b+7ab+1$.
88. Buka kelompok seperlunya dan sederhanakan $xy\left(4xy-2x+6y\right)-3x^{2}y^{2}+2x^{2}y-7xy^{2}$.
89. Buka kelompok seperlunya dan sederhanakan $4h\left(3h-2\left(h+9\right)\right)$.
90. Buka kelompok seperlunya dan sederhanakan $3k\left(2k+5\left(4-3k\right)\right)$.
91. Buka kelompok seperlunya dan sederhanakan $7a\left(3a-2ab+5\left(2a-4-ab\right)\right)$.
92. Buka kelompok seperlunya dan sederhanakan $4\left(m+3n\left(2n-5\left(n-2\right)\right)+n^{2}\right)-2n^{2}+5m$.
93. Buka kelompok seperlunya dan sederhanakan $3\left(5\left(r-4s\right)-2r+7s\right)-6s$.
94. Buka kelompok seperlunya dan sederhanakan $2\left(5\left(b-4a+3c\left(c+2\right)\right)-c^{2}+2a+3b\right)-4b$.
95. Buka kelompok seperlunya dan sederhanakan $7\left(3\left(5x-2\right)+4x\right)-9x-2$.
96. Buka kelompok seperlunya dan sederhanakan $4xy^{2}\left(2xy-3y\right)-7x^{2}y^{3}+6xy^{3}-2y^{3}$.
97. Buka kelompok seperlunya dan sederhanakan $4a^{3}b^{4}\left(a^{2}b^{5}+3ab-6\right)-3a\left(a^{2}b^{4}-2a^{4}b^{9}+a^{3}b^{5}\right)$.
98. Buka kelompok seperlunya dan sederhanakan $-6xy^{2}\left(5xy-4\left(7-xy^{2}\right)+2\left(-xy+3\right)-1\right)$.
99. Buka kelompok seperlunya dan sederhanakan $2\left(2+5\left(1+a\right)\right)-4a$.
100. Buka kelompok seperlunya dan sederhanakan $x\left(x-2\right)+5x\left(3x+7\right)$.

### E. Konsep, domain, model dan review dari bab sebelumnya

101. Apakah $\frac{9}{x-2}$ polinomial dalam $x$? Apa domainnya?
102. Apakah $6t^{-4}+2$ polinomial?
103. Apakah $\frac{\sqrt{7}}{3}x^3-11$ polinomial?
104. Apakah $x^{2/3}+7$ polinomial dalam $x$?
105. Apakah seluruh ekspresi aljabar merupakan polinomial? Berikan alasan.
106. Apakah semua polinomial adalah ekspresi aljabar?
107. Jelaskan cara menemukan derajat $-8p^3q^2r^7$.
108. Benarkah $5x^2+3x^3=8x^5$?
109. Apakah dua suku berderajat enam selalu sejenis?
110. Dari $1M=M$, apa hasil $+(a-7)$ dan $-(a-7)$?
111. Kapan $tx^3+4x^2-2$ berderajat 3 dalam $x$ dengan $t$ parameter?
112. Apakah menguji $x=0,1,2$ cukup untuk membuktikan identitas dua polinomial tak dibatasi derajatnya?
113. Jelaskan hubungan biaya dari $C=13+7p$, kemudian nyatakan untuk tiga barang dalam bahasa biasa.
114. Terjemahkan 'lima kali suatu bilangan dikurangi dua sama dengan sembilan' ke persamaan.
115. Review pangkat: sederhanakan $(r^3s^4t^2)^3$.
116. Review substitusi: $w=(x-u)/v$ jika $x=71,u=39,v=8$.
117. Review faktor: tentukan faktor monomial persekutuan terbesar dari $18x^5+24x^3-30x^2$.
118. Review hubungan: nyatakan $y=7x-4$ dengan kata-kata.
119. Review: sederhanakan $\left(\frac{a^{12}b^9c^3}{a^4b^5}\right)^2$ untuk $a,b\ne0$.
120. Review: hitung $\frac{-4(5-11)-3(-2)+7}{2^2}$.
121. Review: tulis tanpa garis pecahan $\frac{36x^3y^2z^7}{12x^5y^6}$, $x,y\ne0$.
122. Review: berapa banyak kelompok $(8a-3)$ dalam $-7x(8a-3)$ secara aljabar?
123. Review: sederhanakan $4(7m-2n^2)-3(5m+6n^2)$.
124. Untuk $x\ne0$, sederhanakan $\frac{4x^3-8x}{x}$. Apakah hasilnya boleh digunakan pada $x=0$ sebagai nilai ekspresi asal?
125. Buat sendiri dua polinomial kubik yang jumlahnya linear. Jelaskan.
126. Dua polinomial tak nol mempunyai derajat 4 dan 6. Apakah jumlahnya mungkin berderajat 3?
127. Pada model luas, tiga persegi sisi $x$ dan empat persegi panjang sisi $x,y$ ditambah dua persegi sisi $x$. Susun luas total.

## 10. Pembahasan latihan
Bandingkan metode, bukan hanya hasil. Kelompok sama berarti seluruh eksponen sama; bila ada faktor luar, distribusikan terlebih dahulu. Jawaban klasifikasi mengikuti definisi polinomial tereduksi dan membedakan dua bentuk persamaan.

### A. Mengenali bentuk, koefisien, jumlah suku dan derajat

1. $-13x$: monomial, derajat 1 (linear), koefisien $-13$.
2. $17$: monomial, derajat 0 (konstan), koefisien $17$.
3. $-9a^{5}$: monomial, derajat 5, koefisien $-9$.
4. $x^{9}-13$: binomial, derajat 9, koefisien $1, -13$.
5. $3r^{6}+8r-4$: trinomial, derajat 6, koefisien $3, 8, -4$.
6. $8x^{4}-x^{3}$: binomial, derajat 4, koefisien $8, -1$.
7. $5xy^{3}$: monomial, derajat 4, koefisien $5$.
8. $-8ab^{5}+3a^{2}b^{3}+12$: trinomial, derajat 6, koefisien $-8, 3, 12$.
9. $-2u^{9}v^{3}w$: monomial, derajat 13, koefisien $-2$.
10. $-2z^{10}+8x^{5}y+4x^{2}y^{4}$: trinomial, derajat 10, koefisien $-2, 8, 4$.
11. $\frac{7}{9}x^{3}-2y^{2}$: binomial, derajat 3 (kubik), koefisien $\frac{7}{9}, -2$.
12. $-8c^{5}$: monomial, derajat 5, koefisien $-8$.
13. $0$: polinomial nol, derajat tidak terdefinisi, koefisien tidak ada.
14. $3$: monomial, derajat 0 (konstan), koefisien $3$.
15. $81x^{2}+64$: binomial, derajat 2 (kuadratik), koefisien $81, 64$.
16. $12xyz^{2}$: monomial, derajat 4, koefisien $12$.
17. $9ab^{4}c^{2}-7b$: binomial, derajat 7, koefisien $9, -7$.
18. $6x^{2}+3y$: binomial, derajat 2 (kuadratik), koefisien $6, 3$. Pertahankan pembatasan pangkat nol eksplisit.
19. $8r^{5}t^{2}$: monomial, derajat 7, koefisien $8$. Pertahankan pembatasan pangkat nol eksplisit.
20. $-q^{7}+q^{3}$: binomial, derajat 7, koefisien $-1, 1$.

### B. Persamaan menurut dua konvensi derajat

21. Tertulis: 1 (linear). Bentuk nol: $4x-20=0$, derajat 1 (linear).
22. Tertulis: 1 (linear). Bentuk nol: $z-7=0$, derajat 1 (linear).
23. Tertulis: 1 (linear). Bentuk nol: $3x+y-8=0$, derajat 1 (linear).
24. Tertulis: 2 (kuadratik). Bentuk nol: $4r^{2}-3r-14=0$, derajat 2 (kuadratik).
25. Tertulis: 3 (kubik). Bentuk nol: $x^{3}-6x^{2}-2x-1=0$, derajat 3 (kubik).
26. Tertulis: 4. Bentuk nol: $3z^{4}-y^{2}-2=0$, derajat 4.
27. Tertulis: 5. Bentuk nol: $r^{5}-r^{2}-4r-7=0$, derajat 5.
28. Tertulis: 9. Bentuk nol: $-x^{9}+y^{3}+7=0$, derajat 9.
29. Tertulis: 5. Bentuk nol: $2x^{2}y^{3}-5=0$, derajat 5.
30. Tertulis: 2 (kuadratik). Bentuk nol: $4x+2y-7=0$, derajat 1 (linear).
31. Tertulis: 4. Bentuk nol: $3x=0$, derajat 1 (linear).
32. Tertulis: 9. Bentuk nol: $0=0$, derajat tidak terdefinisi. Identitas.
33. Tertulis: 3 (kubik). Bentuk nol: $2=0$, derajat 0 (konstan). Kontradiksi.
34. Tertulis: 2 (kuadratik). Bentuk nol: $3x^{2}-xy+y^{2}-10=0$, derajat 2 (kuadratik).
35. Tertulis: 7. Bentuk nol: $a^{2}b^{3}c^{2}+7ab^{6}=0$, derajat 7.
36. Tertulis: 2 (kuadratik). Bentuk nol: $-u^{2}-u=0$, derajat 2 (kuadratik).
37. Tertulis: 9. Bentuk nol: $5a^{9}+a^{8}-2a^{4}=0$, derajat 9.
38. Tertulis: 1 (linear). Bentuk nol: $-5t=0$, derajat 1 (linear).

### C. Pengelompokan suku sejenis

39. Kelompok dan jumlah koefisien: $r: 1+8=9$. Hasil $9r$.
40. Kelompok dan jumlah koefisien: $u: 4-13=-9$. Hasil $-9u$.
41. Kelompok dan jumlah koefisien: $y: -6+10-7=-3$. Hasil $-3y$.
42. Kelompok dan jumlah koefisien: $h: 7-3+2=6$. Hasil $6h$.
43. Kelompok dan jumlah koefisien: $a: -1+8-1=6$. Hasil $6a$.
44. Kelompok dan jumlah koefisien: $xy: 9-2=7$. Hasil $7xy$.
45. Kelompok dan jumlah koefisien: $x^{2}y: -3+7=4;\quad xy^{2}: -6=-6$. Hasil $4x^{2}y-6xy^{2}$.
46. Kelompok dan jumlah koefisien: $a^{4}: 4+3=7;\quad a^{3}: -7+2=-5$. Hasil $7a^{4}-5a^{3}$.
47. Kelompok dan jumlah koefisien: $x^{2}: 1+4=5;\quad x: -8+8=0;\quad 1: -2=-2$. Hasil $5x^{2}-2$.
48. Kelompok dan jumlah koefisien: $x^{3}: 2-8=-6;\quad x^{2}: -7+2=-5;\quad x: 3-9=-6;\quad 1: -8+4=-4$. Hasil $-6x^{3}-5x^{2}-6x-4$.
49. Kelompok dan jumlah koefisien: $xy: 12-3=9;\quad x: -7+6=-1;\quad y: 9-1=8;\quad 1: -8+2=-6$. Hasil $9xy-x+8y-6$.
50. Kelompok dan jumlah koefisien: $x^{5}: 1-1=0;\quad x^{2}: 4-4=0$. Hasil $0$. Semua koefisien batal.
51. Kelompok dan jumlah koefisien: $x^{2}y: 8-9=-1;\quad x^{2}: 5=5;\quad 1: 1=1$. Hasil $-x^{2}y+5x^{2}+1$ pada domain asal.
52. Kelompok dan jumlah koefisien: $1: 1+3-9=-5$. Hasil $-5$ pada domain asal.
53. Kelompok dan jumlah koefisien: $1: 8-3+5-2=8$. Hasil $8$ pada domain asal.
54. Kelompok dan jumlah koefisien: $a^{2}b^{2}c: -7+5=-2;\quad ab^{2}: 3+4=7$. Hasil $-2a^{2}b^{2}c+7ab^{2}$ pada domain asal.
55. Kelompok dan jumlah koefisien: $d^{3}r: 11+8-5=14;\quad d^{2}r: -4+2=-2;\quad 1: 4-8=-4$. Hasil $14d^{3}r-2d^{2}r-4$.
56. Kelompok dan jumlah koefisien: $A: 6-9=-3;\quad a: -4+2=-2$. Hasil $-3A-2a$.
57. Kelompok dan jumlah koefisien: $w^{3}: -2-7=-9;\quad w^{2}: 3-4=-1;\quad w: 8=8$. Hasil $-9w^{3}-w^{2}+8w$.
58. Kelompok dan jumlah koefisien: $x^{3}y^{2}: -4=-4;\quad x^{2}y^{3}: 3+2=5$. Hasil $-4x^{3}y^{2}+5x^{2}y^{3}$.
59. Kelompok dan jumlah koefisien: $a^{3}b: -6=-6;\quad ab^{3}: 32+27=59$. Hasil $-6a^{3}b+59ab^{3}$.
60. Kelompok dan jumlah koefisien: $x^{3}: 1=1;\quad x: 7=7;\quad 1: 5=5$. Hasil $x^{3}+7x+5$.
61. Kelompok dan jumlah koefisien: $x^{4}: 8+2=10;\quad x^{2}: -4=-4;\quad x: 6-6=0;\quad 1: -5+3=-2$. Hasil $10x^{4}-4x^{2}-2$.
62. Kelompok dan jumlah koefisien: $r^{5}: -8+4=-4;\quad r^{4}: -9+2=-7$. Hasil $-4r^{5}-7r^{4}$.
63. Kelompok dan jumlah koefisien: $u^{4}: -1-1=-2;\quad v^{2}: 2-7=-5$. Hasil $-2u^{4}-5v^{2}$.
64. Kelompok dan jumlah koefisien: $a: 1-1=0;\quad b: 1-1=0$. Hasil $0$. Semua koefisien batal.

### D. Distribusi, tanda dan kurung bersarang

65. Sesudah distribusi, kelompok dan jumlah koefisien: $x: 7+4=11;\quad 1: 14=14$. Hasil $11x+14$.
66. Sesudah distribusi, kelompok dan jumlah koefisien: $a: 5=5;\quad 1: -30+9=-21$. Hasil $5a-21$.
67. Sesudah distribusi, kelompok dan jumlah koefisien: $y: 1-8=-7;\quad 1: -24=-24$. Hasil $-7y-24$.
68. Sesudah distribusi, kelompok dan jumlah koefisien: $b: -27=-27;\quad 1: 18=18$. Hasil $-27b+18$.
69. Sesudah distribusi, kelompok dan jumlah koefisien: $a: 2+6=8;\quad c: -9-6=-15$. Hasil $8a-15c$.
70. Sesudah distribusi, kelompok dan jumlah koefisien: $x: 8-2+12-2=16;\quad 1: 15+14=29$. Hasil $16x+29$.
71. Sesudah distribusi, kelompok dan jumlah koefisien: $ab: 7-4=3;\quad z: 3-9-4=-10;\quad 1: 8=8$. Hasil $3ab-10z+8$.
72. Sesudah distribusi, kelompok dan jumlah koefisien: $a: 7+3=10;\quad 1: -42+42=0$. Hasil $10a$.
73. Sesudah distribusi, kelompok dan jumlah koefisien: $a: -8+14=6;\quad b: 12-21=-9;\quad 1: -4+7=3$. Hasil $6a-9b+3$.
74. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}: 12-32=-20;\quad y: 3-8=-5$. Hasil $-20x^{2}-5y$.
75. Sesudah distribusi, kelompok dan jumlah koefisien: $x: 5+4=9;\quad 1: -13+1=-12$. Hasil $9x-12$.
76. Sesudah distribusi, kelompok dan jumlah koefisien: $y: 3-2=1;\quad 1: 8=8$. Hasil $y+8$.
77. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}: 3+4=7;\quad a: -9+2=-7;\quad 1: 7=7$. Hasil $7a^{2}-7a+7$.
78. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}b: 8+3=11;\quad b: -7+5=-2;\quad x: 2-9=-7;\quad 1: 1=1$. Hasil $11a^{2}b-2b-7x+1$.
79. Sesudah distribusi, kelompok dan jumlah koefisien: $x: -4=-4;\quad 1: -3=-3$. Hasil $-4x-3$.
80. Sesudah distribusi, kelompok dan jumlah koefisien: $x: -2=-2;\quad y: 9=9$. Hasil $-2x+9y$.
81. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}: 8-5=3;\quad x: 12+30=42$. Hasil $3x^{2}+42x$.
82. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}: 1+6=7;\quad x: -9+15=6;\quad 1: -6=-6$. Hasil $7x^{2}+6x-6$.
83. Sesudah distribusi, kelompok dan jumlah koefisien: $A^{2}: 1+6=7;\quad A: 9=9;\quad a: 21=21;\quad 1: -6=-6$. Hasil $7A^{2}+9A+21a-6$.
84. Sesudah distribusi, kelompok dan jumlah koefisien: $b^{4}: 3=3;\quad b^{3}: -4+4=0;\quad b^{2}: 2=2;\quad b: -8-7=-15$. Hasil $3b^{4}+2b^{2}-15b$.
85. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}: 1=1;\quad a: -5-7=-12$. Hasil $a^{2}-12a$.
86. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{3}: -4=-4;\quad x^{2}: 12=12;\quad x: 1-48=-47$. Hasil $-4x^{3}+12x^{2}-47x$.
87. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}b: 2-3=-1;\quad ab: -9+7=-2;\quad 1: 1=1$. Hasil $-a^{2}b-2ab+1$.
88. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}y^{2}: 4-3=1;\quad x^{2}y: -2+2=0;\quad xy^{2}: 6-7=-1$. Hasil $x^{2}y^{2}-xy^{2}$.
89. Sesudah distribusi, kelompok dan jumlah koefisien: $h^{2}: 12-8=4;\quad h: -72=-72$. Hasil $4h^{2}-72h$.
90. Sesudah distribusi, kelompok dan jumlah koefisien: $k^{2}: 6-45=-39;\quad k: 60=60$. Hasil $-39k^{2}+60k$.
91. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}b: -14-35=-49;\quad a^{2}: 21+70=91;\quad a: -140=-140$. Hasil $-49a^{2}b+91a^{2}-140a$.
92. Sesudah distribusi, kelompok dan jumlah koefisien: $n^{2}: 24-60+4-2=-34;\quad m: 4+5=9;\quad n: 120=120$. Hasil $-34n^{2}+9m+120n$.
93. Sesudah distribusi, kelompok dan jumlah koefisien: $r: 15-6=9;\quad s: -60+21-6=-45$. Hasil $9r-45s$.
94. Sesudah distribusi, kelompok dan jumlah koefisien: $c^{2}: 30-2=28;\quad a: -40+4=-36;\quad b: 10+6-4=12;\quad c: 60=60$. Hasil $28c^{2}-36a+12b+60c$.
95. Sesudah distribusi, kelompok dan jumlah koefisien: $x: 105+28-9=124;\quad 1: -42-2=-44$. Hasil $124x-44$.
96. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}y^{3}: 8-7=1;\quad xy^{3}: -12+6=-6;\quad y^{3}: -2=-2$. Hasil $x^{2}y^{3}-6xy^{3}-2y^{3}$.
97. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{5}b^{9}: 4+6=10;\quad a^{4}b^{5}: 12-3=9;\quad a^{3}b^{4}: -24-3=-27$. Hasil $10a^{5}b^{9}+9a^{4}b^{5}-27a^{3}b^{4}$.
98. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}y^{4}: -24=-24;\quad x^{2}y^{3}: -30+12=-18;\quad xy^{2}: 168-36+6=138$. Hasil $-24x^{2}y^{4}-18x^{2}y^{3}+138xy^{2}$.
99. Sesudah distribusi, kelompok dan jumlah koefisien: $a: 10-4=6;\quad 1: 4+10=14$. Hasil $6a+14$.
100. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}: 1+15=16;\quad x: -2+35=33$. Hasil $16x^{2}+33x$.

### E. Konsep, domain, model dan review dari bab sebelumnya

101. Tidak berbentuk polinomial: pembagi adalah peubah/ekspresi peubah. $x\ne2$.
102. Tidak; pangkat -4 bukan integer tak negatif, $t\ne0$.
103. Ya; koefisien real konstan, binomial kubik.
104. Bukan, eksponen pecahan; tidak memenuhi bentuk monomial integer.
105. Tidak. $1/(x+5)$ adalah ekspresi aljabar rasional dengan domain terbatas, bukan bentuk polinomial.
106. Ya, definisinya menggunakan jumlah dan hasil kali aljabar dari konstanta dan pangkat peubah.
107. Jumlah eksponen peubah = 3+2+7=12; koefisien tidak ikut.
108. Tidak; pada $x=2$ kiri 20+24=44 sedangkan kanan 256. Bagian variabel berbeda.
109. Tidak: $x^5y$ dan $x^4y^2$ berbeda bagian variabel.
110. $a-7$ dan $-a+7$; tanda plus adalah faktor 1, tanda minus adalah faktor -1.
111. Jika $t\ne0$; jika $t=0$, derajat 2. Jika keduanya peubah, derajat total 4.
112. Tidak: $x(x-1)(x-2)$ berimpit dengan nol pada ketiganya tetapi bukan polinomial nol.
113. Biaya adalah 13 satuan tetap ditambah tujuh kali jumlah barang $p$ menurut model. Bila $p=3$, biaya 34.
114. Dengan $r$ bilangan, $5r-2=9$.
115. Tiap eksponen dikalikan tiga: $r^9s^{12}t^6$.
116. $w=(71-39)/8=4$.
117. FPB 18,24,30 = 6; pangkat terkecil 2, jadi $6x^2$.
118. Nilai $y$ ialah tujuh kali $x$ dikurangi empat.
119. Selisih eksponen 8 dan 4, kemudian kalikan dua, $a^{16}b^8c^6$ pada syarat asal.
120. Pembilang $24+6+7=37$, penyebut 4, hasil $37/4$.
121. $3x^{-2}y^{-4}z^7$, syarat asal tetap.
122. Koefisien relatif terhadap kelompok itu $-7x$; bukan koefisien numerik tetap, dan bukan hitungan fisik bila negatif.
123. $28m-8n^2-15m-18n^2=13m-26n^2$.
124. $4x^2-8$ pada $x\ne0$; tidak, asal tak terdefinisi di nol.
125. Contoh $P=x^3+2x$ dan $Q=-x^3+3$; jumlah $2x+3$ linear karena suku kubik batal.
126. Tidak. Suku derajat 6 hanya ada di polinomial kedua sehingga tidak dapat dibatalkan.
127. $3x^2+4xy+2x^2=5x^2+4xy$, binomial derajat total 2.

## 11. Evaluasi penguasaan tanpa kunci

Kerjakan satu kali tanpa catatan, kemudian periksa prosedur dan bagian mana yang belum jelas. Belum ada kunci pada evaluasi ini. Target bukan kecepatan, melainkan keakuratan dan kemampuan menjelaskan. Beri skor 2 per soal: satu untuk hasil dan satu untuk alasan atau langkah, total 40. Ambang lanjut 34/40 dengan semua soal domain, tanda, dan klasifikasi persamaan benar; jika belum, ulangi latihan kelompok yang relevan.

1. Nyatakan definisi monomial dan polinomial real, beserta dua contoh dan dua noncontoh.
2. Klasifikasikan $-\frac{15}{7}u^4v^3$ dan sebut koefisien serta derajat tiap peubah.
3. Klasifikasikan $6-9x^{14}+5x^9$ menurut jumlah suku serta derajat; tulis bentuk terurut.
4. Klasifikasikan $5x^4-5x^4+2y^2-y^2$; jelaskan peran pembatalan.
5. Apa derajat $10a^5b^4c$ jika semua huruf peubah? Bagaimana jika $b,c$ parameter tetap tidak nol dan hanya $a$ peubah?
6. Bedakan $7^6x$ dan $7x^6$ dari sudut koefisien dan derajat.
7. Bisakah $3/(x^2-4)$ diperlakukan sebagai polinomial tanpa syarat? Berikan domain.
8. $u\ne0$: sederhanakan $8v^3u^0-2v^3+u$. Apakah syarat berubah?
9. Tentukan derajat tertulis dan efektif $x^7+4y^2-8=x^7+3y^2$.
10. Tentukan derajat tertulis dan efektif $5m^6+2=5m^6+9$. Apa himpunan solusi?
11. Sederhanakan $-8x^3+5x^2+7x^3-6x^2+3x-7+4$.
12. Sederhanakan $7ab^2-3a^2b+2b^2a-5ba^2$.
13. Sederhanakan $-(4p^2-3p+7)+(8p^2-9p-6)$.
14. Sederhanakan $3[6r-2(4r-7)]+5(2r-4)$.
15. Sederhanakan $2uv(3u-4v+5)-5u^2v+9uv^2$.
16. Sederhanakan $4A^2-3a^2+2a^2-7A^2$; jelaskan asumsi tentang huruf besar dan kecil.
17. Buat dua polinomial yang mempunyai derajat sama tetapi jumlahnya nol. Buat pasangan kedua yang derajatnya sama namun jumlahnya tidak nol dan turun derajat.
18. Buktikan aturan $cM-dM=(c-d)M$ menggunakan distribusi dan invers aditif.
19. Sebut satu kontracontoh terhadap klaim bahwa seluruh polinomial derajat 3 mempunyai grafik sama. Jelaskan beda sifat ekspresi dan persamaan.
20. Sebuah rak membutuhkan $x$ meter panjang logam untuk satu batang panjang dan $y$ meter untuk satu batang pendek. Batch awal menggunakan 8 batang panjang dan 5 pendek; batch kedua 3 panjang, 9 pendek. Dua batang pendek dari batch kedua dilepas. Nyatakan total panjang, normalisasi polinomial, sebut domain model dan identifikasi derajat.

**Gerbang penguasaan:** kamu harus dapat membedakan suku/faktor dan jumlah suku/derajat, mempertahankan syarat asal, memeriksa tanda ketika membuka kurung, dan membuat alasan yang berlaku untuk setiap real. Jika tidak berhasil, ulangi §3–§7. Selanjutnya [peta Basic Math](README.md) menunjuk ke Bab 3.1 B, perkalian polinomial, dengan distribusi untuk dua jumlah.

**Audit installment** — R2 §4.4 hlm. 214–221 (sebelum §4.5): klasifikasi ekspresi, koefisien dan derajat satu/beberapa variabel, konstanta/zero, eksponen implisit/eksplisit, istilah linear/kuadratik/kubik, persamaan satu dan beberapa variabel, klasifikasi menurut ruas serta bentuk nol, bentuk berpenyebut dan hubungan himpunan polinomial/ekspresi aljabar, review notasi, pangkat majemuk, substitusi, faktor persekutuan dan hubungan persamaan. R2 §4.5 hlm. 221–227 (sebelum §4.6): besaran sejenis, distribusi, pengelompokan koefisien bertanda, bentuk berurutan dan tidak, pangkat nol, variabel kapital, distribusi konstanta/monomial dan faktor kanan/kiri, kurung bertingkat, kelompok identik, perkalian dengan satu, faktor negatif, review hukum pangkat, evaluasi numerik bertanda, indeks negatif tanpa penyebut, koefisien terhadap kelompok, dan klasifikasi/penggabungan.

Seluruh tipe dicakup dengan perluasan orisinal. Naskah berisi 127 latihan dengan pembahasan terpisah serta 20 soal evaluasi; 138 pemeriksaan simbolik menggunakan dua implementasi (pengumpul koefisien rasional dan SymPy) ditambah pemeriksaan aritmetis dan konsep manual.

Bab 4.2–4.3 R2 belum ditutup sampai baca ulang penuh. Perkalian umum dan identitas R2 §§4.6–4.8 menyusul.

**Kredit:** R2 Ellis–Burzynski, edisi di atas, hlm. 214–227; H10, H18, H19, H21 dan H24 untuk sejarah terminologi. Lihat [register referensi lengkap](../../REFERENCES.md) dan [peta bukti cakupan](COVERAGE.md). Contoh, derivasi tambahan, pengorganisasian, dan latihan ditulis orisinal.
