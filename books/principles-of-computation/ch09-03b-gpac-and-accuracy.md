# Bab 9.3 B — Komputasi analog sebagai pemecahan persamaan

Pada Bab 9.1 kita mengenal integrator, pengali, model galat, dan sistem hibrida.

Kali ini kita meninjau batas sebuah model analog matematis yang penting dalam sejarah komputasi. Kita akan melihat perbedaan antara menghasilkan fungsi secara langsung, mendekati fungsi dengan solusi yang dipilih, dan menghitung fungsi melalui proses yang konvergen.

## PCO09.25 — Program analog, GPAC dan batas aproksimasi

### Dari analogi menjadi operasi

Bayangkan dua sistem yang mempunyai model matematika sama.

Sistem pertama merupakan suatu fenomena yang sedang dipelajari. Sistem kedua dirancang untuk menyerupai fenomena itu.

Bila kedua sistem memenuhi persamaan yang sama, sistem kedua dapat membantu kita memahami sistem pertama. Inilah salah satu bentuk pemodelan analog.

Namun komputer analog dalam pengertian yang lebih khusus memiliki organisasi bagian yang melakukan operasi atas variabel kontinu. Misalnya suatu integrator mengubah variabel masukan menjadi integral dari variabel itu.

Perbedaan tersebut merupakan penekanan penting K17 Bab 12. Tidak setiap model analog mengandung mekanisme integrasi yang dipakai untuk memecahkan persamaan. Demikian pula komputer analog dapat dipakai untuk persoalan matematika murni tanpa merepresentasikan fenomena luar.

### GPAC

GPAC adalah singkatan dari *General Purpose Analog Computer*, komputer analog serbaguna. Dalam matematika komputasi, istilah ini merujuk pada keluarga model formal yang berawal dari penelitian Claude Shannon tentang penganalisis diferensial.

Kata *serbaguna* di sini berarti dapat dikonfigurasi untuk berbagai kelas persamaan, bukan otomatis menjalankan setiap program mesin Turing dalam cara yang sama dengan komputer digital.

Model dasarnya mempunyai sejumlah komponen yang dapat dihubungkan melalui hubungan fungsi.

Sebagai gambaran:

| Komponen ideal | Relasi |
|---|---|
| Konstanta | $y=c$ |
| Penjumlah | $z=x+y$ |
| Pengali | $z=xy$ |
| Integrator waktu | $z(t)=z_0+\int_0^t x(s)\,ds$ |

Pengali konstanta merupakan kasus khusus pengali.

Pada formulasi GPAC formal tertentu, integrator dapat ditulis sebagai integral terhadap variabel lain, bukan hanya terhadap waktu:

```math
w(t)=w_0+\int_0^t u(s)\,dv(s).
```

Apabila $v$ terdiferensialkan kontinu, relasi tersebut menjadi:

```math
w'(t)=u(t)v'(t).
```

Untuk pelajaran dasar kita memakai integrator waktu, yakni $v(t)=t$.

### Mengonfigurasi aturan analog

Perhatikan persamaan nilai awal:

```math
y'(t)=2y(t)+3,\qquad y(0)=1.
```

Rangkaian blok matematika ideal yang merealisasikan persamaan itu dapat diuraikan menjadi:

1. Ambil nilai keluaran $y(t)$.
2. Bentuk dua kali nilai tersebut.
3. Tambahkan 3.
4. Jadikan hasilnya sebagai masukan integrator dengan nilai awal 1.

Dengan kata lain:

```math
y(t)=1+\int_0^t\bigl(2y(s)+3\bigr)\,ds.
```

Kita dapat menyelesaikan persamaan itu melalui kalkulus.

Misalkan $w(t)=y(t)+3/2$. Maka:

```math
w'=2w,\qquad w(0)=\frac52.
```

Hasilnya:

```math
y(t)=\frac52 e^{2t}-\frac32.
```

Periksa nilai awal: $5/2-3/2=1$.

Periksa turunan:

```math
y'(t)=5e^{2t}=2y(t)+3.
```

Jadi blok matematika dan solusi tersebut memenuhi relasi yang sama.

Mengonfigurasi blok untuk persamaan berbeda merupakan salah satu arti pemrograman analog. Kita tidak perlu menyimpan sederet opcode digital pada model ini.

K17 membedakan cara tersebut dari pemrograman lunak digital, yakni penggunaan deretan instruksi yang dikenali dan diproses oleh mekanisme.

Sistem analog dapat mempunyai pengendali digital. Jika demikian, ia termasuk sistem hibrida yang memperoleh kemampuan tertentu dari komponen digitalnya. Tidak tepat menyimpulkan bahwa semua konfigurasi analog otomatis merupakan program digital tersimpan.

### Persamaan diferensial polinomial

Salah satu hubungan penting GPAC formal ialah hubungannya dengan sistem persamaan diferensial polinomial.

Ambil vektor keadaan:

```math
\mathbf y(t)=(y_1(t),y_2(t)).
```

Definisikan sistem:

```math
\begin{aligned}
y_1'&=y_2,\\
y_2'&=-2y_1+3y_1y_2.
\end{aligned}
```

Ruas kanan masing-masing persamaan merupakan polinomial dari variabel keadaan.

Secara lebih umum, kita tulis:

```math
\mathbf y'(t)=P(\mathbf y(t)),
\qquad
\mathbf y(0)=\mathbf c,
```

dengan $P$ vektor polinomial dan $\mathbf c$ keadaan awal.

Karena penjumlahan dan perkalian memungkinkan pembentukan ruas kanan polinomial, dan integrator menghubungkan turunan dengan perubahan keadaan, kita dapat memahami bagaimana model GPAC ideal berkaitan dengan persamaan seperti ini.

Namun contoh ini baru menunjukkan cara memformulasikan persamaan. Kita belum membuktikan setiap konstruksi mempunyai solusi global, ketunggalan pada setiap jenis persamaan implisit, atau dapat direalisasikan dalam batas fisik tertentu.

Misalnya persamaan $y'=y^2$, $y(0)=1$ mempunyai solusi:

```math
y(t)=\frac1{1-t},
```

pada interval yang memuat 0 dan tidak melewati 1. Ketika $t\to1$ dari kiri, nilai membesar tanpa batas.

Walaupun ruas kanannya polinomial, solusi tidak tersedia sebagai nilai real berhingga pada seluruh waktu positif.

### Diferensial-aljabar

Istilah diferensial-aljabar menggabungkan hubungan polinomial dengan turunan fungsi.

Sebuah fungsi disebut diferensial-aljabar jika, pada domain dan asumsi teori yang ditentukan, ia memenuhi relasi polinomial tidak nol yang melibatkan fungsi serta sejumlah turunannya.

Dalam formulasi yang dipakai K17, bentuknya:

```math
P(y,y',\ldots,y^{(n)})=0.
```

K17 memakai koefisien bilangan bulat dalam pemaparan kelas tersebut. Ada formulasi lebih umum yang melibatkan variabel bebas atau medan koefisien lain; pilihan definisi harus ditentukan sebelum membandingkan teorema.

**Contoh 1.** Fungsi $y=e^{3t}$ memenuhi:

```math
y'-3y=0.
```

Polinomial yang relevan adalah $P(Y,Z)=Z-3Y$.

**Contoh 2.** Fungsi $y=\sin(2t)$ memenuhi:

```math
y''+4y=0.
```

Sistem polinomial orde pertama dapat dibentuk dengan menambahkan variabel $v=y'$.

```math
y'=v,\qquad v'=-4y.
```

Kondisi awal yang cocok ialah $y(0)=0,v(0)=2$.

**Contoh 3.** Fungsi $y(t)=t^4$ memenuhi $y^{(5)}=0$.

Contoh itu memperlihatkan bagaimana fungsi sederhana memenuhi relasi diferensial-aljabar.

K17 hlm. 203–204 merujuk penelitian Shannon dan Pour-El yang mengaitkan fungsi yang dihasilkan GPAC tradisional dengan kelas fungsi diferensial-aljabar. Pernyataan ini memerlukan definisi GPAC, keteraturan, wilayah solusi, dan syarat determinasi yang tepat.

Kita tidak memperlakukan relasi polinomial implisit yang sebarang sebagai program deterministik yang sudah lengkap. Sebagai contoh:

```math
(y')^2-1=0
```

dengan $y(0)=0$ memungkinkan dua solusi mulus berbeda, $y(t)=t$ dan $y(t)=-t$.

Satu kondisi awal itu belum memilih solusi unik. Untuk menghasilkan fungsi yang ditentukan, diperlukan syarat atau realisasi yang memilih cabangnya.

### Menghasilkan, mendekati dan menghitung

Ada tiga klaim yang penting untuk dibedakan.

**Menghasilkan secara langsung:** keadaan keluaran pada waktu yang sesuai sama dengan nilai fungsi yang ditentukan model.

**Mendekati dengan solusi:** suatu fungsi target dapat didekati dalam batas galat melalui solusi persamaan yang dipilih.

**Menghitung melalui konvergensi:** mekanisme mempunyai prosedur yang memberikan pendekatan, disertai syarat bahwa ketelitian yang diminta akhirnya dicapai dan dapat ditentukan secara efektif.

Perhatikan contoh pendekatan sederhana:

```math
a_n=\frac{1}{n+1}.
```

Barisan mendekati nol. Kita dapat menentukan jaminan ketelitian.

Untuk memperoleh $\lvert a_n\rvert\le 0.001$, cukup mengambil $n\ge999$.

Jaminan tersebut lebih informatif daripada menyatakan barisan "akhirnya dekat dengan nol" tanpa memberi cara mengetahui kapan.

Dalam analisis komputabel, bilangan real disebut komputabel jika terdapat prosedur efektif yang menghasilkan pendekatan rasional dengan batas galat yang dapat diminta. Salah satu bentuk:

```math
\lvert r_n-x\rvert\le 2^{-n}.
```

Ini bukan kemampuan mencetak seluruh digit bilangan real dalam waktu berhingga. Untuk setiap ketelitian n yang diberikan, prosedur mengeluarkan pendekatan dengan jaminan ketelitian.

### Pendekatan universal bukan universalisme fisik

K17 merujuk persamaan diferensial-aljabar universal: untuk fungsi kontinu yang diberikan, terdapat solusi yang mendekatinya menurut kriteria ketelitian tertentu. Bab tersebut juga menyebut hasil penelitian Duffin dan Boshernitzan terkait penghasil fungsi dengan sedikit integrator.

Namun pernyataan keberadaan solusi berbeda dari kemampuan menemukan kondisi awal solusi secara efektif dari setiap deskripsi target yang mungkin, terutama bila deskripsinya dapat membawa informasi tidak komputabel.

Ia juga berbeda dari kemampuan menyimpan kondisi awal dengan ketelitian tak berhingga dan membaca keluaran sembarang banyak digit.

Sebagai contoh, untuk setiap real $a$ terdapat solusi konstan persamaan $y'=0$ dengan $y(0)=a$. Secara matematika, kita dapat memilih a dari semua bilangan real.

Tetapi dari fakta tersebut kita tidak boleh menyimpulkan bahwa setiap a merupakan bilangan komputabel. Keberadaan solusi tidak memberi prosedur efektif untuk menghasilkan pendekatan a.

### Simulasi digital dengan syarat yang tepat

K17 hlm. 204 membahas hasil Lee Rubel tahun 1989 tentang simulasi digital bagi GPAC.

Penting untuk memperhatikan batas yang disebutkan oleh sumber primer. Rubel menyatakan hasil bagi keluaran analitik GPAC kelas $C^\infty$ di bawah hipotesis determinisme. Ia juga membahas kesulitan yang timbul pada sistem diferensial-aljabar singular.

Istilah analitik berarti secara lokal fungsi dapat dinyatakan melalui deret pangkat konvergen yang sesuai dengan fungsi tersebut. Notasi $C^\infty$ berarti turunan tersedia dan kontinu untuk semua orde yang berhingga.

Kita tidak menggeneralisasikan hasil Rubel menjadi teorema untuk semua persamaan diferensial, semua data awal real, atau semua sistem fisik.

Penelitian Bournez, Campagnolo, Graça, dan Hainry tahun 2007 memberi pembedaan lain. Mereka menunjukkan keterkaitan yang lebih kuat antara GPAC dengan analisis komputabel ketika mode komputasi GPAC diperluas dari penghasilan fungsi secara waktu nyata menuju komputasi konvergen, dalam kerangka dan hipotesis tertentu pada interval kompak komputabel.

Fungsi Gamma Euler merupakan contoh penting: fungsi ini tidak dapat dihasilkan oleh GPAC Shannon dalam pengertian klasik tertentu, tetapi dapat dihitung dalam model GPAC konvergen yang dimaksud penelitian tersebut.

Jadi kemampuan dua model harus dibandingkan setelah arti "menghitung" dan "menghasilkan" disepakati.

Bab ini tidak membuktikan teorema-teorema tingkat lanjut tersebut. Kita menggunakannya untuk menghindari kesimpulan yang terlalu kuat dari klasifikasi historis.

### Batas fisik tetap berlaku

Untuk persamaan $y'=2y+3$ tadi, misalkan perangkat analog fiktif hanya dapat merepresentasikan nilai antara -20 dan 20.

Solusi pada $t=1$:

```math
y(1)=\frac52e^2-\frac32\approx16.97.
```

Nilai itu masih berada dalam rentang yang ditentukan.

Tetapi pada $t=2$:

```math
y(2)=\frac52e^4-\frac32\approx135.00,
```

yang melampaui rentang.

Ini menunjukkan bahwa solusi formal dapat benar dan konfigurasi matematis dapat tepat, sementara perangkat dengan representasi fisik tertentu tidak dapat melanjutkan realisasi tanpa perubahan skala atau kondisi.

Meningkatkan skala dapat memperluas rentang, tetapi mengubah pengaruh galat pengukuran terhadap nilai yang direkonstruksi.

Ketelitian, keterjangkauan keadaan dan durasi operasi perlu dianalisis terpisah dari komputabilitas formal.

## Latihan bertahap

1. Uraikan kepanjangan GPAC serta tujuan modelnya.
2. Apa perbedaan model analog suatu fenomena dan komputer analog dalam arti khusus K17?
3. Sebutkan empat komponen ideal GPAC yang dibahas.
4. Jika masukan integrator adalah 4 dan keadaan awal 2, tentukan keluarannya sebagai fungsi waktu.
5. Jika $v(t)=t$ dalam relasi $w'=uv'$, sederhanakan ruas kanan.
6. Tuliskan relasi integral untuk $y'=3y-1$ dengan $y(0)=2$.
7. Periksa apakah $y(t)=2e^{4t}$ memenuhi $y'=4y,y(0)=2$.
8. Tuliskan sistem orde pertama dari $y''=-9y$.
9. Pilih kondisi awal agar $y=\cos(3t)$ memenuhi sistem soal 8.
10. Apakah $y_1'=y_1^2+y_2$, $y_2'=y_1y_2$ merupakan sistem polinomial?
11. Jika $y(t)=1/(2-t)$, hitung turunannya dan identifikasi persamaan diferensial yang dipenuhi.
12. Apakah solusi soal 11 tersedia sebagai nilai real berhingga pada $t=2$?
13. Beri relasi diferensial-aljabar yang dipenuhi $y=e^{-2t}$.
14. Beri relasi diferensial-aljabar yang dipenuhi $y=\cos(5t)$.
15. Beri relasi diferensial-aljabar yang dipenuhi $y=t^3$.
16. Untuk $(y')^2=1,y(0)=0$, beri dua solusi mulus berbeda.
17. Mengapa adanya dua solusi pada soal 16 menunjukkan perlunya syarat tambahan untuk menghasilkan solusi tertentu?
18. Untuk $a_n=1/(n+1)$, berapa nilai n terkecil yang menjamin $a_n\le0.01$?
19. Jika batas galat yang dijamin adalah $2^{-10}$, berapa nilainya sebagai pecahan?
20. Apakah eksistensi semua solusi konstan $y'=0,y(0)=a$ menunjukkan semua bilangan real komputabel?
21. Mengapa prediksi bahwa suatu GPAC dapat menghasilkan fungsi langsung berbeda dengan klaim bahwa model GPAC konvergen dapat menghitung fungsi tersebut?
22. Apakah hasil Rubel membuktikan setiap model fisik dapat disimulasikan digital dengan ketelitian bebas?
23. Pada model rentang keluaran $[-10,10]$, periksa apakah nilai solusi $y(t)=2e^t$ berada dalam rentang di $t=0$ dan $t=2$.
24. Jika ketelitian pengukuran tetap, mengapa memperbesar skala nilai masalah per satuan fisik dapat memperbesar galat rekonstruksi?
25. Jelaskan perbedaan sifat matematika komputabel dan pelaksanaan nyata pada perangkat dengan waktu serta energi terbatas.

## Pembahasan latihan

1. General Purpose Analog Computer, model formal komputer analog serbaguna yang menghubungkan operasi ideal atas variabel kontinu untuk merealisasikan hubungan matematis.
2. Model analog dapat sekadar mempunyai dinamika yang menyerupai sistem target. Komputer analog khusus mengorganisasi operasi pemrosesan seperti integrasi untuk memecahkan hubungan yang ditentukan.
3. konstanta, penjumlah, pengali, integrator.
4. $y(t)=2+4t$.
5. Karena $v'=1$, maka $w'=u$.
6. $y(t)=2+\int_0^t(3y(s)-1)\,ds$.
7. Ya. $y'=8e^{4t}=4y$ dan $y(0)=2$.
8. Ambil $v=y'$, sehingga $y'=v,v'=-9y$.
9. $y(0)=1,v(0)=0$.
10. Ya. Kedua ruas kanan adalah polinomial atas $y_1,y_2$.
11. $y'(t)=(2-t)^{-2}=y^2$.
12. Tidak. Penyebut bernilai nol; fungsi tidak terdefinisi.
13. $y'+2y=0$.
14. $y''+25y=0$.
15. $y^{(4)}=0$.
16. $y(t)=t$ dan $y(t)=-t$. Turunannya masing-masing 1 dan -1; keduanya memenuhi persamaan serta kondisi awal.
17. Relasi implisit dan kondisi awal yang tersedia belum menentukan pilihan unik. Realisasi atau syarat tambahan harus memilih satu perilaku.
18. $n+1\ge100$ sehingga $n\ge99$. Nilai terkecil 99.
19. $1/1024$.
20. Tidak. Menetapkan konstanta real dalam persamaan bukan prosedur efektif yang menghitung semua pendekatan rasionalnya.
21. Penghasilan langsung meminta keluaran memenuhi fungsi pada waktu yang sesuai. Komputasi konvergen memberi proses yang mencapai pendekatan di bawah syarat ketelitian, waktu, dan determinasi model.
22. Tidak. Hasil primer mempunyai hipotesis determinisme dan jenis keluaran tertentu; tidak mencakup setiap sistem fisik.
23. $y(0)=2$ ada dalam rentang, sedangkan $y(2)=2e^2\approx14.78$ berada di luar rentang.
24. Galat fisik yang sama dikalikan dengan faktor skala lebih besar ketika dikembalikan ke satuan masalah.
25. Komputabilitas formal berkaitan dengan adanya prosedur yang memenuhi definisinya. Realisasi aktual juga bergantung pada rentang, energi, ketelitian, durasi operasi dan ketersediaan komponen.

## Evaluasi mandiri

Setiap soal bernilai 4 poin jika alasan dan langkah benar. Target awal 20 dari 24.

1. Gunakan relasi integrator untuk menjelaskan bagaimana blok ideal mewujudkan $y'=-3y+6$ dengan $y(0)=4$. Tentukan solusi dan verifikasi.
2. Susun sistem polinomial orde pertama bagi $y''=-16y$ dan beri kondisi awal yang menghasilkan $y=\sin(4t)$.
3. Tunjukkan bahwa $y'=y^2,y(0)=2$ tidak mempunyai solusi real berhingga yang ditulis oleh cabang awalnya pada seluruh $t\ge0$. Tentukan titik singularnya.
4. Jelaskan secara matematis mengapa relasi $(y')^2=4,y(0)=0$ belum menentukan solusi mulus unik.
5. Andaikan prosedur menghasilkan $r_n$ dengan $\lvert r_n-x\rvert\le2^{-n}$. Berapa n bulat terkecil yang menjamin galat tidak melebihi $0.01$? Jelaskan mengapa bentuk jaminan ini berbeda dari sekadar keberadaan solusi konvergen.
6. Jelaskan tiga perbedaan: GPAC menghasilkan langsung versus komputasi konvergen; aproksimasi matematis versus penemuan data awal efektif; dan komputabilitas formal versus ketelitian perangkat fisik.

## Pembahasan evaluasi

**1.** Keluaran integrator $y$ kembali dipakai untuk membentuk masukan $-3y+6$.

```math
y(t)=4+\int_0^t(-3y(s)+6)\,ds.
```

Tetapkan $w=y-2$. Maka $w'=-3w$, $w(0)=2$, sehingga:

```math
y(t)=2+2e^{-3t}.
```

Nilai awal 4. Turunan $-6e^{-3t}$ sama dengan $-3y(t)+6$.

**2.** Definisikan $v=y'$, sehingga:

```math
y'=v,\qquad v'=-16y.
```

Untuk $y=\sin(4t)$, kondisi awal $y(0)=0,v(0)=4$. Turunan kedua $-16\sin(4t)=-16y$ memenuhi sistem.

**3.** Dengan pemisahan variabel pada solusi yang positif dekat kondisi awal:

```math
-\frac1y=t+C.
```

Dari $y(0)=2$, diperoleh $C=-1/2$.

```math
y(t)=\frac{2}{1-2t}.
```

Cabang yang memuat $t=0$ menuju tak berhingga ketika $t\to1/2$ dari kiri. Tidak ada perpanjangan real berhingga yang kontinu melewati titik singular ini.

**4.** Dua solusi ialah $y(t)=2t$ dan $y(t)=-2t$. Turunan masing-masing 2 dan -2, kuadrat turunannya sama-sama 4, dan kondisi awal keduanya nol. Karena ada dua solusi berbeda yang memenuhi semua syarat yang ditulis, data tersebut tidak cukup untuk ketunggalan.

**5.** Kita cari $2^{-n}\le0.01$.

```math
2^{-6}=\frac1{64}\approx0.015625,
\qquad
2^{-7}=\frac1{128}=0.0078125.
```

Maka n terkecil 7. Prosedur dengan batas efektif memberi cara memilih ketelitian. Keberadaan solusi yang konvergen saja tidak menjamin kita mengetahui tahap yang memenuhi ketelitian yang diminta.

**6.** Penghasilan langsung menghubungkan keluaran mekanisme dengan fungsi pada waktu yang sesuai; komputasi konvergen memakai keluaran yang mendekati target dengan syarat jaminan tertentu. Keberadaan solusi aproksimasi tidak sama dengan kemampuan menemukan kondisi awalnya secara efektif dari data yang tersedia. Bahkan jika masalah formal dapat dihitung dengan model tertentu, perangkat fisik memiliki keterbatasan waktu, energi, pengukuran, rentang dan penyiapan data. Maka klaim persamaan formal tidak otomatis menjadi klaim keberhasilan perangkat nyata.

## Rujukan dan batas cakupan

- K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press, 2015, hlm. 198–205, [penerbit](https://academic.oup.com/book/27745). Seluruh Bab 12 ditinjau dari PDF yang diberikan pengguna. Hlm. 198–200 membedakan pemodelan analog dan komputasi analog; hlm. 200–203 membahas variabel kontinu, komponen, ketelitian, penskalaan serta konfigurasi; hlm. 203–205 membahas GPAC, fungsi diferensial-aljabar, hasil aproksimasi dan hibrida.
- Lee A. Rubel, *Digital Simulation of Analog Computation and Church's Thesis*, Journal of Symbolic Logic 54(3), 1989. [Ekstrak primer penerbit](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/digital-simulation-of-analog-computation-and-churchs-thesis/7B9EE689DE18AE753171F45E32ABA6D6) ditinjau untuk memastikan batas keluaran analitik dan hipotesis determinisme. Pembuktian penuh tidak diajarkan di sini.
- Olivier Bournez, Manuel L. Campagnolo, Daniel S. Graça, Emmanuel Hainry, *Polynomial Differential Equations Compute All Real Computable Functions on Computable Compact Intervals*, Journal of Complexity 23(3), 317–335, 2007, DOI [10.1016/j.jco.2006.12.005](https://doi.org/10.1016/j.jco.2006.12.005). [Pracetak penulis](https://www.lix.polytechnique.fr/~bournez/load/Papier-Journal-Of-Complexity-2006.pdf#page=1), abstrak dan pengantar, ditinjau untuk membedakan penghasilan GPAC klasik dan komputasi melalui konvergensi.

Klaim klasifikasi Shannon–Pour-El dan persamaan diferensial-aljabar universal disampaikan sesuai uraian K17 dengan batas tambahan definisi; makalah primer Pour-El, Duffin dan Boshernitzan belum dibedah sepenuhnya. Semua contoh sistem persamaan, kondisi awal, batas galat dan latihan merupakan pembahasan matematika yang baru. Tidak ada klaim bahwa suatu perangkat nyata memiliki ketelitian tidak terbatas, bahwa setiap persoalan fisik pasti dapat disimulasikan, atau bahwa konfigurasi analog sendiri membuktikan hiperkumputasi fisik.
