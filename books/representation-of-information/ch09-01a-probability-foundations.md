# Bab 9.1 A — Fondasi peluang diskret

## RDI09.01 — Ruang sampel, kejadian dan ukuran peluang

Pernahkah kamu menguji apakah suatu sensor membaca tanda A atau B? Sebelum pengujian, hasilnya belum diketahui. Kita tidak harus mengatakan bahwa sensor itu tidak memiliki keadaan fisik. Yang kita nyatakan adalah informasi kita sebelum pembacaan belum menentukan hasil.

**Percobaan** adalah prosedur dengan hasil yang hendak diamati. Sebuah **hasil** (outcome) adalah satu kemungkinan lengkap menurut model. **Ruang sampel** (sample space) $\Omega$ adalah himpunan seluruh hasil yang dimasukkan ke model.

Misalkan satu pencatat membaca dua panel biner secara berurutan.

```math
\Omega=\{00,01,10,11\}.
```

Kejadian "panel berbeda" adalah himpunan $D=\{01,10\}$. Kata kejadian menyatakan subset, bukan hasil baru. Hasil $01$ termasuk $D$; sedangkan $D$ merupakan bagian dari $\Omega$.

Kita memberi setiap hasil $\omega$ bobot $p(\omega)\geq 0$. Untuk ruang sampel hingga atau terhitung, syarat normalisasi adalah

```math
\sum_{\omega\in\Omega}p(\omega)=1.
```

Peluang kejadian $E$ didefinisikan:

```math
P(E)=\sum_{\omega\in E}p(\omega).
```

Dari sini $P(\varnothing)=0$, $P(\Omega)=1$, dan apabila $E_i$ saling lepas, peluang gabungannya adalah jumlah peluang masing-masing. Pada keluarga terhitung, penjumlahan tak hingga berlaku karena semua suku nonnegatif.

Kata *probabilitas* berakar dari bahasa Latin *probabilis*, yang berkaitan dengan sesuatu yang dapat diterima atau dibuktikan layak. Dalam matematika, kita tidak menggunakan asal kata sebagai definisi: ukuran peluang di atas adalah definisi tepat.

Misalkan bobot empat hasil berturut-turut adalah $0.4,0.2,0.1,0.3$. Maka

```math
P(D)=0.2+0.1=0.3.
```

Tidak sah menyimpulkan $P(D)=2/4$. Perbandingan banyak hasil hanya berlaku jika seluruh hasil elementer sama peluangnya.

Jika $E\subseteq F$, bagi $F$ menjadi $E$ dan $F\setminus E$. Karena bobot positif atau nol,

```math
P(F)=P(E)+P(F\setminus E)\geq P(E).
```

Ini adalah teorema dari definisi. Sebaliknya, klaim bahwa setiap panel biner adil merupakan asumsi tentang mekanisme fisik, bukan akibat definisi ruang sampel.

## RDI09.02 — Hasil tidak ekuiprobabel dan pohon kejadian

Kata *ekuiprobabel* menyatukan gagasan Latin *aequus* (setara) dan probabilitas. Dua hasil ekuiprobabel apabila memiliki peluang yang sama.

Bayangkan sebuah komponen dipilih melalui dua cabang. Cabang merah dipilih dengan peluang $1/4$, cabang biru $3/4$. Merah memiliki dua hasil yang setara, biru memiliki tiga.

```math
p(R_1)=p(R_2)=\frac18,\qquad
p(B_1)=p(B_2)=p(B_3)=\frac14.
```

Lima daun pohon tidak sama peluang. Menebak bahwa merah memiliki peluang $2/5$ mengabaikan prosedur pemilihan cabang.

Gunakan empat langkah:

1. Definisikan percobaan dan setiap hasil lengkap.
2. Tentukan kejadian sebagai kumpulan hasil.
3. Tetapkan bobot hasil berdasarkan mekanisme dan asumsi.
4. Jumlahkan bobot hasil dalam kejadian.

Pohon kejadian mengatur tahap berurutan dari akar menuju daun. Jika peluang sisi berikutnya sudah ditentukan untuk cabang itu, bobot daun merupakan hasil kali bobot sisi sepanjang jalurnya. Pembuktian umum menggunakan peluang bersyarat, dibahas pada Bab 10. Kita boleh memakai aturan pohon sekarang sebagai bagian dari definisi mekanisme generatif.

Contoh: dua kartu bertanda berbeda diambil tanpa pengembalian dari lima kartu, tiga hijau dan dua jingga. Semua urutan dua kartu yang dibedakan secara fisik ada $5\cdot4=20$ dan sama peluangnya.

```math
P(\text{dua hijau})=\frac{3\cdot2}{5\cdot4}=\frac3{10}.
```

Pola warna HH, HJ, JH, JJ tidak sama peluangnya. Untuk dua kartu jingga, hasil fisik yang cocok hanya dua. Jadi peluangnya $1/10$, bukan $1/4$.

Jika urutan tidak penting, kita dapat menggunakan sepuluh pasangan tak berurutan dan tiga pasangan hijau. Keduanya memberikan jawaban yang sama karena setiap pasangan memiliki dua urutan.

## RDI09.03 — Model kebijakan observasi dan peristiwa tersembunyi

**Kebijakan observasi** adalah aturan yang menentukan data apa yang ditampilkan. Mengamati suatu tanda dan mengetahui bahwa tanda itu ada merupakan kejadian berbeda.

Tiga laci $A,B,C$ berisi tepat satu token. Letaknya dipilih seragam. Pemeriksa mengetahui letak token dan selalu membuka satu laci kosong di antara $B,C$. Jika keduanya kosong, ia memilih secara adil. Kamu hanya diberi tahu bahwa ia membuka $B$.

Daftar daun yang menghasilkan observasi itu:

- Token di $A$, buka $B$: bobot $1/6$.
- Token di $C$, buka $B$: bobot $1/3$.

Jumlah bobot observasi adalah $1/2$. Di antara kejadian tersebut, bobot token di $C$ dua kali bobot token di $A$.

```math
\frac{1/3}{1/2}=\frac23.
```

Sekarang ubah kebijakan: pemeriksa memilih $B$ atau $C$ secara adil sebelum mengetahui isi, lalu kita kebetulan melihat laci kosong $B$. Kedua daun token di $A$ dan token di $C$ memiliki bobot $1/6$. Peluang relatif token di $C$ sekarang $1/2$.

Informasi "laci B kosong" sendirian tidak menentukan kebijakan. Perbedaan ini penting ketika merekonstruksi kejadian tersembunyi dari data yang telah disaring.

Contoh tiga laci merupakan model seleksi data, bukan anjuran mengambil risiko. Rekonstruksi probabilitas berlaku hanya jika mekanisme pembukaan yang diasumsikan benar.

## RDI09.04 — Komplemen, tabrakan dan batas union

**Komplemen** (Latin *complementum*, pelengkap) kejadian $E$ adalah $E^c=\Omega\setminus E$. Karena $E$ dan $E^c$ membagi ruang sampel,

```math
P(E^c)=1-P(E).
```

Gabungan (*union*) mencakup hasil yang masuk setidaknya salah satu kejadian; irisan mencakup hasil yang masuk keduanya. Dari pembagian menjadi tiga bagian saling lepas, kita memperoleh

```math
P(A\cup B)=P(A)+P(B)-P(A\cap B).
```

Akibatnya, untuk sejumlah kejadian,

```math
P\left(\bigcup_{i=1}^n E_i\right)\leq\sum_{i=1}^nP(E_i).
```

Ini disebut batas gabungan (*union bound*). Buktinya dengan induksi; tidak perlu asumsi independensi.

Misalkan $k$ label dipilih secara independen dan seragam dari $m$ kode. Tabrakan adalah adanya dua label yang sama. Jika $k\leq m$, kejadian tidak bertabrakan memiliki peluang

```math
P(\text{tidak bertabrakan})=
\prod_{j=0}^{k-1}\left(1-\frac jm\right).
```

Faktor pertama adalah 1. Faktor kedua menghindari satu kode sebelumnya. Faktor ketiga menghindari dua kode sebelumnya, asalkan kedua kode sebelumnya berbeda.

Untuk $m=10,k=3$, peluang tabrakan adalah

```math
1-\frac9{10}\frac8{10}=\frac7{25}.
```

Batas gabungan atas berasal dari $\binom{k}{2}$ pasangan, setiap pasangan bertabrakan dengan peluang $1/m$. Maka

```math
P(\text{tabrakan})\leq
\min\left(1,\frac{\binom{k}{2}}m\right).
```

Dengan $1-t\leq e^{-t}$ untuk $t\geq0$, kita juga memperoleh batas bawah

```math
P(\text{tabrakan})\geq
1-\exp\left(-\frac{k(k-1)}{2m}\right).
```

Syarat $k\leq m$ digunakan dalam produk; jika $k\gt m$, tabrakan pasti karena prinsip rumah merpati. Jika pilihan kode berkorelasi atau distribusinya tidak seragam, rumus produk tadi tidak otomatis berlaku.

## RDI09.05 — Kejadian tak hingga terhitung dan pengulangan

Himpunan disebut **terhitung** jika elemen-elemennya dapat didaftar dalam urutan bilangan asli (atau jumlahnya hingga). Ruang sampel tidak harus hingga.

Sebuah alat terus membaca bit independen dengan peluang sukses $p$ sampai pertama kali memperoleh 1. Jika $0\lt p\leq1$, hasil dapat dinyatakan melalui banyak pembacaan $n=1,2,\ldots$, ditambah kemungkinan tidak pernah berhasil jika hendak menyertakannya secara eksplisit.

```math
p(n)=(1-p)^{n-1}p.
```

Untuk $0<p\lt 1$, deret geometri memberi

```math
\sum_{n=1}^{\infty}p(1-p)^{n-1}=1.
```

Peluang tidak berhasil dalam $N$ pembacaan adalah $(1-p)^N$. Karena nilainya menuju nol, peluang tidak pernah berhasil adalah nol. Peristiwa yang berlangsung dengan peluang 1 disebut **hampir pasti** (*almost surely*). Ini tidak sama dengan kemustahilan logis terhadap semua urutan bit.

Untuk $p=0$, alat tidak akan berhenti. Rumus bobot yang semuanya nol tidak dapat dinormalisasi pada $\{1,2,\ldots\}$. Kita perlu menambahkan satu hasil "tidak pernah berhasil" dengan probabilitas 1.

Ada kehati-hatian lain. Ruang semua urutan bit tak hingga bukan terhitung. Kita tidak dapat memberi setiap urutan bobot positif, menambahkannya sebagai deret biasa, lalu menerapkan definisi awal secara naif. Model uji tak hingga yang baku menetapkan peluang untuk kejadian yang ditentukan prefiks hingga dan menggunakan ukuran peluang yang lebih umum. Di bab ini, distribusi waktu berhenti yang terhitung sudah mencukupi.

Dari dua bit independen yang sama-sama bias, kita dapat menghasilkan bit adil melalui prosedur berikut. Ambil pasangan; jika sama, buang dan ulangi. Jika $01$, keluarkan 0. Jika $10$, keluarkan 1.

Kedua pasangan berbeda memiliki probabilitas sama, $p(1-p)$. Jika $0<p<1$, peluang penerimaan setiap percobaan adalah $2p(1-p)\gt 0$. Maka prosedur berhenti hampir pasti dan keluaran bersifat adil. Jika $p=0$ atau $1$, prosedur tidak berhenti.

Keberhasilan argumen bergantung pada bit independen dan parameter $p$ konstan. Prosedur matematika tidak menjamin bahwa sumber bit fisik benar-benar memenuhi syarat tersebut.

## RDI09.06 — Perbandingan distribusi dan batas model

Distribusi adalah aturan pemberian bobot probabilitas kepada nilai atau hasil. Kata ini berasal dari Latin *distribuere*, membagi atau menyalurkan.

Dua proses dapat sama rata-rata tetapi berbeda bentuk. Satu alat memberi angka 4 secara pasti. Alat lain memberi 0 atau 8 dengan peluang masing-masing $1/2$. Kedua rata-rata sama, tetapi risiko pernah memberi nilai terlalu rendah berbeda.

Perbandingan berpasangan pun dapat tidak transitif. Pertimbangkan tiga profil respons dengan empat kemungkinan sama peluang dan hasil berikut.

- $A$: $0,4,4,4$.
- $B$: $3,3,3,3$.
- $C$: $2,2,2,6$.

Jika setiap profil menghasilkan nilai secara independen, $P(A>B)=3/4$, $P(B>C)=3/4$ dan $P(C>A)=7/16$. Contoh ini **tidak** menghasilkan siklus mayoritas ketat; ini menunjukkan bahwa dua kemenangan tidak menjamin perbandingan ketiga diketahui tanpa menghitungnya.

Sekarang gunakan profil asli berikut, masing-masing enam nilai yang setara:

- $U$: $2,2,4,4,9,9$.
- $V$: $1,1,6,6,8,8$.
- $W$: $3,3,5,5,7,7$.

Untuk menghitung $P(U>V)$, gunakan tiga nilai berbeda dengan peluang $1/3$. Nilai 2 mengalahkan 1; nilai 4 mengalahkan 1; nilai 9 mengalahkan tiga nilai. Kita memperoleh $5/9$.

Dengan cara yang sama, $P(V>W)=5/9$ dan $P(W>U)=5/9$. Hubungan "lebih sering menghasilkan angka lebih besar" tidak transitif dalam model ini, walaupun hubungan $>$ pada bilangan transitif. Tidak ada kontradiksi: dua kejadian perbandingan dapat menggunakan hasil yang berbeda.

Jika dua pengamatan independen dari profil yang sama ditambahkan, distribusi jumlah tidak ditentukan oleh satu perbandingan berpasangan. Untuk profil dengan massa $p(a)$, peluang jumlah $s$ adalah

```math
P(X_1+X_2=s)=\sum_{a}p(a)p(s-a).
```

Pada contoh profil $U,V$, bandingkan dua pembacaan independen masing-masing. Jumlah U mempunyai sembilan hasil terurut dengan bobot $1/9$, yaitu $4,6,11,6,8,13,11,13,18$. Jumlah V mempunyai hasil $2,7,9,7,12,14,9,14,16$. Pasangkan setiap hasil U dengan setiap hasil V.

Terdapat 37 kemenangan U dari 81 pasangan tanpa seri. Artinya $P(U_1+U_2>V_1+V_2)=37/81\lt 1/2$. Keunggulan berpasangan sebelumnya berbalik ketika dua hasil dijumlahkan. Tabel enumerasi hingga merupakan bukti, bukan perkiraan simulasi.

Lakukan penjumlahan hanya sepanjang nilai yang mungkin. Aturan ini adalah dasar konvolusi diskret dalam bab selanjutnya. Bila dua pengamatan bergantung, hasil kali massa tidak sah tanpa informasi gabungan.

Epistemologi bab ini mempunyai tiga lapisan. Aksioma dan aljabar menghasilkan teorema. Model menetapkan apa yang disebut hasil dan bagaimana bobot diberikan. Pengukuran empiris menilai apakah model itu cocok dengan dunia nyata. Ketiga lapisan tidak dapat saling menggantikan.

## Latihan berjenjang

Kerjakan dengan model eksplisit. Angka desimal yang ditulis merupakan nilai eksak.

### Tingkat A — Kejadian dan massa

**1.** Tiga panel biner dibaca. Berapa banyak hasil lengkap jika urutan penting?

**2.** Dari dua panel, tulis kejadian tepat satu nilai 1.

**3.** Bobot $00,01,10,11$ adalah $0.1,0.2,0.3,0.4$. Tentukan peluang panel sama.

**4.** Pada tiga hasil $a,b,c$, bobot $a$ adalah $1/3$, bobot $b=1/6$. Cari bobot $c$.

**5.** Apakah bobot $0.2,0.3,0.6$ membentuk distribusi?

**6.** Jika $E\subseteq F$, $P(E)=0.2$ dan $P(F)=0.7$, cari $P(F\setminus E)$.

**7.** Empat hasil seragam, kejadian memuat tiga hasil. Cari peluangnya.

**8.** Hasil $a,b,c$ berbobot $1/2,1/3,1/6$. Cari peluang $\{a,c\}$.

**9.** Apakah $P(E)=0$ mengharuskan $E$ kosong? Berikan contoh hingga.

**10.** Jika semua hasil elementer ruang hingga memiliki bobot sama dan ada $n$ hasil, buktikan bobot masing-masing $1/n$.

### Tingkat B — Pohon, urutan dan kebijakan

**11.** Cabang A berbobot $1/3$ dengan dua daun seragam; B berbobot $2/3$ dengan empat daun seragam. Temukan bobot tiap daun.

**12.** Ulangi 11 jika B hanya memiliki dua daun. Apakah empat daun sama peluang?

**13.** Pilih satu dari kelima kartu berbeda secara seragam, lalu satu lagi tanpa pengembalian. Berapa urutan yang mungkin?

**14.** Ada 4 kartu biru dan 3 putih. Dua diambil tanpa pengembalian. Cari peluang dua putih.

**15.** Pada 14, cari peluang tepat satu putih.

**16.** Enam label berbeda diletakkan acak pada enam posisi. Berapa peluang label pertama tepat di posisi 1?

**17.** Pilih tiga dari delapan objek unik tanpa pengembalian dan tanpa memperhatikan urutan. Berapa banyak kemungkinan?

**18.** Cabang A berpeluang $0.6$ dan menghasilkan tanda 1 dengan peluang $0.2$; B berpeluang $0.4$ dan menghasilkan 1 dengan peluang $0.7$. Cari peluang keluaran 1.

**19.** Sebuah sistem mengambil satu simbol dari alfabet empat karakter secara seragam; simbol diulang dua kali. Apakah 16 pasangan mungkin?

**20.** Pada contoh laci, jika token di A dan pemeriksa selalu memilih buka B, cari peluang relatif token C setelah melihat B dibuka.

**21.** Jika letak token seragam dan pemeriksa tanpa pengetahuan membuka B yang kebetulan kosong, cari peluang relatif A.

**22.** Pemeriksa mengetahui isi; ketika token di A, ia membuka B dengan peluang $r$. Ia wajib membuka B ketika token di C. Cari peluang relatif C setelah B terbuka.

**23.** Pada 22, tentukan $r$ agar peluang relatif C sama dengan $4/5$.

**24.** Jelaskan mengapa melaporkan hanya data yang berhasil dapat mengubah distribusi hasil teramati.

### Tingkat C — Komplemen dan tabrakan

**25.** Jika $P(E)=3/8$, cari $P(E^c)$.

**26.** Jika $P(A)=0.4,P(B)=0.5,P(A\cap B)=0.2$, cari $P(A\cup B)$.

**27.** Dapatkah dua kejadian memiliki peluang $0.8$ dan $0.7$ tetapi saling lepas?

**28.** Tiga kejadian masing-masing berpeluang $0.1$. Cari batas atas gabungannya tanpa independensi.

**29.** Dua kode seragam dari 16 kode dipilih independen. Cari peluang tabrakan.

**30.** Tiga kode seragam dari 5 kode dipilih independen. Cari peluang tabrakan eksak.

**31.** Untuk 31 label independen seragam dari 30 kode, cari peluang tabrakan.

**32.** Empat label dari 100 kode. Gunakan batas gabungan.

**33.** Empat label dari 100 kode. Tulis produk peluang tanpa tabrakan.

**34.** Buktikan bahwa rumus peluang tabrakan seragam tidak berlaku bila empat kode dipilih selalu sama.

**35.** Empat kejadian dengan peluang 0.25 masing-masing semuanya identik. Bandingkan batas gabungan dan nilai eksak.

**36.** Jika dua kejadian saling lepas dengan peluang $0.2$ dan $0.4$, cari peluang keduanya tidak terjadi.

### Tingkat D — Pengulangan dan perbandingan

**37.** Bit sukses independen dengan peluang $1/4$. Cari peluang sukses pertama pada upaya ketiga.

**38.** Pada 37, cari peluang belum sukses setelah enam upaya.

**39.** Pada 37, buktikan peluang tidak pernah sukses nol.

**40.** Jika $p=1$, bagaimana distribusi jumlah upaya?

**41.** Jika $p=0$, apakah model waktu berhenti pada bilangan asli saja ternormalisasi?

**42.** Dua bit independen dengan $p=0.2$ untuk nilai 1. Cari peluang pasangan berbeda.

**43.** Pada 42, berapa peluang penerimaan dalam maksimal tiga pasangan?

**44.** Pada pasangan independen dengan peluang sukses $p$, jelaskan mengapa keluaran ekstraktor adil.

**45.** Berikan contoh dua bit marginal adil tetapi tidak pernah menghasilkan pasangan berbeda.

**46.** Profil $A$ bernilai 0 atau 10 seragam, $B$ bernilai 4 pasti. Cari $P(A>B)$.

**47.** Profil $A$ bernilai 1,4,9 seragam; $B$ bernilai 3,5,8 seragam, independen. Cari $P(A>B)$.

**48.** Pada profil $U,V,W$ di atas, hitung $P(V>W)$ secara eksplisit.

**49.** Dua keluaran independen dengan nilai 0 atau 2 dan peluang masing-masing $1/2$. Cari distribusi jumlah.

**50.** Ulangi 49 jika kedua keluaran selalu sama. Jelaskan perubahan distribusi.

## Kunci latihan

**1.** $2^3=8$.

**2.** $\{01,10\}$.

**3.** $0.1+0.4=0.5$.

**4.** $1-1/3-1/6=1/2$.

**5.** Tidak, jumlahnya $1.1$.

**6.** $0.7-0.2=0.5$.

**7.** $3/4$.

**8.** $1/2+1/6=2/3$.

**9.** Tidak. Ambil $\Omega=\{a,b\}$ dengan $p(a)=1,p(b)=0$; kejadian $\{b\}$ memiliki peluang nol.

**10.** Jika bobot bersama $c$, normalisasi memberikan $nc=1$.

**11.** A menghasilkan $1/6$ per daun; B juga $1/6$ per daun.

**12.** A menghasilkan $1/6$, B $1/3$ per daun. Tidak ekuiprobabel.

**13.** $5\cdot4=20$.

**14.** $(3/7)(2/6)=1/7$.

**15.** Dua urutan, masing-masing berbobot $(3/7)(4/6)=2/7$; total $4/7$.

**16.** $1/6$, karena setiap posisi simetris.

**17.** $\binom83=56$.

**18.** $0.6(0.2)+0.4(0.7)=0.4$.

**19.** Tidak. Hanya empat pasangan dengan dua simbol identik.

**20.** Kedua daun A dan C memiliki bobot $1/3$, sehingga relatif C $1/2$.

**21.** Kedua posisi A,C sama peluang; relatif A $1/2$.

**22.** Bobot A adalah $r/3$, bobot C $1/3$. Rasio C terhadap total $1/(1+r)$.

**23.** $1/(1+r)=4/5$, sehingga $r=1/4$.

**24.** Keberhasilan adalah syarat seleksi. Jika kemungkinan keberhasilan bergantung pada hasil tersembunyi, proporsi hasil yang dipertahankan berbeda.

**25.** $5/8$.

**26.** $0.4+0.5-0.2=0.7$.

**27.** Tidak; peluang gabungan akan $1.5\gt 1$.

**28.** Maksimal $0.3$.

**29.** $1/16$.

**30.** $1-(4/5)(3/5)=13/25$.

**31.** Pasti, bernilai 1.

**32.** $\binom42/100=0.06$.

**33.** $(99/100)(98/100)(97/100)$.

**34.** Jika semua pilihan sama, peluang tabrakan adalah 1; asumsi independensi tidak terpenuhi. Pada empat kode seragam independen, hasil tidak tabrakan memiliki massa positif.

**35.** Batas atas 1; nilai eksak hanya $0.25$.

**36.** Komplemen gabungan, $1-0.2-0.4=0.4$.

**37.** $(3/4)^2(1/4)=9/64$.

**38.** $(3/4)^6=729/4096$.

**39.** Kejadian tidak pernah sukses terkandung dalam gagal pada $N$ upaya pertama untuk setiap $N$. Peluangnya paling banyak $(3/4)^N$, yang menuju 0.

**40.** $P(N=1)=1$.

**41.** Tidak, semua bobot berhingga nol. Perlu hasil tambahan waktu tak hingga.

**42.** $2(0.2)(0.8)=0.32$.

**43.** $1-0.68^3=0.685568$.

**44.** Dua hasil penerimaan mempunyai bobot yang sama. Peluang keluaran 0 setelah jumlah pengulangan tertentu adalah peluang keluaran 1 setelah jumlah sama; jumlah keduanya satu ketika berhenti hampir pasti.

**45.** Ambil bit pertama adil dan tetapkan bit kedua sama persis dengan pertama.

**46.** $1/2$.

**47.** Nilai 1 tidak mengalahkan apa pun, 4 mengalahkan 3, 9 mengalahkan semuanya. Total $4/9$.

**48.** Nilai 1 tidak menang, 6 mengalahkan 3 dan 5, 8 mengalahkan ketiga nilai. Total $5/9$.

**49.** Nilai 0 berpeluang $1/4$, 2 berpeluang $1/2$, 4 berpeluang $1/4$.

**50.** Nilai 0 dan 4 masing-masing berpeluang $1/2$; 2 tidak mungkin. Marginal sama tetapi ketergantungan berbeda.

## Evaluasi mandiri

**E1.** Beri model ruang sampel empat label dengan massa $2x,3x,x,4x$. Cari $x$ dan peluang label kedua atau keempat.

**E2.** Dua simbol dipilih dari lima simbol unik tanpa pengembalian; dua simbol adalah vokal. Cari peluang setidaknya satu vokal.

**E3.** Cabang A berbobot 0.7 dengan empat daun seragam, cabang B berbobot 0.3 dengan tiga daun seragam. Hitung peluang dua daun B dan satu daun A.

**E4.** Dalam kebijakan laci berpengetahuan, pemeriksa membuka B dengan peluang $1/5$ jika token di A. Hitung peluang relatif C setelah B dibuka.

**E5.** Lima kode dipilih independen dari delapan kode seragam. Hitung peluang tabrakan eksak.

**E6.** Sepuluh label seragam dari 1000 kode, independen. Berikan batas atas peluang tabrakan dan jelaskan apa yang membuat batas tersebut sah.

**E7.** Bit sukses berpeluang 0.3 dan pembacaan independen. Cari peluang sukses pertama dalam lima upaya.

**E8.** Untuk bit independen dengan parameter $0<p<1$, buktikan prosedur ekstraksi melalui pasangan berbeda tidak bias dan berhenti hampir pasti.

**E9.** Verifikasi perbandingan ketiga profil $W>U$ pada contoh siklus mayoritas.

**E10.** Dua sistem memberi keluaran 0 atau 1 marginal seragam. Satu pasangan independen, lainnya selalu berlawanan. Bandingkan peluang jumlah 1.

## Pembahasan evaluasi

**E1.** Jumlah massa $10x=1$, sehingga $x=1/10$. Peluang yang diminta $7/10$.

**E2.** Komplemen: dua konsonan, peluang $(3/5)(2/4)=3/10$. Hasil $7/10$.

**E3.** $2(0.3/3)+0.7/4=0.375$.

**E4.** Bobot token A dan B dibuka adalah $1/15$; token C dan B dibuka $1/3$. Normalisasi menghasilkan $(1/3)/(1/15+1/3)=5/6$.

**E5.** Peluang tidak tabrakan $(7/8)(6/8)(5/8)(4/8)=105/512$. Peluang tabrakan $407/512$.

**E6.** Ada 45 pasangan; setiap pasangan memiliki peluang tabrakan $1/1000$. Batas 0.045 mengikuti union bound, meskipun kejadian pasangan tidak seluruhnya independen satu sama lain.

**E7.** $1-0.7^5=0.83193$.

**E8.** Peluang penerimaan $s=2p(1-p)\gt 0$. Peluang gagal $N$ kali $(1-s)^N\to0$. Pada setiap percobaan, peluang 01 dan 10 sama, masing-masing $p(1-p)$. Jumlah massa untuk keluaran 0 dan 1 identik, totalnya satu; masing-masing $1/2$.

**E9.** Nilai 3 mengalahkan 2; 5 mengalahkan 2 dan 4; 7 mengalahkan 2 dan 4. Lima dari sembilan pasangan bernilai $W>U$, jadi peluang $5/9$.

**E10.** Pada pasangan independen, dua hasil 01 dan 10 masing-masing bermassa $1/4$; peluang jumlah 1 adalah $1/2$. Pada pasangan selalu berlawanan, peluang jumlah 1 adalah 1. Kesamaan marginal tidak cukup untuk menyimpulkan peluang fungsi gabungan.

## Sumber dan lingkup

- Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, revisi 18 Mei 2015, Bab 16 §§16.1–16.5, hlm. 667–690, keluarga soal pada hlm. 691–696. [PDF resmi MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf). Cakupan diadaptasi dengan contoh asli: model empat langkah, massa nonuniform, kebijakan observasi, penghitungan tanpa pengembalian, nontransitivitas, tabrakan, ruang terhitung, serta ekstraksi bit adil. Pembuktian dan latihan disusun ulang untuk kesinambungan kurikulum ini.
- Peluang bersyarat, variabel acak, nilai harapan, varians, dan batas ekor akan dipisahkan pada bab berikutnya. Ini bukan pembuktian independensi keluaran sensor nyata, melainkan fondasi model matematis.
