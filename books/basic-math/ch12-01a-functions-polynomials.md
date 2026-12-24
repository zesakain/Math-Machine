# Bab 12.1 A — Fungsi, polinomial sebagai fungsi dan grafik

**Sumber:** R1 Bab 13 §§1–3 hlm. 313–333, hingga awal §4. Bab ini membahas fungsi bernilai real, operasi pada fungsi, simetri, polinomial dan akarnya, pembagian polinomial serta grafik. Bab 12.1 B akan melanjutkan ke eksponensial dan logaritma.

## 1. Fungsi: input, domain, hasil

Bayangkan mesin yang menerima satu bilangan, mengalikannya dengan dirinya sendiri, lalu memberikan hasilnya. Jika masukannya 3, keluarannya 9. Jika masukannya −3, keluarannya juga 9. Yang penting: satu masukan tidak boleh memiliki dua keluaran berbeda menurut aturan itu.

| Istilah | Etimologi | Arti |
|---|---|---|
| Fungsi | Latin *functio*, pelaksanaan (dari *fungi*, melakukan). | Aturan yang memberikan tepat satu keluaran untuk setiap masukan yang diizinkan. |
| Domain | Latin *dominium*, wilayah atau kepemilikan. | Himpunan masukan yang diizinkan. |
| Kodomain | Wilayah tujuan yang dinyatakan. | Himpunan yang memuat semua keluaran; tidak semuanya harus tercapai. |
| Jangkauan/citra (*range/image*) | Inggris *range*, jangkauan. | Himpunan keluaran yang benar-benar tercapai. |
| Per titik (*pointwise*) | Inggris *point* + *wise*, per titik. | Operasi yang dilakukan pada nilai masing-masing masukan. |
| Polinomial | Yunani *poly*, banyak, dan unsur *nomial* terkait nama atau suku. | Jumlah berhingga suku berpangkat bulat nonnegatif dengan koefisien. |
| Derajat | Latin *gradus*, langkah. | Pangkat terbesar dengan koefisien tidak nol pada polinomial bukan nol. |
| Akar fungsi | Kiasan akar atau sumber. | Masukan yang membuat nilai fungsi nol; bukan operasi akar kuadrat. |
| Koefisien utama (*leading coefficient*) | Koefisien suku berderajat tertinggi. | Koefisien yang tidak nol di depan pangkat tertinggi. |
| Sisa (*remainder*) | Latin *remanere*, tertinggal. | Bagian yang tersisa dalam pembagian. |
| Fungsi lantai (*floor*) | Inggris *floor*, lantai. | Bilangan bulat terbesar yang tidak melebihi masukan. |

R1 memakai istilah *function* terutama untuk fungsi bernilai bilangan, dan *mapping* untuk pemetaan yang lebih umum di Bab 14. Dalam pengertian modern fungsi boleh memetakan himpunan apa pun, tetapi di sini kita memakai bilangan real kecuali dinyatakan lain.

$$
f:D\to\mathbb R,\qquad x\mapsto f(x),\qquad D\subseteq\mathbb R
$$

Huruf \(f\) melambangkan keseluruhan aturan. Tulisan \(f(x)\) hanya melambangkan nilai aturan tersebut pada masukan \(x\).

**Contoh fungsi kuadrat.** Tetapkan \(f(x)=x^2\) untuk semua real. Maka

$$
f(-3)=(-3)^2=9,\qquad f(3)=3^2=9.
$$

Domainnya seluruh real dan jangkauannya \([0,\infty)\). Tidak dilarang dua masukan berbeda mempunyai keluaran yang sama. Satu masukan harus mempunyai tepat satu keluaran.

**Contoh lain:**

- Fungsi \(g(x)=x+2\) mempunyai domain dan jangkauan \(\mathbb R\).
- Fungsi konstan \(h(x)=7\) mempunyai jangkauan \(\{7\}\).
- Fungsi \(\sqrt{x}\) hanya mempunyai nilai real jika \(x\ge0\); nilainya adalah akar utama nonnegatif.
- Fungsi \(\sqrt[3]{x}\) berlaku pada seluruh real; \(\sqrt[3]\{-8\}=-2\).
- Fungsi akar pangkat empat mempunyai domain \([0,\infty)\); \(\sqrt[4]\{81\}=3\).

**Menentukan domain dari penyebut dan akar.** Fungsi \(1/x\) tidak terdefinisi ketika \(x=0\).

$$
f\left(\frac23\right)=\frac32,\qquad f\left(-\frac25\right)=-\frac52.
$$

Jika \(f(x)=1/(x^2-3)\), penyebut nol pada \(x=\pm\sqrt3\), sehingga keduanya harus dikeluarkan. Contoh nilai yang sah: \(f(2)=1\).

Untuk fungsi yang memadukan akar dan penyebut,

$$
f(x)=\frac{\sqrt{x+2}}{x-1},
$$

syarat akar adalah \(x+2\ge0\). Syarat penyebut adalah \(x\ne1\). Keduanya harus dipenuhi, jadi domain \(x\ge-2\) dengan pengecualian \(x=1\).

**Fungsi tidak harus berupa rumus yang mulus.** Misalkan

$$
d(x)=\begin{cases}
0,&x\in\mathbb Q,\\
1,&x\notin\mathbb Q.
\end{cases}
$$

Setiap bilangan real merupakan rasional atau irasional, tidak sekaligus keduanya. Oleh karena itu setiap masukan memperoleh tepat satu nilai. Misalnya \(d(3/5)=0\), \(d(-2)=0\), dan \(d(\sqrt2)=1\). Kita tidak memerlukan algoritme desimal berhingga untuk menentukan setiap masukan agar definisi matematika ini sah.

Data pengamatan juga dapat menentukan fungsi. Berikut tabel hipotetis:

| Tahun relatif \(t\) | Jumlah benda tercatat \(P(t)\) |
|---:|---:|
| 0 | 120 |
| 1 | 132 |
| 3 | 156 |
| 5 | 190 |

Domain data adalah \(\{0,1,3,5\}\). Nilai pada \(t=2\) tidak diberikan. Kita tidak otomatis menganggap ada interpolasi atau model kontinu.

R1 hlm. 316 memakai contoh data penduduk historis dan tarif kereta bawah tanah untuk menunjukkan ketergantungan pada tahun. Di sini kita gunakan data hipotetis agar tidak menganggap statistik lama sebagai keadaan kini. Tarif diskret \(H(0)=2,H(1)=2,H(2)=3\) juga sah jika satuan dan domain tahunnya jelas.

Dua fungsi sama jika domain dan kodomain yang disepakati sama dan setiap masukan memberi nilai yang sama. Sebagai contoh,

$$
\frac{x^2}{x}=x\qquad(x\ne0).
$$

Namun fungsi pertama tidak mempunyai nilai di nol, sedangkan \(x\mapsto x\) berlaku untuk seluruh real. Kedua fungsi alami itu **tidak sama**. Jika keduanya dibatasi pada \(x\ne0\), barulah sama.

## 2. Operasi fungsi dan paritas

Jika \(f,g:D\to\mathbb R\), kita dapat menjumlahkan atau mengalikan nilainya pada setiap titik.

$$
(f+g)(x)=f(x)+g(x)
$$

$$
(fg)(x)=f(x)g(x),\qquad (-f)(x)=-f(x).
$$

Jika domainnya berbeda, gunakan irisan domain kedua fungsi. Untuk hasil bagi \(f/g\), keluarkan juga masukan yang membuat \(g(x)=0\).

Misalkan \(f(x)=x^2\) dan \(g(x)=\sin x\). Maka

$$
(f+g)(\pi)=\pi^2,\qquad (fg)(\pi)=0.
$$

Perkalian fungsi bukan komposisi fungsi. Pada komposisi, keluaran fungsi kedua menjadi masukan fungsi pertama:

$$
(f\circ g)(\pi)=f(\sin\pi)=0,\qquad
(g\circ f)(\pi)=\sin(\pi^2).
$$

Nilai yang kedua pada umumnya tidak nol. Bab 12.2 akan memperdalam komposisi. Bedakan juga \((-f)(x)=-x^2\) dari \(f(-x)=x^2\).

Pada domain bersama, fungsi nol mempunyai nilai 0 di setiap titik dan fungsi satu mempunyai nilai 1 di setiap titik. Sifat tertutup, komutatif, asosiatif, lawan penjumlahan, dan distributif berasal dari hukum bilangan real yang diterapkan di tiap titik.

**Bukti distributif.** Pilih sembarang \(x\) pada domain bersama.

$$
((f+g)h)(x)=(f(x)+g(x))h(x)
$$

$$
=f(x)h(x)+g(x)h(x)=(fh+gh)(x).
$$

Karena benar di setiap \(x\), diperoleh \((f+g)h=fh+gh\). Pada pembuktian R1 hlm. 316 terdapat cetakan \((fh+fg)(x)\) di baris akhir; pemeriksaan visual dan distribusi menunjukkan bahwa bentuk yang benar adalah \(fh+gh\).

**Fungsi genap dan ganjil.** Syarat awalnya domain simetris terhadap nol: jika \(x\in D\), maka \(-x\in D\).

- Fungsi genap memenuhi \(f(-x)=f(x)\). Grafiknya simetris terhadap sumbu \(y\).
- Fungsi ganjil memenuhi \(f(-x)=-f(x)\). Grafiknya simetris terhadap titik asal.

Contoh genap ialah \(x^2\) dan \(\lvert x\rvert\). Contoh ganjil ialah \(x^3\) dan \(1/x\) pada domain real bukan nol. Fungsi yang didefinisikan sebagai \(1/x\) untuk \(x\ne0\) dan diberi nilai nol tepat di \(x=0\) juga ganjil, tetapi bukan fungsi kebalikan dengan domain alami semula.

Fungsi konstan bukan nol genap dan tidak ganjil. Fungsi nol sekaligus genap dan ganjil. Fungsi \(x^2+x\) tidak keduanya: \(f(1)=2\) sedangkan \(f(-1)=0\).

Jika fungsi ganjil mempunyai masukan nol, maka \(f(0)=-f(0)\), sehingga \(f(0)=0\). Syarat ini perlu, tetapi tidak cukup untuk menjamin kejanggalan.

Sinus ganjil; kosinus genap; tangen dan kotangen ganjil pada domain masing-masing. Kuadrat dari sinus, kosinus, dan tangen genap. Definisi pada R1 menyebut seluruh real, tetapi latihan tangen dan kotangen tetap tepat menggunakan domain alaminya yang simetris.

- Jumlah dua fungsi genap adalah genap.
- Jumlah dua fungsi ganjil adalah ganjil.
- Jumlah fungsi genap dan ganjil umumnya bukan keduanya, meski pengecualian terjadi, misalnya salah satunya nol.
- Hasil kali dua fungsi ganjil genap, hasil kali fungsi genap dan ganjil ganjil, dan hasil kali dua fungsi genap genap.

Untuk memeriksa hasil kali dua fungsi ganjil, cukup ganti \(x\) dengan \(-x\):

$$
f(-x)g(-x)=(-f(x))(-g(x))=f(x)g(x).
$$

Dua kasus lain dibuktikan dengan cara yang sama.

**Dekomposisi (penguraian) genap dan ganjil.** Setiap fungsi real pada domain simetris dapat ditulis sebagai jumlah bagian genap dan ganjil:

$$
f_e(x)=\frac{f(x)+f(-x)}2,\qquad
f_o(x)=\frac{f(x)-f(-x)}2.
$$

Jika \(x\) diganti dengan \(-x\), nilai \(f_e\) tetap dan \(f_o\) berubah tanda. Jumlah kedua rumus memberikan \(f(x)\).

Keunikan: misalkan \(f=e+o\), dengan \(e\) genap dan \(o\) ganjil. Maka

$$
f(x)=e(x)+o(x),\qquad f(-x)=e(x)-o(x).
$$

Jumlahkan kedua persamaan untuk memperoleh \(e(x)\). Kurangkan untuk memperoleh \(o(x)\). Jadi kedua rumus di atas adalah satu-satunya kemungkinan.

Sebagai contoh, untuk

$$
f(x)=3x^3-2x^2+x+4,
$$

bagian genapnya \(-2x^2+4\) dan bagian ganjilnya \(3x^3+x\). Domain harus simetris; jika tidak, \(f(-x)\) mungkin tidak terdefinisi.

## 3. Polinomial sebagai fungsi: akar dan keunikan representasi

Fungsi polinomial mempunyai bentuk

$$
f(x)=\sum_{k=0}^{n}a_kx^k,
$$

dengan \(n\) bilangan bulat nonnegatif dan koefisien real. Suku konstanta memakai \(x^0=1\), termasuk di titik nol menurut konvensi polinomial.

Polinomial formal dan fungsi nilai real yang dihasilkannya dapat dibedakan secara konsep. Di atas bilangan real, representasi koefisiennya unik; kita akan membuktikan hal itu.

Jika polinomial bukan nol, pilih pangkat terbesar \(n\) yang mempunyai koefisien \(a_n\ne0\). Angka \(n\) adalah **derajat**, dan \(a_n\) adalah koefisien utama.

Contoh:

$$
f(x)=-4x^5+2x^3-x-7.
$$

Derajatnya lima. Jika koefisien ditulis dari pangkat lima hingga nol, daftarnya \((-4,0,2,0,-1,-7)\). Pangkat yang tidak tampak mempunyai koefisien nol. R1 hlm. 322 mencetak satu koefisien bertanda keliru; koefisien dari suku \(-7x^3\) harus \(-7\), bukan \(+7\).

Polinomial nol mempunyai semua koefisien nol. Ia tidak mempunyai pangkat terbesar dengan koefisien bukan nol; derajatnya tidak didefinisikan di sini (sebagian teori memakai konvensi \(-\infty\)). Setiap real adalah akarnya. Sebaliknya, konstanta bukan nol berderajat nol dan tidak memiliki akar.

Bilangan \(c\) disebut akar jika \(f(c)=0\). Satu masukan yang menghasilkan nol tidak berarti seluruh fungsi adalah fungsi nol.

**Akar persamaan kuadrat.** Dari Bab 4.3, diskriminan \(\Delta=b^2-4ac\) menentukan jumlah akar real berbeda ketika \(a\ne0\). Jika \(\Delta<0\), tidak ada akar real; jika \(\Delta=0\), satu akar berbeda yang dapat berulang; jika \(\Delta>0\), dua akar berbeda.

Jika akar realnya \(c_1,c_2\), termasuk kemungkinan sama, maka

$$
f(x)=a(x-c_1)(x-c_2).
$$

Jika \(\Delta<0\), polinomial kuadrat tidak dapat diuraikan menjadi faktor linear real. Hal ini tidak berlaku jika kelak kita memperluas bilangan ke kompleks.

Untuk derajat lebih tinggi, teorema Abel–Ruffini menyatakan bahwa tidak ada satu rumus umum dalam radikal yang memecahkan semua polinomial derajat lima atau lebih. Ini bukan klaim bahwa tiap persamaan derajat lima tidak mempunyai akar, rumus khusus atau metode numerik. R1 menyebutnya sebagai teorema yang belum dibuktikan di sini.

**Teorema faktor.** Misalkan \(c\) akar suatu polinomial \(f\) berderajat paling tinggi \(n\). Tulis \(x=(x-c)+c\). Dengan mengembangkan tiap pangkat menggunakan distribusi, diperoleh

$$
f(x)=b_0+b_1(x-c)+\cdots+b_n(x-c)^n.
$$

Jika \(x=c\), semua suku berpangkat positif menjadi nol. Karena itu \(b_0=f(c)=0\). Faktor bersama \(x-c\) dapat dikeluarkan.

$$
f(x)=(x-c)\big[b_1+b_2(x-c)+\cdots+b_n(x-c)^{n-1}\big].
$$

Isi kurung merupakan polinomial berderajat paling tinggi \(n-1\). Jika \(f\ne0\) berderajat \(n\ge1\), maka \(b_n=a_n\ne0\): suku berpangkat tertinggi pada pengembangan hanya berasal dari \(a_nx^n\). Karena itu derajat faktor sisa tepat \(n-1\). Untuk polinomial nol, faktorisasi \((x-c)\cdot0\) tetap sah.

Sebaliknya, jika \(f(x)=(x-c)g(x)\), maka \(f(c)=0\). Dengan demikian \(c\) akar jika dan hanya jika \(x-c\) adalah faktor.

Contoh:

$$
f(x)=2x^3-3x^2-8x+12.
$$

Uji \(c=2\): \(f(2)=16-12-16+12=0\). Misalkan \(z=x-2\), sehingga \(x=z+2\). Mengembangkan suku memberikan

$$
f(z+2)=2z^3+9z^2+4z=z(2z^2+9z+4).
$$

Kembalikan \(z=x-2\).

$$
f(x)=(x-2)(2x^2+x-6).
$$

Perkalian ulang menghasilkan polinomial awal.

**Batas jumlah akar berbeda.** Polinomial bukan nol berderajat \(n\) mempunyai paling banyak \(n\) akar real berbeda.

Bila \(n=0\), konstanta bukan nol tidak memiliki akar. Untuk \(n\ge1\), pilih satu akar \(c_1\) jika ada. Teorema faktor memberi

$$
f(x)=(x-c_1)g(x),\qquad \deg(g)=n-1.
$$

Jika terdapat akar lain \(c_2\ne c_1\), masukkan ke dalam identitas. Karena \(c_2-c_1\ne0\), faktor lain harus nol: \(g(c_2)=0\).

Ulangi untuk setiap akar yang berbeda. Setiap langkah menurunkan derajat satu. Setelah paling banyak \(n\) langkah, polinomial sisa adalah konstanta bukan nol; tidak dapat mempunyai akar baru. Ini memberikan bukti batas tersebut.

Akar dapat berulang, seperti akar 0 bermultipisitas dua pada \(x^2\), tetapi tetap hanya satu akar berbeda. Tidak setiap polinomial memiliki \(n\) akar real: \(x^2+1\) dan \(x^4+1\) tidak punya, sedangkan \(x(x^2+1)\) hanya memiliki satu.

**Keunikan koefisien.** Misalkan dua ekspresi polinomial sama pada seluruh real. Lengkapi pangkat yang hilang dengan koefisien nol lalu kurangkan kedua ekspresi. Polinomial selisih bernilai nol di tak hingga banyak titik.

Jika salah satu koefisien selisih bukan nol, ada derajat tertinggi \(m\). Batas akar menyatakan paling banyak \(m\) akar; ini kontradiksi. Jadi semua koefisien sama.

Jika diketahui derajat kedua polinomial tidak melebihi \(n\), kesamaan pada \(n+1\) masukan berbeda sudah cukup. Tanpa jumlah yang cukup, contoh \(x(x-1)(x-2)\) dan polinomial nol setuju pada 0, 1, 2 tetapi tidak di titik lain. Argumen ini memakai sifat bilangan real, bukan seluruh himpunan hingga.

**Derajat hasil kali dan jumlah.** Untuk polinomial \(f,g\) bukan nol dengan derajat \(n,m\), suku \(a_n b_m x^{n+m}\) hanya berasal dari perkalian kedua suku tertinggi. Koefisiennya bukan nol. Karena itu

$$
\deg(fg)=\deg f+\deg g.
$$

Derajat jumlah tidak melebihi derajat terbesar dari kedua suku; suku utama dapat saling menghapus. Jika polinomial kubik merupakan hasil kali dua polinomial real berderajat positif, derajat kedua faktor berjumlah tiga. Salah satunya linear dan mempunyai akar real; akar itu juga akar polinomial kubik. Ini hasil kondisional dari faktorisasi, bukan pembuktian umum bahwa setiap kubik mempunyai akar real melalui kontinuitas.

**Batas kandidat akar bulat.** Misalkan polinomial monik berkoefisien bulat

$$
f(x)=x^n+a_{n-1}x^{n-1}+\cdots+a_0.
$$

Jika bilangan bulat \(c\ne0\) akar, maka

$$
a_0=-c(c^{n-1}+a_{n-1}c^{n-2}+\cdots+a_1).
$$

Karena faktor dalam kurung bulat, \(c\) membagi \(a_0\). Nol merupakan akar tepat ketika \(a_0=0\); kasus ini tidak memberi daftar pembagi hingga dari nol.

Teorema akar rasional yang lebih umum menyatakan, jika \(p/q\) dalam bentuk sederhana merupakan akar dari polinomial bulat dengan koefisien utama \(a_n\ne0\), maka \(p\) membagi \(a_0\) dan \(q\) membagi \(a_n\), setelah persamaan dikalikan dengan \(q^n\). Kandidat harus diuji; tidak semuanya akar.

Contoh \(x^3-2x^2-5x+6\). Kandidat bulatnya pembagi 6: \(\pm1,\pm2,\pm3,\pm6\). Uji langsung menghasilkan \(1,-2,3\) sebagai akar; faktorisasi lengkapnya \((x-1)(x+2)(x-3)\).

**Keluarga pangkat.** Untuk \(n\ge1\), \(x^n-1\) mempunyai akar 1, juga −1 jika \(n\) genap. Polinomial \(x^n+1\) mempunyai akar −1 jika \(n\) ganjil dan tidak memiliki akar real jika \(n\) genap.

$$
x^n-1=(x-1)(1+x+\cdots+x^{n-1}).
$$

Perkalian ruas kanan membatalkan suku tengah satu per satu. Identitas tetap benar pada \(x=1\), walaupun hasil bagi yang memakai penyebut \(x-1\) tidak terdefinisi di sana. Jika \(n\) ganjil, \(x^n+1\) memiliki faktor \(x+1\) dan faktor sisa berupa jumlah dengan tanda berselang-seling. Uji melalui perkalian ulang. Untuk \(n=0\), kasusnya berbeda: \(x^0-1=0\), sedangkan \(x^0+1=2\).

## 4. Long division, remainder theorem, dan fungsi rasional

Bagian ini memperkenalkan pembagian bersusun (*long division*) dan teorema sisa (*remainder theorem*).

Pada pembagian bilangan bulat positif \(n,d\), carilah \(q,r\) dengan \(n=qd+r\) dan \(0\le r<d\).

Contoh membagi 458 dengan 19: mula-mula 45 memuat dua kali 19, sisa 7. Turunkan angka 8 sehingga tersisa 78. Empat kali 19 adalah 76, sisa 2.

$$
458=19(24)+2.
$$

Pada pembagian polinomial, yang diukur bukan besar bilangan, melainkan derajat.

**Teorema pembagian polinomial.** Untuk polinomial \(f\) dan pembagi \(g\ne0\), ada tepat satu pasangan \(q,r\) dengan

$$
f=qg+r,\qquad r=0\ \text{atau}\ \deg r<\deg g.
$$

Jika \(f=0\) atau derajat \(f\) lebih kecil daripada \(g\), ambil \(q=0,r=f\). Jika tidak, suku utama \(a_nx^n\) dibagi suku utama \(b_mx^m\) dari \(g\) (dengan \(b_m\ne0\)). Ini menghasilkan suku hasil bagi

$$
t=\frac{a_n}{b_m}x^{n-m}.
$$

Kurangkan \(tg\) dari polinomial yang sedang dibagi. Suku tertinggi menjadi nol. Tambahkan \(t\) pada hasil bagi yang telah terkumpul.

Ulangi hingga sisanya nol atau derajatnya kurang dari pembagi. Proses berhenti karena pada tiap langkah derajat sisa menurun. Sepanjang proses identitas \(f=qg+\text{sisa saat ini}\) tetap terjaga. Jika pembagi adalah konstanta bukan nol, sisa akhirnya nol.

Keunikan: dari \(qg+r=q'g+r'\) diperoleh \((q-q')g=r'-r\). Jika \(q-q'\ne0\), derajat ruas kiri setidaknya derajat \(g\). Ruas kanan nol atau berderajat lebih kecil daripada \(g\), kontradiksi. Maka \(q=q'\) dan \(r=r'\).

R1 mengaitkan pembagian ini dengan algoritme Euclid. Pembagian bersisa adalah satu tahap; algoritme Euclid lengkap mengulang pembagian untuk menentukan FPB polinomial.

**Contoh langkah demi langkah.** Bagilah \(f(x)=5x^3-2x^2+4x-7\) dengan \(g(x)=x^2+2\).

Pertama, \(5x^3/x^2=5x\). Kalikan lalu kurangkan.

$$
f(x)-5x(x^2+2)=-2x^2-6x-7.
$$

Kedua, \(-2x^2/x^2=-2\). Kalikan lalu kurangkan.

$$
(-2x^2-6x-7)-(-2)(x^2+2)=-6x-3.
$$

Derajat sisa sekarang satu, lebih kecil dari derajat pembagi dua. Jadi

$$
q(x)=5x-2,\qquad r(x)=-6x-3.
$$

Pemeriksaan:

$$
(5x-2)(x^2+2)-6x-3=5x^3-2x^2+4x-7.
$$

Catatan sumber: pada contoh R1 hlm. 325, sisa yang benar adalah \(-3x+5\) dengan pembagi \(x^2+1\), bukan \(+3x+5\) atau pembagi \(x^2+2\) seperti pada dua cetakan yang tidak konsisten. Perkalian ulang memverifikasinya:

$$
(4x-3)(x^2+1)+(-3x+5)=4x^3-3x^2+x+2.
$$

**Teorema sisa.** Jika pembagi \(x-c\), derajat sisa harus kurang dari satu. Jadi sisa konstan atau nol.

$$
f(x)=q(x)(x-c)+r.
$$

Substitusikan \(x=c\); diperoleh \(r=f(c)\). Dengan demikian \(c\) akar jika dan hanya jika sisa pembagian \(x-c\) adalah nol.

Contoh \(f(x)=2x^3+x-4\) dibagi \(x+1\). Maka \(c=-1\) dan \(r=f(-1)=-7\). Hasil bagi \(q=2x^2-2x+3\), dan perkalian ulang \((x+1)q-7=f(x)\).

**Fungsi rasional.** Bentuk \(f/g\) dengan \(g\) polinomial bukan nol mempunyai domain alami yang mengecualikan akar penyebut. Identitas pembagian memberi

$$
\frac fg=q+\frac rg\qquad(g\ne0).
$$

Penyederhanaan tidak memulihkan masukan yang terlarang. Contoh \((x^2-4)/(x-2)=x+2\) hanya untuk \(x\ne2\), bukan kesamaan fungsi pada seluruh real.

Untuk menjumlahkan dua fungsi rasional \(R=f/g\) dan \(S=u/v\),

$$
R+S=\frac{fv+ug}{gv},\qquad g(x)\ne0,\ v(x)\ne0.
$$

KPK polinomial dapat mempersingkat perhitungan, tetapi hasil kali penyebut selalu menjadi pilihan yang sah dengan syarat domain tetap dipertahankan.

Contoh:

$$
R=\frac{x^2+1}{x-3},\qquad S=\frac{2x-1}{x+2}.
$$

Pembilang bersama:

$$
(x^2+1)(x+2)+(2x-1)(x-3)=x^3+4x^2-6x+5.
$$

Hasilnya \((x^3+4x^2-6x+5)/[(x-3)(x+2)]\) pada \(x\ne3,-2\). Penyebut \(x^2+1\) tidak mempunyai akar real, sehingga tidak menambah pengecualian real. Cara yang sama berlaku pada berbagai derajat dan pembagi nonmonik.

## 5. Grafik fungsi dan sign chart

Grafik fungsi \(f:D\to\mathbb R\) ialah himpunan titik

$$
\{(x,f(x)):x\in D\}.
$$

Garis vertikal hanya dapat berpotongan dengan grafik fungsi pada paling banyak satu titik. Masukan di luar domain tidak mempunyai titik grafik.

**Fungsi kebalikan dan kuadrat kebalikan.** Untuk \(f(x)=k/x^2\) dengan \(k>0,x>0\), nilai turun ketika \(x\) membesar. Saat \(x\) mendekati nol dari kanan, nilai membesar tanpa batas. Saat \(x\) membesar tanpa batas, nilai mendekati nol. Jika domainnya semua real bukan nol, grafik genap dengan dua cabang positif.

Model besaran kuadrat kebalikan menggunakan jarak \(d>0\). Satuan koefisien tergantung besaran dan kuadrat satuan jarak; rumus itu bukan hukum universal atas semua benda.

Keluarga contoh:

- \(1/x^3\) adalah ganjil, tandanya mengikuti tanda \(x\), menurun pada masing-masing cabang, dengan asimtot \(x=0,y=0\).
- \(-1/x^3\) mempunyai tanda sebaliknya dan meningkat pada setiap cabang.
- \(-1/(x-h)^2\) negatif pada seluruh domain \(x\ne h\), dengan asimtot vertikal \(x=h\) dan horizontal \(y=0\).

**Pergeseran grafik trigonometri.** Pada \(f(x)=\sin(x-a)\), tetapkan \(X=x-a\), sehingga \(x=X+a\). Grafik asal bergeser sebesar \(a\) ke kanan. Jika \(a<0\), pergeseran ke kiri. Kosinus mengikuti prinsip yang sama.

$$
\sin(x-\pi)=-\sin x,\qquad \cos(x-\pi)=-\cos x.
$$

Pergeseran \(\pi/4\) mengubah fase, bukan periode atau amplitudo. Jangan disamakan dengan perubahan frekuensi.

**Grafik nilai mutlak.** Bentuk \(f(x)=\lvert x-h\rvert+k\) berbentuk V dengan titik puncak \((h,k)\). Kemiringan cabang kiri \(-1\), dan cabang kanan \(1\). Bentuk \(-\lvert x\rvert\) membuka ke bawah.

Dari definisi nilai mutlak,

$$
x+\lvert x\rvert=\begin{cases}
0,&x\le0,\\
2x,&x\ge0.
\end{cases}
$$

Demikian pula \(x-\lvert x\rvert=2x\) jika \(x\le0\) dan nol jika \(x\ge0\). Bentuk \(\lvert x\rvert-x\) atau \(-x+\lvert x\rvert\) adalah \(-2x\) jika \(x\le0\) dan nol jika \(x\ge0\). Cabang bertemu di titik asal. Grafik \(-2+\lvert x\rvert\) mempunyai puncak \((0,-2)\). Pergantian \(x\) menjadi \(x+h\) menggeser grafik ke kiri sejauh \(h\).

**Tabel tanda (*sign chart*) untuk faktor kuadrat.** Misalkan \(f(x)=(x-r)(x-s)\) dengan \(r<s\). Akar ialah \(r,s\).

| Interval | Tanda faktor pertama | Tanda faktor kedua | Tanda hasil kali |
|---|---|---|---|
| \(x<r\) | − | − | + |
| \(r<x<s\) | + | − | − |
| \(x>s\) | + | + | + |

Pada kedua akar, nilai nol. Jika koefisien utama negatif, semua tanda terbalik. Jika akar sama, \(f(x)=(x-r)^2\) tidak negatif dan hanya menyentuh sumbu \(x\).

Dengan melengkapkan kuadrat pada koefisien utama 1, titik puncaknya

$$
\left(\frac{r+s}{2},-\frac{(s-r)^2}{4}\right).
$$

Titik potong sumbu \(y\) mempunyai ordinat \(rs\). Contoh \((x+3)(x-2)\) berakar di −3 dan 2, puncaknya \((-1/2,-25/4)\), dan \(f(0)=-6\). Tabel tanda adalah \(+,-,+\). Pada \((x+4)^2\), tanda tidak berubah di −4.

Untuk derajat lebih tinggi, di sekitar akar terisolasi, faktor berpangkat ganjil mengubah tanda ketika melewati akar, sedangkan faktor berpangkat genap tidak.

**Fungsi lantai.** Bilangan \(\lfloor x\rfloor\) ialah bilangan bulat terbesar yang tidak melebihi \(x\), bukan pembulatan menuju nol.

$$
\lfloor 2.8\rfloor=2,\quad \lfloor -2.1\rfloor=-3,\quad \lfloor -2\rfloor=-2.
$$

Jika \(n\le x<n+1\), maka \(\lfloor x\rfloor=n\). Grafik berbentuk tangga mendatar, ujung kiri tertutup dan ujung kanan terbuka. Jika \(x\) diganti dengan \(x+1\), dari \(n\le x<n+1\) diperoleh \(n+1\le x+1<n+2\). Oleh sebab itu

$$
\lfloor x+1\rfloor=\lfloor x\rfloor+1.
$$

Identitas serupa berlaku untuk pergeseran bulat sebesar 2. Pergeseran ke kiri satu satuan menghasilkan grafik yang sama dengan pergeseran ke atas satu satuan.

**Bagian pecahan.** Definisikan \(\mathrm{frac}(x)=x-\lfloor x\rfloor\). Jika \(x=n+t\) dengan \(0\le t<1\), maka hasilnya \(t\). Jadi jangkauan \([0,1)\) dan periodenya satu. Grafik mirip gigi gergaji, dengan kemiringan \(+1\) pada setiap cabang dan melompat kembali ke nol pada bilangan bulat.

Untuk \(x=-2.1\), bagian pecahannya \(-2.1-(-3)=0.9\), bukan \(-0.1\).

Bentuk \(\lfloor x\rfloor-x=-\mathrm{frac}(x)\) mempunyai jangkauan \((-1,0]\) dan kemiringan \(-1\). Bentuk \(x+\lfloor x\rfloor=2n+t\) untuk \(x\in[n,n+1)\) mempunyai kemiringan \(+1\) di setiap ruas dan melompat satu satuan pada bilangan bulat; ia bukan periodik karena \(f(x+1)=f(x)+2\). Tandai selalu ujung terbuka dan tertutup.

![Grafik bagian-bagian fungsi, fungsi lantai dan bagian pecahan](assets/function-piecewise.svg)

## 6. Latihan bertingkat

1. Untuk \(f(x)=x^2+2x-2\), hitung \(f(-6)\) dan \(f(-(-6))\).
2. Untuk \(f(x)=2x^2+x-1\), hitung \(f(-5/2)\) dan \(f(-(-5/2))\).
3. Untuk \(f(x)=3x^2\), hitung \(f(-4/3)\) dan \(f(-(-4/3))\).
4. Untuk \(f(x)=x^2-x+1\), hitung \(f(-3)\) dan \(f(-(-3))\).
5. Untuk \(f(x)=2x^2-2x-2\), hitung \(f(-1)\) dan \(f(-(-1))\).
6. Untuk \(f(x)=3x^2+2x-1\), hitung \(f(-1/3)\) dan \(f(-(-1/3))\).
7. Untuk \(f(x)=x^2+x\), hitung \(f(0)\) dan \(f(-(0))\).
8. Untuk \(f(x)=2x^2+1\), hitung \(f(1/2)\) dan \(f(-(1/2))\).
9. Untuk \(f(x)=3x^2-x-2\), hitung \(f(2/3)\) dan \(f(-(2/3))\).
10. Untuk \(f(x)=x^2-2x-1\), hitung \(f(3)\) dan \(f(-(3))\).
11. Untuk \(f(x)=2x^2+2x\), hitung \(f(2)\) dan \(f(-(2))\).
12. Untuk \(f(x)=3x^2+x+1\), hitung \(f(5/3)\) dan \(f(-(5/3))\).
13. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=-6\).
14. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=-5\).
15. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=-4\).
16. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=-3\).
17. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=-2\).
18. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=-1\).
19. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=0\).
20. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=1\).
21. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=2\).
22. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=3\).
23. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=4\).
24. Diberikan \(f(x)=x+\lvert x\rvert ,g=x-\lvert x\rvert \). Hitung keduanya pada \(x=5\).
25. Tentukan domain \(1/(x^2-25)\) dan nilai pada \(x=6\).
26. Tentukan domain \(1/(x^2-16)\) dan nilai pada \(x=5\).
27. Tentukan domain \(1/(x^2-9)\) dan nilai pada \(x=4\).
28. Tentukan domain \(1/(x^2-4)\) dan nilai pada \(x=3\).
29. Tentukan domain \(1/(x^2-1)\) dan nilai pada \(x=2\).
30. Tentukan domain \(1/(x^2-0)\) dan nilai pada \(x=1\).
31. Tentukan domain \(1/(x^2-1)\) dan nilai pada \(x=2\).
32. Tentukan domain \(1/(x^2-4)\) dan nilai pada \(x=3\).
33. Tentukan domain \(1/(x^2-9)\) dan nilai pada \(x=4\).
34. Tentukan domain \(1/(x^2-16)\) dan nilai pada \(x=5\).
35. Tentukan domain \(1/(x^2-25)\) dan nilai pada \(x=6\).
36. Tentukan domain \(1/(x^2-36)\) dan nilai pada \(x=7\).
37. Tentukan bagian genap dan ganjil dari \(f=-x^3+2x^2-2x-3\).
38. Tentukan bagian genap dan ganjil dari \(f=x^4+x^2-x-2\).
39. Tentukan bagian genap dan ganjil dari \(f=x^3-1\).
40. Tentukan bagian genap dan ganjil dari \(f=x^4+2x^3+2x^2+x\).
41. Tentukan bagian genap dan ganjil dari \(f=-x^3+x^2+2x+1\).
42. Tentukan bagian genap dan ganjil dari \(f=x^4-2x+2\).
43. Tentukan bagian genap dan ganjil dari \(f=x^3+2x^2-x+3\).
44. Tentukan bagian genap dan ganjil dari \(f=x^4+2x^3+x^2+4\).
45. Tentukan bagian genap dan ganjil dari \(f=-x^3+x+5\).
46. Tentukan bagian genap dan ganjil dari \(f=x^4+2x^2+2x+6\).
47. Tentukan bagian genap dan ganjil dari \(f=x^3+x^2-2x+7\).
48. Tentukan bagian genap dan ganjil dari \(f=x^4+2x^3-x+8\).
49. Diberikan \(f=x^2-2x-3,g=x^2-2x-1\). Tentukan derajat hasil kali dan koefisien utama.
50. Diberikan \(f=2x^3-x-2,g=x^2-2x\). Tentukan derajat hasil kali dan koefisien utama.
51. Diberikan \(f=3x^4+2x^3+x^2-1,g=x^2-2x+1\). Tentukan derajat hasil kali dan koefisien utama.
52. Diberikan \(f=4x^5-3x^4+3x^3+2x^2+x,g=x^2-2x-1\). Tentukan derajat hasil kali dan koefisien utama.
53. Diberikan \(f=5x^2+2x+1,g=x^2-2x\). Tentukan derajat hasil kali dan koefisien utama.
54. Diberikan \(f=x^3-3x^2+3x+2,g=x^2-2x+1\). Tentukan derajat hasil kali dan koefisien utama.
55. Diberikan \(f=2x^4-x^3-2x^2-3x+3,g=x^2-2x-1\). Tentukan derajat hasil kali dan koefisien utama.
56. Diberikan \(f=3x^5+x^4-x^2-2x-3,g=x^2-2x\). Tentukan derajat hasil kali dan koefisien utama.
57. Diberikan \(f=4x^2-x-2,g=x^2-2x+1\). Tentukan derajat hasil kali dan koefisien utama.
58. Diberikan \(f=5x^3+x^2-1,g=x^2-2x-1\). Tentukan derajat hasil kali dan koefisien utama.
59. Diberikan \(f=x^4+3x^3+2x^2+x,g=x^2-2x\). Tentukan derajat hasil kali dan koefisien utama.
60. Diberikan \(f=2x^5-2x^4-3x^3+3x^2+2x+1,g=x^2-2x+1\). Tentukan derajat hasil kali dan koefisien utama.
61. Untuk \(f=x^3+8x^2+11x-6\), uji akar \(c=-6\) lalu faktorkan.
62. Untuk \(f=2x^3+11x^2+5x\), uji akar \(c=-5\) lalu faktorkan.
63. Untuk \(f=3x^3+12x^2+x+4\), uji akar \(c=-4\) lalu faktorkan.
64. Untuk \(f=x^3+5x^2+8x+6\), uji akar \(c=-3\) lalu faktorkan.
65. Untuk \(f=2x^3+5x^2+x-2\), uji akar \(c=-2\) lalu faktorkan.
66. Untuk \(f=3x^3+3x^2\), uji akar \(c=-1\) lalu faktorkan.
67. Untuk \(f=x^3+2x^2+x\), uji akar \(c=0\) lalu faktorkan.
68. Untuk \(f=2x^3-x^2+x-2\), uji akar \(c=1\) lalu faktorkan.
69. Untuk \(f=3x^3-6x^2-x+2\), uji akar \(c=2\) lalu faktorkan.
70. Untuk \(f=x^3-x^2-6x\), uji akar \(c=3\) lalu faktorkan.
71. Untuk \(f=2x^3-7x^2-3x-4\), uji akar \(c=4\) lalu faktorkan.
72. Untuk \(f=3x^3-15x^2+2x-10\), uji akar \(c=5\) lalu faktorkan.
73. Tentukan akar dan faktor polinomial kuadrat \(x^2+4x-12\).
74. Tentukan akar dan faktor polinomial kuadrat \(2x^2+4x-30\).
75. Tentukan akar dan faktor polinomial kuadrat \(3x^2-48\).
76. Tentukan akar dan faktor polinomial kuadrat \(4x^2-8x-60\).
77. Tentukan akar dan faktor polinomial kuadrat \(x^2-4x-12\).
78. Tentukan akar dan faktor polinomial kuadrat \(2x^2-2x-4\).
79. Tentukan akar dan faktor polinomial kuadrat \(3x^2-9x\).
80. Tentukan akar dan faktor polinomial kuadrat \(4x^2-20x+16\).
81. Tentukan akar dan faktor polinomial kuadrat \(x^2-7x+10\).
82. Tentukan akar dan faktor polinomial kuadrat \(2x^2-18x+36\).
83. Tentukan akar dan faktor polinomial kuadrat \(3x^2-18x+24\).
84. Tentukan akar dan faktor polinomial kuadrat \(4x^2-32x+60\).
85. Bagilah \(4x^3-x-2\) dengan \(x-2\); tentukan hasil bagi dan sisa.
86. Bagilah \(3x^4-x^3+x^2+x+2\) dengan \(x^2-1\); tentukan hasil bagi dan sisa.
87. Bagilah \(4x^3-x\) dengan \(x^2+1\); tentukan hasil bagi dan sisa.
88. Bagilah \(3x^4-x^3+x^2-x+4\) dengan \(x^2-x\); tentukan hasil bagi dan sisa.
89. Bagilah \(4x^3-x+2\) dengan \(x^2-x+1\); tentukan hasil bagi dan sisa.
90. Bagilah \(3x^4-x^3+x^2+2x+6\) dengan \(x^2+x-1\); tentukan hasil bagi dan sisa.
91. Bagilah \(4x^3-x+4\) dengan \(x^3+2\); tentukan hasil bagi dan sisa.
92. Bagilah \(3x^4-x^3+x^2+8\) dengan \(x^3-x+1\); tentukan hasil bagi dan sisa.
93. Bagilah \(4x^3-x+6\) dengan \(x^3-1\); tentukan hasil bagi dan sisa.
94. Bagilah \(3x^4-x^3+x^2-2x+10\) dengan \(x^2-5\); tentukan hasil bagi dan sisa.
95. Bagilah \(4x^3-x+8\) dengan \(x+2\); tentukan hasil bagi dan sisa.
96. Bagilah \(3x^4-x^3+x^2+x+12\) dengan \(3x+1\); tentukan hasil bagi dan sisa.
97. Bagilah \(4x^3-x+10\) dengan \(4x+6\); tentukan hasil bagi dan sisa.
98. Bagilah \(3x^4-x^3+x^2-x+14\) dengan \(x^4-x^2+1\); tentukan hasil bagi dan sisa.
99. Bagilah \(4x^3-x+12\) dengan \(x^3-5x\); tentukan hasil bagi dan sisa.
100. Bagilah \(3x^4-x^3+x^2+2x+16\) dengan \(x^3-2x^2\); tentukan hasil bagi dan sisa.
101. Bagilah \(4x^3-x+14\) dengan \(x-2\); tentukan hasil bagi dan sisa.
102. Bagilah \(3x^4-x^3+x^2+18\) dengan \(x^2-1\); tentukan hasil bagi dan sisa.
103. Bagilah \(4x^3-x+16\) dengan \(x^2+1\); tentukan hasil bagi dan sisa.
104. Bagilah \(3x^4-x^3+x^2-2x+20\) dengan \(x^2-x\); tentukan hasil bagi dan sisa.
105. Bagilah \(4x^3-x+18\) dengan \(x^2-x+1\); tentukan hasil bagi dan sisa.
106. Bagilah \(3x^4-x^3+x^2+x+22\) dengan \(x^2+x-1\); tentukan hasil bagi dan sisa.
107. Bagilah \(4x^3-x+20\) dengan \(x^3+2\); tentukan hasil bagi dan sisa.
108. Bagilah \(3x^4-x^3+x^2-x+24\) dengan \(x^3-x+1\); tentukan hasil bagi dan sisa.
109. Bagilah \(4x^3-x+22\) dengan \(x^3-1\); tentukan hasil bagi dan sisa.
110. Bagilah \(3x^4-x^3+x^2+2x+26\) dengan \(x^2-5\); tentukan hasil bagi dan sisa.
111. Bagilah \(4x^3-x+24\) dengan \(x+2\); tentukan hasil bagi dan sisa.
112. Bagilah \(3x^4-x^3+x^2+28\) dengan \(3x+1\); tentukan hasil bagi dan sisa.
113. Bagilah \(4x^3-x+26\) dengan \(4x+6\); tentukan hasil bagi dan sisa.
114. Bagilah \(3x^4-x^3+x^2-2x+30\) dengan \(x^4-x^2+1\); tentukan hasil bagi dan sisa.
115. Bagilah \(4x^3-x+28\) dengan \(x^3-5x\); tentukan hasil bagi dan sisa.
116. Bagilah \(3x^4-x^3+x^2+x+32\) dengan \(x^3-2x^2\); tentukan hasil bagi dan sisa.
117. Hitung sisa \(3x^3-2x^2+x-4\) jika dibagi \(x-(-2)\).
118. Hitung sisa \(3x^3-2x^2+x-3\) jika dibagi \(x-(-1)\).
119. Hitung sisa \(3x^3-2x^2+x-2\) jika dibagi \(x-(0)\).
120. Hitung sisa \(3x^3-2x^2+x-1\) jika dibagi \(x-(1)\).
121. Hitung sisa \(3x^3-2x^2+x\) jika dibagi \(x-(2)\).
122. Hitung sisa \(3x^3-2x^2+x+1\) jika dibagi \(x-(-2)\).
123. Hitung sisa \(3x^3-2x^2+x+2\) jika dibagi \(x-(-1)\).
124. Hitung sisa \(3x^3-2x^2+x+3\) jika dibagi \(x-(0)\).
125. Hitung sisa \(3x^3-2x^2+x+4\) jika dibagi \(x-(1)\).
126. Hitung sisa \(3x^3-2x^2+x+5\) jika dibagi \(x-(2)\).
127. Hitung sisa \(3x^3-2x^2+x+6\) jika dibagi \(x-(-2)\).
128. Hitung sisa \(3x^3-2x^2+x+7\) jika dibagi \(x-(-1)\).
129. Jumlahkan \((x+1)/(x+3) + (-3x+2)/(x-2)\) dan tentukan domain.
130. Jumlahkan \((4x-2)/(3x+1) + (2x-1)/(2x+4)\) dan tentukan domain.
131. Jumlahkan \((x^2-2)/(x+2) + (2x^3+3)/(x+1)\) dan tentukan domain.
132. Jumlahkan \((x^2-2x+1)/(3x-4) + (x+3)/(x^2+2)\) dan tentukan domain.
133. Jumlahkan \((x^3+1)/(x+4) + (x^4-2)/(3x+1)\) dan tentukan domain.
134. Jumlahkan \((x^4-1)/(x) + (x-1)/(x^2+2)\) dan tentukan domain.
135. Jumlahkan \((x^3-2x)/(x^2) + (x^2+1)/(x-2)\) dan tentukan domain.
136. Jumlahkan \((2x^3-1)/(x^2+2) + (x-3)/(x+3)\) dan tentukan domain.
137. Jumlahkan \((x+3)/(x+3) + (-3x+2)/(x-2)\) dan tentukan domain.
138. Jumlahkan \((4x)/(3x+1) + (2x-1)/(2x+4)\) dan tentukan domain.
139. Jumlahkan \((x^2)/(x+2) + (2x^3+3)/(x+1)\) dan tentukan domain.
140. Jumlahkan \((x^2-2x+3)/(3x-4) + (x+3)/(x^2+2)\) dan tentukan domain.
141. Jumlahkan \((x^3+3)/(x+4) + (x^4-2)/(3x+1)\) dan tentukan domain.
142. Jumlahkan \((x^4+1)/(x) + (x-1)/(x^2+2)\) dan tentukan domain.
143. Jumlahkan \((x^3-2x+2)/(x^2) + (x^2+1)/(x-2)\) dan tentukan domain.
144. Jumlahkan \((2x^3+1)/(x^2+2) + (x-3)/(x+3)\) dan tentukan domain.
145. Sketsakan \(f=\lvert x-(-5)\rvert +(-2)\).
146. Sketsakan \(f=\lvert x-(-4)\rvert +(-1)\).
147. Sketsakan \(f=\lvert x-(-3)\rvert +(0)\).
148. Sketsakan \(f=\lvert x-(-2)\rvert +(1)\).
149. Sketsakan \(f=\lvert x-(-1)\rvert +(-2)\).
150. Sketsakan \(f=\lvert x-(0)\rvert +(-1)\).
151. Sketsakan \(f=\lvert x-(1)\rvert +(0)\).
152. Sketsakan \(f=\lvert x-(2)\rvert +(1)\).
153. Sketsakan \(f=\lvert x-(3)\rvert +(-2)\).
154. Sketsakan \(f=\lvert x-(4)\rvert +(-1)\).
155. Sketsakan \(f=(x-(-5))(x-(-4))\); tentukan akar, tanda, dan titik puncak.
156. Sketsakan \(f=(x-(-4))(x-(-2))\); tentukan akar, tanda, dan titik puncak.
157. Sketsakan \(f=(x-(-3))(x-(0))\); tentukan akar, tanda, dan titik puncak.
158. Sketsakan \(f=(x-(-2))(x-(2))\); tentukan akar, tanda, dan titik puncak.
159. Sketsakan \(f=(x-(-1))(x-(0))\); tentukan akar, tanda, dan titik puncak.
160. Sketsakan \(f=(x-(0))(x-(2))\); tentukan akar, tanda, dan titik puncak.
161. Sketsakan \(f=(x-(1))(x-(4))\); tentukan akar, tanda, dan titik puncak.
162. Sketsakan \(f=(x-(2))(x-(6))\); tentukan akar, tanda, dan titik puncak.
163. Sketsakan \(f=(x-(3))(x-(4))\); tentukan akar, tanda, dan titik puncak.
164. Sketsakan \(f=(x-(4))(x-(6))\); tentukan akar, tanda, dan titik puncak.
165. Sketsakan \(f=1/(x-(-4))^2+(-1)\).
166. Sketsakan \(f=-1/(x-(-3))^3+(0)\).
167. Sketsakan \(f=1/(x-(-2))^2+(1)\).
168. Sketsakan \(f=-1/(x-(-1))^3+(-1)\).
169. Sketsakan \(f=1/(x-(0))^2+(0)\).
170. Sketsakan \(f=-1/(x-(1))^3+(1)\).
171. Sketsakan \(f=1/(x-(2))^2+(-1)\).
172. Sketsakan \(f=-1/(x-(3))^3+(0)\).
173. Tentukan domain \(\sqrt[3]{x}\) dan \(\sqrt[4]{x}\), lalu hitung \(\sqrt[3]\{-64\}\) dan \(\sqrt[4]\{81\}\).
174. Hitung \(1/x\) pada \(x=2/5\) dan \(x=-3/4\).
175. Tentukan domain \(\sqrt{x-4}/(x+2)\).
176. Apakah aturan yang memberi nol pada bilangan rasional dan satu pada bilangan lainnya merupakan fungsi?
177. Tentukan paritas \(x,x^2,x^3,\lvert x\rvert \).
178. Tentukan paritas \(1/x\) dan perluasannya dengan \(f(0)=0\).
179. Tentukan paritas \(\sin  x,\cos  x,\tan  x,\cot  x,\sin ^2 x,\cos ^2 x,\tan ^2 x\).
180. Buktikan bahwa penguraian genap dan ganjil unik.
181. Buktikan jumlah dua fungsi ganjil adalah ganjil dan jumlah dua fungsi genap adalah genap.
182. Buktikan sifat paritas hasil kali dua fungsi ganjil, fungsi ganjil dan genap, serta dua fungsi genap.
183. Buktikan sifat distributif operasi fungsi per titik.
184. Dapatkah polinomial bukan nol berderajat n mempunyai lebih dari n akar berbeda?
185. Berapa derajat polinomial nol?
186. Buktikan bahwa jika polinomial kubik merupakan hasil kali dua polinomial real tak konstan, ia mempunyai akar real.
187. Berikan contoh polinomial derajat 2,3,4 dengan berturut-turut nol, satu, dan nol akar real.
188. Buktikan akar bulat \(c\ne 0\) dari polinomial monik berkoefisien bulat membagi konstanta \(a_0\).
189. Tentukan akar real \(x^n-1,x^n+1\) untuk \(n\ge 1\).
190. Buktikan faktorisasi \(x^n-1\) menjadi faktor \(x-1\) dan jumlah pangkat.
191. Mengapa koefisien sama jika dua polinomial sama pada setiap real?
192. Mengapa pembagian polinomial berhenti?
193. Mengapa hasil bagi q dan sisa r unik?
194. Gambar grafik \(x+\lvert x\rvert ,x-\lvert x\rvert \).
195. Gambar grafik \(-x+\lvert x\rvert ,\lvert x\rvert -x\).
196. Gambar grafik \(-2+\lvert x\rvert \).
197. Gambar grafik \(\sin (x-\pi ),\cos (x-\pi )\).
198. Gambar grafik \(\sin (x-\pi /4),\cos (x-\pi /4)\).
199. Gambar grafik \(x(x+4)\).
200. Gambar grafik \((x-3)^2\).
201. Gambar grafik \(\lfloor x\rfloor \) dan hitung pada -2.1 dan 3.7.
202. Gambar grafik \(\lfloor x\rfloor +1,\lfloor x+1\rfloor \).
203. Gambar grafik \(\lfloor x+2\rfloor \).
204. Gambar grafik \(x-\lfloor x\rfloor ,\lfloor x\rfloor -x\).
205. Gambar grafik \(x+\lfloor x\rfloor \).
206. Jika nol penyebut asli hilang setelah pencoretan faktor, apakah boleh memasukkan kembali nilai tersebut?
207. Jelaskan perbedaan grafik model \(k/x^2\) pada \(x>0\) dan domain alami penuh.
208. Faktorkan \(2x^2-3x-1\) di atas real.
209. Faktorkan \(3x^2-2x-4\) di atas real.
210. Faktorkan \(x^2-6x+9\).
211. Dapatkah \(2x^2+x+4\) difaktorkan menjadi dua faktor linear real?
212. Sketsakan \(y=1/x^3\) dan \(y=-1/x^3\).
213. Sketsakan \(y=-1/x^2\) dan \(y=-1/(x-3)^2\).
214. Hitung \(f=2x+x^2-5\) pada \(x=\pm 2\).
215. Berikan contoh fungsi berupa tabel data tanpa rumus dan nyatakan domainnya.

## 7. Pembahasan latihan

1. \(22,46\).
2. \(9,14\).
3. \(16/3,16/3\).
4. \(13,7\).
5. \(2,-2\).
6. \(-4/3,0\).
7. \(0,0\).
8. \(3/2,3/2\).
9. \(-4/3,0\).
10. \(2,14\).
11. \(12,4\).
12. \(11,23/3\).
13. \(f=0,g=-12\).
14. \(f=0,g=-10\).
15. \(f=0,g=-8\).
16. \(f=0,g=-6\).
17. \(f=0,g=-4\).
18. \(f=0,g=-2\).
19. \(f=0,g=0\).
20. \(f=2,g=0\).
21. \(f=4,g=0\).
22. \(f=6,g=0\).
23. \(f=8,g=0\).
24. \(f=10,g=0\).
25. Domain \(x\ne \pm 5\), nilai \(f=1/11\).
26. Domain \(x\ne \pm 4\), nilai \(f=1/9\).
27. Domain \(x\ne \pm 3\), nilai \(f=1/7\).
28. Domain \(x\ne \pm 2\), nilai \(f=1/5\).
29. Domain \(x\ne \pm 1\), nilai \(f=1/3\).
30. Domain \(x\ne 0\), nilai \(f=1\).
31. Domain \(x\ne \pm 1\), nilai \(f=1/3\).
32. Domain \(x\ne \pm 2\), nilai \(f=1/5\).
33. Domain \(x\ne \pm 3\), nilai \(f=1/7\).
34. Domain \(x\ne \pm 4\), nilai \(f=1/9\).
35. Domain \(x\ne \pm 5\), nilai \(f=1/11\).
36. Domain \(x\ne \pm 6\), nilai \(f=1/13\).
37. Bagian genap \(2x^2-3\), bagian ganjil \(-x^3-2x\).
38. Bagian genap \(x^4+x^2-2\), bagian ganjil \(-x\).
39. Bagian genap \(-1\), bagian ganjil \(x^3\).
40. Bagian genap \(x^4+2x^2\), bagian ganjil \(2x^3+x\).
41. Bagian genap \(x^2+1\), bagian ganjil \(-x^3+2x\).
42. Bagian genap \(x^4+2\), bagian ganjil \(-2x\).
43. Bagian genap \(2x^2+3\), bagian ganjil \(x^3-x\).
44. Bagian genap \(x^4+x^2+4\), bagian ganjil \(2x^3\).
45. Bagian genap \(5\), bagian ganjil \(-x^3+x\).
46. Bagian genap \(x^4+2x^2+6\), bagian ganjil \(2x\).
47. Bagian genap \(x^2+7\), bagian ganjil \(x^3-2x\).
48. Bagian genap \(x^4+8\), bagian ganjil \(2x^3-x\).
49. Derajat 4, koefisien utama 1.
50. Derajat 5, koefisien utama 2.
51. Derajat 6, koefisien utama 3.
52. Derajat 7, koefisien utama 4.
53. Derajat 4, koefisien utama 5.
54. Derajat 5, koefisien utama 1.
55. Derajat 6, koefisien utama 2.
56. Derajat 7, koefisien utama 3.
57. Derajat 4, koefisien utama 4.
58. Derajat 5, koefisien utama 5.
59. Derajat 6, koefisien utama 1.
60. Derajat 7, koefisien utama 2.
61. \(f(c)=0\); faktor \((x-(-6))(x^2+2x-1)\).
62. \(f(c)=0\); faktor \((x-(-5))(2x^2+x)\).
63. \(f(c)=0\); faktor \((x-(-4))(3x^2+1)\).
64. \(f(c)=0\); faktor \((x-(-3))(x^2+2x+2)\).
65. \(f(c)=0\); faktor \((x-(-2))(2x^2+x-1)\).
66. \(f(c)=0\); faktor \((x-(-1))(3x^2)\).
67. \(f(c)=0\); faktor \((x-(0))(x^2+2x+1)\).
68. \(f(c)=0\); faktor \((x-(1))(2x^2+x+2)\).
69. \(f(c)=0\); faktor \((x-(2))(3x^2-1)\).
70. \(f(c)=0\); faktor \((x-(3))(x^2+2x)\).
71. \(f(c)=0\); faktor \((x-(4))(2x^2+x+1)\).
72. \(f(c)=0\); faktor \((x-(5))(3x^2+2)\).
73. Akar \(-6,2\); faktor \(1(x-(-6))(x-(2))\).
74. Akar \(-5,3\); faktor \(2(x-(-5))(x-(3))\).
75. Akar \(-4,4\); faktor \(3(x-(-4))(x-(4))\).
76. Akar \(-3,5\); faktor \(4(x-(-3))(x-(5))\).
77. Akar \(-2,6\); faktor \(1(x-(-2))(x-(6))\).
78. Akar \(-1,2\); faktor \(2(x-(-1))(x-(2))\).
79. Akar \(0,3\); faktor \(3(x-(0))(x-(3))\).
80. Akar \(1,4\); faktor \(4(x-(1))(x-(4))\).
81. Akar \(2,5\); faktor \(1(x-(2))(x-(5))\).
82. Akar \(3,6\); faktor \(2(x-(3))(x-(6))\).
83. Akar \(4,2\); faktor \(3(x-(4))(x-(2))\).
84. Akar \(5,3\); faktor \(4(x-(5))(x-(3))\).
85. \(q=4x^2+8x+15,r=28\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
86. \(q=3x^2-x+4,r=6\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
87. \(q=4x,r=-5x\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
88. \(q=3x^2+2x+3,r=2x+4\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
89. \(q=4x+4,r=-x-2\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
90. \(q=3x^2-4x+8,r=-10x+14\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
91. \(q=4,r=-x-4\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
92. \(q=3x-1,r=4x^2-4x+9\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
93. \(q=4,r=-x+10\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
94. \(q=3x^2-x+16,r=-7x+90\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
95. \(q=4x^2-8x+15,r=-22\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
96. \(q=x^3-2/3x^2+5/9x+4/27,r=320/27\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
97. \(q=x^2-3/2x+2,r=-2\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
98. \(q=3,r=-x^3+4x^2-x+11\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
99. \(q=4,r=19x+12\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
100. \(q=3x+5,r=11x^2+2x+16\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
101. \(q=4x^2+8x+15,r=44\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
102. \(q=3x^2-x+4,r=-x+22\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
103. \(q=4x,r=-5x+16\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
104. \(q=3x^2+2x+3,r=x+20\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
105. \(q=4x+4,r=-x+14\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
106. \(q=3x^2-4x+8,r=-11x+30\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
107. \(q=4,r=-x+12\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
108. \(q=3x-1,r=4x^2-5x+25\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
109. \(q=4,r=-x+26\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
110. \(q=3x^2-x+16,r=-3x+106\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
111. \(q=4x^2-8x+15,r=-6\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
112. \(q=x^3-2/3x^2+5/9x-5/27,r=761/27\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
113. \(q=x^2-3/2x+2,r=14\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
114. \(q=3,r=-x^3+4x^2-2x+27\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
115. \(q=4,r=19x+28\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
116. \(q=3x+5,r=11x^2+x+32\); periksa \(f=qg+r\), sisa nol atau berderajat lebih kecil daripada pembagi.
117. \(r=f(-2)=-38, q=3x^2-8x+17\).
118. \(r=f(-1)=-9, q=3x^2-5x+6\).
119. \(r=f(0)=-2, q=3x^2-2x+1\).
120. \(r=f(1)=1, q=3x^2+x+2\).
121. \(r=f(2)=18, q=3x^2+4x+9\).
122. \(r=f(-2)=-33, q=3x^2-8x+17\).
123. \(r=f(-1)=-4, q=3x^2-5x+6\).
124. \(r=f(0)=3, q=3x^2-2x+1\).
125. \(r=f(1)=6, q=3x^2+x+2\).
126. \(r=f(2)=23, q=3x^2+4x+9\).
127. \(r=f(-2)=-28, q=3x^2-8x+17\).
128. \(r=f(-1)=1, q=3x^2-5x+6\).
129. \((-2x^2-8x+4)/(x^2+x-6)\); syarat \(x+3\ne 0\) dan \(x-2\ne 0\).
130. \((14x^2+11x-9)/(6x^2+14x+4)\); syarat \(3x+1\ne 0\) dan \(2x+4\ne 0\).
131. \((2x^4+5x^3+x^2+x+4)/(x^2+3x+2)\); syarat \(x+2\ne 0\) dan \(x+1\ne 0\).
132. \((x^4-2x^3+6x^2+x-10)/(3x^3-4x^2+6x-8)\); syarat \(3x-4\ne 0\) dan \(x^2+2\ne 0\).
133. \((x^5+7x^4+x^3+x-7)/(3x^2+13x+4)\); syarat \(x+4\ne 0\) dan \(3x+1\ne 0\).
134. \((x^6+2x^4-x-2)/(x^3+2x)\); syarat \(x\ne 0\) dan \(x^2+2\ne 0\).
135. \((2x^4-2x^3-x^2+4x)/(x^3-2x^2)\); syarat \(x^2\ne 0\) dan \(x-2\ne 0\).
136. \((2x^4+7x^3-3x^2+x-9)/(x^3+3x^2+2x+6)\); syarat \(x^2+2\ne 0\) dan \(x+3\ne 0\).
137. \((-2x^2-6x)/(x^2+x-6)\); syarat \(x+3\ne 0\) dan \(x-2\ne 0\).
138. \((14x^2+15x-1)/(6x^2+14x+4)\); syarat \(3x+1\ne 0\) dan \(2x+4\ne 0\).
139. \((2x^4+5x^3+x^2+3x+6)/(x^2+3x+2)\); syarat \(x+2\ne 0\) dan \(x+1\ne 0\).
140. \((x^4-2x^3+8x^2+x-6)/(3x^3-4x^2+6x-8)\); syarat \(3x-4\ne 0\) dan \(x^2+2\ne 0\).
141. \((x^5+7x^4+x^3+7x-5)/(3x^2+13x+4)\); syarat \(x+4\ne 0\) dan \(3x+1\ne 0\).
142. \((x^6+2x^4+2x^2-x+2)/(x^3+2x)\); syarat \(x\ne 0\) dan \(x^2+2\ne 0\).
143. \((2x^4-2x^3-x^2+6x-4)/(x^3-2x^2)\); syarat \(x^2\ne 0\) dan \(x-2\ne 0\).
144. \((2x^4+7x^3-3x^2+3x-3)/(x^3+3x^2+2x+6)\); syarat \(x^2+2\ne 0\) dan \(x+3\ne 0\).
145. Berbentuk V, puncak \((-5,-2)\), kemiringan \(-1,+1\), jangkauan \([-2,\infty )\).
146. Berbentuk V, puncak \((-4,-1)\), kemiringan \(-1,+1\), jangkauan \([-1,\infty )\).
147. Berbentuk V, puncak \((-3,0)\), kemiringan \(-1,+1\), jangkauan \([0,\infty )\).
148. Berbentuk V, puncak \((-2,1)\), kemiringan \(-1,+1\), jangkauan \([1,\infty )\).
149. Berbentuk V, puncak \((-1,-2)\), kemiringan \(-1,+1\), jangkauan \([-2,\infty )\).
150. Berbentuk V, puncak \((0,-1)\), kemiringan \(-1,+1\), jangkauan \([-1,\infty )\).
151. Berbentuk V, puncak \((1,0)\), kemiringan \(-1,+1\), jangkauan \([0,\infty )\).
152. Berbentuk V, puncak \((2,1)\), kemiringan \(-1,+1\), jangkauan \([1,\infty )\).
153. Berbentuk V, puncak \((3,-2)\), kemiringan \(-1,+1\), jangkauan \([-2,\infty )\).
154. Berbentuk V, puncak \((4,-1)\), kemiringan \(-1,+1\), jangkauan \([-1,\infty )\).
155. Akar \(-5,-4\), positif di luar interval antara akar dan negatif di antaranya; puncak \((-9/2,-1/4)\), ordinat potong sumbu y \(20\).
156. Akar \(-4,-2\), positif di luar interval antara akar dan negatif di antaranya; puncak \((-3,-1)\), ordinat potong sumbu y \(8\).
157. Akar \(-3,0\), positif di luar interval antara akar dan negatif di antaranya; puncak \((-3/2,-9/4)\), ordinat potong sumbu y \(0\).
158. Akar \(-2,2\), positif di luar interval antara akar dan negatif di antaranya; puncak \((0,-4)\), ordinat potong sumbu y \(-4\).
159. Akar \(-1,0\), positif di luar interval antara akar dan negatif di antaranya; puncak \((-1/2,-1/4)\), ordinat potong sumbu y \(0\).
160. Akar \(0,2\), positif di luar interval antara akar dan negatif di antaranya; puncak \((1,-1)\), ordinat potong sumbu y \(0\).
161. Akar \(1,4\), positif di luar interval antara akar dan negatif di antaranya; puncak \((5/2,-9/4)\), ordinat potong sumbu y \(4\).
162. Akar \(2,6\), positif di luar interval antara akar dan negatif di antaranya; puncak \((4,-4)\), ordinat potong sumbu y \(12\).
163. Akar \(3,4\), positif di luar interval antara akar dan negatif di antaranya; puncak \((7/2,-1/4)\), ordinat potong sumbu y \(12\).
164. Akar \(4,6\), positif di luar interval antara akar dan negatif di antaranya; puncak \((5,-1)\), ordinat potong sumbu y \(24\).
165. Domain \(x\ne -4\), asimtot \(x=-4,y=-1\). Kedua cabang di atas asimtot horizontal dan simetris terhadap asimtot vertikal.
166. Domain \(x\ne -3\), asimtot \(x=-3,y=0\). Tanda berlawanan relatif terhadap pusat dan masing-masing cabang meningkat.
167. Domain \(x\ne -2\), asimtot \(x=-2,y=1\). Kedua cabang di atas asimtot horizontal dan simetris terhadap asimtot vertikal.
168. Domain \(x\ne -1\), asimtot \(x=-1,y=-1\). Tanda berlawanan relatif terhadap pusat dan masing-masing cabang meningkat.
169. Domain \(x\ne 0\), asimtot \(x=0,y=0\). Kedua cabang di atas asimtot horizontal dan simetris terhadap asimtot vertikal.
170. Domain \(x\ne 1\), asimtot \(x=1,y=1\). Tanda berlawanan relatif terhadap pusat dan masing-masing cabang meningkat.
171. Domain \(x\ne 2\), asimtot \(x=2,y=-1\). Kedua cabang di atas asimtot horizontal dan simetris terhadap asimtot vertikal.
172. Domain \(x\ne 3\), asimtot \(x=3,y=0\). Tanda berlawanan relatif terhadap pusat dan masing-masing cabang meningkat.
173. Domain masing-masing seluruh real dan \([0,\infty )\); hasil masing-masing -4 dan 3.
174. \(5/2\) dan \(-4/3\).
175. Domain \([4,\infty )\); akar penyebut -2 sudah di luar domain.
176. Ya, tiap masukan real mempunyai tepat satu keluaran.
177. Ganjil: \(x,x^3\); genap: \(x^2,\lvert x\rvert \).
178. Keduanya ganjil pada domain masing-masing.
179. Ganjil: sinus, tangen, kotangen; genap: kosinus dan ketiga fungsi kuadrat.
180. Jumlah dan selisih \(f(x)\) dan \(f(-x)\) menentukan kedua bagian secara tunggal.
181. Saat x diganti -x, tanda kedua fungsi ganjil sama-sama terbalik dan kedua fungsi genap tetap.
182. Kalikan tanda masing-masing ketika x diganti -x.
183. Kembangkan \((f(x)+g(x))h(x)\) untuk setiap x; diperoleh \(fh+gh\).
184. Tidak. Faktorkan akar berbeda berturut-turut; derajat sisa menurun.
185. Tidak terdefinisi; jangan disamakan dengan konstanta bukan nol berderajat nol.
186. Jumlah derajat tiga, sehingga salah satu faktor harus linear.
187. Contoh \(x^2+2,x(x^2+2),x^4+2\).
188. Pindahkan \(a_0\) ke ruas lain, lalu keluarkan faktor c pada seluruh suku.
189. Bentuk pertama: n ganjil akar 1, n genap akar ±1. Bentuk kedua: n ganjil akar -1, n genap tidak ada.
190. Kembangkan perkalian; suku-suku tengah saling menghapus.
191. Polinomial selisih mempunyai tak hingga akar. Jika bukan nol, menyalahi batas akar.
192. Derajat sisa berkurang ketat pada setiap tahap.
193. \((q-q')g=r'-r\); derajat kedua ruas bertentangan jika q-q' bukan nol.
194. Grafik pertama nol di kiri dan 2x di kanan; grafik kedua 2x di kiri dan nol di kanan.
195. Kedua grafik sama: -2x di kiri dan nol di kanan.
196. Grafik V dengan puncak \((0,-2)\).
197. Pergeseran ke kanan π; sama dengan negatif fungsi asal.
198. Pergeseran ke kanan π/4; periode 2π dan amplitudo satu tetap.
199. Akar -4,0; puncak \((-2,-4)\); positif di luar interval akar.
200. Puncak \((3,0)\); menyentuh sumbu x dan tidak negatif.
201. Nilai -3 dan 3; garis mendatar dengan ujung kiri tertutup dan ujung kanan terbuka.
202. Kedua grafik sama, bergeser ke atas satu atau ke kiri satu.
203. Fungsi lantai ditambah dua.
204. Keduanya berbentuk gigi gergaji berperiode satu, jangkauan \([0,1)\) dan \((-1,0]\).
205. Pada \([n,n+1)\), \(y=x+n\); kemiringan satu, lompatan satu, tidak periodik.
206. Tidak. Perluasan boleh didefinisikan terpisah.
207. Untuk k>0, positif dan menurun pada x>0. Domain alami penuh memberi fungsi genap dengan x≠0.
208. Akar \((3\pm \sqrt{17})/4\) dan faktor \(2(x-(3+\sqrt{17})/4)(x-(3-\sqrt{17})/4)\).
209. Akar \((1\pm \sqrt{13})/3\); faktor tiga kali hasil kali dua faktor linear berdasarkan akar.
210. \((x-3)^2\), akar berulang.
211. Tidak, karena \(\Delta =1-32<0\).
212. Asimtot \(x=0,y=0\). Grafik pertama bertanda mengikuti x dan cabang menurun, grafik kedua bertanda sebaliknya dan meningkat.
213. Kedua grafik di bawah asimtot horizontal \(y=0\). Asimtot vertikal masing-masing 0 dan 3; simetris terhadap asimtot vertikal.
214. \(f(2)=3,f(-2)=-5\).
215. Contoh domain \(t\in \{0,2,5\}\) dengan \(f(0)=1,f(2)=4,f(5)=9\). Nilai waktu lain tidak diberikan.

## 8. Evaluasi mandiri

Target 20/25. Nyatakan domain dan kodomain, buktikan dengan aturan yang tepat, periksa identitas pembagian dan tandai ujung grafik.

1. Diberikan \(f(x)=1/(x^2-4)\). Tentukan domain dan \(f(3)\).
2. Apakah \(\sqrt[4]\{-16\}\) real? Berapa \(\sqrt[3]\{-27\}\)?
3. Hitung \(f(x)=x^2+\lvert x\rvert \) pada x=-3.
4. Bedakan f dan \(f(x)\).
5. Untuk \(f(x)=x^2+x\), tentukan bagian genap dan ganjil.
6. Jika domain seluruh real, fungsi apa yang genap sekaligus ganjil?
7. Tentukan paritas \(\tan ^2 x\) dan \(\sin  x\).
8. Untuk \(f=5x^4-2x^2+1\), tuliskan daftar koefisien.
9. Jika f,g bukan nol berderajat 3 dan 5, berapa derajat hasil kali?
10. Haruskah polinomial derajat 4 memiliki empat akar real berbeda?
11. Faktorkan \(f=x^3-4x\) dan tentukan akarnya.
12. Faktorkan \(f=x^2-2x-1\) di atas real.
13. Untuk polinomial monik bulat dengan konstanta 6, berikan kandidat akar bulat bukan nol.
14. Tentukan akar real \(x^6+1\) dan \(x^7+1\).
15. Bagilah \(2x^3+x^2+3\) dengan \(x^2+1\).
16. Hitung sisa \(x^3-2x+1\) jika dibagi \(x-2\).
17. Buktikan keunikan pembagian polinomial.
18. Jumlahkan \(1/(x-1)+1/(x+1)\).
19. Sederhanakan \((x^2-9)/(x-3)\).
20. Sketsakan \(y=\lvert x+2\rvert -1\) dan tentukan puncaknya.
21. Sketsakan \(y=(x-1)(x+2)\) serta nyatakan akar dan tanda.
22. Hitung fungsi lantai pada -1.2 dan bagian pecahannya.
23. Tentukan jangkauan dan periode grafik \(\lfloor x\rfloor -x\).
24. Bandingkan grafik \(\cos (x-\pi /4)\) dengan \(\cos  x\).
25. Mengapa representasi polinomial unik di atas bilangan real?

## 9. Pembahasan evaluasi dan audit

1. Domain real kecuali -2 dan 2; \(f(3)=1/5\).
2. Tidak terdefinisi dalam real; -3.
3. 12.
4. f adalah seluruh aturan fungsi, \(f(x)\) adalah nilai pada masukan x.
5. Bagian genap x² dan bagian ganjil x.
6. Hanya fungsi nol.
7. Genap pada domain alaminya; ganjil pada real.
8. Daftar \([5,0,-2,0,1]\); derajat 4.
9. 8.
10. Tidak, misalnya \(x^4+1\) tidak mempunyai akar real.
11. \(x(x-2)(x+2)\), akar -2,0,2.
12. \((x-(1+\sqrt{2}))(x-(1-\sqrt{2}))\).
13. Kandidat ±1,±2,±3,±6; semuanya harus diuji.
14. Tidak ada; -1.
15. \(q=2x+1,r=-2x+2\).
16. \(f(2)=5\).
17. \((q-q')g=r'-r\); derajat bertentangan jika q-q' bukan nol.
18. \(2x/(x^2-1)\), domain mengecualikan ±1.
19. \(x+3\) hanya pada x≠3.
20. Puncak \((-2,-1)\), V membuka ke atas.
21. Akar -2,1; positif di luar interval akar, negatif di antaranya; puncak \((-1/2,-9/4)\).
22. -2; 0.8.
23. Jangkauan \((-1,0]\), periode satu.
24. Bergeser ke kanan π/4; periode dan amplitudo tetap.
25. Selisih kedua polinomial mempunyai tak hingga akar, bertentangan dengan batas akar bila selisih bukan nol.

**Audit:** R1 §§13.1–13.3 hlm. 313–333 dibaca lengkap. Cakupan: definisi fungsi, data dan domain, hukum operasi per titik serta bukti paritas; derajat, teorema faktor melalui pangkat geser, batas akar, keunikan koefisien, akar rasional, kuadrat real dengan akar irasional/berulang/tidak real, keluarga pangkat ±1; pembagian Euclid dengan koefisien rasional eksak, identitas dan teorema sisa, delapan keluarga penjumlahan fungsi rasional; sketsa kebalikan, trigonometri, nilai mutlak, faktor, lantai dan bagian pecahan. Kekeliruan cetak pada hlm. 316, 322 dan 325 diperiksa dan dikoreksi. Contoh serta latihan orisinal. Eksponensial dan logaritma dibahas pada bab berikut.

