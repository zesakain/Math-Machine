# Bab 10.1 A — Sakelar, informasi dan kanal bising

Pada bab sebelumnya kita mempelajari bagaimana keadaan fisik dapat dipakai untuk merealisasikan simbol. Sekarang kita akan menghubungkan gagasan itu dengan aljabar logika dan ukuran informasi.

Pertanyaan kita: ketika satu bagian perangkat mengirim simbol kepada bagian lain, bagaimana kita membedakan fungsi yang dimaksud, informasi yang dibawanya, dan risiko kesalahan?

## PCO10.01 — Relai dan aljabar sakelar dalam dua konvensi

### Sakelar sebagai contoh dua keadaan

Kata relai, dari bahasa Prancis *relais*, berkaitan dengan penerusan. Secara konseptual relai elektromekanik merupakan mekanisme yang dapat mengendalikan perubahan kontak melalui masukan pengendali.

Di sini kita tidak merancang perangkat elektrik nyata. Kita hanya memakai model sakelar ideal yang dapat terbuka atau tertutup.

Apabila suatu jalur mempunyai satu sakelar, ada dua kemungkinan: kontak dapat menghentikan atau memungkinkan hubungan antara dua titik.

Claude Shannon pada 1938 menunjukkan bahwa hubungan sakelar semacam ini dalam model ideal dapat dinyatakan melalui aljabar yang berhubungan dengan logika proposisional.

### Konvensi konduksi

Definisikan $c=1$ bila sakelar tertutup, sehingga secara ideal jalur memungkinkan konduksi. Definisikan $c=0$ bila sakelar terbuka.

Istilah konduksi berasal dari Latin *conducere*, membawa bersama. Dalam contoh ini ia berarti jalur dapat meneruskan hubungan yang dimaksud.

Dua sakelar seri, artinya terletak berurutan pada satu jalur, memungkinkan konduksi hanya jika keduanya tertutup.

```math
C_{\rm seri}=c_1\land c_2.
```

Dua sakelar paralel, artinya keduanya membentuk jalur alternatif antara titik awal dan akhir, memungkinkan konduksi jika setidaknya satu jalur tertutup.

```math
C_{\rm paralel}=c_1\lor c_2.
```

| $c_1$ | $c_2$ | Seri | Paralel |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

AND dan OR adalah operasi logis; mereka bukan penjumlahan atau perkalian aritmetika biasa atas semua bilangan.

### Konvensi hambatan Shannon

Pada makalah Shannon, kode yang dipilih justru bernilai 1 ketika jalur terbuka dan 0 ketika tertutup. Ia menyebut variabel ini *hindrance*, atau hambatan dalam pengertian logis dua nilai.

Kita akan menamakannya $h$.

```math
h=1-c.
```

Dengan konvensi ini, rangkaian seri terhambat bila setidaknya salah satu kontak terbuka. Maka:

```math
H_{\rm seri}=h_1\lor h_2.
```

Rangkaian paralel terhambat hanya bila kedua jalur terbuka:

```math
H_{\rm paralel}=h_1\land h_2.
```

| $h_1$ | $h_2$ | Seri terhambat | Paralel terhambat |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 |

Mengapa tabel yang satu tampak terbalik dari tabel yang lain?

Kita tidak mengubah hubungan fisik jalurnya. Kita hanya mengubah apa yang dimaksud dengan bit 1.

### Hubungan kedua konvensi

Untuk seri, gunakan hukum De Morgan:

```math
\begin{aligned}
H_{\rm seri}
&=\neg C_{\rm seri}\\
&=\neg(c_1\land c_2)\\
&=(\neg c_1)\lor(\neg c_2)\\
&=h_1\lor h_2.
\end{aligned}
```

Dengan cara sama untuk paralel:

```math
H_{\rm paralel}
=\neg(c_1\lor c_2)
=h_1\land h_2.
```

Jadi kita dapat berpindah konvensi secara konsisten.

Kesalahan yang harus dihindari: mengambil arti 1 dari konvensi konduksi, tetapi menggunakan rumus seri dari konvensi hambatan.

### Analisis rancangan ideal

Anggap dua jalur paralel mempunyai kondisi konduksi masing-masing $a\land b$ dan $a\land\neg b$.

Kondisi konduksi keseluruhan adalah:

```math
F=(a\land b)\lor(a\land\neg b).
```

Dengan distributivitas Boolean:

```math
F=a\land(b\lor\neg b)=a.
```

Artinya, pada tingkat ideal, hubungan gabungan dapat diganti oleh sakelar yang dikendalikan a saja.

Kita bisa memeriksa setiap kasus: jika a=0, kedua jalur tidak memungkinkan konduksi; jika a=1, setidaknya salah satu kondisi b atau negasi b terpenuhi.

Dalam analisis semacam ini, kita telah membuktikan kesetaraan logis. Belum ada bukti bahwa rancangan fisik yang berbeda mempunyai laju perubahan, daya tahan, waktu tunggu, atau energi yang sama.

### Sintesis berdasarkan tabel

Sintesis berasal dari Yunani *syntithenai*, menyatukan atau menyusun.

Sintesis logis berawal dari perilaku yang diminta, lalu mencari operasi yang merealisasikannya.

Misalkan kita ingin keluaran konduksi 1 ketika tepat satu dari dua masukan aktif.

Dua keadaan yang memberi 1 adalah $(0,1)$ dan $(1,0)$.

Gabungkan kedua syarat:

```math
F=(\neg a\land b)\lor(a\land\neg b).
```

Inilah XOR.

Pada aljabar sakelar ideal, dua suku AND dapat dipandang sebagai dua jalur alternatif yang masing-masing memiliki dua kondisi seri.

Sekali lagi kita hanya memberikan konstruksi simbolik. Kita tidak membahas hubungan kabel, parameter elektronika, atau desain relai nyata.

### Ekspansi Shannon dan bentuk dual

Shannon pada Bagian II reprint hlm. 475–476 menunjukkan cara menyusun suatu fungsi Boolean dengan memisahkan dua kemungkinan satu variabel. Teknik ini dikenal sebagai ekspansi Shannon.

Untuk fungsi $f(x,\mathbf z)$ dengan satu bit x dan gabungan variabel lain $\mathbf z$, definisikan dua fungsi:

```math
f_0(\mathbf z)=f(0,\mathbf z),\qquad
f_1(\mathbf z)=f(1,\mathbf z).
```

Kita dapat menyusun f dalam bentuk jumlah hasil kali Boolean:

```math
f(x,\mathbf z)
=(\neg x\land f_0(\mathbf z))\lor(x\land f_1(\mathbf z)).
```

Buktikan berdasarkan dua kemungkinan x.

- Jika x=0, suku pertama menjadi $f_0$ dan suku kedua menjadi 0. Hasilnya $f_0$.
- Jika x=1, suku pertama menjadi 0 dan suku kedua menjadi $f_1$. Hasilnya $f_1$.

Jadi identitas berlaku untuk seluruh nilai x dan seluruh masukan lain yang sah.

Bentuk dualnya adalah hasil kali jumlah Boolean:

```math
f(x,\mathbf z)
=(x\lor f_0(\mathbf z))\land(\neg x\lor f_1(\mathbf z)).
```

Jika x=0, faktor pertama bernilai $f_0$ dan faktor kedua bernilai 1. Jika x=1, faktor pertama bernilai 1 dan faktor kedua bernilai $f_1$. Hasilnya sama dengan fungsi f di kedua kasus.

Jumlah dan hasil kali di sini berarti OR dan AND, bukan operasi aritmetika biasa.

Ekspansi dapat diulang terhadap variabel lain hingga tersisa nilai 0 atau 1. Bentuk pertama menghasilkan jumlah hasil kali (SOP, *sum of products*); bentuk dual menghasilkan hasil kali jumlah (POS, *product of sums*).

Dalam konvensi konduksi yang kita gunakan di sini, kedua bentuk logis dapat dianalisis sebagai organisasi jalur ideal. Jika memakai kode hambatan Shannon, lakukan penukaran arti kode dan operasi seperti pada pembahasan sebelumnya.

### Contoh sintesis dua bentuk

Kita menginginkan fungsi yang memilih c ketika a=0, dan memilih b ketika a=1.

```math
f(0,b,c)=c,\qquad f(1,b,c)=b.
```

Gunakan ekspansi Shannon untuk variabel a:

```math
f(a,b,c)=(\neg a\land c)\lor(a\land b).
```

Gunakan bentuk dual:

```math
f(a,b,c)=(a\lor c)\land(\neg a\lor b).
```

Misalnya a=0, b=0, c=1. Bentuk pertama memberi 1 dari suku $\neg a\land c$. Bentuk dual memberi $(0\lor1)\land(1\lor0)=1$.

Untuk a=1, b=0, c=1, kedua bentuk memberi 0.

Bukti berdasarkan dua kemungkinan a sudah mencakup seluruh delapan kombinasi. Kita tidak boleh menyimpulkan bentuk mana yang terbaik secara fisik hanya karena keduanya identik secara logis.

### Kesetaraan dan batas model

Shannon menganalisis bagaimana hubungan seri-paralel dapat ditulis dan dimanipulasi melalui aljabar logika. Makna matematis temuan ini sangat penting: suatu kebutuhan fungsi yang dinyatakan dalam simbol dapat menjadi dasar analisis dan sintesis mekanisme.

Akan tetapi, model sederhana mengasumsikan kontak ideal mempunyai dua keadaan yang dapat dibedakan.

Kontak nyata dapat mempunyai waktu perubahan, keadaan sementara, gangguan, aus, atau batas material.

Maka kesetaraan tabel Boolean merupakan bagian dari bukti rekayasa, bukan seluruh bukti kemampuan fisik.

## PCO10.02 — Entropi gabungan, bersyarat dan informasi fisik

### Ukuran informasi berbeda dari banyaknya simbol

Di bab awal kita mengenal informasi dari jumlah pilihan. Jika terdapat dua pesan yang sama mungkin, satu pilihan membawa satu bit informasi.

Sekarang anggap peluang tidak selalu sama.

Untuk peristiwa dengan peluang $p>0$, kuantitas kejutan didefinisikan:

```math
I(p)=-\log_2 p.
```

Jika suatu pilihan memiliki peluang $1/8$, kejutan pilihannya 3 bit. Jika peluangnya 1, kejutannya nol.

Istilah kejutan bukan ukuran rasa kaget manusia. Ia adalah ukuran matematis yang bergantung pada peluang dalam model.

Entropi Shannon adalah rata-rata kuantitas kejutan.

```math
H(X)=-\sum_i p_i\log_2 p_i.
```

Untuk peluang nol, kontribusinya didefinisikan nol sesuai limit $-p\log_2 p\to0$ ketika $p\to0$ melalui nilai positif.

Istilah *entropy* berasal dari Yunani yang berkaitan dengan perubahan atau transformasi; diperkenalkan dalam termodinamika dan kemudian digunakan Shannon untuk besaran probabilistik. Hubungan kedua pengertian ini akan dibahas dengan asumsi fisik yang tepat, bukan dianggap identik secara otomatis.

Satuan bit berasal dari singkatan *binary digit*. Shannon mengatribusikan istilah bit kepada John W. Tukey dalam Pendahuluan makalah 1948.

### Mengapa memilih bentuk entropi tersebut?

Pada §6 makalah 1948 Shannon mengusulkan tiga sifat dasar yang perlu dipenuhi ukuran ketidakpastian rata-rata.

1. Ukuran berubah kontinu ketika peluang berubah.
2. Jika semua n hasil sama mungkin, ukuran bertambah ketika n bertambah.
3. Jika pilihan dipecah menjadi dua tahap, jumlah ketidakpastian harus dapat diuraikan menjadi ketidakpastian pilihan kelompok, ditambah rata-rata ketidakpastian pilihan di dalam kelompok.

Sifat pertama cocok dengan fungsi $-p\log_2p$ karena kontribusinya memiliki limit nol pada p menuju nol dari kanan. Untuk sifat kedua, distribusi seragam menghasilkan:

```math
H(1/n,\ldots,1/n)
=-n\frac1n\log_2\frac1n
=\log_2n.
```

Logaritma tersebut meningkat ketika n bertambah.

Sifat ketiga akan terlihat melalui aturan rantai pada bagian berikutnya. Shannon membuktikan bahwa syarat-syarat yang dirumuskannya menentukan bentuk entropi hingga pilihan konstanta/satuan yang positif. Kita belum membuktikan teorema karakterisasi lengkap itu di sini; kita akan memeriksa mengapa fungsi entropi memenuhi sifat pengelompokan.

### Dua bit tidak selalu membawa dua bit ketidakpastian

Misalkan X dan Y adalah bit adil yang saling bebas.

Masing-masing mempunyai dua hasil sama mungkin. Pasangan keduanya mempunyai empat hasil sama mungkin.

```math
H(X)=1,\quad H(Y)=1,\quad H(X,Y)=2.
```

Sekarang misalkan X merupakan bit adil dan Y=X.

Pasangan kemungkinan hanya $(0,0)$ dan $(1,1)$, masing-masing berpeluang setengah.

```math
H(X,Y)=1.
```

Walaupun pembawa menggunakan dua posisi bit, jumlah ketidakpastian pasangan hanya satu bit.

Jadi kapasitas penyimpanan berdasarkan jumlah keadaan maksimum harus dibedakan dari entropi distribusi keadaan yang benar-benar diberikan.

### Entropi gabungan

Kata gabungan berarti kita mempertimbangkan pasangan nilai sebagai satu hasil eksperimen.

Misalkan peluang pasangan adalah $p(x,y)$. Maka:

```math
H(X,Y)
=-\sum_x\sum_y p(x,y)\log_2 p(x,y).
```

Contoh baru. Peluang hasil pasangan:

| X | Y | Peluang |
|---:|---:|---:|
| 0 | 0 | 1/2 |
| 0 | 1 | 0 |
| 1 | 0 | 1/4 |
| 1 | 1 | 1/4 |

Hitung entropi gabungan:

```math
\begin{aligned}
H(X,Y)
&=-\frac12\log_2\frac12
-\frac14\log_2\frac14
-\frac14\log_2\frac14\\
&=\frac12+\frac12+\frac12\\
&=\frac32.
\end{aligned}
```

Peluang marginal X adalah $P(X=0)=P(X=1)=1/2$, sehingga $H(X)=1$.

Peluang marginal berarti peluang satu variabel setelah menjumlahkan semua kemungkinan variabel lainnya.

### Entropi bersyarat

Misalkan kita mengetahui X.

Jika X=0, Y pasti 0, sehingga entropi Y dalam kondisi itu nol.

Jika X=1, terdapat peluang setengah bagi Y=0 dan setengah bagi Y=1. Entropinya satu bit.

Maka entropi rata-rata Y dengan X diketahui adalah:

```math
H(Y\mid X)
=\frac12\cdot0+\frac12\cdot1=\frac12.
```

Secara umum:

```math
H(Y\mid X)=\sum_x p(x)H(Y\mid X=x).
```

Ini mengukur ketidakpastian yang tersisa tentang Y setelah mengetahui X.

### Aturan rantai

Untuk pasangan dengan peluang positif, kita mempunyai:

```math
p(x,y)=p(x)p(y\mid x).
```

Mengambil logaritma:

```math
\log_2p(x,y)=\log_2p(x)+\log_2p(y\mid x).
```

Masukkan relasi tersebut ke definisi entropi gabungan. Kelompokkan bagian yang hanya bergantung pada x:

```math
\begin{aligned}
H(X,Y)
&=-\sum_{x,y}p(x,y)\log_2p(x)\\
&\quad-\sum_{x,y}p(x,y)\log_2p(y\mid x)\\
&=H(X)+H(Y\mid X).
\end{aligned}
```

Relasi ini disebut aturan rantai.

Pada contoh sebelumnya:

```math
H(X,Y)=1+\frac12=\frac32.
```

Kita memperoleh nilai yang sama dengan menghitung peluang gabungan langsung.

### Ilustrasi pengelompokan Shannon

Anggap empat hasil A, B, C, D sama mungkin. Sebelum memilih hasil tertentu, kita terlebih dahulu mengidentifikasi kelompoknya: kelompok pertama memuat A, B, C, sedangkan kelompok kedua memuat D saja.

Peluang kelompok pertama $3/4$, kelompok kedua $1/4$. Jika kelompok pertama diketahui, tersisa tiga pilihan sama mungkin. Jika kelompok kedua diketahui, tidak ada lagi ketidakpastian.

Misalkan X adalah hasil lengkap dan G adalah kelompoknya. Karena G ditentukan oleh X, $H(G\mid X)=0$. Terapkan aturan rantai yang baru saja dibuktikan.

```math
\begin{aligned}
H(X)&=H(X,G)\\
&=H(G)+H(X\mid G)\\
&=h_2(1/4)+\frac34\log_2 3+\frac14\cdot0.
\end{aligned}
```

Di sini $h_2(p)$ adalah entropi dua kemungkinan berpangkal peluang p dan $1-p$.

Hitung komponen pertama:

```math
h_2(1/4)
=2-\frac34\log_2 3.
```

Maka jumlah keduanya adalah 2 bit, tepat sama dengan $\log_2 4$ sebelum pengelompokan.

Ini memperlihatkan bahwa pemecahan pilihan menjadi dua tahap tidak mengubah ukuran total apabila peluang yang benar dipertahankan. Ketidakpastian bersyarat harus dirata-ratakan menurut peluang kelompok, bukan sekadar dijumlahkan tanpa bobot.

### Informasi bersama

Informasi bersama atau *mutual information* mengukur berkurangnya ketidakpastian rata-rata satu variabel ketika variabel lain diketahui.

```math
I(X;Y)=H(X)-H(X\mid Y).
```

Dari aturan rantai:

```math
\begin{aligned}
I(X;Y)
&=H(X)+H(Y)-H(X,Y)\\
&=H(Y)-H(Y\mid X).
\end{aligned}
```

Rumus pertama memperlihatkan bahwa informasi bersama simetris: $I(X;Y)=I(Y;X)$.

Apabila X dan Y saling bebas, maka $p(x,y)=p(x)p(y)$, sehingga $H(X,Y)=H(X)+H(Y)$ dan informasi bersama nol.

Jika Y=X, maka setelah Y diketahui, X sudah pasti. Entropi bersyarat nol, dan $I(X;Y)=H(X)$.

### Mengapa informasi bukan sinonim makna?

Pada perangkat nyata, bit dapat membawa pembacaan suhu atau identitas produk. Ia juga dapat menjadi data tanpa referen eksternal yang digunakan untuk menguji algoritma.

Ukuran Shannon sendiri tidak mengukur kebenaran pernyataan atau kekayaan makna pesan.

K17 Bab 14 membahas informasi Shannon, informasi natural yang terkait korelasi, informasi non-natural yang terkait representasi, serta pengertian lainnya.

Sebagai contoh, sinyal alat ukur dapat berkorelasi dengan suatu besaran luar dan karena itu membantu kita memahami keadaan luar. Namun korelasi itu perlu diperiksa tersendiri. Entropi tinggi tidak membuktikan bahwa pembacaan tersebut benar.

Sebaliknya komputasi deterministik dengan masukan yang selalu sama dapat dilakukan walaupun entropi distribusi masukan dalam eksperimen tersebut nol.

### Transformasi deterministik dan kehilangan informasi

Misalkan $Y=f(X)$ dengan fungsi deterministik. Bila X diketahui, Y pasti. Maka $H(Y\mid X)=0$.

Aturan rantai memberi:

```math
\begin{aligned}
H(X,Y)&=H(X),\\
H(X,Y)&=H(Y)+H(X\mid Y).
\end{aligned}
```

Dengan menggabungkan:

```math
H(X)-H(Y)=H(X\mid Y)\ge0.
```

Jadi dalam model ini, transformasi deterministik tidak menaikkan entropi distribusi keluaran dibandingkan masukan.

Jika f injektif pada dukungan distribusi X, mengetahui Y menentukan X, sehingga:

```math
H(X\mid Y)=0,\qquad H(Y)=H(X).
```

Jika dua masukan berpeluang positif bergabung menjadi satu hasil, ketidakpastian tentang masukan dapat tersisa.

Perhatikan batas penting: fungsi yang tidak injektif pada seluruh domain tidak harus mengurangi entropi untuk setiap distribusi. Jika distribusi hanya memakai satu keadaan atau suatu subset yang masih injektif, entropi dapat tetap sama.

Ini akan menjadi dasar memahami perbedaan antara perubahan logis dan kehilangan informasi fisik pada bagian berikutnya.

## PCO10.03 — Kanal bising, redundansi dan batas pengodean

### Sumber, pengirim, kanal dan penerima

Kanal adalah jalur atau medium yang dipakai untuk mengirim sinyal. Model komunikasi Shannon membedakan sumber pesan, pengubah pesan menjadi sinyal, kanal, penerima yang merekonstruksi pesan, dan tujuan.

Gangguan dapat masuk ketika sinyal dikirim.

Dalam contoh matematika, kita dapat mendefinisikan X sebagai bit yang dikirim dan Y sebagai bit yang diterima.

Kanal dinyatakan melalui peluang bersyarat $P(Y=y\mid X=x)$.

Definisi ini tidak harus menjelaskan terlebih dahulu mekanisme gangguan dalam perangkat. Ia merupakan model statistik yang dapat digunakan selama asumsi dan parameternya didukung oleh keadaan yang diteliti.

### Kanal biner simetris

Bayangkan suatu kanal yang membalik bit dengan peluang p, tanpa memihak nilai 0 atau 1. Kanal dengan model itu sering disebut *binary symmetric channel*.

```math
P(Y=1-X\mid X)=p,\qquad
P(Y=X\mid X)=1-p.
```

Ambil X berdistribusi adil. Peluang Y juga adil.

Untuk X=0, penerima menerima 0 dengan peluang $1-p$ dan menerima 1 dengan peluang p. Untuk X=1, kedua kemungkinan bertukar posisi.

Entropi kesalahan biner:

```math
h_2(p)=-p\log_2p-(1-p)\log_2(1-p).
```

Karena X adil dan kanal simetris:

```math
H(Y\mid X)=h_2(p),
\quad
H(Y)=1.
```

Informasi bersama:

```math
I(X;Y)=1-h_2(p).
```

**Contoh.** Jika $p=1/4$:

```math
h_2(1/4)
=-\frac14\log_2\frac14
-\frac34\log_2\frac34
\approx0.8113.
```

Maka $I(X;Y)\approx0.1887$ bit per penggunaan kanal.

Angka ini bukan peluang bahwa satu bit tertentu diterima dengan benar. Peluang benar ialah 0.75. Informasi bersama mengukur jumlah ketidakpastian rata-rata yang berkurang.

### Dua keadaan ekstrem

Jika $p=0$, keluaran selalu sama dengan masukan.

```math
I(X;Y)=1-h_2(0)=1.
```

Jika $p=1/2$, keluaran sama tak terduga bagi setiap masukan.

```math
I(X;Y)=1-h_2(1/2)=0.
```

Jika $p=1$, semua bit dibalik secara pasti. Ini bukan ketidakpastian acak. Penerima yang mengetahui aturan dapat membaliknya lagi, dan informasi bersama kembali 1.

Kasus terakhir menunjukkan bahwa peluang bit berbeda dari nilai asal bukan selalu ukuran hilangnya informasi. Yang penting adalah hubungan statistik dan apakah kondisi tersebut diketahui.

### Redundansi

Kata redundansi berhubungan dengan Latin *redundare*, melimpah. Dalam pengodean, redundansi berarti menggunakan tambahan simbol yang memungkinkan pemeriksaan atau pemulihan pesan.

Anggap kita mengirim sebuah bit x sebanyak tiga kali.

```math
0\longmapsto000,\qquad 1\longmapsto111.
```

Penerima memakai nilai mayoritas.

Jika hanya satu bit berubah, misalnya 111 menjadi 101, nilai mayoritas tetap 1.

Jika dua bit berubah, 111 dapat menjadi 001, sehingga keputusan mayoritas salah.

### Peluang kesalahan kode pengulangan

Asumsikan tiga pemindahan mengalami kesalahan secara saling independen, dengan peluang p yang sama. Asumsikan juga keputusan mayoritas dilakukan sempurna.

Penerima salah jika sedikitnya dua bit dari tiga berubah.

Ada tiga cara tepat dua bit berubah, masing-masing berpeluang $p^2(1-p)$.

Semua tiga bit berubah dengan peluang $p^3$.

Maka:

```math
\begin{aligned}
q&=3p^2(1-p)+p^3\\
&=3p^2-2p^3.
\end{aligned}
```

Untuk $p=0.1$:

```math
q=3(0.1)^2-2(0.1)^3=0.028.
```

Pada model ini peluang kesalahan menurun dari 10% menjadi 2.8%.

Tetapi satu bit informasi sekarang menggunakan tiga transmisi. Laju kode pengulangan adalah satu bit pesan per tiga penggunaan kanal.

### Apa yang terjadi jika gangguan berkorelasi?

Bayangkan ketiga bit selalu terkena satu gangguan bersama. Dengan peluang p, ketiganya dibalik sekaligus, dan dengan peluang $1-p$, ketiganya tidak berubah.

Setiap jalur secara individual masih mempunyai peluang kesalahan p.

Namun penerima mayoritas salah ketika gangguan bersama terjadi, sehingga peluang kesalahan tetap p, bukan $3p^2-2p^3$.

Kita tidak dapat mengalikan peluang seperti pada kasus independen.

Inilah mengapa hasil reliabilitas harus menyebut asumsi korelasi serta cara sistem menangani gangguan bersama.

### Jika pemilih mayoritas juga bisa gagal

Von Neumann pada 1956 mempelajari bagaimana sistem dapat mempunyai reliabilitas yang lebih baik meskipun bagian-bagiannya dapat gagal.

Ambil lagi keputusan mayoritas dengan peluang kesalahan q. Sekarang anggap sebuah komponen terakhir membalik keputusan tersebut dengan peluang $\varepsilon$, independen dari peristiwa kesalahan mayoritas.

Hasil akhir salah dalam dua kasus:

- mayoritas benar, kemudian dibalik;
- mayoritas salah, lalu tidak dibalik.

Jadi:

```math
\begin{aligned}
q_{\rm akhir}
&=(1-q)\varepsilon+q(1-\varepsilon)\\
&=\varepsilon+(1-2\varepsilon)q.
\end{aligned}
```

Jika $q=0.028$ dan $\varepsilon=0.02$:

```math
q_{\rm akhir}
=0.02+0.96(0.028)=0.04688.
```

Redundansi masih memperbaiki peluang kesalahan dibandingkan 0.1 pada contoh ini, tetapi tidak memberi hasil sebaik pemilih mayoritas sempurna.

Jika komponen terakhir mempunyai peluang pembalikan tetap $\varepsilon$, dengan model ini dan $\varepsilon\le1/2$, q akhir tidak bisa lebih kecil daripada $\varepsilon$.

Bukti sederhana: $q\ge0$ sehingga $(1-2\varepsilon)q\ge0$.

Batas tersebut berlaku untuk model satu keluaran yang melewati komponen terakhir tersebut. Kami tidak memperlakukannya sebagai batas universal setiap arsitektur redundan.

### Kapasitas suatu kanal

Kapasitas kanal berbeda dari laju kode tertentu.

Untuk kanal diskret tanpa memori dengan aturan peluang bersyarat tetap, kapasitas adalah maksimum informasi bersama terhadap distribusi masukan:

```math
C=\max_{p_X}I(X;Y).
```

Pada kanal biner simetris, $H(Y\mid X)=h_2(p)$ untuk setiap distribusi masukan. Entropi bit keluaran maksimal 1. Maka:

```math
I(X;Y)\le1-h_2(p).
```

Masukan adil membuat keluaran adil, sehingga batas tersebut tercapai.

Oleh karena itu:

```math
C=1-h_2(p)
```

dalam satuan bit per penggunaan kanal.

Jika kanal digunakan 1000 kali per detik, kapasitas berdasarkan model itu dikalikan 1000 untuk mendapatkan satuan bit per detik, dengan asumsi penggunaan tetap memenuhi model kanal yang dinyatakan.

### Teorema pengodean dan batas yang tidak boleh disalahpahami

Shannon menunjukkan bahwa redundansi dapat disusun dengan jauh lebih baik daripada sekadar mengulang setiap simbol berkali-kali.

Dalam versi modern teorema pengodean kanal diskret tanpa memori, untuk laju di bawah kapasitas, terdapat keluarga kode dengan panjang blok yang bertambah sehingga peluang galat dapat dibuat semakin kecil menurut syarat teorema.

Untuk laju di atas kapasitas, tidak ada keluarga kode dengan galat yang menuju nol dalam model tersebut.

Pernyataan ini bersifat asimtotik. Kata asimtotik berarti perilaku terhadap limit, misalnya ketika panjang blok bertambah.

Ia tidak menjanjikan bahwa sebuah kode pendek tertentu tanpa galat. Ia juga tidak menunjukkan bahwa setiap rancangan pemilih mayoritas mencapai kapasitas, atau bahwa pemulihan bebas memerlukan nol waktu.

Pembuktian lengkap teorema pengodean tidak diajarkan di bab ini. Kita membedakan definisi kapasitas, bukti sederhana kapasitas kanal biner simetris, dan hasil teorema eksistensi yang syaratnya lebih jauh.

### Membedakan tiga ukuran

Untuk kanal ini, kita perlu membedakan:

- peluang simbol salah;
- informasi bersama per penggunaan kanal;
- laju informasi yang diberikan oleh kode tertentu.

Ketiganya tidak memiliki satuan dan peran yang sama.

Dalam desain nyata, pemrosesan tambahan juga menggunakan waktu, penyimpanan, dan sumber daya.

Karena itu memilih redundansi selalu memerlukan tujuan, model gangguan, serta kendala yang dinyatakan jelas.

## Latihan bertahap

### A. Dua konvensi sakelar

1. Dalam konvensi konduksi, berapa nilai kontak tertutup?
2. Dalam konvensi hambatan Shannon, berapa nilai kontak tertutup?
3. Jika $c_1=1,c_2=0$, hitung konduksi seri.
4. Hitung konduksi paralel dari soal 3.
5. Jika $h_1=0,h_2=1$, hitung hambatan seri.
6. Hitung hambatan paralel dari soal 5.
7. Gunakan De Morgan untuk memperoleh hambatan paralel dari konduksi paralel.
8. Sederhanakan $(a\land b)\lor(a\land\neg b)$.
9. Tuliskan kondisi Boolean yang benar ketika kedua sakelar seri tertutup dalam konvensi konduksi.
10. Tuliskan keadaan yang membuat XOR bernilai 1.
11. Mengapa konvensi angka tidak boleh dicampur dalam satu tabel?
12. Apakah kesetaraan logis dua jaringan ideal membuktikan semua biaya fisiknya sama?

### B. Informasi dan entropi

13. Hitung kejutan pilihan berpeluang $1/16$.
14. Hitung kejutan pilihan berpeluang 1.
15. Hitung entropi empat hasil sama mungkin.
16. Untuk bit X dan Y adil dan saling bebas, hitung $H(X,Y)$.
17. Jika X adil dan Y=X, hitung $H(X,Y)$.
18. Dalam keadaan soal 17, hitung $H(Y\mid X)$.
19. Hitung $I(X;Y)$ untuk soal 17.
20. Hitung $I(X;Y)$ untuk soal 16.
21. Jika distribusi gabungan memiliki empat peluang $1/2,1/4,1/4,0$, hitung entropi gabungan.
22. Jika $H(X,Y)=2.5$ dan $H(X)=1$, hitung $H(Y\mid X)$.
23. Jika $H(X)=2,H(Y)=3,H(X,Y)=4$, hitung informasi bersama.
24. Apakah dua posisi bit pasti mempunyai entropi 2?
25. Jika $Y=f(X)$ deterministik, hitung $H(Y\mid X)$.
26. Jika fungsi f injektif pada keadaan dengan peluang positif, bagaimana hubungan $H(X)$ dengan $H(Y)$?
27. Berikan contoh fungsi yang tidak injektif namun tidak mengurangi entropi untuk salah satu distribusi masukan.
28. Mengapa besarnya entropi suatu string tidak otomatis membuktikan kebenaran pesan?

### C. Kanal bising dan redundansi

29. Pada kanal biner simetris dengan masukan adil dan p=0, hitung I.
30. Untuk p=1/2, hitung I.
31. Untuk p=1, hitung I.
32. Tentukan rumus informasi bersama kanal biner simetris masukan adil.
33. Bila $p=1/4$, gunakan hasil contoh untuk menentukan informasi bersama.
34. Beri kode pengulangan tiga untuk bit 0 dan bit 1.
35. Jika kode 111 diterima sebagai 110, berapa keputusan mayoritas?
36. Jika kode 000 diterima sebagai 011, berapa keputusan mayoritas dan apakah benar?
37. Dengan tiga pembalikan independen, berapa jumlah pola tepat dua galat?
38. Turunkan peluang salah mayoritas untuk tiga transmisi dari peluang tepat dua atau tiga galat.
39. Hitung peluang salah mayoritas ketika p=0.2.
40. Hitung peluang salah mayoritas ketika p=0.05.
41. Jika seluruh tiga pembalikan selalu terjadi bersama dengan peluang 0.05, apakah hasil soal 40 masih berlaku?
42. Jika peluang salah mayoritas $q=0.104$ dan pemilih akhir membalik independen dengan peluang 0.01, hitung peluang salah akhir.
43. Berapa laju kode pengulangan tiga dalam bit pesan per penggunaan kanal?
44. Jelaskan mengapa laju kode tertentu berbeda dari kapasitas kanal.
45. Pada kanal biner simetris dengan p=0, berapa kapasitas?
46. Jika kapasitas kanal adalah 0.6 bit per penggunaan dan dapat digunakan 500 kali per detik, hitung kapasitas per detik dalam model.
47. Dapatkah teorema pengodean menjamin setiap kode pendek memberi galat nol?
48. Apakah peluang simbol salah 0.1 berarti informasi bersama pasti 0.9 bit?
49. Mengapa kita perlu menilai reliabilitas pemilih mayoritas itu sendiri?
50. Sebutkan tiga asumsi dalam rumus $3p^2-2p^3$.

## Pembahasan latihan

1. 1.
2. 0.
3. $1\land0=0$.
4. $1\lor0=1$.
5. $0\lor1=1$.
6. $0\land1=0$.
7. $H_{\rm paralel}=\neg(c_1\lor c_2)=(\neg c_1)\land(\neg c_2)=h_1\land h_2$.
8. $a$.
9. $c_1\land c_2=1$; keduanya bernilai 1.
10. $(0,1)$ dan $(1,0)$.
11. Nilai logis 1 bermakna kondisi fisik berlawanan dalam kedua konvensi; operasi seri dan paralel harus sesuai dengan pilihan makna kode.
12. Tidak. Kesamaan logika tidak menyatakan kesamaan waktu respons, energi, ketahanan atau kondisi operasi.
13. 4 bit.
14. 0 bit.
15. $-\sum_{i=1}^4(1/4)\log_2(1/4)=2$ bit.
16. 2 bit.
17. 1 bit.
18. 0 bit.
19. 1 bit.
20. 0 bit.
21. $1.5$ bit.
22. $2.5-1=1.5$ bit.
23. $2+3-4=1$ bit.
24. Tidak. Distribusi dapat hanya memakai sebagian kombinasi atau memberi peluang yang tidak sama pada kombinasi.
25. 0.
26. Entropinya sama, karena mengetahui hasil menentukan masukan pada dukungan distribusi.
27. Misalkan f selalu menghasilkan 0, dan X juga selalu 0; kedua entropi sama-sama 0.
28. Entropi berkaitan dengan distribusi kemungkinan pemilihan pesan, bukan makna atau kebenaran isi pesan.
29. 1 bit per penggunaan.
30. 0.
31. 1 bit per penggunaan, karena transformasi pembalikan pasti dapat diinvers.
32. $1-h_2(p)$.
33. Sekitar 0.1887 bit per penggunaan.
34. 000 dan 111.
35. 1.
36. Mayoritas 1, sehingga salah.
37. Tiga.
38. $3p^2(1-p)+p^3=3p^2-2p^3$.
39. $3(0.04)-2(0.008)=0.104$.
40. $3(0.0025)-2(0.000125)=0.00725$.
41. Tidak. Peluang gagal menjadi 0.05, sebab keputusan salah tepat ketika semuanya dibalik.
42. $0.01+0.98(0.104)=0.11192$.
43. $1/3$.
44. Laju menyatakan jumlah informasi pesan per penggunaan kanal pada metode tertentu; kapasitas adalah maksimum yang ditentukan oleh model kanal.
45. 1 bit per penggunaan.
46. $0.6\cdot500=300$ bit per detik.
47. Tidak. Teorema membahas eksistensi keluarga kode dan perilaku galat pada limit dengan syarat tertentu.
48. Tidak. Informasi bersama bergantung pada model distribusi masukan dan kanal, bukan sekadar satu nilai peluang salah.
49. Kesalahan pemilih dapat membalik keputusan yang awalnya benar dan menjadi batas tambahan reliabilitas sistem.
50. Tiga percobaan mempunyai peluang galat sama, ketiganya saling independen, dan keputusan mayoritas dilakukan tanpa galat tambahan.

## Evaluasi mandiri

Setiap soal bernilai 4 poin dengan alasan dan perhitungan lengkap. Target 32/40.

1. Satu jaringan mempunyai dua jalur paralel. Jalur pertama memerlukan konduksi A dan B, jalur kedua memerlukan A dan negasi B. Sederhanakan total konduksi, kemudian tuliskan total hambatan dalam variabel $h_A=\neg A$.
2. Buktikan hubungan seri dan paralel dalam kedua konvensi melalui hukum De Morgan.
3. Pasangan $(X,Y)$ memiliki peluang $(0,0):1/4$, $(0,1):1/4$, $(1,0):1/2$, $(1,1):0$. Hitung $H(X,Y)$, $H(X)$, dan $H(Y\mid X)$.
4. Untuk distribusi soal 3, tentukan $H(Y)$ dan informasi bersama dalam bentuk eksak dan pendekatan.
5. Buktikan $H(Y)\le H(X)$ untuk transformasi deterministik $Y=f(X)$ dengan aturan rantai. Sebutkan satu kondisi kesamaan.
6. Hitung kapasitas kanal biner simetris dengan p=1/8.
7. Turunkan peluang galat keputusan mayoritas untuk tiga transmisi independen dengan p=0.15. Hitung hasilnya.
8. Untuk soal 7, jika komponen pemilih akhir membalik secara independen dengan peluang 0.02, hitung peluang akhir salah.
9. Tunjukkan contoh gangguan berkorelasi di mana ketiga jalur masing-masing mempunyai peluang kesalahan 0.15 tetapi mayoritas tidak mengurangi galat.
10. Jelaskan perbedaan peluang galat, kapasitas, dan laju kode pengulangan. Mengapa teorema pengodean tidak memberi jaminan galat nol bagi blok pendek?

## Pembahasan evaluasi

**1.** Total konduksi:

```math
C=(A\land B)\lor(A\land\neg B)
=A\land(B\lor\neg B)=A.
```

Total hambatan $\neg C=\neg A=h_A$.

**2.** Karena $h_i=\neg c_i$, pada seri:

```math
H_{\rm seri}=\neg(c_1\land c_2)=h_1\lor h_2.
```

Pada paralel:

```math
H_{\rm paralel}=\neg(c_1\lor c_2)=h_1\land h_2.
```

Jadi perubahan konvensi menukar operasi AND dan OR melalui negasi yang konsisten.

**3.** Entropi gabungan:

```math
H(X,Y)=\frac12+\frac12+\frac12=\frac32.
```

Peluang X=0 dan X=1 sama-sama $1/2$, sehingga $H(X)=1$. Aturan rantai memberi $H(Y\mid X)=1/2$.

**4.** Peluang Y=0 ialah $1/4+1/2=3/4$; Y=1 ialah $1/4$.

```math
H(Y)=-\frac34\log_2\frac34-\frac14\log_2\frac14
\approx0.81128.
```

Informasi bersama:

```math
I(X;Y)=H(Y)-H(Y\mid X)
=h_2(1/4)-\frac12\approx0.31128.
```

**5.** Karena Y ditentukan oleh X, $H(Y\mid X)=0$. Aturan rantai memberi:

```math
H(X)=H(X,Y)=H(Y)+H(X\mid Y).
```

Entropi bersyarat tak negatif, sehingga $H(Y)\le H(X)$. Jika f injektif pada dukungan peluang X, maka $H(X\mid Y)=0$ dan kesamaan terjadi.

**6.** Untuk kanal biner simetris, keluaran bit mempunyai entropi maksimal 1 dan entropi bersyarat $h_2(p)$. Masukan adil membuat keluaran adil, sehingga:

```math
C=1-h_2(1/8)
=1+\frac18\log_2\frac18+\frac78\log_2\frac78
\approx0.45644.
```

**7.** Peluang salah membutuhkan tepat dua atau tiga pembalikan independen.

```math
q=3p^2(1-p)+p^3=3p^2-2p^3.
```

Untuk p=0.15:

```math
q=3(0.0225)-2(0.003375)=0.06075.
```

**8.** Karena komponen akhir membalik keputusan dengan peluang 0.02, ada peluang memperkenalkan kesalahan maupun membetulkan kesalahan secara kebetulan.

```math
q_{\rm akhir}
=0.02+0.96(0.06075)
=0.07832.
```

**9.** Misalkan satu peristiwa bersama terjadi dengan peluang 0.15 dan membalik semua tiga transmisi. Jika peristiwa tidak terjadi, ketiganya benar. Mayoritas salah tepat pada peristiwa bersama itu, jadi peluang salah tetap 0.15. Asumsi independen tidak dipenuhi, sehingga rumus soal 7 tidak berlaku.

**10.** Peluang galat adalah peluang keluaran salah menurut kriteria tertentu. Kapasitas adalah batas maksimum informasi bersama per penggunaan kanal setelah distribusi masukan dipilih. Laju kode pengulangan tiga ialah 1/3 bit pesan per penggunaan kanal. Teorema pengodean memberi hasil asimtotik untuk keluarga kode dengan asumsi model yang tepat; kode pendek tertentu masih dapat mengalami galat.

## Rujukan dan batas cakupan

- K9 Claude E. Shannon, *A Symbolic Analysis of Relay and Switching Circuits*, 1938, Transactions of the AIEE 57, 713–723. [Naskah reprint](https://www.cs.virginia.edu/~evans/greatworks/shannon38.pdf), terutama Bagian II (reprint hlm. 472–476; definisi/postulat, dualitas, De Morgan, dan ekspansi sekitar satu variabel/ekspansi berulang). Konvensi hambatan dan konduksi dibedakan secara eksplisit. Tesis MIT lengkap belum dapat dibaca; tidak ada klaim cakupan seluruh tesis.
- K4 Claude E. Shannon, *A Mathematical Theory of Communication*, Bell System Technical Journal 27 (1948). [Reprint terkoreksi](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=1), Pendahuluan, Part I §6, Part II §§11–13 terutama hlm. 19–22 reprint, ditinjau untuk entropi, hubungan bersyarat, informasi bersama, kanal simetris dan batas pengodean. Pembuktian penuh teorema pengodean tidak diajarkan di sini.
- K12 John von Neumann, *Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components*, 1956. [Salinan teks primer](https://personalpages.manchester.ac.uk/staff/nikolaos.kyparissas/uploads/VonNeumann1956.pdf#page=1), terutama §§VII–VIII reprint hlm. 10–13, untuk model organ gagal independen dan pemilih mayoritas. Rumus di bab ini diturunkan kembali secara elementer; tidak mengklaim pembuktian seluruh konstruksi jaringan reliabel von Neumann.
- K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press 2015, PDF diberikan pengguna, hlm. 225–229 dan 235–239, tentang pembedaan informasi Shannon, makna semantik dan komputasi. K17 Ch14 mengakui kontribusi dasar Andrea Scarantino melalui artikel bersama Piccinini–Scarantino (2011), *Information Processing, Computation, and Cognition*, Journal of Biological Physics 37(1), 1–38; artikel itu tidak ditinjau penuh secara terpisah di sini.

Semua tabel sakelar, distribusi biner, contoh kesalahan berkorelasi dan latihan dikonstruksi baru. Kesetaraan Boolean tidak dijadikan bukti kesetaraan fisik. Transformasi tidak injektif tidak selalu mengurangi entropi untuk semua distribusi. Definisi kapasitas dan teorema pengodean dibatasi pada model yang dinyatakan.
