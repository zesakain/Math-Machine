# Bab 2.1 A — Bilangan real, garis bilangan, urutan dan nilai mutlak

Pada tahap awal kita menghitung benda. Setelah itu kita mengenal nol, utang, pecahan, dan panjang yang tidak dapat dinyatakan sebagai hasil bagi dua bilangan bulat. Sekarang kita satukan semua bilangan tersebut ke dalam satu sistem: bilangan real.

Kita akan belajar membedakan posisi dari jarak, tanda dari operasi, serta pengertian "lebih besar" dari pengertian "lebih besar magnitudonya".

Ini bagian A dari Bab 2.1. Bagian B nanti menata sifat operasi real secara sistematis, membuktikan aturan aritmetika bertanda, dan mempraktikkannya. Jangan melompat ke pertidaksamaan sampai dapat membaca arah dan syarat pada bab ini.

**Prasyarat:** [Bab 0.1](ch00-01-numbers.md), [Bab 0.2](ch00-02-arithmetic.md), [Bab 0.3](ch00-03-rational.md), [Bab 1.1](ch01-01-language.md), [Bab 1.2](ch01-02-operation-laws.md), [Bab 1.4](ch01-04-logic.md).

**Target:** kamu dapat membuat dan membaca garis bilangan, mengklasifikasikan bilangan dengan semua himpunan yang memuatnya, membandingkan nilai termasuk bilangan negatif, menggambarkan interval dan himpunan diskret, menemukan bukti sifat dasar urutan, menjelaskan tanda yang melekat maupun operator lawan, menghitung nilai mutlak termasuk pengelompokan bertingkat, menentukan jarak dua koordinat, dan menyelesaikan persamaan nilai mutlak sederhana dengan alasan kasus per kasus.

## 1. Dari hitungan diskret menuju garis kontinu

Ambil sebuah batang ideal, dan bayangkan kamu dapat meletakkan tanda pada sembarang tempat sepanjang batang. Kita memilih satu titik sebagai 0. Di sebelah kanan, pilih titik lain sebagai 1. Kini jarak antara 0 dan 1 menjadi satu satuan.

Perpanjang garis ke kiri dan kanan tanpa batas. Seluruh bilangan bulat mempunyai posisi, tetapi antara 0 dan 1 juga ada $1/2$, $1/3$, $3/4$, dan banyak posisi lain. Apakah pecahan sudah cukup untuk mengisi semuanya?

Buat secara matematis sebuah persegi dengan panjang sisi 1. Diagonalnya menurut Pythagoras memiliki panjang $\sqrt2$. Kita telah membuktikan pada Bab 0.3 bahwa tidak ada pasangan bilangan bulat $m,n$ dengan $n\ne0$ sehingga $(m/n)^2=2$.

Dengan menerima keberadaan akar kuadrat positif dari 2 di sistem real, kita menemukan bahwa garis bilangan memerlukan lebih dari bilangan rasional. Pythagoras dibuktikan lengkap nanti di unit geometri; contoh ini hanya motivasi geometri untuk sistem bilangan.

Kata **real** berasal dari Latin *realis*, terkait *res*, sesuatu atau benda. Nama ini tidak menyatakan bahwa jenis bilangan lain palsu atau bahwa bilangan real sama dengan benda fisik. Kelak ada pula bilangan kompleks, yang juga objek matematis sah.

Dalam bab ini "real" adalah nama sistem bilangan dengan representasi pada garis, operasi, urutan dan sifat kelengkapan. Secara pedagogis kita menerima sistem tersebut dahulu, lalu menelaah sifatnya. Konstruksi rigor melalui kelas aproksimasi atau potongan rasional dan pembuktian kelengkapan tidak dilakukan di bagian ini; pada tahap kalkulus kita akan memakai properti kelengkapan secara eksplisit.

Ada dua cara berintuisi tentang $\mathbb R$:

- Setiap titik pada garis ideal yang telah diberi satuan dan orientasi mempunyai tepat satu koordinat real, dan setiap real mempunyai tepat satu posisi.
- Setiap bilangan real dapat direpresentasikan dengan desimal, mungkin berhenti, mungkin tak berhingga. Representasi desimal tak berhingga dipahami sebagai nilai yang ditentukan oleh aproksimasi dengan lebih banyak digit, bukan pekerjaan menulis hingga digit terakhir.

Kedua model itu perlu teori lanjut untuk membuktikan ekuivalensinya. Pada tahap ini hubungan tersebut diterima sebagai sifat sistem real. Hati-hati: $0.999\ldots=1$ sehingga representasi desimal tertentu tidak unik; yang unik adalah posisi dan nilai yang direpresentasikan, bukan selalu urutan tulisan digit. Bab 0.3 telah menerangkan desimal berulang.

*Kredit akademik:* [R1](../../REFERENCES.md#r1), Bab 3 §1 hlm. 61–63 dan §2 hlm. 64–66; [R2](../../REFERENCES.md#r2), §2.3 hlm. 55–58. Etimologi [H14](../../REFERENCES.md#h14). Contoh persegi memanfaatkan pengenalan jarak pada [Bab 5.1](geometry/ch05-01-points-lines-distance.md); pembuktian formal teorema geometri tidak diklaim selesai.

## 2. Membangun garis bilangan

*Kredit akademik:* R2 §2.3 hlm. 55–56; R1 Bab 3 §1 hlm. 61. Kartu istilah berikut adalah untuk representasi, bukan teori pengukuran formal.

| Istilah | Asal kata | Makna yang akan dipakai |
|---|---|---|
| Koordinat (coordinate) | Berkaitan dengan *coordination*, Latin *ordinare*, menata, dengan *co-*, bersama | Bilangan yang mengidentifikasi posisi titik dalam sistem yang dipilih. |
| Titik asal (origin) | Latin *origo*, terkait *oriri*, bermula | Titik yang diberi koordinat 0. |
| Grafik (graph) | Pemakaian matematika terkait *graphic formula*, keluarga Yunani *graphein*, menulis | Pada garis bilangan, representasi titik/kumpulan titik yang koordinatnya memenuhi kondisi. |
| Satuan (unit) | Lihat pembahasan satuan Bab 1.3 B | Panjang acuan positif yang menyatakan satu langkah. |
| Interval | Latin *intervallum*, ruang di antara | Kumpulan real yang mencakup seluruh bilangan di antara batas yang ditentukan. |

Sediakan kertas atau buku catatan. Buat garis mendatar panjang dengan panah di kedua ujung. Panah tidak merupakan titik terakhir; itu penanda bahwa garis dapat diteruskan. Pilih satu titik relatif di tengah kertas dan beri label 0.

Pilih panjang satu unit (misalnya 2 cm pada kertas). Mulai dari 0, beri tanda pada jarak sama ke kanan, lalu ke kiri. Jangan mengubah skala ketika menggambar bilangan negatif.

```text
←───┬────┬────┬────┬────┬────┬────┬───→
   -3   -2   -1    0    1    2    3
                   ↑
               titik asal
```

Garis gambar di kertas bukan garis matematis lengkap. Ketebalan pensil, ujung halaman, dan ketepatan penggaris adalah keterbatasan representasi. Garis ideal memiliki titik untuk semua bilangan real, bukan hanya tanda pada bilangan bulat. Ketelitian gambar memberi perkiraan posisi; angka koordinat memberi makna tepat jika dinyatakan.

Misalnya letakkan $7/4=1.75$ di tiga perempat langkah dari 1 menuju 2. $-5/4=-1.25$ berada seperempat langkah ke kiri dari $-1$. Untuk $\sqrt2$ kita tahu $1^2<2<2^2$; karena kuadrat bilangan nonnegatif meningkat terhadap urutan (bukti diberikan di bawah), $\sqrt2$ berada antara 1 dan 2, sekitar 1.414.

Pada gambar kasar ia diletakkan di sekitar 1.4, tetapi koordinatnya tetap $\sqrt2$, bukan 1.4 tepat.

**Koordinat dan titik berbeda:** garis pada kertas dapat digeser atau diperbesar; kita masih menggunakan bilangan koordinat yang sama selama titik asal, orientasi dan satuan pada representasi ditransformasikan bersama. Bila hanya satuan acuan yang diganti, nilai koordinat suatu titik fisik bisa berubah. Jadi koordinat mengandung pilihan sistem. Contoh: posisi 3 meter dari titik asal juga 300 cm bila satuan acuannya sentimeter. Benda tidak berpindah ketika satuan diganti.

## 3. Klasifikasi: satu bilangan dapat menjadi anggota banyak himpunan

*Kredit:* R2 §2.3.3–2.3.5 hlm. 56–58; R1 Bab 3 §1 hlm. 61; [Bab 0.1](ch00-01-numbers.md) dan [0.3](ch00-03-rational.md). Etimologi [H14](../../REFERENCES.md#h14).

Kita sudah belajar bahwa himpunan adalah koleksi yang ditentukan oleh anggotanya. Simbol berikut membantu memahami jenis objek. Jangan menggolongkan bilangan berdasarkan bentuk tulisannya saja.

| Simbol | Nama | Anggota/definisi |
|---|---|---|
| $\mathbb N_+$ | Bilangan asli positif (natural numbers, *naturalis*, alam) | $\{1,2,3,\ldots\}$ |
| $\mathbb N_0$ atau $W$ | Bilangan cacah (whole numbers; *whole*, Inggris Kuno *hāl*, utuh) | $\{0,1,2,3,\ldots\}$ |
| $\mathbb Z$ | Bilangan bulat (integer, Latin *integer*, utuh) | $\{\ldots,-2,-1,0,1,2,\ldots\}$ |
| $\mathbb Q$ | Bilangan rasional (rational, Latin *rationalis*, terkait *ratio*) | Semua $m/n$ dengan $m,n\in\mathbb Z,\ n\ne0$ |
| $\mathbb R\setminus\mathbb Q$ | Bilangan irasional (irrational, awalan penyangkalan pada rational) | Real yang tidak rasional |
| $\mathbb R$ | Bilangan real | Semua koordinat real pada garis bilangan ideal |

Lang dan Ellis memakai konvensi yang berbeda untuk 0 pada bilangan asli. Pada bagian latihan ini gunakan $\mathbb N_+$ secara eksplisit jika mulai dari 1 dan $\mathbb N_0$ jika memasukkan 0. Dalam pola Ellis, $\mathbb N=\mathbb N_+$ dan $W=\mathbb N_0$.

Bab 0.1 telah menjelaskan bahwa konvensi Lang memasukkan 0. Ketika membaca sumber lain, periksa deklarasi penulisnya. Tidak ada perselisihan tentang bilangan 0 itu sendiri, hanya nama kumpulannya.

Notasi $\mathbb Z$ adalah konvensi bilangan bulat, $\mathbb Q$ konvensi bilangan rasional. Garis miring terbalik dalam $\mathbb R\setminus\mathbb Q$ berarti selisih himpunan: semua yang ada di kiri tetapi tidak di kanan, bukan pembagian aritmetis. Sebagian buku menggunakan $Ir$ untuk irasional. Maka hierarkinya:

```math
\mathbb N_+\subsetneq\mathbb N_0\subsetneq\mathbb Z
\subsetneq\mathbb Q\subsetneq\mathbb R.
```

Tanda $\subsetneq$ berarti himpunan bagian sejati. Mengapa sejati? Nol berada pada $\mathbb N_0$ tetapi bukan $\mathbb N_+$. $-1$ ada pada bulat tetapi bukan cacah. $1/2$ rasional tetapi bukan bulat. $\sqrt2$ real namun bukan rasional. Dengan demikian setiap inklusi mempunyai contoh anggota tambahan.

Klasifikasikan beberapa nilai:

| Bentuk | Nilai yang ditunjuk | Semua kategori di atas yang cocok |
|---|---|---|
| $15/5$ | $3$ | Asli positif, cacah, bulat, rasional, real |
| $0/9$ | $0$ | Cacah, bulat, rasional, real |
| $-12/3$ | $-4$ | Bulat, rasional, real |
| $1.25$ | $5/4$ | Rasional, real |
| $0.272727\ldots$ | $27/99=3/11$ | Rasional, real |
| $\sqrt2$ | akar positif dari 2 | Irasional, real |
| $7/0$ | tidak terdefinisi | Tidak satu pun; penulisan ini bukan nilai real. |

Perhatikan bahwa "pecahan" juga dapat dipakai untuk menyebut ekspresi $m/n$. Bilangan bulat tidak berhenti menjadi bulat jika ditulis sebagai pecahan. Semua bulat adalah rasional karena untuk setiap $n\in\mathbb Z$, kita punya $n=n/1$ dengan penyebut nonnol.

Konversnya salah: $5/3$ tidak bulat. Bisa dua rasional bukan bulat menghasilkan bulat? Tentu, $2/7+5/7=1$. Tidak ada bilangan yang sekaligus rasional dan irasional, sebab irasional didefinisikan sebagai real bukan rasional.

Setiap real masuk tepat salah satu dari dua kategori ini. Noncontoh irasional: $0.123123123\ldots$ mempunyai blok berulang, sehingga rasional meskipun tidak berhenti.

### Mengapa pembagian nol bukan bilangan kategori lain?

Definisi hasil bagi $a/b$ mencari satu bilangan $q$ sehingga $bq=a$, dengan $b\ne0$. Jika $b=0$ dan $a\ne0$, persamaan $0q=a$ tidak memiliki solusi karena $0q=0$. Jika $a=0$ juga, setiap real memenuhi $0q=0$, sehingga tidak menentukan satu hasil bagi tertentu.

Dalam kedua kasus $a/0$ tidak terdefinisi sebagai operasi real. $0/0$ bukan simbol untuk bilangan tak hingga, bukan bilangan irasional, dan tidak mempunyai nilai sah. Ungkapan bentuk tak tentu dalam kalkulus akan dibedakan dari evaluasi literal $0/0$.

### Desimal dan kelas rasional

Bab 0.3 membuktikan bahwa pecahan tereduksi mempunyai desimal berhenti tepat ketika penyebutnya hanya mempunyai faktor prima 2 dan 5. Untuk desimal tak berhenti, pembagian bersusun pada pecahan rasional hanya memiliki sejumlah sisa yang terbatas; jika tidak berakhir, sisa berulang dan digit setelahnya juga berulang periodik.

Sebaliknya, bila desimal akhirnya berulang, penggeseran dengan pangkat 10 mengurangi ekor yang sama dan menghasilkan persamaan yang mengungkapkannya sebagai pecahan.

Contoh baru, $u=0.1\overline{36}=0.1363636\ldots$. Kalikan 10 untuk membawa blok berulang ke depan, lalu 100 lagi untuk menyelaraskan ekor:

```math
\begin{aligned}
10u&=1.363636\ldots,\\
1000u&=136.363636\ldots,\\
990u&=135,\qquad u=135/990=3/22.
\end{aligned}
```

Kita memakai manipulasi desimal berulang yang dibenarkan Bab 0.3. Desimal tak berhenti dan tidak akhirnya periodik menyatakan irasional. Sebagai contoh konstruksi, tulis $0.101001000100001\ldots$ dengan satu angka 1 dipisahkan deret nol yang panjangnya makin besar.

Jika ada periode digit dengan panjang tetap yang berlaku akhirnya, dan blok itu mengandung 1, maka tak mungkin muncul ruas nol yang makin panjang tanpa batas. Jika blok tidak mengandung 1, sesudah suatu posisi semua digit nol, berlawanan dengan konstruksi.

Jadi tidak akhirnya periodik. Akar 2 adalah irasional dengan alasan yang berbeda (bukti paritas); $\pi$ juga irasional, tetapi teorema irasionalitas $\pi$ tidak dibuktikan di bab ini. Jangan memakai beberapa angka desimal pertama untuk membuktikannya.

## 4. Urutan, tanda, dan sifat kepositifan

*Kredit:* R1 Bab 3 §2 hlm. 64–66; R2 §2.3.6–2.3.10 hlm. 58–60 dan §3.2.2 hlm. 122. Kredit etimologi [H14](../../REFERENCES.md#h14).

**Positif** (*positive*, Latin *positivus* terkait *ponere*, meletakkan) berarti bilangan lebih besar dari nol. **Negatif** (*negative*, Latin *negativus*, terkait *negare*, menyangkal) berarti lebih kecil dari nol. **Tanda** (*sign*, Latin *signum*, penanda) melukiskan arah terhadap nol. Nol tidak positif dan tidak negatif; istilah nonnegatif berarti positif atau nol, sedangkan nonpositif berarti negatif atau nol.

Dalam representasi standar, bilangan di kanan nol positif, di kiri nol negatif. Namun kita juga memerlukan definisi aljabar yang tidak bergantung pada gambar. Pada pendekatan ini kita menerima dua dasar kepositifan real:

- Jika $a,b$ positif, maka $a+b$ dan $ab$ positif.
- Untuk setiap real $a$, tepat satu berlaku: $a=0$, $a$ positif, atau $-a$ positif.

Ini adalah sifat dasar (diasumsikan pada tahap ini), dipadukan dengan hukum operasi real yang diperkenalkan pada Bab 1.2. Kita akan menyusun kembali hukum operasi dalam 2.1 B. Definisikan $a>b$ jika $a-b$ positif. Simetrisnya $a<b$ berarti $b>a$. $a\ge b$ berarti $a>b$ atau $a=b$.

Secara geometris, $a>b$ berarti posisi $a$ lebih ke kanan daripada $b$. Tanda $>$ bukan berarti jarak lebih jauh dari nol: $-1>-6$ meskipun $-6$ lebih jauh dari nol.

### Apa yang dapat kita turunkan dari sifat tersebut?

**Trikotomi.** Terapkan dasar kedua pada bilangan $a-b$. Tepat satu: $a-b$ positif (jadi $a>b$), nol (jadi $a=b$), atau $-(a-b)=b-a$ positif (jadi $b>a$). Jadi tiga relasi itu saling mengecualikan dan mencakup seluruh kasus. Pembuktian tidak menghitung tiga contoh, melainkan memakai sifat umum untuk sembarang selisih.

**Transitivitas** (*transitivity*, Latin *transire*, melintas; lihat etimologi H14). Jika $a>b$ dan $b>c$, selisih $a-b$ dan $b-c$ positif. Jumlahnya $(a-b)+(b-c)=a-c$ juga positif. Maka $a>c$. Noncontoh penerapan: dari $a>b$ dan $c>b$ tidak dapat ditentukan hubungan $a,c$ tanpa informasi tambahan.

**Penjumlahan yang mempertahankan urutan.** Untuk sembarang real $k$,

```math
(a+k)-(b+k)=a-b.
```

Jika $a>b$, maka selisih tetap positif, jadi $a+k>b+k$. Arah terbalik juga berlaku karena dapat menambahkan $-k$. Ini menerangkan mengapa translasi pada garis menggeser dua titik tanpa mengubah urutan. Mengalikan pertidaksamaan dengan bilangan negatif perlu mengubah arah; kita buktikan dan praktikkan secara lengkap di Bab 2.2 setelah aturan tanda operasi ditata.

**Mengapa 1 positif?** Kita menerima $1\ne0$, identitas perkalian dan aturan $(-a)(-b)=ab$ yang diturunkan dari distribusi di Bab 1.2. Jika 1 bukan positif, dasar kepositifan kedua memaksa $-1$ positif. Dengan dasar pertama, hasil kali $(-1)(-1)=1$ harus positif.

Ini bertentangan dengan anggapan 1 tidak positif. Maka 1 positif. Karena jumlah dua positif tetap positif, $1+1=2$, $2+1=3$, dan seterusnya positif. Kita menunjukkan hubungan antara bilangan asli yang sudah dikenal dan aturan kepositifan baru.

**Tanda kuadrat.** Untuk $a\ne0$, jika $a>0$ maka $aa>0$. Jika $a<0$, maka $-a>0$ dan $(-a)^2=a^2>0$. Tetapi $0^2=0$. Jadi klaim yang benar ialah $a^2\ge0$ untuk seluruh real, dan $a^2>0$ jika dan hanya jika $a\ne0$. Pada latihan historis R1 hlm. 68 kalimat "positive" yang mencakup semua real membutuhkan pengecualian nol agar tepat menurut definisi kepositifannya sendiri. Kita tidak mengulangi kasus batas yang salah. Ini contoh membaca sumber secara kritis (Bab 1.4).

**Kuadrat meningkat pada domain nonnegatif.** Jika $0\le u<v$, maka $v-u>0$ dan $v+u>0$. Faktorkan $v^2-u^2=(v-u)(v+u)>0$. Jadi $u^2<v^2$. Klaim ini tidak berlaku pada semua real: $-4<-2$ namun $16>4$. Dengan domain yang benar kita dapat menempatkan $\sqrt3$ di antara 1 dan 2; untuk perkiraan lebih tajam, $1.7^2=2.89$ dan $1.8^2=3.24$, sehingga $1.7<\sqrt3<1.8$.

### Tidak ada real terbesar atau terkecil

Untuk setiap $x\in\mathbb R$, $x+1>x$ karena $(x+1)-x=1>0$. Demikian pula $x-1<x$. Jadi real tidak memiliki anggota terbesar maupun terkecil. Bilangan bulat juga demikian, karena $x\pm1$ tetap bulat. Positif tidak memiliki maksimum; negatif tidak memiliki minimum.

Bilangan cacah mempunyai minimum 0; bilangan asli positif minimum 1. Berbeda dengan koleksi tak terbatas, kumpulan bulat dua digit memiliki maksimum 99. Selalu sebut domain sebelum mengklaim maksimum atau minimum (Latin *maximus* terbesar dan *minimus* terkecil).

Antara dua bilangan real $a<b$ juga selalu ada satu real $m=(a+b)/2$: $m-a=(b-a)/2>0$ dan $b-m=(b-a)/2>0$ karena penyebut 2 positif, inversnya positif (jika $1/2$ negatif, $-1/2$ positif dan $2(-1/2)=-1>0$, kontradiksi).

Dengan mengulangi pemilihan titik tengah, kita mendapat tak berhingga banyak titik antara $a$ dan $b$. Khusus antara 0 dan 1, misalnya $1/2,1/4,1/8,\ldots$ berbeda satu sama lain dan semua berada di dalam. Ini menjelaskan kerapatan posisi, bukan bukti bahwa real memiliki kardinalitas tertentu.

Teori ukuran himpunan tak berhingga yang berbeda dengan bilangan bulat tidak diperlukan untuk memahami garis ini.

## 5. Menggambar himpunan bilangan: diskret versus interval

*Kredit:* R2 §2.3.9–2.3.12, hlm. 59–63. Terminologi interval diperkenalkan pada bagian 2 dan akan diterapkan untuk solusi pertidaksamaan Bab 2.2.

Diskret (*discrete*, keluarga Latin *discretus*, terpisah) dalam pembahasan garis berarti titik-titik tertentu tanpa mengikutsertakan seluruh posisi di antaranya. Kontinu (*continuous*, Latin *continuus*, berkesinambungan) menggambarkan bagian garis tanpa lompatan di dalam interval.

Ini gambaran intuitif, bukan definisi formal kontinuitas fungsi yang akan dipelajari di Calculus I.

Pertimbangkan kondisi $-2\le x<3$. Ini disebut pertidaksamaan majemuk (compound inequality), sebab menyatakan dua syarat sekaligus: $x\ge-2$ dan $x<3$. Jika domain bulat, objek yang memenuhi adalah $-2,-1,0,1,2$. Jika domain cacah, $0,1,2$. Jika domain asli positif, $1,2$. Jika domain real, ada tak berhingga titik; gunakan interval.

Dalam konvensi interval real:

| Notasi | Syarat |
|---|---|
| $(a,b)$ | $a<x<b$ |
| $[a,b]$ | $a\le x\le b$ |
| $[a,b)$ | $a\le x<b$ |
| $(a,b]$ | $a<x\le b$ |

Tabel mengasumsikan batas $a<b$. Tanda kurung biasa berarti batas tidak termasuk, siku berarti batas termasuk. Pada grafik, titik penuh menyatakan termasuk, titik kosong menyatakan tidak termasuk, garis di antaranya berarti semua real pada bagian itu termasuk. Tiap posisi di antara tanda unit juga ikut.

```text
Domain Z:   ●    ●    ●    ●    ●    ○
           -2   -1    0    1    2    3
Domain R:   ●════════════════════════○
           -2   -1    0    1    2    3
```

Dua gambar mewakili kondisi yang sama pada domain berbeda. Grafik pertama tidak mengarsir ruang di antara titik karena misalnya $-1.5$ bukan bulat. Dalam gambar kedua batas kanan 3 kosong, bukan berarti 3 dihapus dari seluruh garis real, hanya tidak anggota subset tertentu.

Untuk kondisi $x<3$ tanpa batas kiri, gunakan $(-\infty,3)$; tanda $\infty$ (infinity, Latin *infinitas*, tanpa batas) melukiskan tak berbatas, bukan suatu bilangan real yang dapat dimasukkan sebagai titik. Pada $a=b$ interval $[a,a]=\{a\}$; $(a,a)$ kosong.

Bila $a>b$, syarat maju $a\le x\le b$ mustahil, jadi koleksi kosong, bukan interval negatif. Panjang interval tidak sama dengan nilai batas.

Untuk pernyataan $x>2$ dan $x<-3$, tidak ada anggota real. Jika keduanya benar, transitivitas memaksa $2<-3$, yang salah. Bila kondisi yang sama disambungkan dengan "atau", ada banyak solusi di kedua sisi. Perhatikan bahasa logika, tidak sekadar garis.

## 6. Bilangan bertanda: membaca dua peran tanda

*Kredit:* R2 §3.2 hlm. 122–126 (seluruh seksi dan review), R1 Bab 3 §1 hlm. 61–62. Bab operasi selanjutnya akan memperluas teknik empat operasi. Di sini tujuan utamanya memahami tanda dan lawan.

Simbol plus dan minus sering membuat bingung karena masing-masing memiliki dua peran:

- Di depan satu bilangan atau ekspresi, tanda mempunyai satu operand (*unary*, satu masukan; keluarga Latin *unus* satu). $+5$ berarti 5, sedangkan $-(a)$ menunjuk lawan dari nilai $a$.
- Di antara dua ekspresi, plus atau minus adalah operasi dua operand (biner). $u+v$ berarti jumlah dan $u-v$ berarti selisih.

Untuk bilangan numerik dengan besar positif seperti 5, $-5$ dibaca “negatif lima”, $+5$ “positif lima”; tanda plus dapat ditinggalkan sehingga $5$ berarti angka positif. Pada $9-5$, bacakan “sembilan dikurangi lima”. Pada $9-(-5)$, bacakan “sembilan dikurangi negatif lima”.

Pada $-3+(-8)$, bacakan “negatif tiga ditambah negatif delapan”. Pembacaan ini menolong membedakan operasi dari penanda nilai.

Khusus simbol $-a$ dengan $a$ variabel, jangan menyebutnya pasti bilangan negatif. Kita belum mengetahui tanda $a$. Jika $a=4$, maka $-a=-4$ negatif. Jika $a=-4$, maka $-a=4$ positif. Jika $a=0$, $-a=0$. Tanda unary minus adalah operasi mengambil lawan, bukan instruksi menjadikan semua nilai negatif.

### Lawan dan invers aditif

Lawan (*opposite*, Latin *oppositus*, ditempatkan berlawanan) bilangan $a$ adalah $-a$, yakni koordinat yang simetris terhadap nol. Untuk $a=0$ lawannya sendiri; bukan dua titik berbeda. Dalam aljabar, lawan adalah invers aditif: $a+(-a)=0$.

Mengapa $-(-a)=a$ bukan sekadar aturan "minus ketemu minus jadi plus"? Invers aditif unik. Bila $a+b=0$, tambahkan $-a$ kedua sisi:

```math
(-a)+(a+b)=(-a)+0\ \Rightarrow\ b=-a.
```

Khusus $-a$, karena $(-a)+a=0$, maka $a$ adalah invers aditifnya yang unik. Di sisi lain menurut definisi invers dari $-a$ adalah $-(-a)$. Jadi $-(-a)=a$. Bukan aturan perkalian tanda, melainkan penerapan invers dua kali.

Contoh bentuk bertingkat: $-\{-[-(-12)]\}$. Mulai terdalam: $-(-12)=12$, lalu $-[12]=-12$, kemudian $-\{-12\}=12$. Empat tanda unary di depan 12 menghasilkan 12. Namun jika tanda-tandanya bukan semua unary, kamu harus mengikuti struktur operasi.

Misalnya $7-(-5)-(-4)$ adalah dua pengurangan, yang dapat ditulis $7+5+4=16$, sebab setiap pengurangan didefinisikan sebagai penjumlahan lawan: $a-b=a+(-b)$. Jangan "mencoret" dua tanda yang berjauhan tanpa memeriksa struktur.

Pada konteks fisik, tanda merupakan pilihan model. Pilih permukaan air sebagai nol dan arah atas positif. Posisi penyelam 3 meter di bawah air adalah $-3$ m; posisi 3 meter di atas permukaan adalah $+3$ m. Kedua magnitudo (magnitude, dari Latin *magnitudo*, kebesaran) sama, posisi berbeda.

Bila arah acuan dibalik, koordinat berubah tanda tetapi jaraknya tetap. Tidak semua angka fisik dapat negatif; panjang yang didefinisikan sebagai jarak tidak negatif, tetapi koordinat bertanda atau perubahan panjang bisa negatif.

## 7. Nilai mutlak: jarak tanpa arah

*Kredit akademik:* R2 §3.3 hlm. 127–131 (definisi geometris dan aljabar, pengelompokan, aplikasi dan review); R1 Bab 3 §2 hlm. 65–66, 69–70 (persamaan nilai mutlak dan simetri jarak). Etimologi [H14](../../REFERENCES.md#h14).

**Nilai mutlak** (*absolute value*; *absolute* berasal dari Latin *absolutus*, dilepaskan atau diselesaikan) adalah bilangan nonnegatif yang menyatakan jarak koordinat dari nol. Istilahnya tidak berarti membuang sembarang tanda minus di seluruh rumus. Notasinya $|a|$. Garis tegak di luar ekspresi mengelompokkan apa yang dihitung.

Lihat dua titik $-4$ dan $4$: masing-masing berjarak empat unit dari 0, tetapi pada arah berlawanan. Maka $|-4|=|4|=4$. Jarak nol dari nol adalah 0. Notasi absolut menghilangkan arah, bukan membalik semua bilangan.

Definisi aljabar dengan kasus yang saling mengecualikan:

```math
|a|=
\begin{cases}
a,& a\ge0,\\
-a,& a<0.
\end{cases}
```

Jika $a$ negatif, $-a$ positif menurut sifat kepositifan; jika $a$ nonnegatif, nilainya sendiri sudah nonnegatif. Jadi $|a|\ge0$ selalu. Sebaliknya $-|a|$ bisa negatif; tanda di luar pagar tetap beroperasi! $|-7|=7$, tetapi $-|-7|=-7$. Pagar mutlak bukan operator yang membuat seluruh ekspresi besar selalu positif. Contoh bertingkat:

```math
-\left|3-\left|-8\right|\right|
=-|3-8|=-|-5|=-5.
```

Penyelesaian dari bagian terdalam menjaga makna tanda. Pada $|a-b|$, kita belum mengetahui apakah $a-b$ positif. Bentuk itu sama dengan $a-b$ jika $a\ge b$, dan $b-a$ jika $a<b$. Satu rumus yang mengandung "jika" sering disebut definisi bagian demi bagian (*piecewise*, bagian-bagian); pilih kasus berdasarkan syarat, jangan keduanya dijumlahkan.

### Tiga sifat yang dapat dibuktikan langsung

Pertama $|a|=0$ jika dan hanya jika $a=0$. Jika $a=0$, definisi memberi 0. Jika $a>0$, $|a|=a>0$; jika $a<0$, $|a|=-a>0$. Jadi tidak ada real nonnol dengan nilai mutlak nol.

Kedua $|-a|=|a|$. Untuk $a>0$, $-a<0$, sehingga $|-a|=-(-a)=a=|a|$. Untuk $a<0$, $-a>0$, sehingga $|-a|=-a=|a|$. Jika nol, kedua sisi nol. Maka $|a-b|=|b-a|$ karena $b-a=-(a-b)$ dan sifat tadi berlaku pada seluruh real.

Ketiga $|ab|=|a||b|$. Jika salah satu nol, kedua sisi nol. Jika keduanya positif, hasil kali positif dan $|ab|=ab=|a||b|$. Jika keduanya negatif, $( -a)(-b)=ab$ positif, jadi $|ab|=ab=(-a)(-b)$. Jika $a>0,b<0$, hasil kali negatif: $a(-b)>0$ dan $ab=-a(-b)<0$, sehingga $|ab|=a(-b)=|a||b|$.

Kasus $a<0,b>0$ diperoleh dengan menukar faktor karena komutatif. Ini demonstrasi yang meliputi semua kemungkinan, tidak hanya contoh angka.

Sebaliknya $|a+b|=|a|+|b|$ **tidak selalu** benar: untuk $a=-3,b=5$, kiri 2, kanan 8. Untuk tanda sejenis berlaku kesamaan; pertidaksamaan yang selalu benar ialah $|a+b|\le |a|+|b|$, akan dibuktikan pada pembahasan urutan dan operasi berikutnya. Ini penting saat menggabungkan kesalahan pengukuran atau jarak.

### Hubungan dengan akar kuadrat utama

Kita menerima sifat real bahwa setiap bilangan positif memiliki akar kuadrat (R1 §2 hlm. 64–65). Selanjutnya, jika $r^2=k>0$, setiap solusi lain $t$ memenuhi $(t-r)(t+r)=0$ dari selisih kuadrat, jadi $t=r$ atau $t=-r$. Karena $k>0$, $r\ne0$ dan tepat satu dari $r,-r$ positif.

Definisikan $\sqrt k$ sebagai akar nonnegatif yang unik; khusus $\sqrt0=0$. Untuk semua $a$ real, $|a|$ nonnegatif dan kuadratnya $a^2$ baik saat $a\ge0$ maupun saat $a<0$. Oleh keunikan akar nonnegatif,

```math
\sqrt{a^2}=|a|.
```

Ini bukan $a$ untuk semua real. Contoh $\sqrt{(-9)^2}=9$, bukan $-9$. $\sqrt9$ berarti satu angka 3; solusi $x^2=9$ mencakup $\pm3$. Persamaan $x^2=0$ punya solusi tunggal 0, persamaan $x^2=-4$ tidak punya solusi real. Materi rasionalisasi, komposisi akar, persamaan radikal dan variasi latihan R1 Bab 3 §2 diteruskan pada Bab 3.3–3.4; bagian ini belum menutup seluruh §2.

## 8. Jarak dua titik, persamaan nilai mutlak, dan pengukuran

*Kredit:* R2 §2.3 hlm. 62 dan §3.3 hlm. 131; R1 Bab 3 §2 hlm. 66, 69–70. Tunjukkan alasan dengan definisi jarak dan sifat nilai mutlak.

Jarak (*distance*, Latin *distare*, berdiri terpisah) mengukur pemisahan. Pada garis bilangan, jarak dua koordinat $a,b$ adalah selisih yang nonnegatif. Bila $a\ge b$, jarak $a-b$; bila $a<b$, jarak $b-a$. Gabungan dua kasus ini:

```math
d(a,b)=|a-b|=|b-a|.
```

Huruf $d$ hanya nama besaran jarak. Misalnya jarak $-7$ ke $2$ ialah $|2-(-7)|=9$. Bukan $2-7=-5$. Jika diketahui $m>n$, jarak $m,n$ adalah $m-n$. Bila $-b>-a$, jarak $-a,-b$ ialah $(-b)-(-a)=a-b$, karena batas kanan $-b$. Ini menjelaskan mengapa jarak tidak bergantung pada arah perhitungan.

Jarak dan perpindahan berbeda. Dari posisi $-2$ ke 4, perpindahan $4-(-2)=6$, jarak 6. Kembali dari 4 ke $-2$, perpindahan $-6$, jarak juga 6. Total perjalanan 12, perpindahan setelah kembali nol. Jangan menyamakan nilai mutlak perpindahan akhir dengan total panjang lintasan yang memiliki beberapa tahap.

### Persamaan nilai mutlak

Misalkan $c$ real tetap dan $u$ real. Bila $c>0$, persamaan $|u|=c$ ekuivalen dengan $u=c$ atau $u=-c$. Untuk membuktikan, apabila $u\ge0$, definisi memberi $u=c$. Jika $u<0$, definisi memberi $-u=c$, sehingga $u=-c$. Sebaliknya kedua nilai memenuhi.

Jika $c=0$ hanya $u=0$, jika $c<0$ tidak ada solusi. Inilah alasan bentuk kasus, bukan mantra "langsung tambah ±".

Tentukan semua real dengan $|x-4|=6$. Secara geometri, kita mencari posisi berjarak 6 dari titik 4, yaitu kiri $4-6=-2$, kanan $4+6=10$. Secara aljabar:

```math
\begin{aligned}
|x-4|=6
&\Longleftrightarrow x-4=6\quad\text{atau}\quad x-4=-6\\
&\Longleftrightarrow x=10\quad\text{atau}\quad x=-2.
\end{aligned}
```

Substitusi kedua: $|10-4|=6$, $|-2-4|=6$. Tidak ada solusi lain menurut pembuktian di atas.

Contoh dengan koefisien, $|3x+2|=7$. Arah pertama $3x+2=7$ memberi $x=5/3$, arah kedua $3x+2=-7$ memberi $x=-3$. Cek: $|3(5/3)+2|=7$; $|3(-3)+2|=|-7|=7$. Jika tertulis $|0x+2|=2$, semua $x$ real memenuhi; jika $|0x+2|=3$, tidak ada solusi.

Jika $|2x-6|=0$, hanya satu solusi $x=3$; jika $|2x-6|=-1$, tidak ada solusi karena sisi kiri nonnegatif. Ketika nanti kita menyelesaikan pertidaksamaan nilai mutlak, jangan memakai rumus persamaan begitu saja.

### Tiga situasi konkret

1. Waktu hitung mundur acara menggunakan nol sebagai saat mulai. Pada $t=-75$ detik, acara belum dimulai dan jaraknya dari awal $|-75|=75$ detik. Waktu bertanda dan lamanya berbeda.
2. Saldo neraca $-450$ ribu rupiah menunjukkan kekurangan menurut konvensi saldo. Magnitudo utang $|-450|=450$ ribu rupiah. Tidak berarti akun berubah menjadi positif.
3. Sensor dikalibrasi pada acuan 0 mm; pembacaan $-1.8$ mm berarti simpangan bertanda ke arah negatif dan besarnya $1.8$ mm. Bila acuan 2.0 dan pembacaan 1.7, galat bertanda $1.7-2.0=-0.3$ mm, magnitudo $0.3$ mm. Angka berasal dari model/pengukuran; nilai mutlak menganalisisnya, tidak meningkatkan akurasi alat.

## 9. Latihan bertingkat

Kerjakan secara perlahan. Pada soal gambar, buat sendiri garis dengan satuan konsisten; jangan sekadar mencatat anggota jika diperintahkan menggambar. Pada soal bukti, tulis aturan yang digunakan.

### A. Klasifikasi, garis bilangan, urutan

1. Klasifikasikan masing-masing ke seluruh himpunan yang sesuai: $18/6$, $0$, $-7$, $-3/5$, $2.125$, $\sqrt3$.
2. Klasifikasikan $0/3$, $5/0$, $0/0$, $0.081081\ldots$; jelaskan mengapa bentuk yang bukan bilangan tidak mendapat kategori.
3. Mengapa setiap bilangan cacah adalah bulat tetapi tidak setiap bulat cacah? Beri penyangkal konvers.
4. Ubah $0.\overline{42}$ menjadi pecahan bentuk baku dan klasifikasikan.
5. Pada garis dari $-3$ sampai 3, gambar titik untuk $-2$, $-3/4$, $1.25$, $\sqrt3$, dan 3. Jelaskan urutan mereka.
6. Gambar semua bulat genap negatif dan bulat ganjil positif dalam $[-6,6]$.
7. Isi relasi yang benar untuk $-9\ \square\ -2$, $-4\ \square\ 0$, $2\ \square\ -0.1$, $-2/3\ \square\ -1/2$, $4/5\ \square\ 0.8$.
8. Pada domain real, adakah bilangan positif yang lebih kecil dari bilangan negatif? Jelaskan dari sifat kepositifan dan urutan.
9. Apakah ada maksimum real, maksimum bulat, minimum real, minimum bulat? Buktikan dengan operasi $+1$ atau $-1$.
10. Tentukan maksimum bilangan bulat positif dua digit dan minimum bilangan cacah. Apakah minimum asli positif sama?
11. Temukan tiga bilangan negatif real yang berbeda antara $-2$ dan $-1$.
12. Beri contoh dua rasional bukan bulat yang jumlahnya bulat.
13. Untuk $-4\le x<3$, tulis semua solusi jika domain $\mathbb Z$, $\mathbb N_0$, $\mathbb N_+$. Gambar masing-masing.
14. Gambar himpunan real $-4<x\le1$ dan tulis intervalnya.
15. Gambar $[-2,2]$, $[-4,-1]$ dan $[-3,0]$ pada tiga garis terpisah; tandai batas.
16. Tentukan himpunan $\{n\in\mathbb N_+: -9<n<-2\}$ dan $\{x\in\mathbb R: x>4,\ x<1\}$.
17. Suhu 6 derajat di bawah nol dinyatakan dengan koordinat apa? Suhu 9 derajat di atas nol? Sebut semua kategori keduanya.
18. Tentukan jarak antara $0,8$; $-6,0$; $-4,5$; $r,s$ dengan $r>s$; $-u,-v$ dengan $-v>-u$.

### B. Tanda, dasar urutan

19. Baca dengan kata-kata: $-7$, $+12$, $-(-6)$, $-4+7$, $-9+(-3)$, $2-(-8)$.
20. Apa lawan dari $13,-14,-(-8),0$? Apabila $p<0$, tanda $-p$ apa?
21. Jika tanda $q$ tidak diketahui, dapatkah kita menyatakan $-q$ negatif? Jelaskan tiga kemungkinan.
22. Sederhanakan $-\{-[-(-19)]\}$ dan $-[-(21)]$.
23. Sederhanakan $8-(-6)-(-11)$ dan $-[-(-9)]$.
24. Buktikan $-(-a)=a$ menggunakan keunikan invers aditif, termasuk kasus nol.
25. Gunakan sifat kepositifan untuk membuktikan $1>0$.
26. Buktikan jika $a>b$ dan $b>c$, maka $a>c$.
27. Tunjukkan klaim semua real memiliki kuadrat positif salah, lalu nyatakan perbaikannya dan buktikan.
28. Dengan $1.4^2$ dan $1.5^2$, buktikan $1.4<\sqrt2<1.5$.

### C. Nilai mutlak, jarak dan persamaan

29. Hitung $|-16|$, $|12|$, $|0|$, $-|-16|$, $-|12|$.
30. Hitung $-| -(-11)|$, $-(-|-8|)$, $|-|-9||$.
31. Hitung $|2-|-5||$ dan $|-(12-|-4|)|$.
32. Hitung $|14|-|-9|$, $|-3/4|$, $|-(3\cdot4)|$, $|-6|+|-8|$.
33. Hitung $(|-3|+|2|)^2$ dan $(|-4|-|4|)^3$.
34. Hitung $(|3|+|-5|)^2-(|-2|)^3$.
35. Hitung $-[|-13|-7]^2$ dan $\big[-(-|-6|+|2|)\big]^2$.
36. Buktikan $|a-b|=|b-a|$ untuk semua real.
37. Apakah $|a+b|=|a|+|b|$ selalu berlaku? Beri contoh benar dan salah.
38. Hitung $\sqrt{(-11)^2}$, $\sqrt0$; tentukan solusi $x^2=121$ dan $x^2=-1$ pada real.
39. Tentukan semua real dengan $|x+3|=5$.
40. Tentukan semua real dengan $|4x-1|=9$.
41. Tentukan solusi $|2x+6|=0$, $|x-5|=-3$, $|0x+7|=7$.
42. Waktu sebelum peluncuran ditulis $t=-95$ detik. Berapa lama sampai nol? Apa beda arah waktu dan besar selang?
43. Saldo sebuah usaha $-2730$ rupiah terhadap acuan nol. Tulis magnitudo kekurangannya menggunakan nilai mutlak.
44. Sensor menunjukkan $-0.85$ mm saat acuan 0. Jika acuan menjadi $+0.25$ dengan pembacaan tetap, berapa selisih bertanda dan magnitudo dari acuan baru?

### D. Review kumulatif dan jembatan operasi

45. Evaluasi $4+2(11-4)-3$ dan $3(9-4)+2(6+2\cdot5)$. Nyatakan kebenaran $3(10-2\cdot4)-2\cdot5\ge-4$.
46. Apakah $y<3$ dan $y\ge3$ ekuivalen? Terjemahkan "tujuh kali bilangan paling banyak 12."
47. Pada real, temukan $a$ sehingga $(3a)^2=3a^2$. Tulis faktorisasi dan alasan tidak ada solusi lain.
48. Sederhanakan $(2xy)^2(3x^2y^3)(5xy^2)$ dan $x^{n+2}x^4$ untuk $n$ bulat nonnegatif (ambil $x\ne0$).
49. Sederhanakan $(a^2b^3c)^3$ dan $(2x^2y^3/(5ab))^2$ dengan $a,b\ne0$.
50. Tulis ungkapan “enam kali jumlah $a$ dan $b$”; sebut sifat yang membuat $12+z=z+12$; sederhanakan $x^7y^6/(x^3y^2)$ dengan $x,y\ne0$.
51. Gambar semua bulat yang memenuhi $-5<x<2$. Pada garis lain gambar cacah yang memenuhi $-3\le x<2$.
52. Daftar asli positif dengan $-2\le x\le3$. Buat grafik real dengan syarat sama; jelaskan mengapa dua grafik tidak sama.

Review pangkat pada soal 47–50 memakai identitas pangkat, distribusi dan pembagian nonnol yang sudah diperkenalkan pada Bab 0.2, 0.3, 1.2, 1.3 A. Pembahasan sistematis eksponen dan notasi ilmiah tetap pada Bab 2.3; tidak menutup seksi sumber yang berbeda hanya karena review ini.

## 10. Pembahasan latihan

1. $18/6=3$: $\mathbb N_+,\mathbb N_0,\mathbb Z,\mathbb Q,\mathbb R$. $0$: $\mathbb N_0,\mathbb Z,\mathbb Q,\mathbb R$. $-7$: $\mathbb Z,\mathbb Q,\mathbb R$. $-3/5$: $\mathbb Q,\mathbb R$. $2.125=17/8$: $\mathbb Q,\mathbb R$. $\sqrt3$: irasional (dibuktikan di Bab 0.3), real.
2. $0/3=0$ cacah, bulat, rasional, real; $5/0$ tidak punya nilai karena $0q=5$ mustahil; $0/0$ tidak punya hasil bagi tunggal. $0.081081\ldots=81/999=3/37$, rasional, real.
3. Definisi cacah daftar 0 dan bulat positif; semuanya termasuk daftar bulat. $-2$ bulat tetapi tidak cacah.
4. $100u-u=42$ sebab blok panjang 2. $99u=42$, maka $u=42/99=14/33$, rasional real, bukan bulat.
5. Dari kiri: $-2,-0.75,1.25,\sqrt3\approx1.732,3$. Titik $-0.75$ seperempat unit di kanan $-1$, $1.25$ seperempat di kanan 1, akar 3 antara 1.7 dan 1.8. Semua titik penuh; jarak antartanda bulat konsisten.
6. Titik $-6,-4,-2,1,3,5$, semua penuh dan tidak dihubungkan.
7. Berturut-turut $<,<,>,<,=$. Pada pecahan negatif, $-2/3=-4/6<-3/6=-1/2$. Bentuk $4/5=0.8$.
8. Tidak. Untuk $p>0$ dan $n<0$, $-n>0$ sehingga $p-n=p+(-n)>0$. Jadi $p>n$.
9. Tidak ada keempatnya. Setiap kandidat $x$ real maupun bulat memiliki $x+1$ lebih besar dan $x-1$ lebih kecil pada domain sama.
10. Maksimum 99, karena bulat positif dua digit berada antara 10 dan 99 inklusif. Cacah minimum 0; asli positif minimum 1.
11. Misal $-7/4,-3/2,-5/4$; semuanya di antara $-2$ dan $-1$.
12. Misal $3/8+5/8=1$; keduanya bukan bulat.
13. Bulat: $-4,-3,-2,-1,0,1,2$. Cacah: $0,1,2$. Asli positif: $1,2$. Gambar tiap kumpulan sebagai titik penuh diskret.
14. $(-4,1]$: titik kosong $-4$, titik penuh 1, semua garis di antaranya.
15. Masing-masing dua titik penuh pada batas dan ruas di antaranya: $-2$ hingga 2, $-4$ hingga $-1$, $-3$ hingga 0. Tidak hanya titik bulat saja.
16. Kedua himpunan kosong. Tidak ada asli positif negatif; tidak ada real yang lebih besar dari 4 dan lebih kecil dari 1.
17. $-6$: bulat, rasional, real. $9$: asli positif, cacah, bulat, rasional, real. Satuan derajat mengikuti skala yang ditetapkan.
18. $8,6,9,r-s,u-v$; karena $-v>-u$, jarak terakhir $(-v)-(-u)=u-v$.
19. Negatif tujuh; positif dua belas; lawan dari negatif enam; negatif empat ditambah tujuh; negatif sembilan ditambah negatif tiga; dua dikurangi negatif delapan.
20. $-13,14,-8,0$; lawan bilangan $p<0$ adalah positif.
21. Tidak. Jika $q>0$ maka lawannya negatif; jika $q<0$ positif; jika $q=0$ nol.
22. Tanda terdalam $-(-19)=19$, kemudian $-(19)=-19$, kemudian $-(-19)=19$. Kedua $-[-(21)]=21$.
23. $8+6+11=25$. Bentuk kedua $-[-(-9)]=-9$.
24. $a+(-a)=0$, komutatif memberi $(-a)+a=0$. Invers aditif $-a$ unik, sehingga $-(-a)=a$. Terbukti juga untuk 0, karena $-0=0$.
25. Jika 1 tidak positif, karena nonnol maka $-1$ positif. Produk dua positif memberi $(-1)^2=1>0$, kontradiksi; jadi 1 positif.
26. $a-b>0,b-c>0$; jumlahnya $a-c>0$, maka $a>c$.
27. $0^2=0$ melanggar positif ketat. Semua kuadrat nonnegatif: positif dikali positif positif; untuk $a<0$, $(-a)^2=a^2>0$; untuk nol kuadrat nol.
28. $1.4^2=1.96<2$, $1.5^2=2.25>2$. Monotonisitas kuadrat pada domain nonnegatif terbukti di bagian 4, maka batas tersebut mengikuti.
29. $16,12,0,-16,-12$.
30. $-|11|=-11$; $-(-8)=8$; $|-9|=9$ setelah mengevaluasi pagar dalam.
31. $|2-5|=3$; $|-(12-4)|=|-8|=8$.
32. $5,3/4,12,14$.
33. $(3+2)^2=25$, $(4-4)^3=0$.
34. $(3+5)^2-2^3=64-8=56$.
35. $-(13-7)^2=-36$; $\big[-(-6+2)\big]^2=4^2=16$.
36. $b-a=-(a-b)$; karena $|-t|=|t|$ (bukti kasus di bagian 7), substitusi $t=a-b$ memberi kesamaan.
37. Benar misal $a=2,b=3$ (dua sisi 5). Salah jika $a=2,b=-3$ (kiri 1, kanan 5).
38. $\sqrt{121}=11$, $\sqrt0=0$. Solusi $x^2=121$ adalah $x=\pm11$, akar utama positif. Tidak ada solusi real untuk $x^2=-1$ karena setiap kuadrat nonnegatif.
39. $x+3=5$ atau $x+3=-5$; $x=2$ atau $x=-8$. Substitusi keduanya memberi 5.
40. $4x-1=9$ atau $4x-1=-9$. Solusi $5/2,-2$; substitusi memberi $|9|$ dan $|-9|$.
41. $2x+6=0\Rightarrow x=-3$; kedua tidak ada solusi; ketiga benar untuk setiap real karena $|7|=7$.
42. $|-95|=95$ detik; tanda negatif menunjukkan sebelum acuan, besar selang nonnegatif.
43. $|-2730|=2730$ rupiah; nilai saldo bertanda tetap negatif.
44. $-0.85-0.25=-1.10$ mm; besarnya $|-1.10|=1.10$ mm.
45. $4+14-3=15$; $15+2(16)=47$; $3(2)-10=-4$, memenuhi $\ge-4$ (kesamaan).
46. Tidak; kedua kondisi saling menegasikan pada real. Jika $u$ adalah bilangan itu, tulis $7u\le12$.
47. $9a^2=3a^2$, sehingga $6a^2=0$; bagi 6, $a^2=0$, sehingga $a=0$. Substitusi membenarkan.
48. $4x^2y^2\cdot3x^2y^3\cdot5xy^2=60x^5y^7$. Kedua $x^{n+6}$.
49. $a^6b^9c^3$; hasil kedua $4x^4y^6/(25a^2b^2)$, syarat $a,b\ne0$ tetap.
50. $6(a+b)$; komutativitas penjumlahan; $x^{7-3}y^{6-2}=x^4y^4$. Penyebut asal nonnol; bentuk hasil tidak memulihkan domain yang sejak awal dikecualikan.
51. Bulat $-4,-3,-2,-1,0,1$; cacah $0,1$. Pada masing-masing garis, tandai titik tersebut penuh tanpa menghubungkan titik-titiknya.
52. Asli positif $1,2,3$; grafik real $[-2,3]$ dengan kedua batas penuh dan semua titik di dalam. Misalnya $0$ dan $1/2$ termasuk real dalam interval tetapi bukan asli positif.

## 11. Evaluasi penguasaan tanpa kunci

1. Buat klasifikasi lengkap $-21/7,0,\sqrt2,5.070707\ldots,3/4$; jelaskan domain dan konvensi asli.
2. Mengapa $0/0$ tidak mempunyai hasil bagi tunggal? Mengapa $1/0$ tidak mempunyai satu pun hasil bagi?
3. Gambar $-2,-7/5,0,3/2,\sqrt3$ pada garis dengan skala konsisten.
4. Nyatakan semua anggota domain bulat, cacah, asli positif yang memenuhi $-3<x\le4$; ubah domain menjadi real dan gambar interval.
5. Buktikan secara aljabar tidak ada bilangan real terbesar maupun terkecil.
6. Dari $a<b$, buktikan $a+k<b+k$ untuk semua real $k$. Jangan hanya merujuk gambar.
7. Jelaskan mengapa negatif besar magnitudonya bisa lebih kecil nilainya. Beri dua contoh.
8. Jelaskan perbedaan makna minus pada $-s$ dan $3-s$; berikan satu kasus $-s$ positif.
9. Peroleh $-(-t)=t$ dari hukum operasi; gunakan untuk evaluasi $-\{-[-(-23)]\}$.
10. Tuliskan definisi $|t|$ dengan kasus dan buktikan $|t|=0$ jika dan hanya jika $t=0$.
11. Hitung $-\left|-(11-|-6|)\right|$ dan $-(-|-15|)$; jelaskan pagar yang dihitung dahulu.
12. Tentukan jarak antara $-5.2$ dan $0.6$, serta rumus jarak antara $r,s$ dengan $r<s$.
13. Jelaskan relasi $\sqrt{t^2}=|t|$ melalui keunikan akar utama.
14. Selesaikan $|2x-7|=5$, $|3x+1|=0$ dan $|x+2|=-4$, cek masing-masing.
15. Buat contoh koordinat bertanda dalam pengukuran fisik; pisahkan galat bertanda, besar galat dan asumsi model.
16. Sederhanakan $(2a^3b^2)^2(3ab)$; nyatakan apakah $|-5|+|-3|=|-5-3|$ benar dan berikan alasan.
17. Temukan bilangan asli positif terkecil, cacah terkecil, dan berikan bukti bahwa bilangan negatif real tidak punya anggota terkecil.

Target minimal 28 dari 34 poin (2 per soal). Jika tidak bisa membedakan kasus nol, arah pertidaksamaan, dan tanda dalam/luar nilai mutlak, ulangi bagian konsep terkait. Ketiga konsep ini prasyarat bab sesudahnya; kelulusan bukan sekadar jumlah angka benar.

## 12. Ringkasan dan jejak sumber

Kita kini mempunyai garis sebagai representasi real, klasifikasi bilangan, dasar kepositifan, definisi urutan, notasi interval, lawan bilangan, dan nilai mutlak yang ditentukan tanda. Semua jenis contoh dan latihan inti R2 §2.3, §3.2 dan §3.3, termasuk review di batas seksi, tercakup di bagian ini dan bab fondasi sebelumnya.

Pembahasan hukum operasi lengkap dan aritmetika real bertanda menyusul pada Bab 2.1 B. Seluruh R1 Bab 3 §§1–2 dibaca, tetapi sifat operasi, sistem dua objek berbasis paritas, rasionalisasi (termasuk pembilang), bentuk $c+d\sqrt a$ dan persamaan akar harus dituntaskan pada bagian B atau Bab 3.3–3.4 sebelum seksi sumber ditutup. Jangan salah memahami status membaca sebagai penyelesaian naskah.

- [R1](../../REFERENCES.md#r1), Serge Lang, *Basic Mathematics*, 1971, Bab 3 §1 hlm. 61–63 dan §2 hlm. 64–70 sampai sebelum heading §3. Kredit definisi real, positivitas, akar utama, nilai mutlak, metode penjelasan dan latihan.
- [R2](../../REFERENCES.md#r2), Ellis–Burzynski, *Elementary Algebra*, revisi 2009/PDF 2010, §2.3 hlm. 55–63 (hingga §2.4), §3.2 hlm. 122–126, §3.3 hlm. 127–131. Kredit representasi, klasifikasi, urutan, keterampilan membaca tanda, nilai mutlak dan aplikasi. Latihan disusun baru.
- [H14](../../REFERENCES.md#h14), terminologi real, koordinat, urutan dan tanda.
