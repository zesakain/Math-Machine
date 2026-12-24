# Bab PC 1.1 E — Persamaan fungsi, struktur operasi, dan estimasi

Bayangkan sebuah mesin yang tidak diketahui rumusnya. Kita tidak boleh melihat isi mesin, tetapi kita tahu bagaimana hasilnya berubah ketika dua masukan dijumlahkan. Apakah informasi itu cukup untuk menemukan fungsi yang tersembunyi?

Jawabannya bergantung pada jenis informasi yang tersedia. Kadang-kadang kita hanya dapat menentukan fungsi pada bilangan rasional. Kadang-kadang aturan tambahan memaksa seluruh fungsi menjadi identitas. Ada pula aturan yang tampaknya longgar, tetapi ternyata hanya dapat dipenuhi oleh fungsi konstan.

## 1. Bahasa persamaan fungsi

Persamaan biasa seperti $3x+5=11$ meminta kita menentukan sebuah bilangan. **Persamaan fungsi** (*functional equation*) meminta kita menentukan satu atau lebih fungsi yang memenuhi hubungan tertentu di antara nilai-nilainya.

Misalnya, sebuah fungsi $F:\mathbb R\to\mathbb R$ memenuhi:

```math
F(s+t)=F(s)+F(t)
```

Kita belum memberi rumus untuk $F$. Kita memberi aturan yang harus benar untuk **setiap** pasangan $s,t\in\mathbb R$. Tanda kurung di sebelah kiri berarti masukan fungsi adalah jumlah $s+t$, bukan bahwa fungsi dikalikan dengan kurung.

Salah satu solusi adalah fungsi $F(t)=4t$. Memasukkan rumus ini ke kedua sisi memberikan:

```math
\begin{aligned}
F(s+t)&=4(s+t),\\
F(s)+F(t)&=4s+4t.
\end{aligned}
```

Kedua ruas sama karena hukum distributif pada bilangan real.

Sebaliknya, $F(t)=t^2$ bukan solusi. Ambil $s=2$ dan $t=3$. Ruas kiri bernilai $25$, sementara ruas kanan bernilai $13$.

### Istilah dan dasar pengetahuan

| Istilah | Makna dalam pembahasan ini |
| --- | --- |
| Aditif (*additive*) | Mempertahankan operasi penjumlahan. Padanan ini terkait kata Inggris *add*, yang berakar pada Latin *addere*, menambahkan. |
| Multiplikatif (*multiplicative*) | Mempertahankan operasi perkalian. Kata *multiply* menelusuri Latin *multiplicare*, memperbanyak. |
| Identitas (*identity*) | Fungsi yang mengembalikan masukannya sendiri. Akar leksikal Latin *idem* berarti sama. |
| Konstan (*constant*) | Nilainya tetap untuk semua masukan; terkait Latin *constare*, berdiri tetap. |
| Estimasi (*estimate*) | Dalam bab ini, batas matematis yang dijamin, bukan sekadar tebakan numerik. |
| Kepadatan (*density*) | Di antara dua bilangan real yang berbeda selalu terdapat bilangan rasional. |

Akar kata memberi petunjuk intuitif, tetapi tidak membuktikan suatu sifat. Definisi aditif di atas merupakan syarat yang ditetapkan; konsekuensinya harus diturunkan melalui penalaran. Beberapa istilah ini telah diperkenalkan pada Basic Math. Lihat register referensi H4, H6, H8, H10, H11 untuk sejarah leksikal. Istilah estimasi digunakan menurut fungsi matematisnya tanpa klaim pencetus historis.

Untuk membedakan dua tugas, ingat:

- **Memeriksa solusi:** usulkan fungsi tertentu, lalu buktikan syaratnya benar.
- **Mengklasifikasikan solusi:** buktikan setiap fungsi yang memenuhi syarat harus termasuk dalam suatu daftar, kemudian periksa semua anggota daftar itu.

Tugas kedua lebih kuat. Bahkan ribuan pengujian nilai numerik tidak menjamin bahwa kita telah menemukan semua solusi.

## 2. Aditivitas: dari dua masukan ke semua bilangan rasional

**Kredit sumber:** R4, Michael Spivak, *Calculus*, edisi keempat (2008), Bab 3, soal 16, hlm. cetak 51–52 (PDF 70–71). Penjelasan, contoh, susunan bukti dan latihan berikut ditulis kembali secara orisinal berdasarkan konsep sumber.

Asumsikan $F:\mathbb R\to\mathbb R$ aditif. Kita tidak mengasumsikan kontinuitas, keberadaan turunan, atau suatu rumus khusus.

### 2.1 Nilai pada nol dan bilangan negatif

Substitusi $s=t=0$ menghasilkan:

```math
F(0)=F(0)+F(0).
```

Kurangkan $F(0)$ dari kedua ruas. Maka $F(0)=0$.

Selanjutnya, masukkan $s=x$ dan $t=-x$.

```math
\begin{aligned}
0&=F(0)\\
 &=F(x)+F(-x).
\end{aligned}
```

Dengan demikian:

```math
F(-x)=-F(x).
```

Setiap fungsi aditif pada bilangan real adalah fungsi ganjil. Implikasi sebaliknya tidak berlaku. Fungsi $x\mapsto x^3$ ganjil tetapi tidak aditif, karena $(1+2)^3=27$ sedangkan $1^3+2^3=9$.

### 2.2 Menjumlahkan banyak masukan

Apabila aturan aditif hanya menyebut dua masukan, bagaimana kita memperluasnya ke lima atau seratus masukan?

Untuk tiga masukan, kelompokkan dua yang pertama:

```math
\begin{aligned}
F(a+b+c)&=F((a+b)+c)\\
 &=F(a+b)+F(c)\\
 &=F(a)+F(b)+F(c).
\end{aligned}
```

Untuk $n$ masukan, gunakan induksi. Jika formula benar untuk $n$ masukan, maka:

```math
\begin{aligned}
F(x_1+\cdots+x_n+x_{n+1})
 &=F(x_1+\cdots+x_n)+F(x_{n+1})\\
 &=F(x_1)+\cdots+F(x_n)+F(x_{n+1}).
\end{aligned}
```

Kasus satu masukan adalah kesamaan dengan dirinya sendiri. Karena langkah induksi benar, formula berlaku untuk setiap bilangan asli positif $n$.

Khususnya, jika semua masukan sama dengan $x$, berlaku:

```math
F(nx)=nF(x)
\qquad (n=1,2,3,\ldots).
```

Argumen ini tidak memakai limit tak hingga. Kita menjumlahkan banyak masukan, tetapi jumlahnya selalu berhingga.

### 2.3 Menentukan nilai pada bilangan bulat

Tuliskan $c=F(1)$. Ini bukan parameter yang kita pilih sesuka hati; setiap fungsi tertentu sudah mempunyai nilai $F(1)$.

Bagi bilangan asli positif $m$, tuliskan $m$ sebagai jumlah $m$ buah angka satu. Maka:

```math
F(m)=mF(1)=mc.
```

Hasil sebelumnya memberi $F(0)=0$ serta $F(-m)=-F(m)$. Jadi:

```math
F(m)=mc\qquad (m\in\mathbb Z).
```

Misalnya, jika kita tahu $F(1)=-3$, maka $F(4)=-12$, $F(-7)=21$, dan $F(0)=0$. Kita belum memilih rumus untuk masukan irasional.

### 2.4 Menentukan nilai pada pecahan

Ambil bilangan asli positif $n$. Karena jumlah $n$ buah bilangan $1/n$ sama dengan satu, sifat penjumlahan berhingga memberi:

```math
F(1)=nF(1/n).
```

Kita mengetahui $n\ne0$. Oleh sebab itu:

```math
F(1/n)=\frac{c}{n}.
```

Untuk bilangan bulat $m$, menerapkan sifat kelipatan dan tanda negatif menghasilkan:

```math
F(m/n)=mF(1/n)=\frac{mc}{n}.
```

Setiap bilangan rasional $r$ mempunyai representasi $m/n$, dengan $m$ bulat dan $n$ bulat positif. Kita telah membuktikan:

```math
\boxed{F(r)=cr\quad\text{untuk semua }r\in\mathbb Q,\quad c=F(1).}
```

Lebih umum, untuk setiap $x\in\mathbb R$ dan $r=m/n\in\mathbb Q$, argumen yang sama pada jumlah $n$ buah $x/n$ memberi:

```math
F(rx)=rF(x).
```

Ini sering disebut linearitas terhadap skalar rasional, yaitu kemampuan mengeluarkan faktor rasional dari fungsi. Istilah *skalar* di sini hanya berarti bilangan yang mengalikan suatu masukan.

### 2.5 Jebakan perluasan ke real

Fungsi $x\mapsto cx$ jelas merupakan solusi aditif pada semua bilangan real. Namun, bukti di atas hanya memaksa nilai $F(r)$ untuk $r$ rasional.

Meskipun bilangan rasional dapat mendekati setiap bilangan real, kesamaan pada titik-titik rasional tidak otomatis menghasilkan kesamaan pada titik irasional. Untuk menggunakan pendekatan itu kita membutuhkan sifat tambahan, misalnya kontinuitas atau monotonisitas. Kita belum mengasumsikannya.

Jangan menulis $F(\sqrt{3})=c\sqrt{3}$ hanya karena telah menurunkan formula untuk pecahan. Jika kita nanti membuktikan kontinuitas, barulah pendekatan oleh bilangan rasional sah. Teori fungsi aditif yang tidak kontinu berada di luar cakupan bab ini.

## 3. Mempertahankan penjumlahan dan perkalian sekaligus

**Kredit sumber:** R4, Bab 3, soal 17, hlm. 52 (PDF 71). Metode pembuktian diadaptasi sebagai uraian pembelajaran, bukan salinan teks sumber.

Kini $F:\mathbb R\to\mathbb R$ memenuhi dua identitas untuk semua $x,y\in\mathbb R$:

```math
\begin{aligned}
F(x+y)&=F(x)+F(y),\\
F(xy)&=F(x)F(y).
\end{aligned}
```

Persamaan kedua disebut sifat multiplikatif. Fungsi nol memenuhi keduanya. Fungsi identitas $F(x)=x$ juga memenuhi keduanya. Adakah solusi lain?

### 3.1 Nilai di satu dan solusi nol

Dengan memilih $x=y=1$, diperoleh:

```math
F(1)=F(1)^2.
```

Faktorkan $F(1)(F(1)-1)=0$. Di dalam bilangan real, jika hasil kali dua bilangan nol maka setidaknya satu faktor nol. Jadi $F(1)=0$ atau $F(1)=1$.

Jika $F(1)=0$, untuk setiap $x$ berlaku:

```math
F(x)=F(x\cdot1)=F(x)F(1)=0.
```

Jadi $F$ identik nol.

Mulai sekarang, anggap $F$ bukan fungsi nol. Maka $F(1)=1$. Hasil pada bagian 2.4 langsung memberi $F(r)=r$ untuk setiap $r\in\mathbb Q$.

### 3.2 Nilai tidak nol dan kepositifan

Jika $x\ne0$, invers perkalian $1/x$ berada dalam domain. Maka:

```math
1=F(1)=F(x)F(1/x).
```

Karena hasil kali ini bukan nol, $F(x)\ne0$. Kita belum menyimpulkan tandanya.

Ambil $t>0$. Ada bilangan real $u=\sqrt t>0$, sehingga $u^2=t$. Sifat multiplikatif memberi:

```math
F(t)=F(u^2)=F(u)^2.
```

Karena $u\ne0$, kita sudah mengetahui $F(u)\ne0$. Kuadrat bilangan real tidak nol adalah positif. Jadi $F(t)>0$.

Perhatikan bahwa kita memakai keberadaan akar kuadrat real positif dan invers setiap masukan tidak nol. Kita tidak mengambil akar dari suatu persamaan dengan mengasumsikan bahwa fungsi otomatis mempertahankan akar.

### 3.3 Monotonisitas tegas

Fungsi disebut **naik tegas** (*strictly increasing*) jika masukan lebih besar selalu memberi hasil lebih besar. Kata *monoton* menunjuk perilaku yang konsisten dalam satu arah.

Jika $a>b$, maka $a-b>0$. Dari aditivitas:

```math
F(a)=F(b)+F(a-b).
```

Karena $F(a-b)>0$, diperoleh $F(a)>F(b)$. Dengan demikian $F$ naik tegas.

### 3.4 Kepadatan rasional menutup pembuktian

Di Basic Math kita telah mengenal fakta bahwa untuk $a<b$ terdapat $r\in\mathbb Q$ dengan $a<r<b$. Jika ingin mengingat alasannya, pilih bilangan asli $n$ yang cukup besar sehingga $n(b-a)>1$. Terdapat bilangan bulat $m$ yang memenuhi $na<m\le na+1<nb$. Bagilah dengan $n>0$; diperoleh $a<m/n<b$.

Sekarang pilih $x$ real sembarang. Andaikan $F(x)>x$. Kepadatan rasional memberi bilangan rasional $r$ antara $x$ dan $F(x)$:

```math
x<r<F(x).
```

Karena $F$ naik tegas, $x<r$ menghasilkan $F(x)<F(r)=r$. Ini bertentangan dengan $r<F(x)$.

Jika $F(x)<x$, pilih rasional $r$ yang memenuhi $F(x)<r<x$. Monotonisitas kemudian memberi $r=F(r)<F(x)$, kembali bertentangan.

Tidak tersisa kemungkinan lain selain $F(x)=x$. Kita membuktikan klasifikasi:

```math
\boxed{F\equiv0\quad\text{atau}\quad F(x)=x\text{ untuk semua }x\in\mathbb R.}
```

Verifikasi kedua fungsi dengan memasukkan nilainya ke persamaan semula. Dengan itu, pembuktian kebutuhan dan kecukupan telah lengkap.

Inilah contoh penting dalam epistemologi matematika: kesamaan pada bilangan rasional bukan alasan tunggal kesimpulan. Akar real, aturan perkalian, kepositifan, monotonisitas dan kepadatan masing-masing mempunyai peran dalam rantai alasan.

## 4. Memisahkan dua variabel menjadi faktor satu variabel

**Kredit sumber:** R4, Bab 3, soal 18–19, hlm. 52 (PDF 71).

Pertimbangkan fungsi $P,Q,U,V:\mathbb R\to\mathbb R$. Kita ingin mengetahui kapan hubungan berikut benar untuk semua $x,y$:

```math
P(x)Q(y)=U(x)V(y).
```

Kata **pemisahan** (*separation*) berarti bahwa ketergantungan pada $x$ dan pada $y$ ditempatkan pada faktor yang berbeda. Contohnya, $x^2(y-1)$ sudah dalam bentuk produk terpisah. Syarat kita menanyakan apakah dua pemisahan menghasilkan fungsi dua variabel yang sama.

### 4.1 Produk identik nol

Misalkan $P$ identik nol atau $Q$ identik nol. Produk di kiri selalu nol. Agar persamaan benar, produk di kanan juga harus selalu nol.

Apakah $U(x)V(y)=0$ untuk setiap pasangan menjamin salah satu fungsi identik nol? Ya. Jika $U$ tidak identik nol, pilih $a$ dengan $U(a)\ne0$. Maka $U(a)V(y)=0$ untuk setiap $y$, sehingga $V(y)=0$ untuk setiap $y$.

Jadi dalam kasus nol, kondisi tepatnya:

- salah satu dari $P,Q$ identik nol;
- dan salah satu dari $U,V$ identik nol.

Tidak perlu semua empat fungsi menjadi nol. Misalnya $P\equiv0$, $Q(y)=y^2$, $U(x)=x+1$, $V\equiv0$ memenuhi persamaan.

### 4.2 Produk tidak identik nol

Anggap kedua $P$ dan $Q$ tidak identik nol. Pilih $a,b$ sehingga $P(a)Q(b)\ne0$. Dari persamaan awal, $U(a)V(b)\ne0$ juga.

Tahan $y=b$ tetap. Bagi persamaan dengan $V(b)\ne0$:

```math
U(x)=\frac{Q(b)}{V(b)}P(x).
```

Definisikan $\lambda=Q(b)/V(b)$. Bilangan $\lambda$ tidak nol dan tidak bergantung pada $x$ atau $y$.

Sekarang tahan $x=a$ tetap. Kita mendapat:

```math
\begin{aligned}
P(a)Q(y)&=\lambda P(a)V(y),\\
V(y)&=\frac{1}{\lambda}Q(y).
\end{aligned}
```

Pembagian pertama sah karena $P(a)\ne0$, dan pembagian kedua sah karena $\lambda\ne0$.

Kita sampai pada kondisi:

```math
U=\lambda P,\qquad V=\lambda^{-1}Q,\qquad \lambda\ne0.
```

Ini juga cukup, karena $\lambda$ dan $\lambda^{-1}$ saling meniadakan ketika produk dibentuk. Kedua kasus, nol dan bukan nol, mencakup seluruh kemungkinan.

Contoh: $P(x)=x+4$, $Q(y)=y^2+2$, $U(x)=-3(x+4)$, $V(y)=-(y^2+2)/3$. Produk sama untuk semua $x,y$, walaupun faktor pertama dapat bernilai nol pada $x=-4$. Kita tidak pernah membagi dengan faktor yang mungkin nol pada masukan sembarang; kita memilih satu masukan yang diketahui tidak nol.

### 4.3 Tidak semua fungsi dapat dipisahkan secara aditif

Dapatkah kita memperoleh perkalian dua masukan dari penjumlahan dua fungsi satu variabel?

```math
P(x)+Q(y)=xy.
```

Andaikan hubungan ini benar untuk semua real. Masukkan $x=0$: $P(0)+Q(y)=0$. Maka $Q$ adalah konstan.

Selanjutnya, masukkan $y=0$: $P(x)+Q(0)=0$. Maka $P$ juga konstan. Jumlahnya harus selalu nol. Tetapi pada $(x,y)=(2,3)$, ruas kanan bernilai $6$. Kontradiksi.

Metode lain yang berguna: bentuk selisih silang dengan dua pilihan setiap variabel. Untuk fungsi yang dapat dipisah sebagai $A(x)+B(y)$, selisih berikut selalu nol:

```math
H(a,c)-H(a,d)-H(b,c)+H(b,d)=0.
```

Untuk $H(x,y)=xy$, selisih itu adalah $(a-b)(c-d)$. Kita dapat memilihnya tidak nol. Dengan demikian, ketidakmungkinan tidak bergantung pada satu kebetulan numerik.

### 4.4 Tidak semua fungsi dapat dipisahkan secara multiplikatif

Andaikan $P(x)Q(y)=x+y$ untuk semua real. Dengan $(x,y)=(0,0)$ didapat $P(0)Q(0)=0$.

Jika $P(0)=0$, pilih $(0,2)$. Ruas kiri nol, ruas kanan dua, mustahil.

Jika $Q(0)=0$, pilih $(3,0)$. Ruas kiri nol, ruas kanan tiga, juga mustahil.

Oleh karena hasil kali real nol harus mempunyai faktor nol, kasus-kasus itu meliputi semuanya. Tidak ada solusi.

Uji silang perkalian yang sejalan dengan bagian sebelumnya adalah:

```math
H(a,c)H(b,d)=H(a,d)H(b,c).
```

Ini wajib untuk bentuk $P(x)Q(y)$. Untuk $H(x,y)=x+y$, ambil $a=c=0$, $b=2$, $d=3$. Hasil kali kiri nol, hasil kali kanan enam.

### 4.5 Hubungan jumlah dan hasil kali

Sekarang selidiki $P(x+y)=Q(xy)$, dengan $P,Q:\mathbb R\to\mathbb R$ dan identitas berlaku pada semua pasangan real.

Memilih $y=0$ memberi:

```math
P(x)=Q(0)\qquad\text{untuk setiap }x.
```

Jadi $P$ konstan, misalkan nilainya $c$. Memilih $y=1$ memberi:

```math
Q(x)=P(x+1)=c\qquad\text{untuk setiap }x.
```

Maka kedua fungsi harus identik konstan dengan nilai yang sama. Sebaliknya, setiap pasangan fungsi konstan dengan nilai sama memenuhi hubungan itu.

Mengapa syarat domain penting? Apabila identitas hanya berlaku pada bilangan real positif, kita tidak boleh memilih $y=0$. Argumen di atas hanya membuktikan klasifikasi pada domain penuh yang dinyatakan. Pada domain lain, syarat harus diperiksa kembali.

## 5. Batas perbedaan nilai dan fungsi konstan

**Kredit sumber:** R4, Bab 3, soal 20, hlm. 52 (PDF 71).

Untuk mempelajari bentuk lain dari informasi mengenai fungsi, pertimbangkan fungsi $F:\mathbb R\to\mathbb R$ yang memenuhi batas:

```math
\lvert F(y)-F(x)\rvert\le \lvert y-x\rvert.
```

Ruas kiri mengukur jarak antara dua hasil, sedangkan ruas kanan mengukur jarak antara dua masukan. Fungsi tidak boleh memperbesar jarak.

Ini contoh syarat **Lipschitz** dengan konstanta $1$. Lipschitz merupakan eponim (nama yang digunakan sebagai istilah), merujuk Rudolf Lipschitz. Secara umum konstanta Lipschitz dapat berupa $L\ge0$, dengan batas $L\lvert y-x\rvert$. Sumber matematika syarat tersebut ialah R4; nama dipakai sebagai terminologi umum, tanpa klaim tanggal asal.

### 5.1 Batas linear tidak memaksa fungsi konstan

Ambil $F(t)=t/3+2$. Untuk setiap $x,y$:

```math
\begin{aligned}
\lvert F(y)-F(x)\rvert
 &=\left\lvert\frac{y-x}{3}\right\rvert\\
 &=\frac13\lvert y-x\rvert\\
 &\le\lvert y-x\rvert.
\end{aligned}
```

Fungsi bukan konstan, karena $F(0)=2$ dan $F(3)=3$. Fungsi $F(t)=\lvert t\rvert$ juga memenuhi batas dari ketaksamaan segitiga terbalik, yang telah kita pelajari pada Basic Math.

Noncontoh: $F(t)=2t$ gagal untuk sembarang masukan berbeda, sebab perbedaan hasil adalah dua kali jarak masukan.

### 5.2 Dari batas satu arah menjadi batas mutlak

Sekarang asumsikan:

```math
F(y)-F(x)\le (y-x)^2
```

untuk semua $x,y\in\mathbb R$. Ini memang belum menyebut nilai mutlak. Karena asumsi berlaku untuk semua pasangan, tukar peran $x$ dan $y$:

```math
F(x)-F(y)\le (x-y)^2=(y-x)^2.
```

Mengalikan dengan $-1$ dan membalik arah tanda memberi:

```math
-(y-x)^2\le F(y)-F(x).
```

Kedua batas menghasilkan:

```math
\lvert F(y)-F(x)\rvert\le (y-x)^2.
```

Langkah menukar variabel sah karena kuantor menyebut semua pasangan, bukan hanya pasangan terurut $x<y$.

### 5.3 Membagi interval menjadi potongan sama panjang

Ambil $x<y$. Jika memakai syarat hanya sekali, kita memperoleh batas $(y-x)^2$. Namun kita dapat menggunakan syarat secara berulang pada potongan kecil.

Pilih bilangan asli positif $n$. Definisikan titik:

```math
t_j=x+\frac{j(y-x)}{n},\qquad j=0,1,\ldots,n.
```

Titik pertama $t_0=x$, titik terakhir $t_n=y$. Panjang setiap potongan adalah $(y-x)/n$.

Misalnya, pada interval dari $-1$ ke $5$ dengan $n=3$, titik-titiknya adalah $-1,1,3,5$. Setiap potongan panjangnya dua.

Jumlah selisih berurutan menyingkat nilai di tengah:

```math
\sum_{j=1}^{n}\bigl(F(t_j)-F(t_{j-1})\bigr)=F(y)-F(x).
```

Ini disebut jumlah **teleskopik**. Gambaran teleskop membantu mengingat bahwa bagian tengah saling hilang, tetapi yang membuat identitas benar adalah aturan penjumlahan dan pembatalan suku berlawanan.

Dengan ketaksamaan segitiga dan batas asumsi:

```math
\begin{aligned}
\lvert F(y)-F(x)\rvert
 &\le \sum_{j=1}^{n}\lvert F(t_j)-F(t_{j-1})\rvert\\
 &\le \sum_{j=1}^{n}\left(\frac{y-x}{n}\right)^2\\
 &=\frac{(y-x)^2}{n}.
\end{aligned}
```

Batas ini berlaku bagi setiap $n$ positif. Kita tidak sedang mengatakan bahwa panjang interval berubah; panjang total selalu $y-x$. Hanya jumlah potongan yang berubah.

Misalkan $D=\lvert F(y)-F(x)\rvert>0$. Berdasarkan sifat Archimedes, pilih bilangan asli $n>(y-x)^2/D$. Maka $(y-x)^2/n<D$, bertentangan dengan batas $D\le (y-x)^2/n$.

Jadi $D=0$, yakni $F(y)=F(x)$. Jika $x=y$ kesamaan otomatis; jika $x>y$ tukar urutan. Semua pasangan telah tercakup, sehingga $F$ konstan. Sebaliknya fungsi konstan memenuhi batas karena perbedaan nilai selalu nol.

Pembuktian ini tidak memerlukan turunan maupun kontinuitas. Kita telah memperoleh konsekuensi pasti melalui pembagian interval dan aritmetika, bahkan sebelum mengembangkan kalkulus.

### 5.4 Pendalaman: konstanta pengali dan pangkat

Bukti tetap bekerja jika batasnya $\lvert F(y)-F(x)\rvert\le C\lvert y-x\rvert^2$ untuk suatu konstanta hingga $C\ge0$. Batas hasil potongan menjadi $C\lvert y-x\rvert^2/n$.

Lebih umum lagi, apabila pangkat real tetap $p>1$ dan sifatnya:

```math
\lvert F(y)-F(x)\rvert\le C\lvert y-x\rvert^p,
```

maka setelah pembagian menjadi $n$ potongan, batasnya adalah:

```math
\frac{C\lvert y-x\rvert^p}{n^{p-1}}.
```

Karena $p-1>0$, penyebut dapat dibuat sebesar yang dibutuhkan. Akibatnya fungsi konstan. Jika belum menguasai pangkat real dan pertumbuhannya, gunakan bukti pangkat dua sebagai hasil utama yang telah lengkap dengan aritmetika dasar.

Batas berlaku pada interval, atau seluruh real, karena semua titik perantara berada dalam domain. Pada domain terputus kita tidak dapat memaksakan kesimpulan yang sama. Sebagai contoh, pada domain $\{0,2\}$, fungsi $F(0)=0$, $F(2)=1$ memenuhi batas kuadrat untuk semua pasangan dalam domain tetapi tidak konstan.

## 6. Latihan bertahap

Kerjakan latihan sebelum membuka solusi. Untuk klasifikasi, buktikan kebutuhan **dan** kecukupan. Semua fungsi bernilai dan berdomain real penuh kecuali dinyatakan lain.

### Tingkat A — memahami suatu aturan

1. Uji apakah $F(t)=7t$ aditif.
2. Uji apakah $F(t)=t+4$ aditif. Pilih masukan yang mempermudah.
3. Apakah $F(t)=-2t$ multiplikatif?
4. Buktikan bahwa fungsi aditif yang memenuhi $F(1)=5$ mempunyai $F(-3)=-15$.
5. Jika $F$ aditif dan $F(6)=15$, cari $F(1)$ dan $F(2/3)$.
6. Jika $F$ aditif dan $F(-2/5)=6$, cari $F(1)$.
7. Berikan contoh fungsi ganjil yang gagal aditif.
8. Jika $F$ aditif, sederhanakan $F(a+b-a+2b)$ dalam nilai $F(b)$.

### Tingkat B — pembuktian struktur

9. Buktikan bahwa untuk fungsi aditif, $F(x-2y)=F(x)-2F(y)$.
10. Jika $F$ aditif, buktikan $F(3x/7)=3F(x)/7$.
11. Misalkan $F$ aditif dengan $F(3/4)=0$. Buktikan fungsi itu nol di semua rasional. Apakah ini sendiri membuktikan nol di semua real?
12. Untuk fungsi multiplikatif real yang bukan identik nol, buktikan $F(1)=1$ tanpa asumsi aditif.
13. Buktikan bahwa fungsi multiplikatif yang bukan identik nol tidak dapat memiliki nilai nol pada masukan real tidak nol.
14. Buktikan bahwa fungsi aditif dan multiplikatif yang memenuhi $F(2)\ne0$ pasti naik tegas.
15. Misalkan $F$ naik tegas dan $F(r)=2r$ untuk semua rasional $r$. Buktikan $F(x)=2x$ untuk semua real $x$.
16. Berikan contoh fungsi multiplikatif dan tidak aditif, serta bukti singkat kedua sifatnya.

### Tingkat C — pemisahan variabel

17. Tentukan $k$ agar $(x-2)(y+5)=3(x-2)k(y+5)$ untuk semua $x,y$.
18. Misalkan $A(x)=x^2+1$, $B(y)=y-7$, $U(x)=5A(x)$. Tentukan semua $V$ agar $AB=UV$ secara titik demi titik pada pasangan $x,y$.
19. Tentukan syarat pada $U,V$ jika $0\cdot (y+2)=U(x)V(y)$ untuk semua pasangan.
20. Buktikan tidak ada $A,B$ dengan $A(x)+B(y)=x(y+1)$ untuk semua real.
21. Uji apakah $H(x,y)=2x+3y+1$ dapat dipisah secara aditif. Jika dapat, berikan satu dekomposisi.
22. Buktikan tidak ada $A,B$ dengan $A(x)B(y)=2x+y$ untuk semua real.
23. Uji apakah $H(x,y)=(2x-1)(y^2+4)$ dapat dipisah secara multiplikatif. Buat dua dekomposisi berbeda.
24. Misalkan $A(x+2y)=B(xy)$ untuk semua real. Klasifikasikan semua pasangan $A,B$.
25. Uji selisih silang aditif $H(x,y)=x^2+y^3+xy$ menggunakan $a=1,b=2,c=3,d=5$.

### Tingkat D — estimasi

26. Buktikan $F(t)=-t/2+7$ memenuhi batas Lipschitz dengan konstanta $1$.
27. Tunjukkan bahwa $F(t)=t/4$ tidak memenuhi batas kuadrat dengan memilih dua masukan yang jaraknya kurang dari $1/4$.
28. Dari syarat $F(y)-F(x)\le 3(y-x)^2$ untuk semua real, turunkan batas mutlaknya.
29. Bagi interval $[2,8]$ menjadi enam bagian sama panjang. Jika $F$ memenuhi batas kuadrat, hitung batas atas $|F(8)-F(2)|$ dari pembagian tersebut.
30. Untuk fungsi yang memenuhi batas kuadrat pada seluruh $[2,8]$, temukan banyaknya potongan sama panjang yang menjamin $|F(8)-F(2)|<1/100$. Jelaskan mengapa semua titik potongan sah.
31. Buktikan bahwa setiap fungsi pada interval real yang memenuhi $\lvert F(y)-F(x)\rvert\le 2\lvert y-x\rvert^3$ adalah konstan.
32. Untuk domain $\{-3,1\}$, tentukan semua kemungkinan $F(1)$ jika $F(-3)=2$ dan batas kuadrat harus berlaku pada seluruh pasangan dalam domain.

## 7. Pembahasan latihan

### A

1. $7(s+t)=7s+7t$ dengan distributivitas.
2. Fungsi aditif wajib memenuhi $F(0)=0$, tetapi fungsi yang diberikan memiliki $F(0)=4$. Jadi tidak aditif.
3. Tidak. Pada pasangan $(1,1)$, ruas kiri $-2$, kanan $4$.
4. $F(-3)=-3F(1)=-15$, karena sifat kelipatan bulat dan tanda negatif telah terbukti.
5. $6F(1)=15$, sehingga $F(1)=5/2$. Maka $F(2/3)=(2/3)(5/2)=5/3$.
6. $(-2/5)F(1)=6$. Kalikan dengan $-5/2$: $F(1)=-15$.
7. $F(t)=t^3$ ganjil. Pada $(2,3)$ ruas kiri $125$ tetapi jumlah hasil masing-masing $35$.
8. Masukan menyederhana menjadi $3b$, sehingga hasil $3F(b)$.

### B

9. Aditivitas memberi $F(x-2y)=F(x)+F(-2y)$. Gunakan sifat negatif dan kelipatan: $F(-2y)=-2F(y)$.
10. Penjumlahan tujuh buah $x/7$ memberi $7F(x/7)=F(x)$. Kemudian $F(3x/7)=3F(x/7)=3F(x)/7$.
11. Dari $(3/4)F(1)=0$, diperoleh $F(1)=0$. Jadi $F(r)=0$ bagi semua rasional $r$. Kesimpulan pada seluruh real membutuhkan informasi lebih lanjut; pembuktian ini tidak memberikannya.
12. Multiplikativitas memberi $F(1)^2=F(1)$. Jika nilai nol, setiap $F(x)=F(x)F(1)=0$, bertentangan dengan asumsi bukan identik nol. Maka nilainya satu.
13. Untuk $x\ne0$, berlaku $F(x)F(1/x)=F(1)=1$. Kedua faktor tidak mungkin nol.
14. Dari $F(2)\ne0$ fungsi bukan identik nol. Jawaban 12–13 memberi $F(u)\ne0$ untuk $u\ne0$. Jika $t>0$, tulis $t=u^2$; maka $F(t)=F(u)^2>0$. Untuk $y>x$, selisih $F(y)-F(x)=F(y-x)>0$.
15. Andaikan $F(x)>2x$. Pilih rasional $r$ antara $x$ dan $F(x)/2$. Karena fungsi naik tegas, $F(x)<F(r)=2r<F(x)$, kontradiksi. Jika $F(x)<2x$, pilih rasional antara $F(x)/2$ dan $x$. Diperoleh $F(x)>F(r)=2r>F(x)$. Jadi $F(x)=2x$.
16. $F(t)=t^2$ multiplikatif karena $(xy)^2=x^2y^2$. Namun $F(1+3)=16$ tidak sama dengan $F(1)+F(3)=10$.

### C

17. Pilih $x=3,y=0$: $5=15k$, sehingga $k=1/3$. Substitusi memeriksa bahwa nilai ini cukup.
18. Pilih $x=0$, maka $A(0)=1$ dan $U(0)=5$. Karena persamaan berlaku untuk semua $y$, $V(y)=(y-7)/5$. Memasukkan kembali membuktikan kecukupan.
19. Tepat satu atau kedua fungsi boleh identik nol; sekurang-kurangnya satu wajib identik nol. Jika $U(a)\ne0$ pada suatu titik, maka $V(y)=0$ untuk semua $y$. Sebaliknya kasus salah satu identik nol selalu memenuhi hubungan.
20. Pilih $x=0$, sehingga $B(y)=-A(0)$ konstan. Pilih $x=1$, sehingga $A(1)+B(y)=y+1$, yang tidak mungkin konstan dalam $y$.
21. Ya, ambil $A(x)=2x+1$ dan $B(y)=3y$. Jumlahnya identik dengan $H$. Konstanta juga dapat dipindahkan dari satu fungsi ke yang lain.
22. Pasangan $(0,0)$ memaksa $A(0)B(0)=0$. Jika $A(0)=0$, pasangan $(0,1)$ gagal. Jika $B(0)=0$, pasangan $(1,0)$ gagal. Karena dua kasus mencakup semua, tidak ada solusi.
23. Ya. Salah satunya $A(x)=2x-1$ dan $B(y)=y^2+4$. Yang lain $U(x)=4(2x-1)$ dan $V(y)=(y^2+4)/4$. Pembatalan faktor konstan memberi kembali $H$.
24. Pilih $y=0$, sehingga $A(x)=B(0)=c$ untuk seluruh real. Pilih $y=1$, sehingga $B(x)=A(x+2)=c$. Kedua fungsi konstan dengan nilai sama, dan setiap pasangan demikian memenuhi identitas.
25. Suku $x^2$ dan $y^3$ hilang pada selisih silang. Sisa dari $xy$ adalah $(1-2)(3-5)=2\ne0$. Bentuk ini tidak dapat dipisah aditif.

### D

26. Selisih hasil bernilai mutlak $\lvert y-x\rvert/2\le\lvert y-x\rvert$. Tanpa mengetahui tanda $y-x$, nilai mutlak menjaga argumen tetap sah.
27. Pilih $x=0,y=1/8$. Jarak hasil $1/32$ sementara kuadrat jarak masukan $1/64$. Batas gagal.
28. Menukar kedua variabel menghasilkan $F(x)-F(y)\le3(y-x)^2$. Gabungkan dua arah menjadi $\lvert F(y)-F(x)\rvert\le3(y-x)^2$.
29. Potongan berpanjang satu, dengan titik $2,3,4,5,6,7,8$. Jumlah enam batas kuadrat adalah $6$. Ini hanya batas dari enam potongan, bukan nilai selisih yang pasti.
30. Untuk $n$ potongan, batasnya $36/n$. Supaya $36/n<1/100$, ambil $n=3601$. Titik $2+6j/n$ berada di $[2,8]$ karena $0\le j\le n$.
31. Untuk dua titik berbeda dalam interval, bagi jaraknya $d$ menjadi $n$ potongan. Ketaksamaan segitiga memberi $\lvert F(y)-F(x)\rvert\le n\cdot2(d/n)^3=2d^3/n^2$. Jika selisih positif $D$, pilih $n>\max\{1,2d^3/D\}$. Maka $2d^3/n^2<D$, kontradiksi. Karena setiap pasangan mempunyai selisih nol, fungsi konstan.
32. Jarak kedua titik adalah empat. Maka $\lvert F(1)-2\rvert\le16$, atau $-14\le F(1)\le18$. Semua nilai pada interval tersebut cukup karena pasangan berbeda hanya dua urutan, sedangkan pasangan titik yang sama memiliki selisih nol.

## 8. Evaluasi mandiri PC 1.1 E

Jangan memakai pembahasan sebelumnya sebagai template tanpa memeriksa hipotesis. Tulis penalaran utuh, terutama alasan suatu pembagian diperbolehkan.

1. Klasifikasikan fungsi aditif pada domain $\mathbb Q$ yang memenuhi $F(5/8)=15/4$.
2. Untuk fungsi aditif real, buktikan $F(-4x/9)=-(4/9)F(x)$.
3. Misalkan $F$ aditif dan multiplikatif real serta $F(9)=0$. Klasifikasikan $F$.
4. Fungsi $F$ naik tegas dan $F(r)=-r$ untuk semua rasional. Tunjukkan bahwa hipotesis ini tidak dapat terpenuhi.
5. Klasifikasikan $U,V$ yang memenuhi $(x^2+4)(y^2-1)=U(x)V(y)$ untuk seluruh $x,y$.
6. Tentukan apakah $H(x,y)=x+y+xy$ dapat dipisah aditif. Gunakan uji silang atau masukan khusus.
7. Buktikan bahwa $A(3x+y)=B(2xy)$ untuk semua real hanya dapat terjadi pada pasangan fungsi konstan dengan nilai sama.
8. Berikan fungsi nonkonstan yang memenuhi batas $\lvert F(y)-F(x)\rvert\le4\lvert y-x\rvert$. Buktikan contoh itu.
9. Jika $F(y)-F(x)\le (y-x)^2/5$ untuk semua $x,y$ dalam interval $[-2,4]$, buktikan $F$ konstan di interval itu.
10. Apakah argumen nomor 9 berlaku pada domain $\{-2,4\}$? Berikan contoh atau buktikan kesimpulan.

## 9. Kunci evaluasi dan gerbang penguasaan

1. Rumus aditif pada rasional memberi $F(5/8)=(5/8)F(1)$. Jadi $F(1)=6$. Satu-satunya fungsi pada $\mathbb Q$ adalah $F(r)=6r$. Substitusi membuktikan sifat aditif.
2. Sembilan buah $x/9$ dijumlahkan memberi $9F(x/9)=F(x)$. Kemudian empat kelipatan dan sifat tanda negatif memberi hasil $-4F(x/9)=-4F(x)/9$.
3. Aditivitas memberi $9F(1)=F(9)=0$, jadi $F(1)=0$. Multiplikativitas memberi $F(t)=F(t)F(1)=0$. Fungsi nol memenuhi semua syarat.
4. Ambil rasional $0<1$. Naik tegas menuntut $F(0)<F(1)$, sedangkan dari hipotesis $0<-1$, salah. Jadi tidak ada fungsi demikian.
5. Produk kiri tidak identik nol; misalnya pada $(0,0)$ nilainya $-4$. Klasifikasi bagian 4.2 memberi tepat semua pasangan $U(x)=\lambda(x^2+4)$, $V(y)=(y^2-1)/\lambda$, $\lambda\ne0$. Pembatalan faktor membuktikan kecukupan.
6. Selisih silang pada $a=c=0,b=2,d=3$ bernilai $6\ne0$. Setiap jumlah terpisah harus menghasilkan nol, sehingga bentuk tidak dapat dipisah aditif.
7. $y=0$ memberi $A(3x)=B(0)$ untuk semua $x$. Karena $3x$ mengambil semua real, $A$ konstan bernilai $c$. Pilih $y=1$, sehingga $B(2x)=A(3x+1)=c$. Karena $2x$ mengambil semua real, $B$ konstan dengan nilai yang sama. Kecukupan langsung dari keduanya.
8. Contoh $F(t)=3t-1$, sebab $\lvert F(y)-F(x)\rvert=3\lvert y-x\rvert\le4\lvert y-x\rvert$. Fungsi tidak konstan.
9. Menukar $x,y$ terlebih dahulu menghasilkan batas mutlak dengan faktor $1/5$. Bagi interval di antara dua titik $x,y$ menjadi $n$ potongan yang semuanya berada dalam domain. Ketaksamaan segitiga memberi batas $(y-x)^2/(5n)$. Bila selisih mutlak $D>0$, pilih $n>(y-x)^2/(5D)$ sehingga batas lebih kecil daripada $D$. Kontradiksi, maka $F$ konstan.
10. Tidak, domain itu tidak mengandung titik di antaranya. Misalnya $F(-2)=0,F(4)=1$ memenuhi syarat, karena untuk pasangan berbeda nilai selisih satu arah adalah $1$ atau $-1$, keduanya tidak melebihi $36/5$. Fungsi tidak konstan.

Kriteria lulus:

- Dapat membedakan bukti rumus di rasional dengan klasifikasi fungsi pada seluruh real.
- Dapat menerangkan mengapa bukti kepositifan membutuhkan akar real dan nilai tidak nol, serta mengapa bukti identitas menggunakan kepadatan rasional.
- Dapat menangani produk identik nol tanpa pembagian ilegal.
- Dapat menunjukkan ketidakmungkinan suatu pemisahan dengan memilih masukan strategis.
- Dapat membentuk batas mutlak dari batas satu arah, memotong interval, lalu menggunakan sifat Archimedes untuk menyimpulkan bahwa selisih benar-benar nol.

Jika salah satu alasan tersebut belum dapat kamu jelaskan tanpa melihat kunci, ulangi bagian terkait sebelum melanjutkan.

## 10. Atribusi dan batas cakupan

- **R4**, Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008, ISBN 978-0-914098-91-1. Bab 3, soal 16–20, hlm. cetak 51–52 (PDF 70–71) dibaca langsung. Bagian 2–3 mengajarkan isi soal 16–17, bagian 4 mengajarkan isi soal 18–19, bagian 5 mengajarkan isi soal 20, termasuk semua kasus batas. Penjelasan serta latihan dan nilai numeriknya dikembangkan secara orisinal.
- **R1**, Serge Lang, *Basic Mathematics* (1971): prasyarat aritmetika real, rasional, akar, sifat urutan, induksi dan ketaksamaan segitiga dipakai dari Basic Math yang telah diaudit; tidak diklaim ada locator R1 baru pada bab ini.
- Kredit bahasa istilah mengacu pada register H4/H6/H8/H10/H11. Istilah yang hanya diberi makna teknis tidak diklaim mempunyai sejarah lengkap terverifikasi di sini.

Pembahasan tentang fungsi aditif tidak kontinu dan klasifikasi pada domain terbatas selain yang disebut di atas bukan hasil yang telah dibuktikan. Kedua hal tersebut tidak diperlukan untuk menjawab keluarga persoalan sumber ini.
