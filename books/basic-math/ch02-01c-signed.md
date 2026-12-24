# Bab 2.1 C — Empat operasi bilangan bertanda dan penerapannya

Pada Bab 2.1 A kita memahami bahwa tanda menunjukkan arah terhadap nol, dan nilai mutlak menunjukkan jarak tanpa arah. Pada Bab 2.1 B kita membuktikan hukum operasi real, termasuk bahwa negatif dikali negatif menghasilkan positif dan mengapa invers perkalian harus mempunyai tanda yang sama dengan bilangan asal.

Sekarang kita melatih keterampilan operasional: menggunakan hasil tersebut secara teratur dalam hitungan baru, memilih bentuk yang mudah dievaluasi, dan menafsirkan tanda pada model nyata.

Jika membaca $-3-(-8)$ masih terasa memusingkan, tidak masalah. Kita akan berhenti pada setiap perubahan yang penting. Tujuannya bukan menghitung cepat sebelum tahu alasannya, melainkan tahu persis apa yang kau hitung sehingga kecepatan akan datang bersama latihan.

**Prasyarat:** [Bab 0.1](ch00-01-numbers.md), [0.2](ch00-02-arithmetic.md), [0.3](ch00-03-rational.md), [1.1](ch01-01-language.md), [1.3 B](ch01-03b-models.md), [2.1 A](ch02-01-real.md) dan [2.1 B](ch02-01b-laws.md).

**Target penguasaan:** setelah bab ini kamu dapat:

- Menjumlahkan bilangan real bertanda sama atau berlawanan, termasuk nol.
- Menjelaskan pengurangan sebagai penjumlahan lawan.
- Mengalikan dan membagi bilangan bertanda, termasuk pecahan dan desimal.
- Menggunakan urutan operasi, tanda kurung, dan aturan tanda dengan alasan yang benar.
- Menguji hasil dengan operasi kebalikan, memperkirakan tanda dan besar hasil, serta melakukan substitusi yang menjaga domain rumus.
- Memodelkan suhu, saldo dan utang, kekurangan hasil penjualan, pembacaan alat, selisih serta laju rata-rata sederhana.
- Meninjau pangkat dan relasi tanpa menganggap teori eksponen sudah lengkap.

## 1. Empat operasi, empat pertanyaan yang berbeda

*Kredit akademik:* [R2](../../REFERENCES.md#r2), §3.4–3.6 hlm. 132–152; [R1](../../REFERENCES.md#r1), Bab 3 §§1–2; hasil dasar pada [Bab 2.1 B](ch02-01b-laws.md). Etimologi [H16](../../REFERENCES.md#h16).

| Istilah | Asal kata | Intuisi yang sesuai |
|---|---|---|
| Penjumlahan (addition) | Latin *addere*, menempatkan tambahan | Menggabungkan perubahan atau kuantitas dengan tanda. |
| Pengurangan (subtraction) | Latin *subtrahere*, menarik atau mengambil dari | Menggabungkan dengan lawan dari yang dikurangi. |
| Perkalian (multiplication) | Latin *multiplicare*, memperbanyak | Menyekalakan atau mengalikan faktor; untuk pengali bulat positif bisa dibaca sebagai pengulangan tambah. |
| Pembagian (division) | Latin *dividere*, memisahkan | Membalik perkalian dengan faktor pembagi bukan nol. |
| Evaluasi (evaluation) | Melalui Prancis *évaluation*, menilai | Menentukan nilai suatu ekspresi dengan masukan dan aturan yang telah ditentukan. |

Kata-kata itu membantu mengingat, tetapi tidak menggantikan definisi. Penjumlahan bilangan bertanda tidak selalu memperbesar nilai, pengurangan bilangan negatif tidak selalu memperkecil nilai, perkalian real bukan selalu berulang dalam jumlah bulat, dan hasil bagi tidak berarti bahwa segala bilangan dapat dibagi dengan 0.

Misalnya $5+(-7)=-2<5$, $5-(-7)=12>5$, $(1/2)3=1.5$ bukan tiga diulang setengah kali dalam makna hitungan benda, dan $3/0$ tidak memiliki makna sebagai hasil bagi real.

Sebelum menghitung, tanyakan:

1. Apakah setiap operand jelas dan terdefinisi dalam domain semula?
2. Operasi apa yang menghubungkannya? Bedakan tanda sebagai bagian dari operand dari tanda sebagai operasi.
3. Manakah langkah terdalam atau dengan prioritas tertinggi?
4. Apakah hasil akhir perlu diberi satuan dan interpretasi tanda?

Contoh $2-(-3)$. Ada dua operand: 2 dan $-3$. Operasinya kurang. Tanda di dalam kurung mengidentifikasi operand negatif, bukan operasi pengurangan kedua. Kita tahu $a-b=a+(-b)$; di sini $b=-3$ sehingga $-b=3$. Maka jawabannya 5, bukan $-1$.

## 2. Penjumlahan: mulai di satu titik, bergerak sesuai tanda

*Kredit akademik:* R2 §3.4.2–3.4.8 hlm. 132–135; R1 Bab 3 §2 hlm. 64; definisi nilai mutlak [Bab 2.1 A](ch02-01-real.md).

Bayangkan garis bilangan dengan arah kanan positif. Untuk menghitung $a+b$, letakkan diri di posisi $a$, kemudian bergerak $b$ satuan ke arah yang ditunjukkan oleh tanda $b$. Jika $b$ positif, bergerak ke kanan; jika negatif, bergerak ke kiri; jika nol, tidak bergerak. Panjang gerak adalah $|b|$. Kita dapat juga mulai dari 0 lalu melakukan dua perjalanan $a$ dan $b$.

Contoh $(-5)+(-3)$: dari 0 ke $-5$ melalui lima langkah kiri, kemudian tiga langkah kiri lagi. Hasil $-8$.

```text
 ←  -8  -7  -6  -5  -4  -3  -2  -1   0  →
     ●  ←────────●  ←─────────────────●
        tahap 2       tahap 1
```

Titik awal, titik di antara tahap dan titik akhir direpresentasikan sebagai koordinat. Gambar ini skematis; perhitungan $-8$ eksak mengikuti sifat operasi, bukan ukuran piksel.

### Dua bilangan bertanda sama

Jika real $a,b>0$, maka $a+b>0$ dari sifat kepositifan. Besarnya adalah jumlah magnitudo, $|a+b|=a+b=|a|+|b|$. Jika $a,b<0$, tulis $a=-p,b=-q$ dengan $p,q>0$. Kita telah memperoleh hukum lawan dari jumlah pada Bab 1.2:

```math
a+b=(-p)+(-q)=-(p+q).
```

Karena $p+q>0$, hasil negatif dengan besar $p+q$. Jadi ketika kedua operand nonnol bertanda sama, tambahkan nilai mutlak dan pertahankan tanda bersama.

Contoh bertahap:

- $23+17=40$, tanda bersama positif.
- $(-28)+(-19)=-(28+19)=-47$, tanda bersama negatif.
- $-5.75+(-2.8)=-(5.75+2.80)=-8.55$. Tambahkan nol di ujung desimal hanya untuk menyelaraskan nilai tempat. Tidak mengubah nilai.
- $-3/8+(-7/12)=-[3/8+7/12]=-(9/24+14/24)=-23/24$. Sebelum menambah pembilang, samakan penyebut.

Tidak ada aturan yang mengubah dua negatif pada penjumlahan menjadi positif; "minus kali minus positif" berlaku pada operasi kali, bukan tambah.

### Penjumlahan dengan nol

Untuk semua real $a$, $a+0=0+a=a$. Alasannya sifat identitas, tidak perlu menebak tanda. Nol tidak mempunyai tanda positif atau negatif. Misal $0+(-6.4)=-6.4$, $12+0=12$, $0+0=0$. Ini kasus tersendiri karena rumus "tanda bersama" hanya berlaku untuk pasangan nonnol yang sejenis.

### Dua bilangan bertanda berlawanan

Jika kedua operand berlainan tanda, bayangkan gerakan dengan arah yang saling membatalkan. Misalnya $(-9)+4$: bergerak sembilan ke kiri, kemudian empat ke kanan; posisi akhir $-5$. Secara aljabar, ambil magnitudo positif $p,q$ dan ekspresi $p+(-q)=p-q$. Bila $p>q$, selisih $p-q$ positif; jika $p=q$, nol; jika $p<q$, negatif. Dalam kasus terakhir,

```math
p-q=-(q-p)
```

dengan $q-p>0$. Jika urutan operand dibalik, komutativitas penjumlahan mempertahankan hasil. Jadi aturan yang benar: kurangi magnitudo yang lebih kecil dari yang lebih besar, lalu beri tanda operand dengan magnitudo terbesar. Jika kedua magnitudo sama, jawabannya nol, bukan memilih tanda salah satu.

Berikut contoh keputusan sebelum menghitung:

| Ekspresi | Magnitudo | Hasil |
|---|---|---|
| $17+(-12)$ | 17 lebih besar, positif | $17-12=5$ |
| $(-48)+31$ | 48 lebih besar, negatif | $-(48-31)=-17$ |
| $9+(-9)$ | sama | 0 |
| $(-0.047)+0.12$ | $0.12>0.047$, positif | $0.073$ |
| $-7/9+5/6$ | bandingkan $14/18$ dan $15/18$ | $1/18$ |

Dalam contoh pecahan, melihat pembilang 7 dan 5 saja akan membawa pada jawaban yang salah: penyebutnya berbeda. Ubah keduanya menjadi bagian dari satu satuan yang sama. $-7/9=-14/18$ dan $5/6=15/18$; positif lebih besar satu per delapan belas. Kita bisa memahami operasi sebagai membatalkan 14 pasangan bagian negatif/positif dan menyisakan satu bagian positif.

## 3. Lebih dari dua bilangan: pengelompokan cerdas

*Kredit akademik:* R2 §3.4.9–3.4.10 hlm. 136–139 (penjumlahan berantai, pengelompokan dan review), operasi dasar R1 §3.1, serta Bab 2.1 B.

Ada dua cara aman menjumlahkan rangkaian. Cara pertama mengikuti urutan kiri ke kanan; cara kedua menggunakan komutativitas dan asosiativitas untuk mengumpulkan perubahan positif di satu sisi dan perubahan negatif di sisi lain. Hasil harus sama karena kedua hukum berlaku pada tambah. Pilih cara yang memudahkan mental, bukan mengubah urutan tanda pengurangan sembarangan.

Contoh $(-13)+8+(-4)+17$:

```math
\begin{aligned}
((-13)+8)+(-4)+17
&=(-5)+(-4)+17\\
&=-9+17=8.
\end{aligned}
```

Dengan mengelompokkan:

```math
\begin{aligned}
(-13)+8+(-4)+17
&=(8+17)+((-13)+(-4))\\
&=25+(-17)=8.
\end{aligned}
```

Kedua cara benar. Cara kedua mungkin lebih ringan karena kita mengurangi hanya satu kali. Jika penjumlahan memiliki kelompok yang sudah dibuat, boleh mengevaluasi masing-masing sebelum menjumlahkan hasil. Contoh

```math
[(-6)+11]+[(-3)+(-8)]=5+(-11)=-6.
```

Pada pecahan bertanda $(-5/6)+1/4+(-1/3)+7/12$, samakan penyebut 12 sehingga $(-10+3-4+7)/12=-4/12=-1/3$. Pada desimal $-1.075+2.40+(-0.925)$, kelompok dua negatif dahulu: $-(1.075+0.925)=-2$, lalu $-2+2.40=0.40$.

### Kalkulator sebagai verifikasi

Kalkulator (*calculator*, Latin *calculator*, terkait *calculare*, menghitung) dapat membantu memeriksa hitungan besar. Hasil layar adalah keluaran alat, bukan bukti hukum umum. Perangkat dapat menggunakan tombol ubah tanda yang ditandai $\pm$, atau memungkinkan tanda minus unary di depan angka. Jangan menganggap cara memasukan tanda sama pada semua antarmuka.

Misalnya hitung $-286+139$. Dengan kalkulator yang mempunyai tombol $\pm$:

| Tindakan | Layar yang diharapkan |
|---|---|
| Masukkan 286 | 286 |
| Tombol ubah tanda | -286 |
| Tombol tambah | -286 (atau ekspresi menunggu operand) |
| Masukkan 139 | 139 |
| Tombol sama dengan | -147 |

Cek dengan tangan: magnitudo 286 lebih besar, $286-139=147$, tanda negatif. Untuk kalkulator berbasis ekspresi masukkan $(-286)+139$. Cek terlebih dahulu bahwa tombol minus unary, tombol kurang dan tanda kurung dibaca benar.

Jika kalkulator membulatkan desimal, hasil dapat berbeda sedikit dari nilai eksak; pada soal yang meminta pecahan tepat, simpan bentuk pecahan. Jangan menerima angka dari layar jika kontrol sederhana menghasilkan tanda atau jumlah digit yang tidak masuk akal.

## 4. Pengurangan bukan aturan tabel penjumlahan baru

*Kredit akademik:* R2 §3.5.2–3.5.5 hlm. 139–141; definisi invers dan pembuktian pada Bab 1.2 dan 2.1 B.

Pada garis bilangan, menambah negatif berarti bergerak ke kiri dan mengurangi positif juga berarti bergerak ke kiri. Untuk semua real $a,b$, definisikan

```math
a-b=a+(-b).
```

Dengan definisi ini, $(a-b)+b=a+((-b)+b)=a$, menggunakan asosiativitas dan identitas. Jadi $a-b$ adalah satu-satunya real $c$ yang memenuhi $c+b=a$. Ini adalah karakterisasi pengurangan sebagai pembalikan penjumlahan; bukan sekadar instruksi untuk menghapus dua tanda minus.

Lihat empat kasus, dengan yang dikurangi $b$ dapat positif atau negatif:

| Bentuk | Ubah menjadi penjumlahan | Hasil |
|---|---|---|
| $8-13$ | $8+(-13)$ | $-5$ |
| $(-8)-13$ | $(-8)+(-13)$ | $-21$ |
| $8-(-13)$ | $8+13$ | 21 |
| $(-8)-(-13)$ | $(-8)+13$ | 5 |

Perhatikan: tanda **operand kedua** diubah, operasi kurang diganti tambah. Operand pertama tetap. Jangan mengubah semua tanda sekaligus. $(-8)-(-13)$ bukan $8+13$ karena tidak ada alasan menegasikan operand pertama.

Kasus nol: $a-0=a+0=a$, $0-a=0+(-a)=-a$, $0-(-a)=a$. Kasus sama: $a-a=0$, sedangkan $a-(-a)=2a$. Jika $a=0$, keduanya nol; jika $a$ negatif, $2a$ negatif. Ini membantu membaca tanda tanpa hanya memakai pola karakter.

### Lebih dari dua pengurangan

Pengurangan tidak asosiatif. Tanpa kurung, operasi tambah/kurang setingkat dibaca dari kiri ke kanan. Untuk $20-9-4$, lakukan $(20-9)-4=11-4=7$. Jika rumusnya $20-(9-4)$, hasilnya $20-5=15$. Tanda kurung mengubah struktur dan dapat mengubah nilai.

Kita boleh menulis $-12-(-7)-4=-12+7+(-4)$. Sekarang seluruh operasi adalah tambah, sehingga pengelompokan cerdas mungkin dilakukan. Hasil $(-12+7)+(-4)=-5+(-4)=-9$. Jika terdapat kurung di kanan pengurangan, hitung **seluruh** nilai kelompok itu atau distribusikan lawan dengan benar.

Contoh:

```math
\begin{aligned}
[9+(-4)]-[2+(-11)]
&=5-(-9)\\
&=5+9=14.
\end{aligned}
```

Contoh lain:

```math
\begin{aligned}
[-7-(-2+5)]-[8-(-1-4)]
&=[-7-3]-[8-(-5)]\\
&=-10-13=-23.
\end{aligned}
```

Jaga kurung sampai nilainya dapat dibaca. Alternatif memindahkan tanda: $a-(b+c)=a-b-c$ dan $a-(b-c)=a-b+c$, karena lawan suatu jumlah merupakan jumlah lawan-lawannya. Tetapi $a-(b-c)$ bukan $a-b-c$.

Pecahan/desimal diperlakukan sama. Contoh $-1.35-(-2.08)= -1.35+2.08=0.73$. Contoh pecahan $\frac{-5}{6}-\left(-\frac38\right)=(-20+9)/24=-11/24$. Dalam keduanya operasi kedua berubah menjadi penjumlahan lawan sebelum kita mengelompokkan nilai tempat atau menyamakan penyebut.

## 5. Perkalian dan pembagian bertanda

*Kredit akademik:* R2 §3.6.2–3.6.7 hlm. 144–148; R1 Bab 3 §2 hlm. 64 dan 68–69. Bukti formal telah ditulis pada Bab 2.1 B, di sini kita mengubahnya menjadi prosedur hitung.

### Dari pola ke hukum yang sudah terbukti

Jika jumlah pengulangan merupakan bulat positif, $3(-4)=(-4)+(-4)+(-4)=-12$. Ini membantu memahami positif dikali negatif. Bagaimana negatif dikali negatif? Lihat pola diturunkan dari distribusi. Misal $k$ bulat, $f(k)=k(-3)$ (notasi fungsi sementara: nilai hasil aturan untuk masukan $k$). Dengan $f(k-1)=f(k)+3$, setiap penurunan $k$ sebanyak 1 menaikkan hasil 3.

| $k$ | $k(-3)$ |
|---:|---:|
| 3 | -9 |
| 2 | -6 |
| 1 | -3 |
| 0 | 0 |
| -1 | 3 |
| -2 | 6 |
| -3 | 9 |

Pola ini bukan satu-satunya alasan aturan tanda. Distribusi membuktikan $a(-b)=-(ab)$ dan $(-a)(-b)=ab$ untuk **semua real**, termasuk pecahan/irasional, bukan hanya bilangan dalam tabel. Sifat kepositifan menentukan tanda akhirnya. Kita perlu dua lapis alasan: hukum algebra yang mengubah ekspresi, lalu urutan untuk menyimpulkan positif atau negatif.

Prosedur perkalian dua real:
- Periksa faktor nol lebih dahulu. Jika ada satu faktor nol dan semua faktor terdefinisi, hasil 0.
- Jika keduanya nonnol, kalikan magnitudo.
- Tanda hasil positif jika tanda sejenis, negatif jika berlainan tanda.

Contoh $\left(-\frac{3}{7}\right)\left(-\frac{14}{9}\right)$: dua negatif, hasil positif. Magnitudo $(3\cdot14)/(7\cdot9)$; sederhanakan faktor 14 dan 7, 3 dan 9, memberi $2/3$. Jadi $2/3$. Contoh $(-1.25)(0.4)$: magnitudo $1.25(4/10)=0.5$, tanda negatif, $-0.5$. Faktor desimal eksak karena desimal berhenti merepresentasikan rasional.

Untuk lebih banyak faktor nonnol, kumpulkan faktor negatif berpasangan memakai komutativitas dan asosiativitas. Setiap pasangan memberi tanda positif. Jika jumlah faktor negatif genap, tidak ada sisa tanda negatif, hasil positif; jika ganjil, tersisa satu tanda negatif, hasil negatif.

Lebih tepat: yang dihitung adalah **jumlah faktor yang bertanda negatif**, bukan jumlah seluruh faktor. Misal $(-2)(3)(-5)(-1)$ memiliki tiga faktor negatif, hasil $-30$. $(-2)(-5)(3)$ mempunyai dua negatif, hasil 30. Jika terdapat nol, hasil nol, sehingga genap/ganjil tidak menentukan tanda positif atau negatif.

### Pembagian: cari bilangan yang memulihkan pembilang

Untuk $b\ne0$, $a/b=q$ berarti $bq=a$. Misalnya $(-36)/(-9)$ mencari $q$ sehingga $(-9)q=-36$. Kandidat 4 memenuhi, maka hasil 4 dan unik. Kandidat $-4$ tidak memenuhi karena $(-9)(-4)=36$, tanda salah. Definisi ini merupakan cek yang kuat untuk hasil bagi.

Prosedur membagi real $a$ oleh real $b$: pastikan $b\ne0$, jika $a=0$ hasil 0; jika $a,b$ nonnol, bagi nilai mutlak. Dari bukti invers dan hasil kali, tanda hasil positif jika tanda kedua operand sejenis, negatif jika berbeda tanda. Bila penyebut negatif, boleh memindahkan tanda minus ke depan hasil bagi atau pembilang, bukan menghapusnya:

```math
\frac{-u}{v}=-\frac uv=\frac{u}{-v},
\qquad \frac{-u}{-v}=\frac uv,\quad v\ne0.
```

Alasannya $(-v)^{-1}=-(v^{-1})$ karena $(-v)(-v^{-1})=1$; invers unik. Misal $21/(-7)=-3$, $(-42)/6=-7$, $(-63)/(-9)=7$, $45/9=5$. Empat pola tanda masing-masing dapat diuji dengan perkalian balik.

Tidak boleh menyatakan $0/(-5)=0/0$ karena hanya bentuk pertama terdefinisi. Ingat dua kasus pembagian nol: $a\ne0$ tidak ada calon penyelesaian $0q=a$, $a=0$ punya terlalu banyak kandidat sehingga tidak dapat mendefinisikan satu hasil bagi.

Contoh desimal $(-7.2)/(-0.6)=72/6=12$ setelah mengalikan pembilang dan penyebut dengan 10. Bentuk asli dan hasil baru senilai karena faktor 10 nonnol. Pecahan bertanda $\frac{(-5/8)}{(3/4)}=(-5/8)(4/3)=-5/6$. Periksa pembagi $3/4$ nonnol, kemudian gunakan resiprokal. Untuk $\frac{(-3/5)}{(-9/10)}=(-3/5)(-10/9)=2/3$; dua faktor negatif memberi positif.

Waspadai $-3^2$ dan $(-3)^2$. Aturan umum penulisan: eksponen mendahului tanda unary di luar basis, jadi $-3^2=-(3^2)=-9$. Dalam $(-3)^2$, seluruh bilangan negatif menjadi basis, sehingga $(-3)(-3)=9$. Pangkat ganjil dari basis negatif memberi negatif, pangkat genap memberi positif, untuk eksponen bulat positif. Pembahasan seluruh aturan pangkat, eksponen nol/negatif dan notasi ilmiah ada pada Bab 2.3. Saat melakukan substitusi, beri tanda kurung jika masukannya negatif.

## 6. Membaca ekspresi campuran: struktur lebih dahulu

*Kredit akademik:* R2 §3.5.6–3.5.7 dan §3.6.8–3.6.11 hlm. 142–152; R2 §2.2 tentang prioritas dari [Bab 1.4](ch01-04-logic.md); Bab 1.1–1.2. Semua contoh di sini disusun baru.

Satu rumus dapat memuat operasi campuran. Ikuti urutan yang sudah kita ajarkan:

1. Kenali pembilang, penyebut dan kelompok terkecil. Hitung isi kelompok dari dalam keluar; pagar nilai mutlak juga membatasi kelompok.
2. Hitung pangkat sesuai basis.
3. Kali dan bagi dari kiri ke kanan ketika setingkat.
4. Tambah dan kurang dari kiri ke kanan ketika setingkat. Setelah pengurangan diubah menjadi penjumlahan lawan, boleh menggunakan komutativitas/asosiativitas.
5. Jika bentuk akhir merupakan hasil bagi, cek penyebut akhir benar-benar bukan nol.

Contoh campuran operasi:

```math
\begin{aligned}
-4(2-7)+3(9-13)-0(5-11)
&=-4(-5)+3(-4)-0(-6)\\
&=20+(-12)-0\\
&=8.
\end{aligned}
```

Faktor nol hanya menghasilkan nol pada **produk yang terdefinisi**. $0(5-11)$ terdefinisi, jadi nol. Tetapi $0(5/0)$ tidak terdefinisi, sebab salah satu operand tidak memiliki nilai. Identitas $0a=0$ mempunyai syarat $a$ sudah merupakan real.

Contoh pembilang dan penyebut:

```math
\begin{aligned}
\frac{-5(3-8)-2(9-6)}{-(2+5)+3}
&=\frac{-5(-5)-2(3)}{-7+3}\\
&=\frac{25-6}{-4}\\
&=-\frac{19}{4}.
\end{aligned}
```

Kedua kelompok dikerjakan terpisah. Jangan membagi salah satu suku pembilang saja dengan penyebut ketika garis pecahan mencakup seluruh pembilang. Menggunakan distribusi $\frac{A+B}D=\frac AD+\frac BD$ boleh jika $D\ne0$, tetapi kedua suku perlu dibagi. Contoh $-(8-12)=4$ karena dalam kelompok $8-12=-4$, lalu lawannya $4$. Hal yang sama bisa ditulis $(-1)(8-12)$, lalu ekspansi $-8+12=4$.

Ekspresi dengan beberapa tingkat:

```math
\begin{aligned}
-2[(3-8)-(4-11)]
&=-2[(-5)-(-7)]\\
&=-2[2]=-4.
\end{aligned}
```

Dan jika menggunakan lebih dari satu aturan:

```math
\begin{aligned}
-3[-2(2-6)-4(-3+5)]
&=-3[-2(-4)-4(2)]\\
&=-3[8-8]=0.
\end{aligned}
```

Setiap transformasi sama nilai dengan langkah sebelumnya. Cek tanda dengan bertanya apakah sedang menghitung lawan dari suatu jumlah atau mengalikan. Dalam $\frac{4(2+3)-5}{1+(-1)}$, pembilang 15 tetapi penyebut nol; keseluruhan tidak terdefinisi. Jangan menulis 15/0 "sangat besar" atau menghapus penyebutnya.

## 7. Substitusi: angka negatif tidak boleh terlepas dari tempatnya

*Kredit akademik:* R2 §3.6.8–3.6.11 hlm. 148–152, praktik memasukkan nilai ke rumus; R2 §3.4–3.5 review; [Bab 1.1](ch01-01-language.md) dan [1.3 B](ch01-03b-models.md).

Ketika sebuah formula diberikan, kita belum otomatis menggunakannya sebagai hukum dunia fisik. Formula tersebut adalah suatu ekspresi dengan hubungan antarvariabel. Jika persoalan meminta evaluasi untuk nilai masukan, lakukan substitusi, hitung hasil, periksa domain dan satuan. Jika diminta membuktikan formulanya dari teori fisika, itu tugas lain.

Contoh pertama: diberikan rumus $z=(x-u)/s$ untuk $s\ne0$. Cari $z$ jika $x=18,u=24,s=2.5$. Substitusi adekuat: $z=(18-24)/2.5=-6/2.5=-2.4$. Jika $s$ mewakili besar skala yang harus positif, $s=2.5$ memenuhi syarat tambahan model; bila sekadar formula, $s$ juga bisa negatif.

Contoh kedua: $m=(3r-2)/T$, dengan $T\ne0$. Bila $r=-4,T=-2$, maka $m=[3(-4)-2]/(-2)=(-12-2)/(-2)=7$. Letakkan $(-4)$ di tempat seluruh simbol $r$. Tidak cukup mengganti karakter $r$ dengan angka dan membiarkan minus menempel sembarang.

Contoh ketiga: $F=6(p_1-p_2)r^4$ adalah formula numerik yang diberikan. Ambil $p_1=2,p_2=5,r=2$. Selisih $(2-5)=-3$, pangkat $2^4=16$, hasil $6(-3)(16)=-288$. Indeks $p_1,p_2$ mengacu pada dua masukan berbeda yang ditentukan oleh soal. Ini contoh mengevaluasi ekspresi dengan pangkat, **bukan** klaim formula berlaku untuk setiap alat fisik atau fluida.

Contoh keempat: $P=n(n-1)(n-2)$ untuk $n=-3$. Hasil $(-3)(-4)(-5)=-60$. Ketiga faktor negatif, tanda negatif. Jika formula berasal dari hitungan objek dengan syarat $n$ bilangan asli, masukan $-3$ mungkin tidak diizinkan model meski ekspresi aljabarnya memiliki nilai. Pada latihan evaluasi ekspresi ini domainnya real.

Contoh kelima:

```math
Q=\frac{n(n-2)(n-4)}{3n},\qquad n\ne0.
```

Jika $n=-2$, $Q=\frac{(-2)(-4)(-6)}{-6}=8$. Alternatif batalkan faktor $n$ karena nonnol, mendapat $(n-2)(n-4)/3=8$. Bila $n=0$, bentuk asli tidak terdefinisi walaupun bentuk setelah pencoretan memiliki nilai $8/3$. Evaluasi ekspresi asal tetap harus mematuhi domain asal. Aturan ini akan penting dalam ekspresi rasional Bab 4.

## 8. Aplikasi: bedakan hasil bertanda dan besaran yang ditanya

*Kredit akademik:* R2 §3.4 hlm. 134–135, 138; §3.5 hlm. 140, 144; §3.6 hlm. 148–152. Strategi pemodelan juga dirujuk dari [Bab 1.3 B](ch01-03b-models.md). Semua skenario adalah contoh matematika hipotetis, bukan laporan harga, perbankan atau kondisi medis sebenarnya.

### Kenaikan suhu, penurunan suhu, dan selisih suhu

Temperatur (*temperature*, Latin *temperatura*, berkait dengan penyesuaian atau keseimbangan) adalah besaran fisik dengan skala yang ditentukan. Kita memakai derajat Celsius untuk seluruh contoh suhu dalam subbagian ini.

Nol adalah acuan skala; nilai negatif pada skala ini tidak berarti temperatur mutlak negatif. Perubahan suhu didefinisikan sebagai $\Delta T=T_{\rm akhir}-T_{\rm awal}$; lambang $\Delta$ (delta, huruf Yunani) digunakan di sini untuk perubahan. Tanda $\Delta T$ memberi arah perubahan, bukan suhu akhir.

Suhu pagi $-9^\circ$C naik $14^\circ$C. Suhu akhir $-9+14=5^\circ$C. "Naik" menunjuk perubahan positif, bukan perintah membuat angka akhir positif secara paksa. Jika hanya naik $4^\circ$C, akhirnya masih $-5^\circ$C.

Suhu tertinggi $12^\circ$C dan terendah $-6^\circ$C. Berapa **besar** perubahan ketika turun dari tinggi ke rendah? Perubahan bertanda $-6-12=-18^\circ$C; besar penurunan $|-18|=18^\circ$C. Jika pertanyaan meminta selisih antara suhu, tinggi kurang rendah juga $12-(-6)=18^\circ$C. Jangan melaporkan penurunan sebagai $-18^\circ$C bila yang diminta magnitudo penurunan; keduanya terkait, maknanya berbeda.

### Saldo dan utang

**Balance** (saldo) berasal dari keluarga kata Latin *bilanx*, timbangan dua piring. Dalam contoh kita saldo positif adalah dana yang tersedia melampaui nol, saldo negatif adalah kekurangan menurut model. **Deposit** (setoran), dari Latin *deponere*, berkaitan dengan menaruh atau menyimpan. Di sini setoran positif, penarikan negatif. Ini bukan aturan pembukuan debit/kredit universal; sistem akuntansi formal memakai konvensi akun yang lebih luas.

Misalkan saldo awal dalam unit uang sederhana adalah 62.50. Ada setoran 80.00 dan pengeluaran 91.75. Saldo yang diharapkan:

```math
62.50+80.00-91.75=50.75.
```

Sekarang asumsikan sistem pencatatan gagal mencatat setoran 80.00 tetapi berhasil mencatat pengeluaran. Saldo yang ditampilkan $62.50-91.75=-29.25$. Selisih saldo benar dan tampilan adalah $50.75-(-29.25)=80.00$, tepat jumlah setoran yang tidak tercatat. Nilai negatif di tampilan tidak membuktikan uang fisik benar-benar hilang; hasilnya bergantung pada asumsi pencatatan.

Contoh pinjaman: seseorang meminjam 12 unit hari pertama dan 7 unit hari kedua, lalu membayar kembali 8 unit. Jika kita definisikan saldo bersih peminjam terhadap utang sebagai negatif, perubahan bertanda $-12-7+8=-11$.

Besar utang 11 unit. Jika kita hanya mencatat jumlah kewajiban positif, rumusnya $12+7-8=11$. Dua cara memberi besar yang sama; jangan mencampur konvensi di tengah perhitungan. "Meminjam uang" dapat meningkatkan uang tunai sekaligus meningkatkan utang.

Model sederhana ini hanya memeriksa posisi terhadap kewajiban utang, bukan kondisi finansial keseluruhan.

### Pendapatan, biaya, laba dan titik impas

**Revenue** (pendapatan), dari Latin *revenire* melalui bentuk Prancis, berkaitan dengan sesuatu yang datang kembali. **Cost** (biaya), dari Latin *constare*, besaran pengeluaran pada konteks ini. **Profit** (laba), terkait Latin *profectus*, kemajuan atau hasil lebih.

**Deficit** (kekurangan), Latin *deficit*, tidak mencukupi. Gunakan besaran pendapatan $R$, biaya $C$ (keduanya pada contoh ini tidak negatif), dan laba bertanda $P=R-C$. Jika $P>0$ penerimaan lebih dari biaya, jika $P<0$ kekurangan, jika $P=0$ impas dalam model ini.

Impas (*break-even*) berarti tepat menutup biaya. Ini asumsi model yang menyederhanakan biaya dan penerimaan, tidak menghitung pajak, bunga atau komponen lain.

Proyek hipotetis memerlukan penerimaan 24.000 unit agar impas dan hanya menerima 18.500 unit. Selisih bertanda $R-C=18{,}500-24{,}000=-5{,}500$, sehingga **besar kekurangan** 5.500 unit. Koma pada persamaan berarti pemisah ribuan mengikuti notasi yang ditulis; dalam teks Indonesia kita menggunakan titik ribuan. Bedakan pertanyaan "berapa laba bertanda" dengan "berapa kekurangan". Nilai negatif adalah informasi tentang arah terhadap impas, bukan ukuran kekurangan negatif.

### Pembacaan alat dan kecepatan perubahan

Alat ideal memiliki bacaan acuan 28 unit. Gangguan membuat bacaan turun sebesar 41. Bacaan akhir $28-41=-13$. Itu koordinat pada skala yang diizinkan negatif, bukan jumlah komponen fisik negatif. Jika alat sebenarnya tidak mengizinkan bacaan di bawah nol, model linier sederhana tidak cocok atau bacaan akan terbatasi; soal hipotetis harus menyatakan domain. Kita tidak menganggap semua sensor berperilaku sama.

Sebuah benda berada pada koordinat 11 m pada awal interval dan 3 m pada akhir interval 4 detik kemudian. Perpindahan bersih $3-11=-8$ m. Rata-rata laju perpindahan bertanda $(-8)/4=-2$ m/s. Jika gerak memang lurus tanpa kembali arah, besar kecepatan rata-rata 2 m/s juga merupakan kelajuan rata-rata.

Jika lintasan berbelok atau kembali, kelajuan rata-rata dihitung dari total panjang lintasan, tidak otomatis 2 m/s. Kita membedakan antara perubahan posisi, besar perubahan, dan besaran yang dibagi waktu. Lihat model kelajuan Bab 1.3 B. Tidak perlu menetapkan hukum dinamika untuk mengevaluasi pembagian ini.

## 9. Review eksponen dan prioritas yang relevan

*Kredit akademik:* R2 §3.4.10 hlm. 139, §3.5.7 hlm. 144, §3.6.11 hlm. 152. Bagian ini mempertahankan jenis latihan kumulatif sumber tanpa mengklaim seluruh seksi eksponen sudah selesai.

Kita telah mengenal $x^n$ sebagai perkalian berulang untuk eksponen bulat positif. Sifat $x^m x^n=x^{m+n}$, $(x^m)^n=x^{mn}$ dan $x^m/x^n=x^{m-n}$ (dengan basis nonnol pada pembagian) berasal dari penggabungan atau pencoretan faktor.

Untuk eksponen nol pada basis nonnol, $x^0=1$ adalah ekstensi konsisten: $x^r/x^r=1$, sedangkan formula pangkat memberi $x^{r-r}=x^0$. Jangan memperluas pembahasan ini menjadi hukum $0^0=1$ di aljabar elementer; bentuk itu memerlukan konteks khusus.

Contoh review dengan pangkat dan prioritas:

```math
\frac{5^2-3\cdot2^3}{2^2}
=\frac{25-24}{4}=\frac14.
```

Contoh review pangkat, variabel dan domain, dengan $x,y\ne0$:

```math
\begin{aligned}
\frac{18x^5y^3}{6x^2y}
&=3x^{5-2}y^{3-1}=3x^3y^2,\\
\left(\frac{9a^5b^4}{3a^2b}\right)^2
&=(3a^3b^3)^2=9a^6b^6\quad(a,b\ne0),\\
\frac{(x+3y)^4(2x-1)^5}{(x+3y)^2(2x-1)^3}
&=(x+3y)^2(2x-1)^2.
\end{aligned}
```

Untuk baris terakhir, syarat asal $x+3y\ne0$ dan $2x-1\ne0$ tidak hilang akibat pencoretan. Pengelompokan faktor berlaku untuk ekspresi berkurung sebagaimana bilangan. Jika $x^r$ dengan $r$ bukan eksponen bulat yang sudah dipelajari, jangan meminjam aturan tanpa mengecek syarat.

Semua teknik pangkat di sini merupakan review dari bagian yang sudah dikenalkan. Bab 2.3 akan menata pangkat dan akar secara lebih sistematis, mencakup seluruh seksi sumber terkait termasuk batas dan bentuk ilmiah.

## 10. Latihan bertingkat

Pada tiap kelompok, kerjakan kertas dahulu. Jika diminta nilai eksak, jangan mengganti pecahan dengan pembulatan. Variasi banyak agar kemampuanmu tidak hanya bergantung pada satu pola angka.

### A. Penjumlahan bertanda

1. $19+26$; $(-17)+(-24)$; $0+(-13)$.
2. $(-31)+12$; $27+(-11)$; $-15+15$.
3. $(-24)+(-16)+5$; $14+(-9)+(-3)+7$.
4. $-357+524$; $680+(-935)$.
5. $-3056+(-78)$; $1817+(-948)$.
6. $-3.75+(-2.6)$; $2.125+(-3.8)$.
7. $-0.083+(-1.067)$; $-17.42+9.67$.
8. $-4/5+(-7/10)$; $5/12+(-3/8)$.
9. $-8/15+11/20$; $-13/9+13/9$.
10. $0+0.462$; $-9.25+0$.
11. $[(-7)+(-5)]+[(-4)+(-9)]$.
12. $[12+(-19)]+[8+(-3)]$.
13. $7+[(-14)+5]$; $[4+(-11)]+(-7)$.
14. Gunakan dua cara (kiri-ke-kanan dan pengelompokan): $-11+8+(-19)+23$.
15. Jelaskan mengapa $-7+(-5)$ tidak sama dengan 12.
16. Gambar gerakan pada garis untuk $-4+9$ dan $7+(-12)$.
17. Dengan kalkulator atau hitungan manual cek $-783+246$; tulis cara memasukkan operand negatif dengan benar.

### B. Pengurangan bertanda

18. $21-34$; $-10-16$.
19. $13-(-19)$; $-12-(-17)$.
20. $0-(-25)$; $0-14$; $-8-0$.
21. $12-[-(-12)]$; $-9-(-9)$.
22. $182-296$; $-617-(-95)$.
23. $-8.015-2.31$; $-0.085-(-0.234)-0.079$.
24. $-7/12-5/18$; $-5/8-(-7/12)$.
25. $-11+8-24$; $17-9-(-4)$.
26. $-54-(-87)-(-13)$.
27. $[8+(-13)]-[6+(-9)]$.
28. $(12-7)-(4-11)$; $(5-13)-(2-10)$.
29. $(-5+8)-(3-10)$; $(-11+2)-(7-15)$.
30. $[-9+(-4+7)]-[6-(-2-3)]$.
31. $[3-(-4+9)]-[2-(4-10)]$.
32. Bedakan $18-7-3$ dari $18-(7-3)$, lalu ubah bentuk pertama menjadi hanya penjumlahan bertanda.
33. Buktikan $a-(b-c)=a-b+c$ menggunakan definisi pengurangan.
34. Buktikan $a-b=0$ jika dan hanya jika $a=b$.

### C. Perkalian dan pembagian

35. $7(8)$; $(-6)(-9)$; $11(-3)$; $(-4)12$.
36. $(-1)(-13)(2)$; $(-2)(-3)(-7)$; $(-5)(0)(-8)$.
37. $(-2)(3)(-5)(-4)$; $6(-1)(-2)(5)$.
38. $(-2.4)(-0.5)$ dan $1.25(-0.8)$.
39. $(-7/12)(18/7)$ dan $(-5/9)(-27/10)$.
40. $72/8$; $-63/7$; $48/(-6)$; $(-81)/(-9)$.
41. $0/(-7)$, $-7/0$, $0/0$ (tentukan terdefinisi atau tidak).
42. $(-9.6)/(-1.2)$ dan $2.7/(-0.3)$.
43. $\frac{(-7/10)}{(14/15)}$ dan $\frac{(-3/8)}{(-9/16)}$.
44. Tunjukkan melalui perkalian balik bahwa $-84/(-12)=7$.
45. Hitung $-4^2$, $(-4)^2$, $(-2)^5$ dan $-(-3)^2$.
46. Jika $a,b\ne0$ dan $ab<0$, apa hubungan tanda keduanya? Jelaskan menggunakan bukti aturan tanda.

### D. Ekspresi campuran dan substitusi

47. $5(2-8)$; $-7(1-5)$; $-1(9+4)$.
48. $-4(3-5)+2(-8+3)$.
49. $-6(2-9)+3(5-8)+0(-7)$.
50. $-\{(6-13)+(-5-4)\}$.
51. $-3[(-2+7)-(1-6)]$.
52. $-2[-3(1-6)-4(2+1)]$.
53. $\frac{4(8-3)-3(-2)}{-5-2}$.
54. $\frac{-2(7-3)+(-4)(-3)}{-2(2+1)+4}$.
55. $\frac{-3(2+4)+18}{-2}$; $\frac{7-2(4)}{3-3}$.
56. Sederhanakan $\frac{2^4-3^2}{7}$; $|-2^2+3^2-4^2|$.
57. Untuk $P=R-C$, cari $P$ jika $R=3750,C=4200$.
58. Untuk $z=(x-u)/s$, cari $z$ bila $x=64,u=78,s=2.8$, dan jika $s=0$.
59. Untuk $m=(2r+3)/T$, cari $m$ jika $r=-6,T=3$; kemudian jika $T=-3$.
60. Untuk formula $F=4(p_1-p_2)r^4$ yang diberikan, evaluasi $p_1=7,p_2=9,r=3$.
61. Untuk $P=n(n-1)(n-2)$, ambil $n=-2$; lalu evaluasi $Q=n(n-1)(n-2)(n-3)$ dengan nilai $n$ yang sama.
62. Untuk $S=\frac{n(n-2)(n-4)}{2n}$, evaluasi dengan $n=-3$. Apakah dapat dievaluasi untuk $n=0$ pada formula asli?

### E. Penerapan dan evaluasi review

63. Pagi $-11^\circ$C, siang naik $8^\circ$C, sore turun 6 derajat. Tentukan suhu siang dan sore, serta perubahan total bertanda.
64. Suhu tinggi $18^\circ$C dan rendah $-9^\circ$C. Berapa perubahan bertanda dari tinggi ke rendah dan besar penurunan?
65. Saldo awal 47.25 unit, setoran 90.00, pengeluaran 78.50. Tentukan saldo benar dan tampilan jika setoran tak tercatat.
66. Utang awal 14 unit, pinjaman tambahan 9, pembayaran 6. Nyatakan saldo relatif terhadap utang dengan tanda dan besar utang.
67. Proyek hipotetis perlu penjualan 29.500 unit untuk impas; penjualan aktual 22.750. Tentukan selisih bertanda dan besar kekurangan.
68. Alat menunjukkan 31 saat normal. Pembacaan turun 44 unit. Apa hasil akhir dalam model skala bertanda?
69. Koordinat bergerak dari 12 m ke $-3$ m dalam 5 detik. Hitung perpindahan dan rata-rata laju perpindahan bertanda. Apa tambahan informasi yang dibutuhkan untuk total panjang lintasan?
70. Hitung $\frac{6^2-4\cdot2^3}{2^2}$ dan $|1|+|{-4}|^2+|{-2}|^2$.
71. Sederhanakan $\frac{21a^6b^3c^5}{7b^2c^3}$ dengan $b,c\ne0$.
72. Sederhanakan $\left(\frac{10a^7b^4}{5a^3b}\right)^3$ dengan $a,b\ne0$.
73. Sederhanakan $\frac{(3x+1)^6(x-y)^5}{(3x+1)^2(x-y)^3}$; tulis domain awal.
74. Sederhanakan $\frac{(2x^2 y^3)^2(3x^4y^2)^0}{4x^3y^2}$ dengan $x,y\ne0$, serta $(x^n y^{2t})^3$ untuk $n,t$ bulat nonnegatif dan basis nonnol.
75. Kembangkan $5x(2y-7)$ dan daftar asli positif dengan $-2<x\le4$. Bandingkan $-8,-5$; tentukan $-7+(-4)$ serta $-3-(-9)$.
76. Hitung $-1538.75+(-6281.125)$, dan cek dengan kalkulator; hitung juga $\frac{3(6^2-2\cdot2^3)}{2^2}$.
77. Hitung $\left|-\left(3^2+2^2-4^2\right)\right|$ dan evaluasi formula soal 60 pada $p_1=8,p_2=5,r=2$.

## 11. Pembahasan latihan

1. $45,-41,-13$. Dua tanda pertama sejenis pada masing-masing penjumlahan; nol identitas.
2. $-19,16,0$. Pada lawan bermagnitudo sama keduanya saling membatalkan.
3. $-40+5=-35$; $14-9-3+7=(14+7)-(9+3)=9$.
4. $524-357=167$; $680-935=-255$.
5. $-(3056+78)=-3134$; $1817-948=869$.
6. $-(3.75+2.60)=-6.35$; $-(3.800-2.125)=-1.675$.
7. $-(0.083+1.067)=-1.150=-1.15$; $17.42>9.67$, jadi $-(17.42-9.67)=-7.75$.
8. $(-8-7)/10=-15/10=-3/2$; $(10-9)/24=1/24$.
9. $(-32+33)/60=1/60$; kedua lawan, 0.
10. $0.462$ dan $-9.25$.
11. $-12+(-13)=-25$.
12. $-7+5=-2$.
13. $7+(-9)=-2$; $-7+(-7)=-14$.
14. Kiri-ke-kanan: $-3-19+23=-22+23=1$. Pengelompokan: $(8+23)-(11+19)=31-30=1$.
15. Kedua operand negatif, jumlah magnitudo $7+5=12$, tanda hasil negatif, jadi $-12$, bukan positif.
16. Mulai di $-4$ lalu maju sembilan kanan sampai 5; mulai di 7 lalu bergerak dua belas kiri ke $-5$. Panjang gerak dari nilai mutlak operand kedua.
17. $-(783-246)=-537$. Masukkan 783 lalu tombol ubah tanda $\pm$, tambah 246; atau ekspresi $(-783)+246$.
18. $21+(-34)=-13$; $-10+(-16)=-26$.
19. $13+19=32$; $-12+17=5$.
20. $25,-14,-8$.
21. $-(-12)=12$ maka $12-12=0$; $-9+9=0$.
22. $182+(-296)=-114$; $-617+95=-522$.
23. $-(8.015+2.310)=-10.325$; $-0.085+0.234-0.079=0.070=0.07$.
24. $(-21-10)/36=-31/36$; $(-15+14)/24=-1/24$.
25. $-3-24=-27$; $17-9+4=12$.
26. $-54+87+13=46$.
27. $-5-(-3)=-5+3=-2$.
28. $5-(-7)=12$; $-8-(-8)=0$.
29. $3-(-7)=10$; $-9-(-8)=-1$.
30. $[-9+3]-[6-(-5)]=-6-11=-17$.
31. $[3-5]-[2-(-6)]=-2-8=-10$.
32. Pertama $(18-7)-3=8$; kedua $18-4=14$. Bentuk pertama $18+(-7)+(-3)$.
33. $a-(b-c)=a+[-(b+(-c))]=a+(-b)+[-(-c)]=a-b+c$, karena invers aditif unik dan hukum lawan jumlah.
34. Jika $a-b=0$, tambahkan $b$ dua sisi sehingga $a=b$. Jika $a=b$, $a-b=a-a=0$.
35. $56,54,-33,-48$.
36. $26,-42,0$. Dua negatif pada pertama, tiga pada kedua, faktor nol pada ketiga.
37. $-120$ karena tiga faktor negatif; $60$ karena dua negatif.
38. $1.2$ dan $-1$.
39. $-(7\cdot18)/(12\cdot7)=-3/2$; $(5\cdot27)/(9\cdot10)=3/2$.
40. $9,-9,-8,9$.
41. $0$ terdefinisi; $-7/0$ tidak punya calon hasil bagi; $0/0$ tidak mempunyai calon tunggal.
42. $96/12=8$, positif; $-(27/3)=-9$.
43. $(-7/10)(15/14)=-3/4$; $(-3/8)(-16/9)=2/3$. Pembagi kedua ekspresi nonnol.
44. $(-12)\cdot7=-84$, sesuai definisi hasil bagi, sehingga benar.
45. $-(4^2)=-16$; $(-4)(-4)=16$; lima faktor $-2$ memberi $-32$; pangkat $(-3)^2=9$ lalu minus luar memberi $-9$.
46. Berlainan tanda; keduanya nonnol dan tanda sejenis akan menghasilkan positif. Sebaliknya berlainan tanda memberi negatif.
47. $5(-6)=-30$; $-7(-4)=28$; $-1(13)=-13$.
48. $-4(-2)+2(-5)=8-10=-2$.
49. $-6(-7)+3(-3)+0(-7)=42-9=33$.
50. $-\{(-7)+(-9)\}=-(-16)=16$.
51. $-3[5-(-5)]=-3(10)=-30$.
52. $-2[-3(-5)-4(3)]=-2[15-12]=-6$.
53. Pembilang $4(5)-3(-2)=20+6=26$, penyebut $-7$, hasil $-26/7$.
54. Pembilang $-2(4)+12=4$, penyebut $-6+4=-2$, hasil $-2$.
55. Pembilang pertama $-18+18=0$, penyebut $-2$, hasil 0. Kedua penyebut nol, tidak terdefinisi meskipun pembilang $-1$.
56. $(16-9)/7=1$. $|-(4)+9-16|=|-11|=11$.
57. $3750-4200=-450$, laba bertanda negatif.
58. $(64-78)/2.8=-14/2.8=-5$. Untuk $s=0$, rumus asli tidak terdefinisi.
59. Pembilang $2(-6)+3=-9$. Jika $T=3$, hasil $-3$; jika $T=-3$, hasil 3.
60. $4(7-9)3^4=4(-2)(81)=-648$. Ini evaluasi formula yang diberi, bukan bukti rumus fisika.
61. $(-2)(-3)(-4)=-24$; $(-2)(-3)(-4)(-5)=120$.
62. $[(-3)(-5)(-7)]/(-6)=(-105)/(-6)=35/2$. Jika $n=0$, penyebut nol pada formula asli. Sederhanakan hanya untuk $n\ne0$.
63. Siang $-11+8=-3^\circ$C; sore $-3-6=-9^\circ$C; total perubahan $-9-(-11)=+2^\circ$C. Naik kecil dari pagi walaupun sore turun dari siang.
64. Perubahan $-9-18=-27^\circ$C, besar penurunan 27 derajat Celsius.
65. Benar $47.25+90-78.50=58.75$. Tanpa catatan setoran $47.25-78.50=-31.25$. Selisih 90 sesuai asumsi.
66. Saldo utang bertanda $-14-9+6=-17$. Besar utang 17 unit.
67. $22{,}750-29{,}500=-6{,}750$; kekurangan 6.750 unit.
68. $31-44=-13$. Interpretasi hanya untuk skala yang mengizinkan nilai negatif.
69. Perpindahan $-3-12=-15$ m; laju bertanda rata-rata $-15/5=-3$ m/s. Lintasan aktual atau informasi gerak tanpa balik arah diperlukan untuk panjang lintasan total.
70. $(36-32)/4=1$; $1+16+4=21$.
71. $3a^6bc^2$, syarat $b,c\ne0$ tetap.
72. $(2a^4b^3)^3=8a^{12}b^9$, dengan $a,b\ne0$.
73. $(3x+1)^4(x-y)^2$, syarat $3x+1\ne0$ dan $x-y\ne0$ dari penyebut asal.
74. $(2x^2y^3)^2=4x^4y^6$ dan $(3x^4y^2)^0=1$ karena basis nonnol; bagi $4x^3y^2$ memberi $xy^4$. Kedua $(x^ny^{2t})^3=x^{3n}y^{6t}$.
75. $10xy-35x$. Asli positif: 1,2,3,4. $-8<-5$; $-7+(-4)=-11$; $-3-(-9)=6$.
76. $-(1538.750+6281.125)=-7819.875$, keduanya negatif. Kedua $3(36-16)/4=60/4=15$.
77. $|- (9+4-16)|=|3|=3$. Formula bersyarat $4(8-5)2^4=4\cdot3\cdot16=192$.

## 12. Evaluasi penguasaan tanpa kunci

1. Berikan aturan penjumlahan tanda sejenis, berbeda dan nol, serta alasan aljabar untuk masing-masing.
2. Hitung $[-10+(-4)]+[12+(-3)]$ dengan dua cara yang sah.
3. Hitung $-0.035+2.01-(-0.025)$.
4. Hitung $\frac{-7}{9}+\frac{2}{3}-\left(-\frac{1}{6}\right)$ dengan tepat.
5. Gambar perpindahan garis untuk $-6-(-11)$. Jelaskan makna pengurangan dengan invers.
6. Sederhanakan $[-7+(2-5)]-[6-(-1-4)]$.
7. Buktikan $0-a=-a$ dan $a-(b+c)=a-b-c$, tanpa memakai contoh tunggal.
8. Hitung $(-1.2)(-0.75)(-5)$ dan $\frac{(-4/7)}{(-12/21)}$.
9. Hitung $\frac{-38}{-2}$, $\frac{38}{-2}$, $\frac0{-2}$, $\frac{-2}{0}$, jelaskan kasus terakhir.
10. Buktikan tanda hasil bagi dari tanda produk dan syarat pembagi nonnol.
11. Hitung $\frac{-4(2-8)+3(1-7)}{-(3+1)+7}$, sebutkan penyebutnya.
12. Hitung $-3[-2(1-7)-5(-2+4)]$.
13. Temukan selisih antara $(-5)^3$ dan $-5^2$ serta jelaskan basis masing-masing.
14. Diberikan $A=(3s+2)/t$, evaluasi $s=-4,t=-2$; sebut domain dan makna hasil bila formula hanyalah ekspresi.
15. Diberikan $F=3(p_1-p_2)r^4$ dengan $p_1=4,p_2=6,r=2$; substitusikan, lalu jelaskan mengapa tidak otomatis menjadi pembuktian model fisik.
16. Pada pukul 06.00 suhu $-8^\circ$C. Naik 15 derajat dan turun 4 derajat. Tentukan hasil akhir dan besar perubahan total.
17. Dalam model saldo, mulai 25, tambah 60, kurangi 57. Berapa saldo benar dan saldo bila setoran tidak tercatat?
18. Untuk proyek impas dengan biaya 18.000 unit dan pendapatan 16.800, nyatakan laba bertanda dan besar kekurangan.
19. Sederhanakan $\frac{(u+v)^5(u-v)^3}{(u+v)^2(u-v)}$; domain harus tetap dicantumkan.
20. Jelaskan mengapa evaluasi pecahan yang setelah dicoret tidak memperlihatkan penyebut lagi tetap bisa melarang nilai masukan tertentu. Buat contoh sendiri.

Target 32 dari 40 poin (2 per soal). Kegagalan pada tanda, domain pembagian atau penafsiran perubahan bertanda wajib diperbaiki meskipun total skor tinggi. Jika hanya salah hitung tetapi konsep benar, kerjakan latihan dengan angka baru untuk memperbaiki akurasi. Jika arah operasi salah, ulangi gambar garis dan definisi sampai mampu menjelaskannya dari prinsip.

## 13. Ringkasan dan jejak sumber

Bab 2.1 kini membangun real, garis dan urutan, tanda, nilai mutlak, aksioma operasi serta sistem dua elemen, kemudian menuntun keterampilan penjumlahan/pengurangan/perkalian/pembagian, substitusi dan penerapan.

Kita tidak sekadar memakai kaidah tanda: kita membuktikannya di bagian 2.1 B, memilih prosedur yang sah di 2.1 C, dan menghubungkannya dengan arah serta domain dari bagian A. Review pangkat mempertahankan jenis latihan kumulatif Ellis.

Bab 2.2 selanjutnya mengembangkan pertidaksamaan satu variabel, bukti aturan urutan dan penggambaran solusi. Bab 2.3 menata eksponen lebih lengkap. Materi radikal pada R1 Bab 3 §2 tetap belum ditutup sampai 3.3–3.4.

- [R2](../../REFERENCES.md#r2), Ellis–Burzynski, *Elementary Algebra*, edisi koleksi revisi 2009/PDF 2010. §3.4 hlm. 132–139 (hingga sebelum §3.5), §3.5 hlm. 139–144 (hingga sebelum §3.6), §3.6 hlm. 144–152. Kredit metode menggunakan nilai mutlak, angka bertanda, kalkulator, garis bilangan, pengelompokan, substitusi, aplikasi dan review kumulatif. Semua latihan bab ini baru.
- [R1](../../REFERENCES.md#r1), Lang, *Basic Mathematics*, 1971, Bab 3 §§1–2 hlm. 61–70. Kredit hukum real dan sifat kepositifan yang telah diajarkan pada 2.1 A–B dan digunakan di sini. Sisa pembahasan akar tetap dipetakan.
- [H16](../../REFERENCES.md#h16), kosakata operasi, evaluasi, kalkulator dan konteks penerapan.
