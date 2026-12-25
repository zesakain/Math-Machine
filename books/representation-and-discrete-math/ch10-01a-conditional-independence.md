# Bab 10.1 A — Peluang bersyarat dan inferensi

## RDI10.01 — Peluang bersyarat dan informasi pengamatan

Pada Bab 9, kita mendefinisikan bobot untuk seluruh hasil yang mungkin. Sekarang bayangkan kita menerima informasi baru. Informasi itu menyisakan sebagian hasil saja.

Misalkan $\Omega=\{a,b,c,d\}$ dengan bobot berturut-turut $0.1,0.2,0.3,0.4$. Kita mengetahui kejadian $B=\{a,b,c\}$ terjadi. Apa peluang hasil termasuk $A=\{b,d\}$?

Setelah informasi baru diterima, hasil $d$ tidak lagi mungkin. Di dalam $B$, bobot hasil yang juga berada di $A$ adalah $0.2$. Total bobot yang tersisa $0.6$. Kita menormalisasi ulang:

```math
P(A\mid B)=\frac{P(A\cap B)}{P(B)}=\frac13.
```

Istilah **bersyarat** menyatakan bahwa kita hanya mempertimbangkan hasil yang memenuhi suatu kondisi. Garis vertikal dibaca "dengan syarat". Secara formal, definisi ini berlaku untuk $P(B)\gt 0$.

Jika $P(B)=0$, pembagian tersebut tidak didefinisikan. Bab ini tidak mencoba mendefinisikan peluang bersyarat umum terhadap kejadian nol; ada teori lanjutan yang membutuhkan struktur tambahan.

Untuk $B$ tetap dengan bobot positif, fungsi $Q(A)=P(A\mid B)$ sendiri merupakan ukuran peluang pada ruang sampel (terpusat di B). Kita memperoleh $Q(\Omega)=1$, bobot nonnegatif dan aditivitas untuk kejadian saling lepas. Sebab irisan dari setiap kejadian dengan B mempertahankan sifat saling lepas itu.

Akibatnya:

```math
P(A^c\mid B)=1-P(A\mid B).
```

```math
P(A\cup C\mid B)=P(A\mid B)+P(C\mid B)-P(A\cap C\mid B).
```

Syarat B tidak berubah di setiap ruas persamaan. Sebaliknya, mengganti syarat dengan gabungan dua kejadian tidak memberikan rumus aditif sederhana.

Contoh: empat hasil seragam, $A=\{1\}$, $B=\{1,2\}$ dan $C=\{1,3\}$. Peluang $P(A\mid B\cup C)$ adalah $1/3$. Jika seseorang menjumlahkan $P(A\mid B)+P(A\mid C)-P(A\mid B\cap C)$, hasilnya nol. Ini bukan hukum probabilitas.

## RDI10.02 — Aturan rantai dan pohon bersyarat

Dari definisi, pindahkan faktor $P(B)$ ke ruas kiri.

```math
P(A\cap B)=P(B)P(A\mid B).
```

Jika kita juga mempunyai $P(A)\gt 0$, hasil ini dapat ditulis $P(A)P(B\mid A)$. Kedua urutan menghasilkan massa irisan yang sama.

Untuk tiga kejadian dengan $P(A)\gt 0$ dan $P(A\cap B)\gt 0$:

```math
P(A\cap B\cap C)=P(A)P(B\mid A)P(C\mid A\cap B).
```

Rantai ini mengikuti aturan dua kejadian berulang kali, bukan asumsi independensi. Jika suatu prefiks peluang nol, jalurnya sudah bermassa nol; tidak perlu membagi nol untuk meneruskan jalur.

Contoh: sebuah sistem memilih mode X dengan peluang 0.4. Dengan syarat X, peluang panggilan pertama berhasil adalah 0.8. Dengan syarat X dan sukses pertama, peluang sukses kedua adalah 0.5. Massa jalur lengkap tersebut:

```math
0.4\cdot0.8\cdot0.5=0.16.
```

Kita tidak dapat mengganti faktor terakhir dengan peluang sukses kedua tanpa syarat, karena keberhasilan sebelumnya dapat membawa informasi mengenai kondisi sistem.

Pohon memisahkan kasus yang saling lepas. Misalkan dua sensor dipanggil berurutan. Sensor pertama memberi hasil A atau B dengan peluang $1/3$ dan $2/3$. Sensor kedua cocok dengan pertama dengan peluang $3/4$ jika pertama A, dan peluang $1/2$ jika pertama B.

Bobot daun AA, AB, BA, BB masing-masing adalah $1/4,1/12,1/3,1/3$. Peluang kedua sensor cocok adalah $1/4+1/3=7/12$.

Perhatikan bagaimana jumlah massa keempat daun adalah 1. Ini adalah pemeriksaan sederhana terhadap pohon yang lengkap.

## RDI10.03 — Sampling tanpa pengembalian dan campuran

Kata *sampling* berarti pengambilan sampel. Kita memilih objek dari populasi untuk memperoleh sebagian informasi.

### Pengambilan tanpa pengembalian

Ada delapan kartu unik; tiga bertanda T dan lima bertanda F. Kita mengambil tiga kartu secara seragam tanpa mengembalikan kartu yang sudah diambil.

Peluang tiga tanda T dalam urutan tertentu adalah

```math
\frac38\frac27\frac16=\frac1{56}.
```

Setelah satu T diambil, hanya dua T tersisa. Peluang bersyarat tahap berikutnya berubah.

Jika urutan tidak diperhatikan, peluang subset tertentu berukuran tiga adalah $1/\binom83$. Alasannya: setiap subset memiliki $3!$ permutasi, masing-masing dengan peluang $1/(8\cdot7\cdot6)$.

Secara umum, dari $n$ objek, $m$ bertanda T, dan $k$ diambil tanpa pengembalian:

```math
P(J=j)=\frac{\binom mj\binom{n-m}{k-j}}{\binom nk}.
```

Pembilang memilih $j$ T dan $k-j$ F; penyebut memilih seluruh subset ukuran $k$. Rentang $j$ memenuhi $0\leq j\leq m$ dan $0\leq k-j\leq n-m$. Distribusi ini dikenal sebagai hipergeometrik, nama historis yang mengacu pada keluarga fungsi terkait. Definisi peluang tidak bergantung pada asal nama itu.

Jangan menyatakan bahwa elemen *terkecil* pada subset seragam memiliki distribusi seragam pada populasi. Dari $\{1,2,3\}$, tiga subset ukuran dua adalah $\{1,2\},\{1,3\},\{2,3\}$. Dua memiliki minimum 1. Jadi peluang minimum 1 adalah $2/3$, bukan $1/3$. Pemilihan posisi pertama pada urutan acak berbeda dari pemilihan minimum sesudah pengurutan.

### Campuran

Misalkan suatu sistem memilih konfigurasi $C_i$ sebelum menjalankan tes. Konfigurasi-konfigurasi itu membagi $\Omega$ menjadi kejadian saling lepas.

```math
P(A)=\sum_iP(C_i)P(A\mid C_i).
```

Jika $P(C_i)=0$, kontribusinya nol tanpa mengambil peluang bersyarat yang tidak terdefinisi.

Ini **hukum peluang total**. Buktinya adalah membagi A menjadi irisan $A\cap C_i$ yang saling lepas, lalu menerapkan aturan rantai.

Contoh: konfigurasi X dipilih dengan peluang $0.2$ dan menghasilkan tanda 1 dengan peluang $0.9$. Konfigurasi Y dipilih dengan peluang $0.8$ dan menghasilkan tanda 1 dengan peluang $0.1$. Peluang keluaran 1 adalah $0.18+0.08=0.26$.

## RDI10.04 — Bayes, base rate dan invers likelihood

Aturan Bayes dinamai dari Thomas Bayes, matematikawan abad ke-18. Jika $A$ adalah hipotesis dan $B$ observasi, aturan ini menukar arah kondisi melalui massa irisan.

```math
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}.
```

Definisi memerlukan $P(B)\gt 0$ dan $P(A)\gt 0$ untuk ruas dengan $P(B\mid A)$. Bila $P(A)=0$, pembilang irisan bernilai nol; jangan menggunakan likelihood yang tidak terdefinisi.

**Prior** adalah bobot awal hipotesis, **likelihood** adalah peluang observasi jika hipotesis tertentu benar, dan **posterior** adalah bobot hipotesis setelah observasi. *Prior* dan *posterior* berasal dari kata Latin yang menunjukkan lebih dahulu dan lebih kemudian. *Likelihood* merujuk pada kelayakan suatu hasil di bawah model, bukan otomatis peluang hipotesis.

Untuk partisi hipotesis $H_i$, rumus menjadi

```math
P(H_i\mid B)=
\frac{P(B\mid H_i)P(H_i)}
{\sum_jP(B\mid H_j)P(H_j)}.
```

**Base rate** (tingkat dasar) adalah frekuensi atau peluang awal kelas yang relevan sebelum melihat observasi. Mengabaikannya dapat menghasilkan inferensi yang sangat keliru.

Contoh orisinal: sebuah koleksi berisi 1000 komponen. Peluang cacat dianggap 0.01; alat inspeksi mendeteksi komponen cacat dengan peluang 0.9 dan memberi alarm palsu pada komponen baik dengan peluang 0.05.

```math
P(+)=0.01(0.9)+0.99(0.05)=0.0585.
```

```math
P(D\mid +)=\frac{0.009}{0.0585}=\frac2{13}.
```

Walaupun sensitivitas 0.9, hanya sekitar 15.4 persen komponen dengan alarm dalam model ini berasal dari kelas cacat.

Tidak terjadi paradoks. Ada banyak komponen baik, sehingga kontribusi alarm palsu dari kelas itu besar. Angka tersebut hanya model latihan, bukan hasil uji alat tertentu.

Bayes tidak membuktikan kausalitas. Jika peluang alarm berubah setelah mengetahui konfigurasi, belum tentu konfigurasi *menyebabkan* alarm. Model dapat menyertakan variabel tersembunyi yang memengaruhi keduanya.

## RDI10.05 — Paradoks Simpson dan interpretasi peluang

Paradoks Simpson adalah pembalikan perbandingan statistik ketika penggabungan kelompok mengubah bobot campuran. Namanya terkait kajian Edward H. Simpson mengenai interpretasi tabel kontingensi.

Dua metode X dan Y diuji pada kasus mudah dan sulit:

- X mudah: 9 sukses dari 10.
- Y mudah: 80 sukses dari 100.
- X sulit: 20 sukses dari 100.
- Y sulit: 1 sukses dari 10.

Di kasus mudah, X memiliki tingkat sukses 0.9 dan Y 0.8. Di kasus sulit, X 0.2 dan Y 0.1. Namun gabungan X adalah $29/110$, sedangkan gabungan Y $81/110$.

```math
\frac{29}{110}\lt\frac{81}{110}.
```

Bobot campuran berbeda. X kebanyakan mengerjakan kasus sulit; Y kebanyakan mengerjakan kasus mudah. Jika keduanya diberi distribusi kasus yang sama, misalnya mudah dan sulit masing-masing 1/2, peluang sukses model X adalah 0.55 dan Y 0.45.

Perbandingan setelah menyamakan bobot merupakan perubahan definisi populasi target, bukan perbaikan aritmetika. Pemilihan kelompok mana yang harus dikondisikan memerlukan pengetahuan desain percobaan, bukan sekadar tabel.

Ada dua cara memahami probabilitas yang sering dibedakan. Dalam interpretasi frekuentis, peluang dikaitkan dengan keteraturan frekuensi pada pengulangan ideal. Dalam interpretasi Bayesian, peluang dapat menyatakan derajat keyakinan model atas hipotesis yang belum diketahui.

Keduanya menggunakan aturan peluang yang sama apabila model matematikanya cocok. Aksioma tidak sendiri menentukan apakah peluang hipotesis fisik dibenarkan. Data, prosedur seleksi, hipotesis dan model pengamatan tetap harus dinyatakan.

## RDI10.06 — Independensi pasangan dan peristiwa

Dalam bahasa sehari-hari, independen berarti tidak bergantung. Istilah ini berasal dari Latin *in-* yang menyatakan negasi dan *dependere* yang berarti bergantung. Pada peluang, kita membutuhkan definisi berupa persamaan.

Dua kejadian A dan B independen jika

```math
P(A\cap B)=P(A)P(B).
```

Bila $P(B)\gt 0$, ini ekuivalen dengan $P(A\mid B)=P(A)$. Mengetahui B tidak mengubah bobot A. Bentuk hasil kali tetap sah ketika ada peluang nol.

Contoh dua bit independen dan adil, A adalah bit pertama 1 dan B adalah bit kedua 1. Massa irisan adalah $1/4$; kedua marginal $1/2$. Persamaan independensi terpenuhi.

Bandingkan keluaran dua bit yang selalu sama. $P(A)$ dan $P(B)$ tetap masing-masing $1/2$, tetapi massa irisan $1/2$, bukan $1/4$. Marginal saja tidak menentukan independensi.

Kejadian saling lepas memiliki irisan kosong. Jika kedua bobot positif, hasil kali positif, sedangkan massa irisan nol. Jadi saling lepas justru memastikan tidak independen pada kasus ini.

Jika A dan B independen, A dan komplemen B juga independen. Buktikan melalui pengurangan:

```math
\begin{aligned}
P(A\cap B^c)&=P(A)-P(A\cap B)\\
&=P(A)(1-P(B))\\
&=P(A)P(B^c).
\end{aligned}
```

Dengan penggantian serupa, komplemen A independen terhadap B maupun komplemen B.

Independensi merupakan sifat distribusi bersama. Dua objek fisik yang terpisah tidak otomatis independen; keduanya mungkin menerima input, catu daya atau gangguan lingkungan yang sama. Sebaliknya, kita dapat merancang model independen melalui pemilihan hasil terpisah.

## RDI10.07 — Independensi k-arah dan batas asumsi

Untuk kejadian $A_1,\ldots,A_n$, independensi **bersama** memerlukan bagi setiap himpunan indeks tak kosong $I$:

```math
P\left(\bigcap_{i\in I} A_i\right)=\prod_{i\in I}P(A_i).
```

Jika syarat hanya untuk subset dengan ukuran sampai $k$, disebut independensi $k$-arah. Independensi pasangan adalah kasus $k=2$. Independensi bersama menyiratkan independensi pasangan, tetapi kebalikannya gagal.

Contoh: ambil dua bit independen adil X dan Y. Definisikan $Z=X\oplus Y$ dengan $\oplus$ operasi XOR. Tabel hasil lengkap:

- $(0,0,0)$ bermassa $1/4$.
- $(0,1,1)$ bermassa $1/4$.
- $(1,0,1)$ bermassa $1/4$.
- $(1,1,0)$ bermassa $1/4$.

Masing-masing bit marginal adil. Untuk pasangan X,Y, setiap pola 00,01,10,11 muncul tepat sekali. Hal yang sama untuk X,Z dan Y,Z. Maka pasangan-pasangan independen.

Namun peluang ketiganya sama dengan 1 adalah nol, bukan

```math
(1/2)^3=1/8.
```

Contoh ini juga menunjukkan bahwa mengalikan peluang tiga peristiwa kecil tanpa memeriksa independensi bersama dapat memberikan hasil salah.

Jika peristiwa $A_1,\ldots,A_n$ independen bersama, komplemennya juga dapat dikombinasikan secara independen. Pilih subset dengan beberapa A dan beberapa komplemennya. Untuk mengganti satu kejadian dengan komplemen, kurangi massa irisan yang sudah memuat A dari massa irisan dengan A tidak disyaratkan. Kedua suku memenuhi hasil kali, sehingga faktor $1-P(A)$ muncul. Ulangi untuk seluruh komplemen yang diperlukan.

Bahkan jika beberapa sinyal tampak independen secara berpasangan dalam sampel data, hasil pengukuran itu belum membuktikan independensi bersama. Ia juga belum membuktikan bahwa model akan berlaku pada input yang berbeda.

## Latihan berjenjang

### Tingkat A — Definisi dan aturan rantai

**1.** $P(A\cap B)=0.12,P(B)=0.3$. Hitung $P(A\mid B)$.

**2.** $P(A\mid B)=0.8,P(B)=0.25$. Cari $P(A\cap B)$.

**3.** Jika $B\subseteq A$ dan $P(B)\gt 0$, cari $P(A\mid B)$.

**4.** Jika A dan B saling lepas, $P(B)\gt 0$, cari $P(A\mid B)$.

**5.** Mengapa definisi rasio tidak berlaku bila $P(B)=0$?

**6.** Jika $P(A\mid B)=0.35$, cari $P(A^c\mid B)$.

**7.** Jika dalam kondisi B, peluang A dan C masing-masing 0.5 dan 0.6 dengan irisan 0.2, cari peluang gabungan.

**8.** Enam hasil seragam, $A=\{2,4,6\}$, $B=\{1,2,3,4\}$. Hitung $P(A\mid B)$ dan $P(B\mid A)$.

**9.** Dalam contoh berantai, $P(A)=0.3,P(B\mid A)=0.4,P(C\mid A\cap B)=0.5$. Cari massa irisan ketiganya.

**10.** Tulis jalur massa tiga kejadian dalam urutan C,A,B.

**11.** Apakah kejadian setelah prefiks bermassa nol harus memiliki peluang bersyarat yang terdefinisi?

**12.** Cabang X dengan peluang 0.2 memiliki daun sukses 0.9; Y dengan peluang 0.8 memiliki daun sukses 0.3. Hitung massa daun kegagalan masing-masing.

**13.** Dalam 12, cari total peluang sukses.

**14.** Dalam 12, cari bobot relatif X di antara seluruh sukses.

**15.** Dua bacaan biner, bacaan pertama 1 dengan peluang 0.6. Bacaan kedua akan mengulang nilai pertama dengan peluang 0.8 di kedua kasus. Tulis empat bobot pasangan.

### Tingkat B — Pengambilan sampel dan campuran

**16.** Dari 9 objek unik (4 merah, 5 biru), ambil dua tanpa pengembalian. Cari peluang dua merah.

**17.** Pada 16, peluang tepat satu merah?

**18.** Dari 10 komponen dengan 3 bertanda T, ambil 4 tanpa pengembalian. Hitung peluang tepat dua T.

**19.** Pada 18, cari peluang tidak ada T.

**20.** Apakah j=4 dapat terjadi pada 18?

**21.** Dari 5 objek unik diambil 3. Bandingkan banyak urutan dan subset.

**22.** Buktikan bahwa peluang subset tertentu berukuran k dari n objek sama dengan $1/\binom nk$.

**23.** Pilih subset ukuran dua dari $\{1,2,3,4\}$ secara seragam. Cari peluang minimum 2.

**24.** Pada 23, cari peluang minimum 4.

**25.** Pada 23, cari peluang elemen 4 termasuk subset.

**26.** Tiga konfigurasi berbobot $0.2,0.3,0.5$ dengan peluang keluaran 1 berturut-turut $0.1,0.4,0.6$. Cari total peluang keluaran 1.

**27.** Dua cabang bobot $w,1-w$ memiliki tingkat sukses 0.8 dan 0.2. Bila campuran sukses 0.5, cari w.

**28.** Jika seluruh komponen campuran memiliki peluang sukses yang sama, apa akibatnya pada peluang campuran?

**29.** Jika salah satu konfigurasi bermassa nol, bagaimana memasukkannya dalam hukum peluang total?

**30.** Jelaskan perbedaan peluang elemen 4 dipilih dan peluang elemen pertama dalam urutan acak adalah 4 pada 23.

### Tingkat C — Bayes dan interpretasi

**31.** Prior cacat 0.05, alarm pada cacat 0.8, alarm pada baik 0.1. Cari posterior cacat setelah alarm.

**32.** Pada 31, cari probabilitas cacat setelah tidak ada alarm.

**33.** Dua hipotesis prior sama. Likelihood observasi masing-masing 0.3 dan 0.9. Cari posterior hipotesis pertama.

**34.** Prior hipotesis $H_1,H_2,H_3$ adalah $0.1,0.2,0.7$, likelihood observasi masing-masing $0.8,0.5,0.4$. Cari posterior $H_2$.

**35.** Pada 34, cari posterior $H_1$ dan $H_3$.

**36.** Hipotesis awal bermassa nol. Observasi bermassa positif. Apa posterior hipotesis?

**37.** Mengapa likelihood 0.99 untuk H tidak membuktikan posterior H juga 0.99?

**38.** X mudah 18/20 dan sulit 10/50, Y mudah 12/15 dan sulit 1/10. Bandingkan per kelompok.

**39.** Pada 38, bandingkan nilai gabungan.

**40.** Pada 38, gunakan bobot mudah/sulit 1/2 masing-masing. Bandingkan hasil distandardisasi.

**41.** Apakah pembalikan Simpson sendiri membuktikan metode unggul secara kausal?

### Tingkat D — Independensi

**42.** $P(A)=0.4,P(B)=0.5,P(A\cap B)=0.2$. Independen?

**43.** Pada 42, cari peluang A tetapi bukan B.

**44.** $P(A)=0.3,P(B)=0.7,P(A\cap B)=0$. Independen?

**45.** Jika $P(A)=0$, apakah A independen terhadap sembarang B?

**46.** Dua bit marginal adil selalu berlawanan. Peluang keduanya 1? Independen?

**47.** Pada contoh XOR, hitung $P(X=1,Z=0)$.

**48.** Pada contoh XOR, hitung peluang X,Y,Z semua 0 dan bandingkan hasil kali marginal.

**49.** Tiga kejadian independen bersama, bobot masing-masing 0.2,0.5,0.4. Cari peluang A, bukan B, C.

**50.** Tiga kejadian masing-masing bermassa 1/2; semua sama persis. Bandingkan massa irisan dengan hasil kali.

## Kunci latihan

**1.** $0.12/0.3=0.4$.

**2.** $0.8(0.25)=0.2$.

**3.** $P(A\cap B)=P(B)$, jadi 1.

**4.** Nol karena irisan kosong.

**5.** Penyebut nol; rasio tidak terdefinisi.

**6.** 0.65.

**7.** $0.5+0.6-0.2=0.9$.

**8.** Irisan $\{2,4\}$, sehingga $P(A\mid B)=2/4=1/2$ dan $P(B\mid A)=2/3$.

**9.** $0.3(0.4)(0.5)=0.06$.

**10.** $P(C)P(A\mid C)P(B\mid C\cap A)$ bila prefiks positif.

**11.** Tidak. Jalurnya bermassa nol dan rasio bersyarat tidak diperlukan.

**12.** X gagal $0.02$; Y gagal $0.56$.

**13.** $0.18+0.24=0.42$.

**14.** $0.18/0.42=3/7$.

**15.** Massa 11: 0.48; 10: 0.12; 00: 0.32; 01: 0.08.

**16.** $\binom42/\binom92=6/36=1/6$.

**17.** $4\cdot5/36=5/9$.

**18.** $\binom32\binom72/\binom{10}4=63/210=3/10$.

**19.** $\binom74/\binom{10}4=35/210=1/6$.

**20.** Tidak, hanya tiga T.

**21.** Jumlah urutan $5\cdot4\cdot3=60$; subset $\binom53=10$. Setiap subset mempunyai 6 urutan.

**22.** Masing-masing subset memiliki $k!$ urutan berbeda dari total $n!/(n-k)!$ urutan seragam. Rasio $k!(n-k)!/n!=1/\binom nk$.

**23.** Minimum 2 terjadi pada $\{2,3\},\{2,4\}$, sehingga $2/6=1/3$.

**24.** Nol; tidak ada elemen lain lebih besar dari 4.

**25.** Tiga subset memuat 4, jadi $1/2$.

**26.** $0.02+0.12+0.3=0.44$.

**27.** $0.8w+0.2(1-w)=0.5$, jadi $w=1/2$.

**28.** Campuran memiliki peluang sukses bersama tersebut karena bobot berjumlah satu.

**29.** Massanya nol, dapat dikeluarkan tanpa membentuk kondisi yang tidak terdefinisi.

**30.** Elemen terpilih adalah kejadian yang mencakup dua posisi. Pada urutan pengambilan, peluang posisi pertama 4 hanya $1/4$.

**31.** Massa alarm cacat 0.04; massa alarm baik 0.095. Posterior $0.04/0.135=8/27$.

**32.** Massa tidak alarm cacat 0.01, tidak alarm baik 0.855. Posterior $0.01/0.865=2/173$.

**33.** $0.15/(0.15+0.45)=1/4$.

**34.** $P(B)=0.08+0.10+0.28=0.46$. Posterior $5/23$.

**35.** $4/23$ dan $14/23$; bersama jawaban 34 jumlah satu.

**36.** Nol, sebab irisan dengan hipotesis bermassa nol.

**37.** Posterior juga memerlukan prior dan likelihood hipotesis alternatif.

**38.** X unggul pada mudah $0.9\gt 0.8$ dan sulit $0.2\gt 0.1$.

**39.** X $28/70=0.4$, Y $13/25=0.52$. Perbandingan terbalik.

**40.** X $(0.9+0.2)/2=0.55$, Y $(0.8+0.1)/2=0.45$.

**41.** Tidak. Pembalikan menyatakan perbedaan campuran. Interpretasi sebab memerlukan desain atau asumsi kausal.

**42.** Ya, karena $0.4(0.5)=0.2$.

**43.** $0.4-0.2=0.2$.

**44.** Tidak, hasil kali 0.21 tetapi irisan nol.

**45.** Ya, massa irisan selalu nol dan hasil kali juga nol.

**46.** Massa nol, hasil kali marginal $1/4$; tidak independen.

**47.** Hanya $(1,1,0)$, berpeluang $1/4$.

**48.** Hanya $(0,0,0)$, berpeluang $1/4$, bukan $1/8$.

**49.** $0.2(0.5)(0.4)=0.04$.

**50.** Massa irisan $1/2$, hasil kali $1/8$. Tidak independen bersama.

## Evaluasi mandiri

**E1.** Dari ruang sampel dengan bobot 0.2,0.3,0.1,0.4, A mencakup hasil pertama dan kedua, B mencakup hasil kedua dan ketiga. Hitung kedua arah kondisi.

**E2.** Buat contoh yang menunjukkan bahwa menjumlahkan peluang bersyarat atas dua syarat yang berbeda tidak sama dengan peluang atas syarat gabungan.

**E3.** Kotak memiliki 5 komponen baik dan 3 komponen perlu diperiksa. Ambil tiga tanpa pengembalian. Temukan peluang tepat dua perlu diperiksa.

**E4.** Tiga mode terpilih dengan peluang $1/2,1/3,1/6$, keberhasilan bersyaratnya $1/2,1/4,1$. Cari peluang sukses dan posterior mode ketiga setelah sukses.

**E5.** Inspeksi memberi alarm dengan peluang 0.9 jika rusak dan 0.2 jika baik. Prior rusak 0.1. Berapa posterior setelah alarm? Setelah tidak ada alarm?

**E6.** Pada kasus mudah, X sukses 4/5, Y 60/100; pada sulit, X sukses 15/100, Y 1/10. Hitung perbandingan kelompok dan gabungan.

**E7.** Tunjukkan bahwa jika A dan B independen, $A^c$ dan $B^c$ juga independen.

**E8.** Berikan tiga kejadian yang independen pasangan tetapi tidak bersama; hitung irisan ketiga.

**E9.** Empat bit independen adil $X_1,\ldots,X_4$. Tetapkan $X_5=X_1\oplus X_2\oplus X_3\oplus X_4$. Jelaskan mengapa lima bit independen 4-arah tetapi tidak 5-arah.

**E10.** Seorang analis menilai tiga indikator masing-masing berpeluang 0.01 dan menyatakan peluang ketiganya muncul $10^{-6}$ hanya berdasarkan kesamaan peluang marginal. Bangun contoh yang membantahnya.

## Pembahasan evaluasi

**E1.** $P(A)=0.5,P(B)=0.4,P(A\cap B)=0.3$. Jadi $P(A\mid B)=3/4$ dan $P(B\mid A)=3/5$.

**E2.** Empat hasil seragam, A memuat hasil 1, B memuat 1 dan 2, C memuat 1 dan 3. Kondisi $B\cup C$ memberi $1/3$, sedangkan jumlah $P(A\mid B)+P(A\mid C)=1$. Bahkan mengurangi kondisi irisan B,C menghasilkan nol, tetap salah.

**E3.** Pembilang memilih dua dari tiga dan satu dari lima; penyebut memilih tiga dari delapan. Hasil $3\cdot5/56=15/56$.

**E4.** Peluang sukses $1/4+1/12+1/6=1/2$. Massa mode 3 dan sukses $1/6$. Posterior mode 3 $1/3$.

**E5.** Alarm: $0.09/(0.09+0.18)=1/3$. Tidak alarm: $0.01/(0.01+0.72)=1/73$.

**E6.** X mudah 0.8 lebih tinggi dari 0.6, X sulit 0.15 lebih tinggi dari 0.1. Gabungan X $19/105$, Y $61/110$, sehingga pembalikan terjadi.

**E7.** Dari komplemen gabungan dan aturan inklusi-eksklusi,

```math
\begin{aligned}
P(A^c\cap B^c)&=1-P(A\cup B)\\
&=1-P(A)-P(B)+P(A)P(B)\\
&=(1-P(A))(1-P(B)).
\end{aligned}
```

**E8.** Gunakan A: X=1, B: Y=1, C: XOR X,Y=1. Setiap pasangan mempunyai massa irisan $1/4$ karena dua bit asal adil independen. Irisan ketiga kosong, berbeda dari $1/8$.

**E9.** Ada 16 vektor valid dengan paritas genap. Memilih nilai empat koordinat apa pun secara bebas menentukan tepat satu nilai koordinat yang hilang oleh syarat paritas. Empat koordinat tersebut karena itu mempunyai distribusi seragam atas 16 kombinasi; subset lebih kecil juga seragam. Kelima koordinat tidak independen: pola semua 1 memiliki paritas ganjil, mustahil, tetapi hasil kali marginal adalah $1/32$.

**E10.** Semua indikator berasal dari satu kejadian berpeluang 0.01 dan selalu aktif bersamaan. Seluruh peluang marginal 0.01, namun irisan juga 0.01. Klaim analis membutuhkan asumsi independensi bersama.

## Sumber dan catatan koreksi

- Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, revisi 18 Mei 2015, Bab 17 §§17.1–17.8, hlm. 697–720, keluarga soal hlm. 721–738. [PDF resmi MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).
- Sumber §17.4.1 hlm. 704 menggunakan penjelasan yang dapat keliru bila "elemen terkecil" dianggap seragam dalam subset. Contoh minimum eksplisit dan bukti pengambilan urutan/subset di sini membedakan dua mekanisme tersebut. Contoh hlm. 711–712 tentang kondisi gabungan diperiksa melalui kontracontoh yang asli.
- Pembahasan sensor, kebijakan seleksi, campuran, Simpson, dan bit XOR merupakan materi asli yang disusun dari prinsip yang diaudit, bukan data empiris atau salinan soal buku.
