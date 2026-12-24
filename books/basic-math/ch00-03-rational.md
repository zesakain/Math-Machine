# Bab 0.3 — Pecahan, desimal, persen dan bilangan rasional

*Prasyarat: Bab 0.1–0.2, terutama hukum operasi, keterbagian, faktor prima, FPB dan KPK. Bab ini merupakan perluasan dari bilangan bulat menuju bilangan rasional; pembahasan sistem real secara lengkap ada di Bab 2.1.*

## 1. Mengapa bilangan bulat belum cukup?

Empat orang hendak membagi tiga liter air sama rata. Kita dapat menulis persoalan itu sebagai $4x=3$. Jika $x$ harus bilangan bulat, tidak ada pilihan yang memenuhi. Dengan $x=0$, jumlah air yang dibagikan nol. Dengan $x=1$, diperlukan empat liter. Kita tidak kekurangan keterampilan berhitung: sistem bilangan bulat memang tidak memiliki solusi untuk soal ini.

Ubah cara pandang. Satu liter dibagi menjadi empat bagian yang sama. Masing-masing orang memperoleh satu bagian dari setiap liter, yaitu tiga bagian seperempat liter. Dari sini muncul objek baru: tiga per empat.

```math
x=\frac34,\qquad 4\cdot\frac34=3.
```

Dalam bab sebelumnya kita mengenal pembagian dengan sisa: $3=4\cdot0+3$. Itu menyajikan pembagian tiga benda diskret yang belum bisa dibagikan utuh. Sekarang kita ingin hasil bagi yang **tepat**, memakai unit yang dapat dibagi. Keduanya menjawab pertanyaan berbeda. Kita tidak mengganti aturan sisa oleh pecahan secara sembarangan.

### 1.1 Pembilang dan penyebut

Pilih sebuah unit dengan ukuran 1. Bagi secara sama besar menjadi $b$ bagian, dengan $b$ bilangan bulat positif. Setiap bagian memiliki ukuran $1/b$. Mengambil $a$ bagian menghasilkan $a/b$.

- **Pecahan** (*fraction*). Akar kata Inggris berasal dari Latin *frangere* melalui *fractio*, terkait pemecahan menjadi bagian. Dalam matematika, bentuk pecahan adalah notasi hasil bagi; bukan sekadar benda fisik yang sudah dipotong.
- **Pembilang** (*numerator*). Kata Latin *numerare* berarti menghitung. Pembilang mengatakan berapa kali unit bagian tersebut diambil. Pembilang 11 dibolehkan meskipun penyebutnya hanya 8: boleh ada lebih dari satu unit utuh.
- **Penyebut** (*denominator*). Berkaitan dengan *denominate*, memberi nama. Penyebut 8 menentukan unit yang diberi nama seperdelapan. Penyebut bukan jumlah benda yang pasti terlihat dalam gambar.

Contoh $11/8$ adalah satu unit penuh dan tiga kedelapan unit. Bentuk demikian biasa disebut pecahan tak wajar (*improper fraction*, *improper* dari Latin *improprius*, tidak sesuai bentuk biasa), yaitu pecahan nonnegatif dengan pembilang tidak lebih kecil dari penyebut positif.

Nilainya tetap sah. Sebaliknya pecahan wajar (*proper fraction*) memiliki pembilang nonnegatif yang lebih kecil dari penyebut positif. Bentuk $1\frac38$ disebut bilangan campuran (*mixed number*): konvensi penulisan jumlah bilangan bulat dan pecahan. Dalam konteks campuran, $1\frac38$ berarti $1+3/8$, bukan $1\cdot3/8$.

Perhatikan tanda: $-1\frac38$ menurut konvensi bilangan campuran berarti $-(1+3/8)=-11/8$. Agar tidak ambigu, tuliskan tanda kurung dalam ekspresi aljabar.

**Noncontoh:** enam potongan sembarang dari kue yang dibelah menjadi delapan bagian tidak otomatis merupakan $6/8$ dari kuantitas kue. Bagian harus berukuran sama untuk interpretasi hitungan bagian. Enam potongan yang masing-masing besar dan dua yang kecil menghasilkan proporsi yang lain.

### 1.2 Garis bilangan, arah, dan pembagian tepat

Pada garis bilangan, tandai 0 dan 1. Untuk penyebut 5, bagi ruasnya menjadi lima jarak sama. Titik ketiga setelah nol adalah $3/5$. Teruskan langkah sama melewati 1: titik keenam adalah $6/5$ dan titik ketujuh $7/5$. Bergerak ke arah berlawanan menghasilkan $-3/5$ pada jarak tiga perlima dari nol.

Pecahan dapat menjadi ukuran jarak (selalu nonnegatif), posisi relatif terhadap nol (dapat negatif), rasio dua ukuran, atau hasil bagi murni. Makna konteks tidak mengubah nilai bilangannya.

**Definisi.** Bilangan rasional adalah bilangan yang dapat dinyatakan oleh pasangan bilangan bulat $a,b$ dengan $b\ne0$, melalui notasi $a/b$. Himpunan semua bilangan ini diberi lambang $\mathbb Q$.

```math
\mathbb{Q}=\left\{\frac ab:a,b\in\mathbb{Z},\ b\ne0\right\}.
```

Tanda kurung kurawal berarti kumpulan objek yang memenuhi syarat setelah titik dua. $\mathbb Z$ adalah himpunan bulat dari Bab 0.1. Simbol $\mathbb Q$ merupakan konvensi, digunakan untuk himpunan hasil bagi (*quotients*); tidak perlu menebak nilai bilangan dari bentuk hurufnya.

*Rational* berasal dari Latin *rationalis* dan berkaitan dengan *ratio*, perhitungan atau perbandingan. Secara matematika, kata itu berarti keterwakilan sebagai hasil bagi dua bilangan bulat. Bukan penilaian terhadap pemilik angka sebagai orang yang berpikir rasional.

Setiap bulat $a$ termuat di dalam $\mathbb Q$ melalui $a/1$. Yang baru bukan bahwa bilangan bulat menghilang, melainkan bahwa pembagian nonnol bisa diselesaikan.

**Dasar pengetahuan:** penggunaan gambar merupakan intuisi dan model untuk kasus penyebut positif, bukan konstruksi logis lengkap. Untuk membangun rasional secara konsisten, kita menetapkan kapan dua pasangan bulat mewakili nilai yang sama, lalu menentukan operasi sehingga nilainya tidak tergantung pada penulisan yang dipilih. Ini sejalan dengan R1, yang memulai dari aturan perbandingan silang dan kemudian menurunkannya lagi menggunakan invers.

*Kredit: [R1 Lang, Basic Mathematics, 1971, Bab 1 §5, hlm. 26–28](../../REFERENCES.md#r1); [R2 Ellis–Burzynski, Elementary Algebra, §1.5, hlm. 18–20](../../REFERENCES.md#r2); sejarah leksikal istilah [H8](../../REFERENCES.md#h8).*

## 2. Dua bentuk tulisan, satu bilangan

Misalkan satu kertas diberi tanda pada setengah panjangnya. Jika kamu membagi panjang yang sama menjadi 12 bagian, tanda itu jatuh tepat pada batas bagian keenam. Jadi $1/2$ dan $6/12$ adalah dua nama untuk satu posisi. Bentuk-bentuk itu disebut pecahan senilai (*equivalent fractions*). Kata *equivalent* berkaitan dengan Latin *aequivalere*, mempunyai nilai atau daya yang setara.

### 2.1 Uji kesetaraan

Untuk bulat $a,b,c,d$ dengan $b,d\ne0$, tetapkan kriteria:

```math
\frac ab=\frac cd\quad\Longleftrightarrow\quad ad=bc.
```

Lambang $\Longleftrightarrow$ berarti berlaku kedua arah: jika kiri benar maka kanan benar, dan jika kanan benar maka kiri benar. Uji ini disebut perkalian silang (*cross-multiplication*) karena kita menghubungkan pembilang pecahan pertama ke penyebut kedua, dan sebaliknya. Persamaan hasil kali bulat mempunyai makna yang sudah tersedia sebelum operasi rasional dibangun.

Contoh: apakah $14/21=22/33$? Hitung $14\cdot33=462$ dan $21\cdot22=462$. Ya. Bentuk $14/21$ tidak harus disederhanakan dulu untuk menerapkan tes.

Noncontoh: $5/9$ dan $8/12$ bukan senilai meskipun selisih pembilang dan penyebut masing-masing empat. Sebab $5\cdot12=60$ tetapi $9\cdot8=72$.

Mengapa kita memilih kriteria itu? Untuk penyebut positif, kedua unit dapat diukur dengan bagian yang lebih kecil, berukuran $1/(bd)$. Pecahan pertama mempunyai $ad$ bagian kecil; pecahan kedua $bc$. Mereka berimpit bila hitungan bagian sama. Untuk penyebut bertanda, aturan yang sama konsisten secara aljabar.

Konsistensi bukan sekadar gambar. Setiap pasangan sama dengan dirinya sendiri: $ab=ba$. Jika $ad=bc$, juga $cb=da$; kesetaraan berlaku dua arah. Jika $ad=bc$ dan $cf=de$ dengan $b,d,f\ne0$, maka kalikan persamaan pertama dengan $f$, persamaan kedua dengan $b$:

```math
adf=bcf=bde.
```

Faktor $d$ nonnol dapat dicoret dengan hukum keterbagian/produk nol pada bulat, sehingga $af=be$. Jadi pasangan pertama senilai dengan pasangan ketiga. Ketiga sifat itu menjaga penggunaan tanda sama dengan: kesetaraan bersifat refleksif, simetris, dan transitif. Istilah-istilah tersebut akan diperdalam di 1.4; di sini maknanya adalah sama dengan diri sendiri, dapat dibalik, dan dapat dirantai.

### 2.2 Mengubah bentuk tanpa mengubah nilai

Untuk bilangan bulat $k\ne0$, $b\ne0$,

```math
\frac{ka}{kb}=\frac{a}{b}.
```

Bukti dengan uji silang: $(ka)b=a(kb)$ karena asosiativitas dan komutativitas. Kita boleh membagi pembilang dan penyebut dengan faktor bersama yang bukan nol, atau mengalikan keduanya dengan faktor nonnol yang sama. Istilah *cancellation* atau pencoretan berarti menghilangkan faktor yang sudah terbukti dapat ditiadakan, bukan mencoret simbol yang tampak serupa.

Contoh naik penyebut: $7/15$ hendak ditulis dengan penyebut 90. Faktor yang dibutuhkan $90/15=6$, sehingga $7/15=42/90$. Jika penyebut target 20, apakah bisa dengan pembilang bulat? Persamaan $7\cdot20=15m$ memberi $m=140/15=28/3$, bukan bulat. Jadi tidak ada representasi berpenyebut 20 dan berpembilang bulat. Ini bukan kegagalan rumus, tetapi batas target bentuk.

Contoh mencari penyebut: $9/14=27/n$. Syarat $n\ne0$ dan $9n=14\cdot27$, sehingga $n=42$; periksa ulang $27/42=9/14$.

Noncontoh: dari $8/13$, menambah 5 pada pembilang dan penyebut memperoleh $13/18$, bukan bilangan sama. Kita tidak mengalikan keduanya dengan faktor yang sama, dan $8\cdot18\ne13\cdot13$.

### 2.3 Tanda dan bentuk kanonik

Dengan memilih $k=-1$, kita memperoleh

```math
\frac{-a}{-b}=\frac ab,\qquad
\frac{a}{-b}=\frac{-a}{b}.
```

Satu tanda negatif memberikan nilai negatif bila pembilang dan penyebut asal positif. Dua tanda negatif memberi positif. Untuk menyatakan setiap bilangan rasional, kita sepakat memilih penyebut positif. Tanda negatif dipindahkan ke pembilang bila dibutuhkan. Dengan begitu $a/b>0$ persis ketika $a>0$ (dengan $b>0$). Nol dapat diwakili oleh $0/b$ untuk setiap $b\ne0$, karena $0\cdot1=0\cdot b$.

Bentuk paling sederhana (*lowest terms*) mempunyai penyebut positif dan FPB magnitudo pembilang dengan penyebut sama dengan 1. Ini disebut bentuk baku atau kanonik (*canonical*, berkaitan dengan kanon, yaitu aturan yang menjadi standar), yaitu bentuk yang ditetapkan oleh satu aturan pilihan. Bilangan nonnol memiliki penyebut dan pembilang dengan besar sekecil mungkin dalam konvensi tersebut.

**Teorema keberadaan.** Setiap rasional memiliki bentuk baku. Untuk $a/b$, ambil $b>0$ terlebih dahulu dan letakkan $g=\operatorname{FPB}(|a|,b)$. Karena $g$ benar-benar membagi keduanya, tulis $a=gu$ dan $b=gv$. Maka $a/b=u/v$. Jika $u,v$ masih memiliki faktor bersama $h>1$, maka $gh$ adalah pembagi bersama $a,b$ yang lebih besar daripada $g$. Ini bertentangan dengan definisi FPB. Untuk $a=0$, pilih $0/1$.

**Teorema keunikan.** Jika $u/v=w/z$ dengan $v,z>0$, $\operatorname{FPB}(|u|,v)=\operatorname{FPB}(|w|,z)=1$, maka $uz=wv$. Karena $v$ membagi $uz$ dan tidak berbagi faktor prima dengan $u$, semua faktor prima $v$ beserta eksponennya harus termuat dalam $z$ (keunikan faktorisasi dari 0.2). Jadi $v\mid z$. Secara simetris $z\mid v$. Kedua penyebut positif, sehingga $v=z$, lalu $u=w$. Jika pembilang nol, bentuk baku kedua sisi langsung $0/1$.

Contoh $-168/252$: $168=2^3\cdot3\cdot7$ dan $252=2^2\cdot3^2\cdot7$. Faktor bersama terbesar $2^2\cdot3\cdot7=84$. Bagi kedua suku melalui faktor 84; hasil $-2/3$. Metode faktor prima dan algoritme Euclid dari 0.2 sama-sama memungkinkan kita menemukan FPB.

Konsekuensi yang akan sangat penting: pembilang dan penyebut bentuk baku tidak mungkin keduanya genap. Bila keduanya genap, 2 merupakan faktor bersama, bertentangan dengan bentuk baku. Kita belum menggunakan fakta itu sebagai asumsi; ini konsekuensi definisi yang telah dibuktikan keberadaan dan keunikannya.

*Kredit: [R1 §5, hlm. 27–31](../../REFERENCES.md#r1), pembuktian reduksi dan interpretasi kesetaraan; [R2 §1.5, hlm. 18–22 sampai sebelum §1.6](../../REFERENCES.md#r2), reduksi lewat faktor prima, target pembilang dan penyebut. Pembuktian keunikan dan contoh di sini dikembangkan secara orisinal.*

## 3. Menjumlahkan berarti menyamakan ukuran unit

Bayangkan memperoleh tujuh seperdua belas meter tali, kemudian lima seperdua belas meter lagi. Kamu memiliki dua belas bagian seperdua belas; artinya satu meter. Model tidak memberi dua puluh empat bagian sebagai penyebut baru, karena ukuran setiap potongan tidak berubah.

```math
\frac ab+\frac cb=\frac{a+c}{b},\qquad b\ne0.
```

Untuk mengurangi, tambahkan lawan bilangan kedua: $a/b-c/b=(a-c)/b$. Dengan tanda berbeda, penjumlahan dua bilangan negatif menghasilkan negatif, dan penjumlahan positif menghasilkan positif. Campuran tanda bergantung magnitudo.

Jika unit bagian berbeda, samakan penyebut. Ada pilihan yang selalu berhasil: produk penyebut. Untuk $b,d\ne0$,

```math
\frac ab+\frac cd
=\frac{ad}{bd}+\frac{bc}{bd}
=\frac{ad+bc}{bd}.
```

Demikian pula $a/b-c/d=(ad-bc)/(bd)$. Formula tidak mengatakan bahwa setiap hasil harus memiliki penyebut produk. Hasil dapat direduksi, atau sejak awal kita memilih penyebut bersama yang lebih kecil.

### 3.1 KPK sebagai penyebut bersama terkecil

*Least common denominator* (LCD) adalah KPK dari penyebut positif dalam bentuk pecahan yang sedang dipakai. Kita menggunakan KPK karena penyebut target harus merupakan kelipatan masing-masing penyebut agar ekspansi memakai faktor bulat. Penyebut terkecil bukan FPB: FPB membagi angka asal, sedangkan penyebut bersama diperlukan untuk membuat partisi yang cukup halus untuk keduanya.

Contoh $11/18-5/24+7/36$. Faktorkan $18=2\cdot3^2$, $24=2^3\cdot3$, $36=2^2\cdot3^2$. KPK 72. Kalikan pecahan pertama dengan $4/4$, kedua dengan $3/3$, ketiga dengan $2/2$. Hitung:

```math
\begin{aligned}
\frac{11}{18}-\frac5{24}+\frac7{36}
&=\frac{44}{72}-\frac{15}{72}+\frac{14}{72}\\
&=\frac{43}{72}.
\end{aligned}
```

Mengapa tidak $11-5+7$ di atas $18-24+36$? Karena pembilang-pembilang semula menghitung unit berlainan. Satu delapan belas tidak sama panjang dengan satu dua puluh empat. Penyebut baru juga bukan hasil operasi pada hitungan unit, melainkan pilihan ukuran unit bersama.

### 3.2 Nol, lawan, sifat operasi dan urutan

Untuk semua rasional $q=a/b$, $q+0=(a+b\cdot0)/b=q$. Lawan aditifnya adalah $-a/b$, karena jumlah dua pembilang nol. Jika $q+r=0$, tambahkan $-q$ ke kedua sisi, maka $r=-q$. Jadi lawan unik. Kita mengenali argumen yang sama dari bilangan bulat karena hukum operasinya juga berlaku di rasional.

Komutativitas penjumlahan dapat dicek dari formula: $ad+bc=cb+da$ dan $bd=db$. Asosiativitas bisa dibuktikan dengan menyamakan penyebut tiga pecahan. Untuk $b,d,f$ nonnol dan pembilang $a,c,e$, kedua cara pengelompokan memberi $(adf+bcf+bde)/(bdf)$. Distribusi dapat dicek secara serupa di bagian 4. Ini menjelaskan mengapa teknik menjumlahkan dengan lawan yang digunakan di 0.1 tetap valid.

Untuk membandingkan pecahan, pilih penyebut positif yang sama. $7/12$ versus $5/8$: penyebut bersama 24, pembilang 14 dan 15, sehingga yang pertama lebih kecil. Aturan silang untuk urutan $a/b<c/d$ jika $ad<bc$ hanya berlaku langsung bila $b,d>0$. Jangan gunakan pertidaksamaan silang sembarangan dengan penyebut negatif: rapikan tanda terlebih dahulu. Kesetaraan silang tidak mempunyai pembatasan tanda tersebut.

Jika ingin titik di antara dua rasional berbeda, ambil rata-rata keduanya. Misalkan $r<s$. Maka $r < (r+s)/2 <s$ karena selisih pada masing-masing sisi $(s-r)/2$ positif. Nilai tengah ini juga rasional. Jadi tidak ada rasional yang tepat menjadi bilangan rasional berikutnya. Berbeda dari bulat, kita dapat menyisipkan bilangan rasional lain antara pasangan mana pun yang berbeda.

**Epistemologi:** penjumlahan rasional dibangun melalui rumus produk penyebut. Hukum yang diwariskan dari bulat diperiksa, bukan hanya disalin dari intuisi potongan kue. Sifat urutan formal dan sifat real diperluas di 2.1–2.2.

*Kredit: [R1 §5, hlm. 30–34](../../REFERENCES.md#r1); [R2 §1.6, hlm. 25–28 sebelum §1.7](../../REFERENCES.md#r2).*

## 4. Perkalian: bagian dari suatu bagian

Jika setengah dari sebuah persegi panjang diwarnai, lalu tiga per lima dari bagian yang berwarna dipilih, berapa bagian dari seluruh persegi panjang yang terpilih? Bagi satu arah menjadi dua dan arah lain lima sehingga terbentuk sepuluh persegi panjang kecil yang sama. Empat? Bukan. Setengah memilih satu dari dua kolom, tiga perlima memilih tiga dari lima baris pada kolom itu; terpilih tiga dari sepuluh sel.

```math
\frac ab\cdot\frac cd=\frac{ac}{bd},\qquad b,d\ne0.
```

Untuk pembilang/penyebut positif, model luas menampakkan pengalian jumlah sel yang dipilih dan jumlah sel total. Formula yang sama ditetapkan dengan tanda dan bilangan bulat; aturan tanda berasal dari 0.2.

Kita perlu memastikan rumus tidak bergantung pada bentuk pecahan yang dipilih. Misalnya $a/b=A/B$ dan $c/d=C/D$, sehingga $aB=bA$ dan $cD=dC$. Kalikan kedua persamaan: $acBD=bdAC$. Inilah kesetaraan silang $ac/(bd)=AC/(BD)$. Untuk penjumlahan, gunakan kesetaraan yang sama: $(ad+bc)BD=(AD+BC)bd$ setelah distribusi, dengan mengganti $aB$ menjadi $bA$ dan $cD$ menjadi $dC$. Kedua operasi benar-benar operasi atas nilai rasional, bukan pilihan pasangan tulisan.

Sebagai pemeriksaan distribusi, misalkan $r=a/b,s=c/d,t=e/f$. $r(s+t)$ menghasilkan $a(cf+de)/(bdf)$, yaitu $(acf+ade)/(bdf)$. Untuk $rs+rt$, samakan penyebut $bd$ dan $bf$ dengan $bdf$; hasilnya juga $(acf+ade)/(bdf)$. Asosiativitas perkalian mengikuti pengelompokan tiga pembilang bulat dan tiga penyebut bulat; komutativitas dari pertukaran faktornya. Unsur satu memenuhi $(a/b)(1/1)=a/b$, sedangkan unsur nol memenuhi $(a/b)(0/1)=0$.

### 4.1 Hemat kerja dengan mencoret faktor

Hitung $(-14/45)(27/49)(35/18)$. Jika langsung dikalikan, angka pembilang dan penyebut membesar. Susun produk sebagai satu pecahan:

```math
\frac{-14\cdot27\cdot35}{45\cdot49\cdot18}
=\frac{-(2\cdot7)(3^3)(5\cdot7)}
{(3^2\cdot5)(7^2)(2\cdot3^2)}
=-\frac13.
```

Setiap pembatalan menghilangkan faktor yang benar-benar terdapat pada seluruh pembilang dan seluruh penyebut. Kalau pembilang berbentuk $x+5$, kita tidak bisa mencoret $x$ dengan $x$ di penyebut. Sebagai penyangkal, $(2+5)/2=7/2$, tidak sama dengan $1+5=6$. Yang dapat dicoret adalah faktor, bukan suku yang terhubung dengan penjumlahan.

### 4.2 Pangkat positif dari pecahan

Untuk $k$ bulat positif,

```math
\left(\frac ab\right)^k
=\frac{a^k}{b^k}\quad(b\ne0).
```

Sebab pangkat adalah perkalian berulang sebanyak $k$ faktor yang sama, dan tiap perkalian rasional mengalikan pembilang dan penyebut. Contoh $(-3/5)^4=81/625$. Jika minus di luar kurung, $-(3/5)^4=-81/625$; bedanya adalah cakupan pangkat.

Karena hukum operasi bulat telah diwariskan, identitas seperti $(r+s)^2=r^2+2rs+s^2$ berlaku juga ketika $r,s$ rasional. Ambil $r=1/3,s=1/2$: kiri $25/36$; kanan $1/9+1/3+1/4=(4+12+9)/36=25/36$. Cek ini hanya contoh; alasan universalnya adalah rumus berasal dari distribusi dan komutativitas yang telah ditunjukkan.

*Kredit: [R1 §5, hlm. 34–38](../../REFERENCES.md#r1); [R2 §1.6, hlm. 22–24](../../REFERENCES.md#r2), perkalian beberapa faktor dan reduksi sebelum menghitung.*

## 5. Invers perkalian dan hasil bagi

Jika seseorang mengatakan "kembalikan bilangan 7 menjadi 1 dengan perkalian", kita mencari $x$ yang memenuhi $7x=1$. Jawabannya $1/7$. Bilangan itu adalah **invers perkalian** (*multiplicative inverse*), disebut juga kebalikan (*reciprocal*). *Inverse* berkaitan dengan Latin *invertere*, membalik; *reciprocal* dengan *reciprocus*, berbalik kembali. Makna teknis bukan membalik setiap tulisan, melainkan mengembalikan hasil operasi ke unsur netral yang ditentukan.

**Definisi dan teorema:** untuk $q=a/b\ne0$ dengan $a,b$ bulat, invers perkalian $q^{-1}$ adalah $b/a$, karena

```math
q\,q^{-1}=\frac{ab}{ba}=1.
```

Invers itu unik. Jika $qx=1$, kalikan kedua sisi oleh $q^{-1}$ dan gunakan asosiativitas: $x=q^{-1}$. Jika $q=0$, tidak ada $x$ dengan $qx=1$ karena $0x=0$ untuk semua $x$. Invers aditif $-q$ berbeda dari invers perkalian $q^{-1}$. Misalnya untuk $q=-3/8$, lawannya $3/8$, sedangkan invers perkaliannya $-8/3$.

### 5.1 Mengapa pembagian berarti mengalikan kebalikan

Bagaimana membagi $5/6$ dengan $7/9$? Artinya mencari $y$ yang ketika dikalikan dengan $7/9$ menghasilkan $5/6$. Kalikan persamaan itu dengan $9/7$:

```math
\frac79 y=\frac56
\ \Longrightarrow\
y=\frac56\cdot\frac97=\frac{15}{14}.
```

Cek: $(15/14)(7/9)=5/6$. Ini menurunkan aturan pembagian, bukan sekadar menghafal "balik lalu kali". Secara umum, untuk $q,r$ rasional dan $r\ne0$, $q/r=q\,r^{-1}$. Maka untuk bentuk pecahan $a/b$ dan $c/d$, dengan $b,d,c\ne0$,

```math
\frac{a/b}{c/d}=\frac ab\cdot\frac dc=\frac{ad}{bc}.
```

Pembilang $a$ boleh nol. Pembagi $c/d$ tidak boleh nol; jika $c=0$, kebalikannya tidak ada. Pecahan bertingkat berarti setiap garis pecahan memiliki pembilang dan penyebut yang bisa merupakan ekspresi lengkap. Contoh

```math
\frac{(7/8)-(1/3)}{(2/5)+(1/10)}
=\frac{13/24}{1/2}=\frac{13}{12}.
```

Kerjakan bagian atas dan bawah terlebih dahulu; cek bahwa bawah $1/2\ne0$. Barulah lakukan pembagian akhir. Garis pecahan bukan dekorasi, ia mengelompokkan operasi.

Apa arti $0/0$? Persamaan $0x=0$ memiliki banyak solusi, sehingga tidak menentukan satu hasil bagi. Sedangkan $8/0$ menuntut $0x=8$, tidak mungkin. Keduanya tidak didefinisikan sebagai rasional, walaupun sebabnya berbeda. Tidak boleh menulis $0/0=1$ menggunakan pencoretan: faktor yang hendak dicoret ialah nol.

### 5.2 Hukum pencoretan dan hasil kali nol

Bila $qr=qs$ dan $q\ne0$, kalikan kedua sisi dengan $q^{-1}$, sehingga $r=s$. Jika $q=0$, premis berlaku bagi semua $r,s$ dan kesimpulan tidak harus benar. Ini adalah hukum pencoretan perkalian, dengan syarat nonnol yang tidak boleh dihilangkan.

Bila $qr=0$ dan $q\ne0$, kalikan oleh invers untuk memperoleh $r=0$. Jika $q=0$, kesimpulan bahwa setidaknya satu faktor nol sudah benar. Jadi

```math
qr=0\quad\Longleftrightarrow\quad q=0\ \text{atau}\ r=0.
```

Kedua arah benar karena faktor nol memberi hasil nol. Ini akan menjadi dasar metode menyelesaikan persamaan dengan faktorisasi.

Sekarang uji perkalian silang berlaku bahkan ketika $a,b,c,d$ sendiri rasional, bukan hanya bulat. Untuk $b,d\ne0$, jika $a/b=c/d$, kalikan kedua ruas dengan $bd$; dengan definisi pembagian dan invers didapat $ad=bc$. Sebaliknya jika $ad=bc$, kalikan dengan invers dari $bd$, sehingga $a/b=c/d$. Karena rasional nonnol memiliki invers, produk $bd$ juga nonnol (hukum hasil kali nol). Tidak ada langkah yang kehilangan solusi sepanjang syaratnya dihormati.

**Contoh.** Persamaan $({x+2})/({x-3})=5/2$ hanya mempunyai makna untuk $x\ne3$. Perkalian silang menghasilkan $2(x+2)=5(x-3)$, maka $2x+4=5x-15$, $x=19/3$. Nilai ini tidak melanggar batas. Substitusi: $(25/3)/(10/3)=5/2$.

**Noncontoh.** $x/(x-4)=4/(x-4)$. Setelah perkalian silang mendapat $x(x-4)=4(x-4)$, dan karenanya $(x-4)^2=0$. Kandidat $x=4$ gagal syarat penyebut. Kesimpulan tidak ada solusi, bukan “solusinya 4”.

Kita akan kembali ke ekspresi pecahan dengan penyebut variabel dan pembuktian identitas secara lengkap pada bab 1.3 dan 4.1–4.2. Untuk sekarang, kenali aturan: catat batas sebelum mengubah persamaan; periksa semua kandidat pada bentuk semula.

*Kredit: [R1 §6 hlm. 42–46](../../REFERENCES.md#r1), invers unik, pencoretan, produk nol dan uji silang umum; [R2 §1.6 hlm. 23–28](../../REFERENCES.md#r2), kebalikan dan pembagian.*

## 6. Desimal: mengubah unit bagian menjadi pangkat sepuluh

Pecahan desimal (*decimal fraction*) berpenyebut pangkat sepuluh, dan dapat ditulis dengan notasi nilai tempat. *Decimal* berasal dari jalur Latin *decem/decimus*, sepuluh/sepersepuluh. Mengapa pangkat sepuluh? Sistem angka kita memakai basis sepuluh; posisi di kiri pemisah memuat satuan, puluhan, ratusan dan seterusnya; posisi di kanan pemisah memuat sepersepuluh, seperseratus, seperseribu dan seterusnya.

Naskah ini menggunakan titik sebagai pemisah desimal dalam rumus, misalnya $17.042$; dalam kebiasaan Indonesia angka yang sama lazim ditulis 17,042.

```math
17.042=10+7+\frac0{10}+\frac4{100}+\frac2{1000}
=\frac{17042}{1000}=\frac{8521}{500}.
```

Angka 0 pada posisi persepuluhan tidak boleh dihapus, karena $17.42$ tidak sama dengan $17.042$. Nol ekor boleh ditambahkan: $8.3=8.30=8.300$, sesuai kesetaraan $83/10=830/100=8300/1000$. Nol di depan digit penting untuk memastikan skala, misalnya $0.006=6/1000$.

### 6.1 Operasi desimal berhingga

**Tambah atau kurang.** $4.027+13.8-2.195$: jadikan semua satuan seperseribu, yakni $4027/1000+13800/1000-2195/1000$. Hitung $4027+13800-2195=15632$, hasil $15.632$. Dalam cara bersusun, kita menyejajarkan titik desimal:

```math
\begin{array}{r}
4.027\\
+13.800\\
-2.195\\ \hline
15.632
\end{array}
```

Mengapa titik wajib sejajar? Karena angka di setiap kolom menghitung unit bernilai sama. Menyejajarkan digit terakhir tanpa melengkapi nol menyebabkan persepuluh ditempatkan sebagai perseribu.

**Kali.** $0.036\cdot1.25=(36/1000)(125/100)=4500/100000=0.045$. Tiga tempat desimal ditambah dua menghasilkan lima tempat pada produk $0.04500$, sebelum menghapus nol ekor. Secara umum bila dua bilangan berturut-turut ditulis $m/10^i,n/10^j$, hasilnya $mn/10^{i+j}$. Jadi "hitung banyak posisi desimal" merupakan akibat aturan pangkat 0.2, bukan trik yang berlaku tanpa sebab.

**Bagi.** $0.0846/0.018$. Penyebut memiliki tiga posisi desimal. Kalikan pembilang dan penyebut dengan $1000$ sehingga hasil bagi $84.6/18=4.7$. Cek $4.7\cdot0.018=0.0846$. Jangan hanya memindahkan titik pada penyebut; itu mengubah nilainya. Dalam pembagian bersusun, pembagi dijadikan bulat, lalu pembilang mendapat pergeseran yang sama; tanda desimal pada hasil berada tepat saat bagian bulat pembilang selesai dibagi.

**Pergeseran posisi.** $0.00724\cdot1000=7.24$, dan $105.42/1000=0.10542$. Jika harus menambah nol, lakukan; alasannya setiap posisi berubah faktor sepuluh. Pada bilangan negatif, aturan posisi sama dan tanda diproses menggunakan aturan tanda.

### 6.2 Dari pecahan ke desimal: algoritme sisa

Untuk $11/32$, pembagian bulat awal memberi 0 dengan sisa 11. Pada setiap digit berikutnya, kalikan sisa lama dengan 10, bagi oleh 32, catat quotient berupa digit, dan ulang dengan sisa baru.

| Langkah | 10 kali sisa sebelumnya | Digit | Sisa |
|---|---:|---:|---:|
| 1 | 110 | 3 | 14 |
| 2 | 140 | 4 | 12 |
| 3 | 120 | 3 | 24 |
| 4 | 240 | 7 | 16 |
| 5 | 160 | 5 | 0 |

Hasil $0.34375$. Ketika sisa nol, semua digit berikutnya nol. Cek $0.34375=34375/100000=11/32$.

Untuk $5/12$, $50=4\cdot12+2$, kemudian $20=1\cdot12+8$, lalu $80=6\cdot12+8$. Sisa 8 muncul lagi, sehingga setelah itu digit 6 terus berulang. Kita gunakan notasi $0.41\overline6$: garis di atas angka 6 menunjukkan bagian yang berulang.

Karena sisa setelah pembagian dengan penyebut positif hanya mungkin $0,1,\ldots,b-1$, proses pada akhirnya mencapai nol atau mengulang sisa. Begitu sisa ulang, langkah-langkah berikutnya sama, karena prosedur tidak mempunyai pilihan baru.

Jadi rasional memiliki desimal berhenti atau berulang setelah sejumlah digit awal. Ini adalah argumen dari keterbatasan jumlah sisa, tidak bergantung pada kalkulator.

Desimal berhenti dapat diuji tanpa pembagian panjang. Jika $a/b$ sudah baku, $b>0$, ia mempunyai representasi berhenti jika dan hanya jika $b=2^u5^v$ dengan $u,v$ bilangan bulat nonnegatif.

Bukti: jika representasi berhenti, ada $a/b=m/10^k$. Karena pembilang dan penyebut $a,b$ koprima (tidak memiliki faktor bersama selain 1), $b$ membagi $10^k=2^k5^k$, sehingga hanya 2 dan 5 yang mungkin menjadi faktor prima penyebut. Sebaliknya, bila $b=2^u5^v$, pilih $k=\max(u,v)$ dan kalikan pembilang/penyebut dengan $2^{k-u}5^{k-v}$. Penyebut menjadi $10^k$, persis bentuk desimal berhenti.

Contoh $15/42$ perlu diringkas dulu menjadi $5/14$. Penyebut baku memuat 7, sehingga tidak berhenti. Namun $21/42=1/2$ berhenti: uji faktor harus dilakukan **sesudah** reduksi.

### 6.3 Desimal berulang, kecermatan, dan pembulatan

Notasi periodik menyingkat digit yang berulang; *period* berasal dari Yunani *periodos*, lintasan yang kembali, dan menyatakan pola yang berulang. Untuk $x=0.\overline{27}$, $100x=27.\overline{27}$. Maka $100x-x=27$ dan $x=27/99=3/11$.

Penggeseran menghapus ekor yang identik. Langkah ini menggunakan aritmetika real; legitimasi formal representasi desimal tak hingga akan dijelaskan lagi di 2.1 dan kalkulus saat mempelajari limit. Pemaknaan sekolahnya: pola 27 yang tidak pernah berhenti merepresentasikan hasil bagi 3/11, bukan angka hasil potong dua tempat.

Jika hanya membutuhkan tiga posisi desimal, $3/11\simeq0.273$, tidak sama persis. *Approximation* (aproksimasi) berkaitan dengan Latin *approximare*, mendekat. Untuk membulatkan ke tiga tempat, bandingkan dua kelipatan seperseribu yang mengapit bilangan. Di sini $0.272<3/11<0.273$ dan selisihnya dibandingkan dengan setengah dari 0.001.

Karena $3/11=0.272727\ldots$, angka keempat 7 memberi pembulatan naik. Kita pilih aturan separuh menjauh dari nol jika tepat di tengah; untuk negatif bulatkan magnitudonya lalu pasang kembali minus. Aturan ikatan lain bisa dipakai, tetapi harus dinyatakan konsisten.

Memotong desimal pada tiga tempat memberi $0.272$, berbeda dari pembulatan. Jika ketelitian yang diminta hanya dua posisi, $3/11\simeq0.27$ (digit ketiga 2); jumlah tempat yang diminta menentukan skala pembulatan.

Jangan mengulangi pembulatan terlalu dini di perhitungan lanjutan; simpan pecahan eksak jika memungkinkan lalu bulatkan hanya hasil akhir. Jika nilai dibulatkan pada $n$ tempat desimal ke kelipatan terdekat $10^{-n}$, galat mutlak tidak lebih dari setengah $1/10^n$. Ini dapat dilihat dari pembagian interval sama besar ke titik terdekat.

### 6.4 Bentuk campuran desimal

Kadang ditemukan notasi desimal historis seperti “$0.28$ dan tambahan $3/4$ dari seperseratus”, atau ditulis $0.28\frac34$ dalam konteks *complex decimal* di R2. Ini bukan $0.28+3/4$, melainkan $(28+3/4)/100=(115/4)/100=115/400=23/80=0.2875$. Supaya tidak ambigu, tulis lengkap faktor $1/100$ atau gunakan pecahan biasa; istilah tersebut tidak berarti bilangan kompleks dalam pengertian domain bilangan kompleks nanti.

Bilangan campuran $8\frac{7}{16}$ dapat diubah dengan membagi $7/16=0.4375$, sehingga $8.4375$. Contoh negatif $-8\frac{7}{16}=-8.4375$. Kita mempertahankan arti tanda sebagai lawan dari seluruh bilangan campuran.

*Kredit: [R2 §1.7, hlm. 28–36 sampai sebelum §1.8](../../REFERENCES.md#r2), nilai tempat, empat algoritme, konversi, pembulatan, bilangan campuran dan desimal campuran; [R1 §5 hlm. 26, 35–36](../../REFERENCES.md#r1). Pengujian penyebut dan argumen sisa berulang dikembangkan dari metode faktor dan pembagian pada 0.2.*

## 7. Persen dan rasio: menetapkan pembanding

Rasio (*ratio*) berhubungan dengan Latin *ratio*, perhitungan; membandingkan dua kuantitas dengan pembagian. Jika gambar selebar 18 cm dan setinggi 12 cm, rasio lebar terhadap tinggi adalah $18:12$, atau $18/12=3/2$. Mengganti ukuran menjadi 27 cm dan 18 cm mempertahankan rasio. Perbandingan antara dua kuantitas yang memakai unit sama merupakan angka tanpa unit. Jika unit berbeda, misalnya meter per detik, hasil bagi membawa unit baru.

Proporsi (*proportion*, dari Latin *proportio*, hubungan ukuran antarbagian) adalah kesetaraan dua rasio. Misalnya panjang 18 cm terhadap panjang gambar sebenarnya 60 cm sama dengan panjang 9 cm terhadap 30 cm. Uji silang membenarkan kedua rasio.

Kata *percent* berasal dari ungkapan Latin *per centum*, per seratus; simbol % merupakan singkatan satu perseratus. Persen tidak menambahkan jenis bilangan baru.

```math
p\%=\frac{p}{100}.
```

Jadi $0.35=35\%$, $4.2=420\%$, dan $0.007\%=0.00007$. Nilai persentase dapat melebihi 100 jika perbandingan lebih dari satu. Tidak sah berasumsi semua persen berada di 0 sampai 100 tanpa mengetahui konteks. Persentase bagian dari keseluruhan yang nonnegatif memang dibatasi 0 sampai 100 selama bagian tidak melebihi keseluruhan.

### 7.1 Tiga arah konversi

1. Pecahan → persen: kalikan nilai dengan 100 untuk mendapatkan angka yang mengiringi %, misalnya $13/16=81.25\%$ karena $13\cdot100/16=81.25$.
2. Desimal → persen: $0.0048\cdot100=0.48$, sehingga $0.0048=0.48\%$. Ini perpindahan titik dua posisi ke kanan **pada angka pengiring simbol**.
3. Persen → desimal atau pecahan: ganti % dengan $1/100$, misalnya $6.25\%=6.25/100=0.0625=1/16$.

Kalimat "$0.0048$ dikali 100 sama dengan $0.48\%$" keliru jika dimaknai sebagai persamaan nilai. Yang benar, $0.0048=0.48\%$ dan $100\cdot0.0048=0.48$. Yang berubah adalah representasinya, bukan nilainya.

Apabila persentase berulang, misalnya $2/7$, angka persennya $200/7=28.571428\ldots$. Kita boleh menulis $28.57\%$ setelah pembulatan dua posisi, dengan $\simeq$ untuk menandai ketidaktepatan. Jangan menyatakan hasil bulat itu sebagai kesamaan eksak.

### 7.2 Persentase dari apa?

Dari 240 halaman, sudah dibaca 54. Rasio bagian terhadap keseluruhan $54/240=9/40$. Persentase dibaca $22.5\%$. Jika bertanya berapa sisa halaman, jawab $240-54=186$, dan persentasenya $77.5\%$.

Rumus umum ialah $\text{bagian}= (\text{angka persen}/100)\cdot\text{keseluruhan}$. Bila diketahui bagian 45 adalah 12.5% dari keseluruhan, selesaikan $(1/8)T=45$, sehingga $T=360$.

Jika gaji imajiner naik dari 200 ke 250 satuan, perubahan relatif terhadap asal $(250-200)/200=1/4=25\%$. Jika turun dari 250 kembali ke 200, penurunannya $(250-200)/250=1/5=20\%$. Dua perubahan berbagi besarnya selisih 50, bukan basis. Persen perubahan tidak dapat dibalik hanya dengan mengganti tanda.

Persentase yang semula 20% lalu menjadi 30% berubah 10 **poin persentase**, sedangkan perubahan relatif terhadap besaran persentase semula adalah $(30-20)/20=50\%$. Poin persentase adalah selisih antara dua angka pengiring %, bukan perubahan relatif.

### 7.3 Pertumbuhan atau penyusutan berulang

Setiap ronde suatu model mempertahankan 80% dari jumlah semula pada ronde itu. Dari 1250 unit, setelah satu ronde tersisa $1250(4/5)=1000$. Setelah dua ronde $1250(4/5)^2=800$, bukan $1250(1-2/5)=750$, karena yang hilang pada ronde kedua adalah 20% dari **1000**, bukan 20% dari 1250.

Setelah $n$ ronde tersisa $1250(4/5)^n$. Dengan tiga ronde 640, empat 512. Untuk pertama kali kurang atau sama dengan separuh awal ($625$), bandingkan $640>625$ dan $512<625$; jawaban empat ronde. Karena faktor antara 0 dan 1, jumlah positif terus berkurang; untuk menemukan batas pertama kita tidak perlu menguji semua ronde yang lebih besar.

Jika faktor tetap $6/5$ (naik 20% tiap ronde), jumlah meningkat; dari $100$, empat ronde menjadi $207.36$, sedangkan tiga $172.8$, maka pertama kali lebih dari dua kali lipat ialah ronde keempat.

**Epistemologi model:** persamaan jumlah berulang mengikuti asumsi bahwa tiap periode memiliki rasio yang sama; bukan jaminan mengenai objek nyata. Bila kuantitas berupa jumlah barang diskret, hasil perhitungan pecahan mungkin perlu interpretasi pembulatan atau asumsi model jumlah rata-rata. Jika model ukuran kontinu, misalnya ukuran cairan, bilangan pecahan tetap masuk akal.

*Kredit: [R2 §1.8, hlm. 36–40](../../REFERENCES.md#r2); [R1 §5 hlm. 35 dan 41](../../REFERENCES.md#r1), rasio perubahan dan ambang periode; [H8](../../REFERENCES.md#h8) untuk istilah. Model lain dengan satu peubah, seperti campuran, perjalanan, dan satuan fisika, dilanjutkan di 1.3.*

## 8. Batas rasional: mengapa kita memerlukan real?

Bagaimana bila persamaan yang kita hadapi adalah $x^2=2$? Tidak ada bulat positif yang cocok karena $1^2=1$ dan $2^2=4$. Namun mungkin pecahan bisa menyelesaikannya? Kita perlu memisahkan dugaan, pendekatan numerik, dan bukti.

### 8.1 Pendekatan digit demi digit

Untuk bilangan positif, $u<v$ menyebabkan $u^2<v^2$ sebab $v^2-u^2=(v-u)(v+u)>0$. Jadi, jika ada akar positif dari 2, ia berada di antara 1 dan 2. Coba calon berjarak sepersepuluh; $1.4^2=1.96<2<2.25=1.5^2$. Persempit satu digit: $1.41^2=1.9881<2<2.0164=1.42^2$. Kemudian $1.414^2=1.999396<2<2.002225=1.415^2$. Setiap saat kita mempunyai selang yang mengapit kandidat akar.

Kecermatan akar tidak sama dengan kecermatan kuadrat. Jika diminta bilangan $t$ sehingga $|t^2-2|<0.0001$, kandidat $1.414$ belum cukup karena selisih $0.000604$. $1.4142^2=1.99996164$, yang memenuhi toleransi.

Dengan menyebutkan toleransi, kita tidak menyamarkan pendekatan sebagai kesetaraan. Untuk pangkat tiga positif, monotonitas juga benar karena $v^3-u^3=(v-u)(v^2+uv+u^2)>0$. Cari aproksimasi kubik dengan cara sama: $1.442^3=2.998442888<3<3.004685307=1.443^3$; untuk selisih kuadrat/kubik yang lebih kecil, tambah digit.

Kita belum membuktikan akar itu ada di sistem real, tetapi prosedur selang memberi deskripsi yang akan memperoleh dasar eksistensi dari sifat kelengkapan real. Banyak angka desimal berhingga mendekati suatu nilai tidak membuktikan bahwa targetnya rasional.

### 8.2 Bukti kontradiksi: tidak ada rasional berkuadrat dua

Andaikan $a/b$ positif, dalam bentuk baku, dan $(a/b)^2=2$. Maka $a^2=2b^2$. Jadi $a^2$ genap. Dari Bab 0.2, kuadrat bulat genap memaksa angka asal genap. Tulis $a=2k$. Substitusi:

```math
4k^2=2b^2\quad\Longrightarrow\quad b^2=2k^2.
```

Sekarang $b^2$ genap, sehingga $b$ genap. Tetapi $a,b$ berada dalam bentuk baku, sehingga tidak mungkin keduanya habis dibagi 2. Asumsi kita menghasilkan pertentangan: tidak ada rasional positif dengan kuadrat 2. Rasional negatif juga tidak mungkin: jika $r<0$ mempunyai kuadrat 2, maka $-r>0$ memiliki kuadrat yang sama. Nol juga bukan solusi.

Ini bentuk **bukti dengan kontradiksi** (*proof by contradiction*): andaikan negasi dari klaim, gunakan aturan yang sah, dan turunkan pertentangan. Kata kontradiksi berkaitan dengan Latin *contradicere*, berkata menentang. Secara teknis yang ditentang bukan selera pengamat, melainkan kondisi logis yang tidak dapat sekaligus benar.

Untuk $a^3=2$ atau $a^4=2$ dengan $a$ rasional, kita dapat memakai keunikan faktorisasi: jika $(m/n)^k=2$, $m^k=2n^k$. Eksponen prima 2 di sisi kiri kelipatan $k$, sedangkan sisi kanan satu lebih dari kelipatan $k$. Untuk $k=3$ atau 4, tidak mungkin sama. Argumen ini berlaku juga untuk $k=2$; bukti genap tadi memperlihatkan langkah elementernya secara konkret.

Bagaimana dengan $\sqrt3$? Jika $(m/n)^2=3$, faktorisasi prima 3 juga bertentangan ($2u=1+2v$). Sebagai alternatif, setiap bulat memiliki sisa 0,1,2 ketika dibagi 3. Kuadrat sisanya 0,1,1 modulo 3. Jadi bila 3 membagi kuadrat, 3 membagi bilangan asal. Gunakan pola dari bukti akar 2. Penting untuk dapat memindahkan metode ke kasus baru, bukan menghafal khusus angka 2.

### 8.3 Real, irasional, dan hubungan antarhimpunan

Bilangan **irasional** (*irrational*) adalah bilangan real yang tidak rasional; awalan *ir-* meniadakan sifat rasional. Akar kuadrat positif 2 dan 3 merupakan contoh; kita telah membuktikan bahwa tidak mungkin berbentuk hasil bagi dua bulat, sedangkan keberadaannya dalam real akan dibahas pada 2.1 dan 3.3. Bukan setiap ekspresi “akar” irasional: $\sqrt{49}=7$ rasional, dan $\sqrt{9/16}=3/4$ rasional.

Bilangan real mencakup semua bilangan yang mewakili titik pada garis bilangan ideal. Kata *real* berakar pada Latin *res* (benda atau fakta), bukan berarti angka lain palsu; nama historis itu dibedakan dari bilangan kompleks yang akan muncul jauh kemudian.

Kita menulis $\mathbb Z\subset\mathbb Q\subset\mathbb R$, artinya setiap bulat rasional, setiap rasional real, tetapi ada rasional bukan bulat dan real bukan rasional. Real menuntut pembahasan lebih jauh: kepastian bahwa proses pengapitan memiliki nilai dalam sistem, dan bagaimana operasi serta urutan real dibenarkan. Di bab ini kita tidak mengklaim sudah membangun seluruh teori real dari pecahan.

*Kredit: [R1 §5, hlm. 35–37, 39–41](../../REFERENCES.md#r1), pendekatan digit untuk akar, bukti irasionalitas dan latihan pangkat/akar; [H8](../../REFERENCES.md#h8), akar leksikal rasional dan aproksimasi.*

## 9. Lokakarya mini: produk berurutan dan pilihan

Dari pangkat dan pecahan muncul bentuk baru yang akan sering kita gunakan jauh kemudian dalam jumlah dan aljabar. Untuk $n$ bulat positif, definisikan faktorial (*factorial*) sebagai hasil kali semua bulat positif dari 1 sampai $n$:

```math
n!=1\cdot2\cdot3\cdots n,\qquad 0!=1.
```

MacTutor menelusuri kata Inggris *factorial* ke istilah Prancis *factorielle* yang dipakai Arbogast. Penetapan $0!=1$ adalah konvensi produk kosong, konsisten dengan $1!=1\cdot0!$. Bukan $0!=0$: nilai itu merusak relasi faktorial.

Contoh: $5!=120$, $6!=720$, $7!=5040$, $8!=40320$. Jika ada delapan kartu berbeda, berapa cara memilih tiga kartu tanpa memperhatikan urutan? Untuk memilih tiga secara berurutan, ada $8\cdot7\cdot6=336$ pilihan. Setiap himpunan tiga kartu terhitung $3!=6$ kali. Jadi ada 56 pilihan tanpa memperhatikan urutan. Bentuk umum untuk memilih $k$ dari $n$ objek berbeda:

```math
\binom nk=\frac{n!}{k!(n-k)!},\qquad 0\le k\le n.
```

Faktor $n-k$ menyatakan jumlah objek yang tidak dipilih. Ini disebut koefisien binomial (*binomial coefficient*; *bi-* dua, binomial memiliki dua suku). Nama itu terkait dengan koefisien yang timbul saat mengekspansi $(x+y)^n$. Ketika memilih $k$ faktor $y$ dari $n$ faktor $(x+y)$, kontribusi menghasilkan $x^{n-k}y^k$. Rumus faktorial menghitung berapa kali kontribusi tersebut terjadi. Bukan operasi pembagian atas label yang mirip pecahan: $\binom83$ bukan $8/3$.

Dua hukum penting:

```math
\binom nk=\binom n{n-k},\qquad
\binom nk+\binom n{k-1}=\binom{n+1}{k}
\quad(1\le k\le n).
```

Yang pertama dari simetri faktor penyebut; memilih $k$ objek ekuivalen dengan memilih komplemen $n-k$. Yang kedua dari memilih $k$ objek ketika ada satu objek khusus di antara $n+1$: jika tidak dipilih gunakan $\binom nk$, jika dipilih tinggal memilih $k-1$ dari $n$ sisanya.

Kedua kasus tidak tumpang tindih. Secara aljabar, samakan penyebut $k!(n+1-k)!$: pembilang pertama menjadi $n!(n+1-k)$, kedua $n!k$. Jumlah $(n+1)n!=(n+1)!$. Jadi kedua interpretasi memberi hukum yang sama. Kelak kita akan menyusun bukti identitas binomial dan induksi di 14.1.

*Kredit: [R1 §5, latihan bertopik faktorial dan koefisien binomial, hlm. 39–40](../../REFERENCES.md#r1); [H9](../../REFERENCES.md#h9). Latihan memilih kartu dan pembuktian kombinatorial di sini disusun sebagai pengantar tersendiri.*

## 10. Latihan bertingkat

Kerjakan sebelum melihat pembahasan. Gunakan bentuk baku bila diminta. Desimal di sini menggunakan titik; lambang $\simeq$ berarti pendekatan.

**A. Memahami unit dan representasi**

1. Gambarkan garis dari -1 sampai 2 dengan jarak $1/4$. Tandai $-3/4,5/4,7/4$.
2. Ubah $3\frac{5}{12}$ dan $-2\frac{7}{9}$ menjadi satu pecahan. Jelaskan makna tanda negatif.
3. Apakah $21/35$ dan $33/55$ senilai? Gunakan uji silang.
4. Sederhanakan $-225/375$ melalui faktor prima; sederhanakan $84/(-126)$ melalui FPB.
5. Temukan pembilang $m$ pada $11/18=m/126$ dan penyebut $n$ pada $5/12=35/n$.
6. Apakah $7/12$ memiliki representasi dengan penyebut 15 dan pembilang bulat? Jelaskan.
7. Buktikan $0/(-8)=0/7=0/1$ tanpa membagi nol.
8. Beri penyangkal terhadap aturan keliru $(a+k)/(b+k)=a/b$ untuk semua $k$.

**B. Operasi tepat**

9. Hitung $13/17-9/17+4/17$.
10. Hitung $7/20+11/30-3/8$ dengan LCD, lalu reduksi.
11. Bandingkan $-7/9$ dengan $-11/15$ dan tunjukkan alasan.
12. Hitung $(-18/35)(49/27)(15/14)$ dengan pencoretan sebelum mengalikan.
13. Hitung $(2/3)^5$ dan $(-3/4)^3$.
14. Hitung $(-21/32)\div(7/12)$.
15. Hitung $[1-(2/7)]/[(5/6)-(1/3)]$.
16. Temukan invers perkalian setiap bilangan: $-13/5, 6,0, -1$ jika ada.
17. Jika $ab=ac$ dengan $a\ne0$, berikan bukti $b=c$; buat penyangkal bila syaratnya dibuang.
18. Jika $xy=0$ untuk rasional, mengapa salah satunya harus 0? Apakah keduanya wajib 0?
19. Temukan $x$ dari $5x/8=7/12$. Cek dengan memasukkannya kembali.
20. Temukan domain dan solusi $(x+4)/(x-5)=3/2$. Uji kandidat.
21. Pecahan $x/(x+2)=-2/(x+2)$ mempunyai kandidat $x=-2$. Apakah solusi sah? Jelaskan.

**C. Desimal dan persen**

22. Hitung $8.0067-2.093+0.482$ dengan posisi sejajar.
23. Hitung $0.0046\cdot3.5$ dan $0.00072/0.024$.
24. Ubah $12.0056$ menjadi pecahan baku.
25. Tentukan desimal $7/40$ melalui pembagian sisa.
26. Bulatkan $13/27$ ke tiga posisi desimal, tandai bahwa hasil pendekatan.
27. Tanpa pembagian panjang, tentukan apakah $3/80$, $4/15$, dan $27/60$ berhenti. Jelaskan.
28. Ubah $0.\overline{36}$ menjadi pecahan baku.
29. Tuliskan $0.04275$ sebagai persen, $7/32$ sebagai persen, dan $0.008\%$ sebagai pecahan baku.
30. Ubah $6\frac5{32}$ menjadi desimal; ubah 0.53 ditambah seperlima dari seperseratus menjadi desimal biasa.
31. Suatu stok memiliki 180 unit, 63 sudah dipakai. Berapa persen yang tersisa? Jika 63 dianggap 35%, berapa basisnya?
32. Harga model naik 20% lalu turun 20%; awal 150. Hitung nilai akhir dan persen perubahan terhadap awal.

**D. Mencari alasan dan menggunakan pola**

33. Buktikan bentuk baku tidak dapat mempunyai pembilang dan penyebut yang sama-sama kelipatan 3.
34. Dalam model 243 liter air, setiap ronde menyisakan $2/3$ volume sebelumnya. Hitung sesudah empat ronde; pada ronde ke berapa untuk pertama kali kurang dari 60 liter?
35. Dari 500 unit, bertambah dengan faktor $5/4$ tiap ronde. Tentukan ronde pertama ketika jumlahnya melebihi tiga kali awal.
36. Berikan dua rasional positif yang mengapit akar kubik 2 dengan selisih 0.001. Hitung kubik keduanya untuk menunjukkan selang; kira-kira apakah salah satunya memiliki galat kubik <0.0005?
37. Buktikan bahwa tidak ada rasional berkuadrat 5 menggunakan eksponen prima; beri satu contoh akar kuadrat rasional.
38. Hitung $7!/5!$, $\binom92$, dan $\binom64$ tanpa mengalikan angka yang tidak diperlukan.
39. Buktikan $\binom83+\binom82=\binom93$ dengan formula, kemudian jelaskan secara interpretasi pilihan.
40. Temukan rasional di antara $-3/5$ dan $-7/12$, serta verifikasi kedua pertidaksamaan.

## 11. Pembahasan latihan

**A1.** Tanda untuk $-3/4$ adalah tiga langkah $1/4$ ke kiri nol; $5/4$ satu langkah ke kanan dari 1; $7/4$ tiga langkah ke kanan dari 1. Jarak antarpenanda yang diminta berturut-turut $8/4=2$ dan $2/4=1/2$. Skala harus tetap.

**A2.** $3\frac{5}{12}=(36+5)/12=41/12$, dan $-2\frac79=-(18+7)/9=-25/9$. Tanda negatif meliputi bagian bulat dan pecahan sekaligus.

**A3.** $21\cdot55=1155$ dan $35\cdot33=1155$. Keduanya senilai, yakni 3/5.

**A4.** $225=3^2 5^2$, $375=3\cdot5^3$, FPB 75; hasil $-3/5$. $84=2\cdot42$, $126=3\cdot42$ sehingga hasil $-2/3$.

**A5.** $126/18=7$, jadi $m=77$. $35/5=7$, sehingga $n=84$. Kedua penyebut nonnol, jadi uji silang berlaku.

**A6.** Dari $7\cdot15=12m$, $m=105/12=35/4$ bukan bulat. Tidak mungkin.

**A7.** Setiap pembilang nol dikali penyebut nonnol tetap nol; uji silang dengan $0/1$ memberi kesamaan. Tidak ada pembagi nol.

**A8.** Misalnya $a=2,b=7,k=1$: $3/8\ne2/7$ karena $21\ne16$. Menambah sama bukan mengalikan sama.

**B9.** $(13-9+4)/17=8/17$. Penyebut tetap.

**B10.** $20=2^2\cdot5$, $30=2\cdot3\cdot5$, $8=2^3$, LCD 120. Hasil $(42+44-45)/120=41/120$.

**B11.** Penyebut bersama 45: $-35/45<-33/45$, sehingga $-7/9<-11/15$.

**B12.** Produk $-(2\cdot3^2)(7^2)(3\cdot5)/[(5\cdot7)(3^3)(2\cdot7)] = -1$. Pencoretan terjadi pada faktor dari keseluruhan produk.

**B13.** $(2/3)^5=32/243$, $(-3/4)^3=-27/64$. Pangkat ganjil dari bilangan negatif negatif.

**B14.** $(-21/32)(12/7)=-36/32=-9/8$. Cek dengan mengalikan hasil oleh pembagi memperoleh $-21/32$.

**B15.** Bagian atas $5/7$, bawah $1/2\ne0$, sehingga $(5/7)\cdot2=10/7$.

**B16.** Inversnya $-5/13$, $1/6$, tidak ada, dan $-1$. Hasil kali setiap pasangan yang sah adalah 1.

**B17.** Kalikan $ab=ac$ dengan invers $a^{-1}$, kemudian pengelompokan ulang. Bila $a=0$, $b=2,c=3$ menghasilkan kesetaraan $0=0$, tetapi $2\ne3$.

**B18.** Jika $x=0$ klaim terbukti. Jika $x\ne0$, kalikan $xy=0$ dengan invers; $y=0$. Kedua faktor tidak wajib nol, misalnya $0\cdot8=0$.

**B19.** $x=(7/12)(8/5)=56/60=14/15$. Cek $5(14/15)/8=14/24=7/12$.

**B20.** Batas $x\ne5$. $2(x+4)=3(x-5)$, sehingga $2x+8=3x-15$, $x=23$. Cek $27/18=3/2$.

**B21.** Domain melarang $x=-2$. Untuk $x\ne-2$, kalikan dengan $x+2$ memberi $x=-2$. Kandidat tunggal dilarang, jadi tidak ada solusi.

**C22.** $8.0067-2.0930+0.4820=(80067-20930+4820)/10000=6.3957$.

**C23.** $46\cdot35=1610$ dengan lima tempat desimal, $0.01610=0.0161$. Untuk pembagian, skala 1000 menghasilkan $0.72/24=0.03$. Cek $0.03\cdot0.024=0.00072$.

**C24.** $120056/10000=15007/1250$ setelah bagi 8. Penyebut hanya faktor 2 dan 5, pembilang bukan kelipatan salah satu.

**C25.** Sisa 7 menghasilkan digit 1 dan sisa 30; 300 dibagi 40 memberi digit 7 sisa 20; 200 memberi digit 5 sisa nol. Hasil $0.175$.

**C26.** $13/27=0.\overline{481}$, digit keempat 4, sehingga $\simeq0.481$.

**C27.** $80=2^4\cdot5$, berhenti. $15=3\cdot5$, tidak berhenti karena pembilang 4 tidak mempunyai faktor 3. $27/60=9/20$, berhenti.

**C28.** Jika $x=0.\overline{36}$, $100x-x=36$ sehingga $x=36/99=4/11$.

**C29.** $4.275\%$, $21.875\%$, dan $0.008/100=8/100000=1/12500$.

**C30.** $5/32=0.15625$, jadi $6.15625$. Tambahan $1/5$ dari $1/100$ adalah $0.002$, jadi $0.532$.

**C31.** Sisa 117, proporsi $117/180=0.65=65\%$. Basis $63/(35/100)=180$.

**C32.** $150\cdot1.2\cdot0.8=144$. Perubahan terhadap awal $(144-150)/150=-0.04=-4\%$. Kedua persen berturut-turut memiliki basis berbeda.

**D33.** Jika pembilang dan penyebut keduanya kelipatan 3, FPB magnitudonya paling sedikit 3, bertentangan dengan FPB 1. Karena penyebut positif, argumen berlaku juga bagi nol baku.

**D34.** Volume 162,108,72,48 liter pada ronde satu sampai empat. $48<60<72$, pertama kali di ronde empat.

**D35.** Faktor 5/4 menghasilkan kelipatan awal $1.25,1.5625,1.953125,2.44140625,3.0517578125$. Pertama kali melebihi tiga pada ronde lima. Jumlah diskret di sini diperlakukan sebagai model kontinu.

**D36.** $1.259^3=1.995616979$, $1.260^3=2.000376$. Kandidat atas mempunyai galat 0.000376 < 0.0005. Kedua bilangan mengapit akar kubik dengan jarak 0.001.

**D37.** Andaikan $(a/b)^2=5$. Maka $a^2=5b^2$; eksponen prima 5 di kiri genap, di kanan ganjil, bertentangan dengan keunikan faktorisasi. Contoh akar rasional: $\sqrt{121/64}=11/8$.

**D38.** $7!/5!=7\cdot6=42$. $\binom92=9\cdot8/2=36$. $\binom64=\binom62=6\cdot5/2=15$.

**D39.** $\binom83=56$, $\binom82=28$, $\binom93=9\cdot8\cdot7/6=84$. Memilih tiga dari sembilan dapat dilakukan dengan atau tanpa satu kartu khusus; masing-masing 28 dan 56 pilihan, tanpa penghitungan ganda.

**D40.** $-3/5=-72/120$, $-7/12=-70/120$, titik di antara adalah $-71/120$. Penyebut positif sama, dan $-72<-71<-70$.

## 12. Evaluasi penguasaan tanpa kunci

Kerjakan dalam sesi lain. Buat alasan setiap kali mengubah suatu bentuk, bukan hanya hasil akhir.

1. Gunakan garis bilangan untuk menjelaskan mengapa $-10/8$ dan $-5/4$ berada di posisi yang sama.
2. Reduksi $-396/594$ dengan menunjukkan FPB; buktikan tidak ada bentuk baku lain.
3. Jelaskan mengapa $17/24$ tidak dapat ditulis dengan penyebut 50 dan pembilang bulat.
4. Selesaikan $-11/15+7/18-5/12$ dengan LCD, dan $(-14/25)(45/28)\div(3/10)$ dengan faktor.
5. Jelaskan perbedaan $a^{-1}$, $-a$ dan $1/(-a)$ jika $a=7/11$. Jelaskan mengapa keduanya (invers dan lawan) berbeda.
6. Buktikan pembatalan faktor nonnol pada persamaan, beserta penyangkal pembatalan faktor nol.
7. Temukan batas domain dan solusi $(2x-1)/(x+3)=3/5$; periksa pada bentuk awal.
8. Hitung $0.0063\cdot0.072$, $7.125/0.025$, dan $0.9305-0.872$ tanpa membulatkan.
9. Buktikan dengan faktor prima apakah $81/240$ memiliki desimal berhingga. Ubah $0.00175$ menjadi pecahan baku.
10. Jelaskan mengapa $2/19$ pasti berhenti atau berulang; putuskan mana dengan uji faktor penyebut. Bulatkan ke empat angka desimal.
11. Sebuah kuantitas turun 35% dari 480, lalu naik 35% dari nilai baru. Hitung nilai akhir dan perubahan relatif terhadap awal.
12. Sebuah model berkurang menjadi $3/4$ tiap periode dari 1024 unit. Tentukan periode pertama ketika kurang dari 300 unit.
13. Beri pembuktian tidak ada rasional berkuadrat 7, lalu temukan dua desimal positif yang mengapit akarnya dengan jarak 0.01.
14. Turunkan formula $\binom{10}3$ dari hitungan pemilihan berurutan, kemudian tunjukkan simetri dengan $\binom{10}7$.

Gerbang penguasaan: minimal 12 dari 14 benar; butir 2, 6, 7 dan 13 harus disertai alasan sah, dan butir 11 harus menggunakan basis yang tepat. Latih ulang konsep pembagi nol, kesetaraan, interval dan pembulatan bila masih keliru.

## 13. Peta pengetahuan setelah pecahan

| Konsep | Apa yang membenarkannya? |
|---|---|
| Nama pecahan dan bilangan rasional | Definisi; kesetaraan silang memberi kriteria nilai |
| Bentuk baku | Teorema keberadaan melalui FPB dan keunikan melalui faktorisasi |
| Empat operasi | Definisi yang konsisten pada representasi senilai; hukum diturunkan dengan aritmetika bulat |
| Invers dan pembatalan | Keberadaan untuk nonnol; bukti keunikan melalui asosiativitas |
| Desimal dan persen | Konvensi nilai tempat dan konversi yang dibuktikan dengan pecahan |
| Berhenti atau berulang | Banyak kemungkinan sisa terbatas; uji berhenti dari faktor 2 dan 5 |
| Pertumbuhan/penyusutan | Akibat deduktif dari asumsi rasio tetap, bukan hukum empiris universal |
| Irasionalitas akar tertentu | Kontradiksi dengan bentuk baku atau faktorisasi prima |
| Akar dalam real | Keberadaan memerlukan sifat real yang dipelajari lebih lanjut |
| Faktorial dan koefisien binomial | Produk, konvensi produk kosong, dan argumen menghitung pilihan |

Bab 0.3 menutup seluruh materi aritmetika pecahan, desimal dan persen R2 §1.5–1.8. Ia juga mengajarkan sebagian besar konsep R1 §5–6. Setelah membaca seluruh kedua seksi R1 termasuk latihan, masih terdapat kewajiban cakupan yang secara sengaja akan diteruskan dalam Basic Math: kasus persamaan linear dan persamaan kuadrat sederhana dari R1 §5 hlm. 38–39 (Bab 1.3 dan 4.3), variasi model ambang penyusutan/pertumbuhan R1 §5 hlm. 41 (diperiksa lagi pada 1.3), dan identitas hasil bagi polinomial, pengurangan/penjumlahan ekspresi rasional, parametrik lingkaran serta model satuan, perjalanan, tiket, campuran pengenceran/penggantian/penguapan dan batas kapasitas pada R1 §6 hlm. 46–51 (1.3, 4.1–4.2, 6.3d dan 14.1).

Karena latihan itu merupakan bagian kontrak, status lengkap R1 §5–6 pada ledger baru diberikan setelah unit terkait selesai. R2 §2.5 dan §3.6 tetap terbuka sampai review ekspresi dan sistem real selesai.

Kredit keseluruhan: [R1 Lang, Basic Mathematics, 1971, Bab 1 §5–6 hlm. 26–51](../../REFERENCES.md#r1), dengan batas §5 pada hlm. 26 sesudah latihan §4 dan akhir §6 hlm. 51 (hlm. 52 kosong); [R2 Ellis–Burzynski, Elementary Algebra, koleksi revisi 2009/PDF 2010, §1.5–1.8, hlm. 18–40](../../REFERENCES.md#r2); [H8 dan H9](../../REFERENCES.md) untuk terminologi. Penjelasan, data angka, derivasi tambahan, tabel dan latihan orisinal.
