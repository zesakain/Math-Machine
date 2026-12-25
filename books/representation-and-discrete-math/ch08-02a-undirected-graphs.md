# Bab 8.2 A — Struktur graf tak berarah

Ketika hubungan antara dua benda tidak memiliki arah khusus, kita dapat memakai graf tak berarah. Misalnya dua ruangan terhubung oleh pintu dua arah, atau dua jadwal tidak boleh dipilih bersamaan.

Di bab sebelumnya kita sudah mengetahui representasi graf. Sekarang kita membuktikan sifat struktural: bagaimana menghitung sisi tanpa mendaftar semuanya, mengenali keterhubungan, dan memahami gangguan yang memutus jaringan.

## RDI08.12 — Graf sederhana, derajat dan paritas

Graf sederhana tak berarah $G=(V,E)$ memiliki himpunan simpul berhingga $V$ dan himpunan sisi $E$ yang merupakan pasangan tak terurut dua simpul berbeda.

Sifat sederhana berarti tidak ada loop (sisi dari simpul ke dirinya sendiri) dan tidak ada sisi paralel. Satu pasangan simpul boleh mempunyai satu sisi atau tidak punya sisi. Ini berbeda dari multigraf yang mengizinkan beberapa sisi antara pasangan yang sama.

Derajat (*degree*) $d(v)$ menghitung sisi incident (menempel) pada simpul $v$. Pada graf sederhana derajat juga sama dengan jumlah tetangga. Simpul tanpa sisi disebut terisolasi.

Jika $|V|=n$, maka setiap derajat antara 0 dan $n-1$.

**Lemma jabat tangan.** Jumlah derajat semua simpul sama dengan dua kali jumlah sisi.

```math
\sum_{v\in V}d(v)=2|E|.
```

Bukti dengan penghitungan ganda: hitung pasangan $(v,e)$ di mana $v$ merupakan ujung dari sisi $e$. Mengelompokkan menurut simpul memberi jumlah derajat. Mengelompokkan menurut sisi memberi dua untuk setiap sisi.

Karena jumlah derajat genap, jumlah simpul berderajat ganjil selalu genap. Sebab jumlah bilangan genap tidak memengaruhi paritas (ganjil atau genap); jumlah $k$ bilangan ganjil berparitas sama dengan $k$.

Contoh: pada graf lima simpul dengan derajat 3,3,2,2,2, jumlah derajat 12 mengimplikasikan 6 sisi apabila derajat tersebut benar-benar berasal dari graf. Namun urutan derajat yang memenuhi paritas belum tentu dapat direalisasikan: derajat 3,3,0,0 pada empat simpul mustahil, karena dua simpul berderajat 3 harus bertetangga dengan dua simpul berderajat 0.

Graf lengkap $K_n$ memiliki sisi antara setiap dua simpul berbeda. Setiap simpul berderajat $n-1$:

```math
|E(K_n)|=\frac{n(n-1)}2.
```

Suatu graf bipartit memiliki partisi $V=L\cup R$, $L\cap R=\varnothing$, sedemikian sehingga setiap sisi menghubungkan satu anggota $L$ dengan satu anggota $R$. Kedua bagian boleh kosong. Tidak ada sisi di dalam bagian.

Maka berlaku penghitungan ganda khusus:

```math
\sum_{u\in L}d(u)=|E|=\sum_{v\in R}d(v).
```

Graf bipartit lengkap $K_{p,q}$ mempunyai setiap sisi antara bagian berukuran $p,q$. Banyak sisi $pq$. Sisi di setiap bagian sendiri tetap tidak ada.

**Epistemologi.** Persamaan derajat memberi syarat perlu, bukan selalu syarat cukup untuk spesifikasi graf. Gunakan konstruksi sisi atau teorema tambahan untuk memastikan keberadaan.

## RDI08.13 — Isomorfisme dan batas invarian graf

Dua graf isomorfik apabila terdapat bijeksi $f:V(G)\to V(H)$ sehingga

```math
\{u,v\}\in E(G)\iff\{f(u),f(v)\}\in E(H).
```

Nama simpul dan gambar boleh berbeda; struktur ketetanggaan sama. Arah balik wajib: bijeksi yang hanya memetakan sisi ke sisi tidak cukup jika graf sasaran memiliki sisi tambahan.

Contoh graf pertama memiliki simpul $a,b,c,d$ dan sisi $ab,bc,cd,da$. Graf kedua simpul $1,2,3,4$ dan sisi $13,32,24,41$. Pemetaan $a\mapsto1,b\mapsto3,c\mapsto2,d\mapsto4$ adalah bijeksi yang membawa keempat sisi tepat ke empat sisi graf kedua. Keduanya siklus panjang empat.

Suatu *invarian* adalah besaran atau sifat yang tidak berubah di bawah isomorfisme (Latin *in-* tidak dan *variare* berubah). Jumlah simpul, jumlah sisi, multiset derajat, jumlah komponen, dan keberadaan siklus panjang tertentu merupakan invarian.

Contoh multiset derajat harus mempertahankan jumlah kemunculan. Derajat $(3,2,2,1)$ berbeda dari $(3,3,2,1)$, walau keduanya memiliki himpunan nilai $\{1,2,3\}$.

Jika dua graf berbeda pada satu invarian, keduanya tidak isomorfik. Sebaliknya, kesamaan beberapa invarian saja tidak selalu cukup.

Contoh graf $C_6$ dan gabungan dua segitiga terpisah memiliki enam simpul, enam sisi, dan semua simpul berderajat dua. Tetapi $C_6$ terhubung, sedangkan dua segitiga tidak; tidak isomorfik.

Bahkan jumlah komponen dan derajat yang sama tidak selalu cukup. Graf prisma segitiga (dua segitiga dengan sisi penghubung pasangan titik) dan $K_{3,3}$ sama-sama terhubung, memiliki enam simpul, sembilan sisi dan derajat tiga pada semua simpul. Prisma memiliki segitiga; $K_{3,3}$ tidak memiliki siklus ganjil. Jadi tidak isomorfik.

Untuk membuktikan isomorfisme, berikan bijeksi dan periksa ketetanggaan dua arah, atau gunakan teorema yang memang cukup. Untuk membuktikan nonisomorfisme, satu invarian yang berbeda sudah cukup.

## RDI08.14 — Walk, path, siklus dan subgraf

Istilah *walk* berarti perjalanan mengikuti sisi, boleh mengulang simpul dan sisi. Sebuah walk panjang $k$ ditulis

```math
v_0,v_1,\ldots,v_k,
```

dengan $\{v_i,v_{i+1}\}\in E$ pada setiap langkah. Panjangnya menghitung sisi; walk satu simpul panjang nol.

*Path* (lintasan sederhana) adalah walk tanpa simpul terulang. *Closed walk* (walk tertutup) mempunyai $v_0=v_k$. Siklus sederhana adalah closed walk panjang setidaknya tiga, dengan semua simpul selain pengulangan awal-akhir berbeda.

Perjalanan $a,b,a$ pada satu sisi adalah closed walk panjang dua, bukan siklus sederhana. Dalam graf tak berarah, sisi yang sama dilewati dua kali.

Setiap walk dari $u$ ke $v$ dapat diubah menjadi path dari $u$ ke $v$ dengan panjang tidak lebih besar. Bila ada pengulangan $v_i=v_j$ dengan $i<j$, hapus segmen dari langkah setelah $i$ sampai posisi $j$. Sambungan setelah $j$ tetap sah karena simpul di posisi $i,j$ sama. Panjang turun positif. Ulangi sampai tidak ada pengulangan.

Bila $u=v$, path panjang nol cukup; argumen ini tidak menjamin closed walk mengandung siklus sederhana (contoh bolak-balik satu sisi).

Subgraf $H$ dari $G$ memiliki subset simpul dan subset sisi dari $G$ dengan kedua ujung setiap sisi dalam subset simpulnya. Subgraf terinduksi (*induced subgraph*) pada $W\subseteq V$ memasukkan semua sisi $G$ yang kedua ujungnya ada di $W$.

Pada segitiga $a,b,c$, graf dengan simpul sama dan hanya sisi $ab,bc$ merupakan subgraf, bukan subgraf terinduksi. Subgraf terinduksi pada semua tiga simpul harus memuat $ca$ juga.

Siklus dapat dianggap sebagai subgraf yang terdiri dari sisi-sisi siklus tersebut, tanpa memilih awal maupun orientasi berjalan. Misalnya perjalanan $a,b,c,a$ dan $c,b,a,c$ menggambarkan siklus tak berarah yang sama.

Graf path $P_n$ memiliki $n$ simpul berurutan dengan tepat satu sisi antara setiap pasangan berturut-turut. Untuk $n\ge1$, sisinya $n-1$. Graf siklus $C_n$ ($n\ge3$) memiliki tambahan sisi yang menutup urutan. Sisinya $n$ dan semua derajat dua.

## RDI08.15 — Komponen dan batas konektivitas

Dua simpul terhubung jika ada walk antara keduanya, termasuk panjang nol. Relasi ini refleksif, simetris (balikkan walk), transitif (gabungkan walk). Oleh karena itu keterhubungan membagi simpul menjadi kelas ekuivalen yang disebut komponen terhubung.

Graf tidak kosong disebut terhubung jika hanya mempunyai satu komponen. Untuk graf kosong kita ambil jumlah komponen nol dan tidak menyebutnya terhubung. Konvensi ini memudahkan pembahasan pohon.

Jika suatu sisi baru ditambahkan, kedua ujungnya berada pada komponen sama atau berbeda. Jika sama, jumlah komponen tidak berubah. Jika berbeda, tepat dua komponen bergabung menjadi satu. Mengapa hanya dua? Setiap lintasan baru yang sebelumnya tidak ada harus menggunakan sisi baru, sehingga hanya menyambungkan dua komponen asal.

Mulai dari $n$ simpul tanpa sisi, ada $n$ komponen. Tambahkan $m$ sisi graf, satu per langkah. Jumlah komponen berkurang maksimal satu per langkah, sehingga

```math
c\ge n-m.
```

Akibat: setiap graf terhubung dengan $n\ge1$ memenuhi $m\ge n-1$.

Tidak berlaku kebalikannya. Enam simpul dapat terdiri dari dua segitiga (enam sisi), tetap tidak terhubung walau $m\ge n-1$.

Jarak $d(u,v)$ dalam graf terhubung adalah panjang path terpendek. Kita ambil $d(u,u)=0$. Jika simpul berbeda komponen, jarak tak berhingga atau tidak didefinisikan; pilih satu konvensi dan gunakan konsisten. Untuk simpul dalam satu komponen, ketidaksamaan segitiga berlaku karena penggabungan dua path menghasilkan walk, yang dapat dipendekkan.

Diameter komponen adalah maksimum jarak antar anggota komponen. Jangan mencampur diameter graf tak berarah ini dengan diameter terminal jaringan khusus pada bab sebelumnya.

Contoh: graf $a-b-c-d$ memiliki diameter tiga dan satu komponen. Bila tambah $a-d$, menjadi siklus empat; diameter menjadi dua. Menambahkan sisi tidak dapat memperbesar jarak minimum antar pasangan yang sudah terhubung, karena semua path lama tetap tersedia.

## RDI08.16 — Siklus ganjil dan pewarnaan dua warna

Pewarnaan simpul dengan dua warna sah apabila setiap sisi memiliki dua ujung berwarna berbeda. Pembagian menurut warna memberi tepat definisi bipartit. Jadi graf bipartit jika dan hanya jika dapat diwarnai dua warna.

**Teorema.** Graf sederhana tak berarah bipartit jika dan hanya jika tidak memiliki siklus ganjil.

Arah pertama: sepanjang setiap sisi, warna harus berganti. Setelah langkah ganjil warna berubah menjadi lawan warna awal; setelah langkah genap warna kembali. Siklus berakhir pada simpul awal sehingga panjangnya genap.

Untuk arah balik, kita terlebih dahulu buktikan setiap closed walk ganjil mengandung siklus ganjil.

Pilih closed walk ganjil terpendek dari semua closed walk ganjil dalam graf. Jika ia mengulang simpul selain pengulangan awal-akhir, pecah pada dua kemunculan simpul sama. Terbentuk dua closed walk lebih pendek dengan jumlah panjang sama dengan panjang semula. Karena jumlah ganjil, paling sedikit satu bagian ganjil. Ini bertentangan dengan kependekan. Maka tidak ada pengulangan internal. Panjangnya minimal tiga (loop dilarang, 2 genap) dan ia adalah siklus ganjil.

Sekarang jika graf tidak memiliki siklus ganjil, ia tidak memiliki closed walk ganjil.

Untuk setiap komponen, pilih akar $r$. Warnai simpul $v$ dengan warna berdasarkan paritas jarak dari akar: genap warna A, ganjil B.

Andaikan suatu sisi $u-v$ menghubungkan warna sama. Gabungkan path terpendek $r$ ke $u$, sisi $u-v$, dan balik path terpendek $r$ ke $v$. Walk ini tertutup dan memiliki panjang

```math
d(r,u)+1+d(r,v).
```

Karena kedua jarak berparitas sama, jumlah tersebut ganjil. Kontradiksi. Jadi tiap sisi menghubungkan warna berbeda.

Kita telah membangun pewarnaan dua warna tanpa harus mencari semua siklus. Jika graf memiliki beberapa komponen, pilih akar terpisah di masing-masing.

Contoh graf siklus enam: warnai simpul berselang-seling A,B,A,B,A,B. Tambahkan sisi antara simpul posisi 1 dan 3; keduanya A dan kini terbentuk segitiga melalui posisi 2. Graf tidak lagi bipartit.

Pewarnaan dalam bab ini berkaitan dengan ketetanggaan, bukan menghitung warna visual gambar.

## RDI08.17 — Bridge, edge-connectivity dan lintasan saling bebas

Sebuah *bridge* (jembatan) adalah sisi yang penghapusannya memperbesar jumlah komponen.

**Teorema.** Sisi merupakan bridge jika dan hanya jika tidak terletak pada siklus.

Jika sisi $uv$ berada pada siklus, sisa siklus memberi path lain dari $u$ ke $v$. Setiap walk yang sebelumnya memakai sisi itu dapat menggantinya dengan path tersebut. Maka hubungan ketercapaian tidak berubah setelah penghapusan.

Sebaliknya, jika penghapusan sisi tidak memutus hubungan ujungnya, ada path dari $u$ ke $v$ tanpa sisi itu. Tambahkan sisi $vu$, terbentuk siklus sederhana. Panjang path minimal dua karena tidak ada sisi paralel. Jadi bila sisi tidak ada pada siklus, penghapusannya memutus kedua ujung.

Teorema ini berlaku juga pada graf awal yang tidak terhubung: yang relevan adalah komponen tempat sisi berada.

Untuk graf terhubung dengan paling sedikit dua simpul, *edge-connectivity* atau konektivitas sisi $\lambda(G)$ adalah jumlah sisi minimum yang harus dihapus agar graf tidak terhubung. Graf disebut $k$-edge-connected jika penghapusan kurang dari $k$ sisi tidak memutuskannya (k bilangan bulat positif).

Tidak sama dengan konektivitas simpul. Penghapusan satu simpul dapat menghapus banyak sisi sekaligus. Dua segitiga yang berbagi satu simpul memiliki tidak satu pun bridge, tetapi penghapusan simpul bersama memisahkannya.

Batas atas sederhana:

```math
\lambda(G)\le\min_{v\in V}d(v).
```

Bukti: pilih simpul berderajat minimum lalu hapus seluruh sisinya. Simpul terisolasi, masih ada simpul lain.

Dua path dari $u$ ke $v$ disebut saling bebas sisi (*edge-disjoint*) jika tidak berbagi sisi, walaupun boleh berbagi simpul internal. Jika terdapat $k$ path bebas sisi bagi setiap pasangan simpul berbeda, graf $k$-edge-connected: penghapusan kurang dari $k$ sisi tidak dapat memutus semua path antara pasangan yang dipilih.

Konversnya merupakan bentuk teorema Menger untuk sisi: jika minimum jumlah sisi yang memisahkan pasangan $u,v$ adalah $k$, maka ada $k$ path bebas sisi antara $u,v$. Kita menyatakan hasil tersebut, tetapi pembuktian umum memerlukan argumen tambahan (misalnya metode aliran maksimum dan potongan minimum). Jangan menyimpulkan arah balik hanya dari argumen hitung di atas.

Contoh $C_5$ memiliki dua path bebas sisi antara setiap pasangan berbeda: mengikuti siklus dalam dua arah. Maka $\lambda\ge2$; derajat minimum dua memberi $\lambda\le2$; jadi $\lambda=2$.

Untuk pohon terhubung dengan lebih dari satu simpul, setiap sisi adalah bridge, sehingga $\lambda=1$. Pembuktian struktur pohon akan dikembangkan di bab berikut.

## Latihan bertahap

1. Pada graf sederhana 9 simpul, berapa derajat maksimum?
2. Graf memiliki derajat $2,2,3,3,4$. Berapa sisi menurut lemma jabat tangan?
3. Apakah daftar derajat $1,1,1$ dapat berasal dari graf?
4. Buktikan graf yang seluruh simpulnya berderajat ganjil mempunyai jumlah simpul genap.
5. Hitung jumlah sisi $K_7$.
6. Hitung sisi $K_{4,6}$ serta derajat masing-masing bagian.
7. Graf bipartit memiliki sisi 18 dan enam simpul kiri berderajat sama. Berapa derajatnya?
8. Apakah graf sederhana dengan empat simpul berderajat $3,0,0,0$ ada?
9. Berikan dua graf dua simpul yang tidak isomorfik.
10. Buktikan isomorfisme mempertahankan derajat simpul.
11. Apakah $K_4$ isomorfik dengan $C_4$?
12. Apakah $P_4$ dan $C_4$ memiliki multiset derajat sama?
13. Berikan dua graf dengan lima simpul dan jumlah sisi sama tetapi derajat berbeda.
14. Jika dua graf terhubung dan derajat sama, apakah pasti isomorfik? Berikan contoh.
15. Mengapa gambar dengan sisi berpotongan belum tentu mengubah graf?
16. Tentukan panjang walk $a,b,c,b,d$.
17. Apakah walk soal 16 adalah path?
18. Pendekkan walk soal 16 menjadi path menggunakan penghapusan pengulangan.
19. Apakah $a,b,a$ merupakan siklus dalam graf sederhana?
20. Apakah $a,b,c,d,a$ dengan empat simpul berbeda merupakan siklus jika semua sisi sesuai ada?
21. Berapa simpul dan sisi $P_8$?
22. Berapa simpul dan sisi $C_8$?
23. Pada $K_4$, tuliskan subgraf terinduksi pada tiga simpul tertentu.
24. Sebuah subgraf $K_4$ memiliki dua simpul dan tanpa sisi. Apakah terinduksi?
25. Beri dua penulisan berbeda yang menunjuk siklus tak berarah sama.
26. Graf memiliki 12 simpul dan 7 sisi. Berapa batas bawah jumlah komponen?
27. Dapatkah graf 10 simpul, 8 sisi terhubung?
28. Beri contoh graf 6 simpul, 5 sisi tak terhubung.
29. Graf terhubung pada 9 simpul setidaknya punya berapa sisi?
30. Pada graf $P_6$, hitung jarak dari simpul pertama ke keenam.
31. Hitung diameter $C_8$.
32. Jika sisi ditambahkan antara dua komponen, bagaimana jumlah komponen berubah?
33. Jika sisi ditambahkan dalam satu komponen, bagaimana jumlah komponen berubah?
34. Dapatkah dua simpul pada komponen berbeda memiliki walk penghubung?
35. Apakah $C_7$ bipartit?
36. Apakah $P_7$ bipartit? Beri pewarnaan.
37. Apakah $K_{3,5}$ bipartit?
38. Apakah $K_3$ bipartit?
39. Beri closed walk panjang 4 pada graf satu sisi.
40. Jika suatu sisi menghubungkan simpul dengan jarak akar sama paritas, apa yang dapat disimpulkan?
41. Mengapa pembuktian closed walk ganjil membutuhkan minimalitas panjang?
42. Apakah penambahan simpul terisolasi merusak bipartit?
43. Pada $C_4$, apakah ada bridge?
44. Pada $P_4$, berapa bridge?
45. Graf terdiri dua segitiga yang dihubungkan satu sisi. Berapa bridge?
46. Hitung $\lambda(C_6)$.
47. Graf terhubung mempunyai simpul derajat satu. Tentukan $\lambda$.
48. Pada $K_{2,3}$, beri batas atas $\lambda$ dari derajat minimum.
49. Berikan dua path yang bebas sisi tetapi berbagi simpul internal.
50. Apa bedanya menghapus satu sisi dengan satu simpul pada graf dua segitiga berbagi satu simpul?

## Pembahasan latihan

**1.** $9-1=8$.

**2.** Jumlah 14, jadi 7 sisi.

**3.** Tidak, jumlah derajat tiga ganjil.

**4.** Jumlah semua derajat genap, sedangkan paritas jumlah bilangan ganjil sama dengan jumlah sukunya.

**5.** $7(6)/2=21$.

**6.** 24 sisi. Keempat simpul kiri masing-masing berderajat 6, keenam simpul kanan masing-masing berderajat 4.

**7.** $18/6=3$.

**8.** Tidak. Simpul derajat tiga harus bertetangga dengan ketiga yang lain, sehingga ketiganya tidak dapat berderajat nol.

**9.** Graf dengan satu sisi dan graf tanpa sisi. Jumlah sisi berbeda.

**10.** Bijeksi isomorfisme membatasi bijeksi dari himpunan tetangga $v$ ke himpunan tetangga $f(v)$ karena ketetanggaan berlaku kedua arah. Jumlah sama.

**11.** Tidak. $K_4$ punya enam sisi, $C_4$ empat.

**12.** Tidak. $P_4$ berderajat $1,2,2,1$, $C_4$ semuanya dua.

**13.** Path $P_5$ dan bintang empat daun. Keduanya empat sisi; derajat maksimum pertama 2, kedua 4.

**14.** Tidak. Prisma segitiga dan $K_{3,3}$ memiliki enam simpul, derajat tiga seluruhnya, dan terhubung; yang pertama memiliki segitiga, kedua tidak.

**15.** Isomorfisme menguji ujung sisi, bukan lokasi gambar. Perpotongan di tengah gambar bukan simpul baru kecuali didefinisikan demikian.

**16.** Empat sisi.

**17.** Tidak, $b$ terulang.

**18.** $a,b,d$; hapus bagian $b,c,b$ yang kembali ke simpul sama.

**19.** Tidak, panjang dua dan mengulang sisi tak berarah.

**20.** Ya. Panjang empat, hanya awal-akhir berulang.

**21.** Delapan simpul, tujuh sisi.

**22.** Delapan simpul dan delapan sisi.

**23.** Jika subset $a,b,c$, sisi $ab,bc,ca$: segitiga.

**24.** Tidak, pasangan dua simpul pada $K_4$ saling berhubungan dan sisi itu wajib dimuat dalam subgraf terinduksi.

**25.** $a,b,c,a$ dan $b,a,c,b$.

**26.** $c\ge12-7=5$.

**27.** Tidak, graf terhubung membutuhkan minimal sembilan sisi.

**28.** $K_4$ hapus satu sisi (5 sisi), tambah dua simpul terisolasi.

**29.** Delapan.

**30.** Lima sisi.

**31.** Empat: dari setiap simpul, titik diametral dicapai dalam empat langkah.

**32.** Turun tepat satu.

**33.** Tidak berubah.

**34.** Tidak. Adanya walk akan menempatkannya pada kelas keterhubungan sama.

**35.** Tidak: terdapat siklus ganjil.

**36.** Ya, warna A,B,A,B,A,B,A pada urutan path.

**37.** Ya, kedua bagian graf bipartit lengkap memberi pembagian warna.

**38.** Tidak, segitiga.

**39.** $a,b,a,b,a$.

**40.** Gabungkan dua path akar dan sisi itu menjadi closed walk ganjil. Maka ada siklus ganjil dan graf tidak bipartit.

**41.** Jika walk ganjil terpendek mengulang simpul internal, pemecahan menghasilkan walk tertutup ganjil lebih pendek, suatu kontradiksi. Walk awal sembarang dapat mengulang simpul.

**42.** Tidak. Simpul terisolasi dapat memakai salah satu warna.

**43.** Tidak, seluruh sisi terdapat pada siklus tersebut.

**44.** Tiga; tidak satu pun terletak pada siklus.

**45.** Tepat satu, sisi penghubung dua segitiga.

**46.** Dua: dua path keliling bebas sisi, dan derajat minimum dua.

**47.** Satu. Sisi pada simpul derajat satu memutusnya; graf awal terhubung.

**48.** $\lambda\le2$, karena tiga simpul pada bagian berukuran tiga memiliki derajat dua.

**49.** $a,b,c,d$ dan $a,e,c,f,d$ merupakan contoh. Periksa sisi: path pertama memakai $ab,bc,cd$; kedua memakai $ae,ec,cf,fd$. Tidak ada sisi bersama, tetapi keduanya melalui $c$. Graf dengan tepat sisi-sisi tersebut memenuhi contoh.

**50.** Setiap sisi terdapat pada segitiga sehingga tidak merupakan bridge. Akan tetapi penghapusan simpul bersama menghapus empat sisi sekaligus dan memisah menjadi dua komponen.

## Evaluasi mandiri

Empat poin tiap soal. Tunjukkan definisi, alasan dan hasil; target 32 dari 40.

1. Graf sederhana berderajat $(4,4,1,1,0)$ pada lima simpul. Apakah ada? Jelaskan dengan paritas dan kondisi tetangga.
2. Buktikan graf reguler derajat ganjil tidak dapat mempunyai jumlah simpul ganjil.
3. Buat dua graf terhubung berderajat tiga dengan enam simpul, buktikan tidak isomorfik melalui invarian.
4. Buktikan keberadaan path dari setiap walk antara dua simpul berbeda dengan menggunakan ukuran panjang sebagai induksi.
5. Pada graf 15 simpul dan 9 sisi, tentukan batas bawah jumlah komponen. Buat graf yang mencapai batas.
6. Untuk graf yang mempunyai sisi $ab,bc,cd,de,ea,ac$, apakah bipartit? Berikan alasan melalui siklus.
7. Buktikan bahwa closed walk ganjil dalam graf sederhana selalu mengandung siklus ganjil; jelaskan mengapa closed walk genap tidak menjamin siklus.
8. Graf terdiri $C_4$ dan segitiga yang dihubungkan oleh path panjang dua dengan satu simpul baru sebagai penghubung. Sebut seluruh jenis sisi yang menjadi bridge dan jelaskan.
9. Buktikan $\lambda(K_n)=n-1$ untuk $n\ge2$ menggunakan path bebas sisi.
10. Jelaskan mengapa dua lintasan bebas sisi belum tentu bebas simpul internal; konstruksi contoh antar $u,v$.

## Pembahasan evaluasi

**1.** Jumlah derajat 10 memang genap, tetapi simpul derajat 4 harus bertetangga dengan empat simpul lain, termasuk simpul derajat 0. Kontradiksi. Jadi tidak ada.

**2.** Jika derajat reguler $d$ ganjil dan jumlah simpul $n$ ganjil, jumlah derajat $nd$ ganjil. Lemma jabat tangan mengharuskan genap. Maka $n$ genap.

**3.** Graf pertama dua segitiga $abc$ dan $def$, tambah $ad,be,cf$. Graf kedua $K_{3,3}$. Keduanya terhubung dan setiap simpul memiliki tiga tetangga. Graf pertama mengandung siklus tiga; graf kedua tidak (semua sisi melintasi bagian). Siklus tiga dipertahankan isomorfisme, jadi tidak isomorfik.

**4.** Basis walk panjang satu antara dua simpul berbeda sudah path. Jika tidak ada pengulangan, selesai. Jika ada $v_i=v_j$, $i<j$, hapus segmen tertutup. Hasil walk ujung sama dengan panjang lebih pendek. Karena ujung berbeda, panjang tidak nol. Hipotesis induksi mengubah hasil ke path. Jadi berlaku pada semua panjang positif.

**5.** $c\ge15-9=6$. Ambil $P_{10}$ (sepuluh simpul, sembilan sisi), tambah lima simpul terisolasi. Jumlah komponen enam, mencapai batas.

**6.** Tidak. Sisi $ab,bc,ca$ membentuk siklus tiga, sehingga tidak dapat diwarnai dua warna.

**7.** Pilih closed walk ganjil terpendek. Jika ada pengulangan internal, pecah menjadi dua walk tertutup lebih pendek, salah satunya ganjil karena jumlah panjang ganjil. Kontradiksi. Jadi hanya pengulangan awal-akhir; panjang setidaknya tiga, memberi siklus ganjil. Sebaliknya, graf satu sisi memiliki closed walk panjang dua, tetapi tanpa siklus.

**8.** Kedua sisi path penghubung merupakan bridge karena tidak memiliki lintasan alternatif setelah dilepas. Semua sisi siklus empat dan segitiga bukan bridge karena setiap sisi terletak pada siklus masing-masing. Simpul baru berada di antara kedua siklus.

**9.** Untuk setiap pasangan $u,v$, gunakan path langsung $u,v$ dan untuk setiap simpul $w$ selain keduanya, path $u,w,v$. Ada $1+(n-2)=n-1$ path yang saling bebas sisi. Penghapusan kurang dari $n-1$ sisi tidak bisa memutus pasangan mana pun, jadi $\lambda\ge n-1$. Menghapus seluruh $n-1$ sisi sebuah simpul membuatnya terisolasi, jadi $\lambda\le n-1$. Kesamaan terbukti.

**10.** Ambil path $u,a,x,b,v$ dan $u,c,x,d,v$, dengan semua simpul dalam contoh berbeda kecuali $u,x,v$. Kedua daftar sisi tidak beririsan, tetapi berbagi simpul internal $x$. Maka bebas sisi tidak menyiratkan bebas simpul internal. Jika $x$ dihapus, kedua path gagal sekaligus.

## Kredit dan batas cakupan sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, MIT, edisi 18 Mei 2015, Bab 11 §§11.1–11.4 (halaman cetak 393–401), §§11.8–11.9 (417–424). [PDF resmi MIT OpenCourseWare](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).

Cakupan substantif: penghitungan ganda sisi dan derajat, isomorfisme, walk/path/siklus/subgraf, komponen, batas sisi, pewarnaan bipartit dan siklus ganjil, bridge dan konektivitas sisi. Contoh, latihan dan pembuktian disusun secara orisinal. Konektivitas simpul dan bentuk umum teorema Menger dibedakan; bukti lengkap teorema Menger tidak diklaim. Bagian matching, pewarnaan umum dan pohon dilanjutkan dalam bab berikut.
