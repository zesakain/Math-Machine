# Bab 1.3 — Persamaan linear: mempertahankan himpunan solusi

*Bagian A: teknik dan pembuktian. Bagian B akan menerapkan teknik ini pada terjemahan verbal, pengukuran, perjalanan, campuran, dan masalah terapan.*

Prasyarat: Bab 0.1–0.3 tentang operasi bilangan bulat dan rasional, serta Bab 1.1–1.2 tentang bahasa aljabar dan hukum operasi.

## 1. Apa yang sebenarnya kita cari?

Bayangkan suatu kotak berisi sejumlah keping yang belum diketahui. Setelah lima keping ditambahkan, ada 17 keping. Dalam model sederhana ini, tulis $x$ untuk hitungan keping awal. Pernyataan faktanya menjadi

```math
x+5=17.
```

Tanda sama dengan tidak menyuruh kita menghitung segala sesuatu di sebelah kiri lalu menuliskan hasil di sebelah kanan; di sini kedua ruas telah menyatakan dua ekspresi yang harus mempunyai nilai sama. Tugas kita mencari **semua nilai yang diperbolehkan** untuk $x$ sehingga kesetaraan benar.

Jika kita mencoba $x=12$, maka $12+5=17$. Itu membuktikan 12 sebuah solusi. Namun, apakah nilai lain mungkin? Hanya menguji 12 tidak menjawab pertanyaan ini. Kita ingin suatu prosedur yang memastikan tidak ada solusi yang hilang atau terlewat, bukan sekadar menebak satu nilai yang cocok.

### 1.1 Kamus istilah

- **Persamaan** (*equation*, akar kata Latin *aequare*, membuat sama; dibahas di Bab 1.1). Pernyataan kesetaraan antara dua ekspresi. Contoh $2x+7=11$. Noncontoh $2x+7$ sendiri hanya ekspresi; $2x+7<11$ adalah pertidaksamaan.
- **Solusi** atau penyelesaian (*solution*, berkaitan dengan Latin *solvere*, melepaskan atau menguraikan). Suatu nilai peubah yang membuat persamaan benar sekaligus memenuhi syarat semula. **Menyelesaikan** persamaan berarti menentukan seluruh solusi, bukan hanya salah satunya.
- **Substitusi** (*substitution*, Latin *substituere*, menempatkan sebagai pengganti). Mengganti peubah dengan nilai atau ekspresi yang diperbolehkan, di semua tempat kemunculannya. Untuk $x=-3$, ekspresi $4x-x^2$ menjadi $4(-3)-(-3)^2=-21$, bukan $4-3-3^2$.
- **Domain** (*domain*, bersumber pada Latin *dominium*, wilayah penguasaan). Kumpulan nilai yang boleh digunakan. Kita akan membedakan domain yang ditentukan konteks dan domain tempat ekspresi benar-benar terdefinisi; keduanya harus dipenuhi. Contoh: $x$ hitungan keping berarti bilangan bulat nonnegatif. Dalam persamaan $1/(x-2)=4$, nilai 2 dilarang meski domain dasarnya rasional atau real.
- **Isolasi** (*isolate*, dari jalur Italia *isola*, pulau, menuju Prancis dan Inggris). Menempatkan peubah target sendiri pada satu ruas, sementara ruas lain tidak mengandung peubah tersebut. $x=3a+4$ sudah diisolasi untuk $x$; $x=2x+7$ belum.

Untuk bab ini gunakan bilangan rasional $\mathbb Q$ sebagai domain perhitungan umum kecuali dinyatakan lain. Hukum yang kita gunakan berlaku juga untuk real $\mathbb R$; nanti pada 2.1 kita mengembangkan fondasi real lebih luas. Model nyata dapat mempersempit domain menjadi bulat, nonnegatif, atau interval tertentu. Pernyataan $5x=2$ mempunyai solusi $2/5$ pada rasional, tetapi tidak pada bulat. Jadi “tidak punya solusi” harus merujuk pada domain yang sedang dipakai.

### 1.2 Himpunan solusi

*Set* adalah himpunan atau kumpulan objek tanpa pengulangan. Dalam notasi kita, himpunan solusi persamaan $E$ pada domain $D$ adalah

```math
S(E;D)=\{t\in D: E(t)\text{ terdefinisi dan benar}\}.
```

Baca notasi itu dari kiri ke kanan: kumpulan semua $t$ yang merupakan anggota $D$, lalu memenuhi kondisi setelah tanda titik dua. Untuk $x+5=17$ pada rasional, himpunannya $\{12\}$. Jika tidak ada anggota, kita tulis $\varnothing$, himpunan kosong. Ini bukan himpunan $\{0\}$; yang terakhir mempunyai tepat satu anggota, yaitu nol.

Himpunan solusi bisa berisi satu nilai, banyak nilai, seluruh domain, atau tidak ada nilai. Tiga persamaan yang kelihatannya hampir sama dapat memberi tiga hasil sepenuhnya berbeda:

| Persamaan | Penyederhanaan sah | Himpunan solusi pada $\mathbb Q$ |
|---|---|---|
| $4x=12$ | $x=3$ | $\{3\}$ |
| $4x=4x$ | $0=0$ | $\mathbb Q$ |
| $4x=4x+3$ | $0=3$ | $\varnothing$ |

**Epistemologi:** definisi himpunan solusi menetapkan objek yang dicari. Bukti selanjutnya harus menjelaskan mengapa transformasi mempertahankan objek ini. Contoh numerik berguna untuk memeriksa tetapi tidak menentukan semua solusi.

*Kredit: [R2 Ellis–Burzynski, Elementary Algebra, §5.2 hlm. 278–280](../../REFERENCES.md#r2): tipe persamaan, penyelesaian, persamaan ekuivalen, persamaan literal; [H10](../../REFERENCES.md#h10) untuk terminologi.*

## 2. Persamaan bukan semuanya mempunyai sifat yang sama

### 2.1 Identitas, kontradiksi dan persamaan bersyarat

**Identitas** (*identity*; dari keluarga kata Latin *idem*, yang sama) adalah persamaan yang benar bagi setiap nilai yang diperbolehkan dalam domain. Contoh $9(x+2)=9x+18$ merupakan identitas pada seluruh rasional karena hukum distribusi. Tidak perlu menguji semua angka satu per satu: hukum distribusi membuktikan semua sekaligus.

**Kontradiksi** (*contradiction*; Latin *contradicere*, berkata menentang) pada konteks klasifikasi persamaan berarti persamaan tidak benar untuk nilai mana pun dalam domain yang tidak kosong. Contoh $3y-2=3y+5$. Kurangi $3y$ dari kedua ruas: $-2=5$. Pernyataan ini salah, sehingga tidak ada $y$ yang dapat memenuhinya.

**Persamaan bersyarat** (*conditional equation*) adalah persamaan yang benar untuk sebagian nilai yang diperbolehkan dan salah untuk sebagian lainnya. Contoh $4x+2=18$ benar hanya untuk $x=4$ pada $\mathbb Q$. Kata *conditional* berkaitan dengan Latin *condicio*, syarat atau ketentuan. Kata bersyarat di sini menyatakan ketergantungan kebenaran pada pilihan nilai, bukan operasi if-then dalam pemrograman.

Domain penting. Persamaan $5x=10$ bersyarat pada $\mathbb Q$, tetapi merupakan identitas apabila domain yang sengaja ditetapkan hanya $\{2\}$. Sementara $x/x=1$ merupakan identitas pada $\mathbb Q\setminus\{0\}$, bukan persamaan yang benar untuk semua rasional termasuk nol. Tanda garis miring terbalik pada himpunan berarti membuang anggota yang disebutkan.

Jika persamaan sama sekali tidak terdefinisi pada domain yang diberikan, misalnya $x/0=2$, tidak cukup menyebutnya kontradiksi numerik: kita terlebih dahulu menemukan bahwa domain ekspresi kosong. Sumber kekeliruan adalah pembagian tanpa makna, bukan kesetaraan angka salah. Jangan menerapkan klasifikasi yang mengasumsikan adanya nilai yang diperbolehkan tanpa memeriksa hal ini.

### 2.2 Ekuivalensi: tujuan setiap perubahan bentuk

Dua persamaan pada domain yang sama ekuivalen bila himpunan solusinya identik. Kata *equivalent* sudah dijelaskan pada 0.3: yang dipertahankan adalah nilai atau objek matematis, dalam bab ini himpunan solusi.

Contoh:

```math
3x+11=2\quad\Longleftrightarrow\quad3x=-9
\quad\Longleftrightarrow\quad x=-3 .
```

Dari kiri ke kanan, kita bisa mendapatkan hasil. Dari kanan ke kiri, kita bisa kembali ke pernyataan awal. Karena setiap perubahan dapat dibalik, setiap solusi semula tetap solusi, dan tidak ada solusi baru yang diciptakan. Persamaan $x+6=11$ dan $2x=10$ juga ekuivalen pada rasional, meskipun tampilannya berbeda.

Sebaliknya, $x=6$ berimplikasi $x^2=36$, tetapi $x^2=36$ tidak berimplikasi $x=6$. Nilai $-6$ memenuhi yang kedua tetapi bukan yang pertama. Keduanya mempunyai himpunan solusi berbeda. Lambang $\Longrightarrow$ berarti implikasi searah; jangan menyulapnya menjadi $\Longleftrightarrow$ tanpa bukti arah balik.

Anak panah bukan tanda sama dengan antarpersamaan. Persamaan adalah pernyataan. Menuliskan dua persamaan pada baris berbeda dengan lambang ekuivalensi menyatakan hubungan antarpernyataan, bukan bahwa semua ekspresi yang tampak di antaranya mempunyai nilai numerik yang sama.

*Kredit: [R2 §5.2 hlm. 278–280](../../REFERENCES.md#r2), klasifikasi dan ekuivalensi; [R1 Lang, Basic Mathematics, Bab 1 §5 hlm. 37–39 dan §6 hlm. 42–46](../../REFERENCES.md#r1), transformasi dengan hukum operasi.*

## 3. Operasi yang aman: penjumlahan dan pengurangan

Membayangkan dua wadah yang seimbang membantu intuisi, tetapi bukti kita bukan rekonstruksi mekanika timbangan. Kita mempunyai hukum aljabar dari 1.2.

**Teorema (sifat kesetaraan penjumlahan).** Bila $L(x)$ dan $R(x)$ terdefinisi, untuk setiap $k$ yang juga terdefinisi pada domain tersebut,

```math
L(x)=R(x)\quad\Longleftrightarrow\quad L(x)+k=R(x)+k.
```

Bukti arah maju: nilai ruas sama, mengganti satu dengan yang lain dalam penjumlahan menghasilkan nilai sama. Arah balik: tambahkan $-k$ ke kedua ruas, kelompokkan $k+(-k)=0$, lalu gunakan $a+0=a$. Jadi kedua persamaan mempunyai solusi yang sama, bahkan jika $k$ bergantung pada $x$, asalkan $k$ terdefinisi untuk semua nilai domain. Pengurangan adalah penjumlahan dengan lawan, maka juga dapat dibalik.

### 3.1 Bentuk $x+a=b$

Untuk bilangan tetap $a,b$, kurangi $a$ dari kedua ruas, bukan mendorong huruf melewati tanda sama dengan.

```math
\begin{aligned}
x+a &= b\\
(x+a)-a &= b-a\\
x+(a-a) &= b-a\\
x+0 &= b-a\\
x &= b-a.
\end{aligned}
```

Dari baris pertama ke kedua adalah sifat kesetaraan pengurangan; dari baris kedua ke ketiga asosiativitas; berikutnya invers aditif dan unsur nol. Karena langkah aman dua arah, solusi unik $b-a$. Contoh $p+18=-7$: $p=-7-18=-25$. Cek $-25+18=-7$.

Untuk $x-a=b$, tambahkan $a$ ke kedua ruas, sehingga $x=b+a$. Contoh $y-(-4)=15$: di sini $a=-4$, bukan 4; $y=15+(-4)=11$. Cek $11-(-4)=15$.

Contoh desimal $w-14.382=-7.256$. Tambahkan 14.382: $w=7.126$, lalu substitusi $7.126-14.382=-7.256$. Memindahkan titik atau mengabaikan angka desimal tidak diperlukan; prosedur sama.

### 3.2 Mengapa jalan pintas “pindah ruas ganti tanda” dapat berbahaya

Setelah latihan cukup banyak, kita bisa menulis $x-6=13\Longleftrightarrow x=13+6$ langsung. Ini singkatan sah untuk menambahkan 6 ke kedua ruas. Akan tetapi, aturan verbal “pindah ruas ganti tanda” tanpa mengenali operasi mengarah pada kesalahan.

Misalnya $6x=18$. Menulis $x=18-6$ salah karena operasi awal adalah perkalian. Kita tidak sedang menghilangkan suku tambahan 6. Untuk menghilangkan faktor 6 diperlukan kebalikannya. Jika kelak seseorang menulis $x+5=9\Rightarrow x=9/5$, ia menggunakan invers perkalian terhadap sebuah operasi penjumlahan; jenis operasi tidak cocok.

Cara bertanya sebelum bertindak: *apa yang dilakukan terhadap peubah?* Lalu *operasi mana yang mengembalikannya?* Jangan menerapkan kata “pindah” pada tanda atau angka yang kebetulan muncul.

*Kredit: [R2 §5.2 hlm. 280–284 sampai sebelum §5.3](../../REFERENCES.md#r2), metode invers aditif, nilai negatif/desimal dan verifikasi substitusi.*

## 4. Operasi yang aman: perkalian dan pembagian

**Teorema (sifat kesetaraan perkalian).** Untuk $k\ne0$,

```math
L(x)=R(x)\quad\Longleftrightarrow\quad kL(x)=kR(x).
```

Arah maju benar karena mengganti nilai sama mempertahankan perkalian. Arah balik: kalikan kedua ruas dengan $k^{-1}$, sehingga $k^{-1}k=1$ dan $1L=L$, $1R=R$. Pembagian nonnol adalah perkalian dengan invers. Syarat $k\ne0$ esensial; jika $k=0$, perkalian seluruh ruas menghasilkan $0=0$ untuk semua nilai, bahkan jika persamaan awal tidak pernah benar.

Jika faktor adalah ekspresi peubah atau parameter, kita harus mengecek nonnol pada domain atau memecah kasus. Ini lebih penting daripada tanda plus/minus. Mengalikan kedua ruas oleh bilangan negatif tidak membalik tanda sama dengan, karena kesetaraan tetap kesetaraan; pertidaksamaan nanti mempunyai aturan yang berbeda.

### 4.1 Tiga kemungkinan untuk $ax=b$

Jika $a$ bilangan nonnol,

```math
ax=b\quad\Longleftrightarrow\quad
\frac{ax}{a}=\frac ba\quad\Longleftrightarrow\quad x=\frac ba .
```

Contoh $-14x=9$ memberi $x=-9/14$. Kita tidak memaksakan jawaban bulat hanya karena koefisien dan konstanta bulat. Cek $(-14)(-9/14)=9$.

Jika $a=0$, membagi oleh $a$ tidak sah. Persamaan menjadi $0x=b$.

- Jika $b=0$, setiap $x$ di domain merupakan solusi.
- Jika $b\ne0$, tidak ada solusi.

Kedua cabang ini adalah konsekuensi $0x=0$. Jangan menulis “$x=b/0$”: representasi itu tidak mempunyai arti aritmetis.

### 4.2 Bentuk $x/a=b$

Jika $a\ne0$ sejak domain awal, kalikan kedua ruas oleh $a$:

```math
\frac xa=b
\quad\Longleftrightarrow\quad a\frac xa=ab
\quad\Longleftrightarrow\quad x=ab.
```

Contoh $z/(-8)=3/5$. Maka $z=(-8)(3/5)=-24/5$. Pembagian kembali oleh $-8$ menghasilkan $3/5$. Jika $a=0$, persamaan asal tidak terdefinisi. Ini berbeda dari kasus $0x=0$ yang memiliki semua solusi.

### 4.3 Koefisien pecahan, dua metode

Selesaikan $(7/12)y=-5/9$.

Metode pertama: hilangkan penyebut 12 dengan mengalikan kedua ruas oleh 12; hasil $7y=-60/9=-20/3$. Bagi 7: $y=-20/21$.

Metode kedua: koefisien $7/12$ punya invers $12/7$. Kalikan kedua ruas langsung:

```math
\frac{12}{7}\frac7{12}y
=\frac{12}7\left(-\frac59\right)=-\frac{20}{21}.
```

Keduanya ekuivalen. Metode kedua memilih invers dari seluruh koefisien; pertama menggunakan dua langkah yang mudah diikuti. Cek $7(-20/21)/12=-5/9$. Jika soal dengan desimal $2.75w=0.94$, solusi eksak $w=94/275$. Untuk jawaban dua tempat desimal, $w\simeq0.34$, tetapi substitusi 0.34 menghasilkan 0.935, bukan 0.94. Selalu bedakan jawaban eksak dan aproksimasi yang diminta. Cek bentuk pecahan sebelum pembulatan.

**Noncontoh:** dari $x(x-4)=8(x-4)$ tidak otomatis diperoleh $x=8$. Bila $x=4$, kedua sisi nol; bila $x\ne4$, pembatalan faktor memberi $x=8$. Himpunan solusi $\{4,8\}$. Persamaan ini bukan linear setelah semua ekspresi diekspansi atau difaktorkan, tetapi contoh menunjukkan mengapa pencoretan peubah dapat menghapus solusi. Kita akan mempelajari faktorisasi kuadrat di 4.3.

*Kredit: [R2 §5.3 hlm. 284–290 sebelum §5.4](../../REFERENCES.md#r2), sifat kesetaraan kali/bagi, koefisien pecahan, invers dan metode dua langkah; [R1 §6 hlm. 42–45](../../REFERENCES.md#r1), invers dan hukum pencoretan.*

## 5. Persamaan linear satu peubah: pola umumnya

*Linear* berakar pada keluarga kata Latin *linea*, garis. Hubungannya dengan garis lurus akan tampak di bab koordinat. Untuk satu peubah, persamaan linear mempunyai bentuk $ax+b=0$ setelah penyederhanaan, dengan $a,b$ bilangan tetap; dalam pengertian ketat berderajat satu $a\ne0$.

Bentuk $a=0$ disebut kasus degenerat (dari Latin *degenerare*, menyimpang dari jenis), yaitu batas ketika koefisien linear hilang, dan harus tetap kita tangani. Sebuah persamaan boleh ditulis $ax+b=cx+d$ selama semua ruas adalah bentuk $ux+v$, yaitu kelipatan peubah ditambah konstanta.

Mengapa bukan pula $x^2+1=8$? Pangkat peubah dua tidak dapat diubah menjadi bentuk derajat satu dengan sekadar menjumlahkan atau mengalikan konstanta nonnol. Kadang derajat lebih tinggi terlihat pada awal, tetapi saling membatalkan, misalnya $x^2+2x=x^2+7$, yang ekuivalen dengan $2x=7$. Kita mengklasifikasi bentuk yang telah disederhanakan sambil menyimpan semua syarat.

### 5.1 Mundur dari urutan operasi

Misalkan $5x-12=8$. Ekspresi kiri dibentuk dengan mengalikan $x$ oleh 5, kemudian mengurangi 12. Untuk menemukan nilai awal, batalkan operasi terakhir dulu, baru operasi sebelumnya:

```math
\begin{aligned}
5x-12 &=8\\
5x-12+12&=8+12\\
5x&=20\\
x&=4.
\end{aligned}
```

Cek $5(4)-12=8$. Cara lain: jika dikali atau dibagi terlebih dahulu, setiap suku pada kedua ruas tetap harus ikut operasi. Bagi 5 dari awal: $x-12/5=8/5$, lalu tambah $12/5$ menghasilkan 4. Invers operasi dari luar ke dalam biasanya efektif, tetapi bukan satu-satunya urutan sah.

Untuk $3(x-7)=15$, urutan pembentukan dari peubah adalah mengurangi 7, lalu mengalikan 3. Karena itu membagi 3 terlebih dahulu memberi $x-7=5$, lalu $x=12$. Atau distribusikan 3 menjadi $3x-21=15$, isolasi dengan penjumlahan lalu pembagian. Dua jalur tersebut identik himpunan solusinya. Aturan membalik urutan operasi harus menghormati tanda kurung sekarang, bukan selalu “tambah dulu kemudian bagi” tanpa melihat struktur ekspresi.

### 5.2 Kedua ruas memiliki peubah

Selesaikan $8x-19=3x+6$.

```math
\begin{aligned}
8x-19-3x&=3x+6-3x\\
5x-19&=6\\
5x&=25\\
x&=5.
\end{aligned}
```

Baris pertama: kurangi $3x$ dari kedua ruas. Tidak masalah operasi itu bergantung pada $x$, karena $3x$ terdefinisi di semua domain. Pengurangan mengumpulkan suku sejenis di satu ruas. Tambah 19 pada kedua ruas, bagi 5, dan selesai. Cek kiri 21, kanan 21.

Bisa juga memilih sisi kanan: kurangi $8x$ sehingga $-19=-5x+6$. Kurangi 6: $-25=-5x$. Bagi $-5$ memperoleh $5=x$. Simetri kesetaraan memberi $x=5$. Jika seseorang merasa semua langkah harus selalu menghasilkan $x$ di sebelah kiri, ingat bahwa tanda sama dengan tidak punya arah yang sakral.

### 5.3 Teorema lengkap untuk $ax+b=cx+d$

Anggap $a,b,c,d$ rasional dan domain peubah $\mathbb Q$ (atau $\mathbb R$). Kurangi $cx$ dan $b$ dari kedua ruas, sehingga

```math
ax+b=cx+d\quad\Longleftrightarrow\quad(a-c)x=d-b.
```

- Jika $a-c\ne0$, tepat satu solusi $x=(d-b)/(a-c)$.
- Jika $a-c=0$ dan $d-b=0$, semua nilai domain adalah solusi.
- Jika $a-c=0$ dan $d-b\ne0$, tidak ada solusi.

Bukti: terapkan klasifikasi $kx=m$ dari 4.1. Setelah memperoleh nilai kandidat, syarat domain semula tetap harus terpenuhi. Untuk domain terbatas seperti bulat nonnegatif, ambil irisan himpunan solusi hasil aljabar dengan domain itu. Misalnya $8x=13$ pada domain hitungan manusia mempunyai calon rasional $13/8$ tetapi tidak ada solusi yang sesuai model hitungan orang.

Ini memberi jawaban umum, bukan hanya algoritme yang kebetulan berhasil pada banyak contoh. Jika semua operasi sah dan domain dicatat, kita tahu cakupan solusinya.

*Kredit: [R2 §5.4 hlm. 290–295](../../REFERENCES.md#r2), menggabungkan invers, isolasi kedua arah, identitas/kontradiksi; [R1 §5 hlm. 37–39](../../REFERENCES.md#r1), persamaan rasional berkoefisien bulat dan pecahan.*

## 6. Menangani bentuk yang panjang tanpa kehilangan struktur

### 6.1 Distribusi dan suku sejenis

Selesaikan

```math
4(2x-5)-3(x+1)=2-[3(1-x)-7].
```

Kita sederhanakan masing-masing ruas tanpa terlebih dahulu mengubah persamaan:

- Kiri: $4(2x-5)=8x-20$, $-3(x+1)=-3x-3$, total $5x-23$.
- Kanan: $3(1-x)-7=3-3x-7=-3x-4$, sehingga $2-[-3x-4]=2+3x+4=3x+6$.

Jadi kesetaraan menjadi $5x-23=3x+6$. Kurangi $3x$, tambahkan 23, lalu bagi 2: $x=29/2$. Cek bentuk asal:

```math
\begin{aligned}
4(29-5)-3(29/2+1)&=96-93/2=99/2,\\
2-[3(1-29/2)-7]&=2-[-81/2-7]=99/2.
\end{aligned}
```

Kedua ruas bernilai sama. Mengapa kita menaruh tanda kurung saat substitusi? Agar koefisien dan pangkat bekerja pada seluruh nilai pengganti. Kesalahan umum berupa mendistribusikan tanda minus hanya ke suku pertama dalam kurung; misalnya $-(x+4)$ bukan $-x+4$, melainkan $-x-4$.

Ada juga persamaan dengan pangkat peubah yang saling membatalkan. $6m(m-2)-6m^2+5m=21$: distribusi kiri $6m^2-12m-6m^2+5m=-7m$. Solusinya $m=-3$. Bentuk awal mempunyai kuadrat, tetapi karena keduanya benar-benar terhapus oleh penjumlahan, kita memperoleh persamaan linear yang ekuivalen.

### 6.2 Pecahan dengan penyebut konstan

Selesaikan

```math
\frac{3x-2}{10}+\frac{x+4}{15}=\frac73-\frac{x}{6}.
```

Penyebut 10,15,3,6 memiliki KPK 30. Kalikan **seluruh** persamaan oleh 30:

```math
\begin{aligned}
3(3x-2)+2(x+4)&=70-5x,\\
9x-6+2x+8&=70-5x,\\
11x+2&=70-5x,\\
16x&=68,\\
x&=17/4.
\end{aligned}
```

Tidak ada penyebut peubah; 30 pasti nonnol. Cek kiri $(51/4-2)/10+(17/4+4)/15=(43/4)/10+(33/4)/15=43/40+11/20=65/40=13/8$. Kanan $7/3-17/24=(56-17)/24=39/24=13/8$. Cek memakai pecahan eksak.

Jangan mengalikan hanya suku berpenyebut. Misalnya dari $(x/3)+2=5$ dikali 3 harus menghasilkan $x+6=15$, bukan $x+2=15$. Bilangan bulat juga mempunyai penyebut 1; distribusi terhadap semua suku tetap berlaku.

### 6.3 Ketika peubah lenyap

Keadaan $x$ menghilang dari persamaan bukan otomatis gagal. Selesaikan $7x+2(5-3x)=x+10$. Kiri $7x+10-6x=x+10$. Kurangi $x+10$ dari kedua ruas, hasil $0=0$. Karena semua perubahan ekuivalen, setiap nilai domain sah; persamaan identitas.

Bandingkan $7x+2(5-3x)=x+11$. Kiri tetap $x+10$, tetapi setelah pengurangan $10=11$. Ini kontradiksi. Solusinya kosong, bukan $x=0$. Pada kedua kasus, variabel lenyap karena koefisien linear nol; konstanta yang tersisa menentukan klasifikasi.

Jika domain asal mengecualikan beberapa angka, identitas hanya berlaku pada domain asal. Contoh $(x-5)/(x-5)=1$ valid untuk $x\ne5$; mengalikan kedua ruas dengan $x-5$ menghasilkan $x-5=x-5$ yang benar untuk semua rasional. Karena transformasi berangkat dengan domain $x\ne5$, angka 5 tidak otomatis dimasukkan kembali. Jawaban $\mathbb Q\setminus\{5\}$.

*Kredit: [R2 §5.4 hlm. 292–298 termasuk latihan di p. 298 sebelum §5.5](../../REFERENCES.md#r2), kurung bertingkat, pengumpulan suku, kuadrat yang terhapus dan persamaan identitas/kontradiksi.*

## 7. Persamaan literal, parameter, dan memilih target

Dalam kehidupan nyata kita tidak selalu memiliki nilai untuk setiap konstanta. Misalnya sebuah persegi panjang mempunyai luas $A=lw$, panjang $l$ dan lebar $w$. Kadang kita mengetahui $A,w$ dan ingin menentukan $l$; pada kasus lain, diketahui $A,l$ dan ingin $w$. Persamaan yang sama dapat diselesaikan untuk peubah yang berbeda.

**Persamaan literal** (*literal equation*) mengandung beberapa representasi huruf. Kata *literal* dari Latin *littera*, huruf. Peubah target dipilih pelajar atau model. Huruf lain selama proses dianggap nilai yang ditetapkan sebagai **parameter** (*parameter*, istilah Latin baru dari unsur *para-* dan Yunani *metron*, ukuran). Parameter dapat bervariasi antarsoal, tetapi untuk memilih suatu solusi peubah target ia diperlakukan tetap.

### 7.1 Memisahkan huruf target

Persamaan $P+3Q-8R=T$ ingin diselesaikan untuk $Q$. Suku target $3Q$; kurangi $P$ dan tambahkan $8R$ ke kedua ruas:

```math
3Q=T-P+8R,\qquad Q=\frac{T-P+8R}{3}.
```

Jika ingin $P$, justru kurangi $3Q$ dan tambah $8R$: $P=T-3Q+8R$. Tidak ada “rumus yang paling benar” tanpa menyatakan target; semuanya bentuk ekuivalen.

Jika $P=5,Q=4,R=2$, maka $T=5+12-16=1$. Dengan formula $Q=(1-5+16)/3=4$, nilai kembali cocok. Ini latihan mengenali peran: bukan semua huruf yang muncul wajib kita selesaikan sekaligus.

Contoh bentuk belum terisolasi: $z=2z+a$ tetap mengandung $z$ pada ruas kanan. Subtraksi $2z$ memberi $-z=a$, maka $z=-a$. Bentuk $4u=w-3$ belum diisolasi untuk $u$ karena masih berupa faktor 4; namun dapat diselesaikan untuk $w$ menjadi $w=4u+3$. Bentuk $q=q$ adalah identitas, bukan formula yang menentukan satu nilai $q$.

### 7.2 Penyebut parameter dan syarat nonnol

Ambil persamaan $(4pt)/(3r)+s=2s+5$, selesaikan untuk $t$.
Pertama catat $r\ne0$ agar persamaan asal terdefinisi. Kurangi $s$, kalikan dengan $3r$:

```math
4pt=3r(s+5).
```

Jika $p\ne0$, $t=3r(s+5)/(4p)$. Jika $p=0$, produk kiri nol. Karena $r\ne0$, kanan nol persis ketika $s=-5$. Dalam kasus tersebut setiap $t$ rasional adalah solusi. Jika $p=0,s\ne-5$ tidak ada solusi. Jika $r=0$, formula asal tidak terdefinisi. Ini bukan pilihan basa-basi: parameter nol mengubah himpunan solusi secara drastis.

Untuk $r=2,s=3,p=4$ (semua asumsi terpenuhi), diperoleh $t=3\cdot2\cdot8/16=3$. Cek kiri $4\cdot4\cdot3/(3\cdot2)+3=8+3=11$, kanan $2\cdot3+5=11$.

### 7.3 Menyelesaikan untuk suatu besaran majemuk

Kadang objek target berupa simbol yang terdiri dari lebih dari satu huruf atau berpangkat, misalnya data rumus $K=F^2/(G+H)$ dengan target besaran $F^2$. Jika target memang **kuadrat** $F^2$, maka setelah memastikan $G+H\ne0$ kita memperoleh $F^2=K(G+H)$.

Kita belum menentukan nilai $F$; pada bilangan real, jika $K(G+H)>0$ terdapat dua akar bertanda, sedangkan jika besaran merupakan kuadrat magnitudo, batas domain dapat memilih tanda positif. Jangan mengambil akar ketika pertanyaan hanya meminta kuadrat.

Contoh $J=5(uv)/(2w)$, dengan $w\ne0$, ingin mencari produk $uv$. Kalikan $2w$, bagi 5, hasil $uv=2wJ/5$. Ini tidak menentukan masing-masing $u$ dan $v$. Misal produk 12 dapat berasal dari $(2,6)$, $(3,4)$, dan banyak lainnya. Kita tidak menambahkan persamaan yang tidak diberikan.

Huruf Yunani dapat dipakai sama seperti huruf Latin. Jika $\theta+\sigma=7\Delta$, penyelesaian untuk $\theta$ adalah $7\Delta-\sigma$. Lambang khusus tidak otomatis mempunyai nilai khusus. Perhatikan notasi: $\Delta x$ mungkin menyatakan satu besaran perubahan $x$, bukan hasil kali dua peubah yang bebas. Makna harus dilihat dari definisi. Jika $\Delta x$ didefinisikan sebagai satu simbol, perlakukan sebagai target tunggal.

### 7.4 Koefisien parameter di kedua ruas

Misalkan $px+q=rx+s$. Jika $p\ne r$, $x=(s-q)/(p-r)$. Jika $p=r$ dan $q=s$, setiap $x$ memenuhi. Jika $p=r,q\ne s$, kosong. Ini teorema bagian 5 dengan parameter. Contoh masalah yang tampaknya selalu memiliki solusi dapat beralih menjadi identitas atau kontradiksi hanya dengan menukar nilai satu parameter.

Bila semua parameter dan domain ditetapkan oleh satuan fisik atau konteks, misalnya panjang harus positif, kita bisa menyederhanakan cabang parameter (panjang nol tidak diperkenankan). Tetapi penyingkiran cabang itu didasarkan pada batas konteks, bukan karena kita ingin hasil lebih rapi.

*Kredit: [R2 §5.2 hlm. 279–284](../../REFERENCES.md#r2), [§5.3 hlm. 287–290](../../REFERENCES.md#r2) dan [§5.4 hlm. 291–298](../../REFERENCES.md#r2): persamaan banyak huruf, pengubahan target, substitusi nilai dan target besaran majemuk. Analisis kasus nol adalah elaborasi eksplisit dari hukum invers dan domain.*

## 8. Melampaui penyebut konstan: mengenali batas teknik linear

Kita sudah bisa menangani individu yang berbentuk pecahan. Sekarang x mungkin muncul di penyebut. Persamaan demikian disebut persamaan rasional, dan **tidak otomatis linear**, walau setelah disederhanakan mungkin menghasilkan bentuk linear. Bagian ini hanya jembatan awal; teori penuh di 4.1–4.2.

### 8.1 Pembagian dengan peubah sebagai pembagi

Selesaikan $15/u=-3$. Domain $u\ne0$. Kalikan dengan $u$ (sah pada domain), sehingga $15=-3u$ dan $u=-5$. Cek $15/(-5)=-3$. Apabila pembagi di ruas kiri adalah angka tetap seperti $u/15=-3$, solusinya berbeda $u=-45$. Urutan pembilang dan penyebut penting.

Jika $5/u=0$, dengan $u\ne0$, perkalian kedua ruas oleh $u$ menghasilkan $5=0$, kontradiksi. Tidak ada solusi. Jika $0/u=0$, semua rasional nonnol memenuhi. Meskipun hasil akhir $0=0$, angka $u=0$ tidak masuk karena penyebut.

### 8.2 Uji silang dan kandidat terlarang

Selesaikan $(2x+1)/(x+4)=7/3$. Domain $x\ne-4$; kedua penyebut nonnol, sehingga uji silang ekuivalen:

```math
3(2x+1)=7(x+4),\quad
6x+3=7x+28,\quad x=-25.
```

Cek $(-50+1)/(-25+4)=(-49)/(-21)=7/3$. Tidak ada ketidaksesuaian domain.

Untuk $(x-2)/(x-2)=0$, domain $x\ne2$. Setelah kali $x-2$, kandidat $x=2$ justru tidak diperbolehkan. Jadi kosong. Bila kita tidak mencatat domain, kita akan menganggap solusi yang sebenarnya tidak membuat ekspresi bermakna.

### 8.3 Bentuk kuadrat sederhana: latihan membedakan struktur

R1 memasukkan latihan persamaan dengan kuadrat ekspresi linear di antara latihan pecahan dan persamaan. Ambil $(3x-5)^2=49/4$. Jangan melakukan “akar dua ruas” lalu mengambil satu tanda saja. Dengan $u=3x-5$, persamaan $u^2=(7/2)^2$ menghasilkan

```math
u^2-(7/2)^2=(u-7/2)(u+7/2)=0.
```

Berdasarkan hukum hasil kali nol, $u=7/2$ atau $u=-7/2$; keduanya berbeda. Jadi $3x-5=7/2$ memberi $x=(17/2)/3=17/6$. $3x-5=-7/2$ memberi $x=(3/2)/3=1/2$. Periksa: $3(17/6)-5=7/2$, sedangkan $3(1/2)-5=-7/2$; kuadrat kedua ruas 49/4.

Jika $u^2=0$, hanya $u=0$; jika $u^2$ diminta negatif, tidak ada solusi real atau rasional karena kuadrat tidak negatif. Jika $u^2=2$ pada rasional tidak ada solusi (bukti di 0.3), tetapi dalam real terdapat dua akar berbeda (eksistensi dan akar utama dibahas penuh pada 2.1/3.3/4.3). Jangan otomatis memanggil semua bentuk kuadrat “linear” hanya karena kita sempat menyelesaikan dengan dua persamaan linear. Faktorisasi dan rumus umum kuadrat memerlukan bab tersendiri.

*Kredit: [R1 §5 hlm. 37–40 dan §6 hlm. 43–46, 48–49](../../REFERENCES.md#r1), persamaan pecahan, batas pembagi, uji silang dan bentuk kuadrat sederhana. Identitas rasional umum dan pembagian polinomial akan ditangani pada bab 4.1.*

## 9. Jembatan ke latihan review kumulatif

R2 menyelipkan latihan review tentang hukum eksponen, bentuk polinomial, suku, domain, dan hasil kali sebelum serta sesudah latihan persamaan. Maksud pentingnya ialah menjaga konsep lama tetap hidup ketika memasuki konsep baru. Sebagian topik diperinci lagi di 2.3 dan 3.1; latihan berikut tidak menggantikan pembahasan lengkap sumber bagian tersebut.

### 9.1 Pangkat nol dan negatif

Untuk $a\ne0$, $a^0=1$ dan $a^{-n}=1/a^n$ dengan $n$ bulat positif. Mengapa demikian? Agar aturan $a^ma^n=a^{m+n}$ tetap berlaku setelah eksponen diperluas. $a^3/a^3=a^{3-3}=a^0$ harus bernilai 1; dan $a^na^{-n}=a^0=1$ sehingga $a^{-n}$ invers $a^n$.

Definisi ini tidak mengizinkan pembagian nol, dan tidak menyatakan $0^0$ pada konteks umum. Contoh $(2x^0y^3)^4=16y^{12}$ jika $x\ne0$. Menyimpan syarat $x\ne0$ wajib jika ekspresi asal memuat $x^0$ menurut konvensi kita; bentuk hasil sendiri boleh mempunyai domain yang lebih luas.

Ekspresi $14x^3y^5/(21x^7y^2)=2y^3/(3x^4)$ dengan $x,y\ne0$ (syarat penyebut asal). Pembatalan tidak menghapus syarat $y\ne0$ dari domain. Bentuk negatif eksponen $2x^{-4}y^3/3$ adalah nama lain dari hasil tersebut.

### 9.2 Suku, pangkat, dan derajat

Polinomial satu peubah adalah kombinasi berhingga konstanta dikali pangkat bulat nonnegatif peubah; istilah *polynomial* terdiri dari unsur *poly-* (banyak) dan keluarga *-nomial* (suku/nama). Monomial memiliki satu suku tak nol; binomial dua, trinomial tiga.

**Derajat** (*degree*, dari keluarga Latin *gradus*, langkah) dari polinomial tak nol satu peubah adalah pangkat terbesar dengan koefisien nonnol setelah suku sejenis dikumpulkan. Pada $7x^4-2x+9$ ada tiga suku, derajat 4, koefisien masing-masing 7, -2, 9 (konstanta dianggap koefisien pangkat nol).

Contoh $4x^3-x^3=3x^3$ adalah monomial setelah penyederhanaan; jumlah tanda plus/minus dalam bentuk awal bukan satu-satunya penentu.

Ekspresi $5x^2+2x-(3+y)$ pada tingkat tanda tambah/kurang terluar memiliki tiga suku $5x^2,2x,-(3+y)$; setelah distribusi menjadi empat suku $5x^2,2x,-3,-y$. Bedakan cara memotong struktur ekspresi dan suku polinomial setelah standar. Pada $(x+2)^4(x-3)^2(x+2)^3$, aturan produk pangkat dengan basis identik memberi $(x+2)^7(x-3)^2$. Tidak menjumlah basis yang berbeda. Sekali lagi kerangka pembuktian operasi tetap penting saat bentuk menjadi panjang.

Kredit: [R2 review §5.2 hlm. 284, §5.3 hlm. 290 dan §5.4 hlm. 298](../../REFERENCES.md#r2); aturan eksponen positif dan hukum operasi dari Bab 0.2 dan 1.2; pembahasan tingkat lanjut pada 2.3 dan 3.1.

## 10. Latihan bertingkat

Latihan berikut sengaja mencampurkan persamaan yang memiliki satu nilai, semua nilai, dan tak ada nilai. Domain dasar $\mathbb Q$ kecuali disebutkan lain. Gunakan operasi ekuivalen dan catat syarat. Periksa solusi pada persamaan asal; bila hasilnya semua nilai atau kosong, beri alasan universal, bukan sekadar cek satu angka.

**A. Bahasa himpunan dan klasifikasi**

1. Klasifikasikan $7x+4=7x+4$, $7x+4=7x+9$, dan $7x+4=25$. Tentukan himpunan solusi masing-masing.
2. Klasifikasikan $x+8=2$ pada domain $\mathbb Q$ dan pada domain bilangan bulat nonnegatif.
3. Apakah $2x=14$ ekuivalen dengan $x-3=4$? Apakah $x^2=49$ ekuivalen dengan keduanya?
4. Jelaskan perbedaan himpunan kosong dan $\{0\}$. Beri contoh persamaan bagi masing-masing.
5. Persamaan $y=4z+3$, $3y=z+4$, dan $y=2y+z$; manakah yang sudah diisolasi untuk $y$? Terangkan.
6. Buat penyangkal yang menunjukkan bahwa mengalikan kedua ruas oleh faktor nol belum tentu menghasilkan persamaan ekuivalen.

**B. Satu operasi dan invers**

7. Selesaikan $x+34=-19$.
8. Selesaikan $-17=t-39$.
9. Selesaikan $u-(-12)=7$.
10. Selesaikan $a+8.071=-1.394$.
11. Selesaikan $-16p=72$.
12. Selesaikan $q/(-13)=9/4$.
13. Selesaikan $(-5/8)r=3/7$ dengan dua metode.
14. Selesaikan $3.4s=2.13$ eksak kemudian bulatkan dua posisi.
15. Selesaikan $0x=8$, $0x=0$, dan $x/0=8$; jelaskan mengapa berbeda.

**C. Beberapa operasi dan domain**

16. Selesaikan $9(x+4)-7=20$.
17. Selesaikan $(5w-7)/12+4=-2$.
18. Selesaikan $3v-17=8v+3$.
19. Selesaikan $3(2x-4)-2[x+5]=4-(x-1)$.
20. Selesaikan $2h(h+3)-2h^2+8=20$.
21. Selesaikan $(2z+1)/6-(z-3)/4=5/12+z/3$ dengan LCD.
22. Selesaikan $5(k-2)-3k=2k-10$ dan persamaan yang sama dengan ruas kanan $2k-9$.
23. Selesaikan $19/u=-4$, $0/u=0$ dan $19/u=0$, dengan syarat asal masing-masing.
24. Selesaikan $(4x-3)/(2x+1)=5/3$ dan periksa domain.
25. Selesaikan $(x+6)/(x+6)=1$ serta $(x+6)/(x+6)=0$. Bandingkan himpunannya.
26. Selesaikan $(2x+3)^2=25/9$ menggunakan hasil kali nol; temukan seluruh solusi.

**D. Persamaan literal dan parameter**

27. Isolasi $y$ pada $y+4h-7z=2h+5$; gunakan $h=2,z=-1$ untuk menghitung nilainya.
28. Isolasi $p$ pada $4pr/(5s)=2m$; berikan semua kasus parameter nol.
29. Isolasi $g$ pada $V=(3g-2h)/7+k$; jika $V=5,h=4,k=2$, hitung $g$.
30. Isolasi $R$ pada $I=E/R$. Anggap semua parameter rasional; tuliskan bentuk dan seluruh batas, termasuk kasus $I=0$.
31. Persamaan $m^2=K/(3n)$, selesaikan untuk besaran $m^2$, lalu untuk $K$. Jika $n=2,K=24$, berapa $m^2$? Apakah $m$ sendiri unik?
32. Selesaikan untuk produk $ab$ jika $3ab/(5c)=2d$, dengan $c\ne0$. Beri dua kemungkinan pasangan $a,b$ bila $c=3,d=2$.
33. Selesaikan untuk $\lambda$ pada $\sigma+\lambda=2\tau$. Jelaskan apakah $\sigma,\tau$ juga otomatis diketahui.
34. Klasifikasikan $\alpha x+7=3x+\beta$ untuk semua kemungkinan $\alpha,\beta$, dan hitung $x$ jika $\alpha=5,\beta=-1$.
35. Selesaikan untuk $z$ jika $P=cz+d$. Evaluasi hasil untuk $P=4,d=4,c=0$ dan untuk $P=5,d=4,c=0$.

**E. Review yang menghubungkan materi lama**

36. Sederhanakan $(3u^2v^0)^3$ dengan batas domain.
37. Sederhanakan $18a^2b^7/(12a^5b^3)$ hanya dalam pangkat positif, termasuk domain semula.
38. Klasifikasikan $9x^5-2x^2$ berdasarkan jumlah suku, derajat dan koefisien.
39. Berikan jumlah dan daftar suku terakhir dari bentuk $5x^2-2x+(y-8)$, setelah penyederhanaan.
40. Sederhanakan $2p^2-5p+3p(p+4)$, $(x+5)^2(x-1)(x+5)^3$, dan kembangkan $(4x-3)(4x+3)$.
41. Kembangkan $(2a-5)^2$ dan jelaskan mengapa suku tengah muncul.
42. Tentukan domain $y=(x+7)/5$ serta $y=5/(x+7)$ pada rasional.

## 11. Pembahasan latihan

**A1.** Persamaan pertama identitas; setiap rasional memenuhi. Kedua menjadi $4=9$, jadi kosong. Ketiga memberi $7x=21$, $x=3$, sehingga $\{3\}$; cek $7\cdot3+4=25$.

**A2.** Pada rasional, $x=-6$ membuat $-6+8=2$ sehingga $\{-6\}$. Pada bulat nonnegatif, -6 tidak diperbolehkan; kosong.

**A3.** Keduanya pertama menghasilkan himpunan $\{7\}$, maka ekuivalen. $x^2=49$ juga punya $-7$, sehingga himpunannya berbeda.

**A4.** $4x+1=4x+2$ mempunyai $\varnothing$; $5x=0$ mempunyai $\{0\}$. Yang satu tidak beranggota, yang lain satu anggota.

**A5.** Hanya $y=4z+3$ terisolasi untuk $y$. Pada $3y=z+4$ faktor tiga masih melekat, dan pada $y=2y+z$ ruas kanan mengandung $y$.

**A6.** $x=3$ dikalikan 0 menjadi $0x=0$, yaitu identitas. Semua nilai memenuhi persamaan baru, hanya 3 memenuhi awal.

**B7.** $x=-19-34=-53$. Cek $-53+34=-19$.

**B8.** Tambah 39 ke kedua ruas, $t=22$. Cek $22-39=-17$.

**B9.** $u+12=7$, maka $u=-5$. Cek $-5-(-12)=7$.

**B10.** $a=-1.394-8.071=-9.465$. Cek $-9.465+8.071=-1.394$.

**B11.** $p=72/(-16)=-9/2$. Cek $(-16)(-9/2)=72$.

**B12.** $q=(-13)(9/4)=-117/4$. Ketika dibagi -13, kembali $9/4$.

**B13.** Kalikan kedua ruas dengan 8 sehingga $-5r=24/7$, bagi -5: $r=-24/35$. Atau langsung kali invers $-8/5$ atas kedua ruas. Cek $(-5/8)(-24/35)=3/7$.

**B14.** $s=2.13/3.4=213/340\simeq0.63$. Periksa solusi eksak dengan mengalikan oleh $34/10$, menghasilkan $213/100=2.13$.

**B15.** Pertama kosong karena $0\ne8$. Kedua semua rasional karena setiap $x$ memberi nol. Ketiga tidak terdefinisi untuk nilai mana pun, sejak awal pembaginya nol.

**C16.** Tambah 7: $9(x+4)=27$. Bagi 9: $x+4=3$, $x=-1$. Cek $9\cdot3-7=20$.

**C17.** Kurangi 4, $(5w-7)/12=-6$. Kali 12: $5w-7=-72$. Tambah 7, $5w=-65$, $w=-13$. Cek $(-65-7)/12+4=-6+4=-2$.

**C18.** Kurangi $3v$ dan 3: $-20=5v$, $v=-4$. Kiri $-12-17=-29$, kanan $-32+3=-29$.

**C19.** Kiri $6x-12-2x-10=4x-22$, kanan $5-x$. Maka $5x=27$, $x=27/5$. Cek kedua ruas $5-27/5=-2/5$.

**C20.** Kiri $2h^2+6h-2h^2+8=6h+8$, jadi $h=2$. Cek $2\cdot2\cdot5-8+8=20$.

**C21.** Kali 12: $2(2z+1)-3(z-3)=5+4z$. Sederhanakan $z+11=5+4z$, maka $z=2$. Cek kiri $5/6+1/4=13/12$, kanan $5/12+2/3=13/12$.

**C22.** Kiri $5k-10-3k=2k-10$. Versi pertama identitas, semua nilai; versi kedua menghasilkan $-10=-9$, kontradiksi.

**C23.** Seluruh persamaan asal melarang $u=0$. Pertama $u=-19/4$, cek $19/(-19/4)=-4$. Kedua semua rasional nonnol; ketiga kosong karena tidak dapat menghasilkan $19=0$.

**C24.** Domain $x\ne-1/2$. Uji silang: $12x-9=10x+5$, $2x=14$, $x=7$. Cek $(28-3)/(14+1)=25/15=5/3$.

**C25.** Domain $x\ne-6$. Pertama semua anggota domain, kedua tak ada (ruas kiri selalu 1 jika terdefinisi). Nilai -6 bukan solusi keduanya.

**C26.** $2x+3=\pm 5/3$. Cabang positif: $2x=-4/3$, $x=-2/3$. Cabang negatif: $2x=-14/3$, $x=-7/3$. Cek kedua isi kurung bernilai $5/3$ dan $-5/3$, kuadrat keduanya $25/9$.

**D27.** $y=5-2h+7z$. Substitusi $h=2,z=-1$ menghasilkan $y=-6$. Cek kiri $-6+8+7=9$, kanan $4+5=9$.

**D28.** Syarat $s\ne0$. Kali $5s$ memberi $4pr=10ms$. Bila $r\ne0$, $p=5ms/(2r)$. Bila $r=0$ dengan $s\ne0$, semua $p$ jika $m=0$, kosong jika $m\ne0$. Jika $s=0$, asal tidak terdefinisi.

**D29.** $7(V-k)=3g-2h$, jadi $g=[7(V-k)+2h]/3$. Nilai $(21+8)/3=29/3$. Cek $(29-8)/7+2=5$.

**D30.** $R\ne0$ dari asal. $IR=E$. Bila $I\ne0$ dan $E\ne0$, $R=E/I$ memenuhi batas. Bila $I\ne0,E=0$, kandidat $R=0$ dilarang, tidak ada solusi. Jika $I=0,E=0$, setiap rasional nonnol $R$ sah; jika $I=0,E\ne0$, kosong.

**D31.** Asal sudah terisolasi untuk $m^2$ dengan $n\ne0$; untuk $K$, kalikan $3n$: $K=3nm^2$. Nilai $m^2=24/6=4$. Pada rasional, $m=2$ atau $m=-2$; tidak unik.

**D32.** $3ab=10cd$ sehingga $ab=10cd/3$. Untuk $c=3,d=2$, $ab=20$, pasangan misalnya $(4,5)$ atau $(2,10)$. Tidak ada syarat tambahan untuk memaksa satu pasangan.

**D33.** $\lambda=2\tau-\sigma$. $\sigma,\tau$ parameter, belum ditentukan oleh satu ekspresi ini.

**D34.** Jika $\alpha\ne3$, $x=(\beta-7)/(\alpha-3)$. Jika $\alpha=3,\beta=7$, semua nilai; jika $\alpha=3,\beta\ne7$, kosong. Untuk $\alpha=5,\beta=-1$, $x=-8/2=-4$; kiri $-20+7=-13$, kanan $-12-1=-13$.

**D35.** Jika $c\ne0$, $z=(P-d)/c$. Jika $c=0,P=d$, semua nilai; jika $c=0,P\ne d$, kosong. Dua contoh parameter tersebut masing-masing memberi semua dan kosong.

**E36.** $3^3u^6(v^0)^3=27u^6$, $v\ne0$ sesuai konvensi pangkat nol.

**E37.** $18/12=3/2$, $a^{2-5}=1/a^3$, $b^{7-3}=b^4$. Hasil $3b^4/(2a^3)$ dengan $a,b\ne0$ dari penyebut semula.

**E38.** Binomial derajat 5, koefisien 9 dan -2.

**E39.** $5x^2-2x+y-8$ memiliki empat suku: $5x^2,-2x,y,-8$. Sebelum membuka kurung, komponen aditif terluar ada tiga.

**E40.** $2p^2-5p+3p^2+12p=5p^2+7p$. $(x+5)^2(x-1)(x+5)^3=(x+5)^5(x-1)$. $(4x-3)(4x+3)=16x^2-9$; suku tengah berlawanan dan saling menghilangkan.

**E41.** $(2a-5)^2=(2a-5)(2a-5)=4a^2-10a-10a+25=4a^2-20a+25$. Kedua pasangan silang menghasilkan suku tengah.

**E42.** Pertama semua rasional karena penyebut konstan 5 nonnol; kedua semua rasional kecuali -7. Ruas kiri $y$ dapat dihitung dari setiap nilai $x$ yang diizinkan.

## 12. Evaluasi penguasaan tanpa kunci

1. Tentukan jenis dan himpunan solusi $8x-6=8x-6$, $8x-6=8x+2$, dan $8x-6=10$.
2. Buktikan bahwa menambahkan satu ekspresi terdefinisi ke kedua ruas mempertahankan himpunan solusi, lalu buktikan syarat nonnol untuk kali/bagi.
3. Selesaikan $z-(-13)=22$, $z+9.66=-2.51$ dan $-17z=35$.
4. Selesaikan $(4/15)k=-7/12$ dengan dua metode; cek hasil eksak.
5. Selesaikan $4[2(x-3)+5]-6x=3(2x-1)-5$ dan tunjukkan langkah distribusi.
6. Selesaikan $(3x+5)/8-(x-2)/6=x/12$ menggunakan LCD.
7. Selesaikan $(x+1)/(x-2)=4/3$ serta $(x-2)/(x-2)=0$. Catat domain.
8. Buktikan rumus umum solusi $ax+b=cx+d$, termasuk kasus $a=c$.
9. Isolasi $k$ pada $5ak/(2b)+c=4c+7$. Beri semua kasus nol yang penting dan substitusikan $a=2,b=3,c=-1$.
10. Isolasi $\rho$ pada $J=(3\rho-\sigma)/\tau$. Kapan bentuk asal terdefinisi? Verifikasi secara simbolik.
11. Selesaikan $(4x-1)^2=9/4$; nyatakan mengapa dua cabang diperlukan.
12. Berikan contoh dua persamaan dengan domain berbeda dan bentuk hasil penyederhanaan yang sama tetapi himpunan solusi berbeda.
13. Sederhanakan $(3x^0y^2)^2$, $16u^2v^6/(8u^5v^2)$ dan $(p-3)^2(p+1)^3(p-3)$ dengan syarat yang tepat.
14. Seseorang menjawab dari $4x(x-2)=12(x-2)$ bahwa solusi tunggal $x=3$. Identifikasi kesalahan, tentukan semua solusi dan cek satu per satu.

Target penguasaan: sedikitnya 12 soal benar. Butir 2, 7, 8, 9, 11, dan 14 menguji kesalahan konseptual yang penting; ulangi jika gagal meskipun skor total mencapai target.

## 13. Ringkasan pengetahuan dan kelanjutan

| Gagasan | Status epistemologis |
|---|---|
| Solusi dan ekuivalensi | Definisi tentang himpunan nilai yang memenuhi |
| Identitas, kontradiksi, bersyarat | Klasifikasi berdasarkan himpunan solusi relatif terhadap domain |
| Tambah/kurang kedua ruas | Teorema; operasi balik dengan invers aditif |
| Kali/bagi kedua ruas | Teorema bila faktor nonnol; bukti melalui invers perkalian |
| Rumus $ax+b=cx+d$ | Akibat operasi ekuivalen dan analisis tiga kasus |
| Persamaan literal | Pilih target, jadikan huruf lain parameter; domain asal dipertahankan |
| Persamaan penyebut peubah | Definisi dan batas sebelum transformasi; cek kandidat pada asal |
| Kuadrat sederhana | Identitas selisih kuadrat dan hukum hasil kali nol; dua cabang |
| Variasi review | Hukum operasi dan representasi; penguasaan terintegrasi |
| Pemeriksaan substitusi | Bukti kelayakan kandidat, tetapi bukan bukti bahwa semua solusi telah ditemukan tanpa ekuivalensi |

Bab ini menyelesaikan teknik utama serta jenis latihan review R2 §5.2–5.4. R1 §5 hlm. 37–40 bagian persamaan kini diajarkan (termasuk bentuk kuadrat dari latihan), dan §6 bagian invers, uji silang serta kasus pembagi tak nol diperkuat. R1 §5 dan §6 tetap terbuka di ledger karena model pertumbuhan/penyusutan, konversi, campuran, dan identitas yang dipetakan sebelumnya harus dilengkapi atau diaudit lagi.

Bagian B dari Bab 1.3 akan membahas R2 §5.5–5.6 serta model R1 hlm. 41 dan 46–51. Kita sengaja tidak menggabungkan begitu saja semua masalah terapan ke bab teknik agar pembaca bisa berlatih menemukan solusi sebelum menghadapi persoalan menemukan **persamaan**.

Kredit keseluruhan: [R2 Ellis–Burzynski, Elementary Algebra, koleksi revisi 2009/PDF 2010, §5.2–5.4 hlm. 278–298 (hingga sebelum §5.5)](../../REFERENCES.md#r2), termasuk latihan review dan latihan di halaman batas; [R1 Lang, Basic Mathematics, 1971, Bab 1 §5 hlm. 37–40 dan §6 hlm. 42–46, 48–49](../../REFERENCES.md#r1); [H10](../../REFERENCES.md#h10). Contoh, bukti struktur dan latihan disusun orisinal.
