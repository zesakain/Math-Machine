# Bab 3.3 A — Akar kuadrat: tanda, domain, penyederhanaan dan penyebut

> **Sumber utama:** Ellis–Burzynski (R2), *Elementary Algebra*, §§9.2–9.3 hlm. 660–677 (PDF hlm. 668–685 hingga heading §9.4), jawaban terkait hlm. 713–717 (PDF 721–725); R1 Serge Lang, *Basic Mathematics*, Bab 3 §2 hlm. 65–70 (PDF 81–86), terutama keunikan akar utama, nilai mutlak, hasil bagi dan rasionalisasi awal. R2 hlm. 661, 668–669, 672–673, 676–677 dan 713 diperiksa visual. R1 3 §2 masih terbuka hingga seluruh rasionalisasi dengan konjugat, bentuk a+b√d dan invers, persamaan radikal serta latihan sisanya dituntaskan; bagian ini tidak mengklaim menyelesaikan semuanya. Kredit istilah H6, H30, H34 di [register referensi](../../REFERENCES.md), serta kredit sebelumnya pada real/akar. Penjelasan, bukti, contoh, latihan, evaluasi adalah karya orisinal.

## 1. Akar adalah pertanyaan yang dibalik

Jika Anda tahu $7^2=49$, Anda sudah memiliki setengah pengertian akar kuadrat. Pertanyaan baru bukan “berapa $7$ dikali $7$?”, melainkan “bilangan mana yang kuadratnya sama dengan 49?” Pada real, ada dua jawaban, $7$ dan $-7$, sebab $(-7)(-7)=49$. Tapi notasi $\sqrt{49}$ hanya menyatakan **satu** dari kedua bilangan itu.

Kita perlu membedakan tiga pernyataan berikut:

| Pernyataan | Artinya |
|---|---|
| $x^2=49$ | Persamaan; dua solusi $x=\pm7$ |
| $\sqrt{49}=7$ | Nilai akar utama tunggal, nonnegatif |
| $-\sqrt{49}=-7$ | Negasi nilai akar utama, akar sekunder pada a>0 |

Tidak ada kontradiksi antara dua solusi persamaan dan satu nilai fungsi akar. Simbol akar telah diberi definisi tunggal agar operasi konsisten. Ini sama seperti kita mendefinisikan nilai mutlak sebagai nilai nonnegatif; bukan tebakan bahwa akar selalu harus bertanda plus ketika menyelesaikan persamaan.

**Tujuan:** membedakan akar utama/sekunder, tanda di dalam dan luar akar, aproksimasi serta pengapit, menentukan domain; memperoleh basis kuadrat dengan nilai mutlak yang benar, membuktikan sifat produk/hasil bagi beserta batas domain, memisahkan faktor genap dari ganjil, merasionalkan penyebut satu radikal, dan memeriksa setiap langkah melalui kuadrat, nonnegativitas dan domain.

Review rasional/pertidaksamaan dijelaskan dari dasar yang telah diketahui, bukan menganggap bab 8 R2 sudah selesai.

## 2. Bahasa dan konvensi

- *Root* (akar) telah dijelaskan dalam Bab 2.3 D dan 3.2 D. *Square root* adalah akar pangkat dua; kata kuadrat berkaitan dengan persegi, bukan awalan untuk menegasikan.
- *Akar utama* (*principal square root*): principal berasal dari Latin *principalis*, melalui Anglo-French, berkaitan dengan *princeps* (yang utama/pertama). Pada $a>0$, $\sqrt a$ adalah bilangan positif unik yang kuadratnya $a$. Untuk $a=0$, $\sqrt0=0$. Akar sekunder adalah $-\sqrt a$ bila $a>0$, negatif; pada nol dua penulisan sama saja.
- *Radikal* (*radical*) dari Latin *radicalis/radix*, berhubungan dengan akar. Ekspresi $\sqrt a$ memuat tanda radikal $\sqrt{\phantom a}$, dan bagian yang berada di bawah garis horisontalnya, $a$, adalah *radikan* (*radicand*, Latin *radicandum*, bentuk dari kata kerja *radicari*). Garis menandai pengelompokan; $\sqrt{x+3}$ berbeda dari $\sqrt x+3$.
- *Aproksimasi* (*approximation*) berkaitan dengan Latin *approximare*, mendekat. Simbol $\approx$ menyatakan kesamaan hampiran, bukan identitas. Pembulatan 2 desimal memberikan representasi dekat, bukan mengubah bilangan irasional menjadi rasional yang tepat.
- *Kuadrat sempurna* (*perfect square*) telah dibahas pada Bab 3.2 C. Untuk bilangan, R2 §9.3 menggunakan arti kuadrat suatu bilangan rasional. Pada monomial, syarat juga melibatkan pangkat setiap peubah.
- *Rasionalisasi* ialah mengubah bentuk yang ekuivalen sehingga penyebut atau pembilang tidak lagi memuat radikal yang ditargetkan. Istilah berasal dari *rational* (asal kata sudah dibahas) dan sufiks *-ize*. Ini konvensi manipulasi aljabar, bukan perintah bahwa akar hanya boleh di pembilang. R1 secara eksplisit membahas manfaat kedua arah dan bahwa pilihan bentuk tergantung tujuan.

Kredit sejarah kata H34; definisi dan pembuktian bukan hasil dari sejarah istilah. **Epistemologi.** Keberadaan akar positif adalah sifat sistem real yang telah kita pakai sejak Bab 2.3 D, terkait kelengkapan real. Di sini kita menggunakan eksistensi itu dan membuktikan keunikan serta berbagai identitas dari hukum aljabar dan urutan. Kita tidak menyatakan eksperimen kalkulator sebagai bukti umum.

## 3. Eksistensi, keunikan dan nol

Untuk $a>0$ diasumsikan akar positif $r$ ada, dengan $r^2=a$. Misalkan bilangan real $t$ juga memenuhi $t^2=a$. Maka

```math
t^2-r^2=(t-r)(t+r)=0.
```

Hukum hasil kali nol memberi $t=r$ atau $t=-r$. Kedua nilai berbeda karena $r>0$. Ini membuktikan hanya ada dua akar real pada $a>0$. Jika $a=0$, $t^2=0$ mengharuskan $t=0$, sehingga satu akar saja. Jika $a<0$, tidak ada akar real karena $t^2\ge0$ untuk seluruh real.

Kita definisikan $\sqrt a$ sebagai satu-satunya akar **nonnegatif** untuk $a\ge0$. Maka $(\sqrt a)^2=a$. Sebaliknya, $\sqrt{t^2}$ tidak selalu $t$, sebab bila $t<0$ kita perlu $-t$. Aturannya adalah

```math
\sqrt{t^2}=|t|=\begin{cases}t&t\ge0,\\-t&t<0.\end{cases}
```

Contoh $x=-5$: $\sqrt{x^2}=\sqrt{25}=5=-x$. Jangan menghapus kuadrat dan akar tanpa memeriksa tanda. Pernyataan ini juga mengikuti dari bukti akar unik: $|t|\ge0$ dan $|t|^2=t^2$.

### Angka eksak, pecahan dan desimal

$\sqrt{121}=11$, $\sqrt{49/100}=7/10$, dan $\sqrt{0.64}=8/10=0.8$. Dengan pecahan Anda dapat memeriksa secara eksak: $(8/10)^2=64/100=0.64$. Dua akar bilangan tersebut adalah masing-masing pasangan plus/minus. Tetapi $\sqrt{0.2}=\sqrt{1/5}$ bukan 0.2; karena $0.2^2=0.04$. Rasionalisasi memberi $\sqrt5/5$ sebagai bentuk eksak.

Di PDF sumber, soal 9.8 dan 9.9 hlm. 661 dan jawabannya hlm. 713 diperiksa visual; kunci mencetak pasangan decimal untuk 0,1 dan 0,09 yang bila dikuadratkan tidak menghasilkan angka asal. Koreksi dengan pengujian: $\sqrt{0.1}=\sqrt{10}/10$, sedangkan $\sqrt{0.09}=0.3$. Dua nilai pada setiap kasus berlawanan tanda. Jangan percaya jawaban hanya karena tercetak; kuadratkan dan cocokkan.

### Mengapit dan membulatkan

Untuk $a=58$, $7^2=49<58<64=8^2$. Dari monotonitas kuadrat pada nonnegatif (Bab 2.2) diperoleh $7<\sqrt{58}<8$. Persempit: $7.61^2=57.9121<58$, $7.62^2=58.0644>58$. Nilai kalkulator mendekati 7.615773..., dan pembulatan dua desimal 7.62 (karena angka desimal ketiga 5 diikuti digit nonnol).

Akar kedua mendekati -7.62. Tulis $\sqrt{58}\approx7.62$, tidak sama persis. Verifikasi pembulatan dengan membandingkan kuadrat batas $7.615$ dan $7.625$; nilai eksak berada dalam interval pembulatan itu.

## 4. Tanda dan radikan: kapan sebuah ekspresi real?

| Ekspresi | Nilai dalam real |
|---|---|
| $\sqrt{36}$ | 6 |
| $-\sqrt{36}$ | -6 |
| $\sqrt{-36}$ | tidak real |
| $-\sqrt{-36}$ | tidak real |
| $-(-\sqrt{36})$ | 6 |
| $\sqrt{(-6)^2}$ | 6 |

Negasi luar tidak menyembuhkan radikan negatif. Akar utama sendiri hanya terdefinisi pada bilangan real tak negatif. Bilangan kompleks akan dipelajari kelak jika peta menuntut; jangan menyulap akar negatif menjadi real.

Syarat domain diperoleh dari pertidaksamaan $R(x)\ge0$ untuk radikan $R$. Misal $\sqrt{5x-13}$: $5x-13\ge0$, sehingga $x\ge13/5$. Batas termasuk karena $\sqrt0=0$. Untuk $\sqrt{18-4y}$, $-4y\ge-18$ sehingga $y\le9/2$. Tanda berbalik sebab dibagi bilangan negatif. Ini menggunakan aturan urutan, bukan menggambar tebakan.

Bila akar berada di **penyebut**, syarat lebih ketat: $1/\sqrt{x-2}$ memerlukan $x>2$; akar harus positif karena tidak boleh menjadi nol. Bila akar dari **hasil bagi**, syarat adalah penyebut radikan tak nol dan nilai hasil bagi nonnegatif. Untuk $\sqrt{(x-3)/(x+2)}$, uji tanda pada interval yang dibagi -2 dan 3:
- $x<-2$: kedua bilangan negatif, hasil bagi positif;
- $-2<x<3$: tanda berlawanan, hasil bagi negatif;
- $x>3$: kedua positif;
- $x=-2$ dikeluarkan, $x=3$ masuk.
Domain $(-\infty,-2)\cup[3,\infty)$. Tidak boleh memperlakukan $\sqrt{(x-3)/(x+2)}$ otomatis sama dengan $\sqrt{x-3}/\sqrt{x+2}$ pada cabang pertama. Di cabang itu kedua radikan terpisah negatif.

Sumber R2 secara pedagogis sering memakai asumsi peubah nonnegatif dan radikan bermakna. Kita menuliskan asumsi tersebut pada latihan standar; kemudian kita pelajari domain umum secara eksplisit. Peubah nonnegatif saja **tidak** menjamin $(x-7)$ nonnegatif.

## 5. Kuadrat sempurna dan eksponen genap: gunakan nilai mutlak

Monomial $169a^6b^{10}$ merupakan kuadrat dari $13a^3b^5$. Akar utamanya adalah

```math
\sqrt{169a^6b^{10}}=13|a|^3|b|^5.
```

Jika $a,b$ diketahui nonnegatif, cukup $13a^3b^5$. Bila pangkat di dalam akar $2k$ dengan k integer nonnegatif, $\sqrt{x^{2k}}=|x|^k$. Apabila k genap, $x^k$ sudah nonnegatif, sehingga nilai mutlak boleh hilang. Untuk $k=0$, jangan memperkenalkan konvensi $0^0$ secara sembarangan; bila x=0 dan pangkat nol tidak didefinisikan, nyatakan batas domain.

Kelompok berpangkat berlaku dengan aturan yang sama. $\sqrt{(m-10)^2}=|m-10|$, $\sqrt{(m-10)^4}=(m-10)^2$. Bahkan jika m nonnegatif, mengambil $m-10$ tanpa absolut salah saat m<10. Contoh lebih kompleks:

```math
-\sqrt{225u^8(v-4)^2}=-15u^4|v-4|.
```

Tanda minus di luar tidak masuk ke radikan; pangkat $u^4$ selalu nonnegatif. Untuk pecahan kuadrat dengan denominator nonnol,

```math
\sqrt{\frac{49a^6(b-3)^2}{64x^4y^6}}=\frac{7|a|^3|b-3|}{8x^2|y|^3},\quad x\ne0,\ y\ne0.
```

Sumber kunci p713 soal 9.23 menghilangkan nilai mutlak dari kelompok $z^2-1$, walaupun z nonnegatif belum menjamin tanda kelompok. Secara umum $\sqrt{(z^2-1)^2}=|z^2-1|$. Serupa contoh 9.26 hlm. 673 menulis $x-4$ untuk akar kuadrat sempurna, tetapi harus $|x-4|$ tanpa syarat tambahan x≥4. Dua koreksi ini bukan sekadar pilihan notasi; keduanya menjaga definisi akar utama.

**Catatan tentang jumlah:** pada bentuk seperti $\sqrt{(r-3)^6+(5r+2)^2}$, tidak boleh memisahkan akar menjadi dua akar dan menjumlahkannya. Dua kuadrat dijumlahkan belum tentu menghasilkan kuadrat suatu ekspresi polinomial.

Sumber memberi latihan 9.84 berupa akar jumlah kelompok berpangkat (visual terverifikasi), meskipun instruksi umum meminta menghilangkan tanda akar. Kita hanya menyederhanakan jika ada identitas yang sah, bukan memaksakan instruksi berlawanan dengan matematika.

## 6. Sifat produk dan hasil bagi: teorema dengan syarat

Jika $a,b\ge0$, maka $\sqrt a\sqrt b\ge0$. Kuadratnya:

```math
(\sqrt a\sqrt b)^2=ab.
```

Dengan eksistensi dan keunikan akar nonnegatif, hasilnya harus $\sqrt{ab}$. Maka

```math
\boxed{\sqrt{ab}=\sqrt a\sqrt b \quad (a,b\ge0).}
```

Untuk hasil bagi, bila $a\ge0,b>0$, calon $\sqrt a/\sqrt b$ nonnegatif dan kuadratnya $a/b$. Maka

```math
\boxed{\sqrt{a/b}=\frac{\sqrt a}{\sqrt b} \quad (a\ge0,b>0).}
```

Syarat meliputi a=0, dan b nonnol. Bila kedua angka negatif tetapi ab positif, sisi kiri produk dapat real namun kanan tidak. Misal $\sqrt{(-4)(-9)}=6$, sedangkan akar -4 dan -9 masing-masing bukan real. Demikian pula hasil bagi negatif dengan negatif boleh bernilai positif; akar terpisah tidak sah sebelum menulis ulang pembilang/penyebut dengan tanda positif.

Tidak ada sifat serupa untuk penjumlahan/pengurangan. $\sqrt{9+16}=5$, sedangkan $\sqrt9+\sqrt{16}=7$. Untuk selisih $\sqrt{36-16}=2\sqrt5$, sedangkan $6-4=2$. Bukti sifat produk tidak berlaku karena kuadrat jumlah memiliki kontribusi silang $2\sqrt a\sqrt b$.

**Sempurna dalam kelas rasional.** $a\ge0$ disebut kuadrat sempurna rasional bila ada rasional $r$ dengan $r^2=a$. Akar utama a rasional jika dan hanya jika a kuadrat rasional. Misal $2/9$ bukan kuadrat rasional karena pembilang 2 bukan kuadrat integer; $\sqrt{2/9}=\sqrt2/3$ irasional.

Buktikan kriteria: bila $a=m/n$ dalam bentuk sederhana positif, rasional $r=p/q$ dalam bentuk sederhana juga mempunyai kuadrat $p^2/q^2$ sederhana. Keunikan pecahan sederhana memaksa $m=p^2,n=q^2$. Sebaliknya kedua kuadrat menghasilkan akar rasional.

## 7. Menyederhanakan tanpa pecahan: pemisahan pangkat ganjil

Contoh $\sqrt{72x^7y^{10}}$ untuk x,y nonnegatif. Pisahkan bagian kuadrat:

```math
72x^7y^{10}=36\cdot2\cdot x^6x\cdot y^{10}=(6x^3y^5)^2(2x).
```

Maka

```math
\sqrt{72x^7y^{10}}=6x^3y^5\sqrt{2x}.
```

Bagaimana memperoleh angka 36? Faktorisasi prima $72=2^3\cdot3^2=(2\cdot3)^2\cdot2$. Pasangkan faktor prima dua-dua; tiap pasangan pindah sebagai satu faktor di luar akar. Untuk peubah pangkat e, tulis e=2k+r dengan r=0 atau 1; $x^e=(x^k)^2x^r$.

Sisa r adalah pangkat di dalam akar setelah mengeluarkan bagian genap. Jika semua peubah nonnegatif, faktor yang keluar tidak negatif. Koefisien luar yang sudah ada tetap dikalikan: $-4\sqrt{75p^5}= -4(5p^2\sqrt{3p})=-20p^2\sqrt{3p}$ pada p≥0.

Contoh multi-peubah tinggi:

```math
\sqrt{192a^{21}b^7c^{12}}=8a^{10}b^3c^6\sqrt{3ab}\quad(a,b,c\ge0).
```

Karena $192=64\cdot3$, $21=2\cdot10+1$, $7=2\cdot3+1$, $12=2\cdot6$. Kuadrat hasil utama yang nonnegatif mengembalikan radikan, sehingga bukan tebak bentuk.

Untuk kelompok nonnegatif, $U=t-5\ge0$, $\sqrt{48x^6U^9}=4x^3U^4\sqrt{3U}$ bagi x≥0. Bila tanda kelompok bebas dan seluruh pangkatnya genap, gunakan nilai mutlak seperti sebelumnya.

**Jangan hilangkan kasus nol.** Pada $\sqrt{x^2y}$, domain keseluruhan adalah $x=0$ atau $y\ge0$ (jika x≠0, $x^2>0$). Bentuk $|x|\sqrt y$ hanya real bila y≥0. Pada x=0,y negatif, akar asal 0, tetapi bentuk terpisah mengandung akar negatif. Tulis cabang $x=0$ sendiri agar domain asal tetap utuh. Ini berbeda dari kasus latihan yang sejak awal menyatakan semua peubah nonnegatif.

Jika x,y bebas, radikan $x^3y^3=(xy)^3$ nonnegatif bila xy≥0, jadi $\sqrt{x^3y^3}=|xy|\sqrt{xy}$ pada domain itu. Tidak boleh memecah menjadi $\sqrt x\sqrt y$ saat x,y keduanya negatif. Faktor yang dikeluarkan harus menyisakan radikan sah.

## 8. Menyederhanakan pecahan dan merasionalkan satu radikal

Dalam konvensi bentuk sederhana R2, kita mengeluarkan faktor kuadrat dari radikan, tidak menyisakan pecahan dalam radikan, dan tidak menyisakan akar di penyebut. Ketiga tujuan ini adalah konvensi penyajian yang berguna untuk latihan, bukan satu-satunya bentuk benar. R1 Lang mengingatkan bahwa kadang bentuk dengan akar di penyebut justru lebih berguna.

Untuk $a\ge0,b>0$:

```math
\sqrt{\frac ab}=\frac{\sqrt a}{\sqrt b}
=\frac{\sqrt a\sqrt b}{\sqrt b\sqrt b}
=\frac{\sqrt{ab}}b.
```

Langkah kedua mengalikan dengan 1 dalam bentuk $\sqrt b/\sqrt b$, sah karena b>0; tidak ada pencoretan arbitrer. Setelah itu keluarkan faktor kuadrat dari akar pembilang.

Contoh $\sqrt{11/6}=\sqrt{66}/6$. Contoh pembilang kuadrat: $\sqrt{25/12}=5/\sqrt{12}=5/(2\sqrt3)=5\sqrt3/6$. Jika penyebut sudah kuadrat sempurna, $\sqrt{49/81}=7/9$, tidak ada radikal tersisa.

Contoh dengan pangkat: $\sqrt{\frac{18a^5}{7b^7}}$ pada a≥0,b>0. Tulis radikan sebagai $\frac{a^4}{b^6}\frac{18a}{7b}$. Maka

```math
\sqrt{\frac{18a^5}{7b^7}}
=\frac{a^2}{b^3}\frac{\sqrt{126ab}}{7b}
=\frac{3a^2\sqrt{14ab}}{7b^4}.
```

Cek: kuadrat pembilang $9a^4(14ab)=126a^5b$, kuadrat penyebut $49b^8$, hasil $(18a^5)/(7b^7)$. Pada domain asumsi, kedua sisi nonnegatif. Untuk real bebas, perlu memeriksa tanda radikan dan domain sebelum memecah.

Rasionalisasi akar di denominator juga berlaku pada pecahan yang sudah memuat akar terpisah:

```math
-\frac{3\sqrt{28}}{\sqrt5}=-\frac{3\sqrt{140}}5=-\frac{6\sqrt{35}}5.
```

Jangan lupa tanda luar. Kita tidak menyatakan seluruh bentuk penyebut dua suku $A+\sqrt B$ telah dituntaskan; konjugat pembilang/penyebut akan dibahas dalam bab selanjutnya agar semua R1 §2 dan R2 §9.5 terpenuhi.

## 9. Dua pemeriksaan independen: kuadrat dan domain

Jika calon penyederhanaan $F(x)$ untuk $\sqrt{R(x)}$ ditemukan, dua syarat bersama untuk nilai akar utama adalah $F(x)^2=R(x)$ dan $F(x)\ge0$ pada wilayah yang sedang diuji. Ini perlu dan cukup dari keunikan akar nonnegatif.

Untuk tanda luar minus, periksa dahulu akar utama, baru negasikan. Jika F hanya memenuhi kuadrat tetapi negatif pada suatu titik, solusi salah untuk akar utama. Jika F memiliki domain lebih sempit, tulis syarat/cabang agar kesetaraan tidak menghilangkan nilai.

Contoh $x^2-10x+25=(x-5)^2$. Dua calon $x-5$ dan $5-x$ sama-sama mempunyai kuadrat sama, tetapi keduanya bukan akar utama global. Hanya $|x-5|$ yang memenuhi nonnegativitas pada semua real. Pada domain x≥5 calon pertama benar; pada x≤5 calon kedua benar. Ini menjelaskan bagaimana faktorisasi bab sebelumnya menyediakan cara menemukan basis, dan definisi akar menentukan tanda.

## 10. Review lintas materi: lima keluarga dari masing-masing seksi

Sumber R2 §§9.2–9.3 memasukkan review rasional, pembagian, pertidaksamaan dan grafik. Kita beri mini pelajaran untuk setiap keluarga tanpa menutup unit rasional/grafik lain yang belum ditulis.

**Pembagian ekspresi rasional.** $\frac{x^2-16}{4x^2-1}\div\frac{x-4}{2x+1}$. Domain awal: $x\ne4,\pm1/2$. Faktorkan selisih kuadrat, balik pembagi hanya ketika pembagi tidak nol, lalu batalkan faktor nonnol. Hasil $(x+4)/(2x-1)$ dengan domain awal tetap.

**Penjumlahan rasional.** $\frac2{x+3}+\frac1{x-3}+\frac6{x^2-9}$. Domain x≠±3. Penyebut bersama $(x+3)(x-3)$; pembilang $2(x-3)+(x+3)+6=3x+3$. Hasil $3(x+1)/(x^2-9)$.

**Persamaan rasional.** $\frac1{x-5}=\frac{10}{(x-5)(x+1)}-\frac1{x+1}$. Domain x≠5,−1. Kali penyebut bersama: $x+1=10-(x-5)$, sehingga $2x=14$, x=7. Uji kembali di persamaan asal: kiri 1/2, kanan 10/16−1/8=1/2.

**Pembagian monomial.** $\frac{20x^5-15x^3+10x}{5x}=4x^4-3x^2+2$ pada x≠0. Identitas hasil perkalian formal tetap berlaku saat x=0.

**Pembagian polinomial dengan sisa.** Bagi $P=x^3-3x^2+8x-15$ dengan $D=x-2$: pertama $x^3/x=x^2$; kurangi $x^2(x-2)$, sisa $-x^2+8x-15$. Berikutnya $-x^2/x=-x$; kurangi $-x(x-2)$, sisa $6x-15$. Terakhir ambil 6; kurangi $6(x-2)$, sisa -3. Identitas $P=D(x^2-x+6)-3$. Hasil bagi rasional adalah $x^2-x+6-3/(x-2)$ pada x≠2.

**Pertidaksamaan dan grafik satu peubah.** $4(a+1)\le3(2a+1)$ memberi $1\le2a$, a≥1/2. Grafik garis bilangan memakai titik tertutup dan sinar ke kanan, bukan bidang. Contoh lain $5x\le3(x+2)-2$ memberi x≤2, titik tertutup 2 dan sinar ke kiri.

**Kemiringan garis.** Bila titik A=(x1,y1), B=(x2,y2) dengan x2≠x1, kemiringan $m=(y2-y1)/(x2-x1)$. Untuk x2>x1, m positif berarti y2>y1 (tinggi meningkat ke kanan), negatif berarti turun, nol horizontal; vertikal tidak mempunyai nilai m terhingga. Ini review sifat tanda, bukan pengganti pembahasan lengkap koordinat/kemiringan.

**Pecahan kompleks.** $\frac{4+3/x}{4-3/x}=\frac{4x+3}{4x-3}$ dengan x≠0 dan x≠3/4. Hasil diperoleh mengalikan **seluruh** pembilang dan penyebut dengan x, tidak menghapus x dari salah satu suku saja.

**Kembali ke akar utama.** $\sqrt{144a^8b^{10}c^6}=12a^4b^5c^3$ pada peubah nonnegatif. Jika tanda bebas, $12a^4|b|^5|c|^3$. Semua review menguatkan satu kebiasaan: simpan domain, cek distributivitas, dan bedakan identitas formal dari hasil bagi numerik yang membutuhkan syarat.

## 11. Latihan bertingkat (158 soal)

Nomor 1–35 akar bilangan, tanda dan desimal; 36–45 aproksimasi dan apitan; 46–57 domain linear; 58–102 akar monomial genap/ganjil, koefisien, tanda dan banyak peubah; 103–133 pecahan dan rasionalisasi; 134–158 kelompok berpangkat, nilai mutlak, domain umum dan review.

Latihan standar dengan peubah nonnegatif dan denominator positif menyatakan asumsi itu eksplisit. Bila soal menyatakan semua real, jangan menyembunyikan syarat baru. Tulis bentuk eksak bila tidak diminta pembulatan, dan sebut seluruh akar real bila pertanyaannya meminta akar-akar, bukan nilai akar utama.

1. Sebutkan semua akar kuadrat real dari $0$.
2. Sebutkan semua akar kuadrat real dari $1$.
3. Sebutkan semua akar kuadrat real dari $196$.
4. Sebutkan semua akar kuadrat real dari $289$.
5. Sebutkan semua akar kuadrat real dari $576$.
6. Sebutkan semua akar kuadrat real dari $1024$.
7. Sebutkan semua akar kuadrat real dari $12100$.
8. Sebutkan semua akar kuadrat real dari $\frac{4}{81}$.
9. Sebutkan semua akar kuadrat real dari $\frac{49}{121}$.
10. Sebutkan semua akar kuadrat real dari $\frac{64}{225}$.
11. Sebutkan semua akar kuadrat real dari $\frac{169}{256}$.
12. Sebutkan semua akar kuadrat real dari $0.16$.
13. Sebutkan semua akar kuadrat real dari $0.36$.
14. Sebutkan semua akar kuadrat real dari $2.56$.
15. Sebutkan semua akar kuadrat real dari $0.01$.
16. Sebutkan semua akar kuadrat real dari $0.1$.
17. Sebutkan semua akar kuadrat real dari $0.09$.
18. Sebutkan semua akar kuadrat real dari $18$.
19. Sebutkan semua akar kuadrat real dari $\frac{5}{7}$.
20. Evaluasi $\sqrt{81}$.
21. Evaluasi $-\sqrt{256}$.
22. Evaluasi $-\sqrt{\frac{25}{64}}$.
23. Evaluasi $\sqrt{\frac{144}{169}}$.
24. Evaluasi $-\sqrt{0.49}$.
25. Evaluasi $\sqrt{1.44}$.
26. Evaluasi $\sqrt{-49}$.
27. Evaluasi $-\sqrt{-64}$.
28. Evaluasi $-\sqrt{-1}$.
29. Evaluasi $\sqrt{-11}$.
30. Evaluasi $-\sqrt{0}$.
31. Evaluasi $-\sqrt{121}$.
32. Evaluasi $-(-\sqrt{16})$.
33. Evaluasi $-(-\sqrt{0.64})$.
34. Evaluasi $-(-\sqrt{-5})$.
35. Evaluasi $-(-\sqrt{\frac{9}{16}})$.
36. Temukan dua akar kuadrat real $2$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
37. Temukan dua akar kuadrat real $7$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
38. Temukan dua akar kuadrat real $13$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
39. Temukan dua akar kuadrat real $19$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
40. Temukan dua akar kuadrat real $38$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
41. Temukan dua akar kuadrat real $57$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
42. Temukan dua akar kuadrat real $82$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
43. Temukan dua akar kuadrat real $115$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
44. Temukan dua akar kuadrat real $0.6$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
45. Temukan dua akar kuadrat real $2.7$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
46. Tentukan domain real bagi $\sqrt{x + 7}$.
47. Tentukan domain real bagi $\sqrt{y - 11}$.
48. Tentukan domain real bagi $\sqrt{2 a + 9}$.
49. Tentukan domain real bagi $\sqrt{3 m - 8}$.
50. Tentukan domain real bagi $\sqrt{5 v + 17}$.
51. Tentukan domain real bagi $\sqrt{7 u - 13}$.
52. Tentukan domain real bagi $\sqrt{6 - 2 b}$.
53. Tentukan domain real bagi $\sqrt{- 3 p - 12}$.
54. Tentukan domain real bagi $\sqrt{19 - 5 q}$.
55. Tentukan domain real bagi $\sqrt{7 - 11 r}$.
56. Tentukan domain real bagi $\sqrt{13 z - 9}$.
57. Tentukan domain real bagi $\sqrt{- 4 d}$.
58. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{a^{6}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
59. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{y^{10}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
60. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{x^{4} y^{14}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
61. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{p^{16} q^{22}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
62. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{144 a^{6} b^{12}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
63. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{81 m^{8} n^{4}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
64. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{169 p^{18} q^{10}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
65. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{225 r^{24} s^{36}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
66. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{36 x^{26} y^{42} z^{14}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
67. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{121 a^{12} b^{24} c^{36} d^{48}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
68. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{9 m^{8} p^{14}}{25}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
69. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{\frac{64 h^{4} k^{8}}{25}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
70. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{49 x^{8} y^{12}}{121 a^{6} b^{10}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
71. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{144 p^{10} q^{4}}{169 r^{8} s^{6}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
72. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{r^{2}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
73. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{9 a^{2} b^{2} c^{2}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
74. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{8 b^{4}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
75. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{45 a^{2}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
76. Sederhanakan dan rasionalkan penyebut jika perlu: $3\sqrt{72 x^{6}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
77. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{48 y^{8}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
78. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{a^{7}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
79. Sederhanakan dan rasionalkan penyebut jika perlu: $4\sqrt{m^{9}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
80. Sederhanakan dan rasionalkan penyebut jika perlu: $-5\sqrt{x^{13}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
81. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{y^{19}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
82. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{49 n^{11}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
83. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{64 x^{15}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
84. Sederhanakan dan rasionalkan penyebut jika perlu: $3\sqrt{121 x^{7} y^{13}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
85. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{81 a^{9} b^{5}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
86. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{20 m^{4} n^{9}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
87. Sederhanakan dan rasionalkan penyebut jika perlu: $4\sqrt{27 a^{8} b^{13}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
88. Sederhanakan dan rasionalkan penyebut jika perlu: $-5\sqrt{25 x^{7}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
89. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{36 y^{9}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
90. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{18 a^{8}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
91. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{75 m^{12}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
92. Sederhanakan dan rasionalkan penyebut jika perlu: $3\sqrt{50 x^{9}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
93. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{20 y^{15}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
94. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{98 a^{7} b^{11}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
95. Sederhanakan dan rasionalkan penyebut jika perlu: $4\sqrt{75 p^{13} q^{7}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
96. Sederhanakan dan rasionalkan penyebut jika perlu: $-5\sqrt{32 a^{7} b^{15}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
97. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{192 x^{25} y^{5}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
98. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{108 x^{6} y^{8} z^{12}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
99. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{9 a^{2} b^{7}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
100. Sederhanakan dan rasionalkan penyebut jika perlu: $3\sqrt{16 x^{4} y^{9}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
101. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{m^{8} n^{10} p^{14} q^{22}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
102. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{432 u^{3} v^{8} w^{5}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
103. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{4}{49}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
104. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{25}{121}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
105. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{\frac{7}{10}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
106. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{5}{13}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
107. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{9}{14}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
108. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{7}{8}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
109. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{18 a^{4}}{5}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
110. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{\frac{32 x^{7}}{7}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
111. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{27 m^{2} n^{5}}{11}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
112. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{5}{a}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
113. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{11}{b}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
114. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{10}{x^{5}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
115. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{\frac{20}{y^{7}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
116. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{64 x^{4} y^{7} z^{11}}{81 a^{5} b^{13}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
117. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{45 x^{9} y^{13}}{28 m^{4} n^{5}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
118. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{9 x^{5} y^{11}}{a^{3} b^{5}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
119. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{9 p^{6}}{16 q^{5}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
120. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{\frac{15 b^{7}}{4 a^{3}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
121. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{n^{9}}{9}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
122. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{98 v^{5}}{125 w^{9}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
123. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{27 a^{3}}{125 b^{11}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
124. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{121 h^{10} k^{14}}{196 p^{9}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
125. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{\frac{m^{3}}{n^{2}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
126. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{2}{3}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
127. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{5}{6}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
128. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{49}{32}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
129. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{18 r^{9}}{55 s^{3}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
130. Sederhanakan $3\frac{\sqrt{45}}{\sqrt{7}}$ dengan merasionalkan penyebut.
131. Sederhanakan $-4\frac{\sqrt{28}}{\sqrt{3}}$ dengan merasionalkan penyebut.
132. Sederhanakan $7\frac{\sqrt{18}}{\sqrt{11}}$ dengan merasionalkan penyebut.
133. Sederhanakan $2\frac{\sqrt{75}}{\sqrt{8}}$ dengan merasionalkan penyebut.
134. Sederhanakan $\sqrt{(x-6)^2}$ untuk seluruh real x.
135. Sederhanakan $-\sqrt{225u^8(v-4)^2}$ untuk semua real u,v.
136. Sederhanakan $-\sqrt{169a^{10}(b-7)^4}$ untuk semua real a,b.
137. Sederhanakan $\sqrt{(2p-5)^6(3q+1)^2}$ tanpa asumsi tanda.
138. Sederhanakan $\sqrt{(r-3)^6+(5r+2)^2}$. Apakah akar dapat didistribusikan ke jumlah?
139. Sederhanakan $-\left[-\sqrt{81a^2b^6(c-8)^2}\right]$ untuk real bebas.
140. Sederhanakan $\sqrt{\frac{121p^6(q-3)^2}{169x^4y^{10}}}$ untuk semua real selain penyebut nol.
141. Sederhanakan $\sqrt{(a^2-12a+36)}$.
142. Sederhanakan $\sqrt{(a^2+4a+4)^6}$ untuk seluruh real.
143. Sederhanakan $\sqrt{32m^7(n-5)^9}$ dalam domain $m\ge 0,n\ge 5$.
144. Sederhanakan $\sqrt{x^2y}$ pada domain semua real yang sebenarnya, bukan hanya x,y≥0.
145. Bolehkah menyatakan $\sqrt{x^3y^3}=|x||y|\sqrt{x}\sqrt y$ untuk semua domain asal?
146. Tentukan domain $\sqrt{(x-3)/(x+2)}$ secara lengkap.
147. Apakah $\sqrt{16+9}=\sqrt{16}+\sqrt9$? Uji juga bentuk selisih dengan $36-16$.
148. Review pembagian rasional: sederhanakan $\frac{x^2-9}{9x^2-1}\div \frac{x-3}{3x+1}$. Pertahankan domain.
149. Review penjumlahan rasional: hitung $\frac1{x+2}+\frac3{x-2}+\frac4{x^2-4}$.
150. Review persamaan rasional: selesaikan $\frac1{x-4}=\frac{8}{(x-4)(x+2)}-\frac1{x+2}$.
151. Review pembagian monomial: $\frac{18x^5-12x^3+6x}{6x}$.
152. Review pembagian polinomial: bagi $x^3-4x^2+7x-10$ dengan $x-3$ memakai pembagian bersusun.
153. Review pertidaksamaan: selesaikan $4(a+3)\le 3(2a-1)$.
154. Review grafik satu peubah: gambar $7x\le 4(x+2)-5$.
155. Review kemiringan: jika garis dibaca kiri ke kanan, apa hubungan tanda kemiringan dan arah perubahan tinggi?
156. Review pecahan kompleks: sederhanakan $\frac{7+2/x}{7-2/x}$.
157. Review akar monomial: sederhanakan $\sqrt{196a^6b^{14}c^{20}}$ untuk peubah nonnegatif.
158. Untuk n integer nonnegatif, sederhanakan $\sqrt{x^{2n}}$ dan $\sqrt{x^{4n}}$ dalam domain x≠0 real; perluas untuk x=0 jika n≥1.

## 12. Pembahasan latihan

Buka setelah mencoba. Akar bilangan positif memiliki dua akar jika diminta keduanya, tetapi simbol akar utama memberi satu nilai nonnegatif. Pada akar monomial, kunci memisahkan faktor luar dan radikan sisa; periksa kuadrat nilai utama, lalu tanda luar. Penyebut yang dihilangkan radikalnya tidak menghapus syarat domain. Pada soal real bebas, nilai mutlak dan cabang nol/negatif memegang peranan penting.

1. $0$ saja.
2. $1$ dan $-1$. Keduanya kuadratnya tepat $1$.
3. $14$ dan $-14$. Keduanya kuadratnya tepat $196$.
4. $17$ dan $-17$. Keduanya kuadratnya tepat $289$.
5. $24$ dan $-24$. Keduanya kuadratnya tepat $576$.
6. $32$ dan $-32$. Keduanya kuadratnya tepat $1024$.
7. $110$ dan $-110$. Keduanya kuadratnya tepat $12100$.
8. $\frac{2}{9}$ dan $-\frac{2}{9}$. Keduanya kuadratnya tepat $\frac{4}{81}$.
9. $\frac{7}{11}$ dan $-\frac{7}{11}$. Keduanya kuadratnya tepat $\frac{49}{121}$.
10. $\frac{8}{15}$ dan $-\frac{8}{15}$. Keduanya kuadratnya tepat $\frac{64}{225}$.
11. $\frac{13}{16}$ dan $-\frac{13}{16}$. Keduanya kuadratnya tepat $\frac{169}{256}$.
12. $\frac{2}{5}$ dan $-\frac{2}{5}$. Keduanya kuadratnya tepat $0.16$.
13. $\frac{3}{5}$ dan $-\frac{3}{5}$. Keduanya kuadratnya tepat $0.36$.
14. $\frac{8}{5}$ dan $-\frac{8}{5}$. Keduanya kuadratnya tepat $2.56$.
15. $\frac{1}{10}$ dan $-\frac{1}{10}$. Keduanya kuadratnya tepat $0.01$.
16. $\frac{\sqrt{10}}{10}$ dan $-\frac{\sqrt{10}}{10}$. Keduanya kuadratnya tepat $0.1$.
17. $\frac{3}{10}$ dan $-\frac{3}{10}$. Keduanya kuadratnya tepat $0.09$.
18. $3 \sqrt{2}$ dan $-3 \sqrt{2}$. Keduanya kuadratnya tepat $18$.
19. $\frac{\sqrt{35}}{7}$ dan $-\frac{\sqrt{35}}{7}$. Keduanya kuadratnya tepat $\frac{5}{7}$.
20. $9$, dengan akar utama terlebih dahulu; tanda luar diterapkan sesudahnya.
21. $-16$, dengan akar utama terlebih dahulu; tanda luar diterapkan sesudahnya.
22. $- \frac{5}{8}$, dengan akar utama terlebih dahulu; tanda luar diterapkan sesudahnya.
23. $\frac{12}{13}$, dengan akar utama terlebih dahulu; tanda luar diterapkan sesudahnya.
24. $- \frac{7}{10}$, dengan akar utama terlebih dahulu; tanda luar diterapkan sesudahnya.
25. $\frac{6}{5}$, dengan akar utama terlebih dahulu; tanda luar diterapkan sesudahnya.
26. Tidak bernilai real karena radikannya negatif.
27. Tidak bernilai real karena radikannya negatif.
28. Tidak bernilai real karena radikannya negatif.
29. Tidak bernilai real karena radikannya negatif.
30. $0$, dengan akar utama terlebih dahulu; tanda luar diterapkan sesudahnya.
31. $-11$, dengan akar utama terlebih dahulu; tanda luar diterapkan sesudahnya.
32. $4$, kedua tanda luar saling meniadakan.
33. $\frac{4}{5}$, kedua tanda luar saling meniadakan.
34. Tidak bernilai real; dua tanda negatif luar tidak mengubah radikan.
35. $\frac{3}{4}$, kedua tanda luar saling meniadakan.
36. Akar utama terletak di antara 1 dan 2. Nilai hampiran $1.41$ dan $-1.41$; pembulatan terpisah dari bentuk eksak.
37. Akar utama terletak di antara 2 dan 3. Nilai hampiran $2.65$ dan $-2.65$; pembulatan terpisah dari bentuk eksak.
38. Akar utama terletak di antara 3 dan 4. Nilai hampiran $3.61$ dan $-3.61$; pembulatan terpisah dari bentuk eksak.
39. Akar utama terletak di antara 4 dan 5. Nilai hampiran $4.36$ dan $-4.36$; pembulatan terpisah dari bentuk eksak.
40. Akar utama terletak di antara 6 dan 7. Nilai hampiran $6.16$ dan $-6.16$; pembulatan terpisah dari bentuk eksak.
41. Akar utama terletak di antara 7 dan 8. Nilai hampiran $7.55$ dan $-7.55$; pembulatan terpisah dari bentuk eksak.
42. Akar utama terletak di antara 9 dan 10. Nilai hampiran $9.06$ dan $-9.06$; pembulatan terpisah dari bentuk eksak.
43. Akar utama terletak di antara 10 dan 11. Nilai hampiran $10.72$ dan $-10.72$; pembulatan terpisah dari bentuk eksak.
44. Akar utama terletak di antara 0 dan 1. Nilai hampiran $0.77$ dan $-0.77$; pembulatan terpisah dari bentuk eksak.
45. Akar utama terletak di antara 1 dan 2. Nilai hampiran $1.64$ dan $-1.64$; pembulatan terpisah dari bentuk eksak.
46. $x + 7\ge0$ memberi $x \ge -7$. Batas termasuk sebab akar nol terdefinisi; tanda tidak berubah.
47. $y - 11\ge0$ memberi $y \ge 11$. Batas termasuk sebab akar nol terdefinisi; tanda tidak berubah.
48. $2 a + 9\ge0$ memberi $a \ge - \frac{9}{2}$. Batas termasuk sebab akar nol terdefinisi; tanda tidak berubah.
49. $3 m - 8\ge0$ memberi $m \ge \frac{8}{3}$. Batas termasuk sebab akar nol terdefinisi; tanda tidak berubah.
50. $5 v + 17\ge0$ memberi $v \ge - \frac{17}{5}$. Batas termasuk sebab akar nol terdefinisi; tanda tidak berubah.
51. $7 u - 13\ge0$ memberi $u \ge \frac{13}{7}$. Batas termasuk sebab akar nol terdefinisi; tanda tidak berubah.
52. $6 - 2 b\ge0$ memberi $b \le 3$. Batas termasuk sebab akar nol terdefinisi; tanda berbalik karena pembagi negatif.
53. $- 3 p - 12\ge0$ memberi $p \le -4$. Batas termasuk sebab akar nol terdefinisi; tanda berbalik karena pembagi negatif.
54. $19 - 5 q\ge0$ memberi $q \le \frac{19}{5}$. Batas termasuk sebab akar nol terdefinisi; tanda berbalik karena pembagi negatif.
55. $7 - 11 r\ge0$ memberi $r \le \frac{7}{11}$. Batas termasuk sebab akar nol terdefinisi; tanda berbalik karena pembagi negatif.
56. $13 z - 9\ge0$ memberi $z \ge \frac{9}{13}$. Batas termasuk sebab akar nol terdefinisi; tanda tidak berubah.
57. $- 4 d\ge0$ memberi $d \le 0$. Batas termasuk sebab akar nol terdefinisi; tanda berbalik karena pembagi negatif.
58. Pisahkan pangkat genap dan sisa ganjil; bagian luar $a^{3}$, radikan sisa $1$. Hasil $a^{3}$ pada domain asumsi.
59. Pisahkan pangkat genap dan sisa ganjil; bagian luar $y^{5}$, radikan sisa $1$. Hasil $y^{5}$ pada domain asumsi.
60. Pisahkan pangkat genap dan sisa ganjil; bagian luar $x^{2} y^{7}$, radikan sisa $1$. Hasil $x^{2} y^{7}$ pada domain asumsi.
61. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- p^{8} q^{11}$, radikan sisa $1$. Hasil $- p^{8} q^{11}$ pada domain asumsi.
62. Pisahkan pangkat genap dan sisa ganjil; bagian luar $12 a^{3} b^{6}$, radikan sisa $1$. Hasil $12 a^{3} b^{6}$ pada domain asumsi.
63. Pisahkan pangkat genap dan sisa ganjil; bagian luar $9 m^{4} n^{2}$, radikan sisa $1$. Hasil $9 m^{4} n^{2}$ pada domain asumsi.
64. Pisahkan pangkat genap dan sisa ganjil; bagian luar $13 p^{9} q^{5}$, radikan sisa $1$. Hasil $13 p^{9} q^{5}$ pada domain asumsi.
65. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 15 r^{12} s^{18}$, radikan sisa $1$. Hasil $- 15 r^{12} s^{18}$ pada domain asumsi.
66. Pisahkan pangkat genap dan sisa ganjil; bagian luar $6 x^{13} y^{21} z^{7}$, radikan sisa $1$. Hasil $6 x^{13} y^{21} z^{7}$ pada domain asumsi.
67. Pisahkan pangkat genap dan sisa ganjil; bagian luar $11 a^{6} b^{12} c^{18} d^{24}$, radikan sisa $1$. Hasil $11 a^{6} b^{12} c^{18} d^{24}$ pada domain asumsi.
68. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3 m^{4} p^{7}}{5}$, radikan sisa $1$. Hasil $\frac{3 m^{4} p^{7}}{5}$ pada domain asumsi.
69. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{8 h^{2} k^{4}}{5}$, radikan sisa $1$. Hasil $- \frac{8 h^{2} k^{4}}{5}$ pada domain asumsi.
70. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{7 x^{4} y^{6}}{11 a^{3} b^{5}}$, radikan sisa $1$. Hasil $\frac{7 x^{4} y^{6}}{11 a^{3} b^{5}}$ pada domain asumsi.
71. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{12 p^{5} q^{2}}{13 r^{4} s^{3}}$, radikan sisa $1$. Hasil $\frac{12 p^{5} q^{2}}{13 r^{4} s^{3}}$ pada domain asumsi.
72. Pisahkan pangkat genap dan sisa ganjil; bagian luar $r$, radikan sisa $1$. Hasil $r$ pada domain asumsi.
73. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 3 a b c$, radikan sisa $1$. Hasil $- 3 a b c$ pada domain asumsi.
74. Pisahkan pangkat genap dan sisa ganjil; bagian luar $2 b^{2}$, radikan sisa $2$. Hasil $2 b^{2}\sqrt{2}$ pada domain asumsi.
75. Pisahkan pangkat genap dan sisa ganjil; bagian luar $3 a$, radikan sisa $5$. Hasil $3 a\sqrt{5}$ pada domain asumsi.
76. Pisahkan pangkat genap dan sisa ganjil; bagian luar $18 x^{3}$, radikan sisa $2$. Hasil $18 x^{3}\sqrt{2}$ pada domain asumsi.
77. Pisahkan pangkat genap dan sisa ganjil; bagian luar $4 y^{4}$, radikan sisa $3$. Hasil $4 y^{4}\sqrt{3}$ pada domain asumsi.
78. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- a^{3}$, radikan sisa $a$. Hasil $- a^{3}\sqrt{a}$ pada domain asumsi.
79. Pisahkan pangkat genap dan sisa ganjil; bagian luar $4 m^{4}$, radikan sisa $m$. Hasil $4 m^{4}\sqrt{m}$ pada domain asumsi.
80. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 5 x^{6}$, radikan sisa $x$. Hasil $- 5 x^{6}\sqrt{x}$ pada domain asumsi.
81. Pisahkan pangkat genap dan sisa ganjil; bagian luar $y^{9}$, radikan sisa $y$. Hasil $y^{9}\sqrt{y}$ pada domain asumsi.
82. Pisahkan pangkat genap dan sisa ganjil; bagian luar $7 n^{5}$, radikan sisa $n$. Hasil $7 n^{5}\sqrt{n}$ pada domain asumsi.
83. Pisahkan pangkat genap dan sisa ganjil; bagian luar $8 x^{7}$, radikan sisa $x$. Hasil $8 x^{7}\sqrt{x}$ pada domain asumsi.
84. Pisahkan pangkat genap dan sisa ganjil; bagian luar $33 x^{3} y^{6}$, radikan sisa $x y$. Hasil $33 x^{3} y^{6}\sqrt{x y}$ pada domain asumsi.
85. Pisahkan pangkat genap dan sisa ganjil; bagian luar $9 a^{4} b^{2}$, radikan sisa $a b$. Hasil $9 a^{4} b^{2}\sqrt{a b}$ pada domain asumsi.
86. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 2 m^{2} n^{4}$, radikan sisa $5 n$. Hasil $- 2 m^{2} n^{4}\sqrt{5 n}$ pada domain asumsi.
87. Pisahkan pangkat genap dan sisa ganjil; bagian luar $12 a^{4} b^{6}$, radikan sisa $3 b$. Hasil $12 a^{4} b^{6}\sqrt{3 b}$ pada domain asumsi.
88. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 25 x^{3}$, radikan sisa $x$. Hasil $- 25 x^{3}\sqrt{x}$ pada domain asumsi.
89. Pisahkan pangkat genap dan sisa ganjil; bagian luar $6 y^{4}$, radikan sisa $y$. Hasil $6 y^{4}\sqrt{y}$ pada domain asumsi.
90. Pisahkan pangkat genap dan sisa ganjil; bagian luar $3 a^{4}$, radikan sisa $2$. Hasil $3 a^{4}\sqrt{2}$ pada domain asumsi.
91. Pisahkan pangkat genap dan sisa ganjil; bagian luar $5 m^{6}$, radikan sisa $3$. Hasil $5 m^{6}\sqrt{3}$ pada domain asumsi.
92. Pisahkan pangkat genap dan sisa ganjil; bagian luar $15 x^{4}$, radikan sisa $2 x$. Hasil $15 x^{4}\sqrt{2 x}$ pada domain asumsi.
93. Pisahkan pangkat genap dan sisa ganjil; bagian luar $2 y^{7}$, radikan sisa $5 y$. Hasil $2 y^{7}\sqrt{5 y}$ pada domain asumsi.
94. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 7 a^{3} b^{5}$, radikan sisa $2 a b$. Hasil $- 7 a^{3} b^{5}\sqrt{2 a b}$ pada domain asumsi.
95. Pisahkan pangkat genap dan sisa ganjil; bagian luar $20 p^{6} q^{3}$, radikan sisa $3 p q$. Hasil $20 p^{6} q^{3}\sqrt{3 p q}$ pada domain asumsi.
96. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 20 a^{3} b^{7}$, radikan sisa $2 a b$. Hasil $- 20 a^{3} b^{7}\sqrt{2 a b}$ pada domain asumsi.
97. Pisahkan pangkat genap dan sisa ganjil; bagian luar $8 x^{12} y^{2}$, radikan sisa $3 x y$. Hasil $8 x^{12} y^{2}\sqrt{3 x y}$ pada domain asumsi.
98. Pisahkan pangkat genap dan sisa ganjil; bagian luar $6 x^{3} y^{4} z^{6}$, radikan sisa $3$. Hasil $6 x^{3} y^{4} z^{6}\sqrt{3}$ pada domain asumsi.
99. Pisahkan pangkat genap dan sisa ganjil; bagian luar $3 a b^{3}$, radikan sisa $b$. Hasil $3 a b^{3}\sqrt{b}$ pada domain asumsi.
100. Pisahkan pangkat genap dan sisa ganjil; bagian luar $12 x^{2} y^{4}$, radikan sisa $y$. Hasil $12 x^{2} y^{4}\sqrt{y}$ pada domain asumsi.
101. Pisahkan pangkat genap dan sisa ganjil; bagian luar $m^{4} n^{5} p^{7} q^{11}$, radikan sisa $1$. Hasil $m^{4} n^{5} p^{7} q^{11}$ pada domain asumsi.
102. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 12 u v^{4} w^{2}$, radikan sisa $3 u w$. Hasil $- 12 u v^{4} w^{2}\sqrt{3 u w}$ pada domain asumsi.
103. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{2}{7}$, radikan sisa $1$. Hasil $\frac{2}{7}$ pada domain asumsi.
104. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{5}{11}$, radikan sisa $1$. Hasil $\frac{5}{11}$ pada domain asumsi.
105. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{1}{10}$, radikan sisa $70$. Hasil $- \frac{1}{10}\sqrt{70}$ pada domain asumsi.
106. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{1}{13}$, radikan sisa $65$. Hasil $\frac{1}{13}\sqrt{65}$ pada domain asumsi.
107. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3}{14}$, radikan sisa $14$. Hasil $\frac{3}{14}\sqrt{14}$ pada domain asumsi.
108. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{1}{4}$, radikan sisa $14$. Hasil $\frac{1}{4}\sqrt{14}$ pada domain asumsi.
109. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3 a^{2}}{5}$, radikan sisa $10$. Hasil $\frac{3 a^{2}}{5}\sqrt{10}$ pada domain asumsi.
110. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{4 x^{3}}{7}$, radikan sisa $14 x$. Hasil $- \frac{4 x^{3}}{7}\sqrt{14 x}$ pada domain asumsi.
111. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3 m n^{2}}{11}$, radikan sisa $33 n$. Hasil $\frac{3 m n^{2}}{11}\sqrt{33 n}$ pada domain asumsi.
112. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{1}{a}$, radikan sisa $5 a$. Hasil $\frac{1}{a}\sqrt{5 a}$ pada domain asumsi.
113. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{1}{b}$, radikan sisa $11 b$. Hasil $\frac{1}{b}\sqrt{11 b}$ pada domain asumsi.
114. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{1}{x^{3}}$, radikan sisa $10 x$. Hasil $\frac{1}{x^{3}}\sqrt{10 x}$ pada domain asumsi.
115. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{2}{y^{4}}$, radikan sisa $5 y$. Hasil $- \frac{2}{y^{4}}\sqrt{5 y}$ pada domain asumsi.
116. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{8 x^{2} y^{3} z^{5}}{9 a^{3} b^{7}}$, radikan sisa $a b y z$. Hasil $\frac{8 x^{2} y^{3} z^{5}}{9 a^{3} b^{7}}\sqrt{a b y z}$ pada domain asumsi.
117. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3 x^{4} y^{6}}{14 m^{2} n^{3}}$, radikan sisa $35 n x y$. Hasil $\frac{3 x^{4} y^{6}}{14 m^{2} n^{3}}\sqrt{35 n x y}$ pada domain asumsi.
118. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3 x^{2} y^{5}}{a^{2} b^{3}}$, radikan sisa $a b x y$. Hasil $\frac{3 x^{2} y^{5}}{a^{2} b^{3}}\sqrt{a b x y}$ pada domain asumsi.
119. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3 p^{3}}{4 q^{3}}$, radikan sisa $q$. Hasil $\frac{3 p^{3}}{4 q^{3}}\sqrt{q}$ pada domain asumsi.
120. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{b^{3}}{2 a^{2}}$, radikan sisa $15 a b$. Hasil $- \frac{b^{3}}{2 a^{2}}\sqrt{15 a b}$ pada domain asumsi.
121. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{n^{4}}{3}$, radikan sisa $n$. Hasil $\frac{n^{4}}{3}\sqrt{n}$ pada domain asumsi.
122. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{7 v^{2}}{25 w^{5}}$, radikan sisa $10 v w$. Hasil $\frac{7 v^{2}}{25 w^{5}}\sqrt{10 v w}$ pada domain asumsi.
123. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3 a}{25 b^{6}}$, radikan sisa $15 a b$. Hasil $\frac{3 a}{25 b^{6}}\sqrt{15 a b}$ pada domain asumsi.
124. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{11 h^{5} k^{7}}{14 p^{5}}$, radikan sisa $p$. Hasil $\frac{11 h^{5} k^{7}}{14 p^{5}}\sqrt{p}$ pada domain asumsi.
125. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{m}{n}$, radikan sisa $m$. Hasil $- \frac{m}{n}\sqrt{m}$ pada domain asumsi.
126. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{1}{3}$, radikan sisa $6$. Hasil $\frac{1}{3}\sqrt{6}$ pada domain asumsi.
127. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{1}{6}$, radikan sisa $30$. Hasil $\frac{1}{6}\sqrt{30}$ pada domain asumsi.
128. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{7}{8}$, radikan sisa $2$. Hasil $\frac{7}{8}\sqrt{2}$ pada domain asumsi.
129. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{3 r^{4}}{55 s^{2}}$, radikan sisa $110 r s$. Hasil $\frac{3 r^{4}}{55 s^{2}}\sqrt{110 r s}$ pada domain asumsi.
130. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{9}{7}$, radikan sisa $35$. Hasil $\frac{9}{7}\sqrt{35}$ pada domain asumsi.
131. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{8}{3}$, radikan sisa $21$. Hasil $- \frac{8}{3}\sqrt{21}$ pada domain asumsi.
132. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{21}{11}$, radikan sisa $22$. Hasil $\frac{21}{11}\sqrt{22}$ pada domain asumsi.
133. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{5}{2}$, radikan sisa $6$. Hasil $\frac{5}{2}\sqrt{6}$ pada domain asumsi.
134. $|x-6|$. Bila $x\ge6$ hasil $x-6$, bila $x<6$ hasil $6-x$. Akar utama tidak negatif.
135. $-15u^4|v-4|$; pangkat $u^4$ sudah nonnegatif. Tanda minus berada di luar akar.
136. $-13|a|^5(b-7)^2$. $a^5$ dapat negatif, (b−7)² tidak.
137. $|2p-5|^3|3q+1|$. Setiap kelompok diakui sebagai satu basis, lalu nilai mutlak menjamin nonnegativitas.
138. Tidak boleh memisah akar jumlah. Bentuk asal tetap sah; tidak ada faktor kuadrat monomial yang langsung terlihat. Pada r=3, akar $17$, tetapi pada r=0 akar $\sqrt{733}$, bukan $27+2=29$. Tidak mengklaim tak mungkin disederhanakan melalui metode lain.
139. $9|a||b|^3|c-8|$; dua minus luar saling meniadakan, ketiga faktor akar menjaga nilai nonnegatif.
140. $\frac{11|p|^3|q-3|}{13x^2|y|^5}$, dengan $x\ne0,y\ne0$. Penyebut akar positif pada domain tersebut.
141. Faktorkan menjadi $(a-6)^2$; akar utamanya $|a-6|$. Bahkan asumsi a≥0 tidak memaksa a−6 nonnegatif.
142. $a^2+4a+4=(a+2)^2$. Jadi akar $((a+2)^2)^6$ adalah $(a+2)^6$ yang sudah nonnegatif.
143. $4m^3(n-5)^4\sqrt{2m(n-5)}$; faktor genap dikeluarkan dan radikan sisa tidak negatif pada domain.
144. Bila x=0, hasil 0 untuk semua y. Bila x≠0, syarat y≥0 dan nilai $|x|\sqrt y$. Bentuk hasil yang kedua tidak terdefinisi saat x=0,y<0 padahal bentuk asal sah di sana; tulis kasus terpisah.
145. Tidak. Domain asal $xy\ge0$; x,y sama-sama negatif juga sah. Gunakan $\sqrt{(xy)^3}=|xy|\sqrt{xy}$ pada domain tersebut; memisah akar x dan y masing-masing menghilangkan kasus negatif bersama.
146. $(-\infty,-2)\cup[3,\infty)$; uji tanda pembilang/penyebut. −2 dikeluarkan, 3 termasuk. Pada cabang x<−2, keduanya negatif, sehingga aturan hasil bagi akar tidak bisa dipakai pada pembilang/penyebut secara terpisah tanpa menulis tanda ulang.
147. Tidak: kiri 5, kanan 7. $\sqrt{36-16}=2\sqrt5$ sedangkan $6-4=2$. Aturan produk tidak mendistribusikan akar ke jumlah atau selisih.
148. Faktor $(x-3)(x+3)$ dan $(3x-1)(3x+1)$. Balik pembagi: hasil $(x+3)/(3x-1)$. Domain asal $x\ne -1/3,1/3,3$ karena penyebut asal dan pembagi nol dilarang.
149. Penyebut bersama $(x-2)(x+2)$; pembilang $(x-2)+3(x+2)+4=4x+8$. Hasil $4/(x-2)$ untuk $x\ne\pm2$.
150. Domain $x\ne4,-2$. Kalikan penyebut bersama: $x+2=8-(x-4)=12-x$, maka $x=5$. Uji dalam persamaan asal: 1=8/7−1/7=1.
151. $3x^4-2x^2+1$ pada domain hasil bagi $x\ne0$. Identitas produk formal berlaku semua x.
152. $x^2-x+4$ adalah hasil bagi, sisa 2, sebab $(x-3)(x^2-x+4)+2=x^3-4x^2+7x-10$. Jadi hasil bagi rasional $x^2-x+4+2/(x-3)$, $x\ne3$.
153. $4a+12\le6a-3$, $15\le2a$, jadi $a\ge15/2$.
154. $3x\le3$, $x\le1$. Garis bilangan: titik tertutup 1, sinar ke kiri, interval $(-\infty,1]$.
155. Positif berarti tinggi meningkat, negatif berarti tinggi menurun; nol horizontal. Garis vertikal tidak mempunyai kemiringan real terhingga dengan definisi Δy/Δx karena Δx=0.
156. Kalikan pembilang dan penyebut dengan x: $(7x+2)/(7x-2)$, dengan $x\ne0$ dan $x\ne2/7$.
157. $14a^3b^7c^{10}$. Untuk real bebas, gunakan $14|a|^3|b|^7 c^{10}$.
158. $|x|^n$ dan $x^{2n}$; keduanya nol di x=0 jika n≥1. Domain x≠0 pada n=0 menghindari konvensi $0^0$ yang belum diberlakukan.

## 13. Evaluasi penguasaan (25 soal)

Kerjakan tanpa kunci. Soal 1–7 akar bilangan/tanda/aproksimasi; 8–10 domain; 11–17 pemisahan pangkat dan rasionalisasi; 18–25 nilai mutlak, batas sifat produk, domain rasional, pembagian dan pecahan kompleks. Target 21/25, wajib benar nomor 5, 18, 20, 22, 25 karena akar negatif, tanda utama, syarat sifat produk, domain dan pelestarian domain nol. Bila gagal, kembali ke §3–§9, buat variasi soal sendiri dan periksa.

1. Sebutkan semua akar kuadrat real dari $400$.
2. Sebutkan semua akar kuadrat real dari $\frac{81}{196}$.
3. Sebutkan semua akar kuadrat real dari $0.49$.
4. Sebutkan semua akar kuadrat real dari $0.2$.
5. Evaluasi $-\sqrt{-81}$.
6. Evaluasi $-(-\sqrt{144})$.
7. Temukan dua akar kuadrat real $74$ hingga 2 desimal dan apit akar utama dengan dua integer berurutan.
8. Tentukan domain real bagi $\sqrt{5 x - 13}$.
9. Tentukan domain real bagi $\sqrt{12 - 7 y}$.
10. Tentukan domain real bagi $\sqrt{- 3 m - 5}$.
11. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{121 x^{8} y^{26}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
12. Sederhanakan dan rasionalkan penyebut jika perlu: $-\sqrt{\frac{81 p^{10}}{196 q^{8}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
13. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{98 a^{7} b^{9}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
14. Sederhanakan dan rasionalkan penyebut jika perlu: $-3\sqrt{48 x^{5} y^{11}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
15. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{\frac{15 m^{7}}{7 n^{3}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
16. Sederhanakan dan rasionalkan penyebut jika perlu: $-2\sqrt{\frac{16 q^{3}}{27 p^{5}}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
17. Sederhanakan dan rasionalkan penyebut jika perlu: $\sqrt{u^{2} v^{4}}$. Asumsikan peubah dalam penyebut positif, peubah lain nonnegatif.
18. Sederhanakan $\sqrt{(5x-2)^2}$ untuk semua real.
19. Sederhanakan $-\sqrt{64a^6(b-3)^2}$ untuk real bebas.
20. Bolehkah pemisahan $\sqrt{(-5)(-20)}=\sqrt{-5}\sqrt{-20}$ digunakan dalam real?
21. Sederhanakan $\sqrt{\frac{49x^4(y-2)^2}{81a^6}}$ untuk real bebas.
22. Tentukan domain $\sqrt{(x+5)/(x-2)}$.
23. Review: bagi $x^3+2x^2-5x+7$ dengan $x+2$.
24. Review: sederhanakan $\frac{3+1/x}{3-1/x}$ dan pertahankan domain.
25. Buktikan $\sqrt{x^2y}=|x|\sqrt y$ tidak mempertahankan seluruh domain asal bila y negatif dan x=0.

## 14. Pembahasan evaluasi (buka setelah selesai)

1. $20$ dan $-20$. Keduanya kuadratnya tepat $400$.
2. $\frac{9}{14}$ dan $-\frac{9}{14}$. Keduanya kuadratnya tepat $\frac{81}{196}$.
3. $\frac{7}{10}$ dan $-\frac{7}{10}$. Keduanya kuadratnya tepat $0.49$.
4. $\frac{\sqrt{5}}{5}$ dan $-\frac{\sqrt{5}}{5}$. Keduanya kuadratnya tepat $0.2$.
5. Tidak bernilai real karena radikannya negatif.
6. $12$, kedua tanda luar saling meniadakan.
7. Akar utama terletak di antara 8 dan 9. Nilai hampiran $8.60$ dan $-8.60$; pembulatan terpisah dari bentuk eksak.
8. $5 x - 13\ge0$ memberi $x \ge \frac{13}{5}$. Batas termasuk sebab akar nol terdefinisi; tanda tidak berubah.
9. $12 - 7 y\ge0$ memberi $y \le \frac{12}{7}$. Batas termasuk sebab akar nol terdefinisi; tanda berbalik karena pembagi negatif.
10. $- 3 m - 5\ge0$ memberi $m \le - \frac{5}{3}$. Batas termasuk sebab akar nol terdefinisi; tanda berbalik karena pembagi negatif.
11. Pisahkan pangkat genap dan sisa ganjil; bagian luar $11 x^{4} y^{13}$, radikan sisa $1$. Hasil $11 x^{4} y^{13}$ pada domain asumsi.
12. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{9 p^{5}}{14 q^{4}}$, radikan sisa $1$. Hasil $- \frac{9 p^{5}}{14 q^{4}}$ pada domain asumsi.
13. Pisahkan pangkat genap dan sisa ganjil; bagian luar $7 a^{3} b^{4}$, radikan sisa $2 a b$. Hasil $7 a^{3} b^{4}\sqrt{2 a b}$ pada domain asumsi.
14. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- 12 x^{2} y^{5}$, radikan sisa $3 x y$. Hasil $- 12 x^{2} y^{5}\sqrt{3 x y}$ pada domain asumsi.
15. Pisahkan pangkat genap dan sisa ganjil; bagian luar $\frac{m^{3}}{7 n^{2}}$, radikan sisa $105 m n$. Hasil $\frac{m^{3}}{7 n^{2}}\sqrt{105 m n}$ pada domain asumsi.
16. Pisahkan pangkat genap dan sisa ganjil; bagian luar $- \frac{8 q}{9 p^{3}}$, radikan sisa $3 p q$. Hasil $- \frac{8 q}{9 p^{3}}\sqrt{3 p q}$ pada domain asumsi.
17. Pisahkan pangkat genap dan sisa ganjil; bagian luar $u v^{2}$, radikan sisa $1$. Hasil $u v^{2}$ pada domain asumsi.
18. $|5x-2|$. Jika x≥2/5 hasil 5x−2, jika kurang ambil 2−5x.
19. $-8|a|^3|b-3|$.
20. Tidak; kiri 10, kanan tidak bernilai real. Syarat kedua faktor nonnegatif penting.
21. $\frac{7x^2|y-2|}{9|a|^3}$ dengan $a\ne0$.
22. $(-\infty,-5]\cup(2,\infty)$; 2 dikeluarkan dan −5 termasuk. Uji tanda pada ketiga interval.
23. Hasil bagi $x^2-5$, sisa 17. Identitas $(x+2)(x^2-5)+17=x^3+2x^2-5x+7$. Bentuk rasional pada $x\ne-2$.
24. $(3x+1)/(3x-1)$, dengan $x\ne0,1/3$.
25. Contoh x=0,y=−7: radikan asal $0^2(-7)=0$ sehingga akar 0. Sisi terpisah memuat $\sqrt{-7}$ yang tidak bernilai real. Tulis kasus x=0 sendiri, dan x≠0,y≥0.

## 15. Ringkasan dan arah berikutnya

- Untuk a>0, persamaan $x^2=a$ mempunyai dua akar real; simbol $\sqrt a$ memilih satu nilai nonnegatif. Nol mempunyai satu akar; a<0 tidak mempunyai akar real.
- $\sqrt{x^2}=|x|$, termasuk untuk kelompok dan bentuk polinomial kuadrat sempurna. Akar utama bukan negasi atau dua nilai sekaligus.
- Akar radikan real membutuhkan radikan tak negatif; akar penyebut membutuhkan radikan positif. Sifat produk dan hasil bagi mempunyai syarat domain dan tidak berlaku pada jumlah/selisih.
- Pecah faktor prima dan eksponen genap/ganjil, keluarkan basis yang nonnegatif; dalam domain bebas, gunakan nilai mutlak dan cabang nol bila perlu. Rasionalisasi satu radikal di penyebut berasal dari perkalian dengan 1.
- Bentuk sederhana bukan satu-satunya cara menuliskan bilangan; pembuktian menggunakan nonnegativitas, kuadrat, dan domain. Aproksimasi berbeda dari identitas eksak.
- Review ekspresi rasional, pembagian, persamaan, pertidaksamaan, grafik dan kemiringan disediakan sebagai latihan jembatan pendidikan, bukan menutup seksi sumber lain yang belum lengkap.

**Jejak audit.** R2 §9.2.1–9.2.7: definisi dua akar, utama/sekunder, nol, notasi radikal/radikan, bilangan integer/pecahan/desimal dan aproksimasi/pengapit; §9.2.8–9.2.13: domain real, batas linear positif/negatif, monomial genap, banyak peubah, pecahan/desimal, kelompok/indeks simbolik; §9.2.14–9.2.15: seluruh keluarga latihan termasuk minus di dalam/luar, kelompok dan bentuk jumlah yang tidak bisa dipaksa, rasio akar kuadrat dan semua lima review. R2 §9.3.1–9.3.7: kuadrat sempurna rasional, sifat produk/hasil bagi dengan syarat, noncontoh jumlah/selisih, faktor genap/ganjil dan koefisien luar, kelompok/pangkat tinggi; §9.3.8–9.3.12: kriteria bentuk sederhana, akar pecahan, rasionalisasi denominator satu radikal, rasio akar, denominator peubah dan pangkat, kuadrat polinomial/kelompok, seluruh lima review.

Kunci 9.8–9.9 diperbaiki melalui uji kuadrat; 9.23/9.26 dan bentuk sejenis menggunakan nilai mutlak kecuali syarat tanda membenarkan. Bukti keunikan, kuadrat sempurna rasional, domain umum/cabang nol, dan review eksplisit merupakan perluasan. 158 latihan, 25 evaluasi, 183 pembahasan; 124 cek eksak simbolik, 249 substitusi, 11 pemeriksaan pembulatan melalui batas kuadrat dan aproksimasi independen, 15 pemeriksaan batas domain linear, 35 cek formula manual dan lima cek eksak persamaan/domain/apitan tambahan. Soal konseptual diperiksa terpisah.

Berikutnya Bab 3.3 B membaca R2 §§9.4–9.5 (hlm. 677 dst.) untuk perkalian dan pembagian radikal termasuk rasionalisasi konjugat; lalu §9.6 (jumlah/selisih, bentuk a+b√d), §9.7 persamaan akar dan E9. R1 3 §2 tetap terbuka menunggu semua rasionalisasi numerik dan simbolik, invers/produk bentuk a+b√d, serta latihan persamaan akar.
