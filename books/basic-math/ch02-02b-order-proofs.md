# Bab 2.2 B — Membuktikan batas, membandingkan pangkat dan menyelesaikan pertidaksamaan rasional

## 1. Mengapa batas lebih dari sekadar angka di garis?

Dalam [Bab 2.2 A](ch02-02-inequalities.md) kita membuktikan bahwa menambah bilangan yang sama mempertahankan urutan, pengali positif mempertahankan urutan, dan pengali negatif membalik urutan. Kita juga belajar menyelesaikan semua bentuk linear dan menggambar solusi menggunakan interval.

Sekarang kita akan melakukan sesuatu yang lebih sulit: mengetahui kapan urutan tetap berlaku setelah **dua** besaran berubah, kapan kebalikan membalik urutan, dan bagaimana berlaku ketika suatu pengali bergantung pada variabel.

Ambil dua pertanyaan.

Pertama: seseorang mengatakan $2<4$ dan $5<6$, lalu menyimpulkan $2\cdot5<4\cdot6$. Perhitungannya memang benar. Apakah metode "kalikan ruas kiri dengan ruas kiri, kanan dengan kanan" akan selalu benar? Coba $-4<-2$ dan $-3<-1$. Produk kiri 12 dan produk kanan 2. Arah justru berbalik.

Kedua: suatu model menanyakan kapan $(2x+1)/(x-3)<5$. Jika kita langsung mengalikan kedua ruas dengan $x-3$, kita mungkin mendapatkan ketentuan salah. Pengali itu bisa negatif, positif, atau nol. Ketiganya wajib dibedakan sebelum melanjutkan.

Tujuan bab ini bukan mengumpulkan resep kasus-kasus acak. Kita akan memakai sedikit prinsip yang sama berulang kali:

1. setiap pertidaksamaan memiliki domain;
2. selisih dua besaran dapat menunjukkan urutan;
3. tanda hasil kali bergantung tanda setiap faktor;
4. operasi yang bukan ekuivalensi membutuhkan penanganan terpisah; dan
5. tiap kasus harus dibuktikan meliputi semua kemungkinan.

Kredit utama: [R1 Serge Lang, Basic Mathematics, Bab 3 §4, hlm. 75–82](../../REFERENCES.md#r1). Hlm. 75–79 mendasari bukti urutan dan interval pada Bagian A; bagian ini melengkapi seluruh metode dan keluarga latihan pada hlm. 77–81: perkalian keterbatasan bertanda, invers, perbandingan silang dua arah, pangkat dan akar, pecahan gabungan berbobot, serta pertidaksamaan berpenyebut linear dan kuadrat.

Hlm. 82 tidak memuat materi tambahan; Bab 4 mulai hlm. 83. [R2 Ellis–Burzynski §5.7 dan §7.2](../../REFERENCES.md#r2) digunakan dalam Bagian A sebagai prasyarat pertidaksamaan linear dan grafik. Semua penjelasan, contoh dan latihan di sini dibuat baru. Pendalaman aturan pangkat akan diteruskan di 2.3 dan persamaan kuadrat umum di 4.3.

### 1.1 Kartu istilah lanjutan

| Istilah | Asal leksikal | Definisi operasional dan contoh/noncontoh |
|---|---|---|
| *Reciprocal*, kebalikan perkalian | Latin *reciprocus* (H15). | $1/a$ untuk $a\ne0$, satu-satunya bilangan yang bila dikalikan $a$ menjadi 1. $-a$ umumnya bukan kebalikan perkalian. |
| *Monotone*, monoton | Yunani *monotonos*, satu nada. | Di domain terurut, hasil hanya bergerak satu arah ketika masukan bertambah. Ketat naik jika $u<v$ selalu mengakibatkan $f(u)<f(v)$. $x^2$ bukan monoton pada seluruh real. |
| *Cross-multiplication*, perkalian silang | Gabungan *cross* (dari Latin *crux* melalui bahasa Nordik/Irlandia awal) dan *multiplication*; istilah operasi multiply telah diberi kredit H6/H16. | Membandingkan atau menyetarakan hasil kali diagonal dua pecahan, dengan syarat tanda penyebut. Cuplikan $a/b<c/d$ saja tidak cukup untuk memilih arah hasil. |
| *Mediant* | Akar leksikal Latin Akhir *mediare*, berada di tengah; lihat catatan di bawah. | Bentuk $(a+c)/(b+d)$ untuk pecahan yang ditulis dengan penyebut tertentu. Dengan penyebut positif hasil berada di antara. Ini bukan rumus penjumlahan pecahan atau rerata aritmetika biasa. |
| *Weight*, bobot | Inggris Kuno *wiht*, terkait *wegan*, menimbang. | Faktor yang menentukan kontribusi relatif suatu nilai dalam rerata berbobot; di sini bobot nonnegatif berjumlah satu. Dua bobot dengan jumlah nol tidak dapat dinormalisasi dengan membagi jumlahnya. |
| *Parameter* | Latin Baru, dari para- dan Yunani *metron*, ukuran. | Kuantitas yang dipilih untuk menetapkan anggota suatu keluarga aturan. Dalam $x^2<K$, $K$ mengendalikan batas sementara kita menyelesaikan untuk $x$. |
| *Induction*, induksi matematis | Latin *inductio*, dari *inducere*, membawa masuk. | Prinsip pembuktian bilangan asli: kasus awal dan implikasi langkah membenarkan semua kasus, bukan mengamati beberapa contoh. |
| *Root*, akar pangkat | Inggris Kuno *rot*, asal Nordik; padanan Latin *radix* terkait kata *radical*. | Akar utama orde $n$ dari $a\ge0$ adalah bilangan nonnegatif $r$ dengan $r^n=a$. Berbeda dari akar suatu persamaan yang berarti sembarang solusi persamaan itu. |
| *Quadratic*, kuadrat | Latin *quadratum*, dari *quadratus*, persegi. | Ekspresi derajat dua, misalnya $3x^2-7$. Bentuk $3x^2-3x^2+7$ menyederhana menjadi konstanta, bukan kuadrat. |
| *Rational expression*, ekspresi rasional | Kata rational dari akar yang berhubungan dengan *ratio* (H8/H14). | Hasil bagi dua polinomial pada masukan yang penyebutnya tidak nol. Contoh $(x+3)/(2x-1)$, bukan $1/\sqrt{x}$ sebagai bentuk polinomial dalam $x$. |

Kredit asal kata: [H18](../../REFERENCES.md#h18) untuk monotone, weight, parameter, root, induction, quadratic, cross, chart dan akar kata mediant; [H15](../../REFERENCES.md#h15) untuk reciprocal; [H8](../../REFERENCES.md#h8), [H14](../../REFERENCES.md#h14) untuk rational.

Entri kamus *mediant* yang dipakai untuk akar kata adalah pengertian musik; di sini kita hanya meminjam informasi leksikal, sedangkan definisi matematis diberikan dengan rumus dan teorema dari perkembangan R1 hlm. 80–81. Jangan mengira nama teknis itu membuktikan sifat "di antara".

## 2. Bukti perkalian dua pasang batas

Bayangkan dua sisi persegi panjang: lebar dipastikan berada di antara 2 dan 5, panjang antara 3 dan 8. Jika keduanya memang nonnegatif, luas pasti antara $2\cdot3=6$ dan $5\cdot8=40$. Mengapa? Apakah alasan bahwa setiap angka di kanan "lebih besar" cukup? Kita perlu mengubah dua sisi **satu demi satu**.

### 2.1 Kasus nonnegatif

**Teorema.** Jika $0\le a\le b$ dan $0\le c\le d$, maka

```math
ac\le bd.
```

Langkah pertama: $a\le b$, kalikan dengan $c\ge0$. Bila $c>0$, aturan perkalian positif memberi $ac\le bc$. Bila $c=0$, kedua hasil nol, sehingga relasi juga benar. Langkah kedua: $c\le d$, kalikan dengan $b\ge0$ sehingga $bc\le bd$, termasuk kasus $b=0$. Transitif memberi $ac\le bc\le bd$. Selesai.

Perhatikan bahwa kita memilih **bilangan yang sama** sebagai pengali dalam setiap langkah. Tidak ada aturan baru "ubah kedua faktor sekaligus" yang diasumsikan. Kita menurunkannya.

Bukti alternatif dengan selisih:

```math
bd-ac=b(d-c)+c(b-a).
```

Setiap suku di kanan nonnegatif: $b,c\ge0$ dan $d-c,b-a\ge0$. Jumlahnya nonnegatif. Maka $bd-ac\ge0$, yang menurut definisi sama dengan $ac\le bd$.

Jika $0<a<b$, $0<c<d$, maka kedua suku di kanan positif dan hasilnya ketat. Bahkan $0\le a<b$ dan $0\le c<d$ sudah cukup, sebab $b>0$ dan $d-c>0$. Tetapi satu relasi ketat saja belum selalu membuat hasil ketat: ambil $a=1,b=5,c=d=0$. Produk kiri dan kanan tetap nol. Pada bukti selisih, kesamaan terjadi tepat ketika kedua suku di kanan nol, sebab keduanya tidak mungkin saling meniadakan dengan tanda berbeda.

Contoh batas fisik hipotetis: sebuah bidang persegi panjang memiliki $2.8\le w\le3.1$ meter dan $4\le h\le4.5$ meter. Maka $11.2\le wh\le13.95$ meter persegi. Ini batas aljabar yang sah bahkan bila $w,h$ saling bergantung. Nilai ekstrem tercapai hanya jika pasangan nilai ekstrem yang sesuai memang diperbolehkan oleh kondisi model.

Noncontoh: $w=-3$ bukan panjang. Bila variabel dapat negatif, batas nonnegatif tidak boleh diterapkan begitu saja.

### 2.2 Kedua pasangan negatif

**Teorema.** Jika $a<b<0$ dan $c<d<0$, maka $ac>bd$.

Karena negatif dari negatif positif, mengalikan tiap relasi awal dengan $-1$ memberi

```math
0<-b<-a,\qquad 0<-d<-c.
```

Teorema sebelumnya dengan urutan positif ketat memberi $(-b)(-d)<(-a)(-c)$. Aturan tanda dua negatif menunjukkan $bd<ac$, yaitu hasil yang diminta.

Kita bisa membuktikannya langsung juga. Dari $a<b$ dan $c<0$, kita mendapat $ac>bc$. Dari $c<d$ dan $b<0$, kita mendapat $bc>bd$. Gabungkan menjadi $ac>bc>bd$. Ini bahkan menunjukkan dua tahapan yang dapat ditelusuri. Bila $a\le b\le0$ dan $c\le d\le0$, versi tak ketat $ac\ge bd$ berlaku dengan mempertimbangkan produk nol.

Contoh: $-8\le u\le-3$ dan $-7\le v\le-2$. Maka $3\le-u\le8$ dan $2\le-v\le7$. Karena $uv=(-u)(-v)$, diperoleh $6\le uv\le56$. Batas kecil adalah produk dua ujung yang **lebih besar** di urutan negatif, bukan dua ujung bawah asli.

### 2.3 Jika tanda bercampur

Tidak ada satu arah perkalian pasangan batas yang universal. Misalnya $-2<1$ dan $-7<2$ memberikan produk 14 di kiri dan 2 di kanan; sedangkan $-2<1$ dan $2<7$ memberikan $-4<7$. Dengan tanda berbeda, hubungan urutan tidak dapat ditentukan tanpa informasi tambahan.

Kita dapat tetap memberi batas perkalian dengan memeriksa empat produk pojok. Untuk $a\le x\le b$ dan $c\le y\le d$, misalkan $m$ nilai terkecil dari $ac,ad,bc,bd$ dan $M$ nilai terbesar. Maka $m\le xy\le M$.

Bukti tanpa mengasumsikan hasil. Pertama tahan $y$ tetap. Bila $y\ge0$, $ay\le xy\le by$; bila $y<0$, $by\le xy\le ay$. Dengan demikian $xy$ di antara dua hasil $ay$ dan $by$. Sekarang tahan masing-masing $a$ dan $b$ tetap. Berdasarkan tanda $a$, nilai $ay$ di antara $ac$ dan $ad$ (mungkin urutan ujung terbalik); berdasarkan tanda $b$, $by$ di antara $bc$ dan $bd$. Keduanya berada di $[m,M]$, maka $xy$ juga.

Contoh $x\in[-3,2]$, $y\in[-4,5]$. Produk pojok $12,-15,-8,10$. Batas $[-15,12]$. Karena kedua interval tertutup dan semua pasangan diperbolehkan dalam contoh, kedua batas benar-benar tercapai. Jika model hanya mengizinkan $x=y$, tidak semua pasangan pojok dapat diambil; batas masih sah tetapi bisa tidak tajam. **Batas tajam** berarti tidak bisa dipersempit tanpa kehilangan salah satu kemungkinan atau batas yang didekati.

Kredit: R1 hlm. 79, latihan tipe produk pasangan nonnegatif dan negatif; kasus campuran dan empat pojok merupakan pengembangan orisinal dari hukum urutan yang telah dibuktikan, bukan tambahan yang diklaim terdapat di sumber.

## 3. Kebalikan positif dan perbandingan silang

### 3.1 Mengapa yang lebih besar memiliki kebalikan lebih kecil?

Andaikan $0<u<v$. Kita hendak membuktikan $1/v<1/u$ tanpa mengandalkan beberapa pecahan sederhana. Karena $uv>0$, kita boleh membagi relasi $u<v$ dengan $uv$ tanpa pembalikan:

```math
\frac{u}{uv}<\frac{v}{uv}
\iff \frac1v<\frac1u.
```

Inilah bukti singkat yang menjaga syarat setiap tahap. Alternatifnya:

```math
\frac1u-\frac1v=\frac{v-u}{uv}>0,
```

karena pembilang dan penyebut sama-sama positif. Jadi hasilnya sama.

Contoh $u=3/8$, $v=1/2$. Kita tahu $3/8<4/8$. Kebalikannya $8/3>2$. Jika besaran diukur dalam "jam per unit" dan kebalikan dalam "unit per jam", urutan memang berbalik selama besaran waktu per unit positif.

Kasus $u<v<0$: produk $uv>0$ dan selisih $v-u>0$, maka bukti yang sama memberi $1/u>1/v$. Contoh $-5<-2$ tetapi $-1/5>-1/2$. Kebalikan turun (dalam arti ketat) pada masing-masing interval positif dan negatif. Ia **tidak** turun pada seluruh domain nonnol: jika $u=-1,v=2$, kita punya $1/u=-1<1/2=1/v$. Produk $uv<0$ menyebabkan arah berbeda. Jika salah satu nol, hasil bagi tidak ada.

Dengan kata lain, tanpa memeriksa domain suatu aturan monoton tidak boleh diperluas. Kita akan memakai ketelitian ini pada Logaritma dan Kalkulus nanti.

### 3.2 Membandingkan pecahan melalui pengali positif

**Teorema perbandingan silang.** Untuk $b>0,d>0$ dan pembilang real sembarang $a,c$,

```math
\frac ab<\frac cd\iff ad<bc.
```

Bukti arah maju: kalikan kedua ruas dengan $bd>0$. Ruas kiri $ad$, kanan $bc$. Bukti arah balik: dari $ad<bc$, bagi kedua ruas dengan $bd>0$, menghasilkan lagi $a/b<c/d$. Dua arah diperlukan karena kita ingin mengganti proposisi dengan syarat ekuivalen, bukan hanya konsekuensi sepihak.

Tanda pembilang tidak dibatasi. Contoh $-7/11$ dibanding $-5/8$: produk silang -56 dan -55, berarti $-7/11<-5/8$. Tidak perlu mendesimalkan atau memperkirakan. Versi $\le,\ge,>$ juga benar dengan arah asli jika kedua penyebut positif.

Untuk penyebut nonnol sembarang, tanda $bd$ yang menentukan: jika $bd>0$ arah tetap; jika $bd<0$ arah balik. Ini mengikuti bukti yang persis sama dengan memperhatikan tanda pengali. Contoh $(3/-4)<(1/2)$ benar; produk silang $3\cdot2=6$ dan $(-4)\cdot1=-4$, sehingga arah valid ialah $6>-4$, bukan $6<-4$.

Cara alternatif: normalisasikan tanda penyebut terlebih dahulu, misal $a/(-b)=(-a)/b$ bila $b>0$. Setelah penyebut positif, aturan standar tanpa pembalikan berlaku.

### 3.3 Kesalahan memperbandingkan pecahan

| Percobaan | Mengapa gagal | Yang sah |
|---|---|---|
| Membandingkan pembilang saja pada $3/20$ dan $2/5$ | Penyebut berbeda menentukan skala. | $3\cdot5<2\cdot20$. |
| Membandingkan penyebut dengan arah selalu terbalik | Pembilang belum tentu sama atau positif. | Untuk pembilang tetap positif, gunakan hukum kebalikan; untuk negatif, tandanya berpengaruh. |
| Mengalikan silang ketika penyebut nol | Proposisi pecahan asal tidak terdefinisi. | Periksa penyebut terlebih dahulu. |
| Menggunakan tanda $<$ setelah mengalikan faktor negatif | Mengubah himpunan solusi. | Balik arah atau buat penyebut positif dulu. |

Kredit R1 hlm. 80, tipe latihan invers serta perkalian silang dan konversnya. Perluasan keadaan tanda negatif dan cara menormalisasi adalah penurunan dari aturan dasar.

## 4. Pangkat dan akar: urutan pada domain yang tepat

Pada $0\le a<b$, bilangan $b$ lebih jauh dari nol ke kanan daripada $a$. Ketika dikuadratkan, apa yang terjadi?

```math
b^2-a^2=(b-a)(b+a).
```

Karena $b-a>0$ dan $b+a>0$ (bahkan jika $a=0$, $b>0$), selisih positif. Maka $a^2<b^2$. Ini pembuktian, bukan pengamatan visual.

Perhatikan syarat. $-6<-2$ tetapi $(-6)^2=36>4=(-2)^2$. Jika satu negatif dan satu positif, belum tentu arah mana: $-5<2$ menghasilkan $25>4$, sedangkan $-1<4$ menghasilkan $1<16$. Kuadrat hanya mengukur besar nilai tanpa tanda. Sebab $x^2=(-x)^2$, kuadrat tidak membedakan lawan. Hukum $x^2\ge0$ untuk setiap real meliputi kesamaan tepat ketika $x=0$.

### 4.1 Pangkat integer positif

**Teorema.** Jika $0\le a<b$ dan $n$ bilangan bulat positif, maka $a^n<b^n$. Kasus $n=1$ adalah asumsi. Untuk memahami peralihannya, lihat tiga pangkat berikut:

- Karena $a\ge0$ dan $a<b$, $a^2\le ab<b^2$; relasi terakhir ketat karena dikalikan $b>0$.
- Karena $a^2<b^2$, kita punya $a^3=a\,a^2\le a\,b^2<b\,b^2=b^3$. Pada ketaksamaan pertama kita mengizinkan $a=0$.
- Karena $a^3<b^3$, $a^4=a\,a^3\le a\,b^3<b\,b^3=b^4$.
- Karena $a^4<b^4$, $a^5=a\,a^4\le a\,b^4<b\,b^4=b^5$.

Kita melihat operasi yang sama dapat diulang. Tetapi menguji pangkat 1 sampai 5 **belum** merupakan bukti untuk semua $n$. Prinsip induksi matematis menyatakan: jika $P(1)$ benar dan untuk setiap bilangan bulat positif $k$, $P(k)\implies P(k+1)$, maka $P(n)$ benar untuk setiap bilangan bulat positif $n$.

Dalam teorema ini $P(k)$ adalah proposisi $a^k<b^k$ untuk $a,b$ tetap yang memenuhi $0\le a<b$. Kasus dasar $P(1)$ benar dari asumsi. Andaikan $P(k)$ benar. Oleh $a\ge0$, pengali $a$ memberi $a^{k+1}\le a b^k$.

Oleh $b^k>0$ (hasil kali berhingga bilangan positif), kalikan $a<b$ dengan $b^k$ untuk mendapat $a b^k<b^{k+1}$. Transitif memberi $a^{k+1}<b^{k+1}$. Dengan prinsip induksi seluruh proposisi benar. Prinsip tersebut dipakai di sini sebagai sifat dasar bilangan asli; kajian formal induksi dan penjumlahan berada di Bab 14.1.

Untuk relasi tak ketat $0\le a\le b$, kasus $a=b$ menghasilkan kesamaan untuk semua $n$, dan kasus $a<b$ menghasilkan ketat. Jadi pangkat berurutan ketat pada real nonnegatif. Pangkat nol dan pangkat negatif berbeda; kita tidak menyatakan teorema ini berlaku bagi $n=0$ atau semua eksponen real. Misalnya $2<5$ tetapi $2^0=5^0=1$, selama basis nonnol; kebalikan pangkat positif malah turun pada basis positif.

Pada domain real keseluruhan, pangkat ganjil bulat positif tetap naik ketat. Kita dapat membuktikan dengan tiga kasus: kedua bilangan nonnegatif sudah dibuktikan; bila kedua nonpositif, ambil lawan $-a>-b\ge0$, kemudian pangkat ganjil memberi $-a^n>-b^n$, setara $a^n<b^n$; bila $a<0<b$, tanda hasil pangkat ganjil berbeda.

Bila salah satu melewati nol tetapi tepat sama nol, kasus nonnegatif/nonpositif telah meliputnya. Untuk pangkat genap, negatif dari basis menghasilkan pangkat yang sama, sehingga pada domain nonpositif urutan justru turun ketat. Ini perluasan menggunakan aturan tanda, bukan asumsi tambahan.

### 4.2 Akar mempertahankan urutan di nonnegatif

Untuk $n$ integer positif dan $t\ge0$, kita gunakan akar utama $\sqrt[n]{t}$, juga ditulis $t^{1/n}$. Definisi: bilangan real nonnegatif $r$ dengan $r^n=t$. Keberadaan akar tersebut untuk bilangan real nonnegatif dipakai sebagai hasil dasar tentang bilangan real; pembuktian keberadaan lengkap memerlukan sifat kelengkapan atau teorema yang akan dipelajari lebih lanjut.

Kita dapat membuktikan **keunikan** dengan teorema pangkat tadi: jika ada dua akar nonnegatif berbeda, pangkat masing-masing berbeda, bertentangan dengan $r^n=t$.

Teorema: jika $0\le a<b$, maka $\sqrt[n]{a}<\sqrt[n]{b}$. Sebut $r=\sqrt[n]{a}$, $s=\sqrt[n]{b}$. Andaikan sebaliknya $r\ge s$. Jika $r=s$, $a=b$, salah. Jika $r>s$, teorema pangkat memberi $a=r^n>s^n=b$, juga salah. Trikotomi menyisakan $r<s$. Bukti ini tidak mengasumsikan terlebih dahulu bahwa fungsi akar monoton; ia diturunkan dari kekuatan pangkat yang telah dibuktikan.

Contoh: $\sqrt[3]{20}<3$ sebab $20<27$ dan $3^3=27$. Juga $\sqrt 5>2$ sebab $5>4$. Untuk membuktikan $\sqrt{5}<9/4$, perhatikan $5<(9/4)^2=81/16$ karena $80<81$ setelah dikalikan 16. Kedua sisi nonnegatif, maka ambil akar: $2<\sqrt5<9/4$. Ini batas **eksak**, bukan desimal tebak-tebakan.

Jangan menganggap $\sqrt{x^2}=x$ untuk semua real. Akar utama tak negatif, maka $\sqrt{x^2}=|x|$. Bukti: $|x|\ge0$ dan $|x|^2=x^2$, sehingga keunikan akar utama memberi identitas. Jika $x=-9$, $\sqrt{81}=9$, bukan -9.

Kredit: R1 hlm. 80, tipe latihan pembuktian kenaikan pangkat berurutan dan akar utama. Induksi formal diteruskan di R1 Bab 16 dan Math-Machine Bab 14.1. Pembahasan radikal lebih lanjut di 3.3–3.4.

## 5. Pecahan gabungan: dari rasio menuju mediant berbobot

Andaikan dua kelompok punya ukuran berbeda. Kelompok A menjawab benar 12 dari 20 pertanyaan, kelompok B 21 dari 30. Jika kedua kelompok digabung, tingkat benar keseluruhan ialah $(12+21)/(20+30)=33/50$. Angka ini berada di antara $12/20=3/5$ dan $21/30=7/10$. Mengapa harus demikian? Dan mengapa bukan $(3/5+7/10)/2$?

Kedua kelompok merupakan **unit pengamatan** yang diasumsikan tidak tumpang tindih, dan soal ini menganggap setiap pertanyaan memiliki bobot sama. Karena jumlah pertanyaannya berbeda, rerata kedua persentase saja umumnya tidak sama dengan rasio gabungan. Untuk memahami alasan, kita membuktikan teorema.

### 5.1 Satu pecahan di antara dua pecahan

Misalkan penyebut $b,d>0$ dan $a/b\le c/d$. Dari perbandingan silang didapat $ad\le bc$. Definisikan $m=(a+c)/(b+d)$ dari **representasi** pecahan yang diberikan. Kita hendak membuktikan $a/b\le m\le c/d$.

Bukti batas kiri: karena $b(b+d)>0$,

```math
m-\frac ab
=\frac{b(a+c)-a(b+d)}{b(b+d)}
=\frac{bc-ad}{b(b+d)}\ge0.
```

Pembilang nonnegatif dari asumsi urutan. Jadi $m\ge a/b$.

Bukti batas kanan: karena $d(b+d)>0$,

```math
\frac cd-m
=\frac{c(b+d)-d(a+c)}{d(b+d)}
=\frac{bc-ad}{d(b+d)}\ge0.
```

Jadi $m\le c/d$. Jika $a/b<c/d$, maka $bc-ad>0$ dan kedua kesimpulan ketat. Jika sama, $m$ tepat sama dengan kedua rasio awal. Tidak diperlukan pembilang positif; aturan juga berlaku bila salah satu atau keduanya negatif.

Misal $-3/4<-1/6$: gabungan $(-3-1)/(4+6)=-2/5$, dan benar $-0.75<-0.4<-1/6$. Perhitungan $(-3/4)+(-1/6)$ adalah operasi lain: hasilnya $-11/12$, bukan $-2/5$.

Sifat ini disebut sifat *mediant*. Satu hal yang perlu dicermati: mediant bergantung pada representasi. Misal $1/2$ dan $2/3$ menghasilkan $3/5$. Jika pecahan pertama ditulis $10/20$, nilai pertamanya tetap $1/2$, tetapi gabungan menjadi $12/23$. Keduanya berada di antara $1/2$ dan $2/3$, namun nilainya berbeda. Maka tidak boleh menganggap operasi ini terdefinisi hanya dari dua nilai rasional tanpa mengetahui bobot representasinya.

### 5.2 Koefisien pembobot positif

Sekarang berikan pengali $r>0$ pada pembilang dan penyebut kelompok kedua:

```math
m(r)=\frac{a+rc}{b+rd}.
```

Karena $b,d>0$ dan $r>0$, penyebut baru positif. Perhitungan selisih:

```math
m(r)-\frac ab=\frac{r(bc-ad)}{b(b+rd)},\qquad
\frac cd-m(r)=\frac{bc-ad}{d(b+rd)}.
```

Jika $a/b\le c/d$, kedua selisih nonnegatif; jika urutannya ketat, kedua selisih positif. Kita melihat secara eksplisit mengapa mengizinkan $r=0$ membuat batas kiri menjadi kesamaan: $m(0)=a/b$. Jika $r<0$, penyebut belum tentu positif dan sifat antara dapat gagal. Contoh $a=1,b=2,c=2,d=3,r=-1$: hasil $(1-2)/(2-3)=1$, padahal kedua nilai antara $1/2$ dan $2/3$; ia berada di luar. Pada $r=-2/3$ penyebut nol, tidak terdefinisi.

### 5.3 Apakah nilai gabungan meningkat jika bobot kedua bertambah?

Kita akan membuktikan bahwa jika $a/b<c/d$ dan $0<r<s$, maka $m(r)<m(s)$. Karena kedua penyebut positif, bandingkan hasil kali silang dengan menghitung selisih:

```math
\begin{aligned}
m(s)-m(r)
&=\frac{(a+sc)(b+rd)-(a+rc)(b+sd)}
{(b+sd)(b+rd)}\\
&=\frac{ab+ard+sbc+srcd-ab-asd-rbc-rscd}
{(b+sd)(b+rd)}\\
&=\frac{(s-r)(bc-ad)}{(b+sd)(b+rd)}.
\end{aligned}
```

Pembilang positif karena $s-r>0$ dan $bc-ad>0$; penyebut juga positif. Hasil positif. Jika rasio asal sama, hasil selisih nol untuk setiap bobot yang sah; jika rasio pertama lebih besar daripada kedua, arah perubahan terbalik. Bukti ini tidak menggunakan turunan.

Interpretasi: menambah kontribusi kelompok yang mempunyai rasio lebih tinggi akan meningkatkan rasio gabungan dalam kondisi model ini. Jika perbandingan awal tidak diketahui, kita tidak bisa menjamin arah. Ini bukan hukum statistik untuk setiap perubahan sampel nyata; ia berlaku tepat untuk dua rasio tetap dengan perubahan bobot yang kita definisikan.

Contoh A punya 9 keberhasilan dari 15, B 16 dari 20. Untuk $r=1$, $m(1)=25/35=5/7$; untuk $r=3$, $m(3)=57/75=19/25$. Kenaikan dapat diperiksa tanpa desimal: $5\cdot25=125<19\cdot7=133$.

### 5.4 Rerata berbobot sebagai bentuk ekuivalen

Dari sifat aljabar saja,

```math
\frac{a+rc}{b+rd}=
\frac{b}{b+rd}\frac ab+
\frac{rd}{b+rd}\frac cd.
```

Kedua koefisien di depan rasio nonnegatif dan jumlahnya 1 (positif ketat jika $r>0$). Ini memberi sudut pandang lain: rasio gabungan adalah rerata dari dua nilai dengan bobot sesuai ukuran penyebut.

Secara umum jika $\alpha,\beta\ge0$, $\alpha+\beta=1$, dan $u\le v$, maka

```math
u=\alpha u+\beta u\le \alpha u+\beta v
\le\alpha v+\beta v=v.
```

Masing-masing langkah memakai aturan perkalian nonnegatif dan penjumlahan. Bila $u<v$ dan $\alpha,\beta>0$, kedua ketaksamaan ketat. Jika salah satu bobot nol, hasil tepat salah satu ujung. Rerata aritmetika biasa hanyalah kasus $\alpha=\beta=1/2$. Pada dua kelompok awal, bobot 20/50 dan 30/50, tidak sama dengan setengah.

Jangan menjumlahkan rasio hanya dengan menjumlahkan pembilang dan penyebut: $1/2+1/2=1$, sedangkan mediant $(1+1)/(2+2)=1/2$. Sifat "berada di antara" berlaku untuk rerata dan bukan untuk jumlah biasa.

Kredit R1 hlm. 80–81, tiga keluarga hasil: pecahan di antara, pembobot parameter positif, dan perubahan arah ketika parameter bertambah. Penggunaan bahasa mediant, formulasi rerata berbobot dan contoh kelompok adalah pengembangan orisinal dari identitas yang dibuktikan.

## 6. Pertidaksamaan rasional: domain sebelum operasi

Ingat bahwa $(x+2)/(x-1)$ tidak memiliki nilai pada $x=1$. Bila kita membandingkannya dengan angka, pertanyaan sebenarnya ialah mencari semua $x$ di domain $D=\mathbb R\setminus\{1\}$ yang menjadikan perbandingan benar.

### 6.1 Metode kasus tanda penyebut

Cari solusi

```math
\frac{2x+1}{x-3}<5.
```

Langkah 1. Domain adalah $\mathbb R\setminus\{3\}$ karena penyebut $x-3$ tidak boleh nol.

Langkah 2. Pisahkan kasus positif dan negatif. Keduanya mencakup seluruh domain.

- **Kasus $x>3$**, penyebut positif. Kalikan dengan $x-3$ tanpa mengubah arah: $2x+1<5x-15$; kurangi $2x$, tambah 15; $16<3x$, sehingga $x>16/3$. Irisan dengan $x>3$ ialah $(16/3,\infty)$.
- **Kasus $x<3$**, penyebut negatif. Kalikan dengan $x-3$ dan balik arah: $2x+1>5x-15$. Maka $16>3x$, atau $x<16/3$. Karena sedang berada di kasus $x<3$, semua $x<3$ memenuhi syarat ini. Irisan ialah $(-\infty,3)$.

Langkah 3. Gabungkan dua himpunan, bukan mengambil irisannya:

```math
S=(-\infty,3)\cup(16/3,\infty).
```

Gambar skematis (garis tebal menyatakan solusi dan lingkaran kosong di kedua batas):

```text
◀══════════○─────────○══════════▶ x
           3        16/3
```

Mengapa gabungan? Agar masuk solusi cukup memenuhi salah satu kasus karena setiap $x$ nonnol-penyebut hanya dapat masuk salah satu kasus tanda. Irisan dipakai **di dalam** masing-masing kasus untuk memastikan asumsi tetap benar.

Uji: $x=0$ memberi $-1/3<5$, benar. $x=4$ memberi 9, salah. $x=6$ memberi $13/3<5$, benar. Batas $16/3$ memberi persamaan tepat, tidak termasuk; 3 bukan nilai yang dapat diuji, karena tak terdefinisi. Uji kecil ini bukan pengganti dua bukti kasus.

### 6.2 Kasus ketika salah satu cabang kosong

Cari solusi $(4-3t)/(2t+6)\ge2$. Domain $t\ne-3$.

Jika $t>-3$, penyebut positif, jadi $4-3t\ge4t+12$. Ini memberi $-8\ge7t$, sehingga $t\le-8/7$. Irisan $(-3,-8/7]$.

Jika $t<-3$, penyebut negatif, jadi $4-3t\le4t+12$. Ini memberi $t\ge-8/7$. Karena $-8/7>-3$, tidak ada $t$ yang sekaligus memenuhi $t<-3$ dan $t\ge-8/7$. Cabang kosong.

Hasil total $(-3,-8/7]$. Relasi tak ketat mengizinkan batas kesamaan $-8/7$ hanya karena penyebutnya di sana tidak nol. Titik -3 tetap dikecualikan.

Sekarang bandingkan $(3t-6)/(t-2)>3$. Pada domain $t\ne2$, pembilang $3(t-2)$ sehingga hasil bagi persis 3. Proposisi $3>3$ salah; solusi kosong. Jika tanda diganti $\ge$, seluruh domain menjadi solusi, yaitu $(-\infty,2)\cup(2,\infty)$. Titik yang dicoret tidak kembali hanya karena bentuk sederhana bernilai konstan.

### 6.3 Bentuk tanda satu hasil bagi

Ada cara yang sering lebih pendek untuk keluarga bentuk ini. Kurangi ruas kanan pada kedua ruas sehingga yang dibandingan adalah nol. Pada domain $Q(x)\ne0$,

```math
\frac{P(x)}{Q(x)}\mathrel{\square}k
\iff \frac{P(x)-kQ(x)}{Q(x)}\mathrel{\square}0.
```

Tentukan tanda faktor atas dan bawah. Tanda hasil bagi positif jika pembilang dan penyebut sama-sama positif atau sama-sama negatif; negatif jika tanda berbeda; nol jika pembilang nol dan penyebut tidak nol. Ini konsekuensi aturan tanda dari 2.1 B–C.

Contoh $(5-2x)/(x+4)\le1$. Pindahkan 1:

```math
\frac{1-3x}{x+4}\le0,\qquad x\ne-4.
```

Tanda pembilang berubah di $x=1/3$, tanda penyebut di $x=-4$. Untuk faktor linear $1-3x$ kita dapat membuktikan $1-3x>0$ tepat ketika $x<1/3$; untuk $x+4$, positif tepat ketika $x>-4$. Maka tabel tanda berikut **didasarkan solusi linear**, tidak semata menebak dari satu titik uji.

| Daerah | $1-3x$ | $x+4$ | Hasil bagi | Memenuhi $\le 0$? |
|---|---|---|---|---|
| $(-\infty,-4)$ | + | − | − | Ya |
| $x=-4$ | + | 0 | tak terdefinisi | Tidak |
| $(-4,1/3)$ | + | + | + | Tidak |
| $x=1/3$ | 0 | + | 0 | Ya |
| $(1/3,\infty)$ | − | + | − | Ya |

Jadi $(-\infty,-4)\cup[1/3,\infty)$. Kita menyebut perangkat ini *tabel tanda* (*sign chart*): pembagian domain menjadi bagian dengan tanda faktor diketahui. *Chart* berasal dari Latin *charta*, lembar papirus/dokumen; di sini tabel/gambar bantu; pembuktiannya tetap hukum tanda dan solusi linear.

Untuk polinomial lebih umum, menemukan semua titik perubahan tanda membutuhkan faktorisasi atau teorema lain; tidak boleh memakai satu titik uji tanpa membuktikan tanda konstan pada daerah itu. Materi ini diteruskan setelah 3.2.

Cara lain: setelah mengurangi ruas kanan, kalikan dengan $Q(x)^2>0$ pada domain. Hasil ekuivalen $(P(x)-kQ(x))Q(x)\mathrel{\square}0$. Ini menghilangkan pembagian tanpa membalik karena kuadrat positif. Namun larangan $Q(x)=0$ tetap wajib, dan sekarang kita harus menyelesaikan pertidaksamaan produk. Jangan menggunakan metode tersebut untuk mengabaikan domain.

Kredit R1 hlm. 77–78 dan 81 (metode kasus, tanda penyebut, interval solusi), dengan tabel tanda dan pengali kuadrat sebagai sintesis orisinal yang diturunkan dari hukum yang sama.

## 7. Pertidaksamaan kuadrat sederhana dan jarak

Kita ingin menyelesaikan $x^2<K$, $x^2\le K$, $x^2>K$, $x^2\ge K$ untuk konstanta real $K$. Kita belum memerlukan rumus kuadrat umum. Cukup gunakan akar dan nilai mutlak.

Jika $K>0$, sebut $r=\sqrt K>0$. Karena $x^2=|x|^2$, dan kuadrat monoton ketat pada nonnegatif, berlaku ekuivalensi dua arah

```math
x^2<K \iff |x|^2<r^2 \iff |x|<r
\iff -r<x<r.
```

Untuk langkah pertama kita hanya mengganti dengan identitas. Untuk langkah kedua kita memakai teorema kuadrat naik pada nonnegatif dan trikotomi: bila $|x|\ge r$, kuadratnya $\ge r^2$ sehingga tidak memenuhi. Untuk langkah terakhir, definisi nilai mutlak memisahkan kasus $x\ge0$ dan $x<0$.

Dengan alasan sama, $|x|>r$ berarti $x>r$ atau $x<-r$. Berbeda dari $\le$, daerah solusi adalah dua sinar luar.

| Relasi ketika $K>0$ | Solusi |
|---|---|
| $x^2<K$ | $(-r,r)$ |
| $x^2\le K$ | $[-r,r]$ |
| $x^2>K$ | $(-\infty,-r)\cup(r,\infty)$ |
| $x^2\ge K$ | $(-\infty,-r]\cup[r,\infty)$ |
| $x^2=K$ | $\{-r,r\}$ |

Contoh $x^2<7$ memberi $(-\sqrt7,\sqrt7)$. Tidak perlu membulatkan akar. Untuk $x^2\ge11$, hasil $(-\infty,-\sqrt{11}]\cup[\sqrt{11},\infty)$. Jangan tulis $x\ge\sqrt{11}$ saja, karena $x=-4$ juga menghasilkan 16 dan memenuhi.

Gambar skematis untuk ambang $r>0$ memperlihatkan perbedaan bagian dalam dan luar:

```text
x² < K:   ───────○═════════○─────── x
                -r         r
x² ≥ K:   ◀══════●─────────●══════▶ x
                -r         r
```

### 7.1 Ambang nol dan negatif

Jika $K=0$, $x^2<0$ tidak punya solusi, $x^2\le0$ hanya $x=0$, $x^2>0$ semua real kecuali nol, dan $x^2\ge0$ semua real. Jika $K<0$, kuadrat real selalu lebih besar dari $K$. Maka kedua relasi $<$ dan $\le$ kosong; kedua relasi $>$ dan $\ge$ seluruh real. Tidak perlu menulis akar real dari ambang negatif.

Pada persamaan $x^2=0$, satu-satunya solusi memang nol; jika $K<0$, tidak ada solusi real. Bilangan kompleks akan diperkenalkan kemudian, namun aturan urutan real tidak otomatis berlaku di sana: seandainya kompleks memiliki urutan yang kompatibel dengan operasi seperti real, $i^2$ harus nonnegatif sebab setiap kuadrat nonnegatif, tetapi $i^2=-1<0$. Ini kontradiksi. Kita baru akan mendefinisikan kompleks pada Bab 13.1.

### 7.2 Translasi pusat dan skala

Ekspresi $(x-h)^2\le K$, $K>0$, setara $|x-h|\le r$. Secara geometris ini berarti jarak dari $x$ ke $h$ tidak melebihi $r$, sehingga $x\in[h-r,h+r]$. Contoh $(t+3)^2<10$ memberi $-3-\sqrt{10}<t<-3+\sqrt{10}$. Pusatnya -3, bukan +3. Untuk $(5x-2)^2>9$, diperoleh $5x-2<-3$ atau $5x-2>3$, jadi $x<-1/5$ atau $x>1$.

Kesalahan umum "ambil akar kedua sisi dan buang tanda mutlak" dapat diperiksa dengan contoh $x=-2$ pada $x^2<9$. Nilai ini benar, tetapi jika menyatakan hanya $0\le x<3$ kita kehilangan semua solusi negatif. Jika menyatakan $x<3$ tanpa batas bawah, kita menambahkan $x=-100$ yang salah. Tafsirkan semua solusi, bukan hanya satu tanda.

Kredit R1 hlm. 81, latihan mencari interval kuadrat lebih kecil dan lebih besar dari konstanta kuadrat sempurna dan nonsempurna; perluasan relasi tak ketat, ambang negatif/nol dan translasi dibuktikan sendiri.

## 8. Pedoman memilih metode

Jangan sesuaikan metode dengan hasil yang diharapkan. Pilih dari bentuk proposisi awal.

- Dua nilai masing-masing diketahui dalam interval: periksa tanda sebelum mengalikan pasangan batas. Untuk tanda campuran hitung empat produk pojok.
- Membandingkan hasil bagi dengan penyebut diketahui: gunakan perkalian silang dengan syarat tanda.
- Membandingkan pangkat/akar: periksa nonnegativitas dan indeks; jangan menerapkan teorema pangkat positif pada eksponen nol/negatif.
- Menggabungkan rasio: ketahui bobot/representasi, gunakan selisih atau rerata berbobot.
- Menyelesaikan hasil bagi dengan penyebut variabel: domain terlebih dahulu, kasus tanda atau tabel tanda dengan bukti, gabungkan kasus, cek batas.
- Menyelesaikan kuadrat sederhana: identitas nilai mutlak dan periksa tanda ambang.

Untuk setiap bukti, coba katakan **di mana** setiap asumsi dipakai. Jika sebuah asumsi hilang, cari contoh penyangkal atau jelaskan perubahan rumus. Ini membangun kemampuan yang sama yang nanti dipakai ketika membaca teorema sistem persamaan, geometri, limit, dan turunan.

## 9. Latihan bertingkat

Kerjakan semuanya tanpa membuka pembahasan. Pada soal interval, sertakan domain, semua langkah kasus, notasi dan gambar skematis. Pada soal bukti, tuliskan alasan setiap relasi.

### A. Bukti urutan

1. Buktikan secara langsung dari $b-a>0$ bahwa $a<b$ mengakibatkan $-4a>-4b$.
2. Jika $0\le u\le v$ dan $0\le p\le q$, buktikan $up\le vq$ tanpa memakai aturan "kali kedua pasangan" sebagai premis.
3. Jika $u<v<0$ dan $p<q<0$, buktikan $up>vq$ dengan dua tahap perkalian.
4. Berikan contoh $0\le u<v$, $0\le p\le q$ sehingga $up=vq$.
5. Tentukan batas $xy$ jika $2\le x\le5$ dan $7\le y\le9$.
6. Tentukan batas $xy$ jika $-11\le x\le-4$ dan $-6\le y\le-2$.
7. Tentukan batas $xy$ jika $-4\le x\le3$ dan $-2\le y\le7$.
8. Dari $0<u<v$, buktikan $v/u>1$ serta $u/v<1$.
9. Buktikan $1/u>1/v$ jika $0<u<v$ atau $u<v<0$; berikan penyangkal jika tanda berbeda.
10. Jika $a/b\ge c/d$ dan $b,d>0$, buktikan relasi ekuivalennya pada produk silang dua arah.
11. Bandingkan $-11/13$ dan $-6/7$ tanpa desimal.
12. Bandingkan $2/(-9)$ dan $-3/10$ dengan perkalian silang; jelaskan tanda pengali.
13. Buktikan jika $0\le a<b$, maka $a^3<b^3$ dan $a^4<b^4$.
14. Tunjukkan langkah induksi bahwa $a^k<b^k$ ($0\le a<b$, $k\ge1$) mengakibatkan $a^{k+1}<b^{k+1}$.
15. Buktikan bahwa $\sqrt[5]{19}<2$ dan $\sqrt{10}>3$.
16. Berikan contoh yang menyangkal "jika $a<b$, pasti $a^2<b^2$"; jelaskan apa yang terjadi jika $a=b$.
17. Buktikan bila $0\le a<b$, akar utama orde $n\ge1$ dari $a$ lebih kecil daripada akar dari $b$.

### B. Pecahan berbobot

18. Temukan mediant dari $4/9$ dan $5/8$, lalu verifikasi dua batas dengan perkalian silang.
19. Hitung mediant dari $-8/5$ dan $3/10$ dan verifikasi urutan.
20. Dengan $a/b<c/d$ dan $b,d>0$, buktikan $(a+c)/(b+d)<c/d$ hanya melalui perbandingan silang.
21. Dengan kondisi yang sama, buktikan $a/b<(a+rc)/(b+rd)$ untuk $r>0$.
22. Buktikan dua selisih untuk $m(r)$ nonnegatif jika $a/b\le c/d$, dan sebut kapan kesamaan.
23. Buktikan rumus $m(s)-m(r)$ dan simpulkan arah jika $s>r>0$ tetapi $a/b>c/d$.
24. Untuk $a=2,b=7,c=5,d=9$, hitung $m(1),m(4)$ dan bandingkan menggunakan silang.
25. Berikan contoh bahwa mediant bergantung pada representasi.
26. Jika kelompok punya 8/12 dan 15/40 keberhasilan, hitung rasio gabungan dan bandingkan dengan rerata biasa dua rasio.
27. Buktikan sifat batas rerata berbobot untuk dua nilai $u\le v$ dan bobot tak negatif yang jumlahnya 1. Kapan hasil tepat di $u$?

### C. Pertidaksamaan rasional

28. Selesaikan $\frac{5x-7}{x-4}<2$.
29. Selesaikan $\frac{-4x+7}{x+3}<2$.
30. Selesaikan $\frac{-2x+9}{3x+2}>1$.
31. Selesaikan $\frac{-3x+7}{x-5}>3$.
32. Selesaikan $\frac{3x-5}{2x-7}>2$.
33. Selesaikan $\frac{7x+1}{3x-6}<4$.
34. Selesaikan $\frac{-2x+4}{-3x+9}\le1$.
35. Selesaikan $\frac{4x+5}{2x+1}\ge-2$.
36. Selesaikan $\frac{6x-12}{3x-6}\ge2$.
37. Selesaikan $\frac{6x-12}{3x-6}<2$.
38. Selesaikan $\frac{2x+9}{x-5}>2$.
39. Selesaikan $\frac{-3x+5}{x+1}\ge-3$.

### D. Kuadrat, pangkat dan interval

40. Selesaikan $x^2<25$.
41. Selesaikan $x^2>36$.
42. Selesaikan $x^2<6$.
43. Selesaikan $x^2>15$.
44. Selesaikan $x^2\le49$.
45. Selesaikan $x^2\ge8$.
46. Selesaikan $x^2\le0$.
47. Selesaikan $x^2>0$.
48. Selesaikan $x^2<-4$.
49. Selesaikan $x^2\ge-9$.
50. Selesaikan $(x-3)^2\le12$.
51. Selesaikan $(x+5)^2>16$.
52. Selesaikan $(3x+1)^2<25$.
53. Selesaikan $(7-2x)^2\ge9$.
54. Selesaikan $x^3>27$.
55. Selesaikan $x^4\le81$.

## 10. Pembahasan latihan

### A. Bukti urutan

1. $b-a>0$ dan $4>0$ memberi $4(b-a)>0$. Karena $4b-4a=(-4a)-(-4b)$, definisi urutan memberi $-4a>-4b$.
2. $v q-u p=v(q-p)+p(v-u)\ge0$ karena semua faktor masing-masing tak negatif. Maka $up\le vq$. Ini sekaligus kasus ketika salah satu faktor nol.
3. Kalikan $u<v$ dengan $p<0$ menjadi $up>vp$. Kalikan $p<q$ dengan $v<0$ menjadi $vp>vq$. Transitif memberi hasil.
4. Ambil $u=2,v=3,p=q=0$. Keduanya nol walaupun $u<v$.
5. Produk nonnegatif: $14\le xy\le45$.
6. Ubah ke lawan: $4\le-x\le11$ dan $2\le-y\le6$. Maka $8\le xy=(-x)(-y)\le66$.
7. Produk pojok $8,-28,-6,21$. Minimum -28, maksimum 21. Pembuktian empat pojok menjamin batas untuk seluruh pasangan.
8. Bagi $u<v$ dengan $u>0$, hasil $1<v/u$. Bagi $u<v$ dengan $v>0$, hasil $u/v<1$.
9. Selisih $1/u-1/v=(v-u)/(uv)>0$ pada kedua kasus karena pembilang dan produk positif. Jika $u=-2,v=1$, kedua kebalikan $-1/2<1$, justru arah naik.
10. Kalikan kedua ruas dengan $bd>0$ memberi $ad\ge bc$. Membagi $bd>0$ mengembalikan proporsi semula; jadi ekuivalen.
11. Produk silang $-11\cdot7=-77$ dan $-6\cdot13=-78$. Karena $-77>-78$, hasil $-11/13>-6/7$.
12. Pengali $(-9)\cdot10=-90<0$ membalik arah. Produk silang $20$ dan $27$; $20<27$, jadi $2/(-9)>-3/10$.
13. $a^2<b^2$ dari selisih kuadrat. Maka $a^3\le ab^2<b^3$; lalu $a^4\le ab^3<b^4$, masing-masing karena $a\ge0$ dan $b^j>0$.
14. Hipotesis $a^k<b^k$. Kali $a\ge0$ memberi $a^{k+1}\le ab^k$ (ketat bila $a>0$). Kali $a<b$ dengan $b^k>0$ memberi $ab^k<b^{k+1}$. Transitif.
15. $19<2^5=32$, maka akar orde 5 naik pada nonnegatif. $10>3^2=9$, maka $\sqrt{10}>3$.
16. $-7<-3$ tetapi $49>9$. Jika $a=b$, pangkat sama; tidak mungkin mendapat relasi ketat dari kedua nilai identik.
17. Tulis $r=\sqrt[n]a$ dan $s=\sqrt[n]b$. Bila $r\ge s$, monotonisitas pangkat pada nonnegatif memberi $a=r^n\ge s^n=b$, kontradiksi. Jadi $r<s$.

### B. Pecahan berbobot

18. $m=9/17$. Batas kiri memakai $4\cdot17=68<9\cdot9=81$; batas kanan $9\cdot8=72<5\cdot17=85$.
19. $m=(-8+3)/(5+10)=-5/15=-1/3$. $-8/5<-1/3$ karena $-24<-5$; $-1/3<3/10$ karena $-10<9$.
20. $a/b<c/d\iff ad<bc$. Tambah $cd$ sehingga $(a+c)d<c(b+d)$. Karena semua penyebut yang dipakai positif, membagi dengan $d(b+d)$ membuktikan $(a+c)/(b+d)<c/d$.
21. $ad<bc$; kalikan $r>0$ memberi $ard<brc$. Tambah $ab$: $a(b+rd)<b(a+rc)$. Bagi pengali positif $b(b+rd)$.
22. $m(r)-a/b=r(bc-ad)/[b(b+rd)]$ dan $c/d-m(r)=(bc-ad)/[d(b+rd)]$. Keduanya $\ge0$ karena $bc-ad\ge0$ dan $r>0$. Jika kedua rasio awal setara, pembilang nol; sebaliknya kesamaan salah satu selisih dengan $r>0$ memaksa $bc=ad$.
23. Selisih $(s-r)(bc-ad)/[(b+sd)(b+rd)]$. Dari asumsi rasio pertama lebih besar, $ad>bc$. Suku $s-r$ positif, penyebut positif, jadi selisih negatif dan $m(s)<m(r)$.
24. $m(1)=7/16$ dan $m(4)=22/43$. Silang $7\cdot43=301<22\cdot16=352$, jadi $m(1)<m(4)$.
25. Misalnya $2/3$ dan $4/5$ memberi $6/8=3/4$; menulis pertama sebagai $20/30$ memberi $24/35$. Keduanya antara dua nilai awal, hasilnya berbeda.
26. Gabungan $(8+15)/(12+40)=23/52$. Rerata biasa $(2/3+3/8)/2=25/48$. Bandingkan $23\cdot48=1104<25\cdot52=1300$, jadi rasio gabungan lebih kecil: kelompok yang rasio keberhasilannya lebih kecil memiliki lebih banyak pengamatan.
27. $\alpha u+\beta v-u=\beta(v-u)\ge0$ dan $v-(\alpha u+\beta v)=\alpha(v-u)\ge0$ karena $\alpha+\beta=1$. Hasil tepat $u$ iff $\beta=0$ atau $u=v$.

### C. Pertidaksamaan rasional

28. Domain $x\ne4$. Kurangi 2 pada kedua ruas: $\frac{3x+1}{x-4}<0$. Nol pembilang $-1/3$; tandanya ditentukan dari koefisien 3 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,-1/3)$: positif; $(-1/3,4)$: negatif; $(4,\infty)$: positif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(-1/3,4)$.
29. Domain $x\ne-3$. Kurangi 2 pada kedua ruas: $\frac{-6x+1}{x+3}<0$. Nol pembilang $1/6$; tandanya ditentukan dari koefisien -6 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,-3)$: negatif; $(-3,1/6)$: positif; $(1/6,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(-\infty,-3)\cup(1/6,\infty)$.
30. Domain $x\ne-2/3$. Kurangi 1 pada kedua ruas: $\frac{-5x+7}{3x+2}>0$. Nol pembilang $7/5$; tandanya ditentukan dari koefisien -5 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,-2/3)$: negatif; $(-2/3,7/5)$: positif; $(7/5,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(-2/3,7/5)$.
31. Domain $x\ne5$. Kurangi 3 pada kedua ruas: $\frac{-6x+22}{x-5}>0$. Nol pembilang $11/3$; tandanya ditentukan dari koefisien -6 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,11/3)$: negatif; $(11/3,5)$: positif; $(5,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(11/3,5)$.
32. Domain $x\ne7/2$. Kurangi 2 pada kedua ruas: $\frac{-x+9}{2x-7}>0$. Nol pembilang $9$; tandanya ditentukan dari koefisien -1 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,7/2)$: negatif; $(7/2,9)$: positif; $(9,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(7/2,9)$.
33. Domain $x\ne2$. Kurangi 4 pada kedua ruas: $\frac{-5x+25}{3x-6}<0$. Nol pembilang $5$; tandanya ditentukan dari koefisien -5 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,2)$: negatif; $(2,5)$: positif; $(5,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(-\infty,2)\cup(5,\infty)$.
34. Domain $x\ne3$. Kurangi 1 pada kedua ruas: $\frac{x-5}{-3x+9}\le0$. Nol pembilang $5$; tandanya ditentukan dari koefisien 1 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,3)$: negatif; $(3,5)$: positif; $(5,\infty)$: negatif. Nol pembilang termasuk karena penyebutnya tidak nol. Jadi $S=(-\infty,3)\cup[5,\infty)$.
35. Domain $x\ne-1/2$. Tambah 2 pada kedua ruas: $\frac{8x+7}{2x+1}\ge0$. Nol pembilang $-7/8$; tandanya ditentukan dari koefisien 8 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,-7/8)$: positif; $(-7/8,-1/2)$: negatif; $(-1/2,\infty)$: positif. Nol pembilang termasuk karena penyebutnya tidak nol. Jadi $S=(-\infty,-7/8]\cup(-1/2,\infty)$.
36. Domain $x\ne2$. Kurangi 2 pada kedua ruas: $\frac{0}{3x-6}\ge0$. Pembilang identik nol pada domain. Tanda hasil bagi: $(-\infty,2)$: nol; $(2,\infty)$: nol. Titik penyebut nol tetap terlarang. Jadi $S=(-\infty,2)\cup(2,\infty)$.
37. Domain $x\ne2$. Kurangi 2 pada kedua ruas: $\frac{0}{3x-6}<0$. Pembilang identik nol pada domain. Tanda hasil bagi: $(-\infty,2)$: nol; $(2,\infty)$: nol. Titik penyebut nol tetap terlarang. Jadi $S=\varnothing$.
38. Domain $x\ne5$. Kurangi 2 pada kedua ruas: $\frac{19}{x-5}>0$. Pembilang konstan positif. Tanda hasil bagi: $(-\infty,5)$: negatif; $(5,\infty)$: positif. Titik penyebut nol tetap terlarang. Jadi $S=(5,\infty)$.
39. Domain $x\ne-1$. Tambah 3 pada kedua ruas: $\frac{8}{x+1}\ge0$. Pembilang konstan positif. Tanda hasil bagi: $(-\infty,-1)$: negatif; $(-1,\infty)$: positif. Titik penyebut nol tetap terlarang. Jadi $S=(-1,\infty)$.

### D. Kuadrat, pangkat dan interval

40. Karena $5^2=25$, $|x|<5$. Jadi $(-5,5)$.
41. $|x|>6$. Jadi $(-\infty,-6)\cup(6,\infty)$.
42. $|x|<\sqrt6$. Jadi $(-\sqrt6,\sqrt6)$.
43. $|x|>\sqrt{15}$. Jadi $(-\infty,-\sqrt{15})\cup(\sqrt{15},\infty)$.
44. $|x|\le7$. Jadi $[-7,7]$.
45. $|x|\ge\sqrt8$. Jadi $(-\infty,-\sqrt8]\cup[\sqrt8,\infty)$.
46. Kuadrat tidak negatif dan nol tepat saat $x=0$. Jadi $\{0\}$.
47. Semua real nonnol: $(-\infty,0)\cup(0,\infty)$.
48. Kuadrat real tidak negatif, sehingga $\varnothing$.
49. Kuadrat selalu nonnegatif, jadi $\mathbb R$.
50. $-\sqrt{12}\le x-3\le\sqrt{12}$; tambah 3 menjadi $[3-\sqrt{12},3+\sqrt{12}]$.
51. $x+5<-4$ atau $x+5>4$, jadi $(-\infty,-9)\cup(-1,\infty)$.
52. $-5<3x+1<5\iff-6<3x<4\iff -2<x<4/3$. Jadi $(-2,4/3)$.
53. $7-2x\le-3$ atau $7-2x\ge3$. Bagi faktor negatif setelah kurangi 7: $x\ge5$ atau $x\le2$. Jadi $(-\infty,2]\cup[5,\infty)$.
54. Pangkat ganjil naik ketat pada real. $27=3^3$ maka $x>3$, yaitu $(3,\infty)$.
55. $x^4=|x|^4$ dan $3^4=81$. Karena pangkat naik pada nonnegatif, $|x|\le3$. Jadi $[-3,3]$.

## 11. Evaluasi penguasaan tanpa kunci

1. Buktikan ketaksamaan produk untuk dua pasangan nonnegatif dan nyatakan syarat bagi hasil ketat.
2. Buktikan produk negatif-negatif untuk dua pasangan yang masing-masing berurutan ketat negatif.
3. Tentukan batas hasil kali bila $u\in[-6,1]$ dan $v\in[-2,8]$. Buktikan keabsahan batas untuk seluruh pasangan.
4. Buktikan hukum invers positif dan berikan penyangkal bagi perluasannya melintasi nol.
5. Bandingkan $-9/17$ dengan $-7/13$ tanpa desimal.
6. Buktikan ekuivalensi perbandingan silang untuk penyebut berlawanan tanda.
7. Buktikan kenaikan pangkat positif integer pada nonnegatif dengan menyatakannya sebagai induksi.
8. Buktikan monotonisitas akar utama dari hasil nomor 7, bukan mengasumsikannya.
9. Buktikan batas mediant ketika penyebut positif dan rasio asal ketat. Jelaskan alasan kedua penyebut perlu diperiksa.
10. Untuk $m(r)=(a+rc)/(b+rd)$, buktikan identitas selisih $m(s)-m(r)$ dan arah perubahan pada tiga kemungkinan hubungan rasio.
11. Gunakan rerata berbobot untuk menjelaskan mengapa duplikasi jumlah pengamatan dalam salah satu kelompok mengubah rasio gabungan.
12. Selesaikan $(5x-8)/(x+2)<2$ dengan kasus tanda, gambar solusi.
13. Selesaikan $(3-2t)/(4t-5)\ge-1$ dengan tabel tanda; periksa titik domain yang dikeluarkan.
14. Selesaikan $(8y+16)/(y+2)\le8$ termasuk pengecualian domain.
15. Selesaikan $x^2<13$ dan $x^2\ge13$, bandingkan ujung dan arah arsiran.
16. Selesaikan $(2t+5)^2\le7$.
17. Klasifikasikan solusi $x^2\mathrel{\square}K$ untuk seluruh empat simbol bila $K=0$ dan bila $K<0$.
18. Jelaskan letak kesalahan pada "karena $u<v$ maka $1/u>1/v$" tanpa asumsi lain. Nyatakan dan buktikan versi yang sah.
19. Buktikan $2<\sqrt 5<23/10$ menggunakan pangkat, bukan pendekatan kalkulator.
20. Bentuk satu pertidaksamaan rasional dengan penyebut linear yang solusi benarnya dua sinar; buktikan bahwa hasil tersebut tepat.

Target 17/20; khusus nomor 1–4, 7–10, 12–14 dan 17 mesti dapat dijelaskan alasan dan domain. Jika jawaban interval terasa mudah tetapi pembuktian mediant atau syarat pangkat masih belum konsisten, ulangi §2–5. Tidak ada kewajiban berpindah ke bab berikut sebelum dapat mengapa metode bekerja.

## 12. Ringkasan audit sumber

Bersama [Bagian A](ch02-02-inequalities.md), kita sekarang mencakup R1 Bab 3 §4 secara lengkap pada taraf sumber: definisi urutan melalui kepositifan dan garis, tiga hukum urutan dan bukti, penambahan/pengurangan, produk pasangan positif/negatif, invers dan perbandingan silang dua arah, kuadrat/pangkat/akar, mediant dan dua versi pembobotan positif, seluruh bentuk interval, solusi pertidaksamaan linear/rasional melalui tanda penyebut, dan solusi kuadrat untuk ambang bilangan kuadrat maupun bukan kuadrat.

Bukti dan variasi latihan dibuat ulang. Evaluasi memeriksa kemampuan menurunkan aturan dan menangani kasus batas. Tidak ada klaim bahwa persamaan kuadrat umum, faktorisasi atau seluruh teori akar telah diselesaikan; sesi berikutnya Bab 2.3 melengkapi pangkat dan notasi ilmiah.
