# Bab 2.3 C — Notasi ilmiah: skala, pangkat sepuluh dan ketelitian

## 1. Sebuah bilangan dapat mempunyai banyak tulisan

Bayangkan sebuah gudang benda-benda kecil. Satu benda memiliki massa $0.0000047$ kilogram, sedangkan jumlah benda adalah $12\,000\,000$. Untuk mengetahui massa seluruh isi gudang, kita harus mengalikan dua angka yang tampak sangat berbeda.

Jika ada satu nol yang tertukar pada kedua angka tersebut, jawaban bisa menjadi sepuluh kali lebih besar atau sepuluh kali lebih kecil. Daripada meminta mata kita menghitung semua nol, aljabar menawarkan cara memisahkan ukuran kasar dari detail angka yang penting.

Tuliskan

```math
12\,000\,000=1.2\cdot 10^7,\qquad
0.0000047=4.7\cdot 10^{-6}.
```

Kedua tanda sama dengan merupakan **kesamaan eksak**. Bentuk di kanan tidak dibulatkan. Kita dapat membuktikan nilai yang sama dengan mengalikan menurut definisi pangkat. Ketika dua angka dikalikan, bagian kecil $1.2$ dan $4.7$ dapat dikalikan terpisah dari pangkat sepuluh.

Hukum yang telah kita pelajari pada [Bab 2.3 A](ch02-03-exponents.md) dan [Bab 2.3 B](ch02-03b-integer-powers.md) akan memberi hasil $5.64\cdot10^1=56.4$ kilogram. Kita belum menyatakan bahwa gudang tersebut nyata: ini sebuah model hipotetis dengan angka masukan yang diberikan, bukan hasil pengukuran.

Sebelum memulai, uji tiga kemampuan. Berapakah $10^3$, $10^{-3}$, dan $10^0$? Menurut definisi pangkat, jawabannya $1000$, $1/1000=0.001$, dan $1$. Apakah $-10^3=10^{-3}$? Tidak: yang pertama adalah lawan dari seribu, yang kedua adalah kebalikan dari seribu. Satu tanda negatif memiliki makna berbeda tergantung letaknya. Perbedaan ini akan menentukan hampir seluruh metode bab ini.

**Tujuan.** Kita akan memindahkan desimal sebagai konsekuensi nilai tempat, bukan resep hafalan; memilih satu representasi baku bagi setiap bilangan nonnol; membuktikan aturan perkalian, pembagian, pangkat, serta penjumlahan dan pengurangan yang memakai skala sama; membaca pengukuran dan konversi satuan; serta membedakan representasi eksak dari angka yang telah dibulatkan.

**Sumber.** [R2 Ellis–Burzynski, Elementary Algebra, §3.8 hlm. 163–170](../../REFERENCES.md#r2) (PDF hlm. 171–178; sampai sebelum §3.9): seluruh konversi dua arah, perkalian, kuadrat, penerapan skala, dan review. Bab ini memperluas dengan bilangan bertanda, nol, keunikan, operasi selain perkalian, dan pembulatan agar teknik dapat dipahami, bukan karena semua perluasan tersebut diajarkan di seksi R2 itu. Latihan dan model dibuat orisinal.

### 1.1 Kartu terminologi

| Istilah | Asal kata | Arti dalam bab ini |
|---|---|---|
| Notasi ilmiah (*scientific notation*) | Scientific melalui Prancis dan Latin Abad Pertengahan *scientificus*, dari *scientia*, pengetahuan. Notation berhubungan dengan Latin *notatio*, penandaan (H12). | Bilangan nonnol ditulis sebagai koefisien yang nilai mutlaknya di antara 1 dan 10 (10 tidak termasuk) dikalikan pangkat integer dari 10. |
| Bentuk baku (*standard form*) | Standard melalui Anglo-Prancis *estandard*, semula untuk panji atau tanda yang menjadi acuan. | Karena buku R2 menyebut tulisan desimal biasa *standard form*, kita menamakannya **bentuk desimal biasa**; bentuk baku notasi ilmiah berarti bentuk ternormalisasi. Jangan menganggap keduanya sama dalam semua buku. |
| Koefisien (*coefficient*) | Latin Baru *coefficiens*, unsur *co-* bersama dan *efficiens*, yang menghasilkan atau menyelesaikan. | Faktor $a$ dalam $a\cdot10^n$; ia bukan eksponen. |
| Normalisasi (*normalization*) | *Normal* dari Latin *normalis*, dari *norma*, aturan/acuan; *normalize* berarti membawa ke aturan yang dipilih. | Menulis lagi pasangan $(a,n)$ sehingga $1\leq \lvert a\rvert<10$, sambil mempertahankan nilai produk. Nol dikecualikan. |
| Orde skala (*order of magnitude*) | Order berakar pada Latin *ordo*, susunan; magnitude dari Latin *magnitudo*, kebesaran (H14, H17). | Di sini orde skala adalah indeks integer $n$ yang membatasi $\lvert x\rvert$ antara $10^n$ dan $10^{n+1}$. Bukan definisi pembulatan ke pangkat sepuluh terdekat yang kadang dipakai dalam sains. |
| Angka penting (*significant digits*) | Significant dari Latin *significare*, menandakan. | Digit yang sengaja dilaporkan dari digit nonnol pertama sampai digit terakhir yang dipertahankan dalam koefisien. Nol di antara digit penting dan nol terakhir yang ditulis sengaja juga dihitung. |
| Pembulatan (*rounding*) | Round dari Latin *rotundus*, bulat; pemakaian pada bilangan berhubungan dengan makna hasil pendekatan. | Memilih kelipatan suatu langkah pelaporan yang terdekat; jika ada dua pilihan sama dekat, diperlukan aturan ikatan. Tidak selalu merupakan kesamaan. |
| Presisi (*precision*) | Prancis *précision* dan Latin *praecisio*, pemotongan/pembatasan. | Dalam konteks pelaporan angka, rincian digit yang dipertahankan; dalam ilmu ukur presisi pengukuran menyangkut konsistensi hasil berulang. Banyak digit tidak membuktikan alat benar. |

Kredit etimologi: [H12](../../REFERENCES.md#h12), [H14](../../REFERENCES.md#h14), [H17](../../REFERENCES.md#h17), [H21](../../REFERENCES.md#h21). Asal kata tidak menentukan kebenaran teorema. Definisi di bab ini dinyatakan sendiri secara matematis.

## 2. Mengapa faktor sepuluh mengubah nilai tempat?

### 2.1 Nilai tempat sebelum menggeser titik

Jika kita menulis $65.204$, digit 6 mewakili puluhan, 5 satuan, 2 persepuluhan, 0 perseratusan, dan 4 perseribuan. Oleh sebab itu

```math
65.204=6\cdot10^1+5\cdot10^0+2\cdot10^{-1}+0\cdot10^{-2}+4\cdot10^{-3}.
```

Kalikan setiap suku dengan 10. Distribusi mengizinkan kita membawa faktor 10 ke setiap suku, lalu hukum hasil kali pangkat basis sama menaikkan indeks setiap suku satu tingkat.

```math
\begin{aligned}
10\cdot65.204
&=6\cdot10^2+5\cdot10^1+2\cdot10^0+0\cdot10^{-1}+4\cdot10^{-2}\\
&=652.04.
\end{aligned}
```

Jika sebaliknya kita membagi dengan sepuluh, artinya kita mengalikan masing-masing suku dengan $10^{-1}$ dan semua indeks turun satu. Kita memperoleh $6.5204$. Bukan titiknya yang membuat nilai berubah; nilai tempat digit berubah karena operasi aritmetika, kemudian titik desimal ditulis ulang agar sesuai dengan nilai tempat baru.

Untuk bilangan desimal berhingga, tulislah $x=\sum_{j=L}^U d_j10^j$ (bila $x\ge0$), di mana $d_j$ adalah digit $0$ sampai $9$ dan $L,U$ bilangan bulat. Simbol $\sum$ adalah huruf besar sigma Yunani, di sini singkatan penjumlahan satu per satu dari indeks $L$ sampai $U$; notasi indeks pada Bab 1.4 mempersiapkan cara membacanya. Pembahasan sistematis sigma akan datang di unit 14.1. Jangan jadikan notasi ini prasyarat baru. Distribusi berulang memberikan

```math
10^k x=\sum_{j=L}^{U}d_j10^{j+k}.
```

Dengan demikian, perpindahan tempat sebanyak $k$ adalah teorema nilai tempat dan hukum pangkat, bukan aturan yang menuntut kepercayaan tanpa alasan. Untuk $k>0$ hasil desimal bergeser ke kanan sebanyak $k$ posisi relatif terhadap digit; untuk $k<0$ ke kiri sebanyak $|k|$. Jika diperlukan posisi yang belum memiliki digit, isi dengan nol. Untuk $x<0$, berlaku $10^kx=-(10^k|x|)$ karena distribusi.

### 2.2 Dua tindakan yang berbeda: mengubah angka dan menulis ulang angka

Perhatikan $47200$. Membaginya dengan 10000 menghasilkan $4.72$. Namun **menulis ulang** $47200$ sebagai $4.72\cdot10^4$ tidak mengubah nilai. Faktor $10^4$ mengembalikan pembagian yang kita lakukan. Dengan kata lain,

```math
x=(x/10^k)\cdot10^k.
```

Hal ini benar untuk setiap $x$ dan setiap integer $k$, sebab $10^k$ tidak pernah nol. Kita bisa menulis $47200=47.2\cdot10^3=0.472\cdot10^5$. Semua pasangan benar sebagai hasil kali, tetapi jika setiap orang bebas memilih ukuran koefisien, membandingkan angka menjadi tidak konsisten.

Buat tabel kecil berikut. Baris terakhir menunjukkan bahwa tanda minus pada nilai bilangan tidak bergantung pada tanda eksponen.

| Nilai $x$ | Tulisan sebagai hasil kali yang setara | Bentuk baku notasi ilmiah |
|---|---|---|
| $560$ | $56\cdot10^1$ | $5.6\cdot10^2$ |
| $0.042$ | $42\cdot10^{-3}$ | $4.2\cdot10^{-2}$ |
| $-0.0083$ | $-83\cdot10^{-4}$ | $-8.3\cdot10^{-3}$ |
| $9.25$ | $0.925\cdot10^1$ | $9.25\cdot10^0$ |

**Noncontoh:** $0.042=4.2\cdot10^2$ salah, karena ruas kanan 420. Sebaliknya $0.042=0.42\cdot10^{-1}$ benar sebagai persamaan tetapi belum baku. Membedakan salah nilai dan salah format akan membantu ketika memeriksa pekerjaan.

Kredit: R2 hlm. 163–166, konvensi pergeseran titik dan pangkat sepuluh; pembuktian nilai tempat dan tanda di atas pengembangan dari hukum pangkat bab terdahulu.

## 3. Bentuk baku: satu skala, satu koefisien

### 3.1 Definisi dan batas

**Definisi:** untuk $x\ne0$, tulisan $x=a\cdot10^n$ disebut notasi ilmiah baku apabila

```math
n\in\mathbb Z,\qquad 1\le |a|<10.
```

Kita sengaja mengambil rentang setengah tertutup, karena jika 10 diizinkan, $10\cdot10^n$ dan $1\cdot10^{n+1}$ keduanya baku. Jika 1 tidak diizinkan, pangkat sepuluh murni seperti $100$ tidak mendapatkan tulisan baku. Kedua batas memiliki pekerjaan berbeda.

Contoh: $-6\cdot10^8$ memenuhi definisi. $30\cdot10^7$ tidak, meskipun nilainya sama dengan $3\cdot10^8$. $4.2\cdot10^{1/2}$ belum baku karena eksponen bukan integer. Kita belum mendefinisikan eksponen pecahan dalam bab ini; tidak ada alasan memakainya sebagai skala desimal.

Bilangan 0 tidak mempunyai bentuk yang memenuhi $1\le |a|<10$ karena $10^n>0$ dan setiap $a$ yang memenuhi syarat nonnol. Dalam matematika cukup tulis $0$. Dalam suatu format laporan boleh memakai $0\cdot10^0$ sebagai konvensi khusus; tidak ada eksponen baku unik untuk nol. Jangan memaksakan proses menggeser nol terus-menerus.

### 3.2 Keberadaan dan keunikan

Untuk desimal berhingga nonnol adanya bentuk baku mudah ditunjukkan: cari digit nonnol pertama, lihat nilai tempatnya $10^n$, faktor $10^n$ keluar dari **seluruh** nilai, lalu koefisien mutlak memiliki satu digit nonnol di depan titik. Misalnya $0.00007019$ memiliki digit 7 di tempat $10^{-5}$; maka $n=-5$ dan $a=7.019$.

Bagi bilangan real nonnol secara umum, kita menggunakan sifat sistem real bahwa pangkat 10 positif bisa melampaui setiap batas positif yang berhingga dan kebalikannya bisa lebih kecil daripada setiap batas positif.

Ini mengikuti sifat Archimedes real (dinamai dari matematikawan Yunani Archimedes; pembahasan lengkap eksistensi/kelengkapan ditunda); bahkan $10^k\ge k+1$ untuk $k\ge0$ dapat ditunjukkan dengan induksi sederhana.

Untuk saat ini, nyatakan sifat real itu sebagai landasan, bukan sebagai bukti berdasarkan beberapa desimal saja.

Jika $|x|\ge1$, mulai dari $10^0$ lalu naik satu pangkat hingga $10^{n+1}>|x|$, sehingga $10^n\le|x|<10^{n+1}$. Jika $0<|x|<1$, turunkan pangkat dari $10^0$ hingga mencapai pangkat pertama yang tidak melebihi $|x|$. Proses berhenti karena sifat real tadi. Definisikan $a=x/10^n$. Pembagian dengan $10^n>0$ memberi $1\le |a|<10$. Produk kembali bernilai $x$.

Sekarang buktikan **keunikan**, yaitu tidak ada dua pasangan baku yang berbeda untuk satu $x$. Misalkan $x=a10^n=b10^m$, keduanya memenuhi rentang koefisien. Karena $10^n$ dan $10^m$ positif, $a$ dan $b$ searah tanda dengan $x$. Ambil nilai mutlak:

```math
\frac{|a|}{|b|}=10^{m-n}.
```

Jika $m>n$, maka ruas kanan minimal 10, sedangkan $|a|<10$ dan $|b|\ge1$ membuat ruas kiri kurang dari 10. Kontradiksi. Dengan alasan simetris, $m<n$ juga mustahil. Jadi $m=n$, dan pembagian dengan $10^n$ menghasilkan $a=b$. Ini bukti, bukan pengujian beberapa contoh.

Secara ekuivalen, orde skala $n$ dikenali dengan batas

```math
10^n\le |x|<10^{n+1}.
```

$0.099$ berada di $[10^{-2},10^{-1})$, jadi orde skalanya $-2$. $0.100$ berada di $[10^{-1},10^0)$, jadi orde skalanya $-1$. Keduanya cukup dekat secara numerik, tetapi berada di selang skala berbeda. Kita belum memakai logaritma untuk menentukan eksponen; konsep logaritma nanti memberi metode lebih umum.

### 3.3 Menormalkan hasil antara

Andaikan kita memiliki bentuk $c10^m$ dengan $c\ne0$. Cari $k$ sehingga $c=d10^k$ dan $1\le|d|<10$. Maka

```math
c10^m=d10^k10^m=d10^{m+k}.
```

- Bila $|c|\ge10$, bagi $c$ dengan 10 untuk setiap langkah ke kiri, tambah satu pada eksponen.
- Bila $0<|c|<1$, kalikan $c$ dengan 10 untuk setiap langkah ke kanan, kurangi satu pada eksponen.
- Bila $1\le|c|<10$, sudah baku.
- Bila $c=0$, tulis $0$ dan berhenti.

Contoh $36.48\cdot10^{-9}=3.648\cdot10^{-8}$. Eksponen bertambah meskipun mula-mula negatif. Contoh lain $-0.064\cdot10^3=-6.4\cdot10^1$: koefisien dikali 100 sehingga faktor skala dibagi 100. Tidak ada aturan yang memperbolehkan mengambil nilai mutlak koefisien sebagai hasil akhir jika angka aslinya negatif.

## 4. Konversi dua arah tanpa menebak jumlah nol

### 4.1 Desimal biasa ke notasi ilmiah

Kerjakan satu langkah pada satu waktu.

1. Catat tanda bilangan dan perhatikan nilai mutlaknya.
2. Nol? Tulis nol; bila bukan, tandai digit nonnol pertama.
3. Cari nilai tempat digit itu. Bila digit berada pada ratusan, $n=2$; bila pada ribuan, $n=3$; bila pada seperseribu, $n=-3$.
4. Geser titik pada koefisien sehingga hanya ada satu digit nonnol di kiri titik. Masukkan kembali tanda.
5. Uji dengan perkalian atau batas $10^n\le|x|<10^{n+1}$.

Misal $730\,080.5$. Digit awal 7 bernilai $7\cdot10^5$. Perpindahan lima tempat ke kiri menghasilkan koefisien $7.300805$. Jadi $730\,080.5=7.300805\cdot10^5$. NOL di tengah tidak boleh dihapus karena mewakili tempat yang membedakan $7.300805$ dari $7.3805$.

Contoh yang rawan salah: $0.000000602$ memiliki enam nol di kanan titik sebelum 6, tetapi digit 6 berada pada tempat **ketujuh** setelah titik; hasilnya $6.02\cdot10^{-7}$. Cara periksa: $10^{-7}=0.0000001$, lalu enam kali angka tersebut $0.0000006$. Tambahan $0.02\cdot10^{-7}=0.000000002$.

Bilangan asli mempunyai titik desimal yang implisit di bagian akhir. $10\,000 = 1\cdot10^4$, bukan pangkat 5. Panjang tulisan 5 digit, maka nilai tempat awal adalah 4, akibat tempat satuan berindeks nol. Demikian pula $-8.01=-8.01\cdot10^0$; tanda minus tidak menjadikannya memiliki eksponen negatif.

Untuk pecahan bukan desimal berhingga, kita dapat memakai pembagian dan faktor sepuluh secara eksak. $2/300=(2/3)10^{-2}=(20/3)10^{-3}$. Karena $1<20/3<10$, bentuk ini baku; memakai $6.667\cdot10^{-3}$ adalah pendekatan, bukan kesamaan dengan pecahan asli.

### 4.2 Notasi ilmiah ke desimal biasa

Untuk kembali dari $a10^n$, kita benar-benar mengalikan $a$ dengan $10^n$. Ingat bahwa dalam konversi sebelumnya kita membagi bilangan asli dengan $10^n$ untuk mendapat $a$. Sekarang operasi terbalik.

Misal $3.041\cdot10^6$. Pertama $3041\cdot10^3$ karena $3.041$ dikali $10^3$ menjadi 3041. Sisanya tinggal $3\,041\,000$. Enam tempat ke kanan secara total, bukan menambah enam nol secara otomatis pada angka $3041$.

Misal $7.05\cdot10^{-8}$. Tulisan $7.05/100\,000\,000$ sama dengan $0.0000000705$. Digit 7 berada di posisi kedelapan di kanan titik; nol sebelum angka 7 berjumlah tujuh. Bila perlu, gambar delapan kotak yang diberi nomor, lalu letakkan 7 pada kotak nomor 8 dan sambung digit 0, 5.

Pangkat 27 yang sangat besar tidak memerlukan kalkulator untuk angka $1\cdot10^{27}$: satu di depan 27 nol. Bagi kelompok tiap tiga dari kanan agar dapat dihitung sebagai sembilan kelompok tiga nol. Untuk $3.12\cdot10^{27}$, tiga digit koefisien di depan disusul 25 nol; angka keseluruhan mempunyai 28 digit. Untuk $1\cdot10^{-27}$, titik di depan 26 nol sebelum 1. Lebih mudah memeriksa posisi daripada menghitung panjang string tanpa aturan.

| Notasi ilmiah | Desimal biasa | Pemeriksaan |
|---|---|---|
| $4.017\cdot10^3$ | $4017$ | Pangkat positif 3 |
| $-5.2\cdot10^{-4}$ | $-0.00052$ | Nilai negatif, magnitudo kecil |
| $8\cdot10^0$ | $8$ | $10^0=1$ |
| $9.999\cdot10^{-1}$ | $0.9999$ | Masih di bawah 1 |

**Uji bolak-balik:** normalisasi jawaban desimal; pasangan harus kembali sama dengan bentuk baku semula. Ini memanfaatkan teorema keunikan, sehingga memberikan pemeriksaan independen. Kecuali bila soal mengatakan untuk membulatkan, jangan menghilangkan digit.

Kredit: R2 §3.8.2–3.8.7 hlm. 163–166, konversi termasuk pangkat positif/negatif yang sangat besar dan bilangan dengan digit nol di tengah/akhir. Bilangan negatif, pecahan dan uji keunikan adalah perluasan orisinal.

## 5. Operasi perkalian dan pangkat

### 5.1 Hukum perkalian bukan aturan baru

Jika $x=a10^n$ dan $y=b10^m$ maka, menggunakan komutativitas dan asosiativitas:

```math
\begin{aligned}
xy
&=(a10^n)(b10^m)\\
&=(ab)(10^n10^m)\\
&=(ab)10^{n+m}.
\end{aligned}
```

Hukum terakhir berlaku untuk semua integer $m,n$ karena basis 10 nonnol, sebagaimana Bab 2.3 B. Jika $a,b$ baku dan nonnol maka $1\le |ab|<100$. Hanya ada dua kemungkinan: $1\le|ab|<10$ (sudah baku) atau $10\le|ab|<100$ (bagi koefisien 10 dan tambah indeks 1). Itulah alasan satu langkah normalisasi ke kiri cukup untuk perkalian **dua** koefisien baku, bukan untuk sembarang ekspresi dengan banyak faktor.

Contoh tanpa normalisasi: $(1.6\cdot10^{12})(3.5\cdot10^{-4})=5.6\cdot10^8$.

Contoh dengan normalisasi:

```math
\begin{aligned}
(-7.2\cdot10^{-3})(4.5\cdot10^{-8})
&=(-32.4)\cdot10^{-11}\\
&=-3.24\cdot10^{-10}.
\end{aligned}
```

Kalikan angka depan dahulu, tambahkan kedua indeks termasuk tandanya, baru normalkan. Jangan menggabungkan tanda negatif koefisien dengan tanda eksponen. Periksa magnitudo: $7.2$ sekitar 7 dan $4.5$ sekitar 4 atau 5; produknya puluhan. Maka hasil mentah memang puluhan dikali $10^{-11}$ dan eksponen baku harus $-10$. Perkalian positif dengan negatif tentu negatif.

Kita juga dapat mengalikan banyak faktor. Contoh $(5\cdot10^4)(4\cdot10^{-3})(6\cdot10^2)=120\cdot10^3=1.2\cdot10^5$. Kali ini koefisien mentah lebih besar daripada 100: butuh dua langkah, sesuai peringatan tadi.

### 5.2 Kuadrat dan pangkat integer lainnya

Untuk $r\in\mathbb Z$ dan $x=a10^n\ne0$, hukum pangkat majemuk dari Bab 2.3 B memberi

```math
(a10^n)^r=a^r10^{nr}.
```

Contoh $(6.4\cdot10^{-11})^2=40.96\cdot10^{-22}=4.096\cdot10^{-21}$. Tanda negatif pada indeks menjadi dua kali, bukan dikuadratkan. $(10^{-11})^2=10^{-22}$, bukan $10^{121}$.

Jika $a<0$, paritas pangkat menentukan tanda hasil. $(-2.5\cdot10^3)^3=-15.625\cdot10^9=-1.5625\cdot10^{10}$. Pangkat nol menghasilkan 1 bila basis nonnol. Pangkat negatif memperkenalkan invers: $(4\cdot10^{-2})^{-2}=(1/16)\cdot10^4=0.0625\cdot10^4=6.25\cdot10^2$. Verifikasi $0.04^{-2}=25^2=625$. Angka nol boleh dipangkatkan dengan integer positif, tetapi $0^0$ dan $0^{-k}$ untuk $k>0$ tidak didefinisikan.

**Kredit:** R2 §3.8.8–3.8.10 hlm. 166–167 dan latihan hlm. 169–170: perkalian, normalisasi, kombinasi pangkat dan kuadrat. Pangkat negatif dan multi-faktor adalah perluasan berdasarkan hukum sebelumnya.

## 6. Tiga operasi lanjut dan hakikat skala sama

Bagian ini pengembangan orisinal dari operasi real dan hukum pangkat; R2 §3.8 berfokus pada perkalian. Kita menambah operasi lain karena notasi yang baik harus dapat digunakan dalam seluruh aritmetika.

### 6.1 Hasil bagi

Untuk $b\ne0$, pembagian dapat ditulis sebagai perkalian dengan kebalikan:

```math
\frac{a10^n}{b10^m}=\frac ab10^{n-m}.
```

Contoh $(8.1\cdot10^{-11})/(2.7\cdot10^3)=3\cdot10^{-14}$. Jika koefisien pembilang lebih kecil, hasil bagi koefisien mungkin kurang dari 1: $(1.2\cdot10^4)/(4.8\cdot10^{-2})=0.25\cdot10^6=2.5\cdot10^5$. Karena $1\le|a|,|b|<10$, magnitudo hasil bagi berada di antara $0.1$ dan $10$ secara ketat. Normalisasi membutuhkan paling banyak satu langkah ke kanan.

Jika pembilang nol dan penyebut nonnol, hasilnya nol. Jika penyebut nol, tidak ada hasil bagi real. Tidak boleh menulis pasangan baku fiktif bagi nol agar rumus tampak berlaku.

### 6.2 Mengapa penjumlahan berbeda?

$3\cdot10^2 + 2\cdot10^3$ bukan $(3+2)\cdot10^{2+3}$. Bentuk itu akan bernilai 500000, padahal hasil benar 2300. Kita hanya boleh menjumlahkan koefisien ketika kedua bilangan sudah memakai faktor skala yang sama. Kemampuan ini adalah hukum distribusi terbalik:

```math
a10^n+b10^m=(a+b10^{m-n})10^n.
```

Semua faktor tetap terdefinisi walaupun $m-n$ negatif. Pilih indeks yang lebih besar agar koefisien kecil menjadi desimal kurang dari koefisien semula, bukan angka ratusan/ribuan yang sukar dibaca.

Contoh

```math
\begin{aligned}
(6.71\cdot10^4)+(3.29\cdot10^3)
&=(6.71+0.329)\cdot10^4\\
&=7.039\cdot10^4.
\end{aligned}
```

Jika kedua indeks sama, langsung jumlahkan koefisien. $(7.4\cdot10^6)+(8.1\cdot10^6)=15.5\cdot10^6=1.55\cdot10^7$. Pada pengurangan, pembatalan digit awal dapat menurunkan orde skala beberapa tingkat, tidak selalu satu.

```math
(3.001\cdot10^5)-(2.999\cdot10^5)=(0.002)\cdot10^5=2\cdot10^2.
```

Angka dengan orde skala sama dapat menghasilkan selisih yang jauh lebih kecil daripada keduanya, atau bahkan nol. Kita tidak boleh menerka eksponen hasil pengurangan dari eksponen terbesar saja. Jika angka hasil antara adalah $0$, normalisasi berhenti. Bila hasilnya negatif, pertahankan tanda.

Perlu kehati-hatian: $10^9+10^{-7}=1.0000000000000001\cdot10^9$ persis. Kita tidak boleh otomatis menganggap suku kecil sama dengan nol, walaupun ketika dibulatkan ke beberapa angka penting hasilnya dapat tampak sama dengan $10^9$.

### 6.3 Membandingkan skala dan rasio

Dua angka positif baku $a10^n$ dan $b10^m$: jika $n>m$, maka $a10^n\ge10^n\ge10^{m+1}>b10^m$. Jika indeks sama, bandingkan koefisien. Untuk angka negatif, besarnya nilai mutlak lebih besar justru berarti nilainya lebih kecil. Karena tanda harus diperiksa dulu, $-1.2\cdot10^9<2.9\cdot10^{-10}$.

Rasio ukuran menjawab pertanyaan "berapa kali". Contoh dua panjang hipotetis $7.2\cdot10^5$ m dan $2.4\cdot10^{-3}$ m. Rasionya $3\cdot10^8$ tanpa satuan. Selisih indeks saja memberi faktor $10^8$, belum keseluruhan rasio; koefisien memberi faktor 3. Bandingkan ini dengan suatu selisih, yang akan tetap dalam meter. Rasio dan selisih adalah dua pertanyaan berbeda.

## 7. Menggunakan skala dalam model konkret

Setiap angka di bawah adalah **data hipotetis**, bukan klaim empiris yang perlu dihafal. Selalu tulis satuan, operasi dan asumsi. R2 hlm. 167–170 memakai konteks besaran besar/kecil dan perkalian skala; kita membuat situasi baru.

### 7.1 Jumlah unit dikalikan besaran per unit

Sebuah jalur inspeksi memuat $2.4\cdot10^7$ bagian identik yang masing-masing panjangnya $3.5\cdot10^{-4}$ m. Jika disusun tanpa celah dan tanpa tumpang tindih, jumlah panjangnya

```math
(2.4\cdot10^7)(3.5\cdot10^{-4}\,\mathrm m)
=8.4\cdot10^3\,\mathrm m.
```

Asumsi tanpa celah perlu dinyatakan: jika setiap sambungan memiliki jarak tambahan, persamaan tersebut tidak lagi mewakili seluruh panjang. Jumlah bagian adalah bilangan hitung tanpa satuan panjang; mengalikannya dengan meter menghasilkan meter.

Model massa serupa, tapi jangan mencampur satuan. Misalnya $9\cdot10^{14}$ butir material, masing-masing $6.2\cdot10^{-18}$ gram, mempunyai total $55.8\cdot10^{-4}=5.58\cdot10^{-3}$ gram. Untuk kilogram, karena $1$ kg $=10^3$ g, kalikan nilai dalam gram dengan $10^{-3}$: $5.58\cdot10^{-6}$ kg.

### 7.2 Memperbesar atau memperkecil sebuah besaran

Sebuah jarak model $6.9\cdot10^2$ m diperbesar $2.5\cdot10^5$ kali, jadi $17.25\cdot10^7=1.725\cdot10^8$ m. Sebuah luas $4.25\cdot10^{13}$ meter persegi diambil hanya sebesar $0.000000004$ dari keseluruhan, yaitu proporsi $4\cdot10^{-9}$.

Hasil luas $17\cdot10^4=1.7\cdot10^5$ meter persegi. Jangan menguadratkan proporsinya jika masalah langsung mengalikan luas. Jika yang diskalakan justru panjang setiap sisi persegi, barulah luas berubah dengan kuadrat skala panjang (geometri nanti membuktikan analog untuk bentuk lebih umum).

Sebuah kotak kubus dengan sisi $2.3\cdot10^{-2}$ m mempunyai volume $(2.3\cdot10^{-2})^3\,\mathrm m^3=1.2167\cdot10^{-5}\,\mathrm m^3$. Mengapa kubus? Volume kotak sisi sama dihitung panjang $\times$ lebar $\times$ tinggi. Pangkat tiga tidak berasal dari notasi ilmiah, melainkan dari model geometri.

### 7.3 Laju dan konversi

Jika sensor menghitung $4.8\cdot10^5$ peristiwa selama $1.5\cdot10^{-2}$ detik, laju rata-rata adalah $3.2\cdot10^7$ peristiwa per detik. Rata-rata rasio total terhadap lama waktu tidak menetapkan bahwa jarak antarkejadian seragam.

Bila $1$ mikrometer didefinisikan sebagai $10^{-6}$ m dan $1$ nanometer sebagai $10^{-9}$ m, maka panjang $450$ nanometer sama dengan $4.5\cdot10^{-7}$ m atau $0.45$ mikrometer. Awalan *micro* berasal dari Yunani *mikros* (kecil) dan *nano* dari Yunani *nanos* (kerdil); keduanya memiliki faktor desimal yang pasti dalam Sistem Internasional satuan (SI).

Konversi ini menggunakan definisi, bukan perkiraan. Kredit: [H21](../../REFERENCES.md#h21) dan [H22, tabel awalan SI BIPM](../../REFERENCES.md#h22). Jika memakai luas, $(10^{-6}\,\mathrm m)^2=10^{-12}\,\mathrm m^2$, bukan $10^{-6}\,\mathrm m^2$.

Sebagai kontrol: $1\,\mathrm{cm}^3=(10^{-2}\,\mathrm m)^3=10^{-6}\,\mathrm m^3$. Konversi satuan adalah perkalian dengan rasio bernilai satu dalam satuan yang berbeda.

## 8. Kesamaan, aproksimasi, dan pelaporan angka penting

Rincian pembulatan berikut adalah pengembangan dari desimal dan pertidaksamaan, bukan klaim bahwa R2 §3.8 membahas teori galat atau metrologi. Bab ini menetapkan konvensi latihan sendiri. Ketelitian pengukuran nyata nanti membutuhkan informasi instrumen, metode, dan estimasi ketidakpastian.

### 8.1 Tulisan eksak versus informasi pengukuran

Dalam aljabar, $4.7=4.70=4.700$, sebab digit nol terakhir tidak menambah nilai tempat yang bukan nol. Ketiga bilangan memiliki nilai identik. Dalam **laporan** pengukuran dengan konvensi angka penting, $4.700\cdot10^2$ m berarti pencatat sengaja mempertahankan empat angka penting, sedangkan $4.7\cdot10^2$ m hanya dua. Tulisan desimal $470$ saja tidak selalu menentukan berapa angka penting yang dimaksud. Karena itu notasi ilmiah dapat menghilangkan ambiguitas laporan:

- $4.7\cdot10^2$ berarti dua angka penting.
- $4.70\cdot10^2$ berarti tiga angka penting.
- $4.700\cdot10^2$ berarti empat angka penting.
- $4.007\cdot10^2$ berarti empat angka penting, termasuk kedua nol di tengah.

Nol yang berfungsi hanya sebagai penanda posisi sebelum digit nonnol pertama tidak dihitung sebagai angka penting. $0.0005070$ memiliki empat angka penting apabila semua digit terakhir tersebut sengaja dinyatakan; tulis $5.070\cdot10^{-4}$. Nol sebagai besaran eksak tidak punya koefisien ternormalisasi atau jumlah angka penting yang intrinsik; laporan $0.00$ bisa menyatakan hasil pelaporan ke dua tempat desimal, bukan bahwa pengukuran sempurna.

### 8.2 Membulatkan berdasarkan langkah pelaporan

Ambil langkah positif $h$. Kita mencari kelipatan $kh$ dengan $k$ integer yang jaraknya paling kecil dari $x$. Jaraknya $|x-kh|$. Teori bilangan real memastikan ada dua kelipatan berurutan yang mengapit $x$ (atau satu kelipatan persis). Pilih yang terdekat. Untuk kasus persis tengah, dalam latihan bab ini bulatkan menuju nilai mutlak lebih besar. Ini konvensi, bukan satu-satunya aturan; beberapa sistem memakai pilihan ke digit genap. Nyatakan aturan sebelum menggunakannya.

Jika $x=a10^n$ dan kita menginginkan $p$ angka penting dengan $p$ integer positif, langkah awal yang cocok adalah $h=10^{n-p+1}$. Mengapa? Digit pertama berada pada tempat $10^n$; angka ke-$p$ berada pada tempat $10^{n-(p-1)}$. Kita membulatkan koefisien pada $p-1$ tempat desimal lalu normalkan bila hasil koefisien mencapai 10.

Misal $7.2843\cdot10^8$ dibulatkan ke tiga angka penting menjadi $7.28\cdot10^8$ karena digit berikutnya 4. Selisih mutlak $0.0043\cdot10^8=4.3\cdot10^5$; langkah pelaporannya $10^6$, dan galat $4.3\cdot10^5\le0.5\cdot10^6$. Kita sungguh kehilangan informasi, jadi gunakan $\approx$, bukan $=$.

Kasus batas: $9.998\cdot10^4$ dibulatkan ke tiga angka penting menjadi $10.00\cdot10^4$ sebagai hasil antara, kemudian $1.00\cdot10^5$. Nol terakhir perlu ditulis agar tiga angka penting tetap tampak; eksponen naik. $-3.125\cdot10^{-7}$ ke tiga angka penting menjadi $-3.13\cdot10^{-7}$ menurut konvensi ikatan kita; jika memakai ikatan ke genap hasilnya $-3.12\cdot10^{-7}$. Menuliskan pilihan ikatan menghindari menyalahkan cara sah yang berbeda.

### 8.3 Batas galat dan alasan tidak membulatkan berulang

Jika $r$ adalah kelipatan terdekat dengan langkah $h$, maka $|x-r|\le h/2$. Buktinya sederhana: bila $kh\le x\le(k+1)h$, dua jarak $x-kh$ dan $(k+1)h-x$ berjumlah $h$; jarak yang lebih kecil tidak bisa melebihi $h/2$. Ini pernyataan teoretis untuk prosedur pembulatan, bukan batas ketidakpastian instrumen. Kesalahan kalibrasi, lingkungan, dan model bisa jauh lebih besar.

Bila $2.449$ dibulatkan dua kali (ke tiga angka penting, kemudian ke dua) kita memperoleh $2.45$ lalu $2.5$ menurut ikatan menjauhi nol. Namun pembulatan langsung ke dua menghasilkan $2.4$. Metode dua tahap dapat mengubah hasil. Karena itu pada latihan dengan masukan eksak, pertahankan digit sebanyak yang diperlukan sampai langkah akhir. Jika masukan adalah hasil pengukuran, simpan juga informasi kualitas pengukuran, bukan sekadar menambah nol.

### 8.4 Strategi pemeriksaan

Sebelum menyerahkan jawaban, tanyakan:

- Apakah nilai dan satuan dipertahankan saat mengubah notasi?
- Apakah basis 10 memiliki indeks integer? Apakah $1\le|a|<10$ bila hasil bukan nol?
- Apakah tanda bilangan masuk ke koefisien, bukan tersalahpindah ke eksponen?
- Jika perkalian, apakah indeks dijumlahkan? Jika pembagian, dikurangkan? Jika pangkat dari pangkat, dikalikan?
- Jika jumlah/selisih, apakah kedua koefisien semula berada pada skala yang **sama** sebelum digabungkan?
- Jika hasil pendekatan, apakah simbol $\approx$, jumlah angka penting, dan konvensi pembulatan dinyatakan?
- Apakah jawaban masuk akal menurut perkiraan kasar, dan apakah ada kasus nol atau penyebut nol?

Jangan menjadikan jawaban kalkulator sebagai pembuktian. Kita memiliki hukum operasi dan bukti representasi; perhitungan independen adalah tes tambahan untuk menemukan salah tulis.
## 9. Latihan bertingkat

Kerjakan dengan kertas dan pensil. Untuk A–F, anggap angka diberikan secara eksak; jangan membulatkan kecuali diperintah. Untuk G gunakan aturan yang ditentukan, dan H tulis alasan serta domain apabila relevan.

### A. Desimal ke notasi ilmiah

1. Ubah $613$ ke bentuk baku.
2. Ubah $89.407$ ke bentuk baku.
3. Ubah $92314.026$ ke bentuk baku.
4. Ubah $680000000$ ke bentuk baku.
5. Ubah $30100000000000000000000$ ke bentuk baku.
6. Ubah $100000000$ ke bentuk baku.
7. Ubah $0.00671$ ke bentuk baku.
8. Ubah $0.00035209$ ke bentuk baku.
9. Ubah $0.00000000000000000481$ ke bentuk baku.
10. Ubah $0.000000001$ ke bentuk baku.
11. Ubah $-542090$ ke bentuk baku.
12. Ubah $-0.0000815$ ke bentuk baku.
13. Ubah $-7.308$ ke bentuk baku.
14. Ubah $0$ ke bentuk baku.
15. Ubah $0.01$ ke bentuk baku.
16. Ubah $10$ ke bentuk baku.
17. Ubah $0.9999$ ke bentuk baku.
18. Ubah $-10000000000000$ ke bentuk baku.

### B. Membaca pangkat dan konversi balik

19. Tulis $3.84\cdot10^{4}$ dalam desimal biasa.
20. Tulis $6.205\cdot10^{7}$ dalam desimal biasa.
21. Tulis $1\cdot10^{24}$ dalam desimal biasa.
22. Tulis $8.045\cdot10^{-4}$ dalam desimal biasa.
23. Tulis $1.302\cdot10^{-21}$ dalam desimal biasa.
24. Tulis $7.9\cdot10^{-1}$ dalam desimal biasa.
25. Tulis $-4.73\cdot10^{8}$ dalam desimal biasa.
26. Tulis $-9.05\cdot10^{-7}$ dalam desimal biasa.
27. Tulis $5.7\cdot10^{0}$ dalam desimal biasa.
28. Tulis $9.9\cdot10^{1}$ dalam desimal biasa.
29. Tulis $1\cdot10^{-25}$ dalam desimal biasa.
30. Tulis $2.0103\cdot10^{5}$ dalam desimal biasa.

### C. Normalisasi

31. Normalkan $84.5\cdot10^{-7}$.
32. Normalkan $0.0072\cdot10^{11}$.
33. Normalkan $-108\cdot10^{4}$.
34. Normalkan $0.054\cdot10^{-8}$.
35. Normalkan $1000\cdot10^{-6}$.
36. Normalkan $-0.006\cdot10^{0}$.

### D. Perkalian dan pangkat

37. $(1.7\cdot10^{5})(2.9\cdot10^{7})$.
38. $(4.6\cdot10^{3})(6.5\cdot10^{9})$.
39. $(7.7\cdot10^{18})(9.3\cdot10^{-22})$.
40. $(2.2\cdot10^{-6})(3.3\cdot10^{-9})$.
41. $(5.2\cdot10^{-2})(2.4\cdot10^{8})$.
42. $(8.7\cdot10^{-11})(3.8\cdot10^{-21})$.
43. $(-5.6\cdot10^{4})(1.5\cdot10^{-3})$.
44. $(-3.2\cdot10^{-4})(-6.1\cdot10^{-2})$.
45. $(4.25\cdot10^{32})(1\cdot10^{-29})$.
46. $(2.15\cdot10^{-16})(8.4\cdot10^{9})$.
47. $(1.4\cdot10^{8})^{2}$.
48. $(7.4\cdot10^{13})^{2}$.
49. $(1.03\cdot10^{-18})^{2}$.
50. $(9.1\cdot10^{-40})^{2}$.
51. $(-3.4\cdot10^{5})^{3}$.
52. $(2.5\cdot10^{-4})^{4}$.

### E. Pembagian, jumlah, selisih

53. $\frac{7.5\cdot10^{-8}}{2.5\cdot10^{-3}}$.
54. $\frac{1.8\cdot10^{4}}{7.2\cdot10^{8}}$.
55. $\frac{-4.8\cdot10^{3}}{1.6\cdot10^{-2}}$.
56. $\frac{3\cdot10^{9}}{6\cdot10^{11}}$.
57. $\frac{0\cdot10^{0}}{5\cdot10^{-5}}$.
58. Tentukan $5\cdot10^3/0$.
59. $(7.2\cdot10^{7})+(2.8\cdot10^{7})$.
60. $(6.401\cdot10^{5})+(5.99\cdot10^{4})$.
61. $(1.025\cdot10^{11})-(1.024\cdot10^{11})$.
62. $(7.6\cdot10^{-6})-(5.4\cdot10^{-5})$.
63. $(-3.75\cdot10^{-2})+(3.75\cdot10^{-2})$.
64. $(4.2\cdot10^{-7})+(6.1\cdot10^{-9})$.
65. $(1.3\cdot10^{9})-(2.4\cdot10^{9})$.

### F. Penerapan skala dan satuan

66. Sebuah model gunung memiliki tinggi 27400 m. Tulis dalam notasi ilmiah.
67. Jarak pada model astronomi adalah 41800000000000000000 m. Nyatakan dalam notasi ilmiah.
68. Luas permukaan pelat 0.000000093 m². Tuliskan dalam notasi ilmiah.
69. Volume sebuah bejana hipotetis 6350000000000 m³. Tuliskan dalam notasi ilmiah.
70. Lama proses hipotetis adalah 870000000000 detik. Nyatakan baku.
71. Sebuah massa partikel model adalah 0.000000000000000000000000037 gram. Nyatakan baku.
72. Sebuah laju ideal adalah $4.06\cdot10^8$ m/s; tulis desimal biasa.
73. Durasi pada skala kecil $7.41\cdot10^{-12}$ s. Tulis desimal biasa.
74. Tebal film model $2.09\cdot10^{-6}$ m. Tulis desimal biasa.
75. Model gambar sebuah area menuliskan $5.018\cdot10^{15}$ m². Tulis desimal biasa.
76. Ada $7.2\cdot10^8$ manik; tiap manik panjang $3.5\cdot10^{-5}$ m. Berapa panjang susunan tanpa celah?
77. Massa tiap unit $4.8\cdot10^{-23}$ g dan jumlah unit $1.5\cdot10^{16}$. Berapa total dalam gram?
78. Sebuah jarak $9.2\cdot10^3$ m diperbesar 300000 kali. Tentukan jarak model baru.
79. Ambil bagian $0.000000007$ dari luas $6.4\cdot10^{12}$ m². Berapa luasnya?
80. Massa sebuah wadah $2.8\cdot10^{18}$ g; model kedua memiliki $0.0045$ massanya. Tentukan massa kedua.
81. Panjang sisi persegi $4.3\cdot10^{-5}$ m. Tentukan luas.
82. Ubah 720 nanometer ke meter dan mikrometer.
83. Luas permukaan 8 mikrometer persegi. Nyatakan dalam meter persegi.
84. Sensor mencatat $9.3\cdot10^7$ kejadian selama $3.1\cdot10^{-3}$ s. Tentukan laju rata-rata.
85. Jarak pertama $5.4\cdot10^9$ m, kedua $1.8\cdot10^4$ m. Berapa kali pertama lebih besar?

### G. Angka penting

86. Bulatkan $6.78125\cdot10^{5}$ ke 3 angka penting, ikatan menjauhi nol.
87. Bulatkan $1.20409\cdot10^{-3}$ ke 4 angka penting, ikatan menjauhi nol.
88. Bulatkan $-5.675\cdot10^{-9}$ ke 3 angka penting, ikatan menjauhi nol.
89. Bulatkan $9.9991\cdot10^{6}$ ke 2 angka penting, ikatan menjauhi nol.
90. Bulatkan $1.049\cdot10^{-4}$ ke 2 angka penting, ikatan menjauhi nol.
91. Bulatkan $6.79\cdot10^{-7}$ ke 5 angka penting, ikatan menjauhi nol.
92. Bulatkan $2.445\cdot10^{8}$ ke 3 angka penting, ikatan menjauhi nol.
93. Bulatkan $8.15\cdot10^{-2}$ ke 2 angka penting, ikatan menjauhi nol.

### H. Review kumulatif dan bukti

94. Sebutkan semua integer $k$ sehingga $-9<k<-4$.
95. Sederhanakan $(7x^2y^3)(4xy^6)$.
96. Hitung $-[-(-|-9|)]$.
97. Tuliskan $a^5b^{-7}/c^{-3}$ menggunakan indeks positif, periksa domain.
98. Tuliskan $(5z-3)^2(5z-3)^{-6}$ dengan indeks positif.
99. Buktikan $x$ baku negatif tidak pernah berubah menjadi positif saat dikali $10^n$.
100. Apakah $4\cdot10^0=0$? Jelaskan.
101. Jika $a=b10^n$ dan $b$ baku positif, apakah $a$ selalu positif?
102. Bandingkan $-2.9\cdot10^6$ dan $-8.4\cdot10^5$.
103. Jelaskan mengapa $0.003=30\cdot10^{-4}$ benar namun tidak baku.
104. Nyatakan apakah $3.099\cdot10^3$ dan $3.1\cdot10^3$ eksak sama.
105. Tunjukkan kesalahan dalam $(a10^n)+(b10^m)=(a+b)10^{n+m}$ dengan $a=3,b=4,n=1,m=2$.

## 10. Pembahasan latihan

Periksa hasil dengan menulis faktor pangkat sepuluh atau kembali ke desimal biasa. Untuk model, cek satuan sebelum membandingkan angka.

### A. Desimal ke notasi ilmiah

1. $6.13\cdot10^{2}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
2. $8.9407\cdot10^{1}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
3. $9.2314026\cdot10^{4}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
4. $6.8\cdot10^{8}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
5. $3.01\cdot10^{22}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
6. $1\cdot10^{8}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
7. $6.71\cdot10^{-3}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
8. $3.5209\cdot10^{-4}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
9. $4.81\cdot10^{-18}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
10. $1\cdot10^{-9}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
11. $-5.4209\cdot10^{5}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
12. $-8.15\cdot10^{-5}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
13. $-7.308\cdot10^{0}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
14. $0$. Nol tidak punya pasangan baku.
15. $1\cdot10^{-2}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
16. $1\cdot10^{1}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
17. $9.999\cdot10^{-1}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
18. $-1\cdot10^{13}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.

### B. Membaca pangkat dan konversi balik

19. $38400$. Gunakan 4 posisi ke kanan.
20. $62050000$. Gunakan 7 posisi ke kanan.
21. $1000000000000000000000000$. Gunakan 24 posisi ke kanan.
22. $0.0008045$. Gunakan 4 posisi ke kiri.
23. $0.000000000000000000001302$. Gunakan 21 posisi ke kiri.
24. $0.79$. Gunakan 1 posisi ke kiri.
25. $-473000000$. Gunakan 8 posisi ke kanan.
26. $-0.000000905$. Gunakan 7 posisi ke kiri.
27. $5.7$. Tidak bergeser, karena $10^0=1$.
28. $99$. Gunakan 1 posisi ke kanan.
29. $0.0000000000000000000000001$. Gunakan 25 posisi ke kiri.
30. $201030$. Gunakan 5 posisi ke kanan.

### C. Normalisasi

31. $8.45\cdot10^{-6}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
32. $7.2\cdot10^{8}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
33. $-1.08\cdot10^{6}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
34. $5.4\cdot10^{-10}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
35. $1\cdot10^{-3}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
36. $-6\cdot10^{-3}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.

### D. Perkalian dan pangkat

37. $4.93\cdot10^{12}$ lalu $4.93\cdot10^{12}$.
38. $29.9\cdot10^{12}$ lalu $2.99\cdot10^{13}$.
39. $71.61\cdot10^{-4}$ lalu $7.161\cdot10^{-3}$.
40. $7.26\cdot10^{-15}$ lalu $7.26\cdot10^{-15}$.
41. $12.48\cdot10^{6}$ lalu $1.248\cdot10^{7}$.
42. $33.06\cdot10^{-32}$ lalu $3.306\cdot10^{-31}$.
43. $-8.4\cdot10^{1}$ lalu $-8.4\cdot10^{1}$.
44. $19.52\cdot10^{-6}$ lalu $1.952\cdot10^{-5}$.
45. $4.25\cdot10^{3}$ lalu $4.25\cdot10^{3}$.
46. $18.06\cdot10^{-7}$ lalu $1.806\cdot10^{-6}$.
47. $1.96\cdot10^{16}$, kemudian $1.96\cdot10^{16}$.
48. $54.76\cdot10^{26}$, kemudian $5.476\cdot10^{27}$.
49. $1.0609\cdot10^{-36}$, kemudian $1.0609\cdot10^{-36}$.
50. $82.81\cdot10^{-80}$, kemudian $8.281\cdot10^{-79}$.
51. $-39.304\cdot10^{15}$, kemudian $-3.9304\cdot10^{16}$.
52. $39.0625\cdot10^{-16}$, kemudian $3.90625\cdot10^{-15}$.

### E. Pembagian, jumlah, selisih

53. $3\cdot10^{-5}$ sehingga $3\cdot10^{-5}$.
54. $0.25\cdot10^{-4}$ sehingga $2.5\cdot10^{-5}$.
55. $-3\cdot10^{5}$ sehingga $-3\cdot10^{5}$.
56. $0.5\cdot10^{-2}$ sehingga $5\cdot10^{-3}$.
57. $0$ karena pembilang nol dan penyebut nonnol.
58. Tidak terdefinisi pada bilangan real: nol tidak memiliki invers perkalian.
59. $(7.2+(2.8))\cdot10^{7}$=$10\cdot10^{7}$; hasil $1\cdot10^{8}$.
60. $(6.401+(0.599))\cdot10^{5}$=$7\cdot10^{5}$; hasil $7\cdot10^{5}$.
61. $(1.025-(1.024))\cdot10^{11}$=$0.001\cdot10^{11}$; hasil $1\cdot10^{8}$.
62. $(0.76-(5.4))\cdot10^{-5}$=$-4.64\cdot10^{-5}$; hasil $-4.64\cdot10^{-5}$.
63. $(-3.75+(3.75))\cdot10^{-2}$=$0\cdot10^{-2}$; hasil $0$.
64. $(4.2+(0.061))\cdot10^{-7}$=$4.261\cdot10^{-7}$; hasil $4.261\cdot10^{-7}$.
65. $(1.3-(2.4))\cdot10^{9}$=$-1.1\cdot10^{9}$; hasil $-1.1\cdot10^{9}$.

### F. Penerapan skala dan satuan

66. $2.74\cdot10^{4}\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
67. $4.18\cdot10^{19}\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
68. $9.3\cdot10^{-8}\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
69. $6.35\cdot10^{12}\,\mathrm m^3$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
70. $8.7\cdot10^{11}\,\mathrm s$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
71. $3.7\cdot10^{-26}\,\mathrm g$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
72. $406000000\,\mathrm{m/s}$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
73. $0.00000000000741\,\mathrm s$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
74. $0.00000209\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
75. $5018000000000000\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
76. $(7.2)(3.5)\cdot 10^{8-5}=25.2\cdot10^{3}=2.52\cdot10^4\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
77. $7.2\cdot10^{-7}\,\mathrm g$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
78. $(9.2)(3)\cdot10^{3+5}=2.76\cdot10^9\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
79. $(7)(6.4)\cdot10^{-9+12}=4.48\cdot10^4\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
80. $(2.8)(4.5)\cdot10^{18-3}=1.26\cdot10^{16}\,\mathrm g$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
81. $18.49\cdot10^{-10}=1.849\cdot10^{-9}\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
82. $7.2\cdot10^{-7}\,\mathrm m=0.72\,\text{mikrometer}$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
83. $8\cdot10^{-12}\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
84. $3\cdot10^{10}\,\text{kejadian/s}$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
85. $3\cdot10^5$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.

### G. Angka penting

86. $6.78125\cdot10^{5}\approx 6.78\cdot10^{5}$. Langkah awal pelaporan $10^{3}$.
87. $1.20409\cdot10^{-3}\approx 1.204\cdot10^{-3}$. Langkah awal pelaporan $10^{-6}$.
88. $-5.675\cdot10^{-9}\approx -5.68\cdot10^{-9}$. Langkah awal pelaporan $10^{-11}$.
89. $9.9991\cdot10^{6}\approx 1.0\cdot10^{7}$. Langkah awal pelaporan $10^{5}$.
90. $1.049\cdot10^{-4}\approx 1.0\cdot10^{-4}$. Langkah awal pelaporan $10^{-5}$.
91. $6.79\cdot10^{-7}\approx 6.7900\cdot10^{-7}$. Langkah awal pelaporan $10^{-11}$.
92. $2.445\cdot10^{8}\approx 2.45\cdot10^{8}$. Langkah awal pelaporan $10^{6}$.
93. $8.15\cdot10^{-2}\approx 8.2\cdot10^{-2}$. Langkah awal pelaporan $10^{-3}$.

### H. Review kumulatif dan bukti

94. $-8,-7,-6,-5$.
95. $28x^3y^9$; produk koefisien dan jumlah indeks tiap basis.
96. $-9$; hitung dalam ke luar: $|-9|=9$, negatif pertama $-9$, kedua $9$, terluar $-9$.
97. $a^5c^3/b^7$ dengan $b,c\ne0$; $a$ boleh nol.
98. $1/(5z-3)^4$ dengan $z\ne3/5$.
99. Dengan $x<0$ dan $10^n>0$, produk negatif oleh aturan tanda.
100. Tidak, $10^0=1$, sehingga $4\cdot10^0=4$.
101. Ya, kedua faktor positif oleh sifat basis 10 dan definisi.
102. $-2.9\cdot10^6<-8.4\cdot10^5$ karena magnitudo pertama lebih besar.
103. Kedua nilai sama; koefisien 30 melanggar rentang. Bentuk baku $3\cdot10^{-3}$.
104. Tidak; yang pertama 3099, yang kedua 3100, selisih 1. Dapat sama setelah pembulatan yang dinyatakan.
105. Ruas kiri $30+400=430$; ruas kanan $7\cdot10^3=7000$.

## 11. Evaluasi penguasaan tanpa kunci

Tulis langkah dan alasan, bukan hanya angka jawaban. Gunakan desimal eksak kecuali soal menyatakan pembulatan.

1. Jelaskan mengapa perkalian dengan 10 menggeser nilai tempat, dengan distribusi dan contoh lima digit.
2. Buktikan bahwa pasangan baku untuk bilangan real nonnol tidak mungkin mempunyai dua eksponen berbeda.
3. Jelaskan syarat baku pada koefisien, indeks, tanda, dan nol. Berikan masing-masing satu contoh benar, salah nilai, dan benar nilai tetapi salah format.
4. Ubah $650091.08$, $0.00000000312$, $-0.00000000000000709$, $1$, dan $0$ ke bentuk baku.
5. Tulis $8.34\cdot10^{17}$ dan $-9.012\cdot10^{-15}$ dalam desimal, lalu buktikan konversi baliknya benar.
6. Normalkan $0.092\cdot10^{43}$, $-100.001\cdot10^{-9}$, dan $5.18\cdot10^0$.
7. Jelaskan dari hukum pangkat mengapa indeks harus dijumlahkan pada perkalian dua bilangan notasi ilmiah.
8. Hitung $(7.5\cdot10^{21})(1.8\cdot10^{-27})$ dan $(-2.2\cdot10^{-5})(-5.4\cdot10^{-11})$.
9. Tentukan $(8.3\cdot10^{-42})^2$ dan $(2\cdot10^{-4})^{-3}$; cek melalui hukum pangkat majemuk.
10. Hitung $(1.5\cdot10^4)/(6\cdot10^{-8})$ dan sebutkan syarat hasil bagi.
11. Hitung $(5.071\cdot10^6)+(6.9\cdot10^3)$ serta $(6.00002\cdot10^7)-(5.99999\cdot10^7)$.
12. Urutkan $-4.1\cdot10^5,\ -9.8\cdot10^4,\ 0,\ 1.02\cdot10^{-5},\ 9.6\cdot10^{-6}$ dari kecil ke besar. Terangkan tanda dan orde skala.
13. Sebuah larutan model berisi $1.6\cdot10^{17}$ unit, masing-masing massa $4.2\cdot10^{-20}$ g. Tentukan massa total gram lalu kilogram.
14. Sebuah area model sebesar $5.65\cdot10^{16}$ m² dikurangi menjadi $0.00000000009$ kali semula; tentukan luas baru. Bandingkan makna skala luas langsung dan skala panjang sisi.
15. Ubah 485 mikrometer menjadi meter, kemudian tentukan luas persegi dengan sisi tersebut dalam meter persegi.
16. Jelaskan perbedaan pelaporan $2.60\cdot10^5$ dan $2.6\cdot10^5$. Bila keduanya angka eksak, apakah nilainya sama?
17. Bulatkan $-4.275\cdot10^{-12}$ dan $9.9995\cdot10^7$ ke tiga angka penting dengan aturan ikatan menjauhi nol. Tulis batas galat awalnya.
18. Buktikan dengan dua kelipatan yang mengapit masukan bahwa pembulatan ke langkah $h>0$ memiliki galat paling besar $h/2$; tunjukkan contoh pembulatan dua tahap yang berbeda dari pembulatan langsung.
19. Tentukan integer $t$ yang memenuhi $-11<t<-5$. Sederhanakan $(3y^4z^2)(7y^3z^5)$.
20. Evaluasi $-[-(-|{-12}|)]$, lalu tulis $q^{-2}r^3/s^{-5}$ dengan indeks positif dan domain; tulis pula $(3w+2)^4(3w+2)^{-9}$ dengan syarat.

**Gerbang penguasaan:** target 17/20 dengan butir 1–3, 7, 11, 16 dan 18 benar dari sisi alasan. Jika konversi gagal, kembali ke tabel nilai tempat; jika tanda/indeks tertukar, ulangi hukum Bab 2.3 A–B; jika hasil akhir benar tetapi melanggar rentang baku, audit §3 dan §5; jika pembulatan memakai sama dengan untuk angka yang berubah nilainya, ulangi §8.

**Audit sumber R2 §3.8 (hlm. 163–170).** Seluruh §3.8.1–3.8.12 termasuk contoh, latihan aplikasi, kuadrat dan review sampai sebelum heading §3.9 telah diperiksa. Naskah ini menutup kedua konversi (positif besar, desimal sangat kecil, nol di tengah, pangkat sepuluh murni), normalisasi hasil kali, variasi kombinasi indeks positif/negatif, pangkat dua, penerapan panjang/luas/volume/massa/waktu/laju serta hitungan unit dan faktor proporsi, dan lima jenis review (integer pada pertidaksamaan terbuka, produk monomial, nilai mutlak bertanda berlapis, hasil bagi pangkat negatif, produk kelompok berpangkat dengan syarat).

Perluasan mengenai tanda, nol, keunikan, pembagian, jumlah/selisih, pembulatan serta angka penting merupakan bahan tambahan asli, bukan materi yang diklaim berasal dari R2 §3.8.

Berikutnya: Bab 2.3 D — akar positif dan eksponen rasional, dengan R1 Bab 3 §3.
