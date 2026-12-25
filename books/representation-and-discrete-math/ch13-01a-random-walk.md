# Bab 13.1 — Random walk dan transisi graf

## RDI13.01 — Random walk berhingga dan hitting probability

Sebuah partikel bergerak di jalur titik integer. Dari posisi i, ia bergerak ke i+1 dengan peluang p dan ke i−1 dengan peluang q=1−p. Setiap langkah dipilih secara independen. Posisi berikutnya bergantung pada posisi saat ini dan langkah baru.

Proses ini disebut **random walk**, atau perjalanan acak. Kita memakai istilah teknis ini untuk urutan posisi yang dihasilkan oleh kenaikan acak, bukan untuk perjalanan fisik yang benar-benar tidak punya aturan.

Ambil jalur berhingga $\{0,1,\ldots,T\}$ dengan T integer positif. Jika partikel mencapai 0 atau T, ia berhenti. Titik ujung disebut keadaan **menyerap** (*absorbing*), karena setelah masuk proses tidak keluar lagi.

Untuk titik awal i, definisikan h_i sebagai peluang mencapai T sebelum 0. Kata *hitting probability* berarti peluang mencapai keadaan tertentu; ia bukan peluang posisi tertentu pada langkah tertentu.

Kondisi batas adalah

```math
h_0=0,\qquad h_T=1.
```

Untuk titik interior, analisis langkah pertama memberi rekursi:

```math
h_i=ph_{i+1}+qh_{i-1},\quad 1\leq i\lt T.
```

Buktinya dari hukum total: langkah pertama ke kanan atau kiri, lalu hukum gerakan berikutnya sama seperti berjalan dari posisi baru.

Jika $0\lt p\lt1$, partikel akan mencapai salah satu batas hampir pasti. Dari posisi interior mana pun, T langkah berurutan ke kanan pasti mencapai T, jika sebelumnya belum berhenti. Peluang blok itu adalah $p^T>0$. Maka peluang belum berhenti setelah k blok panjang T paling banyak $(1-p^T)^k$, menuju nol. Argumen ini juga membuktikan ekspektasi waktu berhenti berhingga melalui batas deret geometri.

### Kasus adil

Jika p=q=1/2, rekursi menjadi $h_{i+1}-h_i=h_i-h_{i-1}$. Selisihnya konstan; jadi $h_i=A+Bi$. Dari kondisi batas, A=0 dan B=1/T, sehingga

```math
h_i=\frac iT.
```

### Kasus bias

Jika $p,q\gt0$ dan $p\neq q$, tulis $r=q/p$. Dari rekursi,

```math
h_{i+1}-h_i=r(h_i-h_{i-1}).
```

Selisih membentuk deret geometri. Maka $h_i=A+Br^i$ setelah menjumlahkan selisih. Kedua kondisi batas menentukan solusi unik:

```math
h_i=\frac{1-r^i}{1-r^T}.
```

Bentuk ekuivalen $(r^i-1)/(r^T-1)$. Jika p=0, interior pasti mencapai 0; jika p=1, interior pasti mencapai T. Rumus rasio r tidak digunakan pada p=0.

Contoh T=4, p=2/3, i=2. r=1/2. Maka

```math
h_2=\frac{1-1/4}{1-1/16}=\frac45.
```

Untuk p=1/2 dengan i,T sama, peluangnya 1/2.

Kedua formula merupakan solusi untuk model langkah independen stasioner dan batas menyerap. Jika langkah bergantung pada riwayat melalui aturan lain, rekursi mungkin perlu diperluas.

## RDI13.02 — Waktu serap rata-rata, drift dan batas

Sekarang definisikan $\tau$ sebagai jumlah langkah sampai batas pertama. Ekspektasi $e_i=E_i[\tau]$ dimulai dari posisi i. Subskrip i menunjukkan kondisi awal, bukan variabel baru.

Kita sudah membuktikan ekspektasi ini berhingga bila p positif melalui peluang blok T langkah ke kanan; p=0 dan 1 juga selesai deterministik.

Jika titik awal di batas, waktu nol. Di interior, satu langkah dilakukan kemudian sisa waktu bergantung pada posisi baru:

```math
e_0=e_T=0,\qquad
e_i=1+pe_{i+1}+qe_{i-1}.
```

Pada p=q=1/2, formula

```math
e_i=i(T-i)
```

memenuhi kedua kondisi batas. Periksa dengan mengganti i+1 dan i−1 dalam ruas kanan; rata-rata dua nilai menjadi $e_i-1$, sehingga rekursi benar.

Keunikan: selisih dua solusi memenuhi rekursi homogen yang sama dengan h tetapi kondisi batas nol. Pada kasus adil selisih affine, dengan dua ujung nol sehingga identik nol. Pada kasus bias, solusi homogen berbentuk A+B r^i dan kondisi nol memaksa A=B=0.

**Drift** adalah pergeseran rata-rata per langkah. Untuk langkah D∈{−1,+1},

```math
E[D]=p-q.
```

Jika p≠q, cari solusi partikular untuk e_i berupa $-i/(p-q)$; bagian homogen dapat ditulis sebagai kelipatan peluang h_i.

```math
e_i=\frac{T h_i-i}{p-q}.
```

Substitusi memberi rekursi: h memenuhi rekursi homogen dan

```math
p(i+1)+q(i-1)=i+p-q.
```

Oleh karena itu bagian linear menghasilkan suku −1 yang diperlukan, dan kedua batas terpenuhi karena $h_0=0,h_T=1$.

Contoh T=4,p=2/3,i=2. Dari bagian sebelumnya h=4/5 dan p−q=1/3:

```math
e_2=\frac{4(4/5)-2}{1/3}=\frac{18}5.
```

Jika jalan adil dengan T=4,i=2, mean adalah 4.

### Identitas posisi berhenti

Mulai dari i, posisi akhir hanya bisa 0 atau T. Maka ekspektasi posisi akhir adalah $T h_i$. Pada kasus bias, kita memperoleh

```math
E[X_{\tau}]=i+(p-q)E[\tau].
```

Kita dapat membuktikannya tanpa sekadar menukar jumlah tak hingga. Misalkan D_j merupakan langkah independen ke-j (didefinisikan bahkan setelah proses berhenti). Posisi berhenti adalah $i+\sum_{j\geq1}D_j I_{\{\tau\geq j\}}$. Kejadian $\tau\geq j$ hanya bergantung pada langkah sebelumnya, sehingga independen dari D_j. Jumlah ekspektasi absolut suku adalah $E[\tau]<\infty$ karena $|D_j|=1$. Jadi pertukaran ekspektasi sah.

Pada kasus adil, identitas posisi berhenti hanya memberi $Th_i=i$; ia tidak menentukan e_i. Untuk waktu rata-rata, gunakan rekursi kuadratik tadi.

Variansi langkah adalah

```math
\operatorname{Var}(D)=1-(p-q)^2=4pq.
```

Drift nol tidak berarti tidak bergerak. Pada p=q, mean per langkah nol tetapi variansi satu. Kedua besaran menjawab pertanyaan berbeda.

## RDI13.03 — Random walk tak berbatas dan mean tak hingga

Hilangkan batas atas T. Partikel dimulai pada i positif dan berhenti jika mencapai 0. Gerakan boleh menjauh seberapa tinggi pun.

Untuk jalan adil, peluang mencapai 0 sebelum T adalah $1-i/T$. Kejadian tersebut terkandung dalam kejadian akhirnya mencapai 0 pada jalan tak berbatas. Untuk setiap T>i,

```math
P(\text{akhirnya mencapai 0})\geq 1-\frac iT.
```

Ambil T menuju tak hingga. Ruas kanan menuju satu, sehingga partikel mencapai 0 hampir pasti.

Namun ekspektasi waktu menuju 0 tidak berhingga. Dalam model berbatas, waktu serap $\tau_T$ adalah minimum waktu mencapai 0 dan waktu mencapai T, sehingga $\tau_T\leq\tau_0$ pada setiap lintasan.

```math
E[\tau_0]\geq E[\tau_T]=i(T-i).
```

Karena batas bawah tumbuh tanpa batas saat T membesar, $E[\tau_0]=+\infty$.

Ini merupakan contoh konkret bahwa terminasi hampir pasti bukan jaminan waktu rata-rata berhingga. Tidak sah menggunakan identitas posisi berhenti dari subbab sebelumnya tanpa mengulangi pembuktian bahwa jumlah ekspektasi absolut berhingga.

### Bias menuju atau menjauhi 0

Jika p<q, gerakan memiliki drift negatif. Peluang mencapai 0 sebelum T adalah $1-h_i$. Di sini r=q/p\gt1, dan h_i→0 saat T menuju tak hingga. Maka peluang akhirnya mencapai 0 adalah 1.

Ekspektasi waktu juga berhingga. Untuk $\tau_T$, rumus sebelumnya memberi

```math
E[\tau_T]=\frac{i-Th_i}{q-p}.
```

Karena h_i menurun secara eksponensial terhadap T, $Th_i\to0$. Waktu $\tau_T$ meningkat menuju $\tau_0$ lintasan demi lintasan: pada lintasan yang mencapai 0 dalam waktu berhingga, ada maksimum posisi sebelum itu, sehingga untuk T lebih tinggi waktu serap sama persis dengan $\tau_0$. Pada lintasan yang tidak pernah mencapai 0, waktu mencapai T meningkat setidaknya T−i.

Gunakan konvergensi monoton pada waktu nonnegatif:

```math
E[\tau_0]=\frac i{q-p}.
```

Jika p>q dan p<1, r=q/p\lt1, sehingga h_i→$1-r^i$. Peluang mencapai 0 akhirnya sama dengan $r^i$. Untuk membuktikan kesetaraan, bukan sekadar batas bawah, perhatikan bahwa setiap lintasan yang mencapai 0 dalam waktu berhingga mempunyai maksimum berhingga sebelum saat itu, sehingga termasuk kejadian mencapai 0 sebelum T untuk T cukup besar. Gabungan kejadian tersebut persis kejadian akhirnya mencapai 0.

Dalam kasus p>q, peluang tidak pernah mencapai 0 positif, sehingga waktu berhenti diperluas mempunyai ekspektasi tak hingga. Kasus p=0 adalah deterministik mencapai 0 setelah i langkah, sedangkan p=1 tidak pernah mencapai 0 dari posisi positif.

## RDI13.04 — Transisi graf, distribusi stasioner dan damping

Random walk tidak harus berada pada garis. Ia dapat berjalan pada graf berarah dengan probabilitas untuk masing-masing sisi.

Definisikan $p(y,x)$ sebagai peluang melangkah dari verteks y menuju x, sehingga $\sum_xp(y,x)=1$. Matriks transisi P kita tulis dengan entri $P_{yx}=p(y,x)$; baris menjumlah satu. Distribusi keadaan ditulis sebagai vektor baris u. Maka

```math
u_{t+1}=u_tP.
```

Konvensi ini berbeda dari vektor kolom pada beberapa bab aljabar linear. Keduanya ekuivalen dengan transpose yang konsisten; jangan mencampur konvensi.

**Distribusi stasioner** adalah distribusi probabilitas π yang memenuhi

```math
\pi=\pi P.
```

Istilah stasioner berasal dari Latin *stationarius*, tetap di tempat. Distribusi tetap di setiap waktu, tetapi partikel individual masih bisa bergerak.

Contoh dua verteks A,B, dengan transisi dari A ke B 1/3, A ke A 2/3, B ke A 1/2, B ke B 1/2. Tuliskan π=(a,1−a). Persamaan komponen A:

```math
a=\frac23a+\frac12(1-a).
```

Maka a=3/5, distribusi stasioner (3/5,2/5).

Keberadaan distribusi stasioner pada graf hingga tidak menjamin bahwa distribusi dari setiap kondisi awal mendekati π secara biasa. Contoh dua verteks yang selalu bertukar: distribusi (1/2,1/2) stasioner, tetapi dari A distribusi bergerak bolak-balik antara (1,0) dan (0,1). Rantai ini periodik.

Rantai **irreducible** berarti setiap keadaan dapat dicapai dari setiap keadaan lain melalui lintasan bermassa positif. Untuk rantai hingga irreducible ada distribusi stasioner unik. Ini dapat dibuktikan tanpa mengasumsikan konvergensi iterasi biasa.

Ambil sembarang distribusi u dan rerata waktu $v_n=n^{-1}\sum_{t=0}^{n-1}uP^t$. Seluruh v_n berada di simpleks tertutup terbatas. Teorema Bolzano–Weierstrass menjamin suatu subsekuens konvergen, menuju π. Karena $v_nP-v_n=(uP^n-u)/n\to0$, limit π stasioner.

Jika P irreducible, setiap distribusi stasioner π harus memiliki semua komponen positif. Sebab bila $\pi_y\gt0$ dan ada lintasan positif dari y ke x sepanjang m, dari $\pi=\pi P^m$ diperoleh $\pi_x\geq\pi_y(P^m)_{yx}\gt0$.

Untuk keunikan, misalkan π dan ρ keduanya stasioner. Ambil $c=\min_x\pi_x/\rho_x$. Vektor $w=\pi-c\rho$ nonnegatif, stasioner dan memiliki setidaknya satu komponen nol. Jika satu komponen positif, lintasan irreducible membuat semua komponen positif, kontradiksi. Jadi w=0. Normalisasi kedua distribusi memberi c=1 dan π=ρ.

Namun konvergensi iterasi biasa dari setiap kondisi awal membutuhkan penghilangan periodisitas. Salah satu cara menjaminnya adalah kontraksi melalui damping.

### Damping (peredaman) dan teleportasi

Jika graf mempunyai simpul tanpa sisi keluar, kita belum memiliki matriks transisi lengkap. Tetapkan aturan khusus, misalnya menuju semua verteks secara seragam. Kemudian modifikasi transisi: dengan peluang α kita mengikuti aturan graf, dan dengan peluang $1-\alpha$ kita mulai dari verteks acak yang dipilih menurut distribusi v.

```math
P_\alpha=\alpha P+(1-\alpha)\mathbf1v,\qquad 0\leq\alpha\lt1.
```

$\mathbf1$ adalah vektor kolom semua satu, sehingga $\mathbf1v$ adalah matriks dengan baris-baris v. Damping berarti peredaman ketergantungan pada langkah sebelumnya. Prosedur ini terkait model PageRank klasik, bukan klaim mengenai sistem pencarian yang dipakai saat ini.

Untuk dua distribusi u,w, selisihnya memiliki jumlah komponen nol. Karena itu

```math
(u-w)P_\alpha=\alpha(u-w)P.
```

Untuk norma $\ell_1$ (jumlah nilai absolut komponen), matriks stochastic baris tidak memperbesar selisih:

```math
\begin{aligned}
\|(u-w)P\|_1
&\leq\sum_y|u_y-w_y|\sum_xp(y,x)\\
&=\|u-w\|_1.
\end{aligned}
```

Maka jarak setelah t langkah paling banyak $\alpha^t\|u-w\|_1$. Selain keunikan, ini membuktikan konvergensi menuju distribusi stasioner. Salah satu cara membangun distribusi tersebut adalah melalui deret:

```math
\pi=(1-\alpha)\sum_{k=0}^\infty\alpha^kvP^k.
```

Setiap suku vP^k adalah distribusi; bobot geometri nonnegatif menjumlah satu. Hubungan $\pi=\alpha\pi P+(1-\alpha)v$ mengikuti dengan menggeser indeks deret.

Rumus komponen stasioner yang benar selalu menggunakan probabilitas transisi yang telah ditetapkan:

```math
\pi_x=\sum_y \pi_y P_{\alpha,yx}.
```

Faktor 1/derajat keluar berlaku hanya untuk transisi graf seragam tanpa peredaman, tidak untuk bobot yang sudah diubah. Metode restart melalui simpul tambahan juga dapat memiliki dinamika berbeda dari teleportasi langsung; jangan menyamakannya tanpa memeriksa matriks.

## Latihan berjenjang

**1.** Jalan adil pada 0 sampai 6, mulai 2. Cari peluang mencapai 6 sebelum 0.

**2.** Pada 1, cari peluang mencapai 0 dahulu.

**3.** Jalan adil pada 0 sampai 10, mulai 9. Cari hitting probability ke 10.

**4.** Pada 3, mulai 0. Cari hitting probability ke 10.

**5.** Pada 3, mulai 10. Cari hitting probability ke 10.

**6.** p=0, mulai interior. Peluang mencapai batas atas?

**7.** p=1, mulai interior. Peluang mencapai batas atas?

**8.** p=2/3, T=3,i=1. Cari h_i.

**9.** Pada 8, i=2. Cari h_i.

**10.** p=1/3,T=3,i=1. Cari h_i.

**11.** Pada 10, i=2. Cari h_i.

**12.** Buktikan rekursi hitting probability melalui langkah pertama.

**13.** Jelaskan mengapa peluang serap hampir pasti pada jalan berhingga dengan p>0.

**14.** Jalan adil T=8,i=3. Cari ekspektasi waktu serap.

**15.** Jalan adil T=9,i=4. Cari ekspektasi waktu serap.

**16.** Pada 15, jika mulai di batas, cari mean waktu serap.

**17.** p=2/3,T=3,i=1. Cari mean waktu serap.

**18.** p=1/3,T=3,i=1. Cari mean waktu serap.

**19.** p=0,T=8,i=3. Cari mean waktu serap.

**20.** p=1,T=8,i=3. Cari mean waktu serap.

**21.** Untuk p=0.75, cari drift dan variansi langkah.

**22.** Untuk p=0.5, cari drift dan variansi langkah.

**23.** T=4,p=2/3,i=2. Hitung ekspektasi posisi akhir.

**24.** Pada 23, verifikasi identitas drift dan mean waktu serap.

**25.** Mengapa identitas ekspektasi posisi berhenti membutuhkan pembenaran pertukaran jumlah tak hingga?

**26.** Jalan adil tak berbatas dari i=2. Peluang akhirnya mencapai 0?

**27.** Pada 26, apakah mean waktu mencapai 0 berhingga?

**28.** Jalan tak berbatas p=1/4,q=3/4,i=3. Cari peluang akhirnya mencapai 0.

**29.** Pada 28, cari ekspektasi waktu mencapai 0.

**30.** Jalan tak berbatas p=3/4,q=1/4,i=3. Cari peluang akhirnya mencapai 0.

**31.** Pada 30, apakah ekspektasi waktu berhenti diperluas berhingga?

**32.** Pada jalan tak berbatas adil, gunakan batas atas buatan T=100,i=3. Beri batas bawah mean waktu mencapai 0.

**33.** Mengapa menaikkan T membuat waktu serap tidak menurun?

**34.** Jika p=0, i=4, cari waktu mencapai 0.

**35.** Jika p=1, i=4, apakah mencapai 0?

**36.** Dua simpul selalu bertukar. Tulis matriks transisi baris.

**37.** Pada 36, cari distribusi stasioner.

**38.** Dari simpul A pada 36, apa distribusi setelah tiga langkah?

**39.** Pada 36, apakah distribusi menuju stasioner dari A?

**40.** Matriks baris [[0.8,0.2],[0.4,0.6]]. Cari distribusi setelah satu langkah dari A.

**41.** Pada 40, cari distribusi stasioner.

**42.** Pada 40, dari distribusi (1/2,1/2) cari distribusi satu langkah.

**43.** Dua simpul selalu tetap di tempat. Cari semua distribusi stasioner.

**44.** Apa syarat baris untuk matriks transisi?

**45.** Mengapa simpul tanpa sisi keluar perlu aturan tambahan?

**46.** Pada 36, gunakan damping α=1/2 dengan v=(1/2,1/2). Tulis matriks baru.

**47.** Pada 46, cari distribusi stasioner.

**48.** Pada 46, mulai A. Cari distribusi setelah dua langkah.

**49.** Jika α=0, apa distribusi setelah satu langkah dari kondisi awal sembarang?

**50.** Jika dua distribusi awal berjarak norma 1 paling banyak 2 dan α=0.8, beri batas jarak setelah tiga langkah.

## Kunci latihan

**1.** $2/6=1/3$.

**2.** 2/3.

**3.** 9/10.

**4.** Nol.

**5.** 1.

**6.** Nol.

**7.** 1.

**8.** r=1/2; $(1-1/2)/(1-1/8)=4/7$.

**9.** $(1-1/4)/(1-1/8)=6/7$.

**10.** r=2; $(1-2)/(1-8)=1/7$.

**11.** $(1-4)/(1-8)=3/7$.

**12.** Kondisikan pada langkah pertama: dengan peluang p berangkat dari i+1, dengan q dari i−1. Hukum total memberi rekursi.

**13.** Setiap blok panjang T memiliki peluang setidaknya $p^T$ untuk mencapai batas jika belum diserap. Peluang belum berhenti setelah k blok paling banyak $(1-p^T)^k\to0$.

**14.** $3(8-3)=15$.

**15.** $4(9-4)=20$.

**16.** Nol.

**17.** $(3(4/7)-1)/(1/3)=15/7$.

**18.** $(3(1/7)-1)/(-1/3)=12/7$.

**19.** 3.

**20.** 5.

**21.** Drift 0.5, variansi $4(0.75)(0.25)=0.75$.

**22.** Drift nol, variansi 1.

**23.** $4(4/5)=16/5$.

**24.** $2+(1/3)(18/5)=16/5$.

**25.** Pertukaran jumlah bertanda membutuhkan integrabilitas absolut atau pembenaran lain. Di jalan berhingga jumlah ekspektasi absolut dibatasi E[τ], yang sudah terbukti berhingga.

**26.** 1.

**27.** Tidak, $E[\tau_0]\geq2(T-2)$ untuk semua T\gt2.

**28.** 1, drift menuju 0.

**29.** $3/(3/4-1/4)=6$.

**30.** $(1/3)^3=1/27$.

**31.** Tidak; peluang tidak berhenti 26/27.

**32.** $3(100-3)=291$.

**33.** Mencapai batas yang lebih tinggi tidak mungkin sebelum melewati batas yang lebih rendah. Minimum waktu menuju 0 atau batas atas karenanya tidak menurun.

**34.** 4.

**35.** Tidak.

**36.** Baris pertama (0,1), baris kedua (1,0).

**37.** (1/2,1/2).

**38.** (0,1).

**39.** Tidak, distribusi bergantian.

**40.** (0.8,0.2).

**41.** a=0.8a+0.4(1-a), jadi a=2/3; π=(2/3,1/3).

**42.** $(0.5(0.8)+0.5(0.4),0.5(0.2)+0.5(0.6))=(0.6,0.4)$.

**43.** Semua (a,1−a) dengan a∈[0,1].

**44.** Entri nonnegatif dan jumlah setiap baris 1.

**45.** Tanpa transisi keluar, jumlah baris nol. Perlu aturan transisi yang menormalisasi baris.

**46.** Baris pertama (1/4,3/4), baris kedua (3/4,1/4).

**47.** (1/2,1/2).

**48.** Setelah satu langkah (1/4,3/4). Setelah dua langkah $(1/16+9/16,3/16+3/16)=(5/8,3/8)$.

**49.** v, tidak bergantung pada awal.

**50.** $2(0.8)^3=1.024$.

## Evaluasi mandiri

**E1.** Jalan adil pada 0 sampai 12, mulai 5. Cari peluang mencapai 12 sebelum 0 dan mean waktu serap.

**E2.** Jalan bias p=3/4, T=3,i=1. Cari hitting probability dan mean waktu serap.

**E3.** Buktikan solusi adil e_i=i(T−i) melalui substitusi dan keunikan.

**E4.** Untuk jalan berhingga p=0.4,T=5, beri batas peluang belum diserap setelah 20 langkah melalui blok langkah ke kanan.

**E5.** Buktikan jalan adil tak berbatas dari i>0 mencapai nol hampir pasti tetapi ekspektasi waktu tak hingga.

**E6.** Jalan tak berbatas p=2/5, q=3/5 dari i=7. Cari peluang dan mean waktu mencapai 0.

**E7.** Jalan tak berbatas p=2/3,q=1/3,i=4. Cari peluang mencapai 0, serta jelaskan ekspektasi waktu berhenti diperluas.

**E8.** Transisi graf dua simpul A dan B, dari A ke B 1/4 dan dari B ke A 3/4; sisa probabilitas bertahan. Cari matriks dan distribusi stasioner.

**E9.** Jelaskan contoh distribusi stasioner unik tetapi tidak ada konvergensi dari kondisi awal tertentu.

**E10.** Dengan α=0.9, beri batas jarak norma 1 antara dua distribusi awal setelah k langkah dan jelaskan mengapa damping memastikan konvergensi.

## Pembahasan evaluasi

**E1.** h=5/12, mean $5(12-5)=35$.

**E2.** r=1/3. $h_1=(1-1/3)/(1-1/27)=9/13$. Mean $(3(9/13)-1)/(1/2)=28/13$.

**E3.** Substitusi $(i+1)(T-i-1)$ dan $(i-1)(T-i+1)$ ke rata-rata memberi $i(T-i)-1$, sehingga rekursi benar. Selisih dua solusi mempunyai beda pertama konstan; kondisi batas nol membuat seluruh selisih nol.

**E4.** Empat blok panjang lima; peluang belum serap paling banyak $(1-0.4^5)^4$.

**E5.** Untuk setiap T>i, peluang mencapai 0 sebelum T adalah $1-i/T$, sehingga peluang akhirnya mencapai 0 paling sedikit angka yang menuju 1. Waktu menuju 0 paling sedikit waktu serap berbatas; mean berbatas $i(T-i)$ tumbuh tanpa batas. Maka terminasi hampir pasti namun E[τ]=∞.

**E6.** Drift negatif, peluang satu, mean $7/(3/5-2/5)=35$.

**E7.** Peluang $(1/2)^4=1/16$. Dengan peluang 15/16 proses tidak pernah mencapai nol, sehingga waktu diperluas berekspektasi tak hingga.

**E8.** Baris matriks (3/4,1/4) dan (3/4,1/4). Setiap distribusi menjadi (3/4,1/4) setelah satu langkah; distribusi tersebut stasioner unik.

**E9.** Matriks pertukaran [[0,1],[1,0]] hanya mempunyai distribusi stasioner (1/2,1/2), tetapi dari A distribusi bergantian antara dua massa titik. Penyebab kegagalan konvergensi adalah periodisitas.

**E10.** Jarak awal maksimal 2. Setiap langkah teredam mengalikan batas jarak dengan α; maka jarak setelah k langkah paling banyak $2(0.9)^k$. Ini menuju nol. Distribusi stasioner dapat dibangun dari deret geometri vP^j, dan kontraksi membuktikan bahwa setiap kondisi awal mendekatinya serta tidak ada dua distribusi stasioner berbeda.

## Sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, revisi 18 Mei 2015, Bab 20 §§20.1–20.2, hlm. 839–853 dan keluarga soal hlm. 854–864. [PDF resmi MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf). Contoh partikel dan graf baru menghindari konteks taruhan. Bukti pertukaran jumlah berhenti menggunakan E[τ] berhingga pada kasus batas hingga, bukan hanya posisi akhir terbatas (catatan kehati-hatian hlm. 842). Formula aliran stasioner menggunakan bobot transisi nyata setelah restart, bukan otomatis 1/derajat keluar seperti notasi yang perlu dikoreksi sekitar hlm. 853. Semua latihan disusun orisinal.
