# Bab 8.3 A — Pohon, spanning tree dan struktur planar

Menghubungkan banyak simpul memerlukan sisi, tetapi tidak semua sisi dibutuhkan untuk mempertahankan keterhubungan. Pohon memberikan bentuk keterhubungan tanpa siklus.

Bagian kedua bab membatasi bagaimana graf dapat digambar di bidang. Walaupun sebuah graf dapat digambar dengan banyak garis berpotongan, kita akan mencari tahu apakah ia memiliki *suatu* gambar tanpa perpotongan sisi.

## RDI08.23 — Pohon, hutan dan spanning tree

Pohon (*tree*) adalah graf sederhana tak berarah tidak kosong yang terhubung dan tidak memiliki siklus. Hutan (*forest*) ialah graf tak berarah tanpa siklus; setiap komponen tidak kosong adalah pohon. Hutan boleh kosong.

Pohon satu simpul mempunyai nol sisi. Definisi ini sengaja membedakan pohon dari graf tanpa simpul.

**Karakterisasi melalui path.** Dalam pohon, setiap pasangan simpul berbeda mempunyai tepat satu path. Keterhubungan menjamin setidaknya satu. Jika terdapat dua path berbeda, ikuti dari ujung awal sampai pertama kali keduanya berpisah, kemudian sampai keduanya bertemu kembali (pilih bagian terpendek yang kembali ke path lain). Dua bagian yang tidak mempunyai simpul internal bersama membentuk siklus. Kontradiksi.

Sebaliknya, graf tidak kosong dengan tepat satu path antara setiap pasangan berbeda terhubung. Bila ada siklus, di antara dua simpul pada siklus ada dua path mengikuti dua arah, kontradiksi. Maka graf itu pohon.

**Daun pohon.** Simpul derajat satu disebut leaf (daun). Pohon dengan minimal dua simpul mempunyai minimal dua daun.

Pilih path terpanjang (ada karena graf berhingga). Kedua ujungnya tidak dapat memiliki tetangga di luar path, karena path dapat diperpanjang. Mereka juga tidak memiliki tetangga lain pada path selain simpul langsung di sampingnya, karena sisi tambahan akan membentuk siklus. Jadi derajat kedua ujung tepat satu.

**Jumlah sisi.** Pohon dengan $n$ simpul mempunyai $n-1$ sisi. Induksi: untuk $n=1$, nol sisi. Untuk $n\ge2$, hapus satu daun beserta satu sisinya. Graf tersisa tetap terhubung: path antara dua simpul tersisa tidak dapat melewati daun sebagai simpul internal karena daun hanya punya satu sisi. Tidak ada siklus baru. Jadi pohon dengan $n-1$ simpul dan $n-2$ sisi menurut induksi. Tambahkan sisi daun kembali; total $n-1$.

Untuk hutan dengan $n$ simpul dan $c$ komponen, jumlahkan rumus pada komponen:

```math
m=\sum_{i=1}^{c}(n_i-1)=n-c.
```

Jika graf terhubung dengan $n\ge1$ dan $n-1$ sisi mempunyai siklus, hapus satu sisi siklus. Graf tetap terhubung tetapi hanya mempunyai $n-2$ sisi, melanggar batas keterhubungan. Maka graf terhubung dengan $n-1$ sisi adalah pohon. Sebaliknya, jika graf asiklik memiliki $n-1$ sisi dan $n\ge1$, rumus hutan memberi $c=1$, jadi pohon.

**Spanning tree** berarti pohon perentang: subgraf yang memuat seluruh simpul awal dan merupakan pohon.

Setiap graf berhingga terhubung tidak kosong memiliki spanning tree. Hapus sisi pada siklus satu demi satu. Keterhubungan dipertahankan dan jumlah sisi berkurang, sehingga pada akhirnya tidak ada siklus. Simpul tetap sama; hasil adalah pohon perentang.

Konstruksi alternatif: mulai dari satu simpul, tambahkan sisi yang menghubungkan simpul yang sudah dicapai dengan simpul baru. Selama belum mencakup semua simpul, keterhubungan menjamin sisi semacam ini. Setiap penambahan membawa satu simpul baru sehingga tidak menciptakan siklus. Setelah semua tercapai, hasil pohon.

Contoh persegi $a-b-c-d-a$ dengan diagonal $a-c$. Hapus diagonal, kemudian hapus $d-a$. Sisa $a-b-c-d$ merupakan spanning tree. Pilihan lain $\{ab,ac,ad\}$ juga spanning tree. Spanning tree bukan struktur unik secara umum.

Menambahkan satu sisi yang bukan bagian pohon menciptakan tepat satu siklus: sisi itu bersama path unik antara ujungnya. Jika terdapat siklus lain, harus memuat sisi baru (pohon awal asiklik), yang menyiratkan path alternatif dalam pohon. Ini tidak mungkin.

## RDI08.24 — Minimum spanning tree dan cut exchange

Pada graf terhubung, berikan bobot real pada setiap sisi. Bobot dapat menyatakan biaya atau nilai lain yang ingin diminimalkan. Bobot negatif juga boleh secara matematis; jumlah sisi setiap spanning tree sama.

*Minimum spanning tree* (MST) adalah spanning tree yang meminimalkan jumlah bobot sisi. Karena hanya terdapat berhingga subset sisi dan sedikitnya satu spanning tree, minimum dicapai. Tidak harus unik jika ada bobot seri.

Cut (potongan) adalah partisi simpul menjadi bagian tak kosong $S$ dan $V\setminus S$. Sebuah sisi melintasi cut jika ujungnya berada di bagian berbeda.

**Lemma pertukaran cut.** Biarkan $A$ menjadi kumpulan sisi yang termuat dalam suatu MST, dan cut yang tidak dilintasi sisi manapun dari $A$. Jika $e$ adalah sisi berbobot minimum di antara semua sisi yang melintasi cut, maka $A\cup\{e\}$ juga termuat dalam suatu MST.

Bukti: pilih MST $T$ dengan $A\subseteq T$. Jika $e\in T$, selesai. Jika tidak, tambahkan $e$. Siklus unik terbentuk. Karena $e$ melintasi cut, path lama dalam $T$ antara ujung $e$ harus melintasi cut sedikitnya sekali; pilih sisi $f$ pada path yang melintasi. Karena cut tidak dilintasi sisi $A$, $f\notin A$.

Hapus $f$. Siklus tunggal hilang, graf tetap terhubung. Jadi $T'=T+e-f$ spanning tree dan tetap memuat $A$ serta $e$. Karena $e$ berbobot minimum melintasi cut, $w(e)\le w(f)$.

```math
w(T')=w(T)+w(e)-w(f)\le w(T).
```

Tetapi $T$ minimum, jadi $T'$ juga MST. Sisi $e$ disebut pilihan aman (*safe edge*) bagi himpunan $A$.

**Algoritme Prim.** Mulai satu simpul, pilih sisi teringan yang menghubungkan simpul yang sudah berada dalam pohon ke simpul luar. Cut ini tidak dilintasi sisi pohon lama. Lemma menjamin pilihan aman. Ulangi sampai semua simpul tercakup. Induksi dari $A=\varnothing$ memastikan setiap langkah dapat diperluas menjadi MST. Hasil akhir sudah spanning tree, jadi MST.

**Algoritme Kruskal.** Urutkan sisi dari bobot kecil ke besar, termasuk bobot negatif. Ambil sisi jika ujungnya berada pada komponen hutan terpilih berbeda, abaikan jika akan menutup siklus. Ketika memilih sisi $e$, ambil cut berupa komponen hutan yang mengandung salah satu ujung. Tidak ada sisi terpilih melintasi cut. Setiap sisi melintasi cut yang lebih ringan daripada $e$ seharusnya sudah diproses. Bila pernah diabaikan karena kedua ujung sudah satu komponen, mereka tidak mungkin berada pada komponen berbeda sekarang (komponen hanya bergabung). Maka tidak ada sisi lebih ringan melintasi cut; $e$ aman. Ketika semua sisi diproses, hutan terhubung karena graf awal terhubung, sehingga hasil MST.

Contoh lima simpul $a,b,c,d,e$ dengan bobot:

- $ab=2$, $ac=4$, $bc=1$,
- $bd=6$, $cd=3$,
- $ce=7$, $de=2$, $be=5$.

Kruskal memilih $bc$ (1), $ab$ (2), $de$ (2), $cd$ (3). Empat sisi menghubungkan semua simpul, berat total 8. Sisi $ac$ akan membentuk siklus dalam komponen $\{a,b,c\}$ jika dipilih sebelum komponen lain digabung. Prim dari $e$ memilih $ed$ (2), $dc$ (3), $cb$ (1), $ba$ (2). Hasil sama, urutan berbeda.

**Batas.** MST meminimalkan jumlah bobot semua sisi pohon. Ia bukan jaminan path terpendek antara setiap pasangan simpul. Misalnya segitiga $ab=2,bc=2,ac=3$. MST memakai $ab,bc$ dengan total 4. Namun jarak bobot dari $a$ ke $c$ dalam MST adalah 4, lebih besar daripada sisi langsung berbobot 3 pada graf asal.

## RDI08.25 — Embedding planar dan rumus Euler

Graf planar adalah graf yang memiliki gambar pada bidang sehingga sisi hanya bertemu di ujung bersama. Suatu gambar tertentu tanpa perpotongan selain ujung adalah *plane embedding* (penanaman bidang).

Planar adalah sifat keberadaan. Gambar dengan garis silang tidak membuktikan graf nonplanar; mungkin ada gambar lain yang tidak silang.

Sisi pada embedding dapat berupa kurva sederhana, bukan harus garis lurus. Simpul ditempatkan pada titik berbeda. Muka (*face*) ialah daerah terhubung dalam bidang setelah titik dan kurva embedding dikeluarkan. Daerah tak terbatas di luar juga dihitung sebagai satu muka.

Contoh segitiga: $v=3,e=3,f=2$ (dalam dan luar). Path empat simpul: $v=4,e=3,f=1$; pohon tidak melingkupi daerah tertutup.

Satu sisi yang terletak pada siklus membatasi dua muka berbeda, sedangkan bridge dapat memiliki muka sama pada kedua sisinya. Walk perbatasan muka dapat mengulang simpul dan bridge; tidak semua muka dibatasi siklus sederhana. Misalnya satu sisi menonjol dari segitiga ke luar: perbatasan muka luar mengikuti sisi itu pergi dan kembali.

**Rumus Euler**, untuk embedding planar graf terhubung tidak kosong:

```math
v-e+f=2.
```

Bukti: hapus sisi yang terletak pada siklus. Keterhubungan dipertahankan. Pada embedding bidang, sisi dalam suatu siklus memiliki dua sisi yang berada pada daerah berbeda: kurva siklus sederhana memisahkan bidang menjadi bagian dalam dan luar (fakta pemisahan kurva Jordan). Penghapusan sisi tersebut menggabungkan tepat dua muka, sehingga $e$ dan $f$ masing-masing turun satu. Nilai $v-e+f$ tetap.

Ulangi sampai tersisa spanning tree. Pohon mempunyai $e=v-1$ dan satu muka. Fakta satu muka dapat dilihat dengan membangun pohon dari satu titik melalui penambahan daun: kurva menempel pada struktur lama hanya di satu ujung dan tidak menutup daerah baru. Jadi untuk pohon, $v-(v-1)+1=2$. Nilai konstan, sehingga juga dua pada graf awal.

Bila embedding geometris graf tidak terhubung memiliki $c$ komponen, gunakan rumus

```math
v-e+f=1+c.
```

Satu cara melihatnya: tambahkan $c-1$ kurva sisi tanpa persilangan yang menghubungkan komponen, masing-masing melalui suatu muka yang berdekatan dengan dua komponen. Setiap sisi baru berupa bridge, tidak membelah muka. Kita dapat mengulang karena setiap komponen terletak di bidang dan graf yang belum terhubung memiliki muka yang berbatasan dengan dua komponen (termasuk muka luar atau muka yang mengandung komponen bersarang). Hasil terhubung memenuhi Euler dengan $e+c-1$ sisi dan jumlah muka sama.

Jika menghitung muka setiap komponen sebagai embedding tersendiri, termasuk luar tersendiri, jumlahnya $F_{\text{komp}}$, maka berdasarkan Euler tiap komponen:

```math
v-e+F_{\text{komp}}=2c.
```

Dua konvensi berbeda, karena muka luar atau daerah bersarang saat digabung dihitung berbeda. Contoh dua segitiga terpisah: $v=6,e=6$, muka geometris $f=3$, jumlah muka per komponen $F_{\text{komp}}=4$. Kedua rumus menghasilkan nilai benar sesuai konvensi.

## RDI08.26 — Derajat muka dan batas planar

Derajat muka menghitung banyak kemunculan sisi pada perbatasannya. Setiap sisi mempunyai dua sisi geometris; jika keduanya berbatasan dengan muka sama, keduanya tetap dihitung. Maka untuk embedding planar graf terhubung:

```math
\sum_{\text{muka }F}\deg(F)=2e.
```

Seperti lemma jabat tangan, ini penghitungan ganda. Objek yang dihitung adalah sisi-sisi muka, bukan simpul.

Untuk graf terhubung sederhana dengan $v\ge3$, setiap muka mempunyai derajat minimal tiga. Mengapa? Derajat satu membutuhkan loop. Derajat dua membutuhkan dua sisi paralel atau satu sisi dilintasi pergi-pulang tanpa bagian perbatasan lain; kasus terakhir hanya dapat menjadi seluruh walk batas muka jika kedua ujung sisi tidak memiliki sisi lain, sehingga graf terhubung hanya dua simpul. Pengecualian itu telah dikeluarkan oleh $v\ge3$.

Jadi $2e\ge3f$. Euler memberi $f=2-v+e$. Substitusi:

```math
2e\ge3(2-v+e)\quad\Longrightarrow\quad e\le3v-6.
```

Untuk $K_5$, $v=5,e=10$; batas planar memberi $e\le9$. Kontradiksi, jadi tidak planar.

Jika graf sederhana terhubung juga tidak mempunyai segitiga, dengan $v\ge3$, setiap muka memiliki derajat minimal empat. Muka derajat tiga mesti berupa segitiga: tanpa loop, walk tertutup tiga tidak dapat mengulang simpul internal. Maka $2e\ge4f$, dan Euler memberi

```math
2e\ge4(2-v+e)\quad\Longrightarrow\quad e\le2v-4.
```

Pada graf bipartit, khususnya, semua siklus genap sehingga tidak ada segitiga. $K_{3,3}$ memiliki $v=6,e=9$, melampaui batas 8, jadi nonplanar. Batas umum $3v-6=12$ tidak mendeteksi kasus ini; struktur tambahan diperlukan.

Kedua ketidaksamaan hanya syarat perlu. Contoh graf nonplanar $K_{3,3}$ dengan satu daun tambahan memiliki $v=7,e=10$, memenuhi $e\le2v-4=10$, tetapi tetap nonplanar karena subgraf $K_{3,3}$ ada. Maka memenuhi batas jumlah sisi tidak membuktikan graf planar.

Pada graf planar terhubung dengan $v\ge3$, rata-rata derajat simpul $2e/v\le6-12/v<6$. Ada simpul berderajat paling banyak lima, sebab jika semua minimal enam, rata-rata minimal enam. Untuk komponen dengan satu atau dua simpul, sifat itu juga langsung benar. Akibatnya setiap graf planar tak kosong memiliki simpul derajat paling banyak lima.

Pada graf planar bebas segitiga, argumen serupa memberi rata-rata kurang dari empat (untuk komponen dengan minimal tiga simpul), sehingga ada simpul derajat maksimal tiga.

## RDI08.27 — Teorema lima warna dan batas

Kita buktikan setiap graf planar sederhana dapat diwarnai dengan paling banyak lima warna. Teorema empat warna yang lebih kuat juga benar, tetapi pembuktiannya berbeda dan bukan bagian bab ini.

Induksi terhadap jumlah simpul. Graf kosong mudah. Untuk graf planar tidak kosong, pilih simpul $v$ berderajat paling banyak lima dari batas sebelumnya. Hapus $v$; graf tersisa planar.

Jika derajat $v\le4$, induksi mewarnai graf tersisa dengan lima warna. Paling banyak empat warna digunakan oleh tetangga $v$, sehingga satu warna tersedia.

Jika derajat $v=5$, ada lima tetangga. Mereka tidak dapat semuanya saling bertetangga, sebab itu membentuk $K_5$, subgraf nonplanar. Pilih dua tetangga $x,y$ yang tidak bertetangga.

Kontraksikan sisi $vx$ dan $vy$ untuk menggabungkan tiga simpul menjadi satu simpul $z$. Kontraksi sisi pada embedding planar dapat dilakukan dengan menyusutkan kurva sisi dan merapatkan ujungnya tanpa persilangan baru; bila terbentuk loop atau sisi ganda, hapus loop dan gabungkan sisi paralel, menghasilkan graf sederhana planar. Jumlah simpul turun dua.

Menurut induksi, graf terkontraksi dapat diwarnai lima warna. Pulihkan $x,y$ (tetapi belum $v$) dengan warna sama yaitu warna $z$. Ini sah karena $x,y$ tidak bertetangga; setiap tetangga mereka sebelumnya merupakan tetangga $z$ atau salah satu simpul yang dipulihkan, dan semua sisi luar tetap terwakili dalam graf kontraksi. Tiga tetangga $v$ lainnya dapat memakai maksimal tiga warna lain. Jadi lima tetangga $v$ memakai paling banyak empat warna, sehingga ada warna tersisa untuk $v$.

Bukti selesai.

Kontraksi di sini digunakan untuk menghasilkan konfigurasi warna yang kita inginkan. Pewarnaan sembarang hasil induksi awal pada graf tanpa $v$ mungkin menggunakan kelima warna pada lima tetangga; kita tidak langsung dapat memilih warna keenam. Trik penggabungan tetangga memaksa dua warna sama.

Untuk graf planar tanpa segitiga, sifat derajat minimum paling banyak tiga berlaku pada setiap subgraf karena penghapusan simpul tidak menciptakan segitiga dan mempertahankan planarity. Induksi hapus simpul berderajat maksimal tiga, warnai sisa empat warna, kembalikan simpul dengan warna bebas. Ini memberi batas empat warna dengan bukti mudah; hasil tiga warna yang lebih kuat untuk graf planar bebas segitiga memerlukan teorema lain dan tidak dibuktikan di sini.

## RDI08.28 — Polihedron regular, minor dan subdivision

Pada polihedron cembung, simpul dan rusuk membentuk graf planar; bayangkan memproyeksikan permukaan ke bidang setelah memilih satu muka sebagai luar. Muka polihedron, termasuk yang menjadi luar, sesuai dengan muka embedding. Euler berlaku.

Untuk polihedron regular cembung, setiap muka poligon regular yang sama, dengan $p$ sisi; setiap simpul memiliki tepat $q$ rusuk. Maka $p,q\ge3$, dan penghitungan ganda memberi

```math
pf=2e,\qquad qv=2e.
```

Masukkan ke Euler:

```math
\frac{2e}{q}-e+\frac{2e}{p}=2,
```

sehingga

```math
\frac1p+\frac1q=\frac12+\frac1e>\frac12.
```

Jika $p\ge6$, $1/p\le1/6$ dan $1/q\le1/3$, jumlah maksimal $1/2$, mustahil. Jadi $p=3,4,5$.

- Jika $p=3$, perlu $1/q>1/6$, sehingga $q=3,4,5$.
- Jika $p=4$, perlu $1/q>1/4$, sehingga $q=3$.
- Jika $p=5$, perlu $1/q>3/10$, sehingga $q=3$.

Terdapat lima kemungkinan. Hitung $e=1/(1/p+1/q-1/2)$, lalu $v=2e/q$, $f=2e/p$:

| Bentuk | p | q | v | e | f |
| --- | --- | --- | --- | --- | --- |
| Tetrahedron | 3 | 3 | 4 | 6 | 4 |
| Oktahedron | 3 | 4 | 6 | 12 | 8 |
| Ikosahedron | 3 | 5 | 12 | 30 | 20 |
| Kubus | 4 | 3 | 8 | 12 | 6 |
| Dodekahedron | 5 | 3 | 20 | 30 | 12 |

Perhitungan membuktikan hanya lima kemungkinan parameter kombinatorial. Keberadaan bentuk regular geometris juga perlu konstruksi masing-masing (kelima bentuk klasik memang ada; bab ini tidak membuktikan konstruksi lengkap atau keunikan geometrisnya).

Sekarang dua cara mengenali hambatan planarity.

*Subdivision* (subdivisi sisi) mengganti suatu sisi dengan path yang mungkin memiliki simpul baru internal. Mengganti rusuk dalam embedding planar oleh potongan-potongan tetap planar. Sebaliknya jika subdivisi planar, simpul internal derajat dua yang ditambahkan dapat dihapus dan kurva disambung kembali, sehingga graf awal planar.

*Minor* graf diperoleh melalui penghapusan simpul atau sisi dan kontraksi sisi, dengan loop dan sisi paralel disederhanakan bila menggunakan graf sederhana. Semua operasi itu mempertahankan planarity. Jadi jika graf mempunyai minor nonplanar, ia sendiri nonplanar.

Dua teorema karakterisasi terkenal:
- Teorema Kuratowski: graf berhingga sederhana planar jika dan hanya jika tidak mengandung subgraf yang merupakan subdivisi $K_5$ atau $K_{3,3}$.
- Teorema Wagner: graf berhingga sederhana planar jika dan hanya jika tidak memiliki minor isomorfik dengan $K_5$ atau $K_{3,3}$.

Arah bahwa hambatan tersebut membuat nonplanar mengikuti operasi yang mempertahankan planarity dan nonplanarity $K_5,K_{3,3}$ yang sudah kita buktikan. Arah bahwa setiap graf nonplanar pasti memiliki hambatan semacam itu adalah hasil yang lebih dalam dan tidak dibuktikan di sini.

Contoh: ganti setiap sisi $K_{3,3}$ dengan path panjang dua yang memiliki simpul tengah berbeda. Graf baru memiliki $v=6+9=15$, $e=18$, memenuhi kedua batas jumlah sisi planar (bahkan batas bipartit karena graf subdivisi masih bipartit dengan simpul lama di satu bagian, simpul baru di lain). Namun menghapus titik subdivisi dengan menyambung kurva akan menghasilkan embedding $K_{3,3}$ jika embedding baru ada. Kontradiksi. Hambatan struktural lebih kuat daripada penghitungan derajat saja.

## Latihan bertahap

1. Pohon 15 simpul memiliki berapa sisi?
2. Hutan 20 simpul, 6 komponen memiliki berapa sisi?
3. Hutan 11 simpul, 7 sisi memiliki berapa komponen?
4. Apakah graf terhubung 7 simpul, 6 sisi pasti pohon?
5. Apakah graf tak terhubung 7 simpul, 6 sisi pasti hutan?
6. Berapa paling sedikit daun pohon berukuran minimal dua?
7. Berapa daun bintang dengan enam simpul?
8. Mengapa pohon tidak memiliki dua path berbeda antara simpul yang sama?
9. Menambah satu sisi nonpohon ke pohon menghasilkan berapa siklus sederhana?
10. Pada $C_6$, hapus berapa sisi agar memperoleh spanning tree?
11. Apakah graf tidak terhubung dapat memiliki spanning tree?
12. Jika graf terhubung memiliki 17 simpul, 23 sisi, berapa sisi harus dibuang untuk mendapat spanning tree?
13. Segitiga dengan bobot $ab=3,bc=1,ca=2$: tentukan MST.
14. Segitiga semua bobot 2: berapa MST berbeda?
15. Segitiga bobot $-4,-2,5$: berapa bobot MST?
16. Pada graf latihan 13, Prim mulai dari $a$. Apa urutan sisi terpilih?
17. Mengapa sebuah cut tidak boleh dilintasi sisi lama $A$ dalam lemma pertukaran?
18. Apa yang terjadi jika Kruskal memilih sisi yang ujungnya berada dalam satu komponen hutan?
19. Apakah MST selalu memberi shortest path bagi semua pasangan?
20. Mengapa setiap graf terhubung berbobot real berhingga memiliki MST?
21. Pada embedding segitiga, tentukan $v,e,f$ dan nilai Euler.
22. Pada embedding $P_7$, berapa muka?
23. Pada embedding terhubung dengan $v=8,e=12$, berapa muka?
24. Pada embedding terhubung dengan $v=10,f=7$, berapa sisi?
25. Dua segitiga terpisah dalam bidang memiliki berapa muka geometris?
26. Tiga pohon terpisah dalam bidang memiliki berapa muka geometris?
27. Graf planar dengan $v=12,e=14$ dan $c=2$ memiliki berapa muka geometris?
28. Mengapa bridge dihitung dua kali jika muka yang sama ada di kedua sisinya?
29. Untuk $v=8$ planar terhubung sederhana, berapa batas atas $e$?
30. Untuk $v=8$ planar bipartit terhubung sederhana, berapa batas atas $e$?
31. Gunakan batas planar untuk menunjukkan $K_6$ nonplanar.
32. Gunakan batas bipartit planar untuk menunjukkan $K_{4,4}$ nonplanar.
33. Apakah graf yang mempunyai 10 simpul, 15 sisi otomatis planar?
34. Apakah graf planar sederhana tidak kosong dapat memiliki semua derajat minimal enam?
35. Buktikan setiap graf planar sederhana terhubung dengan $v\ge3$ memiliki rata-rata derajat kurang dari enam.
36. Jika graf planar bebas segitiga memiliki $v=10,e=16$, berapa rata-rata derajat?
37. Jelaskan mengapa tetangga simpul berderajat lima pada graf planar tidak membentuk clique lima.
38. Dalam induksi lima warna, jika simpul berderajat tiga dihapus, berapa maksimal warna terlarang ketika dikembalikan?
39. Mengapa dua tetangga yang digabung untuk bukti lima warna harus tidak bertetangga?
40. Apakah teorema lima warna membuktikan teorema empat warna?
41. Untuk polihedron regular dengan $p=q=3$, hitung $v,e,f$.
42. Untuk $p=4,q=3$, hitung $v,e,f$.
43. Dapatkah polihedron regular cembung memiliki $p=q=4$?
44. Dapatkah $p=6,q=3$?
45. Untuk $p=3,q=5$, hitung $v,e,f$.
46. Mengapa menambahkan simpul subdivisi pada sisi tidak membuat graf nonplanar menjadi planar?
47. Apakah penghapusan sisi pada graf planar dapat membuat nonplanar?
48. Apakah kontraksi sisi pada graf planar dapat membuat nonplanar?
49. Sebut teorema karakterisasi minor dan teorema subdivisi.
50. Berikan graf nonplanar yang memenuhi batas $e\le3v-6$.

## Pembahasan latihan

**1.** $15-1=14$.

**2.** $20-6=14$.

**3.** $c=11-7=4$.

**4.** Ya, keterhubungan dengan $n-1$ sisi merupakan karakterisasi pohon.

**5.** Tidak. Bila hutan dengan 7 simpul dan 6 sisi, rumus $m=n-c$ memberi $c=1$, bertentangan dengan tidak terhubung.

**6.** Dua, ujung path terpanjang.

**7.** Lima daun; simpul tengah berderajat lima.

**8.** Dua path berbeda memiliki bagian terpisah yang bertemu lagi, membentuk siklus. Pohon asiklik.

**9.** Tepat satu, sisi baru bersama path unik antara ujungnya.

**10.** Satu. Sisa path enam simpul.

**11.** Tidak, subgraf tidak dapat menyambungkan dua komponen yang semula terpisah.

**12.** Spanning tree memerlukan 16 sisi, jadi hapus $23-16=7$.

**13.** Sisi $bc,ca$; bobot $1+2=3$.

**14.** Tiga. Setiap pilihan dua sisi menghubungkan tiga simpul dan berbiaya empat.

**15.** $-4+(-2)=-6$.

**16.** Pilih $ac$ (2), kemudian $cb$ (1).

**17.** Agar sisi siklus yang dipertukarkan di cut bukan anggota $A$. Jika anggota $A$ terhapus, jaminan bahwa MST baru memuat $A$ tidak terpelihara.

**18.** Sisi itu bersama path dalam komponen membentuk siklus; Kruskal harus mengabaikannya.

**19.** Tidak. Segitiga bobot 2,2,3 memiliki MST dua sisi 2, tetapi jarak ujung yang tidak terhubung langsung menjadi 4, padahal ada sisi bobot 3 pada graf asal.

**20.** Ada sedikitnya satu spanning tree, dan hanya berhingga banyak kandidat sehingga himpunan bobotnya memiliki minimum.

**21.** $v=3,e=3,f=2$, sehingga $v-e+f=2$.

**22.** Satu. Pohon tidak membentuk muka tertutup.

**23.** $f=2-v+e=6$.

**24.** $e=v+f-2=15$.

**25.** Tiga: dua interior dan satu luar bersama.

**26.** Satu. Tidak ada siklus membatasi muka baru, atau rumus $v-e+f=1+3$ bersama $v-e=3$ memberi $f=1$.

**27.** $f=1+c-v+e=3-12+14=5$.

**28.** Derajat muka menghitung setiap sisi geometris dari rusuk; bridge mempunyai dua sisi geometris walau muka yang berbatasan sama.

**29.** $3(8)-6=18$.

**30.** $2(8)-4=12$.

**31.** $K_6$ memiliki 15 sisi, melampaui $3(6)-6=12$.

**32.** $K_{4,4}$ memiliki 16 sisi, melampaui $2(8)-4=12$.

**33.** Tidak. Batas sisi perlu, bukan cukup. Contoh tambahkan empat daun ke $K_{3,3}$ dan dua sisi baru antara daun (tetap graf sederhana). Hasil berisi 10 simpul, $9+4+2=15$ sisi, dan subgraf nonplanar.

**34.** Tidak, terdapat simpul derajat maksimal lima.

**35.** $\overline d=2e/v\le2(3v-6)/v=6-12/v<6$.

**36.** $32/10=3{,}2$.

**37.** Jika ya, lima tetangga membentuk subgraf $K_5$, nonplanar. Subgraf graf planar wajib planar.

**38.** Tiga, satu untuk setiap tetangga paling banyak.

**39.** Setelah pemulihan, kedua tetangga diberi warna sama. Ini hanya sah bila tidak ada sisi antara mereka.

**40.** Tidak. Ia membuktikan batas lima, tetapi belum menyingkirkan kemungkinan perlu lima. Teorema empat lebih kuat.

**41.** $e=1/(1/3+1/3-1/2)=6$, $v=4,f=4$.

**42.** $e=1/(1/4+1/3-1/2)=12$, $v=8,f=6$.

**43.** Tidak, jumlah kebalikan $1/4+1/4=1/2$, harus lebih besar.

**44.** Tidak, $1/6+1/3=1/2$.

**45.** $e=1/(1/3+1/5-1/2)=30$, $v=12,f=20$.

**46.** Jika subdivisi dapat digambar planar, simpul internal baru dapat disingkirkan dan kurva disambungkan, memberikan embedding graf awal. Ini kontradiksi.

**47.** Tidak. Hapus kurvanya dari embedding lama.

**48.** Tidak. Susutkan sisi dalam embedding tanpa persilangan baru, lalu sederhanakan loop dan sisi paralel.

**49.** Wagner untuk minor; Kuratowski untuk subgraf yang berupa subdivisi.

**50.** $K_{3,3}$ sendiri memiliki $v=6,e=9$, memenuhi $9\le12$ tetapi tidak planar menurut batas bebas segitiga.

## Evaluasi mandiri

Kerjakan semua pembuktian dengan asumsi yang disebutkan. Empat poin per soal; target 32 dari 40.

1. Buktikan bahwa pohon dengan minimal dua simpul mempunyai setidaknya dua daun.
2. Buktikan hutan dengan $n$ simpul dan $c$ komponen memiliki $n-c$ sisi, lalu gunakan untuk karakterisasi pohon.
3. Graf terhubung berbobot memiliki sisi $ab=4,ac=2,bc=3,bd=1,cd=5,ce=7,de=2,be=8$. Temukan MST melalui Kruskal dan Prim dari $a$, serta total bobotnya.
4. Buktikan lemma cut exchange untuk $A\subseteq T$ dan cut yang tidak dilintasi $A$.
5. Embedding graf terhubung memiliki 14 simpul dan 22 sisi. Berapa muka? Jika dua sisi pada siklus dihapus berturut-turut ketika masing-masing masih terletak pada siklus, apa nilai baru $v,e,f$?
6. Buktikan batas $e\le2v-4$ pada graf planar sederhana terhubung tanpa segitiga untuk $v\ge3$.
7. Contoh dua persegi terpisah, satu berada di dalam persegi lain. Tentukan muka geometris dan jumlah muka setiap komponen dihitung sendiri. Verifikasi dua rumus Euler.
8. Jelaskan langkah induksi khusus derajat lima pada teorema lima warna, termasuk alasan dua tetangga tidak bertetangga.
9. Dari $pf=qv=2e$ dan rumus Euler, turunkan daftar semua pasangan $(p,q)$ yang mungkin untuk polihedron regular cembung.
10. Subdivisikan semua sisi $K_5$ sekali. Hitung simpul dan sisi graf baru, cek batas planar, lalu buktikan nonplanarity meski batas jumlah sisi dipenuhi.

## Pembahasan evaluasi

**1.** Pilih path terpanjang; ada karena graf berhingga. Ujung tidak memiliki tetangga di luar path (akan memperpanjangnya), juga tidak dapat memiliki tetangga lain pada path selain simpul bersebelahan (akan menutup siklus). Jadi kedua ujung derajat satu. Karena pohon memiliki minimal dua simpul, path terpanjang panjang positif dan dua ujung berbeda.

**2.** Pada setiap komponen pohon dengan $n_i$ simpul, induksi penghapusan daun memberi $n_i-1$ sisi. Jumlahkan seluruh $c$ komponen, sehingga $m=\sum n_i-c=n-c$. Jika hutan tidak kosong punya $n-1$ sisi, maka $c=1$, terhubung, jadi pohon. Graf terhubung dengan $n-1$ sisi juga pohon: jika memiliki siklus, hapus satu sisi siklus tetapi tetap terhubung dengan $n-2$ sisi, mustahil.

**3.** Urut Kruskal: $bd=1$, $ac=2$, $de=2$, $bc=3$, $ab=4$, $cd=5$, $ce=7$, $be=8$. Pilih empat sisi pertama; komponen $\{b,d,e\}$ dan $\{a,c\}$ digabung oleh $bc$. Bobot $1+2+2+3=8$. Prim dari $a$: $ac=2$; cut $\{a,c\}$ memilih $cb=3$; cut $\{a,b,c\}$ memilih $bd=1$; cut $\{a,b,c,d\}$ memilih $de=2$. Total 8. Kebenaran mengikuti safe-edge lemma.

**4.** Bila $e\in T$, tidak perlu perubahan. Jika tidak, tambah $e$ membentuk siklus unik. Path dalam $T$ dari ujung $e$ yang satu ke lainnya harus menyeberangi cut; pilih sisi $f$ yang melintasi. Karena cut tidak dilintasi $A$, $f\notin A$. Hapus $f$ untuk mempertahankan pohon dan memuat $A\cup\{e\}$. Bobot baru $w(T)+w(e)-w(f)\le w(T)$, sehingga tetap MST.

**5.** $f=2-14+22=10$. Dua penghapusan sisi siklus mempertahankan jumlah simpul dan keterhubungan, masing-masing mengurangi sisi dan muka satu; hasil $v=14,e=20,f=8$, Euler masih dua.

**6.** Setiap muka berderajat minimal empat: tidak ada loop, sisi paralel, segitiga, dan graf terhubung dengan minimal tiga simpul mencegah muka derajat dua yang hanya satu sisi terisolasi. Hitung sisi muka:

```math
2e=\sum_F\deg(F)\ge4f=4(2-v+e).
```

Susun ulang $2e\le4v-8$, maka $e\le2v-4$.

**7.** Ada delapan simpul dan delapan sisi, dua komponen. Muka geometris: luar persegi luar, daerah di antara dua persegi, interior persegi dalam, total tiga. $v-e+f=3=1+c$. Setiap persegi sendiri memiliki dua muka, sehingga jumlah empat; $v-e+F_{\text{komp}}=4=2c$.

**8.** Tetangga lima tidak membentuk $K_5$ karena planar. Pilih $x,y$ tidak bertetangga, gabungkan $v,x,y$ dengan kontraksi dua sisi. Graf planar lebih kecil dapat diwarnai lima warna menurut induksi. Pulihkan $x,y$ dengan warna simpul gabungan; tidak ada konflik karena keduanya tidak bertetangga. Tetangga lain paling banyak tiga warna, sehingga keseluruhan tetangga $v$ memakai paling banyak empat warna. Satu warna tersisa untuk $v$.

**9.** $v=2e/q$, $f=2e/p$, sehingga

```math
2e/q-e+2e/p=2\quad\Longrightarrow\quad
1/p+1/q=1/2+1/e>1/2.
```

Karena $p,q\ge3$, $p$ tidak dapat melebihi lima. Untuk $p=3$, $q<6$, jadi 3,4,5. Untuk $p=4$, $q<4$, jadi 3. Untuk $p=5$, $q<10/3$, jadi 3. Pasangan $(3,3),(3,4),(3,5),(4,3),(5,3)$ adalah satu-satunya kemungkinan bilangan bulat. Konstruksi geometris kelimanya bukan kesimpulan langsung dari ketidaksamaan ini.

**10.** $K_5$ memiliki lima simpul, sepuluh sisi; subdivisi sekali tiap sisi menambah sepuluh simpul, mengganti setiap sisi oleh dua, jadi $v=15,e=20$. Batas $3(15)-6=39$ tidak dilanggar. Bahkan graf subdivisi bipartit dan memenuhi batas $2(15)-4=26$. Namun jika planar, hapus setiap simpul internal subdivisi dengan menyambung kurva kembali, lalu diperoleh embedding $K_5$, yang mustahil karena 10 melebihi batas planar 9 pada lima simpul. Jadi nonplanar.

## Kredit dan batas cakupan sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, MIT, edisi 18 Mei 2015, Bab 11 §11.10 halaman cetak 424–432 (pohon, spanning tree, MST), Bab 12 halaman cetak 473–492 (embedding planar, Euler, batas, pewarnaan, polihedron, karakterisasi). [PDF resmi MIT OpenCourseWare](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).

Cakupan: karakterisasi pohon, induksi daun, hitungan hutan, MST melalui pertukaran cut, Prim dan Kruskal, muka dan derajat muka, Euler, lima warna, polihedron regular dan hambatan planar. Rumus geometris untuk embedding tak terhubung dibedakan dari pembukuan muka per komponen. Karakterisasi minor yang dikaitkan dengan Kuratowski pada sumber halaman 492 diperjelas: teorema minor dikenal sebagai Wagner, sedangkan karakterisasi subgraf subdivisi adalah Kuratowski. Bukti arah karakterisasi yang sulit, teorema empat warna, dan konstruksi geometris semua polihedron dinyatakan sebagai batas, bukan diklaim telah diselesaikan. Contoh dan latihan merupakan susunan orisinal.
