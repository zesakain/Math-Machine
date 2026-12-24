# Bab 3.2 D — Trinomial monik: pasangan jumlah dan hasil kali

> **Sumber utama:** Ellis–Burzynski (R2), *Elementary Algebra*, §6.7 hlm. 378–383 (PDF hlm. 386–391, hingga heading §6.8), jawaban relevan hlm. 406–407 (PDF hlm. 414–415). Seluruh teks dan jawaban terkait dibaca, hlm. 380–381, 383 dan 407 diperiksa visual. Kredit istilah pada H6, H24, H28–H31 di [register referensi](../../REFERENCES.md). Seluruh pembuktian, contoh, latihan, dan evaluasi di bawah disusun sendiri.

## 1. Masalah yang sesungguhnya: mencari dua angka, bukan menebak kurung

Di bagian sebelumnya kita telah membuktikan bahwa $x^2+12x+36$ merupakan kuadrat sempurna: $(x+6)^2$. Tetapi sekarang pertimbangkan ekspresi $x^2+13x+36$. Ujung-ujungnya masih sama, tetapi suku tengah telah berubah dari $12x$ menjadi $13x$. Pola kuadrat sempurna gagal, karena akar monomial ujung masing-masing $x$ dan $6$ membutuhkan suku tengah $2\cdot x\cdot6=12x$, bukan $13x$.

Apakah kita harus menyerah? Tidak. Kita justru dapat menanyakan bentuk yang lebih umum:

```math
P(x)=x^2+13x+36=(x+\Box)(x+\Box).
```

Mari isi lubang dengan dua bilangan $r$ dan $s$. Jika kita mengalikan $(x+r)(x+s)$, bagian $x^2$ berasal dari $x\cdot x$, bagian konstan dari $rs$, dan bagian tengah dari $xs+rx=(r+s)x$. Karena itu dua lubang harus memenuhi

```math
r+s=13,\qquad rs=36.
```

Pasangan 4 dan 9 memenuhi keduanya. Jadi

```math
x^2+13x+36=(x+4)(x+9).
```

Kita **tidak** harus menggunakan angka 6 hanya karena $36=6^2$. Kita harus memenuhi dua syarat sekaligus. Keduanya diturunkan dari perkalian, bukan dari hubungan yang kebetulan berlaku pada contoh tertentu.

**Tujuan:** mengenali koefisien utama satu; menurunkan syarat pasangan jumlah/produk; mencari pasangan secara terbatas dan sistematis; menangani semua kombinasi tanda dan nilai nol; mengeluarkan GCF, termasuk yang negatif dan sejenis; menerapkannya pada banyak peubah, pangkat lebih tinggi, atau ekspresi pengganti; serta jujur melaporkan batas faktorisasi integer dan rasional.

Kita juga akan menghubungkan ke review model nonmonik yang memerlukan pengelompokan, tanpa mendahului seluruh teori bagian berikutnya.

## 2. Bahasa: monik, koefisien utama, dan enumerasi

- *Monik* (*monic*) berasal dari unsur *mon-* (satu) dan akhiran adjektiva *-ic* (H31). Secara matematis, polinomial satu peubah adalah monik bila koefisien suku berderajat tertinggi adalah $1$. Ini tidak berarti semua koefisien sama dengan satu, tidak berarti hanya mempunyai satu suku, dan tidak berarti derajatnya satu. $x^5-4x^2+19$ monik, tetapi $2x^5-4x^2+19$ bukan. 
- *Koefisien utama* (*leading coefficient*): koefisien suku berpangkat tertinggi dalam polinomial menurut peubah yang ditetapkan; nama *leading* menggambarkan posisi depan setelah diurutkan berdasarkan pangkat menurun. Istilah *koefisien* dan *derajat* telah diperjelas di Bab 3.1 A. Dengan banyak peubah, tetapkan peubah utama atau urutan suku sebelum menamai koefisien utama. Pada $x^2-7xy+10y^2$ dipandang sebagai polinomial dalam $x$, koefisien utamanya 1 sedangkan koefisien lain melibatkan $y$.
- *Enumerasi* (*enumeration*) berasal dari Latin *enumerare*, menyebut satu per satu, terkait *numerus*, bilangan (H31). Di sini berarti membuat daftar kandidat yang lengkap, bukan hanya kandidat yang pertama terlintas.
- *Pasangan* berarti dua elemen, di sini bilangan $r,s$. Urutan keduanya tidak mengubah jumlah dan hasil kali; kita memilih mencatat pasangan tak berurutan untuk menghemat pemeriksaan.
- *Akar polinomial* adalah nilai yang membuat polinomial bernilai nol, berbeda dari akar utama $\sqrt{x}$ sebagai operasi numerik. Misalnya akar $x^2+13x+36$ adalah $-4$ dan $-9$. Ia disebut akar karena menjadi titik di mana polinomial memenuhi persamaan $P(x)=0$. Kedua arti dihubungkan oleh konteks, bukan harus selalu memuat simbol radikal. Istilah *akar* dan *faktor* digunakan lagi dari Bab 2.3 D dan 3.2 A–C.

**Epistemologi.** Definisi monik menetapkan kelas ekspresi. Aturan pasangan adalah teorema yang diturunkan dari distribusi. Pemilihan kandidat berdasarkan tanda berfungsi sebagai pengurangan ruang pencarian yang sah karena hukum tanda, bukan kebiasaan. Eksistensi pasangan berbeda dari cara mencarinya; mencari dalam daftar yang lengkap dapat membuktikan tidak ada pasangan di kelas tersebut. Namun kelas koefisien harus disebut. Istilah dan sejarah kata bukan bukti aljabar.

## 3. Menurunkan syarat perlu dan cukup

Ambil tiga bilangan real atau rasional $b,c,r$ sesuai kelas yang dibahas, serta $s$ dari kelas yang sama. Bentuk kuadrat monik satu peubah

```math
P(X)=X^2+bX+c.
```

Kita ingin produk dua faktor monik berderajat satu $(X+r)(X+s)$. Distribusi memberikan

```math
\begin{aligned}
(X+r)(X+s)
 &=X^2+Xs+rX+rs\\
 &=X^2+(r+s)X+rs.
\end{aligned}
```

Dua polinomial sama secara formal bila koefisien untuk setiap pangkat sama. Maka identitas tepat terjadi jika dan hanya jika

```math
\boxed{r+s=b,\qquad rs=c.}
```

- **Perlu:** bila hasil produk identik dengan $P$, koefisien $X$ dan konstanta harus memenuhi persamaan.
- **Cukup:** bila kedua persamaan dipenuhi, ekspansi langsung memberi $P$.

Tidak ada pilihan angka lain yang tersembunyi dalam metode ini. Catatan: produk dua faktor linear yang awalnya tidak monik juga dapat dinormalisasi menjadi bentuk tersebut dalam bilangan rasional/real, karena jika $(uX+v)(wX+z)$ mempunyai koefisien utama 1, $uw=1$ dengan $u,w\ne0$. Maka

```math
(uX+v)(wX+z)=uw(X+v/u)(X+z/w)=(X+v/u)(X+z/w).
```

Dalam koefisien bulat, $uw=1$ berarti keduanya $1$ atau keduanya $-1$; tanda terakhir dapat diserap tanpa merubah produk. Kita tidak perlu menebak koefisien pangkat satu pada masing-masing faktor, sebab monik memungkinkan normalisasi menjadi 1.

**Mengapa harus dua syarat?** Pada $X^2+17X+60$, pasangan 3 dan 20 memberi 60 tetapi jumlah 23, bukan 17. Pasangan 8 dan 9 memberi 17 tetapi produk 72, bukan 60. Pasangan 5 dan 12 cocok keduanya. Karena itu $(X+5)(X+12)$ benar. Menghafal perkalian bilangan saja tidak cukup; menghafal penjumlahan juga tidak cukup.

## 4. Membuat daftar lengkap pasangan integer

Khusus $c$ bulat tak nol, jika $rs=c$ dengan $r,s$ integer, keduanya tak nol. Setidaknya salah satu dari $|r|,|s|$ kurang dari atau sama dengan $\sqrt{|c|}$. Jika keduanya lebih besar, produk nilai mutlak akan lebih besar dari $|c|$, kontradiksi. Maka:

1. Ambil $N=|c|$.
2. Untuk $d=1,2,\ldots,\lfloor\sqrt N\rfloor$, periksa apakah $d$ membagi $N$.
3. Jika ya, catat pasangan besar $d$ dengan $N/d$. Gunakan tanda yang memenuhi $rs=c$.
4. Hitung jumlah tiap kandidat. Pilih yang jumlahnya $b$, atau simpulkan tidak ada pasangan integer setelah semua diperiksa.

Simbol $\lfloor z\rfloor$ berarti bilangan bulat terbesar yang tidak melebihi $z$ (fungsi bagian bulat bawah). Misalnya $\lfloor\sqrt{60}\rfloor=7$ karena $7^2<60<8^2$. Ini hanya batas pencarian yang diperlukan, bukan membatasi nilai semua faktor menjadi paling besar $7$.

Contoh $t^2+17t+60$: cukup periksa pembagi positif sampai 7; $1,2,3,4,5,6$ membagi 60, 7 tidak. Karena $c>0,b>0$, gunakan pasangan positif.

| Kandidat | Hasil kali | Jumlah | Tepat? |
|---|---:|---:|---|
| 1 dan 60 | 60 | 61 | tidak |
| 2 dan 30 | 60 | 32 | tidak |
| 3 dan 20 | 60 | 23 | tidak |
| 4 dan 15 | 60 | 19 | tidak |
| 5 dan 12 | 60 | 17 | ya |
| 6 dan 10 | 60 | 16 | tidak |

$(t+5)(t+12)$ benar. Daftar faktor berdasarkan bilangan prima juga dapat digunakan, tetapi batas akar memudahkan memastikan seluruh pasangan tercatat sekali. Untuk contoh dengan $c=1$ hanya $d=1$, sehingga pasangan $(1,1)$ atau $(-1,-1)$ tergantung tanda. Bila $N$ prima, pasangan nilai mutlak satu-satunya $(1,N)$.

Bila pasangan cocok, ia tunggal sebagai pasangan tak berurutan. Untuk membuktikannya dari teorema, asumsikan $(r,s)$ dan $(u,v)$ memenuhi jumlah/produk yang sama. Kedua faktor menghasilkan polinomial identik. Substitusikan $X=-r$ sehingga sisi pertama nol dan sisi kedua $(-r+u)(-r+v)=0$.

Hukum hasil kali nol pada real/rasional memberi $u=r$ atau $v=r$. Dari jumlah yang sama elemen lain harus $s$. Ini bukti tanpa menciptakan semua kandidat; pada kasus ulang $r=s$ kedua elemen sama.

## 5. Tanda: empat kasus dan kasus nol

**Tanda produk adalah informasi pertama; tanda jumlah menyempurnakannya.**

| Produk $c$ | Jumlah $b$ | Syarat tanda pasangan $r,s$ |
|---|---|---|
| $c>0$ | $b>0$ | keduanya positif |
| $c>0$ | $b<0$ | keduanya negatif |
| $c>0$ | $b=0$ | tidak ada pasangan real |
| $c<0$ | $b>0$ | berlainan tanda; yang positif bermagnitudo lebih besar |
| $c<0$ | $b<0$ | berlainan tanda; yang negatif bermagnitudo lebih besar |
| $c<0$ | $b=0$ | lawan tanda dengan magnitudo sama; integer hanya bila $-c$ kuadrat bulat |
| $c=0$ | sembarang $b$ | salah satu nol, lainnya $b$ |

Mengapa baris ketiga mustahil? Produk positif memerlukan kedua nilai nonnol bertanda sama. Bila dua bilangan positif ditambah, hasilnya positif; bila dua negatif ditambah, hasilnya negatif. Tidak bisa nol.

Contoh tanda positif bersama: $z^2+19z+84$. Pasangan positif $1,84$ berjumlah 85; $2,42$ berjumlah 44; $3,28$ berjumlah 31; $4,21$ berjumlah 25; $6,14$ berjumlah 20; $7,12$ berjumlah 19. Hasil $(z+7)(z+12)$.

Contoh tanda negatif bersama: $m^2-15m+54$. Nilai mutlak pasangan $6,9$ memberi jumlah magnitudo 15. Karena $b=-15$ dan $c=54>0$, keduanya negatif: $(m-6)(m-9)$. Jangan menukar salah satunya menjadi positif; produk akan negatif.

Contoh tanda berlawanan: $y^2-5y-84$. Pasangan magnitudo 7 dan 12 mempunyai selisih 5. Yang negatif harus lebih besar magnitudonya agar jumlah -5, sehingga $r=7$, $s=-12$. Hasil $(y+7)(y-12)$. Periksa perkalian: $y^2-12y+7y-84=y^2-5y-84$.

**Suku hilang.** Bila $c=0$, tidak perlu enumerasi pembagi nol (yang tak terbatas). Hukum hasil kali nol memberi langsung $r=0$ atau $s=0$, lainnya $b$. Misalnya $x^2-19x=x(x-19)$. Bila $b=c=0$, hasil $x\cdot x=x^2$.

Ini bukan trinomial tiga suku dalam bentuk baku, tetapi merupakan kasus batas rumus umum. Bila $b=0$ dan $c=-169$, pasangan harus $13,-13$ sehingga $u^2-169=(u+13)(u-13)$, konsisten dengan selisih kuadrat. Bila $c=+169$, tidak ada pasangan real yang berjumlah nol.

**Pasangan kembar.** $p^2-22p+121$ mempunyai $r=s=-11$: $(p-11)^2$. Pola kuadrat sempurna pada Bab 3.2 C adalah kasus khusus aturan pasangan, bukan metode terpisah tak terkait.

## 6. GCF dahulu, baru periksa bentuk sisa

Soal $18x^2-198x+504$ tidak monik. Cari GCF koefisien: $\operatorname{FPB}(18,198,504)=18$. Maka

```math
\begin{aligned}
18x^2-198x+504&=18(x^2-11x+28)\\
&=18(x-7)(x-4).
\end{aligned}
```

Pasangan $(-7,-4)$ mempunyai jumlah -11, produk 28. Faktor 18 harus tetap muncul di produk akhir; jika hilang, koefisien semuanya berubah.

Kadang GCF memasukkan pangkat peubah. $15u^5+120u^4-180u^3$ memiliki GCF $15u^3$:

```math
15u^3(u^2+8u-12).
```

Sekarang apakah pasangan dengan produk -12 dan jumlah 8 tersedia? Nilai mutlak pasangan $1,12$, $2,6$, $3,4$ mempunyai selisih 11, 4 dan 1. Tidak ada yang selisihnya 8. Artinya faktor monomial telah keluar, tetapi sisa tidak dapat diuraikan dengan pasangan integer. Jangan menciptakan $(u+6)(u-2)$: jumlahnya 4, bukan 8. Dalam real ada kemungkinan faktor dengan konstanta irasional; bagian berikut menjelaskan buktinya.

Contoh yang berhasil dengan GCF variabel: $14a^6-154a^5+420a^4$:

```math
=14a^4(a^2-11a+30)=14a^4(a-5)(a-6).
```

Pada kasus bertanda negatif, $-12x^5+48x^4+252x^3$:

```math
-12x^3(x^2-4x-21)=-12x^3(x-7)(x+3).
```

Tanda negatif di luar mengubah tanda semua suku dalam kelompok. Bila Anda menggunakan GCF positif $12x^3$, sisa berkoefisien utama $-1$; keluarkan $-1$ supaya menjadi monik. Kedua cara benar asalkan tanda dijaga.

Kadang sisa sesudah FPB bulat tidak monik. Untuk $6x^4-15x^3+36x^2$, keluarkan $3x^2$:

```math
6x^4-15x^3+36x^2=3x^2(2x^2-5x+12).
```

Koefisien utama sisa 2, bukan 1. Jangan memakai syarat $r+s=-5,rs=12$ langsung; asumsi metode belum dipenuhi. Jika membagi semua koefisien dengan 2 dalam rasional, akan muncul $-5/2$ dan 6, bukan dua angka sebelumnya.

Pada §9 kita bahkan membuktikan secara langsung bahwa sisa contoh ini tidak mempunyai faktor linear real. Tipe serupa berada pada latihan sumber §6.7 nomor 6.324; batas monik harus diperhatikan walaupun sumber memasukkannya di sini. Pembahasan metode sistematis nonmonik menyusul §6.8.

## 7. Banyak peubah, pangkat tinggi, dan ekspresi pengganti

Pada $x^2+11xy+18y^2$, pandang $A=x$ dan $B=y$. Pola umum

```math
\begin{aligned}
(A+rB)(A+sB)
 &=A^2+(r+s)AB+rsB^2.
\end{aligned}
```

Koefisien bagian tengah adalah 11 dan bagian akhir relatif terhadap $B^2$ adalah 18. Pasangan $(2,9)$ memberi $(x+2y)(x+9y)$. Tidak boleh menulis $(x+2)(x+9)y$, sebab pangkat $y$ berbeda.

Lebih tinggi: $p^6-5p^3q^2-24q^4$. Pilih $A=p^3,B=q^2$ sehingga $A^2=p^6$ dan $B^2=q^4$, $AB=p^3q^2$. Pasangan yang jumlahnya -5 dan produknya -24 adalah $3,-8$:

```math
p^6-5p^3q^2-24q^4=(p^3+3q^2)(p^3-8q^2).
```

Identitas tetap benar untuk seluruh nilai peubah. Jangan mengambil akar utama $p^6$ secara numerik; basis formal $p^3$ sudah benar setelah kuadrat.

Dengan GCF dan multi peubah: $-8a^5b^2+24a^4b^3+80a^3b^4=-8a^3b^2(a^2-3ab-10b^2)$. Ambil $A=a$, $B=b$, $r=2,s=-5$. Maka

```math
-8a^3b^2(a+2b)(a-5b).
```

Bahkan bila $A$ bukan monomial, produk sah: jika $A=u+v$, kita dapat mengubah $(u+v)^2+3(u+v)-40$ menjadi $[A+8][A-5]=(u+v+8)(u+v-5)$. Ini memerlukan pemahaman struktur dari Bab 3.1 D. Bila sudah diekspansi, usahakan membaca kelompok kembali: $u^2+2uv+v^2=(u+v)^2$.

**Penting.** Aturan pasangan untuk $A^2+bAB+cB^2$ memberikan identitas jika ditemukan pasangan. Bila tidak ditemukan pasangan bulat, itu membuktikan tidak ada faktor dalam bentuk khusus $(A+rB)(A+sB)$ dengan pasangan tersebut.

Bila $A,B$ ekspresi saling tergantung, mungkin ada bentuk lain. Contoh $A=w^2, B=1$, $A^2+4=w^4+4$ tidak memiliki pasangan real untuk $r+s=0$, $rs=4$, tetapi dapat diuraikan lewat identitas Bab 3.2 C. Jangan memindahkan klaim monoton/ketakteruraian dari simbol bebas ke ekspresi pengganti tanpa memeriksa syarat.

## 8. Jika enumerasi integer gagal: rasional dan real

Misalkan $X^2+3X-7$. Kandidat produk -7 hanya pasangan $(1,-7)$ atau $(-1,7)$, jumlahnya -6 atau 6. Tidak ada yang memberi 3. Maka tidak ada faktor linear integer.

Apakah mungkin terdapat pasangan rasional bukan integer? Untuk polinomial **monik dengan $b,c$ integer**, jawabannya tidak. Buktinya: bila $r=p/q$ adalah nilai rasional dalam bentuk paling sederhana dengan $q>0$, dan $(X+r)(X+s)=X^2+bX+c$, maka $X=-r$ akar. Substitusi:

```math
\frac{p^2}{q^2}-b\frac pq+c=0
\quad\Longrightarrow\quad
p^2-bpq+cq^2=0.
```

Sehingga $q$ membagi $p^2$. Karena FPB $p,q=1$, setiap faktor prima $q$ tidak membagi $p$ dan tidak mungkin membagi $p^2$; maka $q=1$. Jadi $r$ integer. Dari $s=b-r$ juga integer. Ini menjelaskan mengapa enumerasi semua pasangan integer sudah cukup untuk memutuskan keberadaan faktor linear rasional pada kasus monik integer. Bukti menggunakan keterbagian dan sifat prima; contoh saja tidak akan cukup.

Untuk koefisien rasional **yang sejak awal bukan integer**, pasangan juga dapat rasional. Contoh

```math
X^2+\frac{19}{12}X+\frac12
=(X+\frac13)(X+\frac32)?
```

Periksa sebelum menerima: $1/3+3/2=11/6$, bukan $19/12$. Pasangan itu salah, meskipun produk $1/2$. Pasangan $\frac43,\frac14$ juga memberi produk $1/3$, salah. Mari konstruksi contoh yang benar dan sederhana dari pasangan $3/4$ dan $5/6$:

```math
X^2+\frac{19}{12}X+\frac58=(X+\frac34)(X+\frac56).
```

Jumlahnya $9/12+10/12=19/12$, produknya $15/24=5/8$. Jika Anda mengalikan dua ruas dengan 24, diperoleh $24X^2+38X+15$ dengan faktor integer $(4X+3)(6X+5)$; ini menjembatani metode nonmonik. Soal koefisien rasional tidak boleh diuji hanya dengan daftar pembagi integer dari konstanta pecahan. Salah satu cara sah ialah membersihkan penyebut dan memeriksa kelas integer lewat metode nonmonik yang akan dipelajari.

Dalam real, tidak ada pasangan integer/rasional **belum tentu** tidak dapat difaktorkan. Perhatikan $X^2-2$: pasangan integer produk -2 memiliki jumlah $\pm1$, tidak 0, tetapi $(X+\sqrt2)(X-\sqrt2)$ sah dalam real. Untuk kuadrat monik umum, lengkapi kuadrat:

```math
X^2+bX+c=\left(X+\frac b2\right)^2+\left(c-\frac{b^2}{4}\right).
```

Identitas ini terbukti dengan ekspansi, dan $b,c$ diasumsikan real. Bila $c-b^2/4>0$, polinomial bernilai positif untuk semua real; setiap faktor linear real tak konstan mesti mempunyai akar, sehingga tidak mungkin terurai menjadi dua faktor berderajat positif dalam real.

Bila $c-b^2/4=0$, ia merupakan kuadrat sempurna. Bila $c-b^2/4<0$, tulis sebagai selisih kuadrat dengan basis $X+b/2$ dan $\sqrt{b^2/4-c}$; keduanya real. Pembuktian ini sebagai pendalaman dari identitas Bab 3.2 C, bukan kewajiban menghafal rumus akar umum sekarang.

Misalnya $X^2-8X+23=(X-4)^2+7$; selalu positif. Sisa dari GCF pada $5X^2-40X+115$ adalah polinomial itu. Karena itu $5(X^2-8X+23)$ sudah tidak terurai lebih lanjut menjadi faktor real nonkonstan. Sumber latihan 6.315 memberikan contoh dengan GCF serta sisa monik yang tidak mempunyai pasangan; jawaban berhenti setelah GCF. Kita dapat membedakan hal yang telah terbukti dari bentuk faktor yang kebetulan terlihat.

## 9. Review lintas materi dan jembatan nonmonik

**Review pengelompokan:** faktorkan $21ax-14ay+15bx-10by$.

```math
7a(3x-2y)+5b(3x-2y)=(7a+5b)(3x-2y).
```

**Review selisih dua kuadrat:** $18p^2-98=2(9p^2-49)=2(3p+7)(3p-7)$. Mengeluarkan GCF dahulu memperlihatkan pola kuadrat.

**Review yang mendahului metode berikutnya.** R2 latihan 6.329 mencantumkan referensi §6.6, namun ekspresi berupa trinomial nonmonik yang bukan kuadrat sempurna. Jawaban sumber berbentuk dua binomial berbeda. Kita tidak memaksakan rumus monik maupun konjugat. Gunakan contoh sendiri $6x^2+13x-5$; pecah tengah menjadi $15x-2x$ (jumlah 13):

```math
\begin{aligned}
6x^2+13x-5
 &=6x^2+15x-2x-5\\
 &=3x(2x+5)-1(2x+5)\\
 &=(3x-1)(2x+5).
\end{aligned}
```

Perkalian $6x^2+15x-2x-5$ memverifikasi jawaban. Bagaimana menemukan pembagian 15 dan -2 secara sistematis? Karena $15(-2)=-30=6(-5)$, ada pola baru; Bab 3.2 E membahas metode umum §6.8. Di sini kita hanya menunjukkan jembatan pengelompokan agar review tidak terlewat.

Sisa nonmonik yang tidak terurai tadi:

```math
2x^2-5x+12=\frac{(4x-5)^2+71}{8}>0.
```

Bukti dengan mengembangkan: pembilang $16x^2-40x+25+71=16x^2-40x+96$. Setelah dibagi 8, hasilnya benar. Karena tidak pernah nol, tidak memiliki faktor linear real. Artinya pada $3x^2(2x^2-5x+12)$, setelah mengeluarkan faktor monomial, sisa tidak bisa lagi menjadi produk dua faktor real nonkonstan, bukan sekadar karena metode monik tidak cocok.

**Peta keputusan.** Pertama bentuk baku; kedua klasifikasi koefisien dan GCF; ketiga periksa bentuk sisa. Bila monik integer, enumerasi pasangan melalui produk dan jumlah. Bila sisa tidak monik, gunakan pengelompokan yang sah jika tersedia dan tunggu metode umum.

Bila faktor ditemukan, ekspansi kembali; bila tidak ada pasangan, sebut kelas dan batas kesimpulan. Bila diperlukan bukti real, gunakan kelengkapan kuadrat. Ini membedakan strategi pencarian, justifikasi, dan cakupan metode.

## 10. Latihan bertingkat

Kerjakan dengan menunjukkan GCF bila ada, kelas koefisien, hasil kali dan jumlah yang diminta, pasangan angka atau bukti kegagalan, serta produk yang diperiksa melalui ekspansi. Nomor 1–40 variasi tanda dan kasus batas, 41–76 GCF, banyak peubah dan substitusi bentuk, 77–90 kegagalan pasangan integer, 91–94 pasangan rasional, 95–112 konsep, bukti dan review lintas materi.

Untuk tiap keluarga, coba sedikitnya tiga soal sebelum membuka pembahasan; latihan lengkap tersedia jika ingin melatih kecepatan setelah menguasai alasan.

1. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} + 11 x + 18$.
2. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $y^{2} + 14 y + 33$.
3. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{2} + 11 a + 28$.
4. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $b^{2} + 14 b + 45$.
5. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $m^{2} + 17 m + 66$.
6. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $n^{2} + 20 n + 91$.
7. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $p^{2} + 17 p + 72$.
8. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $q^{2} + 17 q + 42$.
9. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $u^{2} + 17 u + 30$.
10. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $v^{2} + 17 v + 52$.
11. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} - 12 x + 27$.
12. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $y^{2} - 15 y + 44$.
13. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{2} - 15 a + 26$.
14. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $b^{2} - 13 b + 42$.
15. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $m^{2} - 17 m + 60$.
16. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $n^{2} - 22 n + 105$.
17. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $p^{2} - 19 p + 88$.
18. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $q^{2} - 17 q + 42$.
19. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $u^{2} - 21 u + 68$.
20. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $v^{2} - 18 v + 65$.
21. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} + 5 x - 36$.
22. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $y^{2} + 7 y - 60$.
23. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{2} - 10 a - 39$.
24. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $b^{2} + 4 b - 77$.
25. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $m^{2} - 9 m - 70$.
26. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $n^{2} + 13 n - 30$.
27. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $p^{2} - 3 p - 70$.
28. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $q^{2} + 14 q - 95$.
29. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $u^{2} - 9 u - 136$.
30. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $v^{2} - 7 v - 44$.
31. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} - 36$.
32. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $y^{2} - 81$.
33. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{2} + 16 a + 64$.
34. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $b^{2} - 14 b + 49$.
35. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $m^{2} + 11 m$.
36. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $n^{2} - 13 n$.
37. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $p^{2}$.
38. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $q^{2} - 14 q - 15$.
39. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $u^{2} - 19 u + 18$.
40. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $v^{2} + 24 v + 23$.
41. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $7 x^{2} + 77 x + 168$.
42. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $11 y^{2} - 143 y + 396$.
43. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $6 a^{2} - 36 a - 330$.
44. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $- 5 b^{2} - 55 b + 130$.
45. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $8 x^{3} + 104 x^{2} + 288 x$.
46. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $3 y^{4} - 51 y^{3} + 198 y^{2}$.
47. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $2 a^{5} + 22 a^{4} - 84 a^{3}$.
48. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $- 7 b^{6} - 21 b^{5} + 280 b^{4}$.
49. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $9 m n^{2} p^{2} + 144 m n^{2} p + 495 m n^{2}$.
50. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $12 m^{2} p^{2} q - 108 m p^{2} q - 624 p^{2} q$.
51. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $- 3 a^{2} x^{3} y - 6 a x^{3} y + 189 x^{3} y$.
52. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $10 u^{2} v^{3} w^{2} - 110 u^{2} v^{3} w - 800 u^{2} v^{3}$.
53. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $7 a b c^{2} - 140 a b c + 357 a b$.
54. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} + 11 x y + 28 y^{2}$.
55. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{2} + 4 a b - 45 b^{2}$.
56. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $m^{2} - 17 m n + 52 n^{2}$.
57. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $p^{2} - 3 p q - 88 q^{2}$.
58. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{4} + 13 x^{2} y^{3} + 30 y^{6}$.
59. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{6} + a^{3} b^{2} - 42 b^{4}$.
60. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $p^{8} - 14 p^{4} q^{5} + 33 q^{10}$.
61. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $5 x^{4} y - 35 x^{3} y^{2} - 90 x^{2} y^{3}$.
62. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $- 6 a^{5} b + 30 a^{4} b^{2} + 216 a^{3} b^{3}$.
63. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $7 m^{2} p q^{2} - 77 m n p q^{2} + 168 n^{2} p q^{2}$.
64. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $4 a^{6} x^{2} + 28 a^{5} x^{2} - 240 a^{4} x^{2}$.
65. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $- 8 n^{3} y^{3} - 48 n^{2} y^{3} + 728 n y^{3}$.
66. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $u^{4} + 2 u^{2} v + 13 u^{2} + v^{2} + 13 v + 22$.
67. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} + 2 x y + 3 x + y^{2} + 3 y - 40$.
68. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{2} + 2 a b + a c + b^{2} + b c - 6 c^{2}$.
69. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $2 m^{4} - 72 m^{2} n^{2}$.
70. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $- 7 a^{2} x + 126 a b x - 567 b^{2} x$.
71. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $3 p^{3} q - 42 p^{2} q$.
72. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $2 y^{7} + 18 y^{6}$.
73. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} + 8 x y$.
74. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $u^{2} + 6 u v + 9 v^{2}$.
75. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{4} - 18 a^{2} b^{3} + 81 b^{6}$.
76. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $m^{4} - 9 n^{2}$.
77. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $x^{2} + 2 x + 7$.
78. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $y^{2} - 4 y + 9$.
79. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $a^{2} + 4 a - 7$.
80. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $b^{2} - 3 b - 5$.
81. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $m^{2} + 5$.
82. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $n^{2} + 5 n + 11$.
83. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $u^{2} - 7 u + 17$.
84. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $6 x^{2} - 48 x + 114$.
85. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $3 n^{2} y^{2} + 9 n y^{2} - 33 y^{2}$.
86. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $- 5 a^{5} b + 20 a^{4} b^{2} - 35 a^{3} b^{3}$.
87. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $4 a^{6} x^{2} - 40 a^{5} x^{2} + 116 a^{4} x^{2}$.
88. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $p^{2} + 3 q^{2}$.
89. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $x^{4} + 3 x^{2} y + 5 y^{2}$.
90. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $7 p^{2} q^{3} + 70 p q^{3} + 217 q^{3}$.
91. Faktorkan dalam kelas rasional: $x^{2} + \frac{23 x}{12} + \frac{5}{6}$.
92. Faktorkan dalam kelas rasional: $y^{2} + \frac{y}{10} - \frac{21}{10}$.
93. Faktorkan dalam kelas rasional: $a^{2} - \frac{22 a b}{15} + \frac{8 b^{2}}{15}$.
94. Faktorkan dalam kelas rasional: $p^{2} - \frac{2 p q}{7} - \frac{15 q^{2}}{49}$.
95. Sebutkan koefisien utama dan apakah monik: $-7x^3+4x^2+2$.
96. Apakah $x^4-9x^2+17$ monik? Apakah derajatnya dua?
97. Enumerasikan seluruh pasangan nilai mutlak dengan produk 72, tanpa pengulangan urutan.
98. Cari pasangan bilangan bulat dengan jumlah −17 dan hasil kali +72.
99. Cari pasangan integer berproduk −84 dan berjumlah 17. Bila tidak ada, tunjukkan seluruh selisih magnitudo.
100. Mengapa tidak mungkin $r+s=0$ dan $rs=144$ untuk real?
101. Temukan $r,s$ jika $r+s=-19,rs=0$. Faktorkan polinomial terkait.
102. Dengan kondisi $r+s=0$ dan $rs=-18$, apakah ada pasangan integer? Tuliskan pasangan real.
103. Tunjukkan bahwa $X^2+2X-13$ tidak memiliki faktor linear rasional, tetapi dapat difaktorkan dalam real.
104. Buktikan bahwa $X^2-10X+29$ tidak memiliki faktor linear real.
105. Sederhanakan suku sejenis, lalu faktorkan $x^2+7x-2+6x+38$.
106. Faktorkan nilai berpangkat: $7p^5q^2+84p^4q^2+245p^3q^2$.
107. Bentuk $8x^4-36x^3+72x^2$; keluarkan GCF, periksa apakah sisa monik dan apakah mempunyai faktor linear real.
108. Review pengelompokan: faktorkan $24mx+18my-20nx-15ny$.
109. Review selisih dua kuadrat: faktorkan $32a^2-98b^2$.
110. Review jembatan nonmonik: bagi suku tengah $10x^2+7x-12$ menjadi dua, lalu kelompokkan.
111. Tuliskan pasangan tidak berurutan untuk $r+s=-18, rs=81$, dan jelaskan keunikannya.
112. Apakah $w^4+4$ tak teruraikan karena pola monik dalam $A=w^2$ tidak menerima pasangan real?

## 11. Pembahasan latihan

Setiap pasangan menghasilkan identitas tepat melalui teorema jumlah/produk. Untuk kasus nol, faktor $A$ juga merupakan faktor monomial bersama dan dapat ditarik terlebih dahulu; penulisan sebagai dua faktor linear ekuivalen. Pada bagian kegagalan kita mencantumkan semua jumlah yang mungkin dari pasangan bertanda untuk produk tertentu, bukan hanya satu percobaan gagal. Bila tanda luar negatif atau faktor berupa peubah, simpan pada setiap langkah. 

1. Pada bentuk $A^2+(11)AB+(18)B^2$, ambil $A=x$, $B=1$. Pasangan $(2,9)$ memiliki jumlah $11$ dan hasil kali $18$. Hasil $\left(x + 2\right)\left(x + 9\right)$.
2. Pada bentuk $A^2+(14)AB+(33)B^2$, ambil $A=y$, $B=1$. Pasangan $(3,11)$ memiliki jumlah $14$ dan hasil kali $33$. Hasil $\left(y + 3\right)\left(y + 11\right)$.
3. Pada bentuk $A^2+(11)AB+(28)B^2$, ambil $A=a$, $B=1$. Pasangan $(4,7)$ memiliki jumlah $11$ dan hasil kali $28$. Hasil $\left(a + 4\right)\left(a + 7\right)$.
4. Pada bentuk $A^2+(14)AB+(45)B^2$, ambil $A=b$, $B=1$. Pasangan $(5,9)$ memiliki jumlah $14$ dan hasil kali $45$. Hasil $\left(b + 5\right)\left(b + 9\right)$.
5. Pada bentuk $A^2+(17)AB+(66)B^2$, ambil $A=m$, $B=1$. Pasangan $(6,11)$ memiliki jumlah $17$ dan hasil kali $66$. Hasil $\left(m + 6\right)\left(m + 11\right)$.
6. Pada bentuk $A^2+(20)AB+(91)B^2$, ambil $A=n$, $B=1$. Pasangan $(7,13)$ memiliki jumlah $20$ dan hasil kali $91$. Hasil $\left(n + 7\right)\left(n + 13\right)$.
7. Pada bentuk $A^2+(17)AB+(72)B^2$, ambil $A=p$, $B=1$. Pasangan $(8,9)$ memiliki jumlah $17$ dan hasil kali $72$. Hasil $\left(p + 8\right)\left(p + 9\right)$.
8. Pada bentuk $A^2+(17)AB+(42)B^2$, ambil $A=q$, $B=1$. Pasangan $(3,14)$ memiliki jumlah $17$ dan hasil kali $42$. Hasil $\left(q + 3\right)\left(q + 14\right)$.
9. Pada bentuk $A^2+(17)AB+(30)B^2$, ambil $A=u$, $B=1$. Pasangan $(2,15)$ memiliki jumlah $17$ dan hasil kali $30$. Hasil $\left(u + 2\right)\left(u + 15\right)$.
10. Pada bentuk $A^2+(17)AB+(52)B^2$, ambil $A=v$, $B=1$. Pasangan $(4,13)$ memiliki jumlah $17$ dan hasil kali $52$. Hasil $\left(v + 4\right)\left(v + 13\right)$.
11. Pada bentuk $A^2+(-12)AB+(27)B^2$, ambil $A=x$, $B=1$. Pasangan $(-3,-9)$ memiliki jumlah $-12$ dan hasil kali $27$. Hasil $\left(x - 3\right)\left(x - 9\right)$.
12. Pada bentuk $A^2+(-15)AB+(44)B^2$, ambil $A=y$, $B=1$. Pasangan $(-4,-11)$ memiliki jumlah $-15$ dan hasil kali $44$. Hasil $\left(y - 4\right)\left(y - 11\right)$.
13. Pada bentuk $A^2+(-15)AB+(26)B^2$, ambil $A=a$, $B=1$. Pasangan $(-2,-13)$ memiliki jumlah $-15$ dan hasil kali $26$. Hasil $\left(a - 2\right)\left(a - 13\right)$.
14. Pada bentuk $A^2+(-13)AB+(42)B^2$, ambil $A=b$, $B=1$. Pasangan $(-6,-7)$ memiliki jumlah $-13$ dan hasil kali $42$. Hasil $\left(b - 6\right)\left(b - 7\right)$.
15. Pada bentuk $A^2+(-17)AB+(60)B^2$, ambil $A=m$, $B=1$. Pasangan $(-5,-12)$ memiliki jumlah $-17$ dan hasil kali $60$. Hasil $\left(m - 5\right)\left(m - 12\right)$.
16. Pada bentuk $A^2+(-22)AB+(105)B^2$, ambil $A=n$, $B=1$. Pasangan $(-7,-15)$ memiliki jumlah $-22$ dan hasil kali $105$. Hasil $\left(n - 7\right)\left(n - 15\right)$.
17. Pada bentuk $A^2+(-19)AB+(88)B^2$, ambil $A=p$, $B=1$. Pasangan $(-8,-11)$ memiliki jumlah $-19$ dan hasil kali $88$. Hasil $\left(p - 8\right)\left(p - 11\right)$.
18. Pada bentuk $A^2+(-17)AB+(42)B^2$, ambil $A=q$, $B=1$. Pasangan $(-3,-14)$ memiliki jumlah $-17$ dan hasil kali $42$. Hasil $\left(q - 3\right)\left(q - 14\right)$.
19. Pada bentuk $A^2+(-21)AB+(68)B^2$, ambil $A=u$, $B=1$. Pasangan $(-4,-17)$ memiliki jumlah $-21$ dan hasil kali $68$. Hasil $\left(u - 4\right)\left(u - 17\right)$.
20. Pada bentuk $A^2+(-18)AB+(65)B^2$, ambil $A=v$, $B=1$. Pasangan $(-5,-13)$ memiliki jumlah $-18$ dan hasil kali $65$. Hasil $\left(v - 5\right)\left(v - 13\right)$.
21. Pada bentuk $A^2+(5)AB+(-36)B^2$, ambil $A=x$, $B=1$. Pasangan $(9,-4)$ memiliki jumlah $5$ dan hasil kali $-36$. Hasil $\left(x + 9\right)\left(x - 4\right)$.
22. Pada bentuk $A^2+(7)AB+(-60)B^2$, ambil $A=y$, $B=1$. Pasangan $(12,-5)$ memiliki jumlah $7$ dan hasil kali $-60$. Hasil $\left(y + 12\right)\left(y - 5\right)$.
23. Pada bentuk $A^2+(-10)AB+(-39)B^2$, ambil $A=a$, $B=1$. Pasangan $(-13,3)$ memiliki jumlah $-10$ dan hasil kali $-39$. Hasil $\left(a - 13\right)\left(a + 3\right)$.
24. Pada bentuk $A^2+(4)AB+(-77)B^2$, ambil $A=b$, $B=1$. Pasangan $(11,-7)$ memiliki jumlah $4$ dan hasil kali $-77$. Hasil $\left(b + 11\right)\left(b - 7\right)$.
25. Pada bentuk $A^2+(-9)AB+(-70)B^2$, ambil $A=m$, $B=1$. Pasangan $(-14,5)$ memiliki jumlah $-9$ dan hasil kali $-70$. Hasil $\left(m - 14\right)\left(m + 5\right)$.
26. Pada bentuk $A^2+(13)AB+(-30)B^2$, ambil $A=n$, $B=1$. Pasangan $(15,-2)$ memiliki jumlah $13$ dan hasil kali $-30$. Hasil $\left(n + 15\right)\left(n - 2\right)$.
27. Pada bentuk $A^2+(-3)AB+(-70)B^2$, ambil $A=p$, $B=1$. Pasangan $(7,-10)$ memiliki jumlah $-3$ dan hasil kali $-70$. Hasil $\left(p + 7\right)\left(p - 10\right)$.
28. Pada bentuk $A^2+(14)AB+(-95)B^2$, ambil $A=q$, $B=1$. Pasangan $(-5,19)$ memiliki jumlah $14$ dan hasil kali $-95$. Hasil $\left(q - 5\right)\left(q + 19\right)$.
29. Pada bentuk $A^2+(-9)AB+(-136)B^2$, ambil $A=u$, $B=1$. Pasangan $(8,-17)$ memiliki jumlah $-9$ dan hasil kali $-136$. Hasil $\left(u + 8\right)\left(u - 17\right)$.
30. Pada bentuk $A^2+(-7)AB+(-44)B^2$, ambil $A=v$, $B=1$. Pasangan $(-11,4)$ memiliki jumlah $-7$ dan hasil kali $-44$. Hasil $\left(v - 11\right)\left(v + 4\right)$.
31. Pada bentuk $A^2+(0)AB+(-36)B^2$, ambil $A=x$, $B=1$. Pasangan $(6,-6)$ memiliki jumlah $0$ dan hasil kali $-36$. Hasil $\left(x + 6\right)\left(x - 6\right)$.
32. Pada bentuk $A^2+(0)AB+(-81)B^2$, ambil $A=y$, $B=1$. Pasangan $(9,-9)$ memiliki jumlah $0$ dan hasil kali $-81$. Hasil $\left(y + 9\right)\left(y - 9\right)$.
33. Pada bentuk $A^2+(16)AB+(64)B^2$, ambil $A=a$, $B=1$. Pasangan $(8,8)$ memiliki jumlah $16$ dan hasil kali $64$. Hasil $\left(a + 8\right)\left(a + 8\right)$.
34. Pada bentuk $A^2+(-14)AB+(49)B^2$, ambil $A=b$, $B=1$. Pasangan $(-7,-7)$ memiliki jumlah $-14$ dan hasil kali $49$. Hasil $\left(b - 7\right)\left(b - 7\right)$.
35. Pada bentuk $A^2+(11)AB+(0)B^2$, ambil $A=m$, $B=1$. Pasangan $(0,11)$ memiliki jumlah $11$ dan hasil kali $0$. Hasil $\left(m\right)\left(m + 11\right)$.
36. Pada bentuk $A^2+(-13)AB+(0)B^2$, ambil $A=n$, $B=1$. Pasangan $(-13,0)$ memiliki jumlah $-13$ dan hasil kali $0$. Hasil $\left(n - 13\right)\left(n\right)$.
37. Pada bentuk $A^2+(0)AB+(0)B^2$, ambil $A=p$, $B=1$. Pasangan $(0,0)$ memiliki jumlah $0$ dan hasil kali $0$. Hasil $\left(p\right)\left(p\right)$.
38. Pada bentuk $A^2+(-14)AB+(-15)B^2$, ambil $A=q$, $B=1$. Pasangan $(1,-15)$ memiliki jumlah $-14$ dan hasil kali $-15$. Hasil $\left(q + 1\right)\left(q - 15\right)$.
39. Pada bentuk $A^2+(-19)AB+(18)B^2$, ambil $A=u$, $B=1$. Pasangan $(-1,-18)$ memiliki jumlah $-19$ dan hasil kali $18$. Hasil $\left(u - 1\right)\left(u - 18\right)$.
40. Pada bentuk $A^2+(24)AB+(23)B^2$, ambil $A=v$, $B=1$. Pasangan $(1,23)$ memiliki jumlah $24$ dan hasil kali $23$. Hasil $\left(v + 1\right)\left(v + 23\right)$.
41. $D=7$ (faktor luar); sisa $x^{2} + 11 x + 24$. Pada bentuk $A^2+(11)AB+(24)B^2$, ambil $A=x$, $B=1$. Pasangan $(3,8)$ memiliki jumlah $11$ dan hasil kali $24$. Hasil $7\left(x + 3\right)\left(x + 8\right)$.
42. $D=11$ (faktor luar); sisa $y^{2} - 13 y + 36$. Pada bentuk $A^2+(-13)AB+(36)B^2$, ambil $A=y$, $B=1$. Pasangan $(-4,-9)$ memiliki jumlah $-13$ dan hasil kali $36$. Hasil $11\left(y - 4\right)\left(y - 9\right)$.
43. $D=6$ (faktor luar); sisa $a^{2} - 6 a - 55$. Pada bentuk $A^2+(-6)AB+(-55)B^2$, ambil $A=a$, $B=1$. Pasangan $(5,-11)$ memiliki jumlah $-6$ dan hasil kali $-55$. Hasil $6\left(a + 5\right)\left(a - 11\right)$.
44. $D=-5$ (faktor luar); sisa $b^{2} + 11 b - 26$. Pada bentuk $A^2+(11)AB+(-26)B^2$, ambil $A=b$, $B=1$. Pasangan $(-2,13)$ memiliki jumlah $11$ dan hasil kali $-26$. Hasil $-5\left(b - 2\right)\left(b + 13\right)$.
45. $D=8 x$ (faktor luar); sisa $x^{2} + 13 x + 36$. Pada bentuk $A^2+(13)AB+(36)B^2$, ambil $A=x$, $B=1$. Pasangan $(4,9)$ memiliki jumlah $13$ dan hasil kali $36$. Hasil $8 x\left(x + 4\right)\left(x + 9\right)$.
46. $D=3 y^{2}$ (faktor luar); sisa $y^{2} - 17 y + 66$. Pada bentuk $A^2+(-17)AB+(66)B^2$, ambil $A=y$, $B=1$. Pasangan $(-6,-11)$ memiliki jumlah $-17$ dan hasil kali $66$. Hasil $3 y^{2}\left(y - 6\right)\left(y - 11\right)$.
47. $D=2 a^{3}$ (faktor luar); sisa $a^{2} + 11 a - 42$. Pada bentuk $A^2+(11)AB+(-42)B^2$, ambil $A=a$, $B=1$. Pasangan $(-3,14)$ memiliki jumlah $11$ dan hasil kali $-42$. Hasil $2 a^{3}\left(a - 3\right)\left(a + 14\right)$.
48. $D=- 7 b^{4}$ (faktor luar); sisa $b^{2} + 3 b - 40$. Pada bentuk $A^2+(3)AB+(-40)B^2$, ambil $A=b$, $B=1$. Pasangan $(8,-5)$ memiliki jumlah $3$ dan hasil kali $-40$. Hasil $- 7 b^{4}\left(b + 8\right)\left(b - 5\right)$.
49. $D=9 m n^{2}$ (faktor luar); sisa $p^{2} + 16 p + 55$. Pada bentuk $A^2+(16)AB+(55)B^2$, ambil $A=p$, $B=1$. Pasangan $(11,5)$ memiliki jumlah $16$ dan hasil kali $55$. Hasil $9 m n^{2}\left(p + 11\right)\left(p + 5\right)$.
50. $D=12 p^{2} q$ (faktor luar); sisa $m^{2} - 9 m - 52$. Pada bentuk $A^2+(-9)AB+(-52)B^2$, ambil $A=m$, $B=1$. Pasangan $(-13,4)$ memiliki jumlah $-9$ dan hasil kali $-52$. Hasil $12 p^{2} q\left(m - 13\right)\left(m + 4\right)$.
51. $D=- 3 x^{3} y$ (faktor luar); sisa $a^{2} + 2 a - 63$. Pada bentuk $A^2+(2)AB+(-63)B^2$, ambil $A=a$, $B=1$. Pasangan $(9,-7)$ memiliki jumlah $2$ dan hasil kali $-63$. Hasil $- 3 x^{3} y\left(a + 9\right)\left(a - 7\right)$.
52. $D=10 u^{2} v^{3}$ (faktor luar); sisa $w^{2} - 11 w - 80$. Pada bentuk $A^2+(-11)AB+(-80)B^2$, ambil $A=w$, $B=1$. Pasangan $(5,-16)$ memiliki jumlah $-11$ dan hasil kali $-80$. Hasil $10 u^{2} v^{3}\left(w + 5\right)\left(w - 16\right)$.
53. $D=7 a b$ (faktor luar); sisa $c^{2} - 20 c + 51$. Pada bentuk $A^2+(-20)AB+(51)B^2$, ambil $A=c$, $B=1$. Pasangan $(-3,-17)$ memiliki jumlah $-20$ dan hasil kali $51$. Hasil $7 a b\left(c - 3\right)\left(c - 17\right)$.
54. Pada bentuk $A^2+(11)AB+(28)B^2$, ambil $A=x$, $B=y$. Pasangan $(4,7)$ memiliki jumlah $11$ dan hasil kali $28$. Hasil $\left(x + 4 y\right)\left(x + 7 y\right)$.
55. Pada bentuk $A^2+(4)AB+(-45)B^2$, ambil $A=a$, $B=b$. Pasangan $(-5,9)$ memiliki jumlah $4$ dan hasil kali $-45$. Hasil $\left(a - 5 b\right)\left(a + 9 b\right)$.
56. Pada bentuk $A^2+(-17)AB+(52)B^2$, ambil $A=m$, $B=n$. Pasangan $(-4,-13)$ memiliki jumlah $-17$ dan hasil kali $52$. Hasil $\left(m - 4 n\right)\left(m - 13 n\right)$.
57. Pada bentuk $A^2+(-3)AB+(-88)B^2$, ambil $A=p$, $B=q$. Pasangan $(8,-11)$ memiliki jumlah $-3$ dan hasil kali $-88$. Hasil $\left(p + 8 q\right)\left(p - 11 q\right)$.
58. Pada bentuk $A^2+(13)AB+(30)B^2$, ambil $A=x^{2}$, $B=y^{3}$. Pasangan $(3,10)$ memiliki jumlah $13$ dan hasil kali $30$. Hasil $\left(x^{2} + 3 y^{3}\right)\left(x^{2} + 10 y^{3}\right)$.
59. Pada bentuk $A^2+(1)AB+(-42)B^2$, ambil $A=a^{3}$, $B=b^{2}$. Pasangan $(-6,7)$ memiliki jumlah $1$ dan hasil kali $-42$. Hasil $\left(a^{3} - 6 b^{2}\right)\left(a^{3} + 7 b^{2}\right)$.
60. Pada bentuk $A^2+(-14)AB+(33)B^2$, ambil $A=p^{4}$, $B=q^{5}$. Pasangan $(-3,-11)$ memiliki jumlah $-14$ dan hasil kali $33$. Hasil $\left(p^{4} - 3 q^{5}\right)\left(p^{4} - 11 q^{5}\right)$.
61. $D=5 x^{2} y$ (faktor luar); sisa $x^{2} - 7 x y - 18 y^{2}$. Pada bentuk $A^2+(-7)AB+(-18)B^2$, ambil $A=x$, $B=y$. Pasangan $(2,-9)$ memiliki jumlah $-7$ dan hasil kali $-18$. Hasil $5 x^{2} y\left(x + 2 y\right)\left(x - 9 y\right)$.
62. $D=- 6 a^{3} b$ (faktor luar); sisa $a^{2} - 5 a b - 36 b^{2}$. Pada bentuk $A^2+(-5)AB+(-36)B^2$, ambil $A=a$, $B=b$. Pasangan $(4,-9)$ memiliki jumlah $-5$ dan hasil kali $-36$. Hasil $- 6 a^{3} b\left(a + 4 b\right)\left(a - 9 b\right)$.
63. $D=7 p q^{2}$ (faktor luar); sisa $m^{2} - 11 m n + 24 n^{2}$. Pada bentuk $A^2+(-11)AB+(24)B^2$, ambil $A=m$, $B=n$. Pasangan $(-3,-8)$ memiliki jumlah $-11$ dan hasil kali $24$. Hasil $7 p q^{2}\left(m - 3 n\right)\left(m - 8 n\right)$.
64. $D=4 a^{4} x^{2}$ (faktor luar); sisa $a^{2} + 7 a - 60$. Pada bentuk $A^2+(7)AB+(-60)B^2$, ambil $A=a$, $B=1$. Pasangan $(12,-5)$ memiliki jumlah $7$ dan hasil kali $-60$. Hasil $4 a^{4} x^{2}\left(a + 12\right)\left(a - 5\right)$.
65. $D=- 8 n y^{3}$ (faktor luar); sisa $n^{2} + 6 n - 91$. Pada bentuk $A^2+(6)AB+(-91)B^2$, ambil $A=n$, $B=1$. Pasangan $(-7,13)$ memiliki jumlah $6$ dan hasil kali $-91$. Hasil $- 8 n y^{3}\left(n - 7\right)\left(n + 13\right)$.
66. Pada bentuk $A^2+(13)AB+(22)B^2$, ambil $A=u^{2} + v$, $B=1$. Pasangan $(2,11)$ memiliki jumlah $13$ dan hasil kali $22$. Hasil $\left(u^{2} + v + 2\right)\left(u^{2} + v + 11\right)$.
67. Pada bentuk $A^2+(3)AB+(-40)B^2$, ambil $A=x + y$, $B=1$. Pasangan $(-5,8)$ memiliki jumlah $3$ dan hasil kali $-40$. Hasil $\left(x + y - 5\right)\left(x + y + 8\right)$.
68. Pada bentuk $A^2+(1)AB+(-6)B^2$, ambil $A=a + b$, $B=c$. Pasangan $(3,-2)$ memiliki jumlah $1$ dan hasil kali $-6$. Hasil $\left(a + b + 3 c\right)\left(a + b - 2 c\right)$.
69. $D=2 m^{2}$ (faktor luar); sisa $m^{2} - 36 n^{2}$. Pada bentuk $A^2+(0)AB+(-36)B^2$, ambil $A=m$, $B=n$. Pasangan $(6,-6)$ memiliki jumlah $0$ dan hasil kali $-36$. Hasil $2 m^{2}\left(m + 6 n\right)\left(m - 6 n\right)$.
70. $D=- 7 x$ (faktor luar); sisa $a^{2} - 18 a b + 81 b^{2}$. Pada bentuk $A^2+(-18)AB+(81)B^2$, ambil $A=a$, $B=b$. Pasangan $(-9,-9)$ memiliki jumlah $-18$ dan hasil kali $81$. Hasil $- 7 x\left(a - 9 b\right)\left(a - 9 b\right)$.
71. $D=3 p q$ (faktor luar); sisa $p^{2} - 14 p$. Pada bentuk $A^2+(-14)AB+(0)B^2$, ambil $A=p$, $B=1$. Pasangan $(0,-14)$ memiliki jumlah $-14$ dan hasil kali $0$. Hasil $3 p q\left(p\right)\left(p - 14\right)$.
72. $D=2 y^{5}$ (faktor luar); sisa $y^{2} + 9 y$. Pada bentuk $A^2+(9)AB+(0)B^2$, ambil $A=y$, $B=1$. Pasangan $(0,9)$ memiliki jumlah $9$ dan hasil kali $0$. Hasil $2 y^{5}\left(y\right)\left(y + 9\right)$.
73. Pada bentuk $A^2+(8)AB+(0)B^2$, ambil $A=x$, $B=y$. Pasangan $(0,8)$ memiliki jumlah $8$ dan hasil kali $0$. Hasil $\left(x\right)\left(x + 8 y\right)$.
74. Pada bentuk $A^2+(6)AB+(9)B^2$, ambil $A=u$, $B=v$. Pasangan $(3,3)$ memiliki jumlah $6$ dan hasil kali $9$. Hasil $\left(u + 3 v\right)\left(u + 3 v\right)$.
75. Pada bentuk $A^2+(-18)AB+(81)B^2$, ambil $A=a^{2}$, $B=b^{3}$. Pasangan $(-9,-9)$ memiliki jumlah $-18$ dan hasil kali $81$. Hasil $\left(a^{2} - 9 b^{3}\right)\left(a^{2} - 9 b^{3}\right)$.
76. Pada bentuk $A^2+(0)AB+(-9)B^2$, ambil $A=m^{2}$, $B=n$. Pasangan $(3,-3)$ memiliki jumlah $0$ dan hasil kali $-9$. Hasil $\left(m^{2} + 3 n\right)\left(m^{2} - 3 n\right)$.
77. Hasil kali harus 7, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-8,8\}$, bukan 2. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
78. Hasil kali harus 9, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-10,-6,6,10\}$, bukan -4. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
79. Hasil kali harus -7, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-6,6\}$, bukan 4. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
80. Hasil kali harus -5, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-4,4\}$, bukan -3. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
81. Hasil kali harus 5, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-6,6\}$, bukan 0. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
82. Hasil kali harus 11, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-12,12\}$, bukan 5. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
83. Hasil kali harus 17, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-18,18\}$, bukan -7. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
84. $D=6$; sisa $x^{2} - 8 x + 19$. Hasil kali harus 19, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-20,20\}$, bukan -8. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
85. $D=3 y^{2}$; sisa $n^{2} + 3 n - 11$. Hasil kali harus -11, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-10,10\}$, bukan 3. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
86. $D=- 5 a^{3} b$; sisa $a^{2} - 4 a b + 7 b^{2}$. Hasil kali harus 7, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-8,8\}$, bukan -4. Tidak ada pasangan bulat. Ini kesimpulan tentang pola pasangan pada bentuk sisa, bukan semua faktorisasi substitusi yang mungkin.
87. $D=4 a^{4} x^{2}$; sisa $a^{2} - 10 a + 29$. Hasil kali harus 29, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-30,30\}$, bukan -10. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
88. Hasil kali harus 3, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-4,4\}$, bukan 0. Tidak ada pasangan bulat. Ini kesimpulan tentang pola pasangan pada bentuk sisa, bukan semua faktorisasi substitusi yang mungkin.
89. Hasil kali harus 5, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-6,6\}$, bukan 3. Tidak ada pasangan bulat. Ini kesimpulan tentang pola pasangan pada bentuk sisa, bukan semua faktorisasi substitusi yang mungkin.
90. $D=7 q^{3}$; sisa $p^{2} + 10 p + 31$. Hasil kali harus 31, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-32,32\}$, bukan 10. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
91. Pasangan rasional $\frac{2}{3},\frac{5}{4}$ berjumlah $\frac{23}{12}$ dan berproduk $\frac{5}{6}$. Jadi $\left(x + \frac{2}{3}\right) \left(x + \frac{5}{4}\right)$.
92. Pasangan rasional $- \frac{7}{5},\frac{3}{2}$ berjumlah $\frac{1}{10}$ dan berproduk $- \frac{21}{10}$. Jadi $\left(y - \frac{7}{5}\right) \left(y + \frac{3}{2}\right)$.
93. Pasangan rasional $- \frac{2}{3},- \frac{4}{5}$ berjumlah $- \frac{22}{15}$ dan berproduk $\frac{8}{15}$. Jadi $\left(a - \frac{4 b}{5}\right) \left(a - \frac{2 b}{3}\right)$.
94. Pasangan rasional $\frac{3}{7},- \frac{5}{7}$ berjumlah $- \frac{2}{7}$ dan berproduk $- \frac{15}{49}$. Jadi $\left(p - \frac{5 q}{7}\right) \left(p + \frac{3 q}{7}\right)$.
95. Koefisien utama −7 pada suku derajat 3; tidak monik.
96. Monik (koefisien $x^4$ ialah 1) tetapi derajat 4, bukan 2. Dapat dipandang sebagai kuadrat dalam $A=x^2$.
97. $(1,72),(2,36),(3,24),(4,18),(6,12),(8,9)$; cek $d\le\sqrt{72}$.
98. Keduanya negatif; dari daftar sebelumnya $(-8,-9)$ cocok.
99. Magnitudo berpasangan $(1,84),(2,42),(3,28),(4,21),(6,14),(7,12)$. Selisih 83,40,25,17,8,5. Pasangan $(-4,21)$ cocok.
100. $s=-r$, sehingga $rs=-r^2\le0$; tidak mungkin positif.
101. $r=0,s=-19$ (atau tertukar). $X^2-19X=X(X-19)$.
102. Tidak, karena $r^2=18$ bukan kuadrat bulat. Dalam real, pasangan $\pm3\sqrt2$; $(X+3\sqrt2)(X-3\sqrt2)=X^2-18$.
103. Produk −13 hanya menghasilkan jumlah ±12 untuk pasangan integer; monik dengan koefisien integer berarti pasangan rasional pun harus integer. Melengkapi kuadrat: $(X+1)^2-14$, sehingga $(X+1+\sqrt{14})(X+1-\sqrt{14})$.
104. $(X-5)^2+4>0$ untuk semua real; setiap faktor linear real memiliki akar, kontradiksi.
105. $x^2+13x+36=(x+4)(x+9)$. Jangan mencari pasangan sebelum koefisien sebenarnya diketahui.
106. $7p^3q^2(p^2+12p+35)=7p^3q^2(p+5)(p+7)$.
107. $4x^2(2x^2-9x+18)$. Sisa tidak monik. $2x^2-9x+18=[(4x-9)^2+63]/8>0$. Tidak mempunyai faktor linear real.
108. $6m(4x+3y)-5n(4x+3y)=(6m-5n)(4x+3y)$.
109. $2(16a^2-49b^2)=2(4a+7b)(4a-7b)$.
110. $10x^2+15x-8x-12=5x(2x+3)-4(2x+3)=(5x-4)(2x+3)$.
111. $(-9,-9)$. Jika pasangan lain memberi polinomial sama, substitusi $X=9$ menunjukkan salah satu angkanya −9; jumlah memaksa yang lain −9.
112. Tidak. Substitusi tidak mewariskan ketakteruraian secara otomatis; $w^4+4=(w^2+2w+2)(w^2-2w+2)$.

## 12. Evaluasi penguasaan

Kerjakan 24 soal secara mandiri. Nomor 1–12 menguji pasangan tanda, GCF, bentuk tinggi dan pengganti; 13–15 kegagalan pola; 16–19 pasangan rasional, enumerasi dan batas tanda; 20–24 batas real, review dan bukti rasional. Target minimal 20/24 benar; jangan meluluskan diri jika gagal pada 17, 18, 20 atau 24 (kelengkapan enumerasi, batas tanda, batas real, bukti rasional). Kembali ke subbagian yang terkait, tulis alasan, lalu buat satu soal sendiri.

1. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} + 22 x + 85$.
2. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $y^{2} - 21 y + 98$.
3. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $a^{2} + 7 a - 78$.
4. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $b^{2} - 7 b - 120$.
5. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $p^{2} - 121$.
6. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $q^{2} - 17 q$.
7. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $u^{2} - 24 u + 144$.
8. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $3 x^{5} - 15 x^{4} - 108 x^{3}$.
9. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $- 5 a^{5} b - 25 a^{4} b^{2} + 70 a^{3} b^{3}$.
10. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $7 a^{6} x^{2} - 42 a^{5} x^{2} - 385 a^{4} x^{2}$.
11. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $m^{6} + 3 m^{3} n^{2} - 28 n^{4}$.
12. Faktorkan dengan mencari pasangan yang cocok (keluarkan GCF dahulu bila perlu): $x^{2} + 2 x y + 7 x + y^{2} + 7 y - 18$.
13. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $p^{2} + 4 p + 11$.
14. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $4 a^{3} - 20 a^{2} + 52 a$.
15. Uji apakah pola monik dapat difaktorkan dengan pasangan bulat: $m^{2} + 7 n^{2}$.
16. Faktorkan dalam kelas rasional: $u^{2} - \frac{11 u v}{24} - \frac{5 v^{2}}{16}$.
17. Untuk $x^2+bx+c$ dengan $b,c$ integer dan $c\ne0$, mengapa cukup memeriksa pembagi positif $d\le\sqrt{|c|}$?
18. Jelaskan mengapa jika $c>0$ dan $b=0$ tidak ada pasangan real.
19. Faktorkan $x^2-\frac{11}{6}x+\frac56$ dengan pasangan rasional.
20. Buktikan bahwa $x^2-6x+13$ tidak dapat menjadi produk dua faktor real berderajat positif.
21. Review pengelompokan: faktorkan $28au-12av+21bu-9bv$.
22. Review selisih kuadrat: faktorkan $75p^2-147q^2$.
23. Review nonmonik: melalui pemisahan tengah, faktorkan $8x^2+2x-15$.
24. Buktikan untuk $b,c$ integer bahwa jika $r,s$ rasional memenuhi $r+s=b$ dan $rs=c$, keduanya integer.

## 13. Pembahasan evaluasi (buka sesudah selesai)

1. Pada bentuk $A^2+(22)AB+(85)B^2$, ambil $A=x$, $B=1$. Pasangan $(5,17)$ memiliki jumlah $22$ dan hasil kali $85$. Hasil $\left(x + 5\right)\left(x + 17\right)$.
2. Pada bentuk $A^2+(-21)AB+(98)B^2$, ambil $A=y$, $B=1$. Pasangan $(-7,-14)$ memiliki jumlah $-21$ dan hasil kali $98$. Hasil $\left(y - 7\right)\left(y - 14\right)$.
3. Pada bentuk $A^2+(7)AB+(-78)B^2$, ambil $A=a$, $B=1$. Pasangan $(13,-6)$ memiliki jumlah $7$ dan hasil kali $-78$. Hasil $\left(a + 13\right)\left(a - 6\right)$.
4. Pada bentuk $A^2+(-7)AB+(-120)B^2$, ambil $A=b$, $B=1$. Pasangan $(-15,8)$ memiliki jumlah $-7$ dan hasil kali $-120$. Hasil $\left(b - 15\right)\left(b + 8\right)$.
5. Pada bentuk $A^2+(0)AB+(-121)B^2$, ambil $A=p$, $B=1$. Pasangan $(11,-11)$ memiliki jumlah $0$ dan hasil kali $-121$. Hasil $\left(p + 11\right)\left(p - 11\right)$.
6. Pada bentuk $A^2+(-17)AB+(0)B^2$, ambil $A=q$, $B=1$. Pasangan $(0,-17)$ memiliki jumlah $-17$ dan hasil kali $0$. Hasil $\left(q\right)\left(q - 17\right)$.
7. Pada bentuk $A^2+(-24)AB+(144)B^2$, ambil $A=u$, $B=1$. Pasangan $(-12,-12)$ memiliki jumlah $-24$ dan hasil kali $144$. Hasil $\left(u - 12\right)\left(u - 12\right)$.
8. $D=3 x^{3}$ (faktor luar); sisa $x^{2} - 5 x - 36$. Pada bentuk $A^2+(-5)AB+(-36)B^2$, ambil $A=x$, $B=1$. Pasangan $(4,-9)$ memiliki jumlah $-5$ dan hasil kali $-36$. Hasil $3 x^{3}\left(x + 4\right)\left(x - 9\right)$.
9. $D=- 5 a^{3} b$ (faktor luar); sisa $a^{2} + 5 a b - 14 b^{2}$. Pada bentuk $A^2+(5)AB+(-14)B^2$, ambil $A=a$, $B=b$. Pasangan $(7,-2)$ memiliki jumlah $5$ dan hasil kali $-14$. Hasil $- 5 a^{3} b\left(a + 7 b\right)\left(a - 2 b\right)$.
10. $D=7 a^{4} x^{2}$ (faktor luar); sisa $a^{2} - 6 a - 55$. Pada bentuk $A^2+(-6)AB+(-55)B^2$, ambil $A=a$, $B=1$. Pasangan $(-11,5)$ memiliki jumlah $-6$ dan hasil kali $-55$. Hasil $7 a^{4} x^{2}\left(a - 11\right)\left(a + 5\right)$.
11. Pada bentuk $A^2+(3)AB+(-28)B^2$, ambil $A=m^{3}$, $B=n^{2}$. Pasangan $(7,-4)$ memiliki jumlah $3$ dan hasil kali $-28$. Hasil $\left(m^{3} + 7 n^{2}\right)\left(m^{3} - 4 n^{2}\right)$.
12. Pada bentuk $A^2+(7)AB+(-18)B^2$, ambil $A=x + y$, $B=1$. Pasangan $(9,-2)$ memiliki jumlah $7$ dan hasil kali $-18$. Hasil $\left(x + y + 9\right)\left(x + y - 2\right)$.
13. Hasil kali harus 11, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-12,12\}$, bukan 4. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
14. $D=4 a$; sisa $a^{2} - 5 a + 13$. Hasil kali harus 13, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-14,14\}$, bukan -5. Tidak ada pasangan bulat. Untuk sisa monik satu peubah berkoefisien bulat, ini juga berarti tidak ada faktor linear rasional.
15. Hasil kali harus 7, tetapi jumlah yang mungkin dari seluruh pasangan bertanda ialah $\{-8,8\}$, bukan 0. Tidak ada pasangan bulat. Ini kesimpulan tentang pola pasangan pada bentuk sisa, bukan semua faktorisasi substitusi yang mungkin.
16. Pasangan rasional $\frac{3}{8},- \frac{5}{6}$ berjumlah $- \frac{11}{24}$ dan berproduk $- \frac{5}{16}$. Jadi $\left(u - \frac{5 v}{6}\right) \left(u + \frac{3 v}{8}\right)$.
17. Jika kedua magnitudo faktor lebih besar dari akar itu, produknya melebihi $|c|$. Jadi salah satu faktor memiliki magnitudo dalam rentang tersebut; pasangan sisanya $|c|/d$. Tanda yang mungkin ditentukan oleh $c$ dan $b$.
18. $s=-r$ sehingga $rs=-r^2\le0$, kontradiksi $c>0$.
19. $(-1,-5/6)$ berjumlah $-11/6$ dan berproduk $5/6$. Hasil $(x-1)(x-\frac56)$.
20. $(x-3)^2+4>0$; derajat dua menuntut dua faktor linear jika keduanya nonkonstan, setiap faktor linear memiliki akar. Kontradiksi.
21. $4a(7u-3v)+3b(7u-3v)=(4a+3b)(7u-3v)$.
22. $3(25p^2-49q^2)=3(5p+7q)(5p-7q)$.
23. $8x^2+12x-10x-15=4x(2x+3)-5(2x+3)=(4x-5)(2x+3)$.
24. Tulis $r=p/q$ dalam bentuk sederhana $q>0$. Persamaan $r^2-br+c=0$ memberi $p^2-bpq+cq^2=0$, sehingga $q\mid p^2$. Karena FPB$(p,q)=1$, $q=1$. Maka $r$ integer, demikian pula $s=b-r$.

## 14. Ringkasan dan arah berikutnya

- Monik berarti koefisien utama 1, bukan jumlah suku satu atau semua koefisien 1. GCF positif atau bertanda membantu membuka bentuk ini, tetapi tidak selalu menjadikan sisa monik.
- $(A+rB)(A+sB)=A^2+(r+s)AB+rsB^2$. Untuk polinomial monik dalam peubah bebas, syarat jumlah dan produk perlu dan cukup bagi faktor linear monik.
- Untuk produk integer tak nol, periksa pembagi positif hingga batas akar dan semua tanda yang diizinkan. Nilai $c>0$ mensyaratkan dua tanda sama; $c<0$ berlainan tanda; untuk $c=0$, langsung gunakan pasangan $(0,b)$. Pasangan ulang dan suku hilang adalah kasus batas yang wajar.
- Monik berkoefisien integer yang tidak mempunyai pasangan integer juga tidak mempunyai faktor linear rasional (bukti keterbagian pembilang/penyebut). Namun faktor real dapat muncul melalui penyelesaian kuadrat. Bentuk substitusi $A,B$ dapat memiliki faktor lain di luar pola ini.
- GCF dan pengelompokan tetap berlaku pada identitas tanpa membagi numerik oleh peubah. Review nonmonik telah diselesaikan dengan pemisahan tengah dan pengelompokan; metode lengkap §6.8 belum diklaim selesai.

**Jejak cakupan.** R2 §6.7.1–6.7.4: pengantar, asal koefisien dari ekspansi, syarat pasangan dan tiga jenis tanda, GCF awal, seluruh latihan set A; §6.7.5–6.7.7: petunjuk tanda, kedua tanda sama/berlawanan, GCF monomial, dua peubah dan GCF bertanda; §6.7.8: semua keluarga latihan, termasuk tidak ada pasangan, pangkat tinggi, GCF banyak peubah, sisa ternyata nonmonik dan batas metode; §6.7.9: ketiga review (pengelompokan, selisih kuadrat setelah GCF, dan trinomial nonmonik yang sumber rujuk ke §6.6 tetapi membutuhkan metode lain).

Semua konsep diperiksa terhadap teks penuh dan jawaban terkait. Bukti perlu/cukup, keunikan pasangan, enumerasi lengkap/batas akar, kasus nol, rasional, perbedaan kelas, kelengkapan kuadrat dan batas substitusi merupakan elaborasi orisinal. 112 latihan dan 24 evaluasi, 136 pembahasan terpisah, 198 verifikasi simbolik melalui aritmetika koefisien Fraction/vektor eksponen dan ekspansi SymPy, 594 substitusi eksak, 105 pemeriksaan enumerasi pasangan dengan daftar pembagi dan pembanding pencarian menyeluruh, 42 pemeriksaan formula manual, serta tinjauan jawaban konseptual.

Berikutnya: Bab 3.2 E, R2 §6.8 dimulai hlm. 383, trinomial dengan koefisien utama selain satu; setelah itu tujuan/ringkasan dan paket jawaban E6/S6. Pendalaman persamaan kuadrat akan menyusul sesuai peta Basic Math. Kita belum menutup §6.1, §6.8 atau S6.
