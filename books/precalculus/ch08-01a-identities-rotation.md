# Bab PC 8.1 A — Identitas, hasil kali titik, dan rotasi

Dalam trigonometri, banyak rumus yang tampak berbeda ternyata menyatakan hubungan yang sama. Sebagai contoh, koordinat titik pada lingkaran satuan dapat digunakan untuk menghitung panjang, sudut, luas, dan rotasi.

Bab ini menghubungkan kembali trigonometri dengan vektor dan geometri. Kita akan mempelajari cara membuktikan identitas secara sah, kemudian menurunkan rumus penjumlahan sinus dan kosinus dari geometri. Sesudah itu, formula tersebut akan menjadi dasar untuk menuliskan rotasi sebagai perkalian matriks.

## 1. Identitas berbeda dari persamaan

**Kredit sumber:** R1, Serge Lang, *Basic Mathematics* (1971), §§11.2–11.5 hlm. cetak 252–277 (PDF 268–293). Identitas dan pemeriksaan domain juga berlandaskan aljabar dan fungsi pada Basic Math.

Sebuah **persamaan** menyatakan bahwa dua ekspresi dihubungkan dengan tanda sama dengan. Kadang-kadang persamaan hanya dipenuhi oleh sebagian masukan. Tugas kita lalu mencari masukan yang memenuhi persamaan tersebut.

Contoh:

```math
\sin x=1.
```

Ini benar pada $x=\pi/2$, dan pada masukan yang arah akhirnya sama, tetapi tidak benar pada $x=0$.

Sebuah **identitas** adalah persamaan yang berlaku untuk setiap masukan yang memenuhi domain yang telah ditentukan. Kata *identity* berkaitan dengan Latin *idem*, sama. Istilah ini tidak berarti kita boleh menyamakan semua ekspresi yang kebetulan memiliki hasil sama pada satu masukan.

Contoh identitas:

```math
\sin^2x+\cos^2x=1.
```

Hubungan ini benar bagi semua real $x$, sebab pasangan $(\cos x,\sin x)$ selalu berada pada lingkaran satuan.

### 1.1 Membuktikan dan menyangkal

Untuk membuktikan suatu identitas pada domain $D$, kita harus memperlihatkan bahwa kedua ruas benar-benar sama untuk setiap anggota $D$. Kita dapat menggunakan definisi, identitas yang telah diketahui, dan aljabar yang sah pada domain tersebut.

Untuk menyangkal identitas, cukup memilih satu masukan yang berada di domain dan menunjukkan hasil kedua ruas berbeda.

Misalnya, klaim:

```math
(\sin x+\cos x)^2=1
```

bukan identitas. Pada $x=\pi/4$, kedua sinus dan kosinus bernilai $\sqrt2/2$. Ruas kiri menjadi $(\sqrt2)^2=2$, bukan satu.

Mengapa klaim itu tampak masuk akal? Karena seseorang mungkin melupakan suku silang ketika menguadratkan jumlah.

```math
(\sin x+\cos x)^2
=\sin^2x+2\sin x\cos x+\cos^2x.
```

Dua suku kuadrat memang berjumlah satu. Namun suku tengah belum tentu nol.

### 1.2 Tidak cukup menguji banyak angka

Periksa klaim $\sin^2x=\sin x$. Ia benar pada $x=0$ dan $x=\pi/2$. Mungkin tabel yang hanya memuat dua masukan itu membuat klaim terlihat sebagai identitas.

Tetapi pada $x=\pi/6$, ruas kiri $1/4$ sedangkan ruas kanan $1/2$. Klaim salah.

Pengujian numerik berguna untuk membantah identitas atau mendeteksi kesalahan perhitungan. Pembuktian identitas tidak dapat digantikan dengan sejumlah contoh berhingga, kecuali ada teorema khusus yang menjamin kecukupan pengujian pada kelas fungsi yang sedang dibahas.

### 1.3 Memilih bentuk pembuktian

Ada beberapa metode yang sering digunakan.

1. Ubah ruas kiri secara aljabar sampai tepat menjadi ruas kanan.
2. Ubah kedua ruas secara terpisah sampai keduanya menjadi ekspresi yang sama.
3. Kembali ke definisi geometris atau definisi fungsi, lalu tunjukkan kesamaan yang diinginkan.
4. Jika hendak menyangkal kesamaan universal, beri satu contoh penyangkal yang sah.

Saat mengubah satu ruas, jangan menggunakan identitas yang sedang dibuktikan seolah-olah sudah diketahui. Jangan membagi dengan faktor yang mungkin nol tanpa mempersempit domain atau menangani kasus nol. Jangan menguadratkan persamaan lalu menganggap proses itu selalu dapat dibalik tanpa memeriksa tanda.

## 2. Identitas dasar dengan domain yang eksplisit

Pada PC07 kita telah memperoleh hubungan dasar dari koordinat lingkaran satuan. Sekarang kita memeriksa apa yang terjadi ketika pembagian dimasukkan ke dalam identitas.

### 2.1 Sinus, kosinus, dan tangen

Identitas Pythagoras:

```math
\sin^2x+\cos^2x=1
```

berlaku pada seluruh real.

Tangen didefinisikan oleh:

```math
\tan x=\frac{\sin x}{\cos x},
\qquad \cos x\ne0.
```

Domain tangen adalah seluruh real kecuali $x=\pi/2+k\pi$ untuk bilangan bulat $k$.

Jika kita mengalikan definisi tangen dengan kosinus, kita memperoleh $\tan x\cos x=\sin x$, tetapi hanya pada domain tangen. Bentuk kanan terdefinisi pada semua real; bentuk kiri tidak. Kesamaan itu tidak dapat dipakai untuk menyatakan nilai tangen ketika kosinus nol.

### 2.2 Fungsi resiprokal dan irisan domain

Fungsi resiprokal (*reciprocal*) menggunakan kebalikan perkalian suatu nilai. Ini bukan fungsi invers dalam arti membalik masukan dan hasil; perbedaannya sudah kita kenal di PC07.05.

Gunakan definisi:

```math
\sec x=\frac1{\cos x},\qquad \cos x\ne0,
```

```math
\csc x=\frac1{\sin x},\qquad \sin x\ne0,
```

```math
\cot x=\frac{\cos x}{\sin x},\qquad \sin x\ne0.
```

Notasi $\csc$ setara dengan $\operatorname{cosec}$ yang dipakai pada sejumlah buku, termasuk sumber R1.

Domain sekan sama dengan domain tangen. Domain kosekan dan kotangen adalah semua real kecuali $x=k\pi$.

Perhatikan identitas berikut:

```math
\frac1{\tan x}=\cot x.
```

Agar ruas kiri terdefinisi, tangen harus terdefinisi dan tidak nol; akibatnya kita memerlukan $\cos x\ne0$ dan $\sin x\ne0$.

Sementara itu, ruas kanan dengan definisi $\cos x/\sin x$ sah ketika $\sin x\ne0$, termasuk di $x=\pi/2$, tempat kotangen bernilai nol.

Jadi kedua ekspresi sama pada irisan domainnya, tetapi ekspresi $1/\tan x$ tidak mencakup seluruh domain alami kotangen. R1 §11.4 hlm. 270 memperkenalkan kotangen melalui kebalikan tangen; kita membedakan domain sempit rumus kebalikan itu dari perluasan standar $\cos x/\sin x$.

### 2.3 Dua identitas Pythagoras turunan

Pada domain $\cos x\ne0$, bagi identitas dasar dengan $\cos^2x$:

```math
\frac{\sin^2x}{\cos^2x}+1=\frac1{\cos^2x}.
```

Maka:

```math
\boxed{1+\tan^2x=\sec^2x,\qquad\cos x\ne0.}
```

Pada domain $\sin x\ne0$, gunakan pembagian dengan $\sin^2x$:

```math
1+\frac{\cos^2x}{\sin^2x}=\frac1{\sin^2x}.
```

Maka:

```math
\boxed{1+\cot^2x=\csc^2x,\qquad\sin x\ne0.}
```

Alasan syarat domain bukan karena kita menambahkan aturan khusus setelah pembuktian. Syarat muncul saat memilih operasi pembagian, dan perlu dipertahankan dalam hasil akhir.

### 2.4 Contoh penyederhanaan yang sah

Pertimbangkan:

```math
E(x)=\frac{\sec^2x-1}{\tan x}.
```

Domain alami memerlukan $\cos x\ne0$ (agar sekan dan tangen terdefinisi) dan $\tan x\ne0$ (agar penyebut bukan nol), yang juga memerlukan $\sin x\ne0$.

Pada domain tersebut, gunakan identitas sekan:

```math
E(x)=\frac{\tan^2x}{\tan x}=\tan x.
```

Rumus sederhana tangen mempunyai domain alami lebih luas daripada ekspresi awal. Pada $x=0$, tangen nol, tetapi ekspresi awal tidak terdefinisi karena penyebutnya nol.

Maka tulis hasil yang benar sebagai $E(x)=\tan x$ dengan syarat $\sin x\ne0$ dan $\cos x\ne0$.

### 2.5 Contoh membutuhkan syarat tanda

Dari identitas dasar, $\sin^2x=1-\cos^2x$. Apakah kemudian selalu berlaku:

```math
\sin x=\sqrt{1-\cos^2x}\ ?
```

Tidak pada seluruh real. Akar kuadrat real utama selalu tidak negatif, sedangkan sinus dapat negatif.

Hubungan yang berlaku umum ialah:

```math
\sqrt{1-\cos^2x}=|\sin x|.
```

Jika $\sin x\ge0$, kita boleh menghilangkan tanda mutlak. Jika $\sin x<0$, hasil akar adalah $-\sin x$.

Contoh penyangkal rumus tanpa nilai mutlak adalah $x=3\pi/2$. Sinus $-1$, sedangkan akar kuadrat dari $1-0$ adalah satu.

### 2.6 Paritas dan perubahan fase khusus

Dari pencerminan terhadap sumbu mendatar, kita sudah mengetahui:

```math
\cos(-x)=\cos x,\qquad
\sin(-x)=-\sin x.
```

Dengan membagi kedua hubungan pada domain masing-masing, kita memperoleh:

```math
\begin{aligned}
\tan(-x)&=-\tan x,&\quad\cos x&\ne0,\\
\cot(-x)&=-\cot x,&\quad\sin x&\ne0.
\end{aligned}
```

Sekan genap dan kosekan ganjil dengan alasan serupa. Domain masing-masing simetris terhadap nol, sehingga definisi genap atau ganjil berlaku dengan tepat.

Rotasi seperempat putaran mengubah $(a,b)$ menjadi $(-b,a)$. Maka:

```math
\sin(x+\pi/2)=\cos x,\qquad
\cos(x+\pi/2)=-\sin x.
```

Rotasi balik mengubah $(a,b)$ menjadi $(b,-a)$:

```math
\sin(x-\pi/2)=-\cos x,\qquad
\cos(x-\pi/2)=\sin x.
```

Rotasi setengah putaran mengubah kedua koordinat menjadi negatif, sehingga $\sin(x+\pi)=-\sin x$ dan $\cos(x+\pi)=-\cos x$.

Hubungan fase khusus ini telah dibuktikan menggunakan rotasi sederhana. Kita akan memakainya untuk memperoleh rumus penjumlahan umum, bukan mengasumsikan rumus umum terlebih dahulu.

## 3. Vektor, hasil kali titik, dan sudut

**Kredit sumber:** R4, Michael Spivak, *Calculus*, edisi keempat (2008), Bab 4 Appendix 1, hlm. cetak 75–79 (PDF 94–98); R8, Serge Lang dan Gene Murrow, *Geometry: A High School Course*, edisi kedua (1988), Bab 10 (vektor dan hasil kali skalar) serta Bab 11–12 (transformasi dan isometri), sebelumnya diaudit pada Basic Math.

Kita telah mengenal vektor sebagai perpindahan berarah yang mempunyai koordinat. Sekarang kita menggunakan dua operasi yang menghasilkan bilangan dari dua vektor: hasil kali titik dan determinan berarah.

Untuk membuktikan rumus penjumlahan tanpa penalaran melingkar, kita pertama-tama memakai definisi koordinat dan fakta geometris bahwa rotasi menjaga jarak. Pada tahap ini kita **belum** memakai matriks rotasi umum.

### 3.1 Penjumlahan dan perkalian skalar

Untuk dua vektor $u=(u_1,u_2)$ dan $v=(v_1,v_2)$:

```math
u+v=(u_1+v_1,u_2+v_2).
```

Definisi cocok dengan penjumlahan perpindahan: ikuti perpindahan pertama, kemudian perpindahan kedua. Hasil akhirnya juga dapat digambar sebagai diagonal jajaran genjang yang dibentuk dua vektor dari pangkal sama.

Perkalian skalar $ku=(ku_1,ku_2)$ memperbesar atau memperkecil panjang vektor dengan faktor $|k|$. Jika $k>0$, arah tetap; jika $k<0$, arah terbalik; jika $k=0$, hasil vektor nol.

Kata *vektor* berkaitan dengan Latin *vector*, pembawa. *Skalar* di sini adalah bilangan yang mengalikan komponen vektor. Definisi operasinya berlaku juga pada arah vertikal, sehingga tidak perlu membagi dengan perubahan koordinat mendatar seperti pada rumus gradien.

### 3.2 Hasil kali titik dan panjang

Hasil kali titik (*dot product*), disebut juga hasil kali skalar, didefinisikan:

```math
u\cdot v=u_1v_1+u_2v_2.
```

Hasilnya bilangan real, bukan vektor.

Contoh:

```math
(3,-2)\cdot(4,5)=12-10=2.
```

Karena $u\cdot u=u_1^2+u_2^2$, panjang vektor adalah:

```math
\|u\|=\sqrt{u\cdot u}.
```

Dari aturan aljabar, hasil kali titik komutatif, distributif terhadap penjumlahan vektor, dan dapat mengeluarkan faktor skalar. Semua itu mengikuti operasi pada komponen, bukan aturan yang perlu dihafal terpisah.

### 3.3 Menemukan hasil kali titik dari jarak

Dari definisi dan pengembangan kuadrat:

```math
\begin{aligned}
\|u-v\|^2
&=(u_1-v_1)^2+(u_2-v_2)^2\\
&=\|u\|^2+\|v\|^2-2(u\cdot v).
\end{aligned}
```

Susun kembali:

```math
u\cdot v=
\frac{\|u\|^2+\|v\|^2-\|u-v\|^2}{2}.
```

Rumus ini hanya membutuhkan panjang kedua vektor dan jarak antara ujungnya.

Kita tahu dari geometri isometri bahwa rotasi $R$ terhadap asal mempertahankan panjang dan jarak ujung dua vektor. Oleh sebab itu:

```math
(Ru)\cdot(Rv)=u\cdot v.
```

Ini pembuktian invariansi hasil kali titik bagi rotasi **sebelum** mengetahui rumus matriks rotasi. Kita menggunakan sifat geometris sebuah isometri dan identitas jarak yang didapat langsung dari koordinat.

Ada bentuk lain yang berguna:

```math
u\cdot v=\frac{\|u+v\|^2-\|u-v\|^2}{4}.
```

Kedua identitas dapat diperiksa dengan mengembangkan kuadrat komponen.

### 3.4 Hubungan hasil kali titik dengan sudut

Misalkan $u,v$ bukan vektor nol. Kita bisa memutar bersama-sama kedua vektor sehingga $u$ berada pada sumbu $x$ positif. Rotasi ini menjaga sudut relatif dan panjang keduanya.

Jika sudut **berarah** dari $u$ menuju $v$ adalah $\theta$, setelah rotasi bersama, koordinat kedua vektor adalah:

```math
u'=(\|u\|,0),\quad
v'=(\|v\|\cos\theta,\|v\|\sin\theta).
```

Hitung hasil kali titik pada posisi baru:

```math
u\cdot v=u'\cdot v'=\|u\|\|v\|\cos\theta.
```

Jadi hubungan geometrisnya:

```math
\boxed{u\cdot v=\|u\|\|v\|\cos\theta.}
```

Jika sudut yang dimaksud hanya besar sudut biasa antara dua vektor, gunakan sudut $\theta$ di interval $[0,\pi]$. Karena kosinus genap, penggantian arah sudut bertanda tidak mengubah hasil kali titik.

Jika salah satu vektor nol, hasil kali titik nol, tetapi sudut berarahnya tidak terdefinisi. Jangan memakai pembagian dengan kedua panjang ketika salah satunya nol.

### 3.5 Ketegaklurusan dan tanda

Untuk dua vektor bukan nol:

- Jika hasil kali titik positif, sudut biasa berada pada $[0,\pi/2)$.
- Jika nol, keduanya tegak lurus.
- Jika negatif, sudut biasa berada pada $(\pi/2,\pi]$.

Contoh: $u=(2,1)$ dan $v=(-1,2)$ mempunyai hasil kali titik $-2+2=0$; keduanya tegak lurus.

Untuk vektor tetap bukan nol $u=(a,b)$, semua vektor $v$ yang memenuhi $u\cdot v=0$ adalah kelipatan dari $(-b,a)$. Ini dapat dilihat dengan menyelesaikan $av_1+bv_2=0$ dengan membagi oleh salah satu koefisien yang tidak nol. Jika $a=0$, maka $b\ne0$ dan syaratnya $v_2=0$, yang juga merupakan kelipatan dari $(-b,0)$. Jika $u=0$, tiap vektor memiliki hasil kali titik nol dengannya, tetapi tidak berarti tiap arah tegak lurus terhadap arah vektor nol yang tidak mempunyai sudut.

## 4. Menurunkan rumus penjumlahan sudut

**Kredit sumber:** R1 §11.5 hlm. 272–273 (PDF 288–289), yang menurunkan rumus kosinus dari kesamaan jarak pada dua orientasi koordinat, kemudian sinus melalui perubahan fase. R4 Appendix 1 hlm. 77–79 memberi pendekatan vektor dan rotasi.

### 4.1 Rumus kosinus penjumlahan dari dua titik lingkaran

Untuk setiap real $\alpha,\beta$, buat vektor satuan:

```math
u=(\cos(-\alpha),\sin(-\alpha)),
\qquad v=(\cos\beta,\sin\beta).
```

Sudut berarah dari $u$ ke $v$ adalah $\beta-(-\alpha)=\alpha+\beta$, sampai kelipatan satu putaran. Karena kedua panjang satu, hubungan hasil kali titik dari bagian sebelumnya memberi:

```math
u\cdot v=\cos(\alpha+\beta).
```

Tetapi kita juga dapat menghitung hasil kali titik langsung dari koordinat. Dari sifat genap dan ganjil, $\cos(-\alpha)=\cos\alpha$ dan $\sin(-\alpha)=-\sin\alpha$. Maka:

```math
u\cdot v=\cos\alpha\cos\beta-\sin\alpha\sin\beta.
```

Sama-sama menghitung bilangan yang sama memberi:

```math
\boxed{\cos(\alpha+\beta)
=\cos\alpha\cos\beta-\sin\alpha\sin\beta.}
```

Tidak ada pembagian dalam bukti ini, sehingga berlaku untuk semua pasangan sudut real. Kita juga tidak menggunakan matriks rotasi umum atau rumus penjumlahan sinus terlebih dahulu.

Perhatikan hubungan metode ini dengan sumber Lang. Jika kita mengembangkan jarak $\|u-v\|^2$, hasilnya dua dikurangi dua kali hasil kali titik di atas. Memutar kedua titik bersama-sama agar vektor pertama berimpit dengan sumbu mendatar memberi jarak yang sama, tetapi hasilnya $2-2\cos(\alpha+\beta)$. Kedua cara memang menggunakan ide geometris yang sama.

### 4.2 Rumus sinus penjumlahan dari perubahan fase

Kita sudah mengetahui dari rotasi seperempat putaran bahwa:

```math
\sin x=\cos(x-\pi/2).
```

Terapkan pada $x=\alpha+\beta$:

```math
\begin{aligned}
\sin(\alpha+\beta)
&=\cos(\alpha+(\beta-\pi/2))\\
&=\cos\alpha\cos(\beta-\pi/2)
-\sin\alpha\sin(\beta-\pi/2).
\end{aligned}
```

Gunakan dua identitas fase khusus yang berasal dari rotasi seperempat putaran:

```math
\cos(\beta-\pi/2)=\sin\beta,\qquad
\sin(\beta-\pi/2)=-\cos\beta.
```

Hasilnya:

```math
\boxed{\sin(\alpha+\beta)
=\sin\alpha\cos\beta+\cos\alpha\sin\beta.}
```

Kedua rumus sekarang telah dibuktikan menggunakan pengetahuan awal yang berbeda dari hasil yang ingin diturunkan. Urutannya penting:

1. Definisikan hasil kali titik dari koordinat.
2. Buktikan invariansinya menggunakan fakta isometri dan jarak.
3. Gunakan sudut relatif dua vektor untuk memperoleh formula kosinus.
4. Gunakan rotasi seperempat putaran untuk memperoleh formula sinus.
5. Barulah turunkan matriks rotasi umum.

Urutan lain juga dimungkinkan, misalnya dari aksi geometris rotasi pada basis, tetapi langkah independennya harus diperjelas agar tidak memakai hasil yang belum dibuktikan sebagai alasan untuk hasil itu sendiri.

### 4.3 Contoh pemakaian formula dasar

Tentukan $\sin(5\pi/6)$ dengan menulis $5\pi/6=\pi/2+\pi/3$.

```math
\begin{aligned}
\sin(5\pi/6)
&=\sin(\pi/2)\cos(\pi/3)
+\cos(\pi/2)\sin(\pi/3)\\
&=1(1/2)+0(\sqrt3/2)\\
&=1/2.
\end{aligned}
```

Nilai ini sesuai dengan tabel lingkaran satuan, tetapi tabel itu bukan alasan umum bagi berlakunya rumus penjumlahan.

Sebagai pengembangan, kita dapat memperoleh nilai sudut di luar tabel dasar. Misalkan $A=\pi/6$ dan $B=\pi/4$, sehingga $A+B=5\pi/12$.

```math
\begin{aligned}
\cos(5\pi/12)
&=\frac{\sqrt3}{2}\frac{\sqrt2}{2}
-\frac12\frac{\sqrt2}{2}\\
&=\frac{\sqrt6-\sqrt2}{4}.
\end{aligned}
```

Nilai tersebut positif, sesuai posisi sudut di kuadran I.

Rumus selisih, sudut ganda, setengah sudut, dan transformasi produk akan dipelajari secara terpisah di PC08.03–04. Kita telah mempunyai dua formula dasar yang diperlukan, tetapi belum menyatakan seluruh turunannya telah dibahas.

## 5. Rotasi sebagai matriks

**Kredit sumber:** R1 §11.6 hlm. 277–280 (PDF 293–296); R4 Appendix 1 hlm. 77–79; R8 Bab 11–12 untuk rotasi dan isometri bidang.

Kita sekarang dapat memperoleh koordinat hasil rotasi umum tanpa menerka bentuk persamaan.

### 5.1 Derivasi dari koordinat polar

Misalkan $P=(x,y)$ dan $P\ne O$, dengan koordinat polar $(r,\theta)$ sehingga:

```math
x=r\cos\theta,\qquad y=r\sin\theta.
```

Putar $P$ terhadap asal sebesar sudut berarah $\varphi$. Jaraknya tetap $r$ dan arah barunya $\theta+\varphi$. Jadi:

```math
x'=r\cos(\theta+\varphi),\quad
y'=r\sin(\theta+\varphi).
```

Gunakan kedua rumus penjumlahan yang telah dibuktikan:

```math
\begin{aligned}
x'&=r\cos\theta\cos\varphi-r\sin\theta\sin\varphi\\
&=x\cos\varphi-y\sin\varphi,\\
y'&=r\sin\theta\cos\varphi+r\cos\theta\sin\varphi\\
&=x\sin\varphi+y\cos\varphi.
\end{aligned}
```

Untuk titik asal, hasil rotasi tetap asal; rumus koordinat juga memberi nol pada kedua ruas. Kita tidak perlu menentukan sudut polar bagi titik asal.

### 5.2 Matriks rotasi

Tulis vektor sebagai kolom. Matriks adalah susunan bilangan berbentuk baris dan kolom yang dapat merepresentasikan tindakan linear pada vektor. Kata *matrix* berkaitan dengan Latin *matrix*, sumber atau cetakan; aturan perkalian matriks memiliki definisi matematis tersendiri.

Matriks rotasi untuk sudut $\varphi$ ialah:

```math
\boxed{
R_\varphi=
\begin{pmatrix}
\cos\varphi&-\sin\varphi\\
\sin\varphi&\cos\varphi
\end{pmatrix}.
}
```

Tindakannya:

```math
\begin{pmatrix}x'\\y'\end{pmatrix}
=R_\varphi\begin{pmatrix}x\\y\end{pmatrix}.
```

Kolom pertama adalah gambar vektor basis $(1,0)$, yaitu $(\cos\varphi,\sin\varphi)$. Kolom kedua adalah gambar $(0,1)$, yaitu $(-\sin\varphi,\cos\varphi)$.

Vektor kedua adalah hasil rotasi seperempat putaran dari yang pertama, sehingga kedua kolom satuan dan saling tegak lurus. Tanda minus pada posisi kanan atas diperlukan karena mengarahkan gambar sumbu vertikal ke arah yang benar.

### 5.3 Aksi basis dan linearitas

Sebuah vektor $(x,y)$ dapat ditulis $x(1,0)+y(0,1)$. Persamaan matriks menunjukkan:

```math
R_\varphi(x,y)
=x(\cos\varphi,\sin\varphi)+y(-\sin\varphi,\cos\varphi).
```

Dengan demikian gambar vektor merupakan kombinasi linear dari gambar basis.

Dari aljabar matriks, berlaku $R_\varphi(u+v)=R_\varphi u+R_\varphi v$ dan $R_\varphi(ku)=kR_\varphi u$. Secara geometris, ini juga dapat dijelaskan tanpa rumus penjumlahan: rotasi memetakan jajaran genjang ke jajaran genjang, dan menjaga perpanjangan vektor sepanjang garis beserta panjang serta arah relatifnya.

Ini merupakan pendekatan lain di R4 Appendix 1. Kita memperoleh rumus matriks melalui polar terlebih dahulu, kemudian memeriksa hasil itu dengan aksi basis. Kedua penjelasan konsisten.

### 5.4 Contoh rotasi

Rotasi $\pi/2$ memiliki matriks:

```math
R_{\pi/2}=
\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

Maka $R_{\pi/2}(x,y)=(-y,x)$, sesuai rotasi seperempat putaran yang kita gunakan sejak awal.

Untuk rotasi $-\pi/3$:

```math
R_{-\pi/3}=
\begin{pmatrix}
1/2&\sqrt3/2\\
-\sqrt3/2&1/2
\end{pmatrix}.
```

Jika $P=(2,0)$, hasil rotasi adalah $(1,-\sqrt3)$. Panjang awal dua, panjang hasil $\sqrt{1+3}=2$. Arah baru di kuadran IV, sesuai rotasi negatif.

Jika $P=(1,\sqrt3)$ lalu diputar sebesar $\pi/6$, koordinat hasil:

```math
\begin{aligned}
x'&=\sqrt3/2-\sqrt3/2=0,\\
y'&=1/2+3/2=2.
\end{aligned}
```

Titik mula-mula memiliki sudut $\pi/3$ dan jarak dua. Setelah tambahan $\pi/6$, sudut menjadi $\pi/2$, cocok dengan hasil $(0,2)$.

### 5.5 Matriks mempertahankan panjang dan orientasi

Untuk ringkas, tulis $c=\cos\varphi$, $s=\sin\varphi$. Matriks memberi koordinat $(cx-sy,sx+cy)$. Hitung panjang kuadratnya:

```math
\begin{aligned}
(cx-sy)^2+(sx+cy)^2
&=(c^2+s^2)(x^2+y^2)\\
&=x^2+y^2.
\end{aligned}
```

Suku silang saling menghapus, dan $c^2+s^2=1$. Jadi panjang vektor dipertahankan. Karena tindakan matriks linear, jarak dua titik juga tetap:

```math
\|R_\varphi u-R_\varphi v\|
=\|R_\varphi(u-v)\|=\|u-v\|.
```

Matriks disebut ortogonal jika transposenya dikalikan dengan matriks semula menghasilkan matriks identitas. Kata *ortogonal* berkaitan dengan akar Yunani untuk sudut siku-siku. Di sini transpose berarti menukar baris dan kolom.

```math
R_\varphi^{\mathsf T}R_\varphi
=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I.
```

Identitas ini mengikuti dari kedua kolom yang ortonormal, yaitu sama-sama panjang satu dan saling tegak lurus. Sifat itu juga langsung menunjukkan inversnya adalah transpose.

Determinan rotasi:

```math
\det R_\varphi=c^2+s^2=1.
```

Pencerminan juga dapat mempertahankan panjang, tetapi dapat mempunyai determinan $-1$ dan membalik orientasi. Sebagai contoh, pencerminan terhadap sumbu mendatar memiliki matriks $\operatorname{diag}(1,-1)$ dan determinan negatif. Jadi mempertahankan panjang saja belum membedakan rotasi dari pencerminan.

Dalam bagian berikut, kita akan menghubungkan tanda determinan dengan luas berarah, sehingga makna mempertahankan orientasi dapat dibuktikan secara aljabar.

### 5.6 Komposisi dan invers rotasi

Jika titik diputar lebih dahulu sebesar $\beta$ dan kemudian sebesar $\alpha$, hasil arahnya bertambah $\beta+\alpha$. Jarak dari asal tetap sama. Jadi rotasi geometrisnya sama dengan rotasi sebesar $\alpha+\beta$.

Dalam notasi matriks:

```math
\boxed{R_\alpha R_\beta=R_{\alpha+\beta}.}
```

Perhatikan urutan perkalian: matriks yang di kanan bekerja terlebih dahulu pada vektor kolom.

Kita juga dapat memeriksanya melalui perkalian matriks, misalnya entri kiri atas hasil adalah $\cos\alpha\cos\beta-\sin\alpha\sin\beta$, yang tepat $\cos(\alpha+\beta)$ menurut formula di bagian 4.

Untuk membatalkan rotasi $\varphi$, putar balik sebesar $-\varphi$. Maka:

```math
R_{-\varphi}R_\varphi=R_0=I.
```

Jadi $R_\varphi^{-1}=R_{-\varphi}=R_\varphi^{\mathsf T}$.

Rotasi bidang terhadap pusat yang sama saling komutatif karena $\alpha+\beta=\beta+\alpha$. Jangan menggeneralisasi sifat ini ke semua matriks atau ke rotasi terhadap pusat yang berbeda.

### 5.7 Rotasi terhadap pusat selain asal

Jika pusatnya $C$ bukan asal, kurangkan $C$ dari titik $P$ untuk mendapatkan posisi relatif terhadap pusat. Putar vektor relatifnya, lalu tambahkan kembali pusat tersebut.

```math
\boxed{P'=C+R_\varphi(P-C).}
```

Contoh: putar titik $(5,2)$ sebesar $\pi/2$ berlawanan arah jarum jam terhadap pusat $(3,1)$.

Vektor relatif mula-mula $(2,1)$. Hasil seperempat putaran $(-1,2)$. Tambahkan pusat, sehingga $P'=(2,3)$.

Pusat sendiri tetap, jarak ke pusat tetap, dan tindakan tersebut mempertahankan jarak dua titik karena selisih hasilnya adalah $R_\varphi(P-Q)$. Tetapi tindakan pada titik absolut bukan lagi sekadar perkalian dengan satu matriks dua kali dua, karena ada translasi yang harus diperhitungkan.

## 6. Determinan dua vektor dan luas berarah

**Kredit sumber:** R4 Appendix 1, soal 4–7 hlm. 79 (PDF 98), dan R8 Bab 10 mengenai operasi vektor serta luas/proyeksi geometris yang menjadi prasyarat.

Hasil kali titik memberi informasi kosinus sudut. Untuk memperoleh sinus sudut dengan memperhitungkan arah, gunakan determinan dari dua vektor.

### 6.1 Definisi dan sifat dasar

Untuk $u=(u_1,u_2)$ dan $v=(v_1,v_2)$, definisikan:

```math
\det(u,v)=
\begin{vmatrix}
u_1&v_1\\
u_2&v_2
\end{vmatrix}
=u_1v_2-u_2v_1.
```

Di sini kedua vektor menjadi kolom sesuai urutan. Istilah *determinant* berhubungan dengan kata *determine*, menetapkan; secara teknis objeknya adalah bilangan tertentu yang dihitung dari matriks.

Perhatikan perbedaan dengan hasil kali titik. Hasil kali titik simetris terhadap pertukaran vektor, tetapi determinan berubah tanda:

```math
\det(v,u)=-\det(u,v).
```

Determinannya juga distributif terhadap penjumlahan dalam setiap argumen, dan faktor skalar dapat dikeluarkan dari salah satu argumen. Ini dapat diperiksa langsung dari definisi komponen.

### 6.2 Determinan tidak berubah oleh rotasi

Gunakan rumus matriks rotasi yang sekarang sudah sah. Jika $c=\cos\varphi$, $s=\sin\varphi$, untuk $u'=(cu_1-su_2,su_1+cu_2)$ dan $v'$ serupa, maka:

```math
\begin{aligned}
\det(u',v')
&=(c^2+s^2)(u_1v_2-u_2v_1)\\
&=\det(u,v).
\end{aligned}
```

Persamaan pertama diperoleh dengan mengembangkan kedua hasil kali komponen dan membatalkan suku-suku silang yang sama. Persamaan kedua menggunakan identitas Pythagoras sinus dan kosinus.

Sifat tersebut juga merupakan konsekuensi dari $\det R_\varphi=1$. Namun perhitungan komponen di atas menunjukkan alasannya tanpa meminta teori determinan matriks yang lebih umum.

### 6.3 Luas jajaran genjang dan tanda orientasi

Jika $u\ne0$, putar kedua vektor bersama-sama sehingga $u$ menjadi $(r,0)$ dengan $r=\|u\|>0$ dan $v$ menjadi $(p,q)$.

Determinan dalam orientasi itu adalah:

```math
\det(u',v')=rq.
```

Luas jajaran genjang yang dibentuk kedua vektor menggunakan alas $r$ dan tinggi $|q|$, yaitu $r|q|$.

Karena rotasi menjaga luas geometris dan determinan juga tetap, kita memperoleh:

```math
\boxed{\text{luas jajaran genjang}=
|\det(u,v)|.}
```

Jika salah satu vektor nol, kedua nilai sama-sama nol karena bangun menjadi degenerat. Jika keduanya sejajar, tinggi nol dan determinan nol.

Besar nilai determinan memberikan luas tanpa tanda. Tanda memberi orientasi yang hilang ketika kita mengambil nilai mutlak. Bila pada posisi yang telah diputar $q>0$, vektor kedua berada di sisi atas vektor pertama, sehingga arah putaran terkecil dari vektor pertama ke kedua berlawanan arah jarum jam. Determinan positif. Bila $q<0$, arah putaran terkecil searah jarum jam dan determinan negatif.

Istilah **luas berarah** menyimpan tanda orientasi tersebut. Kita harus membedakan sudut berarah modulo $2\pi$ dari putaran total yang mungkin lebih dari satu. Misalnya sudut $3\pi/2$ adalah putaran positif tiga perempat putaran tetapi sinusnya negatif; orientasi pasangan vektor sama dengan sudut $-\pi/2$, yakni putaran terkecil yang searah jarum jam. Tanda determinan tidak mengenali berapa kali vektor telah berputar.

Untuk luas segitiga yang dibentuk dua vektor dari pangkal sama, gunakan separuh nilai mutlak determinannya:

```math
A_{\triangle}=\frac12|\det(u,v)|.
```

### 6.4 Hubungan determinan dengan sinus sudut berarah

Untuk dua vektor bukan nol, setelah rotasi bersama yang menempatkan $u$ di sumbu mendatar positif, koordinatnya adalah:

```math
u'=(\|u\|,0),\qquad
v'=(\|v\|\cos\theta,\|v\|\sin\theta),
```

dengan $\theta$ sudut berarah dari $u$ ke $v$.

Dari definisi determinan dan invariansinya:

```math
\boxed{\det(u,v)=\|u\|\|v\|\sin\theta.}
```

Bandingkan dengan hasil kali titik:

```math
u\cdot v=\|u\|\|v\|\cos\theta.
```

Hasil kali titik memberi informasi kosinus, sementara determinan memberi informasi sinus bertanda. Jika kedua panjang diketahui, keduanya bersama-sama dapat menentukan arah sudut modulo $2\pi$ melalui koordinat pada lingkaran satuan.

Perhatikan urutan kedua vektor. Pertukaran $u,v$ mengubah arah sudut dari $\theta$ menjadi $-\theta$, sehingga sinus bertanda berubah, tetapi kosinus tetap.

### 6.5 Contoh numerik dan verifikasi orientasi

Ambil $u=(3,1)$ dan $v=(2,4)$. Hasil kali titik:

```math
u\cdot v=3(2)+1(4)=10.
```

Determinan:

```math
\det(u,v)=3(4)-1(2)=10.
```

Panjang kedua vektor adalah $\sqrt{10}$ dan $\sqrt{20}$, sehingga:

```math
\cos\theta=\frac{10}{\sqrt{200}}=\frac1{\sqrt2},
\qquad
\sin\theta=\frac1{\sqrt2}.
```

Sudut berarah dari $u$ ke $v$ adalah $\pi/4$ modulo satu putaran. Determinan positif menyatakan orientasi positif menurut konvensi bidang standar. Luas jajaran genjang adalah sepuluh satuan persegi dan luas segitiganya lima satuan persegi.

Tukar urutan kedua vektor. Hasil kali titik tetap sepuluh; determinan menjadi negatif sepuluh. Kini sudut berarah dapat diwakili $-\pi/4$, dengan luas tak bertanda tetap sama.

### 6.6 Rumus penjumlahan melalui determinan sebagai pemeriksaan

Setelah membuktikan matriks dan invariansi determinan, kita dapat meninjau kembali dua vektor satuan dari bagian 4:

```math
u=(\cos\alpha,-\sin\alpha),\qquad
v=(\cos\beta,\sin\beta).
```

Sudut berarah dari $u$ ke $v$ adalah $\alpha+\beta$ modulo satu putaran. Hubungan determinan dengan sinus memberi $\det(u,v)=\sin(\alpha+\beta)$.

Dari koordinat:

```math
\det(u,v)=\cos\alpha\sin\beta+\sin\alpha\cos\beta.
```

Ini menghasilkan formula penjumlahan sinus yang sama.

Pemeriksaan ini memperlihatkan bagaimana dot product dan determinan saling melengkapi. Jangan menjadikannya bagian pembuktian awal tanpa memperhatikan bahwa invariansi determinan dalam susunan bab ini telah menggunakan matriks rotasi yang diperoleh setelah rumus penjumlahan. Di sini pemakaiannya sah sebagai konsekuensi dan konfirmasi struktur yang telah dibangun.

## 7. Latihan bertahap

Tulis domain sebelum membagi atau membatalkan faktor trigonometri. Untuk vektor, perhatikan urutan dan orientasi.

### A — identitas dan domain

1. Apakah $\cos^2x=1-\sin^2x$ identitas untuk seluruh real? Buktikan.
2. Beri satu contoh penyangkal bahwa $\sin(x+\pi)=\sin x$ untuk semua real.
3. Tentukan domain alami $\sec x$, $\csc x$, dan $\cot x$.
4. Tentukan domain alami $1/\tan x$ dan jelaskan perbedaannya dari domain kotangen.
5. Sederhanakan $(1-\cos^2x)/\sin x$ sambil mempertahankan domain.
6. Sederhanakan $(\csc^2x-1)/\cot x$ sambil mempertahankan domain.
7. Apakah $\sqrt{\sin^2x}=\sin x$ di semua real? Beri bentuk umum yang benar.
8. Buktikan $\csc(-x)=-\csc x$ pada domain yang sah.
9. Buktikan $\sec(-x)=\sec x$ pada domain yang sah.
10. Jika $\sin x=-3/5$ dan $\cos x<0$, tentukan kosinus, tangen, dan sekan.

### B — hasil kali titik dan sudut

11. Hitung $(4,-3)\cdot(2,5)$.
12. Hitung panjang $u=(-6,8)$ dari definisi hasil kali titik.
13. Untuk $u=(2,-3)$, berikan satu vektor bukan nol yang tegak lurus terhadapnya dan deskripsikan seluruh vektor demikian.
14. Untuk $u=(3,4)$ dan $v=(-4,3)$, tentukan besar sudut biasa antara keduanya.
15. Untuk $u=(1,0)$ dan $v=(-1,\sqrt3)$, tentukan kosinus sudut dan sudut biasa di $[0,\pi]$.
16. Untuk $u=(2,1)$ dan $v=(1,3)$, verifikasi rumus hasil kali titik dari jarak $\|u-v\|^2$.
17. Jelaskan mengapa hasil kali titik tetap setelah rotasi bersama tanpa memakai rumus matriks rotasi umum.
18. Jika dua vektor bukan nol sama arah dan panjangnya tiga serta tujuh, tentukan hasil kali titik. Ulangi jika arahnya berlawanan.

### C — rumus penjumlahan

19. Gunakan rumus penjumlahan untuk menghitung $\sin(\pi/3+\pi/4)$ secara eksak.
20. Hitung $\cos(\pi/3+\pi/4)$ secara eksak. Periksa tandanya dengan kuadran.
21. Gunakan kedua rumus penjumlahan untuk menghitung sinus dan kosinus $3\pi/2=\pi+\pi/2$.
22. Jika $\cos\alpha=3/5,\sin\alpha=4/5,\cos\beta=5/13,\sin\beta=-12/13$, hitung $\cos(\alpha+\beta)$ dan $\sin(\alpha+\beta)$.
23. Jika $\sin x=4/5$ dan $\cos x=3/5$, tentukan $\sin(x+\pi/2)$ dan $\cos(x+\pi/2)$ menggunakan formula geometris fase.
24. Buktikan formula kosinus penjumlahan dengan memakai dua vektor satuan $u=P_{-\alpha}$ dan $v=P_\beta$ serta hasil kali titik.
25. Jelaskan mengapa rumus sinus penjumlahan dapat diturunkan dari rumus kosinus yang telah dibuktikan, tanpa memakai rumus sinus penjumlahan sebagai premis.

### D — rotasi dan orientasi

26. Tuliskan matriks rotasi sudut $\pi$ dan terapkan pada titik $(4,-7)$.
27. Tuliskan matriks rotasi sudut $\pi/6$ dan putar titik $(2,0)$.
28. Putar titik $(0,2)$ sebesar $-\pi/2$ terhadap asal.
29. Putar titik $(1,1)$ sebesar $\pi/4$ terhadap asal.
30. Putar titik $(-3,1)$ sebesar $3\pi/2$ terhadap asal.
31. Putar titik $(6,1)$ sebesar $\pi/2$ terhadap pusat $(4,2)$.
32. Tuliskan matriks invers bagi rotasi $2\pi/3$.
33. Tentukan matriks hasil komposisi rotasi $\pi/6$ kemudian $\pi/3$. Jelaskan urutannya jika vektor ditulis sebagai kolom.
34. Buktikan rotasi $R_\varphi$ mempertahankan panjang dengan mengembangkan kedua kuadrat komponen hasil.
35. Buktikan determinan matriks rotasi adalah satu. Bandingkan dengan pencerminan terhadap sumbu vertikal.
36. Tentukan determinan dua vektor $u=(2,5)$, $v=(4,1)$, luas jajaran genjang dan luas segitiga beralas kedua vektor itu.
37. Untuk $u=(3,0)$, $v=(0,-2)$, tentukan dot product, determinan, dan sudut berarah terkecil dari $u$ menuju $v$.
38. Untuk $u=(1,2)$ dan $v=(-2,1)$, tentukan hasil kali titik dan determinan. Apakah sudut berarah terkecil positif atau negatif?
39. Buktikan invarian determinan ketika kedua vektor diputar seperempat putaran.
40. Matriks dilatasi seragam dengan faktor tiga adalah $3I$. Berikan hasil aksi pada $(2,-1)$, determinan, dan jelaskan mengapa ia bukan rotasi meskipun mempertahankan arah setiap vektor bukan nol.

## 8. Pembahasan latihan

### A

1. Ya. Persamaan lingkaran satuan memberi $\sin^2x+\cos^2x=1$ di semua real; kurangi kedua ruas dengan $\sin^2x$.
2. Ambil $x=\pi/2$. Ruas kiri $\sin(3\pi/2)=-1$, ruas kanan $\sin(\pi/2)=1$.
3. Sekan: semua real kecuali $\pi/2+k\pi$. Kosekan dan kotangen: semua real kecuali $k\pi$, dengan $k$ bilangan bulat.
4. Tangen harus terdefinisi dan tidak nol, sehingga $\cos x\ne0$ dan $\sin x\ne0$. Kotangen dalam bentuk $\cos x/\sin x$ hanya memerlukan $\sin x\ne0$.
5. Pembilang $1-\cos^2x=\sin^2x$. Maka hasil $\sin x$ pada domain awal $\sin x\ne0$.
6. Pembilang $\csc^2x-1=\cot^2x$ ketika $\sin x\ne0$. Untuk membagi dengan kotangen kita juga memerlukan $\cot x\ne0$, yakni $\cos x\ne0$. Hasil $\cot x$ dengan kedua syarat itu.
7. Tidak. Bentuk umum adalah $\sqrt{\sin^2x}=|\sin x|$. Pada $x=3\pi/2$, akar bernilai satu sementara sinus negatif satu.
8. Jika $\sin x\ne0$, maka $\sin(-x)=-\sin x$ juga tidak nol. Jadi $\csc(-x)=1/(-\sin x)=-\csc x$.
9. Jika $\cos x\ne0$, maka $\cos(-x)=\cos x$ tidak nol. Jadi $\sec(-x)=1/\cos x=\sec x$.
10. $\cos^2x=1-9/25=16/25$. Karena kosinus negatif, $\cos x=-4/5$. Tangen $(-3/5)/(-4/5)=3/4$, sekan $-5/4$.

### B

11. $4(2)+(-3)(5)=-7$.
12. $u\cdot u=36+64=100$, sehingga $\|u\|=10$.
13. Gunakan $(3,2)$, karena $2(3)-3(2)=0$. Semua vektor kelipatan $(3,2)$ memenuhi syarat, termasuk vektor nol. Sebaliknya $2v_1-3v_2=0$ memaksa pasangan itu berada pada garis yang sama.
14. Hasil kali titik $3(-4)+4(3)=0$. Karena dua vektor bukan nol, sudut biasa $\pi/2$.
15. Hasil kali titik $-1$. Panjang $u$ satu dan $v$ dua, sehingga kosinus sudut $-1/2$. Sudut di $[0,\pi]$ adalah $2\pi/3$.
16. Hasil kali titik langsung $2(1)+1(3)=5$. Panjang kuadrat masing-masing lima dan sepuluh; $u-v=(1,-2)$ mempunyai panjang kuadrat lima. Rumus jarak memberi $(5+10-5)/2=5$.
17. Rotasi secara geometri menjaga panjang kedua vektor dan jarak antarkedua ujungnya. Karena hasil kali titik sama dengan setengah jumlah kuadrat panjang dikurangi kuadrat jarak antarujung, nilainya tidak berubah.
18. Sama arah memberi kosinus satu, sehingga hasil $3\cdot7=21$. Berlawanan arah memberi kosinus negatif satu, sehingga hasil $-21$.

### C

19. $\sin(\pi/3)\cos(\pi/4)+\cos(\pi/3)\sin(\pi/4)=(\sqrt6+\sqrt2)/4$.
20. $\cos(\pi/3)\cos(\pi/4)-\sin(\pi/3)\sin(\pi/4)=(\sqrt2-\sqrt6)/4$. Jumlah sudut $7\pi/12$ berada di kuadran II, sehingga tanda negatif konsisten.
21. $\sin(\pi+\pi/2)=0\cdot0+(-1)\cdot1=-1$. Kosinusnya $(-1)\cdot0-0\cdot1=0$.
22. Kosinus jumlah $(3/5)(5/13)-(4/5)(-12/13)=63/65$. Sinus jumlah $(4/5)(5/13)+(3/5)(-12/13)=-16/65$. Pemeriksaan panjang kuadrat: $(63^2+16^2)/65^2=1$.
23. Setelah rotasi seperempat, sinus menjadi kosinus lama $3/5$, sedangkan kosinus menjadi negatif sinus lama $-4/5$.
24. Karena kedua vektor satuan, hasil kali titiknya kosinus sudut relatif $\alpha+\beta$. Dari koordinat dan paritas, hasilnya $\cos\alpha\cos\beta-\sin\alpha\sin\beta$. Samakan kedua ekspresi; tidak memerlukan pembagian atau matriks rotasi umum.
25. Gunakan identitas seperempat putaran yang telah diketahui secara geometris, $\sin z=\cos(z-\pi/2)$. Terapkan formula kosinus pada $\alpha+(\beta-\pi/2)$ dan ubah kosinus serta sinus dari $\beta-\pi/2$ menjadi sinus dan negatif kosinus $\beta$. Proses itu menghasilkan formula sinus tanpa mengasumsikannya terlebih dahulu.

### D

26. $R_\pi=-I$. Hasil titik $(-4,7)$.
27. Matriks $\begin{pmatrix}\sqrt3/2&-1/2\\1/2&\sqrt3/2\end{pmatrix}$. Untuk titik $(2,0)$ hasilnya $(\sqrt3,1)$.
28. Rotasi $-\pi/2$ mengubah $(x,y)$ menjadi $(y,-x)$. Hasil $(2,0)$.
29. Matriks $R_{\pi/4}$ mempunyai kosinus dan sinus $\sqrt2/2$. Maka hasil $(0,\sqrt2)$.
30. Rotasi $3\pi/2$ sama arah akhirnya dengan $-\pi/2$. Hasil $(1,3)$.
31. Vektor relatif adalah $(2,-1)$. Rotasi $\pi/2$ menghasilkan $(1,2)$. Tambahkan pusat $(4,2)$, hasil $(5,4)$.
32. Inversnya $R_{-2\pi/3}$, dengan matriks $\begin{pmatrix}-1/2&\sqrt3/2\\-\sqrt3/2&-1/2\end{pmatrix}$.
33. Untuk kolom, $R_{\pi/6}$ bekerja lebih dahulu, sehingga komposisi $R_{\pi/3}R_{\pi/6}=R_{\pi/2}$. Matriksnya $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$.
34. Tulis $c=\cos\varphi,s=\sin\varphi$. Panjang kuadrat hasil $(cx-sy)^2+(sx+cy)^2=(c^2+s^2)(x^2+y^2)=x^2+y^2$. Suku silang lenyap dan panjang tidak negatif, sehingga panjangnya sendiri sama.
35. $\det R_\varphi=c^2+s^2=1$. Pencerminan terhadap sumbu vertikal memiliki matriks $\operatorname{diag}(-1,1)$ dengan determinan $-1$; panjang dipertahankan tetapi orientasi terbalik.
36. Determinan $2(1)-5(4)=-18$. Luas jajaran genjang $18$ dan luas segitiga sembilan satuan persegi.
37. Dot product nol. Determinan $3(-2)-0=-6$. Karena keduanya tegak lurus dan determinan negatif, sudut berarah terkecil $-\pi/2$.
38. Dot product $1(-2)+2(1)=0$. Determinan $1(1)-2(-2)=5$. Maka sudut berarah terkecil $\pi/2$, positif.
39. Rotasi seperempat membawa $u=(u_1,u_2)$ ke $(-u_2,u_1)$ dan $v$ serupa. Determinan baru $(-u_2)v_1-u_1(-v_2)=u_1v_2-u_2v_1$, sama dengan semula.
40. $3I$ membawa $(2,-1)$ ke $(6,-3)$. Determinan $3\cdot3=9$. Arah tetap, tetapi panjang berubah menjadi tiga kali panjang semula; rotasi seharusnya menjaga panjang. Jadi bukan matriks rotasi.

## 9. Evaluasi mandiri PC 8.1 A

1. Sederhanakan $\displaystyle\frac{1-\sin^2x}{\cos x}$ beserta domain awal. Jelaskan mengapa bentuk sederhana tidak memulihkan titik yang dilarang.
2. Tentukan irisan domain dari $\tan x$, $\csc x$, dan $\cot x$, lalu buktikan $\tan x\cot x=1$ di irisan domain yang tepat.
3. Jika seseorang mengklaim $\sqrt{1-\sin^2x}=\cos x$ untuk seluruh real, berikan contoh penyangkal dan identitas yang benar.
4. Untuk $u=(5,2)$ dan $v=(-2,5)$, hitung hasil kali titik serta besar sudut biasa. Jelaskan apakah vektor nol dapat ikut diberi sudut menggunakan rumus hasil kali titik.
5. Gunakan rumus penjumlahan untuk mencari sinus dan kosinus $11\pi/12=\pi/4+2\pi/3$, lalu periksa tanda kedua hasilnya.
6. Terangkan mengapa bukti formula kosinus dari hasil kali titik di bab ini tidak bergantung pada matriks rotasi umum.
7. Putar titik $(2,-2)$ sebesar $3\pi/4$ terhadap asal. Tuliskan matriksnya dan periksa panjang titik sebelum serta sesudah.
8. Putar titik $(7,3)$ sebesar $-\pi/2$ terhadap pusat $(5,4)$. Periksa jaraknya terhadap pusat.
9. Untuk $u=(4,1)$ dan $v=(1,4)$, tentukan kosinus dan sinus sudut berarah dari $u$ ke $v$, orientasi, dan luas jajaran genjangnya.
10. Tunjukkan bahwa $R_\alpha^{-1}R_\alpha=I$, baik dengan komposisi rotasi maupun dengan identitas $R_\alpha^{\mathsf T}R_\alpha=I$. Jelaskan mengapa pencerminan yang menjaga panjang belum tentu merupakan rotasi.

## 10. Kunci evaluasi

1. Pada domain awal $\cos x\ne0$, pembilang $1-\sin^2x=\cos^2x$. Maka hasil $\cos x$, tetapi titik tempat kosinus nol tetap dilarang karena ekspresi awal membagi dengan nol.
2. Irisan domain ketiga fungsi adalah $\sin x\ne0$ dan $\cos x\ne0$. Pada domain itu, $\tan x\cot x=(\sin x/\cos x)(\cos x/\sin x)=1$ dengan pembatalan faktor bukan nol.
3. Pada $x=\pi$, $\sqrt{1-\sin^2\pi}=1$, sedangkan $\cos\pi=-1$. Identitas umum adalah $\sqrt{1-\sin^2x}=|\cos x|$.
4. $5(-2)+2(5)=0$. Kedua vektor bukan nol dan hasil kali titik nol, sehingga sudut biasa $\pi/2$. Vektor nol mempunyai panjang nol dan tidak mempunyai arah; rumus untuk menentukan kosinus memerlukan pembagian dua panjang positif, sehingga tidak dapat menetapkan sudut terhadap vektor nol.
5. Gunakan nilai $\sin(\pi/4)=\cos(\pi/4)=\sqrt2/2$, $\sin(2\pi/3)=\sqrt3/2$, $\cos(2\pi/3)=-1/2$. Maka:

```math
   \begin{aligned}
   \sin(11\pi/12)&=(\sqrt6-\sqrt2)/4,\\
   \cos(11\pi/12)&=-(\sqrt6+\sqrt2)/4.
   \end{aligned}
```

   Sudut di kuadran II, sehingga sinus positif dan kosinus negatif.
6. Invariansi hasil kali titik diperoleh dari identitas jarak $\|u-v\|^2=\|u\|^2+\|v\|^2-2u\cdot v$ dan fakta geometris rotasi menjaga jarak. Kedua vektor satuan pada sudut $-\alpha$ dan $\beta$ kemudian memberi $\cos(\alpha+\beta)$ melalui sudut relatif; perhitungan koordinat langsung memberi rumus penjumlahan kosinus. Matriks rotasi umum baru diturunkan sesudahnya.
7. Matriks rotasi adalah:

```math
   R_{3\pi/4}=
   \begin{pmatrix}
   -\sqrt2/2&-\sqrt2/2\\
   \sqrt2/2&-\sqrt2/2
   \end{pmatrix}.
```

   Aksi pada $(2,-2)$ menghasilkan $(0,2\sqrt2)$. Panjang awal $\sqrt{4+4}=2\sqrt2$, sama dengan panjang hasil.
8. Vektor relatif terhadap pusat $(2,-1)$. Rotasi $-\pi/2$ menghasilkan $(-1,-2)$. Tambahkan pusat, sehingga titik baru $(4,2)$. Kedua vektor relatif memiliki kuadrat panjang lima, sehingga jarak terhadap pusat sama.
9. Panjang kedua vektor $\sqrt{17}$. Hasil kali titik delapan, determinan 15. Maka kosinus $8/17$, sinus $15/17$. Orientasi positif; luas jajaran genjang 15 satuan persegi.
10. Secara geometris, rotasi balik $-\alpha$ setelah rotasi $\alpha$ menghasilkan rotasi nol, sehingga $R_{-\alpha}R_\alpha=I$. Secara aljabar, kolom matriks rotasi ortonormal, maka $R_\alpha^{\mathsf T}R_\alpha=I$ dan transpose adalah invers, sama dengan $R_{-\alpha}$. Pencerminan terhadap satu sumbu menjaga panjang tetapi mempunyai determinan $-1$ yang membalik orientasi, sedangkan setiap rotasi bidang mempunyai determinan $1$.

Gerbang penguasaan:

- Dapat menjelaskan identitas sebagai pernyataan universal pada domain tertentu, membedakannya dari persamaan dan pengujian numerik.
- Dapat membatalkan faktor trigonometri tanpa menghapus batas domain.
- Dapat membuktikan invariansi hasil kali titik dari jarak sebelum menggunakan matriks rotasi.
- Dapat menurunkan kedua rumus penjumlahan dari pengetahuan yang telah tersedia, tanpa penalaran melingkar.
- Dapat membaca matriks rotasi melalui aksi pada basis, menghitung komposisi dan invers, serta memutar terhadap pusat sembarang.
- Dapat membedakan hasil kali titik, determinan, luas tak bertanda dan orientasi.

## 11. Atribusi dan batas cakupan

- **R1:** Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971. §§11.2–11.6 hlm. cetak 252–280 (PDF 268–296) dibaca langsung. Bagian identitas dasar, fungsi resiprokal, rumus penjumlahan dan matriks rotasi menjadi sumber konsep. Lang memperoleh kosinus penjumlahan melalui kesamaan jarak dan sinus melalui fase; penjelasan di sini menyusun ulang gagasan tersebut dengan hasil kali titik dan bukti domain yang eksplisit.
- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 4 Appendix 1 hlm. 75–79 (PDF 94–98), dibaca langsung. Konsep operasi vektor, rotasi basis, hasil kali titik, determinan dan luas berarah digunakan. Pembuktian yang membagi dengan gradien pada kasus tertentu tidak digunakan untuk seluruh arah; sebagai gantinya rotasi ke sumbu dan invariansi determinan meliputi arah vertikal serta kasus degenerat.
- **R8:** Serge Lang dan Gene Murrow, *Geometry: A High School Course*, edisi kedua, Springer, 1988. Bab 10 hlm. 295–320 dan Bab 11–12 hlm. 321–389 telah diaudit di Basic Math. Pengetahuan tentang dot product, proyeksi, rotasi, refleksi dan isometri menjadi prasyarat geometris, bukan klaim locator baru di Basic Math.

Semua latihan, contoh, urutan pembuktian, dan pembahasan dibuat secara orisinal. Rumus selisih, sudut ganda/setengah, produk-ke-jumlah dan jumlah-ke-produk serta penerapannya akan diperdalam pada PC08.03–04; bab ini membuktikan landasan yang diperlukan, bukan mengklaim seluruh identitas lanjutan telah dipelajari.
