# Bab PC 1.1 D — Iterasi fungsi, titik tetap dan periode

> **Pertanyaan utama:** apa yang terjadi bila sebuah fungsi diterapkan kembali pada hasilnya sendiri, dan kapan kita dapat membatalkan langkah-langkah tersebut?

Pada [bagian B](ch01-01b-operations-composition.md), kita telah membedakan operasi titik demi titik dari komposisi. Pada bab ini, pusat perhatian kita adalah komposisi berulang. Bayangkan sebuah keadaan yang berubah melalui aturan yang sama setiap langkah: hasil langkah pertama menjadi masukan langkah kedua.

Kita akan membuktikan hukum yang mengatur langkah-langkah tersebut. Setelah itu kita akan mempelajari aturan yang kembali ke keadaan awal, menetap pada suatu keadaan, atau dapat ditukar urutannya dengan aturan lain.

**Prasyarat:** definisi fungsi, domain dan kodomain, komposisi, invers, induksi, serta pembagian bilangan bulat dengan sisa. Bagian [pemetaan Basic Math](../basic-math/ch12-02-mappings-permutations.md) menyediakan contoh awal; di sini kita memperinci pembuktian dan syarat setiap pernyataan.

**Acuan:** R1 Serge Lang, *Basic Mathematics*, Bab 14 §2 hlm. 353–359; R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 3 masalah 11 hlm. 50–51 dan masalah 27 hlm. 53. Kode cakupan PC-v1: PC01.27–28.

## 1. Menjalankan aturan yang sama berulang kali

Kata **iterasi** berasal dari Latin *iterare*, melakukan kembali atau mengulang. Dalam matematika, iterasi berarti menjalankan sebuah aturan dan memakai keluarannya sebagai masukan berikutnya.

Misalkan $f:S\to S$. Karena domain dan kodomain sama, hasil $f(x)$ masih berada di $S$. Kita boleh memasukkan hasil itu kembali ke $f$.

Definisi identitas pada $S$ ialah:

```math
I_S(x)=x\qquad(x\in S).
```

Kita mendefinisikan pangkat komposisi secara rekursif:

```math
f^{\circ 0}=I_S.
```

```math
f^{\circ n+1}=f\circ f^{\circ n}\qquad(n\in\mathbb Z,\ n\ge0).
```

Kata *rekursif* berarti bahwa tahap berikutnya didefinisikan menggunakan tahap sebelumnya. Definisi ini memberikan $f^{\circ 1}=f$, $f^{\circ 2}=f\circ f$, dan seterusnya. Perhatikan bahwa $f^{\circ 0}$ berarti tidak menjalankan aturan sama sekali, bukan fungsi dengan nilai nol atau fungsi konstan satu.

**Contoh pertama: translasi.** Definisikan $f:\mathbb R\to\mathbb R$ dengan $f(x)=x+4$. Kata translasi merujuk pada pemindahan dengan selisih tetap.

```math
f^{\circ 2}(x)=f(f(x))=f(x+4)=x+8.
```

```math
f^{\circ 3}(x)=f(x+8)=x+12.
```

Apa yang tampak dari beberapa contoh tersebut? Dugaan umum ialah $f^{\circ n}(x)=x+4n$. Kita akan membuktikannya melalui induksi pada bagian berikut.

Pemetaan koordinat mempunyai bentuk serupa. Untuk $X=(x,y)$ dan $A=(2,-5)$, definisikan $F:\mathbb R^2\to\mathbb R^2$ dengan $F(X)=X+A$.

```math
F^{\circ 3}(x,y)=(x+6,y-15).
```

Setiap langkah menambah vektor $A$, sehingga $n$ langkah menambah $nA$.

**Contoh kedua: pemangkatan nilai.** Definisikan $g:\mathbb R\to\mathbb R$ dengan $g(x)=x^5$. Dengan komposisi,

```math
g^{\circ 2}(x)=g(x^5)=(x^5)^5=x^{25}.
```

Tetapi perkalian nilai fungsi terhadap dirinya sendiri memberi

```math
(g(x))^2=(x^5)^2=x^{10}.
```

Kedua rumus tidak sama. Sesuai konvensi bagian B, **superskrip dengan tanda lingkaran pada nama fungsi** $g^{\circ 2}$ berarti komposisi. Jika yang dimaksud kuadrat nilai, kita tulis $(g(x))^2$ atau memakai tanda perkalian titik demi titik secara eksplisit.

Demikian pula, $g^{-1}$ biasanya bermakna fungsi invers, bukan fungsi kebalikan nilai $x\mapsto 1/g(x)$. Konteks operasi menentukan arti pangkat.

### 1.1 Bagaimana jika jenis keluaran tidak cocok?

Bila $f:S\to T$ dan $T$ bukan himpunan asal, iterasi tidak otomatis tersedia.

Misalnya $d:\mathbb R^2\to\mathbb R$ menghitung jarak sebuah titik terhadap titik asal. Keluaran adalah bilangan real, sedangkan masukan memerlukan pasangan. Ungkapan $d(d(2,3))$ tidak bermakna tanpa aturan tambahan yang mengubah bilangan real menjadi pasangan.

Bahkan untuk rumus bernilai real, domain harus diperiksa pada setiap langkah. Ambil $h(x)=1/(x-2)$ pada $D=\mathbb R\setminus\{2\}$. Memasukkan $x=5/2$ menghasilkan $h(5/2)=2$. Nilai 2 tidak termasuk domain $h$, sehingga $h^{\circ 2}(5/2)$ tidak terdefinisi.

Kita masih dapat mendefinisikan komposisi parsial pada himpunan masukan yang sah:

```math
D_{h\circ h}=\{x\in D:h(x)\in D\}.
```

Dalam contoh tersebut, domain hasil adalah $\mathbb R\setminus\{2,5/2\}$. Jika kita ingin memakai hukum pangkat sebagai persamaan pemetaan pada satu himpunan tanpa memeriksa domain baru di setiap langkah, syarat yang aman ialah $f:S\to S$.

Sumber bahasa: [iteration](https://www.etymonline.com/word/iteration). Acuan matematika: R1 §14.2 hlm. 353–355.

## 2. Membuktikan hukum pangkat komposisi

Kita ingin menunjukkan bahwa mengerjakan $n$ langkah, kemudian $m$ langkah, sama dengan mengerjakan $m+n$ langkah.

**Teorema.** Jika $f:S\to S$ dan $m,n$ bilangan bulat nonnegatif, maka

```math
f^{\circ m+n}=f^{\circ m}\circ f^{\circ n}.
```

**Bukti.** Tetapkan $n$ dan lakukan induksi pada $m$. Untuk $m=0$, ruas kanan adalah $I_S\circ f^{\circ n}=f^{\circ n}$, sama dengan ruas kiri.

Andaikan $f^{\circ m+n}=f^{\circ m}\circ f^{\circ n}$. Menurut definisi rekursif dan sifat asosiatif komposisi,

```math
f^{\circ m+1+n}=f\circ f^{\circ m+n}.
```

Gunakan hipotesis induksi.

```math
f^{\circ m+1+n}=f\circ(f^{\circ m}\circ f^{\circ n})
=(f\circ f^{\circ m})\circ f^{\circ n}.
```

Dengan definisi rekursif sekali lagi, ruas terakhir sama dengan $f^{\circ m+1}\circ f^{\circ n}$. Jadi hukum berlaku untuk semua $m\ge0$. Selesai.

Kita tidak memakai sifat komutatif komposisi dua fungsi berbeda. Pangkat-pangkat dari **fungsi yang sama** memang dapat ditukar, karena $m+n=n+m$.

Konsekuensi lainnya adalah

```math
(f^{\circ m})^{\circ n}=f^{\circ mn}\qquad(m,n\ge0).
```

Buktinya melalui induksi pada $n$: basis nol menghasilkan identitas, dan satu langkah tambahan menambahkan $m$ pada eksponen, sehingga $mn+m=m(n+1)$.

### 2.1 Memeriksa dugaan melalui induksi

Kembali ke $f(x)=x+4$. Untuk $n=0$, pernyataan $f^{\circ n}(x)=x+4n$ benar. Jika berlaku pada $n$, maka

```math
f^{\circ n+1}(x)=f(x+4n)=x+4n+4=x+4(n+1).
```

Jadi dugaan tadi adalah teorema, bukan kesimpulan dari beberapa sampel.

Secara umum, jika $T_c(x)=x+c$ pada real, maka $T_c^n(x)=x+nc$. Bahkan untuk translasi vektor, bukti yang sama berlaku dengan $x,c$ diganti $X,A$.

Untuk $g(x)=x^5$, rumus umum berbeda:

```math
g^{\circ n}(x)=x^{5^n}\qquad(n\ge0).
```

Basis $n=0$ memberi $x^{5^0}=x$. Pada langkah berikutnya, pangkat nilai dikalikan lima: $(x^{5^n})^5=x^{5^{n+1}}$. Ini menjelaskan mengapa eksponen dalam rumus iterasi adalah $5^n$, bukan $5n$.

**Noncontoh:** $f(x)=x^2+1$ tidak memiliki rumus iterasi sederhana $x^{2^n}+1$. Untuk $n=2$,

```math
f^{\circ 2}(x)=(x^2+1)^2+1=x^4+2x^2+2.
```

Satu noncontoh ini cukup untuk menyangkal rumus yang diduga berlaku secara umum.

Acuan: R1 §14.2 hlm. 354–356.

## 3. Pangkat negatif: kapan langkah dapat dibalik?

Pangkat komposisi negatif memerlukan invers. Untuk $f:S\to S$, jika $f$ bijektif, terdapat $f^{-1}:S\to S$ yang memenuhi dua identitas:

```math
f^{-1}\circ f=I_S=f\circ f^{-1}.
```

Kedua syarat penting. Identitas kiri menyatakan bahwa keluaran dapat ditelusuri kembali ke masukan semula. Identitas kanan menyatakan setiap titik dapat dicapai oleh suatu masukan.

Sebuah fungsi memiliki invers dua sisi jika dan hanya jika injektif sekaligus surjektif. Injektif berarti tidak ada masukan berbeda dengan keluaran sama. Surjektif berarti setiap unsur kodomain tercapai. Bukti kedua arah telah diperkenalkan pada pembahasan fungsi dan invers; di sini kita memakainya sebagai syarat pangkat negatif.

Untuk $k>0$, definisikan

```math
f^{\circ -k}=(f^{-1})^{\circ k}.
```

**Teorema pembatalan pangkat.** Untuk setiap $k\ge0$,

```math
f^{\circ k}\circ f^{\circ -k}=I_S=f^{\circ -k}\circ f^{\circ k}.
```

Pada $k=0$, kedua identitas langsung benar. Jika identitas pertama benar pada $k$, maka

```math
f^{\circ k+1}\circ f^{\circ -(k+1)}
=f\circ (f^{\circ k}\circ f^{\circ -k})\circ f^{-1}
=f\circ I_S\circ f^{-1}=I_S.
```

Untuk arah lain, gunakan invers sebagai fungsi utama, atau susun pembuktian yang sama dengan $f$ dan $f^{-1}$ dipertukarkan. Induksi membenarkan keduanya.

**Hukum pangkat bulat penuh.** Apabila $f$ bijektif,

```math
f^{\circ m+n}=f^{\circ m}\circ f^{\circ n}\qquad(m,n\in\mathbb Z).
```

Untuk tanda yang sama, terapkan hukum pangkat nonnegatif pada $f$ atau $f^{-1}$. Untuk tanda yang berlainan, tulis $m\ge0$ dan $n=-k$ dengan $k\ge0$.

Jika $m\ge k$, uraikan $f^{\circ m}=f^{\circ m-k}\circ f^{\circ k}$. Setelah pembatalan, $f^{\circ m}\circ f^{\circ -k}=f^{\circ m-k}$. Jika $m<k$, uraikan $f^{\circ -k}=f^{\circ -m}\circ f^{\circ -(k-m)}$. Hasil komposisinya $f^{\circ -(k-m)}=f^{\circ m-k}$. Kasus $m<0,n\ge0$ didapat dengan pembatalan berurutan yang serupa pada sisi lain.

Hukum $(f^{\circ m})^{\circ n}=f^{\circ mn}$ juga berlaku untuk semua bilangan bulat $m,n$ ketika $f$ bijektif. Untuk $n\ge0$, ulangi pembuktian induksi sebelumnya menggunakan hukum penjumlahan eksponen bulat. Untuk $n<0$, invers $f^{\circ m}$ adalah $f^{\circ -m}$, sehingga $(f^{\circ m})^{\circ n}=(f^{\circ -m})^{\circ(-n)}=f^{\circ mn}$. 

Perhatikan bahwa tidak ada pembagian dengan nilai numerik pada bukti ini. Yang dibatalkan adalah pasangan pemetaan yang invers satu sama lain.

**Contoh translasi.** Untuk $T_c(x)=x+c$, inversnya $T_c^{-1}(x)=x-c$. Jadi

```math
T_c^n(x)=x+nc\qquad(n\in\mathbb Z).
```

Untuk $F(X)=X+A$ pada bidang, $F^{\circ -k}(X)=X-kA$.

**Contoh pangkat ganjil.** Fungsi $g(x)=x^5$ pada seluruh real adalah bijektif; inversnya akar pangkat lima real, termasuk untuk masukan negatif.

```math
g^{\circ -2}(x)=\sqrt[25]{x}.
```

Secara umum, untuk $k>0$, $g^{\circ -k}(x)=\sqrt[5^k]{x}$. Notasi akar ganjil menyatakan nilai real tanpa kebingungan mengenai pangkat rasional pada basis negatif.

Sebaliknya, $h(x)=x^2$ pada seluruh real tidak injektif maupun surjektif ke seluruh real. Karena itu $h^{-1}$ sebagai invers dua sisi tidak ada. Bila domain dan kodomain dibatasi menjadi $[0,\infty)$, fungsi kuadrat menjadi bijektif dan inversnya akar kuadrat utama.

### 3.1 Uji invers pada pemetaan bidang

Keluarga pemetaan sederhana $F_{a,b}(x,y)=(ax,by)$ dengan $a,b\ne0$ mempunyai invers

```math
F_{a,b}^{-1}(u,v)=(u/a,v/b).
```

Periksa kedua arah dengan substitusi. Jika salah satu faktor skala nol, seluruh garis masukan tertentu dapat memiliki keluaran sama; invers dua sisi gagal.

Sekarang pertimbangkan $A(x,y)=(4x+y,x+y)$. Gunakan $u,v$ untuk koordinat keluaran.

```math
u=4x+y,\qquad v=x+y.
```

Kurangkan persamaan kedua dari pertama: $u-v=3x$. Substitusi memberikan

```math
A^{-1}(u,v)=\left(\frac{u-v}{3},\frac{4v-u}{3}\right).
```

Pada contoh lain, $B(x,y)=(x+2y,3x-y)$, eliminasi memberi

```math
B^{-1}(u,v)=\left(\frac{u+2v}{7},\frac{3u-v}{7}\right).
```

Kedua rumus invers harus diperiksa pada seluruh pasangan real, bukan hanya satu titik. Hasil tersebut mengikuti metode eliminasi linear Basic Math; tidak memerlukan teori matriks yang lebih lanjut.

Komposisi dua bijeksi dapat dibalik. Jika $f,g:S\to S$ masing-masing memiliki invers, maka

```math
(f\circ g)^{-1}=g^{-1}\circ f^{-1}.
```

Pada komposisi dengan calon invers dalam satu arah, pasangan $g\circ g^{-1}$ menjadi identitas, lalu $f\circ f^{-1}$ juga identitas. Arah lain menggunakan pasangan dalam urutan sebaliknya. Ini berarti calon tersebut benar-benar memenuhi dua identitas invers.

Untuk daftar $f_1,\ldots,f_m$ yang semuanya bijektif, invers hasil komposisi adalah

```math
(f_1\circ\cdots\circ f_m)^{-1}
=f_m^{-1}\circ\cdots\circ f_1^{-1}.
```

Acuan: R1 §14.2 hlm. 353, 355–359, keluarga latihan 1–9.

## 4. Pencoretan, persamaan pangkat, dan komutasi

Kita memakai istilah **pencoretan** untuk menghilangkan pemetaan yang sama dari kedua ruas persamaan komposisi, apabila syaratnya terpenuhi.

Jika $u,v:S\to T$ dan $h:T\to U$ injektif, persamaan $h\circ u=h\circ v$ berarti untuk setiap $x\in S$, $h(u(x))=h(v(x))$. Karena $h$ injektif, $u(x)=v(x)$ pada setiap masukan. Maka $u=v$.

Jika $h$ memiliki invers, ada bukti yang lebih langsung: komposisikan di kiri dengan $h^{-1}$.

Pencoretan kanan membutuhkan syarat berbeda. Jika $h:U\to S$ surjektif dan $u\circ h=v\circ h$, setiap $x\in S$ adalah $h(y)$ untuk suatu $y$. Karena itu $u(x)=v(x)$, sehingga $u=v$.

Tanpa syarat tersebut, klaim gagal. Ambil fungsi konstan $h(x)=0$ pada real. Untuk $u(x)=x$ dan $v(x)=2x$, kita memiliki $h\circ u=h\circ v$ dan juga $u\circ h=v\circ h$, tetapi $u\ne v$.

### 4.1 Persamaan pangkat dan bilangan bulat

Jika $f$ bijektif dan $f^{\circ m}=f^{\circ n}$, komposisikan dengan $f^{\circ -n}$:

```math
f^{\circ m-n}=I_S.
```

Jika sebuah fungsi tidak bijektif, langkah tersebut mungkin tidak bermakna. Sebagai contoh, fungsi konstan bukan identitas memiliki $f^{\circ 2}=f$ tetapi tidak mempunyai invers pada himpunan dengan lebih dari satu unsur. Kita tidak dapat mencoret $f$ dan berkesimpulan $f=I_S$.

Jika $f^{\circ k}=I_S$ untuk suatu bilangan bulat positif $k$, invers sebenarnya sudah dijamin oleh persamaan itu. Calon inversnya $f^{\circ k-1}$, karena

```math
f\circ f^{\circ k-1}=I_S=f^{\circ k-1}\circ f.
```

Jika $k=1$, fungsi $f$ sendiri identitas; setiap pangkat positif identitas juga identitas, meskipun rumus umum memakai pangkat nol pada calon invers.

**Contoh.** Jika $f^{\circ 7}=f^{\circ 2}$ dan $f$ bijektif, maka $f^{\circ 5}=I_S$. Bila juga $f^{\circ 3}=I_S$, kita dapat mengurangkan eksponen. Dari $f^{\circ 5}$ dan $f^{\circ 3}$ diperoleh $f^{\circ 2}=I_S$. Dari $f^{\circ 3}$ dan $f^{\circ 2}$ diperoleh $f^{\circ 1}=I_S$. Jadi $f=I_S$.

### 4.2 Dua fungsi yang dapat ditukar urutannya

Dua pemetaan $f,g:S\to S$ disebut **saling berkomutasi** apabila

```math
f\circ g=g\circ f.
```

Istilah *commutative* berasal dari Latin *commutare*, menukar atau mengubah. Dalam konteks ini, yang dapat ditukar ialah urutan komposisi dua aturan.

Jika $f,g$ berkomutasi, setiap iterasi nonnegatif juga dapat ditukar. Buktikan dahulu $f\circ g^{\circ n}=g^{\circ n}\circ f$ melalui induksi. Langkah induksinya menggunakan sifat asosiatif dan persamaan $f\circ g=g\circ f$.

Jika kedua fungsi bijektif, pangkat negatif turut berkomutasi. Misalnya dari $fg=gf$, komposisikan di kiri dan kanan dengan $f^{-1}$ untuk memperoleh $gf^{-1}=f^{-1}g$. Dengan cara serupa $f$ berkomutasi dengan $g^{-1}$, dan kedua invers pun berkomutasi.

Akibatnya, untuk semua bilangan bulat $m,n$, berlaku

```math
f^{\circ m}\circ g^{\circ n}=g^{\circ n}\circ f^{\circ m}.
```

Perhatikan bahwa pada baris-baris aljabar komposisi, kita boleh menyingkat $f\circ g$ sebagai $fg$ hanya jika konvensi ini dinyatakan. Dalam bagian ini setiap rumus komposisi akan memakai simbol $\circ$ untuk menghindari campur dengan perkalian nilai.

**Contoh perhitungan.** Dengan syarat komutasi dan invers, kita dapat mengelompokkan semua pangkat dari tiap fungsi.

```math
f^{\circ 2}\circ g^{\circ -3}\circ f^{\circ 5}\circ g^{\circ 4}\circ f^{-1}
=f^{\circ 6}\circ g.
```

Eksponen $f$ dijumlahkan menjadi $2+5-1=6$ dan eksponen $g$ menjadi $-3+4=1$.

**Noncontoh.** Pada real, $f(x)=x+1$ dan $g(x)=2x$ tidak komutatif.

```math
(f\circ g)(x)=2x+1,\qquad
(g\circ f)(x)=2x+2.
```

Keduanya bahkan merupakan bijeksi, namun faktor tidak boleh ditukar. Syarat invertibel saja tidak membenarkan pengelompokan sembarang.

Sumber bahasa: [commutation](https://www.etymonline.com/word/commutation). Acuan: R1 §14.2 hlm. 356–359, keluarga latihan 1, 6–8.

## 5. Involusi, idempotensi, dan titik tetap

### 5.1 Involusi: dua kali kembali ke awal

**Involusi** (*involution*) berkaitan dengan Latin *involvere*, menggulung atau melipat ke dalam. Dalam matematika, involusi adalah pemetaan $f:S\to S$ yang memenuhi

```math
f^{\circ 2}=I_S.
```

Artinya, setiap titik berada kembali di tempat asal setelah dua langkah. Contoh $r(x)=10-x$ pada real adalah involusi.

```math
r(r(x))=10-(10-x)=x.
```

Fungsi $r$ invers terhadap dirinya sendiri. Involusi tidak semestinya tanpa titik tetap: di sini $r(5)=5$.

Untuk setiap bilangan bulat $n$, pangkat involusi memenuhi

```math
f^{\circ n}=
\begin{cases}
I_S,&n\text{ genap},\\
f,&n\text{ ganjil}.
\end{cases}
```

Sebab pasangan dua langkah memberi identitas dan inversnya sendiri adalah $f$. Pernyataan berlaku untuk pangkat nol, positif, maupun negatif.

Jika $f,g$ keduanya involusi serta komutatif,

```math
(f\circ g)^{\circ 2}=f\circ g\circ f\circ g
=f^{\circ 2}\circ g^{\circ 2}=I_S.
```

Maka hasil komposisi itu juga involusi. Namun pangkat ganjilnya adalah $f\circ g$, **bukan selalu identitas**.

R1 §14.2 latihan 10 hlm. 359, pada teks sumber yang diekstrak, tampak meminta pembuktian $(f\circ g)^{\circ 3}=I_S$ dalam kondisi tersebut. Pernyataan itu salah tanpa syarat tambahan. Ambil $S=\mathbb R$, $f(x)=-x$ dan $g=I_S$. Kedua pemetaan memenuhi kuadrat identitas serta komutatif. Tetapi

```math
(f\circ g)^{\circ 3}(1)=-1\ne1.
```

Jadi rumus yang terjamin ialah $(f\circ g)^{\circ 3}=f\circ g$; hanya apabila $f\circ g=I_S$ kubiknya identitas.

Tanpa komutasi, dua involusi belum tentu menghasilkan involusi. Refleksi $f(x)=-x$ dan $g(x)=4-x$ menghasilkan translasi $f\circ g(x)=x-4$. Dua langkah memberi $x-8$, bukan $x$.

### 5.2 Idempotensi: satu langkah sudah mencapai keadaan tetap

Istilah **idempoten** berasal dari Latin *idem* (sama) dan *potens* (berdaya). Dalam konteks komposisi, pemetaan $H:S\to S$ idempoten apabila

```math
H\circ H=H.
```

Menjalankan aturan untuk kedua kalinya tidak mengubah hasil langkah pertama. Contoh $H:\mathbb R\to\mathbb R$ dengan $H(x)=\max(x,0)$. Jika $x$ negatif, hasil pertama 0; jika tidak negatif, hasilnya $x$. Kedua kemungkinan sudah tidak negatif dan akan tetap setelah aturan dijalankan lagi.

Bentuk lain ialah pemetaan lantai $H(x)=\lfloor x\rfloor$ pada real. Setiap keluaran adalah bilangan bulat. Ketika fungsi lantai diterapkan pada suatu bilangan bulat, hasilnya bilangan itu sendiri.

Dengan induksi, $H^{\circ n}=H$ untuk setiap bilangan bulat positif $n$. Akan tetapi $H^{\circ 0}=I_S$, bukan $H$ kecuali $H$ identitas.

**Perbedaannya dengan involusi.** Untuk involusi, langkah kedua mengembalikan **masukan awal**. Untuk idempoten, langkah kedua mempertahankan **keluaran pertama**. Pemetaan yang sekaligus memenuhi kedua persamaan harus $H=I_S$.

Jangan menyamakan idempotensi komposisi dengan idempotensi perkalian nilai. Fungsi $H(x)=\max(x,0)$ idempoten terhadap komposisi, tetapi $H(3)H(3)=9\ne H(3)$. Sebaliknya, fungsi indikator $K(x)$ yang hanya bernilai 0 atau 1 memenuhi $K(x)^2=K(x)$ secara titik demi titik; komposisi $K(K(x))=K(x)$ masih harus diperiksa. Misalnya indikator himpunan $\{2\}$ memiliki $K(2)=1$ serta $K(1)=0$, sehingga $K(K(2))=0\ne1$.

### 5.3 Citra pemetaan idempoten adalah himpunan titik tetapnya

**Titik tetap** (*fixed point*) dari $H$ adalah unsur $z$ yang memenuhi $H(z)=z$.

Misalkan $H$ idempoten. Jika $z$ sebuah unsur citra $H(S)$, maka ada $x\in S$ sehingga $z=H(x)$. Dengan idempotensi,

```math
H(z)=H(H(x))=H(x)=z.
```

Jadi setiap unsur citra merupakan titik tetap.

Sebaliknya, jika $H(z)=z$, titik $z$ tentu merupakan keluaran dari masukan $z$ sendiri. Jadi himpunan titik tetap sama dengan citranya.

Bukti arah lain juga benar: jika setiap unsur citra tetap, untuk sembarang $x$, ambil $z=H(x)$ dan peroleh $H(H(x))=H(x)$.

Ini memberi resep membangun banyak pemetaan idempoten tanpa mencari satu "rumus penyelesaian" universal. Pilih sebuah himpunan tujuan $A\subseteq S$ yang tidak kosong. Tentukan bahwa setiap unsur $A$ tetap. Petakan semua unsur lain sesuka hati ke $A$. Karena semua keluaran berada di himpunan titik tetap, pemetaan idempoten.

Contoh pilih $A=\{4,9,15\}$ dalam real. Tetapkan $H(4)=4$, $H(9)=9$, dan $H(15)=15$. Tentukan $H(1)=9$, $H(3)=15$, serta $H(8)=4$. Untuk seluruh masukan lain, tetapkan $H(x)=4$. Setiap keluaran adalah salah satu anggota $A$, sehingga idempotensi berlaku pada **seluruh** real.

Jika pemetaan idempoten juga injektif, dari $H(H(x))=H(x)$ pencoretan kiri memberi $H(x)=x$. Jika surjektif, setiap titik adalah anggota citra dan karena itu tetap; kesimpulan sama. Maka pada himpunan dengan lebih dari satu unsur, pemetaan idempoten yang bukan identitas tidak memiliki invers dua sisi.

Sumber bahasa: [involution](https://www.etymonline.com/word/involution), [idempotent](https://www.etymonline.com/word/idempotent). Acuan: R1 §14.2 hlm. 357–359; R4 Bab 3 masalah 11 hlm. 50–51.

## 6. Orbit, periode, orde, dan pembagi bersama

Suatu **orbit maju** dari titik $x$ adalah himpunan semua titik yang diperoleh dengan menjalankan $f$ nol, satu, dua, dan seterusnya kali. Jika $f$ bijektif, orbit juga dapat diperluas ke pangkat bulat negatif.

Istilah periode datang dari Yunani *periodos*, perjalanan mengelilingi atau suatu siklus. Dalam konteks ini, $x$ disebut **periodik** jika ada bilangan bulat positif $k$ dengan $f^{\circ k}(x)=x$. Bilangan bulat positif terkecil yang memenuhi persamaan itu disebut periode titik.

Titik tetap memiliki periode 1. Titik lain dapat berperiode 2, 3, atau bilangan yang lebih besar.

**Contoh.** Pada $S=\{1,2,3,4,5\}$, definisikan pemetaan yang menjalankan siklus $1\mapsto2\mapsto3\mapsto1$ dan $4\leftrightarrow5$. Titik 1 berperiode 3, sedangkan titik 4 berperiode 2.

Sebuah pemetaan dapat memiliki periode untuk sebagian titik tanpa memiliki suatu pangkat positif yang menjadi identitas di seluruh himpunan. Misalnya $f(x)=-2x$ memiliki titik tetap 0, tetapi $f^{\circ k}$ tidak pernah menjadi identitas untuk $k>0$: $f^{\circ k}(1)=(-2)^k$ tidak sama dengan 1.

### 6.1 Semua waktu kembali adalah kelipatan periode

Misalkan $x$ periodik dengan periode terkecil $p$. Jika $f^{\circ n}(x)=x$ untuk $n>0$, bagi $n$ dengan $p$:

```math
n=qp+r,\qquad 0\le r<p.
```

Dari $f^{\circ p}(x)=x$, setelah $q$ pengulangan blok sepanjang $p$ hasilnya masih $x$. Maka

```math
f^{\circ n}(x)=f^{\circ r}(f^{\circ qp}(x))=f^{\circ r}(x)=x.
```

Jika $r>0$, bertentangan dengan minimalitas periode $p$. Jadi $r=0$, yakni $p$ membagi $n$. Sebaliknya, tiap kelipatan positif $p$ memang waktu kembali.

Bukti ini tidak mengharuskan $f$ bijektif. Hanya pangkat nonnegatif yang digunakan.

Untuk himpunan berhingga dan pemetaan bijektif, setiap orbit pasti kembali ke awal. Sebab deretan titik tidak mungkin memiliki tak hingga banyak unsur berbeda, sehingga $f^{\circ i}(x)=f^{\circ j}(x)$ untuk $i<j$. Komposisikan dengan $f^{\circ -i}$ dan diperoleh $x=f^{\circ j-i}(x)$.

Bila tidak bijektif, pengulangan belum menjamin kembali ke titik awal. Sebagai contoh pada $S=\{0,1,2\}$, aturan $2\mapsto1\mapsto0\mapsto0$ membuat deretan dari 2 berakhir di titik tetap 0, tetapi tidak pernah kembali ke 2.

### 6.2 Kapan suatu pangkat menjadi identitas pada seluruh S?

Bila ada bilangan bulat positif $p$ dengan $f^{\circ p}=I_S$, yang terkecil disebut **orde pemetaan** (*order*). Ini bukan sekadar periode satu titik. Persamaan pangkat identitas harus berlaku untuk **semua** titik.

Dengan argumen pembagian bersisa yang sama, setiap eksponen positif yang menghasilkan identitas merupakan kelipatan orde pemetaan. Jika pemetaan tidak memiliki pangkat identitas positif, orde berhingga tidak ada.

Untuk contoh siklus 3 dan 2, orde adalah $\operatorname{KPK}(3,2)=6$. Pada enam langkah, semua titik kembali; tidak ada eksponen positif yang lebih kecil dan merupakan kelipatan kedua periode.

Jika $f^{\circ m}=f^{\circ n}=I_S$ dengan $m,n>0$, maka $f$ bijektif. Hukum pangkat bulat memberi, bila $m\ge n$,

```math
f^{\circ m-n}=I_S.
```

Ulangi pengurangan atau pembagian bersisa seperti algoritme Euclid. Bila $m=qn+r$, $f^{\circ m-qn}=f^{\circ r}=I_S$. Sisa yang positif lebih kecil daripada $n$. Prosedur berhenti pada FPB, sehingga

```math
f^{\circ \operatorname{FPB}(m,n)}=I_S.
```

Jika FPB adalah 1, maka $f=I_S$. Ini menjelaskan persamaan pangkat identitas yang muncul dalam latihan R1, bukan sekadar aturan mengurangi angka tanpa konteks.

Contoh jika $f^{\circ 14}=I_S$ dan $f^{\circ 25}=I_S$, FPB(14,25)=1. Maka $f=I_S$. Jika $f^{\circ 12}=I_S$ dan $f^{\circ 18}=I_S$, yang terjamin adalah $f^{\circ 6}=I_S$; fungsi boleh berorde 1, 2, 3, atau 6.

Sumber bahasa: [period](https://www.etymonline.com/word/period). Acuan: R1 §14.2 hlm. 356–359, terutama pencoretan pangkat dan keluarga soal 6, 9, 10; pengembangan orbit dan orde sebagai pengantar lebih formal ke permutasi R1 §14.3.

## 7. Komutasi sebagai syarat pada suatu keluarga fungsi

R4 masalah 27 memperdalam pertanyaan kapan sebuah fungsi dapat ditukar dengan fungsi lain. Alih-alih hanya memeriksa contoh tertentu, kita akan mencari **seluruh keluarga** fungsi yang memenuhi syarat.

### 7.1 Fungsi yang komutatif dengan pergeseran horizontal

Ambil $T_c:\mathbb R\to\mathbb R$, $T_c(x)=x+c$ untuk suatu real tetap $c$, dan pemetaan sembarang $g:\mathbb R\to\mathbb R$.

```math
(T_c\circ g)(x)=g(x)+c.
```

```math
(g\circ T_c)(x)=g(x+c).
```

Keduanya komutatif tepat apabila

```math
g(x+c)=g(x)+c\qquad(x\in\mathbb R).
```

Jangan mencoba menyimpulkan bahwa hanya translasi yang memenuhi persamaan ini. Definisikan $p(x)=g(x)-x$. Maka

```math
p(x+c)=g(x+c)-(x+c)=g(x)-x=p(x).
```

Jadi untuk $c\ne0$, semua fungsi yang berkomutasi dengan $T_c$ tepat berbentuk

```math
g(x)=x+p(x),\qquad p(x+c)=p(x).
```

Fungsi $p$ memiliki $c$ sebagai suatu periode; jika $c<0$, $-c$ juga periode, sebagaimana diperoleh dengan mengganti masukan. Periode tersebut tidak harus periode positif terkecil. Jika $p$ konstan, setiap bilangan bukan nol adalah periode; jika $c=0$, $T_c$ adalah identitas dan setiap fungsi berkomutasi dengannya.

Contoh $c=2$ dan $g(x)=x+3\sin(\pi x)$. Karena $\sin(\pi(x+2))=\sin(\pi x)$, diperoleh $g(x+2)=g(x)+2$. Fungsi ini bukan translasi, tetapi memenuhi komutasi. Tidak diperlukan asumsi bahwa $g$ kontinu atau dapat dibalik untuk membuktikan bentuk umum tersebut.

### 7.2 Fungsi konstan dan titik tetap

Ambil $C_a:S\to S$, $C_a(x)=a$ dengan $a\in S$ pada himpunan tidak kosong. Untuk setiap $g:S\to S$,

```math
C_a\circ g=C_a,
\qquad
g\circ C_a=C_{g(a)}.
```

Kedua komposisi sama tepat jika $g(a)=a$. Dengan kata lain, fungsi konstan $C_a$ berkomutasi dengan $g$ tepat ketika $a$ merupakan titik tetap dari $g$.

Contoh $C_8$ berkomutasi dengan refleksi $g(x)=16-x$ karena $g(8)=8$. Ia tidak berkomutasi dengan $x\mapsto x+1$, sebab masukan 8 berpindah ke 9.

### 7.3 Pemetaan yang berkomutasi dengan semua pemetaan

Misalkan $f:S\to S$ dan untuk **setiap** $g:S\to S$ berlaku $f\circ g=g\circ f$. Apakah ada kemungkinan selain identitas?

Untuk setiap $a\in S$, pilih $g=C_a$. Menurut hasil sebelumnya, komutasi mengharuskan $f(a)=a$. Karena $a$ sembarang unsur $S$, setiap titik tetap. Jadi $f=I_S$.

Sebaliknya, $I_S\circ g=g=g\circ I_S$ untuk setiap pemetaan $g$. Maka identitas adalah satu-satunya pemetaan yang mempunyai komutasi universal di antara semua pemetaan $S\to S$. Jika $S$ kosong, hanya ada satu pemetaan kosong dan ia merupakan identitas, jadi teorema tetap berlaku.

Kata “semua” dalam hipotesis penting. Jika hanya diminta berkomutasi dengan sebuah fungsi tertentu, ada banyak kemungkinan, termasuk keluarga periodik tadi.

Acuan: R4 Spivak, *Calculus*, edisi keempat, Bab 3 masalah 27, hlm. 53.

## 8. Latihan bertingkat

Kerjakan tanpa membuka solusi terlebih dahulu. Tuliskan domain/kodomain, nyatakan apakah pangkat komposisi atau perkalian nilai, dan catat syarat invers ataupun komutasi sebelum mencoret.

1. Pada real, $f(x)=x-6$. Hitung $f^{\circ 0}(2)$, $f^{\circ 4}(2)$, dan $(f(2))^4$.

2. Tentukan $f^{\circ n}(x)$ untuk $n\ge0$ jika $f(x)=x+7$; buktikan dengan induksi.

3. Pemetaan $T(x,y)=(x-3,y+2)$ pada bidang. Hitung $T^{\circ 5}(4,-1)$ dan $T^{\circ -3}(4,-1)$.

4. Untuk $f(x)=x^3$ pada real, tuliskan $f^{\circ 4}(x),f^{\circ -2}(x)$, serta nilai $f^{\circ -2}(-512)$.

5. Uji dugaan $f^{\circ 3}(x)=x^8+1$ jika $f(x)=x^2+1$.

6. Tentukan domain $f^{\circ 2}$ apabila $f(x)=1/(x+1)$ pada domain alaminya.

7. Apakah $f(x)=x-3$ dengan domain dan kodomain $[0,\infty)$ merupakan pemetaan ke himpunan itu sendiri? Apa syarat bagi $f^{\circ 2}(x)$ sebagai iterasi parsial?

8. Buktikan $(f^{\circ 2})^{\circ n}=f^{\circ 2n}$ untuk $f:S\to S$ dan $n\ge0$.

9. Jika $f$ bijektif, sederhanakan $f^{\circ 8}\circ f^{\circ -12}\circ f^{\circ 3}\circ f^{\circ 4}$.

10. Mengapa $x\mapsto x^4$ tidak dapat dibalik pada seluruh real? Nyatakan sebuah domain dan kodomain yang membuatnya bijektif.

11. Tentukan invers $f(x)=3x-8$ pada real dan hitung $f^{-1}(19)$.

12. Tentukan invers $A(x,y)=(2x+3y,x+2y)$ pada bidang.

13. Tentukan invers $B(x,y)=(5x-y,2x+y)$ pada bidang.

14. Untuk $F(x,y)=(ax,by)$, buktikan adanya invers tepat ketika kedua skalar $a,b$ tidak nol.

15. Misalkan $f(x)=x+2$ dan $g(x)=3x$ pada real. Tentukan $(f\circ g)^{-1}$ menggunakan urutan invers yang benar.

16. Buktikan invers komposisi $f_1\circ f_2\circ f_3$ adalah $f_3^{-1}\circ f_2^{-1}\circ f_1^{-1}$ jika setiap fungsi bijektif pada himpunan sama.

17. Jika $h:T\to U$ injektif dan $h\circ f=h\circ g$ untuk $f,g:S\to T$, buktikan $f=g$. Apakah surjektivitas $h$ saja cukup?

18. Jika $f:S\to S$ bijektif, $f^{\circ 6}=f$ dan $f^{\circ 7}=I_S$, buktikan $f=I_S$.

19. Diketahui $f^{\circ 4}=I_S$ dan $f^{\circ 9}=I_S$. Buktikan $f=I_S$ tanpa mengasumsikan invers sejak awal.

20. Apabila $f,g$ adalah bijeksi yang saling berkomutasi, sederhanakan $f^{\circ 4}\circ g^{\circ -2}\circ f^{\circ -7}\circ g^{\circ 6}$.

21. Pada syarat yang sama, sederhanakan $g^{\circ 5}\circ f^{\circ 2}\circ g^{\circ -3}\circ f^{\circ 4}\circ g^{\circ -2}$.

22. Sederhanakan $f^{\circ -9}\circ g^{\circ 4}\circ f^{\circ 5}\circ g^{\circ 3}\circ f^{\circ -2}$ bila $f,g$ bijektif dan berkomutasi.

23. Sederhanakan $g^{\circ -5}\circ f^{\circ 4}\circ f^{-1}\circ g^{\circ 2}\circ f^{\circ -3}$ pada syarat yang sama.

24. Buktikan jika $f,g$ bijektif dan $f\circ g=g\circ f$, maka $f^{-1}\circ g=g\circ f^{-1}$.

25. Jika $f_1,f_2,f_3$ involusi dan $f_1\circ f_2\circ f_3\circ h=I_S$, tentukan $h$.

26. Untuk involusi $r(x)=6-x$, hitung $r^{\circ 10}(9)$ dan $r^{\circ -3}(9)$.

27. Dua fungsi involusi $f,g$ saling berkomutasi. Buktikan $(f\circ g)^{\circ 8}=I_S$ dan nyatakan $(f\circ g)^{\circ(-7)}$.

28. Jika $f(x)=-x$ dan $g(x)=8-x$, hitung $(f\circ g)^{\circ 2}(1)$. Apakah produk mereka involusi?

29. Jika hanya diketahui $H(H(y))=y$ untuk satu titik $y$, nyatakan $H^{\circ 126}(y)$ dan $H^{\circ 127}(y)$.

30. Jika $H(H(y))=H(y)$ pada suatu $y$, tentukan $H^{\circ 37}(y)$.

31. Bangun fungsi idempoten real yang memenuhi $H(2)=11, H(5)=17, H(8)=23$.

32. Bangun fungsi idempoten real dengan $H(-4)=12$ dan $H(9)=30$.

33. Berikan fungsi indikator yang memenuhi $k(x)^2=k(x)$, tetapi gagal memenuhi $k(k(x))=k(x)$.

34. Suatu pemetaan idempoten $H:S\to S$ ternyata surjektif. Apa yang dapat disimpulkan?

35. Pada $S=\{a,b,c,d,e,f\}$, pemetaan menjalankan siklus $a\mapsto b\mapsto c\mapsto d\mapsto a$ dan $e\leftrightarrow f$. Tentukan periode a,e dan orde pemetaan.

36. Jika titik memiliki periode 6, apakah $f^{\circ 29}(x)=x$ dapat terjadi? Bagaimana dengan pangkat 42?

37. Pada $S=\{0,1,2,3\}$, tetapkan $3\mapsto2\mapsto1\mapsto0\mapsto0$. Apakah 3 periodik? Apakah ada orbit yang berulang setelah beberapa langkah?

38. Tentukan seluruh fungsi $g:\mathbb R\to\mathbb R$ yang berkomutasi dengan $T_3(x)=x+3$. Berikan contoh bukan translasi.

39. Syarat apa agar fungsi konstan $C_7$ berkomutasi dengan $g:\mathbb R\to\mathbb R$? Berikan satu contoh fungsi nonkonstan dan satu contoh yang gagal.

40. Buktikan pemetaan yang berkomutasi dengan semua pemetaan $S\to S$ harus identitas jika $S$ tidak kosong.

## 9. Pembahasan latihan

1. Iterasi memberi $f^{\circ 0}(2)=2$ dan $f^{\circ 4}(2)=2-24=-22$. Pangkat empat dari nilainya memberi $(f(2))^4=(-4)^4=256$, karena perkalian nilai berbeda dari komposisi.

2. Rumus $x+7n$. Basis $n=0$ memberi $x$. Jika berlaku pada $n$, maka $f(x+7n)=x+7(n+1)$; selesai.

3. Pergeseran $A=(-3,2)$. Lima langkah $(4,-1)+5A=(-11,9)$. Tiga langkah balik $(4,-1)-3A=(13,-7)$.

4. Iterasi maju $x^{3^4}=x^{81}$, iterasi balik $\sqrt[9]{x}$. Karena $(-2)^9=-512$, nilai balik adalah $-2$.

5. Salah. Pada $x=0$, tiga keluaran berturut-turut 1, 2, 5, sedangkan dugaan memberi 1.

6. Syarat awal $x\ne-1$. Keluaran pertama tidak boleh $-1$; $1/(x+1)=-1$ memberi $x=-2$. Jadi domain real selain $-1,-2$; kedua nilai tidak dapat dipulihkan melalui penyederhanaan.

7. Tidak: misalnya $f(1)=-2$ keluar dari himpunan. Jika rumus dipakai sebagai aturan parsial dari $[0,\infty)$ ke real dan masukan berikutnya juga harus berada di domain, diperlukan $x-3\ge0$, yakni $x\ge3$. Jika juga mengharuskan keluaran kedua tetap nonnegatif, maka $x\ge6$.

8. Basis $n=0$ adalah identitas. Jika benar pada $n$, maka $(f^{\circ 2})^{\circ(n+1)}=f^{\circ 2n}\circ f^{\circ 2}=f^{\circ 2n+2}$ menurut hukum pangkat. Jadi benar melalui induksi.

9. Jumlahkan eksponen $8-12+3+4=3$. Hasil $f^{\circ 3}$.

10. Masukan $-1$ dan $1$ berkeluaran sama; keluaran negatif tak tercapai. Batasi domain dan kodomain menjadi $[0,\infty)$, sehingga inversnya akar pangkat empat utama.

11. Selesaikan $u=3x-8$ menjadi $x=(u+8)/3$. Substitusi kedua arah memberi identitas; $f^{-1}(19)=9$.

12. Dari $u=2x+3y,v=x+2y$, diperoleh $2v-u=y$, dan $x=2u-3v$. Jadi invers $(u,v)\mapsto(2u-3v,-u+2v)$. Substitusi keduanya mengembalikan $u,v$.

13. Jumlah kedua persamaan menghasilkan $x=(u+v)/7$. Lalu $y=v-2x=(5v-2u)/7$. Inversnya $((u+v)/7,(5v-2u)/7)$, terverifikasi melalui kedua komposisi.

14. Jika keduanya tidak nol, calon invers $(u/a,v/b)$ mengembalikan kedua koordinat. Bila $a=0$, titik $(0,0)$ dan $(1,0)$ berkeluaran sama; bila $b=0$, gunakan $(0,0),(0,1)$. Injektivitas gagal.

15. $f\circ g(x)=3x+2$. Calon invers $g^{-1}\circ f^{-1}(u)=(u-2)/3$, yang mengembalikan masukan kedua arah.

16. Pada komposisi dengan calon invers di kanan, pasangan $f_3,f_3^{-1}$ bersebelahan dan menjadi identitas; kemudian $f_2,f_2^{-1}$ dan $f_1,f_1^{-1}$. Arah terbalik membatalkan ketiga pasangan dalam urutan sebaliknya. Kedua hasil identitas, jadi calon benar.

17. Untuk setiap $x$, $h(f(x))=h(g(x))$; injektivitas memberi kesamaan keluaran $f,g$. Surjektivitas saja tidak cukup: ambil $h$ dari real ke $\{0\}$ konstan dan $f,g$ dua fungsi real yang berbeda.

18. Pencoretan dengan $f^{-1}$ dari persamaan pertama menghasilkan $f^{\circ 5}=I_S$. Dari pangkat 5 dan 7, FPB keduanya 1, sehingga $f=I_S$.

19. Persamaan $f^{\circ 4}=I_S$ menjamin invers $f^{\circ 3}$. Karena FPB(4,9)=1, pangkat identitas terjamin pada eksponen 1.

20. Eksponen $f$ menjadi $4-7=-3$ dan $g$ menjadi $-2+6=4$. Hasil $f^{\circ -3}\circ g^{\circ 4}$.

21. Jumlah eksponen $f=2+4=6$ dan $g=5-3-2=0$, sehingga hasil $f^{\circ 6}$.

22. $f$ memiliki eksponen $-9+5-2=-6$, dan $g$ memiliki $4+3=7$. Hasil $f^{\circ -6}\circ g^{\circ 7}$.

23. Eksponen $f=4-1-3=0$, $g=-5+2=-3$. Hasil $g^{\circ -3}$.

24. Komposisikan persamaan awal di kiri dengan $f^{-1}$, menghasilkan $g=f^{-1}\circ g\circ f$. Komposisikan di kanan dengan $f^{-1}$; hasil $g\circ f^{-1}=f^{-1}\circ g$.

25. Komposisi tiga involusi bijektif, jadi inversnya ialah $f_3\circ f_2\circ f_1$. Komposisikan di kiri; $h=f_3\circ f_2\circ f_1$. Urutan terbalik tidak boleh diabaikan.

26. Pangkat genap memberi identitas, sehingga 9. Pangkat negatif ganjil sama dengan $r$, sehingga $r(9)=-3$.

27. Kuadrat komposisi adalah identitas karena komutasi memperbolehkan $f,g$ dikelompokkan. Pangkat 8 genap memberi identitas; -7 ganjil memberi $f\circ g$.

28. Komposisi $f\circ g(x)=x-8$. Dua langkah menghasilkan $1-16=-15$. Bukan involusi; mereka tidak saling berkomutasi.

29. Dua langkah pada orbit titik ini kembali ke $y$, sehingga pangkat genap memberi $y$ dan pangkat ganjil memberi $H(y)$. Tidak disimpulkan bahwa seluruh fungsi involusi.

30. Keluaran pertama $H(y)$ tetap. Semua langkah setelah yang pertama menghasilkan $H(y)$, termasuk langkah 37.

31. Tetapkan $H(11)=11,H(17)=17,H(23)=23$. Gunakan tiga nilai yang diminta dan petakan seluruh masukan lain ke 11. Citra terdiri dari titik tetap, sehingga idempoten pada seluruh real.

32. Tetapkan $H(12)=12,H(30)=30$, nilai yang diminta, dan $H(x)=12$ untuk masukan lain. Keluaran semuanya titik tetap, sehingga $H\circ H=H$.

33. Ambil $k(x)=1$ jika $x=3$, dan 0 selainnya. Kuadrat nilai tidak berubah karena hanya 0 atau 1. Tetapi $k(k(3))=k(1)=0$ dan $k(3)=1$.

34. Seluruh unsur $S$ adalah citra. Karena citra fungsi idempoten terdiri dari titik tetap, setiap unsur tetap: $H=I_S$.

35. Periode a adalah 4 dan e adalah 2. Orde KPK(4,2)=4, karena empat langkah mengembalikan setiap unsur dan tidak ada eksponen positif lebih kecil yang menjadi kelipatan 4.

36. Tidak untuk 29, karena 29 tidak habis dibagi 6. Untuk 42, ya karena 42=7·6.

37. Titik 3 tidak periodik karena setelah langkah pertama tidak pernah kembali ke 3. Orbitnya mencapai titik tetap 0 setelah tiga langkah, sehingga ekor urutan berulang.

38. Tepat fungsi $g(x)=x+p(x)$ dengan $p(x+3)=p(x)$. Contoh $p(x)=\cos(2\pi x/3)$ tidak konstan dan memenuhi periode 3, sehingga $g$ merupakan contoh bukan translasi.

39. Tepat bila $g(7)=7$. Contoh $g(x)=14-x$ menetapkan 7. Fungsi $g(x)=x+4$ gagal karena $g(7)=11\ne7$.

40. Untuk setiap $a\in S$ pilih fungsi konstan $C_a$. Komutasi memberi $f(a)=a$. Karena setiap $a$ sembarang, $f=I_S$. Sebaliknya identitas berkomutasi dengan semua pemetaan.

## 10. Evaluasi mandiri

Target awal: 8 dari 10 jawaban benar, termasuk syarat domain dan pencoretan. Jelaskan alasan, bukan hanya nilai akhir.

1. Jelaskan arti $f^{\circ 0}$, $f^{\circ 2}$ dan $(f(x))^2$; kapan $f^{\circ 2}$ tersedia pada seluruh domain?

2. Pada real, $f(x)=x+5$. Hitung $f^{\circ 7}(-2)$, $f^{\circ -2}(12)$.

3. Untuk $f(x)=x^3$ pada real, hitung $f^{\circ 3}(2)$ sebagai pangkat 2 dan tulis $f^{\circ -3}(x)$.

4. Jika $f$ bijektif dan $f^{\circ 9}=f^{\circ 3}$, tentukan pangkat positif yang dijamin identitas. Jika juga $f^{\circ 10}=I_S$, pangkat positif berapa yang pasti identitas?

5. Dua bijeksi $f,g$ berkomutasi. Sederhanakan $f^{\circ -4}\circ g^{\circ 7}\circ f^{\circ 9}\circ g^{\circ -2}$.

6. Jika $H^{\circ 2}=H$, apakah $H^{\circ 0}=H$? Berikan noncontoh untuk klaim tersebut dan jelaskan kapan pangkat negatif ada.

7. Untuk $r(x)=20-x$, tentukan $r^{\circ -6}(3)$ dan $r^{\circ 7}(3)$.

8. Jika sebuah orbit titik berperiode 8 dan orde suatu pemetaan adalah 24, apakah $f^{\circ 16}(x)=x$ untuk titik itu? Apakah $f^{\circ 16}=I$ pada seluruh himpunan?

9. Berikan syarat lengkap agar $g$ berkomutasi dengan translasi $T_{-4}$, kemudian tentukan apakah $g(x)=x+\sin(\pi x/2)$ memenuhi syarat.

10. Jika fungsi $f$ berkomutasi dengan semua fungsi konstan pada real, buktikan bahwa ia identitas. Apakah harus diasumsikan bahwa f bijektif?

## 11. Pembahasan evaluasi dan audit sumber

1. $f^{\circ 0}=I_S$, $f^{\circ 2}=f\circ f$, sedangkan $(f(x))^2$ kuadrat satu nilai numerik. Jika $f:S\to S$, komposisi tersedia pada seluruh $S$; untuk fungsi umum, periksa bahwa setiap keluaran pertama berada di domain.

2. Pergeseran $x+5n$ memberi $33$ dan $2$.

3. $f^{\circ 3}(2)=2^{27}$; $f^{\circ -3}(x)=\sqrt[27]{x}$. Komposisi tiga tahap menaikkan pangkat ke $3^3$, dan tiga invers mengambil akar berpangkat sama.

4. Pencoretan memberi $f^{\circ 6}=I_S$. FPB(6,10)=2, sehingga $f^{\circ 2}=I_S$. Tidak terjamin bahwa $f$ sendiri identitas, sebab involusi tidak trivial memenuhi kedua kondisi.

5. $f^{\circ -4+9}\circ g^{\circ 7-2}=f^{\circ 5}\circ g^{\circ 5}$.

6. Tidak; pada real, fungsi konstan nol idempoten tetapi $H^{\circ 0}=I_{\mathbb R}\ne H$. Jika idempoten memiliki invers, pencoretan memberi $H=I_S$; hanya identitas idempoten yang memiliki pangkat negatif sebagai invers dua sisi.

7. $r$ involusi. Pangkat -6 genap memberi 3, sedangkan 7 ganjil memberi $r(3)=17$.

8. Ya untuk titik berperiode 8, sebab 8 membagi 16. Tidak untuk seluruh himpunan, karena orde 24 tidak membagi 16.

9. Tepat bila $g(x)=x+p(x)$ dengan $p(x-4)=p(x)$. Pada contoh, $\sin(\pi(x-4)/2)=\sin(\pi x/2-2\pi)=\sin(\pi x/2)$, sehingga memenuhi.

10. Untuk setiap $a$, $f\circ C_a=C_a\circ f$ mengharuskan $C_{f(a)}=C_a$, sehingga $f(a)=a$ untuk seluruh real. Jadi $f=I$ tanpa perlu asumsi bijektif.

### Catatan cakupan dan sumber

- PC01.27: definisi iterasi R1 §14.2 hlm. 353–356, contoh translasi real dan vektor serta pangkat ganjil, identitas pangkat nol dan invers, bukti hukum pangkat bulat lengkap. Keluarga latihan R1 hlm. 357–359 meliputi pencoretan, implikasi invers, dilatasi koordinat, dua sistem linear invers, persamaan pangkat, pengelompokan pangkat bijeksi komutatif, invers komposisi, dan pangkat involusi. Seluruh keluarga disajikan dengan contoh serta latihan orisinal. R4 masalah 11 (hlm. 50–51) membedakan iterasi di satu titik dari sifat global.
- PC01.28: involusi, idempotensi, titik tetap, periode minimal dan hubungan pembagi bersama; R1 §14.2 hlm. 357–359 dan R4 masalah 11,27 hlm. 50–51,53. Bukti persamaan komutasi universal dan pergeseran disajikan seluruhnya. Catatan terhadap pembacaan latihan 10 R1 menunjukkan pangkat ganjil hasil komposisi involusi komutatif sama dengan hasil komposisi, tidak selalu identitas.
- R1 teks lengkap seksi 14.2 yang relevan dibaca pada PDF hlm. 369–375 (halaman cetak 353–359). R4 pada tampilan Library PDF hlm. 69–72 (halaman cetak 50–53); nomor soal 11 dan 27 diperiksa langsung. Catatan fondasi geometri dan pemetaan Basic Math digunakan sebagai prasyarat, bukan penghitung cakupan baru.
- Soal-soal, contoh dan pembuktian ditulis baru. Soal terpilih bersumber dari keluarga keterampilan buku acuan, bukan reproduksi kumpulan soal sumber.

**Gerbang lanjut:** mampu membedakan komposisi dan perkalian nilai, menjelaskan domain tiap iterasi, membuktikan hukum pangkat dengan syarat invers tepat, serta menentukan kapan titik atau seluruh pemetaan kembali ke keadaan awal. Dapat pula membangun pemetaan idempoten dan menguji komutasi tanpa menebak dari beberapa contoh numerik.
