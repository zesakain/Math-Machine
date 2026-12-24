# Bab PC 10.1 E — Evaluasi penguasaan bilangan kompleks, barisan, dan konvergensi

Bab PC 10 menghubungkan beberapa dunia matematika: bilangan kompleks sebagai perluasan bilangan real, rotasi dan akar kesatuan; barisan dan jumlah berhingga; konvergensi dan jumlah takhingga; serta nilai yang dapat didefinisikan melalui proses pendekatan.

Evaluasi ini tidak meminta hafalan banyak rumus tanpa alasan. Anda perlu menunjukkan mengapa solusi lengkap, mengapa batas galat berlaku, dan mengapa sebuah proses konvergen atau tidak. Sebagian materi akan diperdalam kembali di kalkulus dan linear algebra, tetapi semua soal dapat dikerjakan dengan fondasi yang telah diajarkan.

## 1. Petunjuk pengerjaan

Ada 28 soal utama, empat poin tiap soal, total 112. Empat soal tantangan opsional menyusul. Kerjakan tanpa melihat kunci terlebih dahulu.

Gunakan notasi $i^2=-1$. Argumen bilangan kompleks hanya didefinisikan untuk bilangan tidak nol, dan sudut berbeda kelipatan $2\pi$ mewakili arah sama. Pada barisan, sebutkan indeks awal dan pastikan semua rekursi terdefinisi. Pada deret, buat jumlah parsial terlebih dahulu dan jangan membagi atau menukar limit tanpa syarat.

## 2. Soal utama (28 soal)

### Bagian A — bilangan kompleks dan akar

1. Untuk $z=3-4i,w=-2+i$, hitung z+w, zw, konjugat z dan modulus z.
2. Tentukan $1/(2-3i)$ dalam bentuk a+bi. Periksa dengan perkalian kompleks.
3. Tulis $z=-\sqrt3+i$ dalam bentuk polar dengan argumen pada $[0,2\pi)$. Hitung $z^3$.
4. Gunakan De Moivre untuk memperoleh $z^{-2}$ bila $z=2(\cos(\pi/6)+i\sin(\pi/6))$. Jelaskan mengapa z tidak boleh nol.
5. Cari seluruh akar kubik kompleks dari -8. Jelaskan mengapa daftar itu lengkap dan akar-akarnya berbeda.
6. Untuk $\omega=\cos(2\pi/5)+i\sin(2\pi/5)$, tunjukkan $1+\omega+\omega^2+\omega^3+\omega^4=0$. Dari sana, turunkan nilai eksak $\cos(2\pi/5)$.
7. Untuk titik kompleks $a=1,b=i,c=-1,d=-i$, hitung rasio silang $(a-c)(b-d)/((a-d)(b-c))$. Jelaskan hubungannya dengan sudut modulo $\pi$, dengan syarat penyebut tidak nol.
8. Polinomial real $P(x)=x^4+2x^2+1$. Faktorkan ke faktor linear kompleks, tentukan multiplikitas dan hubungkan dengan aturan konjugasi. Apakah perhitungan ini merupakan bukti Fundamental Theorem of Algebra untuk seluruh polinomial kompleks?

### Bagian B — barisan, induksi dan jumlah berhingga

9. Barisan didefinisikan $a_0=5$ dan $a_{n+1}=2a_n-3$. Hitung empat suku awal, temukan rumus eksplisit dan buktikan dengan induksi.
10. Barisan aritmetika dengan $a_1=7$ dan selisih -3. Hitung $a_{12}$ dan jumlah dua belas suku.
11. Hitung jumlah berhingga $5+5(-2)+5(-2)^2+\cdots+5(-2)^5$. Jelaskan mengapa rumus jumlah berhingga tidak membutuhkan |r|<1.
12. Hitung $\sum_{k=1}^{n}1/(k(k+2))$ melalui pemisahan pecahan dan teleskopik. Untuk n≥2, tuliskan hasil sebagai empat suku batas.
13. Jika $b_n=2n^2-3n+4$, hitung beda pertama dan beda kedua. Jelaskan apa yang ditunjukkan beda kedua tentang derajat polinomial.
14. Diberikan $a_n=\omega^n$ dengan $\omega$ akar kesatuan pangkat empat yang bukan 1 atau -1 dan $\operatorname{Im}(\omega)>0$. Hitung jumlah $a_0$ sampai $a_7$.
15. Buktikan dengan definisi epsilon–N bahwa $a_n=(2n+1)/(n+4)$ mendekati 2. Berikan N yang eksplisit.
16. Barisan $c_n=n/(n+1)$, n≥1. Buktikan naik, terbatas, konvergen, dan temukan limit. Bedakan bukti keberadaan limit dari identifikasi nilainya.

### Bagian C — konvergensi, deret dan estimasi

17. Tunjukkan $d_n=(-1)^n/(n+2)$ konvergen ke 0, sedangkan $(-1)^n$ divergen. Berikan bukti, bukan pernyataan dari grafik.
18. Gunakan ketaksamaan Bernoulli untuk membuktikan bahwa $7^{1/n}$ mendekati 1.
19. Hitung $\sum_{n=0}^{\infty}3(-1/4)^n$ dari jumlah parsial dan limit geometrik. Apa yang terjadi untuk rasio +1 dan -1?
20. Ubah desimal $0.2\overline{36}$ menjadi pecahan menggunakan perkalian 10 dan 100 serta pengurangan.
21. Dua pelari ideal bergerak saling mendekat dengan jarak awal 60 m, laju masing-masing 2 m/s dan 3 m/s. Seekor objek simulasi bergerak bolak-balik di antara mereka dengan laju 8 m/s, tanpa waktu tunggu dan mulai di posisi pelari pertama. Hitung total waktu sebelum mereka bertemu dan panjang lintasan benda. Jelaskan mengapa jumlah lintasan kecil takhingga tidak berarti waktunya takhingga.
22. Buktikan deret $\sum_{n=1}^{\infty}1/(2n-1)$ divergen dengan perbandingan terhadap harmonik. Mengapa suku yang menuju nol bukan syarat cukup konvergensi?
23. Untuk deret kebalikan bilangan bulat positif yang dalam basis 10 **tidak mengandung digit 4**, berikan batas atas jumlah seluruh suku menggunakan kelompok panjang digit. Jangan menghitung jumlah persis.
24. Hitung $\sum_{n=1}^\infty n/3^n$ dengan identitas jumlah berbobot (tanpa turunan). Sebutkan persyaratan yang membuat pengurangan dan limit sah.

### Bagian D — e, pi, pecahan berlanjut, dan iterasi

25. Hitung $S_5$ bagi e dan batas galat eksplisitnya. Jelaskan secara singkat bagaimana batas ekor membuktikan irasionalitas e.
26. Hitung $L_6$ dan $U_6$ untuk pendekatan π. Buktikan bahwa menggandakan jumlah sisi menghasilkan interval pembatas yang lebih sempit.
27. Ubah 31/13 ke pecahan berlanjut berhingga. Gunakan algoritme Euclid, kemudian pulihkan pecahan dari bentuk tersebut.
28. Untuk $x_0=0$ dan $x_{n+1}=\sqrt{5+x_n}$, buktikan konvergensi dengan batas atas 3 (atau pilih batas lain yang sah), kemudian tentukan limit. Jelaskan mengapa menyelesaikan persamaan titik tetap saja belum cukup.

## 3. Tantangan opsional

**T1.** Cari seluruh akar kompleks pangkat enam dari 64. Tunjukkan jumlah semua akar nol dengan jumlah geometri, dan jelaskan syarat bahwa rasio yang digunakan bukan 1.

**T2.** Misalkan barisan $b_n$ konvergen dan seluruh sukunya memenuhi $0<b_n<1$. Apakah limit harus ketat di antara 0 dan 1? Beri dua penyangkal yang berbeda. Lalu buktikan jika $b_n$ berada di interval tertutup $[a,b]$ untuk semua n, bahwa limit juga berada di sana.

**T3.** Untuk basis 5, pertimbangkan deret kebalikan semua bilangan bulat positif yang tidak mengandung digit 2 dalam representasi basis 5. Buktikan konvergensi dengan mengelompokkan sesuai panjang representasi dan berikan batas atas.

**T4.** Ambil $F(x)=1/(4+x)$ untuk $0\le x\le1$, dengan iterasi $x_0=0$. Buktikan F mempertahankan interval, merupakan kontraksi dengan konstanta 1/16, dan temukan titik tetap positif. Berikan batas galat sesudah n iterasi.

## 4. Pembahasan Bagian A

**1.** Penjumlahan komponen memberi $1-3i$. Perkalian

```math
(3-4i)(-2+i)=-6+3i+8i-4i^2=-2+11i.
```

Konjugat z=3+4i dan modulus √(9+16)=5.

**2.** Kalikan pembilang dan penyebut dengan konjugat 2+3i.

```math
\frac1{2-3i}=\frac{2+3i}{4+9}=\frac2{13}+\frac3{13}i.
```

Perkalian dengan 2−3i memberi 1, sehingga invers benar.

**3.** Modulus $|z|=\sqrt{3+1}=2$. Karena komponen real negatif dan imajiner positif, argumen $5\pi/6$. Maka

```math
z^3=8\left(\cos(5\pi/2)+i\sin(5\pi/2)\right)=8i.
```

**4.** De Moivre berlaku untuk bilangan bukan nol dan eksponen bulat negatif melalui invers pangkat positif.

```math
z^{-2}=\frac14\left(\cos(-\pi/3)+i\sin(-\pi/3)\right)
=\frac18-\frac{\sqrt3}8i.
```

Jika z nol, pangkat negatif meminta invers nol yang tidak terdefinisi.

**5.** Tulis -8 dengan modulus 8 dan argumen $\pi$. Akar kubik mempunyai modulus 2 dan argumen $(\pi+2k\pi)/3$ untuk k=0,1,2. Maka akar $1+\sqrt3 i$, -2, dan $1-\sqrt3 i$. Ketiga argumen berbeda modulo $2\pi$, dan setiap akar harus memiliki modulus serta argumen tersebut; daftar lengkap.

**6.** Karena $\omega^5=1$ dan $\omega\ne1$, jumlah geometri berhingga $(1-\omega^5)/(1-\omega)$ sama dengan nol.

Bagi persamaan jumlah akar dengan $\omega^2$:

```math
(\omega^2+\omega^{-2})+(\omega+\omega^{-1})+1=0.
```

Ambil $c=\cos(2\pi/5)$. Maka $\omega+\omega^{-1}=2c$, dan $\omega^2+\omega^{-2}=2\cos(4\pi/5)=4c^2-2$. Hasilnya $4c^2+2c-1=0$. Karena sudut $2\pi/5$ berada di kuadran I, c positif, yaitu $(\sqrt5-1)/4$.

**7.** Pembilang $(1-(-1))(i-(-i))=4i$. Penyebut $(1+i)(1+i)=2i$. Rasio sama dengan 2, real positif. Argumen hasil bagi adalah 0 modulo $2\pi$; secara umum rasio real taknol berarti perbedaan argumen terkait 0 modulo $\pi$. Empat titik berbeda dan berada pada lingkaran satuan, sehingga hubungan sudut yang diselidiki memang berlaku.

**8.** $P(x)=(x^2+1)^2=(x-i)^2(x+i)^2$. Akar i dan -i masing-masing multiplikitas dua dan berpasangan konjugat; ini sesuai koefisien real. Faktorisasi spesifik ini bukan bukti bahwa setiap polinomial kompleks nonkonstan mempunyai akar.

## 5. Pembahasan Bagian B

**9.** Suku awal 5,7,11,19. Perhatikan selisih dari 3 berlipat dua: $a_{n+1}-3=2(a_n-3)$. Maka $a_n=3+2^{n+1}$. Pada n=0 hasil 5; jika benar pada n, $2a_n-3=3+2^{n+2}$, sehingga induksi sah.

**10.** $a_{12}=7+11(-3)=-26$. Jumlah $S_{12}=12(7-26)/2=-114$.

**11.** Jumlah

```math
5\frac{1-(-2)^6}{1-(-2)}
=\frac{5(1-64)}3=-105.
```

Identitas jumlah berhingga diperoleh dengan aljabar dan berlaku untuk rasio tak sama 1. Syarat |r|<1 diperlukan ketika ingin limit takhingga menuju jumlah real tertentu, bukan ketika jumlah berhenti pada enam suku.

**12.** Karena

```math
\frac1{k(k+2)}=\frac12\left(\frac1k-\frac1{k+2}\right),
```

penjumlahan menyisakan

```math
\frac12\left(1+\frac12-\frac1{n+1}-\frac1{n+2}\right).
```

Semua suku bagian tengah batal untuk n≥2. Rumus juga benar pada n=1 melalui substitusi langsung.

**13.** $b_{n+1}-b_n=4n-1$. Beda kedua 4. Beda pertama polinomial linear, kedua konstan taknol, sesuai derajat dua; beda ketiga nol.

**14.** Akar yang dipilih adalah i. Suku-sukunya berulang 1,i,-1,-i; setiap blok empat menjumlah 0. Maka delapan suku menjumlah nol. Dapat pula memakainya sebagai jumlah geometri dengan rasio i≠1 dan i⁸=1.

**15.** Untuk n≥1,

```math
\left|\frac{2n+1}{n+4}-2\right|
=\frac7{n+4}\le\frac7n.
```

Untuk setiap $\varepsilon>0$, pilih bilangan bulat $N>7/\varepsilon$. Maka jika n≥N, galat <ε. Pernyataan kuantifier membuktikan konvergensi, bukan sekadar menduga nilai batas.

**16.** $c_{n+1}-c_n=1/((n+1)(n+2))>0$ dan c_n<1. Prinsip monoton terbatas pada bilangan real memberi keberadaan limit. Karena $1-c_n=1/(n+1)$, dari batas sederhana kita identifikasi limitnya 1. Peran teorema adalah keberadaan; perhitungan memberi nilai.

## 6. Pembahasan Bagian C

**17.** Galat $|d_n|=1/(n+2)$ menjadi kurang dari ε dengan n≥N>1/ε, sehingga d_n→0. Untuk $(-1)^n$, suku genap 1, ganjil -1. Jika ada limit L, untuk ε=1/2, semua suku cukup jauh harus di interval yang sama sepanjang 1 di sekitar L; tidak mungkin memuat keduanya. Maka divergen.

**18.** Tulis $7^{1/n}=1+c_n$ dengan c_n>0. Bernoulli memberi $7=(1+c_n)^n\ge1+nc_n$, sehingga $0<c_n\le6/n$. Pilih n cukup besar supaya $6/n<\varepsilon$. Maka akar pangkat n mendekati 1.

**19.** Jumlah parsial sampai indeks n ialah $3(1-(-1/4)^{n+1})/(1+1/4)$. Pangkat rasio menuju nol karena $|-1/4|<1$, jadi hasil $3/(5/4)=12/5$. Untuk rasio +1 dengan suku awal 3, jumlah parsial tumbuh tanpa batas; untuk -1, jumlah parsial bergantian 3 dan 0, tidak konvergen.

**20.** Misal x=0,2363636... . Maka 10x=2,363636... dan 1000x=236,363636... . Kurangkan: 990x=234, sehingga $x=234/990=13/55$. Perkalian dan pengurangan sah karena desimal berulang didefinisikan oleh jumlah geometri yang konvergen.

**21.** Laju mendekat 5 m/s, waktu sampai bertemu 12 detik. Benda ideal bergerak terus pada laju 8 m/s, sehingga total jarak 96 m. Setiap lintasan merupakan bagian waktu; jumlah panjangnya dibatasi laju kali total waktu. Model mengabaikan waktu balik arah dan mengasumsikan laju tetap. Tidak menyatakan benda fisik sungguh dapat melakukan jumlah pembalikan takhingga.

**22.** Karena $2n-1<2n$, kita punya $1/(2n-1)>1/(2n)$. Jumlah parsial deret ganjil melebihi setengah jumlah parsial harmonik, yang divergen melalui pengelompokan blok. Kedua suku menuju nol, tetapi jumlah tetap divergen. Jadi syarat itu perlu bagi konvergensi deret, bukan cukup.

**23.** Pada bilangan k digit tanpa 4, digit pertama memiliki delapan kemungkinan (1–9 kecuali 4), sisa masing-masing sembilan (0–9 kecuali 4). Banyaknya $8\cdot9^{k-1}$. Setiap bilangan k digit sekurang-kurangnya $10^{k-1}$, sehingga jumlah kontribusi kelompok tak lebih dari $8(9/10)^{k-1}$. Jumlah batas geometrik seluruh k adalah $8/(1-9/10)=80$. Deret nonnegatif dibatasi, sehingga jumlah parsial monoton terbatas dan konvergen.

**24.** Untuk |r|<1, tetapkan jumlah berhingga $T_N=\sum_{n=1}^N nr^n$. Kurangkan rT_N dari T_N:

```math
(1-r)T_N=\sum_{n=1}^N r^n-Nr^{N+1}.
```

Saat N membesar, jumlah geometri mendekati $r/(1-r)$ dan $Nr^{N+1}\to0$ karena |r|<1 (dibuktikan pada latihan barisan berbobot). Maka $T=r/(1-r)^2$. Dengan r=1/3, hasil $(1/3)/(2/3)^2=3/4$. Semua pengurangan dilakukan pada jumlah berhingga sebelum mengambil limit.

## 7. Pembahasan Bagian D

**25.** $S_5=163/60$ dan $0<e-S_5<1/600$. Jika e=p/q, pilih m≥max(q,2). Bilangan $m!e$ dan $m!S_m$ harus bulat, sehingga selisihnya bulat. Tetapi batas $0<m!(e-S_m)<1/m<1$ menghasilkan kontradiksi. Jadi e irasional.

**26.** $L_6=3$ dan $U_6=2\sqrt3$. Untuk setiap n≥3, tetapkan $\theta=\pi/n$. Karena $L_n=L_{2n}\cos(\theta/2)$ dengan faktor antara nol dan satu, $L_n<L_{2n}$. Dan $U_n=U_{2n}/(1-\tan^2(\theta/2))$, penyebut di antara nol dan satu, sehingga $U_{2n}<U_n$. Kedua batas selalu mengapit π, jadi interval lebih sempit.

**27.** $31=2(13)+5$, $13=2(5)+3$, $5=1(3)+2$, $3=1(2)+1$, $2=2(1)$. Bentuknya $[2;2,1,1,2]$. Hitung dari belakang: $1+1/2=3/2$, kemudian $1+2/3=5/3$, kemudian $2+3/5=13/5$, akhirnya $2+5/13=31/13$.

**28.** F(x)=√(5+x) pada [0,3] menghasilkan nilai antara √5 dan √8<3. Karena $x_1>x_0$ dan F meningkat, dengan induksi barisan naik; batas 3 juga berlaku melalui induksi. Jadi limit L ada dan nonnegatif. Dari $L^2=5+L$ diperoleh $L=(1+\sqrt{21})/2$ (akar lain negatif). Persamaan titik tetap sendiri hanya memberi kandidat; pembuktian monoton terbatas menjamin bahwa iterasi mencapai limit.

## 8. Pembahasan tantangan

**T1.** Modulus setiap akar adalah $64^{1/6}=2$. Argumen $k\pi/3$ untuk k=0,…,5. Keenam akar berbeda dan lengkap. Ambil $\zeta=\cos(\pi/3)+i\sin(\pi/3)$. Akarnya $2\zeta^k$; jumlah $2(1-\zeta^6)/(1-\zeta)=0$ karena $\zeta^6=1,\zeta\ne1$. Perhatikan bahwa rasio 1 akan melarang pembagian dengan $1-\zeta$ pada metode ini.

**T2.** Penyangkal limit bawah: $b_n=1/(n+1)$ untuk n≥1 mendekati 0. Penyangkal limit atas: $b_n=n/(n+1)$ mendekati 1. Semua suku ketat di antara 0 dan 1, tetapi limit dapat berada di batas. Untuk interval tertutup [a,b], jika L<a, pilih $\varepsilon=(a-L)/2$; semua suku cukup jauh harus <a, bertentangan dengan syarat. Jika L>b, pilih $\varepsilon=(L-b)/2$ dan memperoleh kontradiksi bahwa semua suku cukup jauh >b. Maka a≤L≤b.

**T3.** Dalam basis 5, untuk k digit, digit pertama mempunyai tiga pilihan (1,3,4) dan digit berikutnya empat (0,1,3,4). Jumlah bilangan $3\cdot4^{k-1}$. Masing-masing paling kecil $5^{k-1}$. Jumlah kebalikan kelompok dibatasi $3(4/5)^{k-1}$. Karena jumlah geometri batas $3/(1-4/5)=15$, jumlah parsial nonnegatif monoton dan terbatas, sehingga deret konvergen.

**T4.** Pada [0,1], F(x) berada di [1/5,1/4], bagian dari [0,1]. Untuk u,v dalam interval,

```math
|F(u)-F(v)|
=\frac{|u-v|}{(4+u)(4+v)}
\le\frac{|u-v|}{16}.
```

Persamaan titik tetap positif $L=1/(4+L)$ memberi $L^2+4L-1=0$, sehingga $L=\sqrt5-2$ di [0,1]. Karena F menjaga interval dan kontraksi, dari $|x_{n+1}-L|\le |x_n-L|/16$ kita memperoleh $|x_n-L|\le16^{-n}|x_0-L|\le16^{-n}$, yang menuju nol. Ini bukti konvergensi, bukan sekadar menemukan titik tetap.

## 9. Penilaian dan pemulihan

Setiap soal mempunyai empat unsur penilaian: model atau definisi benar, domain/indeks/syarat benar, perhitungan benar, dan alasan/kelengkapan yang relevan. Pada bukti, jawaban akhir tanpa argumen tidak mendapat nilai penuh.

Ambang penguasaan total 90/112, dan target kelompok: A sekurang-kurangnya 23/32, B sekurang-kurangnya 23/32, C sekurang-kurangnya 23/32, D sekurang-kurangnya 12/16. Empat soal tantangan tidak masuk nilai utama.

Jika gagal pada A, ulangi representasi, argumen, akar dan konjugasi. Jika gagal pada B, ulangi rekurensi, penghitung jumlah dan kuantifier barisan. Jika gagal pada C, bedakan penurunan suku dan konvergensi jumlah, kemudian lakukan bukti berbasis pengelompokan/estimasi. Jika gagal pada D, ulangi kondisi dan batas sebelum menghitung nilai pendekatan.

## 10. Kredit dan batas cakupan

Sumber R7 Courant–Robbins, *What Is Mathematics?*, II §5 hlm.88–103, VI §2 hlm.289–303, Supplement VI hlm.322–328, Appendix hlm.525–526 dan 537–538, telah diaudit aktual. R7 II §2 hlm.58–72 telah dibaca kembali penuh, materi geometri jumlah/desimal pada hlm.61–68 menjadi basis latihan C. R3 *Calculus Made Easy*, Pendahuluan 2 hlm.18–29 diperiksa kembali sebagai sumber deret, gerak ideal dan keluarga pembatasan digit. R1 §§15.1–15.2,16.1–16.3 dan R4 Ch2,Ch3 problem7 serta Ch8 menjadi fondasi aljabar, bukti barisan dan batasan akar polinomial.

Semua masalah, contoh, data, dan pembahasan dibuat orisinal. Bukti umum FTA, teori lengkap limit fungsi dan kontinuitas, teori deret fungsi dan integral, serta sifat transendental tidak menjadi klaim penguasaan dari evaluasi ini. PC 11 menguji jembatan dari fondasi real dan argumen matematis ke kalkulus.

[Kembali ke peta Precalculus](README.md).
