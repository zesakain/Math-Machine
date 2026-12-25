# Bab 10.2 B — Jaringan saraf dan mekanisme komputasi

Sebuah jaringan unit yang terhubung dapat menerima tanda, mengubah aktivitas internalnya, lalu memberi hasil. Tetapi apakah setiap jaringan menjalankan program? Apakah setiap jaringan itu digital? Dan apakah contoh jaringan yang kita rancang sudah menjelaskan cara sistem saraf biologis bekerja?

Untuk menjawab, kita akan memisahkan bentuk jaringan dari jenis kendaraan, aturan transformasi, dinamika internal dan fungsi mekanistiknya. Kita akan membangun contoh sederhana dengan hitungan yang bisa diperiksa tanpa perangkat lunak.

**Prasyarat.** Bab 1 tentang jenis mekanisme komputasi, Bab 9 tentang komponen dan keadaan, Bab 10 tentang informasi, aljabar linear dasar, dan gambaran persamaan diferensial pada Calculus II.

**Cakupan sumber.** K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account* (2015), Oxford University Press, Bab 13 hlm. 206–215 dan 217–224 (PDF 217–226, 228–235), dibaca langsung. Pembahasan beberapa jenis paralelisme pada §5 (hlm. 215–217) dialokasikan ke pelajaran tersendiri. Bab ini tidak mengajarkan teori pelatihan jaringan modern secara lengkap atau klaim hiperkomputasi analog. Contoh, bukti dan latihan dibuat baru.

## PCO10.09 — Jaringan saraf, komputasi tanpa program dan dinamika digital

### Mulai dari jaringan

Neuron berasal dari Yunani *neuron*, saraf. Jaringan saraf adalah organisasi unit yang saling terhubung dan memberi pengaruh terhadap aktivitas unit lain. Istilah ini dapat digunakan untuk sistem nyata maupun model matematis yang diidealkan.

Unit yang menerima masukan dari luar disebut unit masukan. Unit yang menyediakan keluaran sistem disebut unit keluaran. Unit yang berkomunikasi terutama dengan unit lain di dalam jaringan disebut unit tersembunyi.

Tersembunyi tidak berarti ajaib atau mustahil diamati. Ia bukan antarmuka masukan atau keluaran yang ditetapkan dalam model.

Buat jaringan sederhana dengan dua masukan $x_1,x_2$, satu unit tersembunyi $h$ dan satu keluaran $y$:

```math
h=x_1+x_2,\qquad y=2h.
```

Untuk $x_1=2$ dan $x_2=3$, unit tersembunyi memberi 5 dan keluaran 10.

Bentuk fungsi keseluruhan:

```math
y=2(x_1+x_2).
```

Penjelasan ini adalah alat formal. Apabila sebuah perangkat fisik dikatakan mewujudkannya, pengaruh antara bagian dan fungsi komponennya harus dibuktikan.

Jaringan seperti ini juga tidak otomatis merupakan model yang tepat bagi sistem saraf biologis. Kesamaan bentuk diagram tidak menjamin kesamaan jenis kendaraan dan fungsi nyata.

### Koneksionisme bukan lawan definisional komputasi klasik

Koneksi berkaitan dengan Latin *connectere*, mengikat bersama. Koneksionisme mengacu pada pendekatan yang menjelaskan kemampuan melalui jaringan unit dan hubungan di antaranya.

Dalam Bab 13 K17, Piccinini menunjukkan bahwa konflik antara teori klasik dan koneksionisme memerlukan lebih banyak rincian. Sebuah komputer digital sendiri terdiri atas banyak bagian yang terhubung. Dengan pengertian jaringan unit yang sangat luas, banyak rangkaian komputer dapat dianggap jaringan.

Karena itu, dua pembedaan harus dipisahkan:

- Apakah jaringan merupakan komputasi fungsional atau bukan?
- Apakah cara jaringan mengolah kendaraan sesuai dinamika klasik diskret atau cara lain?

Menjawab bahwa jaringan terdiri atas banyak unit belum menetapkan jawaban kedua pertanyaan tersebut.

### Unit ambang dan gerbang logika

Ambang adalah batas untuk memutuskan apakah suatu nilai memenuhi kondisi tertentu. Istilah *threshold* dalam bahasa Inggris merujuk pada batas atau ambang pintu.

Kita definisikan fungsi ambang:

```math
T(z)=
\begin{cases}
1,&z\ge0,\\
0,&z<0.
\end{cases}
```

Unit hipotetis menerima dua bit dan mempunyai bobot $w_1,w_2$ serta bias $b$.

```math
z=w_1x_1+w_2x_2+b.
```

```math
y=T(z).
```

Bobot merupakan koefisien yang menentukan besarnya pengaruh masing-masing masukan. Bias adalah nilai tambahan yang menggeser posisi batas keputusan; kata ini dipakai matematis, bukan penilaian moral.

Kita dapat membentuk operasi Boolean AND:

```math
A(x_1,x_2)=T(x_1+x_2-1.5).
```

Periksa:

| $x_1$ | $x_2$ | Nilai sebelum ambang | Hasil |
| --- | --- | --- | --- |
| 0 | 0 | -1.5 | 0 |
| 0 | 1 | -0.5 | 0 |
| 1 | 0 | -0.5 | 0 |
| 1 | 1 | 0.5 | 1 |

Jadi model unit ambang dapat mewujudkan tabel AND. Kita juga dapat membentuk OR:

```math
O(x_1,x_2)=T(x_1+x_2-0.5).
```

Hasil 0 hanya ketika kedua masukan 0.

Untuk NOT pada satu masukan:

```math
N(x)=T(0.5-x).
```

Jika $x=0$, nilai sebelum ambang 0.5 dan hasil 1. Jika $x=1$, nilai -0.5 dan hasil 0.

Contoh-contoh ini memperlihatkan hubungan fungsional antara unit ambang biner dan gerbang logika. Model tidak menyatakan bahwa tiap neuron biologis identik secara fisik dengan satu gerbang.

K17 membahas jaringan McCulloch–Pitts historis sebagai model operasi logis biner dengan aturan waktu diskret. Bobot serta ambang yang kita gunakan adalah formulasi pedagogis sederhana, bukan reproduksi definisi asli model mereka.

### Mengapa satu unit ambang tidak cukup bagi XOR?

XOR memberi hasil 1 tepat ketika dua bit berbeda.

Andaikan satu unit ambang linear dapat menghitung XOR:

```math
y=T(w_1x_1+w_2x_2+b).
```

Karena hasil untuk $(0,0)$ adalah 0, harus berlaku:

```math
b<0.
```

Karena hasil untuk $(1,0)$ dan $(0,1)$ adalah 1:

```math
w_1+b\ge0,\qquad w_2+b\ge0.
```

Tambahkan kedua ketidaksamaan:

```math
w_1+w_2+2b\ge0.
```

Maka:

```math
w_1+w_2+b\ge-b>0.
```

Namun, untuk $(1,1)$, XOR harus menghasilkan 0, sehingga semestinya:

```math
w_1+w_2+b<0.
```

Kontradiksi. Tidak ada pilihan bobot dan bias yang memenuhi seluruh tabel pada satu unit ambang linear.

Kesimpulan ini khusus pada bentuk unit dan masukan yang kita tetapkan. Ia bukan bukti bahwa semua jaringan gagal menghitung XOR.

### Dua unit tersembunyi menyelesaikan XOR

Kita buat dua unit tersembunyi.

```math
h_1=T(x_1+x_2-0.5).
```

```math
h_2=T(x_1+x_2-1.5).
```

Unit pertama adalah OR. Unit kedua AND.

Unit keluaran menerima kedua hasil:

```math
y=T(h_1-h_2-0.5).
```

Periksa seluruh empat kemungkinan:

| $x_1$ | $x_2$ | $h_1$ | $h_2$ | $y$ |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 |

Penjelasan fungsional mengikuti organisasi unit. Pertama, dua nilai tersembunyi mengidentifikasi kondisi sedikitnya satu bit 1 dan kedua bit 1. Berikutnya, keluaran memilih kondisi pertama tanpa kedua.

Model ini mewujudkan XOR dengan unit ambang sederhana. Kita belum memberi algoritma yang menemukan bobot secara otomatis. Bobot dipilih berdasarkan penalaran terhadap tabel.

### Pelatihan tidak sama dengan pengoperasian jaringan

Perceptron berasal dari kata Inggris *perceive*, mengindra, dengan akhiran penamaan mesin. Dalam model pembelajaran yang sederhana, bobot dapat diubah agar jaringan memenuhi relasi masukan-keluaran yang diinginkan.

K17 membahas McCulloch–Pitts, Perceptron Rosenblatt serta Adaline Widrow–Hoff dalam konteks sejarah trainabilitas dan dinamika. Ini model yang berbeda dalam formulasi dan metode belajar; jangan menyatakan setiap Perceptron atau Adaline identik dari sudut matematika dengan jaringan McCulloch–Pitts.

Untuk memperlihatkan perbedaan belajar dan menggunakan model, buat unit dengan satu masukan:

```math
\hat y=T(wx+b).
```

Tanda topi menunjukkan keluaran model atau prediksi. Untuk satu contoh berlabel $x=1$ dengan target $y=1$, pilih $w=0$, $b=-1$. Maka:

```math
\hat y=T(0-1)=0.
```

Gunakan aturan koreksi ilustratif:

```math
e=y-\hat y.
```

```math
w'=w+\eta ex,\qquad b'=b+\eta e.
```

dengan $\eta=1/2$ sebagai laju perubahan.

Kesalahan $e=1$, sehingga bobot dan bias baru:

```math
w'=\frac12,\qquad b'=-\frac12.
```

Evaluasi ulang masukan:

```math
\hat y'=T\left(\frac12-\frac12\right)=T(0)=1.
```

Contoh ini menunjukkan satu langkah koreksi dapat memperbaiki satu contoh data di bawah aturan yang dipilih. Ia tidak membuktikan model telah benar untuk semua masukan atau bahwa metode belajar selalu konvergen. Pembelajaran mesin yang lengkap memerlukan pertanyaan dan bukti tambahan.

Ketika bobot tetap dan kita hanya menghitung keluaran untuk masukan baru, kita berada pada tahap penggunaan model atau inferensi. Inferensi berasal dari Latin *inferre*, membawa masuk atau menyimpulkan.

Pada jaringan buatan, dapat ada perangkat lunak digital yang menjalankan prosedur pelatihan dan perangkat lunak yang menghitung keluaran jaringan. Tetapi bila kita menilai jaringan sebagai organisasi abstrak atau membangun jaringan fisik khusus, fungsi jaringan dan proses pelatihan merupakan dua hal berbeda.

### Menjalankan aturan atau menjalankan program?

Andaikan jaringan XOR tadi memiliki hubungan dan bobot yang tertanam tetap. Ia dapat mengolah input menurut fungsi XOR. Namun, tidak tampak daftar instruksi tersimpan yang diambil satu per satu dalam organisasi jaringan itu.

Piccinini mengkritik pandangan bahwa setiap komputasi harus berupa pelaksanaan program.

Beberapa filsuf yang dibahas K17 memaknai program secara longgar sebagai spesifikasi hubungan fungsional. Martin Roth mengusulkan bahwa sebagian jaringan dapat menerima bobot yang diturunkan dari suatu program tanpa mengikuti urutannya sebagai operasi perantara yang terpisah.

Pembedaan utamanya:

- Kesetaraan masukan-keluaran antara jaringan dan program tidak otomatis berarti jaringan mengeksekusi program itu.
- Cara bobot diperoleh melalui suatu metode bukan bukti adanya kendaraan instruksi tersendiri dalam jaringan.
- Jika bobot diturunkan dari salah satu prosedur matematis, mungkin banyak notasi program berbeda mendeskripsikan fungsi keseluruhan yang sama.

Komputer modern secara nyata dapat menjalankan program yang menghitung jaringan tersebut. Ketika kita berkata bahwa model itu disimulasikan melalui perangkat lunak, program pelaksana memang ada pada tingkat komputer. Kita tidak boleh mengatribusikan organisasi mesin host kepada jaringan yang dimodelkan tanpa alasan.

Dalam pandangan mekanistik, komputasi dapat berlangsung melalui organisasi bagian yang mengolah kendaraan sesuai aturan, termasuk bila tidak ada penyimpanan daftar instruksi yang dijalankan. Ini menampung gerbang, banyak perangkat hitung, dan jaringan khusus.

### Digit pada masukan dan keluaran, bukan selalu setiap bagian

Digit adalah kendaraan diskret yang dibedakan menurut tipe fungsional. Dalam suatu jaringan, nilai internal bisa berupa bilangan real sedangkan masukan dan keluaran diperlakukan sebagai digit.

Sebagai ilustrasi, nilai masukan fisik $v$ berada pada $[0,1]$. Kita menetapkan klasifikasi:

```math
d(v)=
\begin{cases}
0,&0\le v\le0.2,\\
1,&0.8\le v\le1.
\end{cases}
```

Nilai antara 0.2 dan 0.8 tidak termasuk tipe sah model ini.

Jika sinyal 0.1 dan 0.15 diperlakukan sama oleh organisasi relevan, keduanya mewakili 0. Jika sinyal 0.95 dan 0.9 diperlakukan sama, keduanya mewakili 1.

Penerima juga memerlukan urutan. Jika dua unit masukan memberi digit 1 dan 0, menentukan mana posisi pertama menentukan apakah string ditafsirkan sebagai 10 atau 01.

Model digital membutuhkan tipe, pengurutan, dan relasi masukan-keluaran yang dapat diidentifikasi. Ia tidak mensyaratkan bahwa semua besaran fisik dan semua aktivitas tersembunyi diskret secara fundamental.

**Sumber.** K17 Bab 13 §§1–4, 6, hlm. 206–215 dan 217–221. Model unit ambang, bukti XOR, koreksi satu contoh pelatihan, dan pengkodean interval adalah contoh baru. Pengertian klasik/nondigital diperdalam berikutnya.


## PCO10.10 — Jaringan nondigital, kontinu dan hipotesis biologis

### Dua sumbu yang tidak boleh disamakan

Dinamika berasal dari Yunani *dynamis*, daya atau kemampuan. Dalam matematika, dinamika membahas perubahan keadaan menurut waktu dan aturan perubahan tertentu.

Dinamika sebuah jaringan dapat diskret atau kontinu. Kemampuan jaringan untuk menyesuaikan bobotnya juga dapat ada atau tidak ada.

Kedua hal itu berbeda. Sebuah jaringan dengan waktu diskret dapat dilatih. Sebuah sistem kontinu bisa memiliki bobot dan hubungan yang tidak pernah berubah.

| Dinamika internal | Bobot tetap | Bobot dapat disesuaikan |
| --- | --- | --- |
| Diskret | Gerbang ambang biner terhubung | Model ambang yang dapat dilatih |
| Kontinu | Model diferensial dengan parameter tetap | Model diferensial dengan periode perubahan parameter |

Tabel memberi contoh sifat model, bukan klasifikasi absolut seluruh perangkat. Disertai tipe keluaran dan aturan fungsional, sifat-sifat ini membantu membedakan bentuk komputasi.

K17 menjelaskan bahwa jaringan dengan I/O berupa string digit masih dapat mempunyai dinamika internal nonklasik yang kontinu. Jadi pertanyaan apakah antarmuka digital berbeda dari pertanyaan apakah aktivitas internal dapat dipecah menjadi langkah-langkah transformasi string diskret.

### Contoh dinamika diskret

Ambil unit dengan keadaan $q_k$ dan input bit $x_k$. Aturannya:

```math
q_{k+1}=q_k\oplus x_k.
```

Ini model digital dengan langkah waktu yang diberi indeks bulat $k$.

Mulai dari $q_0=1$ dan beri input $1,0,1$. Jejak:

```math
q_1=1\oplus1=0.
```

```math
q_2=0\oplus0=0.
```

```math
q_3=0\oplus1=1.
```

Dinamika ini dapat dijelaskan sebagai urutan transformasi keadaan. Untuk model yang sama, tidak perlu mengasumsikan nilai antara kontinu pada $k=1.5$.

Hal ini tidak menyatakan perangkat fisiknya tidak mengalami perubahan kontinu sewaktu mentransmisikan sinyal. Bentuk dinamika yang dikaji adalah hubungan fungsional pada waktu evaluasi yang ditentukan.

### Contoh jaringan kontinu

Sekarang buat dua unit dengan keadaan real $u(t),v(t)$ dan satu masukan konstan $a$.

```math
\frac{du}{dt}=a-u.
```

```math
\frac{dv}{dt}=u-v.
```

Unit pertama berubah mendekati a. Unit kedua menerima pengaruh unit pertama dan berubah mendekati keadaan unit tersebut.

Untuk keadaan awal nol:

```math
u(0)=0,\qquad v(0)=0.
```

Kita dapat menyelesaikan persamaan secara eksplisit.

**Langkah 1.** Ubah persamaan pertama menjadi:

```math
u'+u=a.
```

Kalikan dengan faktor integrasi $e^t$:

```math
\frac{d}{dt}(e^tu)=ae^t.
```

Integrasikan dari 0 ke t:

```math
e^tu(t)-u(0)=a(e^t-1).
```

Karena $u(0)=0$:

```math
u(t)=a(1-e^{-t}).
```

**Langkah 2.** Gunakan hasil tersebut untuk unit kedua.

```math
v'+v=a(1-e^{-t}).
```

```math
\frac{d}{dt}(e^tv)=a(e^t-1).
```

Setelah integrasi:

```math
e^tv(t)=a(e^t-1-t).
```

Sehingga:

```math
v(t)=a\left(1-(1+t)e^{-t}\right).
```

**Langkah 3.** Tentukan keadaan akhir ideal.

Karena $e^{-t}\to0$ dan $te^{-t}\to0$ ketika $t\to\infty$:

```math
\lim_{t\to\infty}u(t)=a,\qquad
\lim_{t\to\infty}v(t)=a.
```

Verifikasi dengan substitusi turunan untuk unit kedua:

```math
v'(t)=at e^{-t}.
```

```math
u(t)-v(t)=a(1-e^{-t})-
a(1-(1+t)e^{-t})=at e^{-t}.
```

Cocok dengan persamaan. Kondisi awal juga benar.

Ini sebuah model diferensial abstrak. Kita menunjukkan dinamika yang didefinisikan memiliki solusi tersebut, bukan bahwa jaringan biologis tertentu mengikuti persamaan itu.

### Antarmuka digital dengan dinamika kontinu

Misalkan model dua unit tadi menerima masukan $a$ berupa 0 atau 1. Definisikan cara membaca keluaran v pada waktu $t=3$:

- Jika v berada pada interval $[0,0.2]$, baca 0.
- Jika v berada pada interval $[0.8,1]$, baca 1.
- Nilai lain dianggap belum memenuhi syarat.

Untuk $a=0$, solusi $u=v=0$ untuk semua waktu. Keluaran 0 terbaca langsung.

Untuk $a=1$, pada saat $t=3$:

```math
v(3)=1-4e^{-3}\approx0.80085.
```

Dalam aritmetika model ideal, hasil ini sedikit melebihi ambang 0.8 dan masuk kelas digit 1.

Jika kita membaca pada $t=2$:

```math
v(2)=1-3e^{-2}\approx0.59399.
```

Nilai itu berada pada daerah tak sah.

Jadi klasifikasi digital perlu konvensi waktu, batas tipe, dan kondisi awal. Nilai yang akhirnya mendekati 1 tidak otomatis sudah menjadi keluaran 1 pada setiap waktu.

Perhatikan pula margin pada pembacaan $t=3$ sangat kecil. Sebuah realisasi dengan kesalahan pengukuran atau dinamika yang sedikit berbeda mungkin gagal memenuhi ambang. Klaim keberhasilan fisik membutuhkan pemeriksaan toleransi. Kita hanya membuktikan hasil untuk model ideal.

Kita dapat memilih $t=4$, dengan:

```math
v(4)=1-5e^{-4}\approx0.90842.
```

Jarak terhadap batas 0.8 lebih besar dalam model, tetapi belum mengukur ketahanan perangkat nyata.

### Komputasi nondigital

Buat konvensi yang berbeda. Masukan model bukan hanya dua tipe digit, melainkan setiap nilai real $a$ dalam interval $[0,1]$. Seluruh lintasan $v(t)$ dianggap hasil, dan nilai berbeda dipertahankan sebagai besaran kontinu, bukan dikelompokkan ke tipe digit tertentu.

Mekanisme yang memenuhi fungsi ini, menurut kerangka mekanistik, dapat menjadi komputasi nondigital. Ia mengolah kendaraan kontinu sesuai aturan, tanpa harus melakukan transformasi string digit.

Ini tidak berarti setiap perangkat kontinu pasti menjadi komputer analog. Fungsi pengolahan kendaraan dan organisasi mekanisme tetap harus dijelaskan. Ada fenomena fisik yang dapat dimodelkan menggunakan persamaan tetapi tidak mempunyai peran fungsional pengolah representasi atau kendaraan komputasi.

Sebaliknya, fakta bahwa kita menghitung solusi model di komputer digital tidak mengubah definisi dinamika target menjadi digital. Simulasi numerik di komputer adalah satu komputasi; mekanisme yang disimulasikan adalah hal lain.

### Dinamika dan dekomposisi mekanistik

Pada jaringan klasik, penjelasan komputasi dapat sering dipecah menurut urutan transformasi diskret dan fungsi komponen.

Pada jaringan kontinu kita, unit pertama dan kedua masih mempunyai peran yang dapat dijelaskan. Tetapi proses antara tidak harus mempunyai urutan string digit seperti daftar instruksi mesin digital.

Misalnya, $v(t)$ pada semua waktu ditentukan oleh hubungan diferensial. Kita dapat memeriksanya pada beberapa waktu, tetapi pemilihan titik waktu untuk mencatat nilai bukan bukti bahwa mekanisme sendiri melakukan langkah digit pada waktu itu.

Piccinini membedakan dekomposisi komputasional digital dari dekomposisi mekanistik. Kesulitan menjelaskan dinamika kontinu melalui urutan string bukan berarti jaringan tidak mempunyai penjelasan berbasis bagian.

Ada tiga penggunaan istilah algoritma jaringan yang perlu dipisahkan (K17 hlm. 220–221):

1. Prosedur untuk menyesuaikan bobot jaringan.
2. Aturan dinamika yang menghasilkan keluaran setelah masukan diberikan.
3. Urutan beberapa jaringan, dengan hasil jaringan satu menjadi masukan jaringan berikutnya.

Prosedur pertama bisa berupa program klasik. Yang kedua tidak harus berupa urutan transformasi digit. Yang ketiga mungkin dapat didekomposisi sebagai urutan operasi digit jika pada setiap antarmuka memang terdapat jenis dan urutan digit.

### Keacakan tidak membatalkan komputasi dengan sendirinya

K17 hlm. 221 memberikan contoh keluaran acak yang dianggap tidak mempunyai relasi aturan yang relevan dengan input. Pembedaan itu berguna, tetapi frasa “keluaran acak” saja terlalu luas: aturan probabilistik yang ditetapkan juga dapat merupakan fungsi komputasi.

Misalkan sistem menerima bit x dan memakai bit acak R yang bernilai 1 dengan peluang 1/4. Ia memberikan:

```math
Y=X\oplus R.
```

Maka:

```math
P(Y=X\mid X)=\frac34.
```

Ada relasi distribusi keluaran yang eksplisit dan peka terhadap nilai masukan. Jika fungsi mekanisme memang menghasilkan keluaran sesuai aturan peluang tertentu, ketidakpastian tidak dengan sendirinya membatalkan komputasi.

Berbeda dari itu, sebuah benda yang kebetulan mengeluarkan sinyal acak, tanpa bukti fungsi pengolahan kendaraan dan aturan relevan, belum dibuktikan sebagai mekanisme komputasi.

Penyaring anti-pancomputasional adalah fungsi, organisasi dan jenis aturan, bukan sekadar determinisme.

### Contoh laju aktivitas, tanpa klaim digitalisasi otak

Istilah *firing rate* dalam model saraf biasanya mengacu pada laju kejadian pulsa atau spike, yang diestimasi dari suatu jendela waktu atau cara pemodelan lainnya.

Buat data ilustrasi. Dalam jendela satu detik, terdapat 4 kejadian pada jalur A dan 6 kejadian pada jalur B.

Rata-rata laju pada jendela itu:

```math
r_A=\frac4{1}=4\text{ kejadian/s}.
```

```math
r_B=\frac6{1}=6\text{ kejadian/s}.
```

Andaikan dua model perhitungan memakai laju yang sama tetapi kejadian tersebar berbeda dalam waktu.

Model A mempunyai empat pulsa pada waktu 0.1, 0.2, 0.8, dan 0.9 detik. Model C mempunyai empat pulsa pada waktu 0.1, 0.35, 0.6, dan 0.85 detik.

Keduanya mempunyai laju rata-rata 4 kejadian/s. Namun, jarak antarwaktu pulsa berbeda.

Jika suatu mekanisme peka terhadap jarak waktu kejadian, rata-rata laju saja mungkin tidak cukup untuk menjelaskan keluarannya.

Kalau mekanisme hanya peka terhadap hitungan dalam jendela tertentu, detail waktu yang lain mungkin boleh diabstraksikan. Pilihan itu perlu bukti empiris, bukan asumsi untuk memudahkan model.

### Hipotesis neurosains dan batas analogi

K17 membahas pekerjaan sejarah Nicholas Rashevsky dan kelompoknya yang memakai persamaan diferensial dan integral, dengan perhatian terhadap frekuensi kejadian neural dalam model.

Piccinini menilai bahwa sebagian komputasi neural mungkin bukan digital maupun analog pada pengertian arsitektur yang telah ditentukan, tetapi membentuk kelas yang khas. Ini hipotesis dan posisi filosofis tentang jenis dinamika serta bukti yang diperlukan, bukan fakta bahwa otak telah terbukti bukan komputasi digital.

Istilah *sui generis* berasal dari Latin dan berarti dari jenisnya sendiri. Dalam konteks ini, ia mengatakan mungkin dibutuhkan kelas penjelasan khusus, bukan bahwa analisis matematika tidak mungkin.

Untuk menilai klaim tentang sistem biologis, perlu mengamati kondisi fungsi aktual:

- Apakah unit membedakan input menjadi tipe fungsional tertentu?
- Apakah urutan ruang/waktu berperan dalam transformasi?
- Apakah rentang nilai kontinu bermakna bagi aktivitas?
- Bagaimana tahap dengan keluaran yang cukup stabil diidentifikasi?
- Apakah komputasi target memang memerlukan organisasi program, atau fungsi yang berbeda?

Tipe masukan dan keluaran pada jaringan buatan bisa ditetapkan oleh perancang. Pada sistem biologis, kita tidak boleh menetapkan tipe hanya karena nyaman bagi teori komputasi.

**Epistemologi.** Bukti model dapat berupa solusi persamaan atau kecocokan input-output. Bukti bahwa jaringan nyata melakukan komputasi dengan kelas kendaraan tertentu membutuhkan identifikasi mekanisme, fungsi, kondisi dan batasnya. Tidak satu pun persamaan contoh ini merupakan eksperimen biologis.

**Sumber.** K17 Bab 13 §§6–8 hlm. 217–224: tipe digit dan urutan, trainabilitas, dinamika kontinu, dekomposisi, ragam jaringan nondigital dan relevansi bagi hipotesis saraf. Persamaan diferensial dua unit, ambang pembacaan, peluang dan contoh pulsa adalah elaborasi pedagogis baru. Hiperkomputabilitas jaringan kontinu dialokasikan ke bagian teori komputasi fisik selanjutnya.


## Latihan bertahap

### A. Unit, koneksi dan fungsi

**1.** Definisikan unit masukan, tersembunyi dan keluaran pada sebuah jaringan.

**2.** Jaringan mempunyai $h=x_1-x_2$, $y=3h$. Hitung h dan y untuk $(x_1,x_2)=(7,2)$.

**3.** Tuliskan fungsi keseluruhan jaringan latihan 2 dalam bentuk langsung dari kedua masukan.

**4.** Apakah diagram hubungan unit sendiri cukup untuk membuktikan adanya komputasi fungsional? Jelaskan.

**5.** Jika sebuah komputer tersusun dari unit yang terhubung, mengapa “jaringan” belum cukup untuk membedakan sistem klasik dari sistem lainnya?

**6.** Fungsi ambang T seperti pada pelajaran, hitung $T(-2),T(0),T(0.2)$.

**7.** Unit $y=T(2x_1+2x_2-3)$ menerima bit. Susun hasil untuk empat kombinasi masukan.

**8.** Unit $y=T(x_1+x_2-0.25)$ menerima bit. Apa fungsi Boolean yang terwujud?

**9.** Nilai sebelum ambang pada unit adalah $z=2x-1$. Hitung keluaran untuk $x=0$ dan $x=1$.

**10.** Jika dua nilai internal berbeda tetapi diklasifikasikan sebagai digit yang sama oleh mekanisme, apakah nilai fisiknya wajib identik?

### B. XOR, pelatihan dan instruksi

**11.** Tuliskan empat hasil XOR pada pasangan 00, 01, 10, 11.

**12.** Dalam bukti kemustahilan XOR satu unit ambang linear, mengapa kondisi untuk pasangan 00 memberi $b<0$?

**13.** Dengan $w_1+b\ge0$, $w_2+b\ge0$ dan $b<0$, tunjukkan mengapa pasangan 11 tidak mungkin menghasilkan nol.

**14.** Untuk jaringan XOR dua unit tersembunyi pada pelajaran, tentukan $h_1,h_2,y$ pada masukan $(0,1)$.

**15.** Lakukan hal yang sama untuk masukan $(1,1)$.

**16.** Unit $T(wx+b)$ memiliki $w=0$, $b=-0.5$; target saat $x=1$ adalah 1. Dengan laju koreksi $\eta=0.25$ dan aturan pada pelajaran, tentukan $w',b'$ dan prediksi setelah koreksi.

**17.** Ulangi proses latihan 16 satu kali lagi menggunakan contoh yang sama dan keadaan yang telah diperbarui. Periksa apakah perubahan bobot masih diperlukan.

**18.** Sebuah jaringan selesai dilatih dan memiliki bobot tetap. Saat penggunaan, ia menghasilkan fungsi kuadrat. Apakah keberadaan tahap pelatihan membuktikan jaringan sendiri menyimpan daftar instruksi prosedur kuadrat?

**19.** Apa perbedaan prosedur pelatihan dari inferensi dengan bobot tetap?

**20.** Sebuah jaringan fisik dengan bobot tertanam dan program digital terpisah mempunyai tabel masukan-keluaran sama. Apakah ini membuktikan kedua organisasi menjalankan program dengan cara sama?

### C. Tipe, urutan dan dinamika

**21.** Gunakan klasifikasi tipe pada Bab 10.2 B: $[0,0.2]$ menjadi 0 dan $[0.8,1]$ menjadi 1. Tentukan klasifikasi 0.05, 0.5, 0.9 dan 0.8.

**22.** Dua unit masukan di posisi 1 dan 2 memberi nilai 0.85 dan 0.1. Apa string yang dihasilkan? Bagaimana jika urutan unit dibalik?

**23.** Jaringan memiliki masukan dan keluaran digit, tetapi setiap unit tersembunyi membawa nilai kontinu. Apakah antarmuka digital menuntut setiap unit tersembunyi memiliki keadaan berupa digit?

**24.** Mesin $q_{k+1}=q_k\oplus x_k$ mulai dengan $q_0=0$. Tulis keadaan baru untuk masukan $1,1,0,1$.

**25.** Mesin keadaan pada latihan 24 mempunyai masukan $0,0,0$. Tentukan jejak jika keadaan awal 1.

**26.** Dalam model dua unit kontinu, ambil $a=0.5$, $u(0)=v(0)=0$. Tentukan $u(0)$ dari solusi, dan nilai batas u saat waktu menuju tak berhingga.

**27.** Untuk model kontinu dan nilai a pada latihan 26, tentukan $v(0)$ serta nilai batas v.

**28.** Untuk $a=1$, hitung kira-kira nilai $u(1)$ dan $v(1)$ dengan $e^{-1}\approx0.367879$.

**29.** Dengan klasifikasi pada latihan 21, apakah $v(1)$ dari latihan 28 sudah merupakan digit sah? Mengapa?

**30.** Untuk $a=1$, tentukan klasifikasi $v(4)=1-5e^{-4}$ menggunakan $e^{-4}\approx0.018316$.

### D. Nondigital, bukti dan hipotesis biologis

**31.** Dalam model dua unit, masukan real a boleh mengambil semua nilai 0 sampai 1 dan keluaran berupa lintasan kontinu. Apakah kita sudah mendefinisikan string digit keluaran?

**32.** Bila komputer digital menyimulasikan persamaan diferensial jaringan kontinu, apakah ini membuktikan bahwa sistem target melakukan langkah digit yang sama?

**33.** Suatu jaringan dengan input bit x menghasilkan $Y=X\oplus R$, dengan $P(R=1)=1/5$ dan R independen. Hitung peluang Y sama dengan X.

**34.** Apakah probabilitas keluaran dalam latihan 33 membuat fungsi pengolahan yang ditetapkan lenyap?

**35.** Enam pulsa terhitung pada jendela 2 detik. Berapa laju rata-rata?

**36.** Pada jendela 2 detik, jalur A memberi pulsa pada waktu 0.1, 0.2, 1.9 detik; jalur B pada 0.3, 1, 1.7. Hitung kedua laju rata-rata dan jelaskan perbedaan yang masih ada.

**37.** Mengapa tidak boleh menetapkan sewenang-wenang setiap pulsa biologis sebagai digit 1 tanpa penjelasan empiris?

**38.** Bedakan dekomposisi komputasi dalam langkah-langkah digit dari penjelasan mekanistik dinamika kontinu.

**39.** Sebutkan tiga arti “algoritma jaringan” yang dibedakan K17, beserta apa yang berubah atau diolah pada tiap-tiapnya.

**40.** Apakah posisi Piccinini bahwa komputasi neural mungkin membentuk kelas khusus merupakan teorema bahwa otak bukan digital dan bukan analog? Jelaskan.

## Kunci latihan

### A. Unit, koneksi dan fungsi

**1.** Unit masukan mengambil kendaraan dari lingkungan yang relevan. Unit tersembunyi menjadi bagian proses internal. Unit keluaran memberikan hasil pada antarmuka keluaran. Istilah tersebut bergantung peran dalam model.

**2.**

```math
h=7-2=5,\qquad y=3\cdot5=15.
```

**3.** Substitusikan definisi h:

```math
y=3(x_1-x_2).
```

**4.** Belum. Perlu menentukan aktivitas dan fungsi bagian, jenis kendaraan serta aturan yang diikuti. Diagram hubungan sendiri hanya memberi sebagian struktur.

**5.** Komputer klasik dapat tersusun dari jaringan unit. Bentuk jaringan tidak menetapkan apakah dinamika dan antarmukanya digital, nondigital, klasik atau tidak.

**6.** Karena ambang inklusif pada nol, hasil berturut-turut 0, 1, 1.

**7.** Nilai sebelum ambang untuk 00, 01, 10 dan 11 adalah -3, -1, -1, 1. Hasil 0, 0, 0, 1; fungsi AND.

**8.** Hasil 0 hanya pada 00 karena nilai -0.25. Kombinasi lain memberi 0.75 atau 1.75, sehingga hasil 1. Fungsi OR.

**9.** Untuk 0, $z=-1$ sehingga hasil 0. Untuk 1, $z=1$ sehingga hasil 1.

**10.** Tidak. Fungsi pengklasifikasian dapat menganggap beberapa nilai fisik ekuivalen bagi peran relevan.

### B. XOR, pelatihan dan instruksi

**11.** XOR memberi 0, 1, 1, 0.

**12.** Untuk kedua input nol, $z=b$. Karena XOR harus memberi 0 dan T memberi nol tepat untuk nilai negatif, $b<0$.

**13.** Jumlah kedua sisi memberi $w_1+w_2+2b\ge0$. Maka $w_1+w_2+b\ge-b>0$. Jadi unit ambang akan memberi 1 pada masukan 11, padahal XOR memerlukan 0. Terjadi kontradiksi.

**14.** Jumlah kedua masukan satu. Unit OR memberi 1; unit AND memberi 0. Keluaran $T(1-0-0.5)=1$. Maka $(h_1,h_2,y)=(1,0,1)$.

**15.** Jumlah dua. Kedua unit tersembunyi memberi 1. Keluaran $T(1-1-0.5)=0$.

**16.** Prediksi awal $T(-0.5)=0$, sehingga $e=1$. Koreksi:

```math
w'=0+0.25=0.25,\qquad b'=-0.5+0.25=-0.25.
```

Prediksi baru $T(0.25-0.25)=T(0)=1$.

**17.** Kini kesalahan $e=1-1=0$. Bobot tidak berubah, sehingga $w''=0.25$ dan $b''=-0.25$. Prediksi tetap 1. Ini hanya menyatakan contoh tunggal tidak meminta koreksi lanjutan.

**18.** Tidak. Pelatihan dapat mengatur hubungan yang menentukan fungsi jaringan. Keberadaan instruksi pada proses pelatihan tidak membuktikan jaringan itu sendiri menyimpan dan mengambil instruksi kuadrat.

**19.** Pelatihan mengubah parameter sesuai prosedur yang dipilih. Inferensi dengan parameter tetap menghitung keluaran untuk masukan. Kedua proses dapat dijalankan dengan organisasi fisik atau perangkat lunak yang berbeda.

**20.** Tidak. Kesetaraan fungsi masukan-keluaran tidak menetapkan urutan operasi internal, keberadaan program tersimpan atau cara pelaksanaan yang sama.

### C. Tipe, urutan dan dinamika

**21.** 0.05 menghasilkan digit 0; 0.5 tidak sah; 0.9 dan 0.8 menghasilkan digit 1.

**22.** 0.85 menjadi 1 dan 0.1 menjadi 0. Dalam urutan awal string 10, dibalik menjadi 01.

**23.** Tidak. Tipe digit dapat didefinisikan pada antarmuka relevan walaupun dinamika internal memakai besaran kontinu.

**24.** Keadaan baru berturut-turut $1,0,0,1$.

**25.** Karena XOR dengan 0 mempertahankan bit, setiap keadaan baru 1. Jejak $1,1,1$.

**26.** Solusi $u(t)=0.5(1-e^{-t})$. Maka $u(0)=0.5(1-1)=0$, batasnya 0.5.

**27.** Solusi $v(t)=0.5(1-(1+t)e^{-t})$. Pada t=0, nilainya nol; jika waktu menuju tak berhingga, $(1+t)e^{-t}$ menuju nol, sehingga batas v adalah 0.5.

**28.**

```math
u(1)=1-e^{-1}\approx0.632121.
```

```math
v(1)=1-2e^{-1}\approx0.264242.
```

**29.** Tidak. Nilai 0.264242 berada antara 0.2 dan 0.8, daerah yang tidak ditetapkan sebagai digit sah.

**30.**

```math
v(4)\approx1-5(0.018316)=0.90842.
```

Karena nilai berada pada $[0.8,1]$, klasifikasinya 1 dalam model ideal.

### D. Nondigital, bukti dan hipotesis biologis

**31.** Tidak. Keluaran ditetapkan sebagai lintasan kontinu, tanpa klasifikasi berhingga dan urutan token digit. Jika aktivitas itu merupakan fungsi pengolahan kendaraan, komputasinya dapat nondigital.

**32.** Tidak. Komputer host menjalankan simulasi diskret. Penjelasan dinamika target masih harus mengikuti kendaraan dan aktivitas yang diklaim nyata pada sistem target.

**33.** Y sama dengan X jika $R=0$:

```math
P(Y=X\mid X)=1-\frac15=\frac45.
```

**34.** Tidak. Terdapat relasi peluang yang eksplisit antara masukan dan keluaran. Jika mekanisme berfungsi mengikuti aturan probabilistik tersebut, ia tetap melakukan pengolahan menurut aturan.

**35.**

```math
r=\frac62=3\text{ kejadian/s}.
```

**36.** Keduanya memberi $3/2=1.5$ kejadian/s. Jarak waktu pulsa A adalah 0.1 dan 1.7 detik; jarak waktu pulsa B adalah 0.7 dan 0.7 detik. Laju rata-rata sama, distribusi waktu aktivitas berbeda.

**37.** Tipe digit harus relevan bagi fungsi target, bukan hanya penamaan peneliti. Dibutuhkan bukti mekanisme membedakan tipe dan menggunakannya menurut aturan yang diklaim; mungkin waktu atau hubungan lain justru penting.

**38.** Langkah digital mempunyai keadaan digit terurut dan aturan transisi yang terdefinisi. Dinamika kontinu bisa dijelaskan melalui pengaruh dan perubahan variabel komponen tanpa memecahnya menjadi urutan transformasi string digit.

**39.** Pertama, prosedur pelatihan untuk mengubah parameter. Kedua, dinamika yang menghasilkan keluaran jaringan dari masukan. Ketiga, urutan beberapa jaringan yang meneruskan hasil antarunit atau antarmodul. Hanya jika antarmuka dan aturan memenuhi kondisi yang tepat, urutan terakhir dapat dipahami sebagai transformasi klasik string digit.

**40.** Tidak. Posisi tersebut merupakan hipotesis dan evaluasi filosofis mengenai cara menjelaskan dinamika biologis. Diperlukan bukti mengenai unit, kendaraan, waktu dan fungsi aktual. Bentuk model matematis saja tidak menetapkan klasifikasi target.

## Evaluasi mandiri

Berikan empat poin untuk setiap jawaban lengkap. Target 32/40, termasuk E3, E7 dan E10 karena memeriksa batas fungsi, antarmuka, dan bukti biologis.

**E1.** Jaringan mempunyai $h_1=2x_1+x_2$, $h_2=x_1-x_2$, dan $y=h_1+h_2$. Tentukan fungsi keseluruhan serta hasil untuk $(x_1,x_2)=(3,4)$.

**E2.** Tentukan tabel fungsi $y=T(1-x_1-x_2-0.5)$ pada dua masukan bit. Identifikasi operasi Boolean.

**E3.** Andaikan satu unit ambang $T(w_1x_1+w_2x_2+b)$ menghitung XOR. Dari tiga pasangan masukan 00, 01 dan 10, turunkan kontradiksi untuk pasangan 11.

**E4.** Unit model mempunyai $w=-1$, $b=0$, masukan $x=1$ dan target 1. Gunakan aturan koreksi bab ini dengan $\eta=1/2$. Hitung prediksi awal, kesalahan, bobot dan bias baru, lalu prediksi baru.

**E5.** Jaringan XOR dari bagian pelajaran memiliki dua unit tersembunyi. Berikan seluruh jejak $h_1,h_2,y$ untuk empat input dan jelaskan mengapa penentuan bobot melalui analisis tabel bukan bukti adanya pelaksanaan program.

**E6.** Untuk model dua unit kontinu $u'=a-u$, $v'=u-v$ dan solusi pada pelajaran, buktikan dengan diferensiasi bahwa kedua solusi memenuhi persamaan serta kondisi awal nol.

**E7.** Pada $a=1$, bandingkan keluaran $v(t)$ untuk $t=2$ dan $t=4$ memakai klasifikasi tipe 0 dan 1 pada pelajaran: $e^{-2}\approx0.135335$, $e^{-4}\approx0.018316$. Jelaskan mengapa dinamika internal kontinu dapat menghasilkan keluaran digital dengan kontrak pembacaan tertentu.

**E8.** Jaringan menghasilkan bit X yang dibalik dengan peluang 1/10 memakai sumber acak independen. Berapa peluang hasil 1 bila masukan 0? Bila masukan 1? Mengapa pemetaan peluang ini merupakan aturan tetapi bukan hasil deterministik?

**E9.** Dua rangkaian kejadian pada jendela satu detik: A pada waktu 0.05, 0.10, 0.15, 0.2; B pada 0.1, 0.3, 0.5, 0.7. Hitung rata-rata laju dan interval antar kejadian. Apakah persamaan laju membuktikan kedua rangkaian identik bagi semua model pengolah?

**E10.** Seorang peneliti menjalankan jaringan diskret yang memprediksi perilaku sebagian sistem biologis. Ia menyimpulkan seluruh otak merupakan mekanisme digital klasik yang mengeksekusi program tersebut. Jelaskan tiga syarat bukti yang belum dibenarkan, perbedaan simulasi dan target, serta satu alternatif kategori komputasi.

## Pembahasan evaluasi

**E1.** Substitusikan dua hasil tersembunyi:

```math
y=(2x_1+x_2)+(x_1-x_2)=3x_1.
```

Pada $x_1=3$, hasil 9. Variabel $x_2$ dibatalkan dalam fungsi keseluruhan; hal itu tidak menghapus aktivitas bagian pada model internal.

**E2.** Ekspresi sebelum ambang adalah $0.5-x_1-x_2$. Untuk 00, nilainya 0.5; untuk 01 dan 10 nilainya -0.5; untuk 11 nilainya -1.5. Keluaran 1, 0, 0, 0. Fungsi NOR (negasi OR).

**E3.** Pasangan 00 mensyaratkan $b<0$. Pasangan 10 dan 01 mensyaratkan $w_1+b\ge0$ dan $w_2+b\ge0$. Jumlah keduanya memberi $w_1+w_2+2b\ge0$ sehingga $w_1+w_2+b\ge-b>0$. Hasil 11 akan 1, berlawanan dengan XOR. Bukti berlaku bagi unit ambang linear yang diberikan.

**E4.** Awal $T(-1)=0$, maka $e=1-0=1$. Koreksi:

```math
w'=-1+\frac12=-\frac12,\qquad
b'=0+\frac12=\frac12.
```

Prediksi baru:

```math
T\left(-\frac12+\frac12\right)=T(0)=1.
```

Ini perbaikan terhadap contoh tersebut, bukan bukti seluruh data berhasil dipelajari.

**E5.**

| Input | $h_1$ | $h_2$ | $y$ |
| --- | --- | --- | --- |
| 00 | 0 | 0 | 0 |
| 01 | 1 | 0 | 1 |
| 10 | 1 | 0 | 1 |
| 11 | 1 | 1 | 0 |

Penentuan bobot berdasarkan logika menetapkan hubungan fungsi. Tidak ada kesimpulan bahwa jaringan mempunyai daftar instruksi internal yang diambil pemroses. Pelaksanaan program yang mungkin digunakan komputer untuk mensimulasikan jaringan berbeda dari fungsi jaringan sendiri.

**E6.** Solusi pertama $u(t)=a(1-e^{-t})$. Turunannya $ae^{-t}=a-u$. Saat $t=0$, u bernilai nol.

Solusi kedua $v(t)=a(1-(1+t)e^{-t})$. Turunannya $at e^{-t}$. Selisih:

```math
u-v=a(1-e^{-t})-a(1-(1+t)e^{-t})
=at e^{-t}.
```

Maka $v'=u-v$ dan $v(0)=a(1-1)=0$. Kedua persamaan dan kondisi awal terpenuhi secara matematis.

**E7.**

```math
v(2)=1-3e^{-2}\approx0.593995.
```

```math
v(4)=1-5e^{-4}\approx0.90842.
```

Pada waktu 2, keluaran masih di luar kelas digit yang sah; waktu 4 sudah berada dalam kelas 1. Dengan $a=0$, keluaran v tetap 0, sehingga pembacaan yang dipilih pada waktu 4 membedakan dua input model. Tetapi pemilihan waktu dan toleransi harus bagian kontrak; tidak berarti seluruh waktu internal menerima nilai digit.

**E8.** Jika masukan 0, hasil 1 terjadi saat pembalikan, peluang 1/10. Jika masukan 1, hasil 1 terjadi saat tidak dibalik, peluang 9/10. Distribusi keluaran bergantung pada masukan dan aturan acak, tetapi keluaran satu kejadian tidak ditentukan hanya oleh X.

**E9.** Laju keduanya $4/1=4$ kejadian/s. Jarak antarpulsa A adalah 0.05, 0.05, 0.05 detik; B adalah 0.2, 0.2, 0.2 detik. Pengolah yang peka terhadap interval dapat merespons berbeda walaupun hitungan total pada jendela sama.

**E10.** Prediksi perilaku belum menjelaskan kendaraan digital aktual (termasuk tipe dan urutan). Ia juga belum mengidentifikasi organisasi langkah diskret, dan tidak membuktikan adanya program sebagai kendaraan instruksi yang disimpan serta dikendalikan pemroses.

Komputer host dapat menjalankan simulasi diskret walaupun sistem target mempunyai dinamika lain. Alternatifnya antara lain komputasi nondigital kontinu atau jenis aktivitas komputasi neural yang membutuhkan klasifikasi khusus, jika bukti mekanistik mendukung. Klaim tentang seluruh otak tidak ditetapkan oleh keberhasilan model pada sebagian perilaku.

## Rangkuman

- Jaringan adalah bentuk organisasi unit; jaringan tidak otomatis menentukan jenis komputasi.
- Unit ambang dapat mewujudkan operasi Boolean. XOR tidak dapat dinyatakan dengan satu unit ambang linear dua masukan tetapi dapat dibentuk dengan dua unit tersembunyi yang sesuai.
- Pelatihan, dinamika setelah pelatihan, dan eksekusi program adalah tiga peran berbeda. Kesetaraan input-output tidak membuktikan organisasi program sama.
- Antarmuka digit dapat diwujudkan dengan dinamika internal kontinu apabila klasifikasi tipe, urutan, waktu pembacaan, dan fungsi pengolahan ditetapkan serta dipenuhi.
- Komputasi generik nondigital dapat melibatkan kendaraan yang tidak berupa string digit. Keacakan saja tidak menghilangkan komputasi yang mengikuti aturan probabilistik fungsional.
- Model tentang otak bukan bukti bahwa otak memiliki kelas organisasi yang sama. Pilihan kendaraan dan dinamika biologis membutuhkan bukti empiris.

### Kredit sumber

K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press (2015), Bab 13 hlm. 206–215 dan 217–224, dibaca dari edisi pengguna. Atribusi perdebatan McCulloch–Pitts, Rosenblatt, Widrow–Hoff, Roth dan Rashevsky mengikuti pembahasan K17; tidak mengklaim pembacaan seluruh karya primer mereka. Seluruh contoh persamaan, tabel, pembuktian, latihan dan pembahasan orisinal. Model dan hitungan tidak diklaim sebagai pengukuran biologis.
