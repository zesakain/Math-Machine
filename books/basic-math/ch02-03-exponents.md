# Bab 2.3 A — Eksponen, basis, pengelompokan, produk dan hasil bagi pangkat

## 1. Mengapa kita memerlukan bahasa pangkat?

Sebuah ruangan hipotetis menggunakan ubin berbentuk persegi dengan panjang sisi 42 cm. Jika kita menghitung luas satu ubin, kita mengalikan 42 cm dengan 42 cm. Sebuah kotak berbentuk kubus dengan panjang rusuk 42 cm memiliki volume yang dihitung dengan tiga faktor 42 cm. Kedua perhitungan mempunyai faktor yang diulang, tetapi jumlah pengulangannya berbeda.

Untuk kasus pertama kita menulis $42^2$; untuk kedua kita menulis $42^3$. Sketsa konseptual berikut memperlihatkan panjang sisi $s$ pada persegi dan tiga arah rusuk $s$ pada kubus. Luasnya $s\cdot s$, volumenya $s\cdot s\cdot s$.

```text
  +-------+          +-------+
  |       |         /       /|
  |       | s      +-------+ |
  |       |        |       | | s
  +-------+        |       |/ 
      s            +-------+
                       s
```

Pangkat bukan sekadar cara menyingkat tulisan, sebab kita dapat menalar terhadap **berapa kali** sejumlah faktor muncul sebelum menghitung nilai numeriknya. Ini menjadi dasar faktorisasi aljabar, pengembangan polinomial dan metode untuk menuliskan bilangan yang sangat besar atau kecil.

Bayangkan suatu kotak berisi tiga kotak kecil, masing-masing berisi tiga kotak lagi, sampai empat lapis. Kita tidak perlu membuat daftar seluruh objek. Jika setiap kotak pada lapisan tertentu memuat tepat tiga anak pada lapisan berikut dan kita menghitung hanya lapisan terdalam, maka jumlah objek adalah $3\cdot3\cdot3\cdot3=3^4=81$.

Jika kita ingin menghitung semua kotak sepanjang hierarki, hasilnya berbeda. Jadi model mengatur apa yang dimaksud pengulangan, dan notasi hanya menyatakan hasil perkalian yang sudah diputuskan.

**Status epistemologis:** banyaknya kotak pada setiap tingkat dan ukuran ubin adalah asumsi contoh hipotetis. Rumus luas dan volume konkret yang memotivasi pangkat akan dijelaskan dengan bukti geometri. Hukum pangkat yang akan kita buktikan sekarang tidak bergantung pada pengukuran: ia berasal dari definisi perkalian berulang dan hukum operasi bilangan real.

Tujuan:

- membaca basis, eksponen, pangkat dan koefisien dari notasi;
- mengubah perkalian berulang menjadi notasi pangkat dan melakukan kebalikannya tanpa mengubah cakupan basis;
- memahami tanda negatif, cakupan kurung, dan urutan operasi termasuk pecahan serta pangkat bertingkat;
- membuktikan dan memakai hukum perkalian dan pembagian pangkat berbasis sama;
- menjelaskan mengapa eksponen nol perlu didefinisikan dengan cara tertentu, serta mengapa basis nol wajib diperiksa;
- menyederhanakan produk dan hasil bagi dengan beberapa basis, koefisien bilangan bulat/rasional dan basis berupa kelompok ekspresi atau indeks simbolis.

Prasyarat utama: [Bab 0.2](ch00-02-arithmetic.md), [1.1](ch01-01-language.md), [1.2](ch01-02-operation-laws.md), [2.1 B](ch02-01b-laws.md), [2.1 C](ch02-01c-signed.md), [2.2 B](ch02-02b-order-proofs.md). Bila masih sulit membedakan faktor dari suku, ulangi Bab 1.1.

Kredit: [R2 Ellis–Burzynski, Elementary Algebra, §2.5 hlm. 71–79 (hingga sebelum §2.6), §2.6 hlm. 79–88 (hingga sebelum §2.7)](../../REFERENCES.md#r2), seluruh definisi, contoh, latihan dan review. [R1 Serge Lang, Basic Mathematics, Bab 3 §3 hlm. 70–74](../../REFERENCES.md#r1) dibaca utuh.

Bagian ini membahas definisi pangkat integer positif dan mulai menurunkan kondisi eksponen nol/negatif; bagian lanjutan akan menuntaskan aturan pangkat majemuk, eksponen negatif, akar, pangkat rasional dan notasi ilmiah.

Materi eksponen irasional pada taraf R1 akan diterangkan sebagai perluasan yang tidak dibangun dari perkalian berulang secara langsung. Semua ilustrasi dan latihan dibuat sendiri.

## 2. Kartu istilah dan definisi pangkat positif

| Istilah | Etimologi | Makna teknis |
|---|---|---|
| *Base*, basis | Latin *basis*, dari Yunani yang berarti landasan (H6). | Pada $b^n$, $b$ adalah seluruh objek yang dipangkatkan. Pada $7x^2$, basis pangkat adalah $x$, bukan $7x$. |
| *Exponent*, eksponen | Latin *exponere*, meletakkan atau menyatakan ke luar, dari *ex-* dan *ponere* (H6). | Pada pangkat integer positif, angka yang menghitung banyak kemunculan faktor identik. $n$ bukan pengali dari $b$ kecuali kebetulan nilainya sama. |
| *Power*, pangkat | Bahasa Prancis lama yang berakar pada Latin *posse*, mampu (H6). | Nilai/ekspresi hasil pemangkatan, misalnya $5^3=125$. Dalam pemakaian sehari-hari kata pangkat kadang menyebut indeks; kita akan membedakan basis, eksponen dan hasil. |
| *Superscript*, tulisan atas | Latin *superscriptus*, dari *superscribere*, menulis di atas. | Karakter kecil yang ditulis di bagian atas kanan, seperti 4 pada $x^4$. Tidak semua superscript berarti eksponen, tergantung konteks notasi. |
| *Squared*, kuadrat | Kata square berkaitan dengan Latin *quadrare*, membuat persegi (H6). | Pangkat dua, misalnya $t^2$. Geometri persegi panjang sisi sama memberi motivasi, tetapi bilangan basis negatif juga dapat dikuadratkan sebagai operasi aljabar. |
| *Cubed*, kubik/pangkat tiga | Yunani *kybos*, kubus/dadu (H6). | Pangkat tiga, misal $(-2)^3=-8$; sebuah volume nyata tidak dimodelkan dengan panjang negatif. |
| *Parenthesis*, kurung biasa | Yunani *parentithenai*, menyisipkan, lewat Latin Akhir. | Tanda $(\ )$ yang mengelompokkan ekspresi menjadi satu objek dalam konteks operasi. $(3x)^2$ berbeda dengan $3x^2$. |
| *Bracket*, kurung siku | Asal yang diduga dari bahasa Prancis Pertengahan *braguette*, terkait bentuk penyangga; riwayat tidak sepasti kata lain. | $[\ ]$ untuk pengelompokan dalam ekspresi; konteks interval adalah penggunaan notasi lain. |
| *Precedence*, prioritas operasi | *Precedent* dengan akhiran *-ence*; akar Latin *praecedere*, bergerak lebih dahulu. | Konvensi membaca struktur ketika kurung tidak ditulis. Tidak membenarkan mengubah $a+b$ menjadi faktor. |
| *Product*, hasil kali | Latin *productus*, membawa ke depan (H6). | Hasil dari perkalian, misalnya $2\cdot 3$. Beda dengan suku dalam sebuah jumlah. |
| *Quotient*, hasil bagi | Latin *quotiens*, berapa kali (H6). | $a/b$ pada penyebut nonnol, bukan sekadar simbol tanpa syarat. |
| *Monomial*, monomial/suku tunggal | Gabungan unsur *mon-* (satu) dengan *-nomial* dari binomial. | Untuk polinomial biasa, satu hasil kali koefisien dengan pangkat integer nonnegatif dari peubah, misalnya $-3x^2y^4$. $x+2$ bukan monomial. |

Kredit istilah: [H6](../../REFERENCES.md#h6) untuk basis, pangkat, eksponen, square/cube serta istilah perkalian/pembagian; [H19](../../REFERENCES.md#h19) untuk superscript, parenthesis, bracket, precedence, recur dan monomial. Makna matematis didasarkan definisi dalam bagian ini dan R2 hlm. 71–74, 79–80; bukan disimpulkan hanya dari asal kata.

### 2.1 Definisi yang dapat digunakan tanpa ambiguitas

Ambil real $a$ dan bilangan bulat positif $n$. Definisikan

```math
a^n=\underbrace{a\cdot a\cdots a}_{n\text{ faktor}},
\qquad n=1,2,3,\ldots.
```

Definisi rekursif yang ekuivalen: $a^1=a$ dan $a^{n+1}=a^n a$ untuk setiap $n\ge1$. Dengan kata lain, ketika eksponen bertambah 1, kita menyisipkan tepat satu faktor $a$ lagi ke hasil kali yang telah diketahui.

Istilah rekursif (*recursive*, dari Latin *recurrere*, kembali/berlari balik; H19) menunjuk aturan yang menentukan nilai tahap berikut dari tahap sebelumnya; ini berbeda dari menduga pola hanya dari beberapa contoh.

Definisi konsisten dengan sifat asosiatif perkalian, sehingga letak kurung selama seluruh operasi adalah perkalian tidak mengubah nilai.

Dalam R2 konvensi *natural number* untuk eksponen di tahap awal berarti 1, 2, 3, dan seterusnya. Karena dalam buku ini kita juga memakai konvensi nol sebagai bilangan asli di beberapa konteks, agar tidak membingungkan syarat di sini ditulis eksplisit $n\in\mathbb Z_{>0}$. Nol sebagai eksponen akan menjadi perluasan definisi tersendiri, bukan menghitung sejumlah faktor dengan cara yang belum didefinisikan.

Contoh $6^4=6\cdot6\cdot6\cdot6=1296$. Bukan $6\cdot4=24$ atau $6+6+6+6=24$. Perkalian bilangan asli dapat menggambarkan penjumlahan berulang, sedangkan pangkat integer positif menggambarkan perkalian berulang. Dua tingkat operasi itu harus dipisahkan.

Jika tiga faktor semuanya $u-5$, produk $(u-5)(u-5)(u-5)=(u-5)^3$. Faktor tidak harus angka yang kecil. Ekspresi dalam kurung, misalnya $u-5$, menjadi **satu** faktor untuk setiap pengulangan.

Suatu hasil kali dapat memuat beberapa macam faktor yang masing-masing berulang, atau faktor yang hanya muncul satu kali. Misal $2\cdot2\cdot3\cdot q\cdot q\cdot q\cdot(s+1)(s+1)=2^2\cdot3\cdot q^3(s+1)^2$. Faktor $3$ muncul sekali, jadi $3^1$ boleh tetapi biasanya tidak perlu ditulis.

Tidak benar bahwa hasil kali yang bukan pengulangan satu basis harus berisi semua faktor berbeda. Contoh tersebut memiliki campuran faktor berbeda dan berulang. Kita mengelompokkan tiap jenis faktor sesuai hukum komutatif dan asosiatif pada real.

### 2.2 Membaca pangkat dalam kalimat

- "$b$ pangkat sembilan" menjadi $b^9$.
- "$x$ kuadrat ditambah $y$ pangkat tiga" menjadi $x^2+y^3$.
- "Enam kali kuadrat dari selisih $x$ dan empat" menjadi $6(x-4)^2$.
- "Kuadrat dari enam kali selisih $x$ dan empat" menjadi $[6(x-4)]^2$.
- "Pangkat tiga jumlah dua bilangan $a,b$ dikurangi pangkat lima selisihnya" menjadi $(a+b)^3-(a-b)^5$.

Bagaimana membedakan dua kalimat yang hampir sama? Temukan objek yang dipangkatkan sebelum menulis superscript. Kata "kuadrat dari" biasanya menunjuk ekspresi yang mengikuti frasa itu secara lengkap. Bila bahasa alami ambigu, gunakan kurung untuk menegaskan maksud.

Kredit: R2 §2.5.2–2.5.9 hlm. 71–74, latihan verbal dan pengulangan hlm. 76–78; R1 §3 hlm. 70–71.

## 3. Lingkup basis: kurung bukan dekorasi

Tiga tulisan di bawah tampak mirip tetapi merujuk tiga hal berbeda.

```math
5x^3,\qquad (5x)^3,\qquad 5^3x.
```

Tulisan pertama mempunyai koefisien 5 dan basis pangkat $x$. Ekspansi tanpa eksponen: $5xxx$. Tulisan kedua punya satu basis $5x$, sehingga ekspansinya $(5x)(5x)(5x)$; dengan mengelompokkan angka dan peubah hasilnya $125xxx$. Tulisan ketiga mempangkatkan 5, bukan $x$, sehingga $5\cdot5\cdot5\cdot x=125x$. Jika $x=2$, ketiganya masing-masing 40, 1000 dan 250. Perbedaan bukan kesalahan pembulatan, melainkan struktur yang berbeda.

Gunakan diagram baca ini:

```text
   5 x^3       multiply(5, power(x,3))
  (5 x)^3      power(multiply(5,x),3)
   5^3 x       multiply(power(5,3),x)
```

Kata dalam diagram menunjukkan susunan operasi saja, bukan sintaks bahasa pemrograman yang harus dipelajari. Kita akan menggunakan bentuk matematika standar sepanjang buku.

### 3.1 Tanda minus dan nilai nol

Pada konvensi aljabar biasa, $-4^2$ berarti $-(4^2)=-16$, bukan $(-4)^2$. Jika minus adalah bagian dari basis, tulis $(-4)^2=16$. Pada pangkat ganjil, keduanya bisa kebetulan sama: $-4^3=-64$ dan $(-4)^3=-64$, tetapi kedua ekspresi tetap mempunyai struktur berbeda. Untuk $n$ integer positif, $(-a)^n$ sama dengan $a^n$ jika $n$ genap dan $-a^n$ jika $n$ ganjil; buktinya membentuk pasangan faktor $-1$.

Bila $a=0$, $0^n=0$ untuk $n\ge1$. Bila $a\ne0$, $a^n\ne0$, sebab produk berhingga faktor nonnol dalam real nonnol. Kita akan memerlukan fakta ini ketika membagi dengan pangkat. Ingat: $0^2=0$ tidak berarti $0^0=0$ atau $0^{-2}=0$. Dua tulisan terakhir belum mendapatkan definisi yang sah dari aturan ini.

### 3.2 Menemukan penyangkal dan kapan kesamaan benar

Pernyataan "$(4t)^2=4t^2$ untuk semua real $t$" salah. Untuk satu penyangkal, pilih $t=1$: $16\ne4$. Pengujian satu nilai dapat **menyangkal** klaim universal; untuk membuktikan kesamaan selalu berlaku, kita memerlukan alasan simbolis.

Kapan sebenarnya persamaan itu benar?

```math
(4t)^2=4t^2
\iff16t^2=4t^2
\iff12t^2=0
\iff t^2=0
\iff t=0.
```

Tidak membagi dengan $t^2$ pada awal, sebab kita mungkin membuang solusi $t=0$. Untuk konstanta umum $k$, $(kt)^2=kt^2$ berarti $k(k-1)t^2=0$. Jika $k=0$ atau $k=1$, semua $t$ memenuhi. Bila $k$ lain, hanya $t=0$. Kita melihat struktur aljabar dan kasus nol bersama-sama.

Contoh kekeliruan lain: $(u+v)^2=u^2+v^2$. Distribusikan:

```math
(u+v)(u+v)=u^2+uv+vu+v^2=u^2+2uv+v^2.
```

Identitas salah tadi hanya benar ketika $2uv=0$, yaitu $u=0$ atau $v=0$. Penyangkal $u=2,v=-1$ memberi $1$ di kiri dan $5$ di kanan. Pangkat dari **hasil kali** memang dapat disebar (kita akan membuktikan secara umum di 2.3 B), tetapi pangkat dari **jumlah** tidak memiliki aturan yang sama. Perbedaan ini penting ketika memfaktorkan polinomial nanti.

### 3.3 Memperluas notasi hingga setiap faktor tampak

Tulis $(4a^2b^3)^2$ tanpa satu pun eksponen: $(4aabbb)(4aabbb)$. Kurung luar berarti ulang **semua** faktor, sedangkan pangkat dalam menunjukkan pengulangan faktor di dalam. Jangan menulis $4aabbb\cdot4$ karena faktor lainnya hanya muncul sekali; jangan pula mengembangkan jumlah seperti $(a+3)^2$ langsung ke $a^2+3^2$.

Untuk $(p^2-q)^3(p+q^2)^2$, satu ekspansi tanpa eksponen ialah

```math
(pp-q)(pp-q)(pp-q)(p+qq)(p+qq).
```

Tidak perlu mendistribusikan seluruh hasil kali menjadi penjumlahan karena tugas semata menghilangkan notasi eksponen. Jika tugas meminta ekspansi polinomial, barulah distribusi lebih lanjut diperlukan. Selalu identifikasi operasi yang diminta.

Kredit: R2 §2.5.5–2.5.8 hlm. 73–74, latihan cakupan basis, penyangkal dan kondisi kesamaan hlm. 77–78; R1 Bab 3 §3 hlm. 70.

## 4. Urutan operasi yang melibatkan eksponen

Dalam [Bab 1.4](ch01-04-logic.md) dan [Bab 2.1 C](ch02-01c-signed.md), kita sudah mempelajari bahwa kurung dan garis pecahan membantu mengungkap struktur. Pangkat menambah satu tingkat operasi. Konvensi yang dipakai di buku ini:

1. Tentukan pengelompokan terdalam, termasuk pembilang dan penyebut yang dipisahkan garis pecahan.
2. Evaluasi pangkat sebelum perkalian atau pembagian biasa, dan sebelum tanda minus di luar basis.
3. Lakukan perkalian dan pembagian yang berada pada tingkat pengelompokan yang sama dari kiri ke kanan.
4. Lakukan penjumlahan dan pengurangan yang berada pada tingkat sama dari kiri ke kanan.

Untuk pangkat terpisah seperti $2^3+4^2$, kita boleh menghitung pangkat dari kiri ke kanan, tetapi tidak wajib jika keduanya independen. Untuk pangkat tersusun tanpa kurung, buku ini mengikuti konvensi pengelompokan ke kanan, $a^{b^c}=a^{(b^c)}$, bukan $(a^b)^c$.

Ini berbeda dari rantai pembagian biasa yang dikaitkan ke kiri. Jika perangkat lunak menggunakan konvensi berbeda, tulis kurung eksplisit. Kita tidak perlu menghafal akronim untuk menebak prioritas: cari operasi yang argumennya sudah diketahui.

### 4.1 Contoh operasi campuran

Hitung $7^2+4\cdot(3+5)-2^3$.

```math
7^2+4\cdot(3+5)-2^3
=49+4\cdot8-8
=49+32-8=73.
```

Selesaikan kurung $3+5$ terlebih dahulu. Pangkat 49 dan 8 bisa dihitung sebagai bagian terpisah. Perkalian 4 dan 8 dilakukan sebelum penjumlahan.

Hitung $18-24\div3\cdot2+3^2$.

```math
18-(24\div3)\cdot2+9=18-16+9=11.
```

Pembagian dan perkalian mempunyai tingkat sama. Jangan mengubah $24\div3\cdot2$ menjadi $24/(3\cdot2)=4$. Kecuali ada kurung, konvensi kiri-ke-kanan memberi $(24/3)\cdot2=16$.

Hitung $[2(3+1)^2]^3$.

Dalam kurung biasa $3+1=4$. $4^2=16$. Dalam kurung siku, $2\cdot16=32$. Baru pangkat luar: $32^3=32768$. Menyelesaikan pangkat luar sebelum memahami seluruh basis membuat kesalahan yang sulit dilacak.

### 4.2 Garis pecahan punya fungsi pengelompokan

Hitung

```math
\frac{3^2+2(5-1)}{2^3+1}+\frac{4^2-7}{3^2}.
```

Pecahan kiri: pembilang $9+2\cdot4=17$, penyebut $8+1=9$. Pecahan kanan: pembilang $16-7=9$, penyebut $9$. Setelah keduanya dihitung, hasil $17/9+1=26/9$. Jangan membagi salah satu suku pembilang saja dengan penyebut.

Sebelum membagi, cek penyebut. Ekspresi $\frac{5^2-3}{2^4-4^2}$ tak terdefinisi karena penyebut $16-16=0$. Tidak bisa diselamatkan dengan mengubah urutan operasi atau menulis 0 sebagai hasil. Syarat ini berlaku untuk pembilang nol juga.

Contoh lebih bertingkat:

```math
\frac{[3(2^2+1)]^2-5^3}{2^3+2}-\frac{(-3)^3+35}{2^2}.
```

Kurung kecil pertama $2^2+1=5$ sehingga $[3\cdot5]^2=225$. $5^3=125$, maka pembilang pertama 100, penyebut 10, pecahan pertama 10. Pembilang kedua $-27+35=8$, penyebut 4, pecahan kedua 2. Hasil $10-2=8$. Ini dapat dihitung sebagai dua masalah kecil, bukan satu baris yang penuh simbol.

### 4.3 Basis pecahan dan desimal

Hitung $(3/5)^3= (3/5)(3/5)(3/5)=27/125$. Tetapi $3/5^3=3/125$ sebab yang dipangkatkan hanya 5. Pada $(0.3)^3$, gunakan pecahan eksak $3/10$, hasil $27/1000=0.027$. Jika menulis $3(0.1)^3$, hasil $3/1000=0.003$. Cakupan basis menentukan koefisien numerik.

Untuk $2^{3^2}=2^9=512$, sedangkan $(2^3)^2=8^2=64$. Pangkat bertingkat adalah contoh nyata mengapa tanda kurung terbaik ketika pembaca bisa menafsirkan struktur dengan dua cara. Bukan seluruh ekspresi pangkat dapat dikerjakan kiri-ke-kanan.

Kredit: R2 §2.5.10–2.5.14 hlm. 74–79, termasuk ragam latihan pengelompokan, pembagian, desimal/pecahan dan review. Konvensi pangkat bertingkat dituliskan eksplisit sebagai pengembangan notasi Math-Machine; sumber memperkenalkan urutan pangkat sebelum kali/bagi.

## 5. Hukum produk: alasan untuk menjumlahkan eksponen

### 5.1 Bukti untuk satu basis identik

Ambil real $a$ dan integer positif $m,n$. Kita punya

```math
a^m a^n =
\underbrace{a\cdots a}_{m\text{ faktor}}\,
\underbrace{a\cdots a}_{n\text{ faktor}}.
```

Seluruh ekspresi adalah satu hasil kali. Asosiativitas memungkinkan dua kelompok faktor dilebur tanpa mengubah hasil. Sekarang jumlah faktor identik adalah $m+n$. Menurut definisi pangkat, hasilnya

```math
a^m a^n=a^{m+n}.
```

Ini bukan hukum bahwa semua eksponen yang terlihat dapat dijumlahkan. Syarat penting: basis sama, operasi utama perkalian, dan saat ini eksponen integer positif. Bukti tidak membutuhkan $a>0$ atau $a\ne0$ pada tahap tersebut; jika $a=0$, kedua sisi nol karena eksponen positif.

Contoh $x^7 x^3=x^{10}$; $(p-6)^4(p-6)^5=(p-6)^9$. Basis kedua adalah ekspresi dalam kurung yang identik, tidak perlu mendistribusikan atau menghitung nilainya. Untuk $x^{n+1}x^{m+2}$ dengan $m,n$ integer positif, kita menjumlahkan **seluruh** ekspresi eksponen:

```math
x^{(n+1)+(m+2)}=x^{n+m+3}.
```

Ini masih sah walaupun $m,n$ tidak diketahui tepat. Jika ditulis $x^{n+m}+3$, angka 3 keluar sebagai suku tambahan, yang bukan hasil operasi tadi.

Dalam sumber juga ada latihan yang memakai bentuk simbol arbitrer sebagai basis atau eksponen. Misalnya saya nyatakan $\square$ dan $\triangle$ melambangkan integer positif (bukan operasi). Maka $a^{\square}a^{\triangle}=a^{\square+\triangle}$.

Jika yang dipakai sebagai basis adalah objek simbolis yang nilainya suatu real $B$, tetap berlaku $B^3B^4=B^7$. Simbol hanya nama; pembuktian tidak mengandalkan bentuk huruf. Jika tanda itu belum memiliki domain integer positif, aturan yang telah dibuktikan tidak otomatis berlaku.

### 5.2 Banyak basis dan koefisien

Sederhanakan $(6x^2y^4)(-3xy^5)(2x^3)$. Kita boleh memindahkan faktor real menggunakan komutativitas dan memasangnya kembali menggunakan asosiativitas:

```math
(6\cdot(-3)\cdot2)\,(x^2 x x^3)\,(y^4y^5)
=-36x^{2+1+3}y^{4+5}
=-36x^6y^9.
```

Jangan memasukkan 6, -3 atau 2 sebagai eksponen. Mereka adalah koefisien, faktor numerik yang dikalikan biasa. Jangan menggabungkan $x^6y^9$ menjadi $(xy)^{15}$ karena basis berbeda. Jika suatu ekspresi memiliki basis sama dan bukan peubah tunggal, seperti $(6(a+1)^3)\cdot(5(a+1)^2)$, hasilnya $30(a+1)^5$. Kita belum perlu mengembangkan $(a+1)^5$.

Untuk koefisien rasional:

```math
\left(\frac78 a^2 b\right)\left(-\frac{12}{21}a b^5\right)
=\left(-\frac{84}{168}\right)a^3b^6
=-\frac12 a^3b^6.
```

Kita menyederhanakan koefisien terlebih dahulu dengan aritmetika pecahan; hukum eksponen mengurus pengulangan tiap basis. Kedua proses independen selama yang terlibat semuanya faktor dalam hasil kali.

### 5.3 Pembatalan pola yang tampak menggoda

| Ekspresi | Saran keliru | Alasan |
|---|---|---|
| $a^3b^2$ | $(ab)^5$ | Basis berbeda dan jumlah eksponen tidak cocok. |
| $a^3+a^2$ | $a^5$ | Operasi utama penjumlahan, bukan perkalian. |
| $(a-1)^3(a+1)^4$ | $(a^2-1)^7$ | Basis berbeda; selisih dan jumlah tidak boleh dilebur sembarangan. |
| $(a^3)^2$ | $a^{3+2}$ | Pangkat luar berarti dua salinan $a^3$; hasil $a^6$. |
| $x^2+x^2$ | $x^4$ | Ada dua suku sama: hasil $2x^2$. |

Kasus dua basis yang tampak berbeda tetapi sebenarnya sama juga perlu hati-hati. $(x+y)^3(y+x)^2=(x+y)^5$ karena komutativitas penjumlahan menjamin basis identik. Sebaliknya $(x-y)^3(y-x)^2$ tidak mempunyai basis identik sebagaimana tertulis. Jika ingin menggabungkannya, harus membuktikan $y-x=-(x-y)$ dan memperhitungkan tanda pangkat; pangkat dua menghilangkan tanda. Hasilnya $(x-y)^5$, tetapi alasan bukan mengabaikan perbedaan urutan pengurangan.

Kredit: R2 §2.6.2–2.6.6 hlm. 79–82 dan latihan hlm. 85–88; R1 Bab 3 §3 hlm. 70. Bukti dan ragam contoh di sini dibuat baru.

## 6. Hukum hasil bagi: pengulangan yang dapat dibatalkan

### 6.1 Kasus eksponen pembilang lebih besar

Ambil $a\ne0$, integer positif $m,n$ dengan $m>n$. Karena $m=n+(m-n)$ dan $m-n>0$, hukum produk memberi

```math
a^m=a^n a^{m-n}.
```

Karena $a^n\ne0$, bagi kedua ruas dengan $a^n$:

```math
\frac{a^m}{a^n}=a^{m-n}.
```

Perhatikan bahwa pembatalan bukan menghapus simbol sesuka hati. Kita mengganti pembilang dengan produk yang mengandung penyebut sebagai **faktor**, lalu menggunakan invers nonnol.

Contoh $\frac{z^{13}}{z^6}=z^7$ untuk $z\ne0$. Ekspresi sederhana $z^7$ juga terdefinisi saat $z=0$, tetapi ekspresi asal tidak. Jika menyederhanakan, tulis $z^7,\ z\ne0$ agar domain tetap sama. Aturan domain tetap berlaku bahkan ketika tidak ada penyebut tersisa pada hasil.

Contoh dengan basis kelompok: $\frac{(s+8)^9}{(s+8)^4}=(s+8)^5$ dengan $s\ne-8$. Jika kita kemudian menguji nilai $s=-8$, jangan menyatakan persamaan awal benar dengan hasil nol. Pada nilai itu pembagian asal tidak terdefinisi.

Noncontoh: $\frac{x^4+2}{x^2}$ bukan $x^2+2$. Pembilang adalah jumlah, $x^2$ bukan faktor bersama dari seluruh pembilang. Pembagian yang sah pada $x\ne0$ ialah $x^2+2/x^2$. Perluasan ekspresi rasional akan memperdalam aturan ini.

### 6.2 Hasil bagi koefisien dan lebih dari satu basis

Sederhanakan

```math
\frac{42a^7 b^6 c^3}{30a^2 b^3c}.
```

Domain: $a,b,c\ne0$ karena semuanya faktor penyebut. Pisahkan koefisien dan kelompok basis:

```math
\frac{42}{30}\frac{a^7}{a^2}\frac{b^6}{b^3}\frac{c^3}{c}
=\frac75 a^5b^3c^2,\qquad a,b,c\ne0.
```

Bukan $12a^5b^3c^2$; koefisien dibagi dan bukan dikurangi. Tuliskan pangkat 1 untuk $c$ ketika perlu, agar aturan pengurangan jelas.

Sederhanakan $\frac{35(x+2)^9(3x-4)^5}{14(x+2)^6(3x-4)^2}$.

Pertama domain $x+2\ne0$ dan $3x-4\ne0$, sehingga $x\ne-2,4/3$. Hasil

```math
\frac52(x+2)^3(3x-4)^3,\qquad x\ne-2,4/3.
```

Tidak perlu memperluas kurung. Mengganti basis yang panjang dengan simbol bantu $A=x+2,\ B=3x-4$ dapat mempermudah identifikasi. Namun pembatasan $A,B\ne0$ harus diterjemahkan kembali ke syarat $x$.

Misal pula

```math
(2t^5u^3)\left(\frac{7t^6u^4}{14t^2u}\right)
= t^{5+6-2}u^{3+4-1}
=t^9u^6,\qquad t,u\ne0.
```

Ini menggabungkan hukum produk dan hasil bagi setelah mengatasi tanda pecahan. Cara lain, ubah produk menjadi satu pecahan dan sederhanakan. Keduanya sama selama domain dipertahankan.

### 6.3 Eksponen simbolis dan tiga kemungkinan selisih

Untuk $\frac{a^p}{a^q}$ dengan $p,q\in\mathbb Z_{>0}$, ada tiga kemungkinan: $p>q$, $p=q$, $p<q$. Kasus pertama sudah dibuktikan. Kasus kedua memberi $a^p/a^p=1$ jika $a\ne0$, tetapi notasi $a^{p-p}=a^0$ belum didefinisikan.

Kasus terakhir memberi hasil bagi yang dapat ditulis kebalikan $1/a^{q-p}$, karena $a^q=a^p a^{q-p}$ dan $a^p\ne0$. Contoh $\frac{2^2}{2^5}=1/2^3=1/8$. Kita belum mendefinisikan pangkat negatif secara keseluruhan di tahap ini; kasus itu dikerjakan lengkap pada Bagian B.

Jika $p,q$ belum diketahui dan kita tidak ingin memecah kasus, notasi $a^{p-q}$ akan nyaman **setelah** eksponen integer nol dan negatif didefinisikan. Pada tahap sekarang sebutkan kasus atau tuliskan ekspresi asli jika belum dapat menerapkan syarat. Untuk $x^{r+5}/x^{r+2}$ dengan $r$ integer positif, perbedaan pasti 3, maka $x^3$ pada $x\ne0$. Untuk $x^r/x^7$, kita belum tahu tanda $r-7$. Rumus simbolis tidak membebaskan kita dari syarat.

Kredit: R2 §2.6.7–2.6.9 hlm. 82–83, tiga kasus eksponen dan variasi hasil bagi/produk hingga hlm. 88.

## 7. Eksponen nol: definisi yang dipaksa oleh hukum

### 7.1 Mengapa harus 1 untuk basis nonnol?

Kita ingin memperluas pangkat dari integer positif ke nol dengan mempertahankan hukum produk. Untuk $a\ne0$, andaikan $a^0$ sudah diberi nilai $c$. Hukum yang ingin dipertahankan mengharuskan

```math
a^{1+0}=a^1a^0=ac.
```

Ruas kiri $a^1=a$, sehingga $a=ac$. Karena $a\ne0$, membagi dengan $a$ memberi $c=1$. Tidak ada pilihan nilai lain yang mempertahankan aturan seperti ini.

Maka **definisi perluasan** kita adalah

```math
a^0=1\quad\text{untuk }a\ne0.
```

Setelah didefinisikan, kita periksa hukum produk untuk eksponen nonnegatif: bila salah satu nol, mengalikan 1 tidak mengubah faktor lain; bila keduanya nol, $1\cdot1=1$; bila keduanya positif sudah dibuktikan. Jadi definisi baru konsisten untuk basis nonnol. Kasus $a^n/a^n=1=a^{n-n}$ juga kini konsisten. Tidak boleh mengambil aturan hasil bagi dengan eksponen nol sebagai premis sebelum definisi baru dibentuk; langkah tadi menjelaskan alasan logis pilihan 1.

Intuisi pengulangan nol faktor: "produk kosong" pada basis nonnol berperan sebagai identitas perkalian, yaitu 1, sebagaimana jumlah kosong lazim bernilai 0. Kita membatasi definisi pangkat real dasar ini untuk basis nonnol agar tidak mencampur berbagai konvensi tentang $0^0$.

### 7.2 Mengapa $0^0$ tidak didefinisikan di sini?

Untuk $a=0$, pembuktian $a=ac$ menjadi $0=0c$, benar bagi sembarang $c$ sehingga tidak menentukan nilai tunggal. Bukti hasil bagi $0^n/0^n=1$ pun tidak sah karena bentuk itu $0/0$ tak terdefinisi.

Dalam aljabar elementer kita memakai konvensi $0^0$ **tidak didefinisikan**. Konteks matematika tertentu (misalnya hasil kali kosong atau kombinatorika) dapat memilih konvensi $0^0=1$; itu tidak berarti pembagian nol menjadi sah. Kelak pada analisis limit, bentuk $0^0$ juga memerlukan konteks limit yang spesifik. Kita tidak akan memakai konvensi lain tanpa menyatakannya.

Contoh:

- $(-7)^0=1$ karena basis -7 nonnol.
- $-7^0=-(7^0)=-1$; tanda negatif tidak masuk basis.
- $4a^0=4$ dengan $a\ne0$.
- $(4a)^0=1$ dengan $a\ne0$; seluruh $4a$ adalah basis.
- $(2x-5)^0=1$ dengan $x\ne5/2$.
- $0^5=0$ karena eksponennya positif.
- $0^0$ tak terdefinisi menurut konvensi bab ini.

### 7.3 Pembatalan yang menyisakan faktor pangkat nol

Sederhanakan

```math
\frac{18r^5s^8(t-3)^4}{12r^2s^8(t-3)^4}.
```

Domain: $r,s,t-3$ nonnol. Hasil $\frac32 r^3 s^0(t-3)^0=\frac32 r^3$ pada $r,s\ne0,t\ne3$. Kedua faktor pangkat nol mewakili 1 **hanya dalam domain asal**. Jika $s=0$, hasil sederhana masih terlihat bernilai, tetapi soal asli tidak. Ini merupakan contoh penting mengapa memberi syarat bukan sekadar formalitas.

Sederhanakan $\frac{6x^0y^3}{2y}$. Baik pembilang maupun penyebut dapat memberi batas domain: $x\ne0$ karena $x^0$ dan $y\ne0$ karena penyebut. Hasil $3y^2$ dengan kedua batas tetap.

Kredit: R2 hlm. 83–85, aturan eksponen nol dan pengecualian nol, latihan pemangkatan nol pada basis sederhana/kelompok hingga hlm. 88; R1 hlm. 71–72 mengembangkan hasil untuk basis positif dari hukum POW1 dan POW2. Perluasan ke basis negatif nonnol untuk eksponen integer dibuktikan terpisah dari pangkat rasional.

## 8. Review keputusan sebelum menghitung

Pangkat kini kita perlakukan sebagai objek bahasa matematika dengan struktur. Gunakan urutan diagnosis:

1. **Temukan basis.** Jika ada tanda minus di luar atau faktor numerik sebelah kiri, periksa apakah ia bagian dari basis.
2. **Temukan operasi utama.** Hukum produk berlaku atas perkalian, bukan penjumlahan. Hukum hasil bagi berlaku atas pecahan dengan basis sama yang masing-masing merupakan faktor.
3. **Periksa eksponen dan domain.** Pada tahap ini eksponen positif dan nol punya definisi. Basis nol dilarang jika dipakai sebagai penyebut atau basis berpangkat nol.
4. **Kelompokkan faktor.** Sederhanakan koefisien sebagai angka biasa; jumlahkan atau kurangi indeks tiap basis identik.
5. **Kerjakan prioritas.** Kurung, pangkat, kali/bagi, tambah/kurang. Untuk bentuk rumit, tulis subekspresi dan hitung masing-masing.
6. **Pertahankan domain awal.** Bentuk yang lebih pendek bisa memiliki domain lebih luas; jangan memperluas diam-diam.
7. **Pemeriksaan.** Uji dengan beberapa nilai yang sah untuk mendeteksi salah pengelompokan, tetapi pembuktian identitas selalu dengan hukum yang berlaku untuk semua.

Kredit: R2 review §2.5.14 hlm. 79 dan §2.6.14 hlm. 88, menggabungkan notasi, garis bilangan dan klasifikasi, komutativitas/distribusi, operasi berpangkat dan pecahan. Latihan berikut mencakup semua metode tersebut.

## 9. Latihan bertingkat

Gunakan domain real, semua indeks positif integer kecuali dinyatakan lain. Jika ada pangkat nol atau penyebut, pertahankan setiap syarat nonnol yang diperlukan.

### A. Notasi, ekspansi dan penyangkal

1. Tulis "empat kali pangkat tujuh dari $q$" dan "pangkat tujuh dari empat kali $q$".
2. Tulis kuadrat selisih $t$ dan 9 ditambah pangkat tiga jumlah $t$ dan 2.
3. Tulis tanpa pengulangan faktor: $3\cdot3\cdot8\cdot8\cdot8\,xxyyyzz$ (jangan hitung faktor numerik).
4. Tulis tanpa pengulangan faktor: $(2a)(2a)(5b)(5b)(5b)$.
5. Tulis tanpa pengulangan faktor: $5pp(q-1)(q-1)(q+1)(q+1)(q+1)$.
6. Ringkas $( -6)(-6)ababa(-6)b$; biarkan $-6$ dalam basis pangkat.
7. Ringkas $7xyyxx-(s+2)(s+2)(s+2)$.
8. Ekspansikan tanpa eksponen $9x^3y^2$.
9. Ekspansikan tanpa eksponen $(9x)^3y^2$.
10. Ekspansikan tanpa eksponen $(5a^2b)^3$.
11. Ekspansikan tanpa eksponen $(u^2+v^3)^2(u-v)$.
12. Evaluasi $-6^2,(-6)^2,-6^3,(-6)^3$.
13. Beri penyangkal bahwa $(8t)^2=8t^2$ selalu; temukan semua $t$ real yang memenuhi.
14. Temukan semua $a,b$ supaya $(a+b)^2=a^2+b^2$.
15. Jika $c$ adalah konstanta, klasifikasi $t$ yang memenuhi $(ct)^2=ct^2$.
16. Jelaskan beda $(2/7)^3$ dan $2/7^3$; hitung keduanya.

### B. Urutan operasi

17. Hitung $3^3+5\cdot6$.
18. Hitung $5^2+2^4-6\cdot3$.
19. Hitung $4+3^2(7-2)$.
20. Hitung $(8^2-4^2)\div6$.
21. Hitung $[2(5-2)^2]^2$.
22. Hitung $(3^3+2^4-2\cdot4^2)^2/11$.
23. Hitung $1^7+0^4+3^2(4+1)^3$.
24. Hitung $\frac{5^2-1}{2^3}+\frac{4^3-1}{3^2}$.
25. Hitung $\frac{(2+5)^2+2}{3^2+8}$.
26. Hitung $\frac{7(5^2-3\cdot6)}{2^5-7}+\frac{6^2-1}{2^4-9}$.
27. Hitung $\frac{2(3^2+1)^2}{5^2}+3^2-\frac{(4+2)^3}{3^2}$.
28. Hitung $24\div3\cdot2+4^2$.
29. Hitung $3^{2^3}-(3^2)^3$.
30. Hitung $(-2)^4-(-3)^3-5^2$.
31. Hitung $(0.4)^2+(2/5)^3$.
32. Hitung $\frac{3^4-12}{4^2-2^4}$.

### C. Hukum produk dan hasil bagi

Simbol $\triangle,\square,\star,\circ$ pada soal adalah indeks integer positif; $p,q,r,n,k$ sebagai indeks juga integer positif. Huruf yang bukan indeks merupakan bilangan real. Tulis hasil eksak dan pertahankan domain.

33. Sederhanakan $4^3\cdot4^2$.
34. Sederhanakan $x^8x^6$.
35. Sederhanakan $y^2y^7y$.
36. Sederhanakan $(r+5)^2(r+5)^8$.
37. Sederhanakan $(3x^2y)(-7xy^3)(2y^2)$.
38. Sederhanakan $\left(\frac35u^2v^4\right)\left(\frac{10}{21}uv\right)$.
39. Sederhanakan $(7a^3b)(4b^2)(-2a b^5)$.
40. Sederhanakan $a^{p+2}a^{q+4}$.
41. Sederhanakan $3s^\triangle\cdot2s^\square$.
42. Sederhanakan $u^\triangle u^\square v^\star v^\circ$.
43. Sederhanakan $\frac{9^6}{9^4}$.
44. Sederhanakan $\frac{t^{15}}{t^8}$.
45. Sederhanakan $\frac{35p^8 q^5 r^2}{14p^4q^2r}$.
46. Sederhanakan $\frac{21(x-7)^6(2x+1)^5}{9(x-7)^4(2x+1)^2}$.
47. Sederhanakan $(4a^2b^3)\frac{15a^6b^5}{6a^3b^2}$.
48. Sederhanakan $\frac{12u^3v^9(w-u^2)^7(u+w)^3}{8u^2v^4(w-u^2)^3}$.
49. Sederhanakan $\frac{x^{n+7}}{x^{n+2}}$.
50. Sederhanakan $\frac{a^{k+4}a^{k+2}}{a^{2k+3}}$.
51. Sederhanakan $\frac{8x^p y^{q+3}z^r}{2x^p y^q z^{r-1}} \text{ dengan }r>1$.
52. Sederhanakan $\frac{a^{\square+\triangle}}{a^\triangle}$.
53. Sederhanakan $(a+b)^4(b+a)^3$.
54. Sederhanakan $(x-2)^3(2-x)^3$.
55. Sederhanakan $\frac{2^3}{2^7}$.
56. Sederhanakan $\frac{5a^3b^7}{10a^8b^2}$.

### D. Pangkat nol, domain dan review

57. Tentukan $9^0$, $(-9)^0$, $-9^0$ dan $0^9$.
58. Apakah $0^0$ atau $0^5/0^5$ terdefinisi di bab ini?
59. Sederhanakan $(7t-3)^0$.
60. Sederhanakan $5a^0$ dan $(5a)^0$.
61. Sederhanakan $r^0/r^0$.
62. Sederhanakan $8^0\cdot8^4$ dan $3^4\cdot3^0$.
63. Sederhanakan $\frac{x^0y^0}{z^0}$.
64. Sederhanakan $\frac{39a^6b^3}{13a^6b}$.
65. Sederhanakan $\frac{26x^4 y^0 (z+1)^6}{4x^2(z+1)^6}$.
66. Sederhanakan $\frac{20m^3(n-4)^8}{5m^3(n-4)^8}$.
67. Sederhanakan $\frac{u^{m+4}}{u^{m+4}}$ untuk integer positif $m$.
68. Buktikan dari hukum produk dan $a^1=a$ bahwa jika $a\ne0$, perluasan eksponen nol harus bernilai 1.
69. Terjemahkan: bilangan dibagi 6 lalu ditambah 4 menghasilkan 12.
70. Gambar $-4<x\le2$ di garis bilangan. Daftarkan bilangan bulat dalam interval, serta seluruh bilangan asli dengan konvensi Lang (nol termasuk).
71. Apakah setiap bilangan bulat merupakan bilangan whole (nonnegatif)? Berikan penyangkal dan ubah $zy$ menggunakan komutativitas.
72. Distribusikan $7x(3p-4q)$ lalu hitung $\frac{(3+2)^2+3^2-2}{2^3}+\frac{3^3(4^2-2^3)}{6^2}$.

## 10. Pembahasan latihan

### A. Notasi, ekspansi dan penyangkal

1. $4q^7$ dan $(4q)^7$. Kurung kedua mengelompokkan koefisien bersama variabel.
2. $(t-9)^2+(t+2)^3$.
3. $3^2\cdot8^3x^2y^3z^2$.
4. $(2a)^2(5b)^3$. Alternatif $2^2a^2\cdot5^3b^3$ jika setiap faktor dipisah.
5. $5p^2(q-1)^2(q+1)^3$.
6. $(-6)^3a^3b^3$. Ada tiga salinan $-6$, tiga $a$ dan tiga $b$.
7. $7x^3y^2-(s+2)^3$. Tidak melebur faktor melintasi pengurangan.
8. $9xxxyy$.
9. $(9x)(9x)(9x)yy$.
10. $(5aab)(5aab)(5aab)$.
11. $(uu+vvv)(uu+vvv)(u-v)$.
12. $-36,36,-216,-216$. Pada pangkat genap, memasukkan minus ke basis menghasilkan tanda berbeda; pada pangkat ganjil kebetulan sama.
13. $t=1$: kiri 64, kanan 8. Untuk kesamaan, $64t^2=8t^2\iff56t^2=0\iff t=0$.
14. Ekspansi kiri $a^2+2ab+b^2$. Kesamaan iff $2ab=0$, yang terjadi tepat ketika $a=0$ atau $b=0$.
15. $(ct)^2=ct^2\iff c(c-1)t^2=0$. Jika $c=0,1$, semua real $t$; jika tidak, hanya $t=0$.
16. $(2/7)^3=8/343$; $2/7^3=2/343$. Cakupan basis berbeda.

### B. Urutan operasi

17. $27+30=57$.
18. $25+16-18=23$.
19. $4+9\cdot5=49$.
20. $(64-16)/6=8$.
21. $[2\cdot9]^2=18^2=324$.
22. $(27+16-32)^2/11=121/11=11$.
23. $1+0+9\cdot125=1126$.
24. $24/8+63/9=3+7=10$.
25. $(49+2)/(9+8)=51/17=3$.
26. $49/25+35/7=49/25+5=174/25$.
27. $200/25+9-216/9=8+9-24=-7$.
28. $8\cdot2+16=32$.
29. $3^8-9^3=6561-729=5832$.
30. $16-(-27)-25=18$.
31. $4/25+8/125=28/125=0.224$.
32. Pembilang $81-12=69$, penyebut $16-16=0$. Ekspresi tak terdefinisi karena penyebut nol.

### C. Hukum produk dan hasil bagi

33. $4^{3+2}=4^5=1024$. Jumlahkan eksponen.
34. $x^{8+6}=x^{14}$. Basis sama.
35. $y^{2+7+1}=y^{10}$. Tulis y sebagai pangkat 1.
36. $(r+5)^{10}$. Basis kelompok identik.
37. $-42x^3y^6$. Koefisien 3·(−7)·2, eksponen x: 2+1; y: 1+3+2.
38. $\frac27u^3v^5$. Koefisien 30/105=2/7; eksponen u: 2+1, v: 4+1.
39. $-56a^4b^8$. Koefisien 7·4·(−2); eksponen a: 3+1, b: 1+2+5.
40. $a^{p+q+6}$. Jumlahkan seluruh indeks.
41. $6s^{\triangle+\square}$. Kedua simbol adalah indeks positif integer.
42. $u^{\triangle+\square}v^{\star+\circ}$. Jumlahkan indeks setiap basis secara terpisah.
43. $9^{6-4}=81$. Penyebut nonnol.
44. $t^7,\ t\ne0$. Kurangi 15−8.
45. $\frac52p^4q^3r,\ p,q,r\ne0$. 35/14=5/2, selisih 8−4, 5−2, 2−1.
46. $\frac73(x-7)^2(2x+1)^3,\ x\ne7,-1/2$. 21/9=7/3; syarat dari kedua kelompok penyebut.
47. $10a^5b^6,\ a,b\ne0$. 4·15/6=10, eksponen 2+6−3, 3+5−2.
48. $\frac32uv^5(w-u^2)^4(u+w)^3,\ u,v\ne0,\ w\ne u^2$. 12/8=3/2; eksponen selisih tiap faktor, termasuk 7−3 pada basis w−u². (u+w) hanya di pembilang.
49. $x^5,\ x\ne0$. Selisih (n+7)−(n+2)=5.
50. $a^{(2k+6)-(2k+3)}=a^3,\ a\ne0$. Kumpulkan eksponen pembilang terlebih dahulu.
51. $4y^3z,\ x,y,z\ne0$. 8/2=4; faktor x berpangkat sama melenyap di domain asal, q+3−q=3, r−(r−1)=1.
52. $a^\square,\ a\ne0$. Indeks selisih tepat persegi; bukan mengurangi basis.
53. $(a+b)^7$. Komutativitas penjumlahan menyamakan basis.
54. $-(x-2)^6$. 2−x=−(x−2), tanda pangkat ganjil negatif.
55. $\frac1{2^{7-3}}=1/16$. Pembatalan menyisakan empat faktor di penyebut.
56. $\frac{b^5}{2a^5},\ a,b\ne0$. 5/10=1/2, tersisa lima faktor a di penyebut dan lima b di pembilang.

### D. Pangkat nol, domain dan review

57. $1,1,-1,0$. Basis tiga pangkat pertama nonnol (minus ketiga berada di luar), dan eksponen terakhir positif.
58. Tidak. Definisi eksponen nol mensyaratkan basis nonnol; pecahan kedua mempunyai penyebut nol.
59. $1$ pada $t\ne3/7$. Pada $t=3/7$, basis nol, tidak terdefinisi.
60. Berturut-turut $5$ dan $1$, keduanya dengan $a\ne0$.
61. $1/1=1$ dengan $r\ne0$. Syarat pangkat nol tidak hilang.
62. $8^4=4096$ dan $3^4=81$. Eksponen nol memberi identitas perkalian.
63. $1$ pada $x,y,z\ne0$.
64. $3a^0b^2=3b^2$ dengan $a,b\ne0$.
65. $\frac{13}{2}x^2$ dengan $x,y\ne0,z\ne-1$. Faktor y berpangkat nol membatasi domain meskipun berada di pembilang.
66. $4$ dengan $m\ne0,n\ne4$. Keduanya berpangkat nol setelah pembatalan.
67. $u^0=1$ dengan $u\ne0$. Eksponen sama.
68. $a=a^{1+0}=aa^0$. Bagi dengan a nonnol: $a^0=1$. Ini alasan pilihan definisi yang menjaga hukum.
69. $x/6+4=12$. Jika diminta menyelesaikan, $x/6=8\iff x=48$.
70. Tandai -4 kosong, 2 penuh, arsir di antaranya. Integer $\{-3,-2,-1,0,1,2\}$, asli $\{0,1,2\}$. R2 dengan konvensi asli positif saja akan memberi $\{1,2\}$.
71. Tidak, $-6$ integer tetapi bukan whole. $zy=yz$ menggunakan komutativitas perkalian real.
72. $21xp-28xq$. Pecahan: pembilang pertama $25+9-2=32$, penyebut 8, hasil 4. Pembilang kedua $27(16-8)=216$, penyebut 36, hasil 6; jumlah 10.

## 11. Evaluasi penguasaan tanpa kunci

1. Definisikan $a^n$ secara eksplisit untuk integer positif $n$ dan jelaskan perbedaan dengan $na$.
2. Tulis notasi pangkat "tujuh dikali pangkat tiga selisih $x$ dan 1". Lalu tulis pangkat tiga dari keseluruhan hasil kali tersebut.
3. Ekspansikan $(7x^2y^3)^2$ tanpa eksponen dan tanpa mendistribusikan jumlah apa pun.
4. Berikan penyangkal $(6z)^2=6z^2$ dan tentukan semua solusi persamaan tersebut.
5. Tentukan semua real $u,v$ ketika $(u-v)^2=u^2+v^2$.
6. Hitung $[3(2^3-1)]^2-7^2$.
7. Hitung $\frac{4^2+3(5-2)}{7^2-4^2}+\frac{3^3-9}{2^3+1}$.
8. Jelaskan beda $-4^4$, $(-4)^4$, $2^{3^2}$ dan $(2^3)^2$; berikan nilainya.
9. Buktikan hukum produk dari definisi pangkat dan asosiativitas, termasuk menjelaskan syarat basis nol.
10. Sederhanakan $(5a^4b^2)(-2a^2)(3ab^7)$.
11. Sederhanakan $(x-8)^{p+1}(x-8)^{q+4}$ untuk indeks positif bulat $p,q$.
12. Buktikan hukum hasil bagi ketika eksponen pembilang lebih besar dan sebutkan syarat.
13. Sederhanakan $\frac{44r^8s^5(t+2)^6}{16r^3s^2(t+2)^4}$ dengan domain.
14. Jelaskan tiga kemungkinan selisih eksponen dalam $a^m/a^n$.
15. Turunkan alasan definisi $a^0=1$ untuk $a\ne0$; jelaskan mengapa argumennya gagal untuk nol.
16. Sederhanakan $\frac{27u^0v^6(w-5)^4}{9v^2(w-5)^4}$ dan tentukan domain asal.
17. Jika $\square,\triangle$ melambangkan indeks integer positif dan $\square>\triangle$, sederhanakan $a^{\square+\triangle}a^\triangle/a^\square$ serta nyatakan syarat.
18. Tuliskan semua bilangan asli $x$ (dengan konvensi nol termasuk) yang memenuhi $-3<x\le4$. Gambar pada garis.
19. Sederhanakan $8w(4a-3b)$ berdasarkan distributivitas. Sebutkan apakah ekspresi ini merupakan satu monomial sebelum ekspansi.
20. Hitung $\frac{(4+2)^2-4\cdot3}{2^3}+\frac{6^2+4^2}{2\cdot13}$.

Target 17/20 dan nomor 9, 12, 15, 16 benar secara alasan. Jika dua kesalahan atau lebih berasal dari cakupan basis, kerjakan ulang §3 dan seluruh latihan ekspansi sebelum lanjut. Jika kesulitan menghitung pecahan campuran, ulangi §4 dan Bab 0.3. Jangan memulai hukum pangkat negatif sebelum bisa menjelaskan domain hasil bagi.

**Cakupan:** R2 §2.5 dan §2.6 tercakup hingga jenis latihan review. Hukum pangkat dari pangkat/hasil kali/hasil bagi (R2 §2.7) dan perluasan integer negatif (R2 §3.7) dituntaskan pada [Bagian B](ch02-03b-integer-powers.md); notasi ilmiah (§3.8) serta seluruh akar/pangkat rasional dan persamaan pangkat (R1 Bab 3 §3) tetap terbuka pada installment berikut.
