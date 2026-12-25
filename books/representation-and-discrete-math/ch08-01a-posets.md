# Bab 8.1 A — Poset, DAG dan struktur ketergantungan

Pernahkah kita menyusun daftar pekerjaan yang harus selesai dalam urutan tertentu? Membeli cat harus mendahului mengecat meja. Namun memilih warna tirai dapat berjalan bersamaan dengan membeli cat. Daftar itu bukan sekadar urutan biasa: hanya sebagian pasangan pekerjaan yang mempunyai aturan pendahuluan.

Dalam bab ini kita mengubah gagasan tersebut menjadi matematika. Kita akan membedakan suatu relasi ketergantungan langsung dari ketergantungan melalui beberapa tahap, membuktikan batas penjadwalan, dan melihat hubungan antara graf, himpunan dan pengelompokan.

Prasyarat: himpunan, relasi, induksi, graf berarah dan lintasan dari bab sebelumnya. Semua graf dalam contoh penjadwalan berhingga. Jangan menganggap setiap hasil di sini berlaku otomatis untuk graf tak berhingga.

## RDI08.01 — Pengurutan topologis dan DAG

Istilah *acyclic* berarti tanpa siklus (awalan Yunani *a-* berarti tanpa). Sebuah *directed acyclic graph* atau DAG adalah graf berarah yang tidak mempunyai siklus berarah. Sisi $u\to v$ pada graf ketergantungan berarti tugas $u$ harus mendahului tugas $v$.

Pengurutan topologis (*topological ordering*) adalah daftar semua simpul, masing-masing tepat sekali, sehingga untuk setiap sisi, pangkalnya lebih dahulu daripada ujungnya. Kata *topological* di sini menunjuk susunan hubungan, bukan pengukuran jarak.

Misalkan tugasnya $a,b,c,d,e$ dengan sisi:

```math
a\to c,\quad b\to c,\quad c\to d,\quad b\to e.
```

Daftar $a,b,c,d,e$ sah. Daftar $b,e,a,c,d$ juga sah. Tetapi $c,a,b,d,e$ gagal sebab $a\to c$ mewajibkan $a$ lebih dahulu.

Mengapa tidak perlu memeriksa semua lintasan? Jika setiap sisi memperbesar posisi dalam daftar, maka sepanjang lintasan $u_0\to u_1\to\cdots\to u_k$ posisi selalu bertambah. Jadi setiap ketergantungan melalui beberapa tahap turut dipenuhi.

**Teorema.** Graf berarah berhingga mempunyai pengurutan topologis jika dan hanya jika merupakan DAG.

Untuk arah pertama, andaikan suatu siklus mempunyai urutan yang sah. Posisi harus meningkat sepanjang siklus tetapi akhirnya kembali ke simpul semula. Maka posisi semula harus lebih kecil daripada dirinya sendiri. Kontradiksi.

Untuk arah sebaliknya, kita memerlukan sebuah fakta.

Setiap DAG berhingga yang tidak kosong memiliki simpul tanpa sisi masuk, disebut *source* (sumber). Jika semua simpul mempunyai sisi masuk, pilih satu simpul dan berulang kali pilih pendahulunya. Karena jumlah simpul berhingga, akhirnya ada simpul yang terulang. Rangkaian terulang itu memberikan siklus berarah. Jadi dugaan bahwa semua simpul memiliki pendahulu mustahil.

Sekarang pilih sebuah sumber, hapus simpul itu beserta sisi-sisinya, lalu ulangi. Graf tersisa tetap tidak mempunyai siklus. Proses berhenti karena tiap langkah mengurangi jumlah simpul. Daftar penghapusan adalah urutan topologis: jika sisi $u\to v$ masih ada ketika $v$ hendak dihapus, maka $v$ bukan sumber. Karena itu $u$ pasti telah dihapus.

Ini juga memberikan prosedur pengecekan. Bila graf tersisa tidak kosong tetapi tidak memiliki sumber, pengurutan mustahil. Jangan mengganti kegagalan ini dengan memilih simpul sembarang.

Sebuah sumber adalah minimal terhadap relasi ketercapaian ketat. Ia tidak harus merupakan minimum: minimum harus mendahului setiap simpul lain, sedangkan minimal hanya tidak memiliki pendahulu. Pada dua tugas terpisah ada dua minimal dan tidak ada minimum.

**Epistemologi.** Sebuah daftar topologis membuktikan bahwa ketergantungan dapat dipenuhi secara berurutan. Ia bukan bukti bahwa semua tugas memiliki durasi sama, atau bahwa daftar tersebut mengoptimalkan waktu.

## RDI08.02 — Rantai, kedalaman dan penjadwalan unit

Kita sebut dua simpul dapat dibandingkan jika salah satunya mendahului yang lain melalui lintasan positif. Rantai (*chain*) adalah himpunan simpul yang tiap pasang anggotanya dapat dibandingkan.

Jika $a\to c\to d$, himpunan $\{a,c,d\}$ ialah rantai meskipun sisi $a\to d$ tidak ditulis.

Tinggi graf ketergantungan adalah ukuran rantai terbesar; ukuran di sini menghitung simpul, bukan sisi. Untuk DAG tidak kosong, definisikan kedalaman tugas sebagai jumlah simpul dalam lintasan terpanjang yang berakhir padanya:

```math
d(v)=1+\max_{u\to v}d(u).
```

Untuk sumber tetapkan $d(v)=1$. Definisi ini dapat dihitung dalam pengurutan topologis. Panjang lintasan dalam satuan sisi berbeda satu dari kedalaman.

Rantai dapat digabung menjadi lintasan yang memuat semua anggotanya: susun rantai dari yang paling awal, sambungkan lintasan antaranggota berurutan. Sambungan tidak mungkin mengulang simpul karena akan menghasilkan siklus. Sebaliknya, simpul sepanjang lintasan adalah rantai. Maka tinggi sama dengan jumlah simpul dalam lintasan terpanjang.

Misalkan semua tugas memerlukan tepat satu satuan waktu, jumlah pekerja tidak dibatasi, dan tugas baru boleh mulai setelah semua pendahulunya selesai. Kita menggunakan slot waktu $1,2,\ldots$.

Suatu penjadwalan $s$ sah apabila:

```math
u\to v\ \Longrightarrow\ s(u)<s(v).
```

Tidak cukup hanya melarang sisi yang berbalik arah: dua tugas yang berkaitan juga tidak boleh berada dalam slot yang sama.

**Batas bawah.** Rantai berukuran $h$ memerlukan sedikitnya $h$ slot berbeda karena slot harus meningkat.

**Konstruksi yang mencapai batas.** Jadwalkan $v$ pada slot $d(v)$. Untuk setiap sisi, $d(v)\ge d(u)+1$. Semua tugas sah. Slot terbesar ialah tinggi $h$.

Karena batas bawah dan konstruksi sama, durasi optimum tepat $h$.

Contoh baru. Tugas $p,q,r,s,t,u$ mempunyai sisi $p\to r$, $q\to r$, $q\to s$, $r\to t$, $s\to t$, $t\to u$. Kedalaman berturut-turut:

```math
d(p)=d(q)=1,\quad d(r)=d(s)=2,\quad d(t)=3,\quad d(u)=4.
```

Slot adalah $\{p,q\}$, $\{r,s\}$, $\{t\}$, $\{u\}$. Tinggi dan minimum waktu sama-sama empat.

Istilah *critical path* berarti lintasan kritis: lintasan yang menentukan batas waktu karena tugas-tugasnya tidak dapat dikerjakan bersamaan. Pada model unit, rantai maksimum menentukan empat slot. Jika hanya ada satu pekerja, enam tugas memerlukan enam slot. Oleh karena itu asumsi kapasitas pekerja merupakan bagian dari teorema, bukan detail tambahan.

## RDI08.03 — Partisi antirantai dan batas tinggi-lebar

Antirantai (*antichain*) adalah himpunan simpul yang tidak ada dua anggota berbeda yang dapat dibandingkan. Berbeda dengan rantai, anggota antirantai boleh dikerjakan bersamaan tanpa konflik ketergantungan internal.

Lebar $w$ ialah ukuran antirantai terbesar. Tinggi $h$ ialah ukuran rantai terbesar. Untuk graf tanpa simpul, ambil $h=w=0$.

Pertimbangkan partisi kedalaman yang baru kita bangun. Setiap slot kedalaman merupakan antirantai: jika $u$ mendahului $v$, kedalaman $v$ lebih besar. Jadi simpul dapat dipartisi menjadi $h$ antirantai.

Sebaliknya, rantai berukuran $h$ memiliki paling banyak satu anggota dalam tiap antirantai. Setiap partisi seluruh simpul menjadi antirantai memerlukan paling sedikit $h$ bagian.

Maka:

```math
\min\{\text{jumlah bagian antirantai dalam partisi}\}=h.
```

Hasil ini dikenal sebagai teorema Mirsky. Teorema dual Dilworth menghubungkan lebar dengan jumlah minimum bagian rantai; kita belum membuktikan teorema dual itu di sini.

Karena tiap lapisan memiliki paling banyak $w$ simpul dan ada $h$ lapisan, untuk $n$ simpul kita memperoleh

```math
n\le hw.
```

Jika $h\le t$ untuk bilangan bulat positif $t$, sedikitnya satu lapisan berukuran minimal $\lceil n/t\rceil$ (prinsip sangkar merpati). Akibatnya $w\ge \lceil n/t\rceil$.

Lebih umum, untuk $n>0$, paling sedikit salah satu dari $h,w$ tidak kurang daripada $\sqrt n$. Jika keduanya lebih kecil, hasil kalinya lebih kecil daripada $n$, bertentangan dengan batas.

Contoh: poset tiga rantai terpisah, masing-masing empat simpul, memiliki $n=12$, $h=4$, $w=3$. Kedua ukuran batas tepat. Poset yang berbentuk satu rantai memiliki $h=n,w=1$; poset tanpa ketergantungan memiliki $h=1,w=n$.

Lebar bukan jumlah pekerja minimum yang pasti diperlukan pada setiap jadwal optimum. Sebagai contoh, dua rantai panjang tiga memiliki lebar dua; tetapi simpul terpisah ketujuh menaikkan lebar menjadi tiga. Jadwal tiga slot dengan hanya dua pekerja mustahil karena total kapasitasnya enam. Sebaliknya, bila rantai pertama panjang empat dan kedua panjang dua, ditambah satu simpul terpisah, lebar tiga tetapi dua pekerja cukup menyelesaikan tujuh tugas dalam empat slot. Jadi lebar adalah maksimum potensi paralelisme suatu antirantai, bukan formula universal kapasitas.

## RDI08.04 — Poset, penutupan dan diagram Hasse

*Poset* berasal dari *partially ordered set*, himpunan berurutan parsial. Kata relasi menunjuk kumpulan pasangan terurut; kita tidak menyatakan semua pasangan harus mempunyai relasi.

Relasi ketat $\prec$ adalah urutan parsial ketat bila memenuhi:

- Irrefleksif: tidak ada $x\prec x$.
- Transitif: jika $x\prec y$ dan $y\prec z$, maka $x\prec z$.

Kedua sifat mengimplikasikan asimetri: $x\prec y$ meniadakan $y\prec x$. Jika keduanya benar, transitivitas menghasilkan $x\prec x$.

Relasi lemah $\preceq$ adalah urutan parsial bila refleksif, transitif, dan antisimetris:

```math
x\preceq y,\ y\preceq x\ \Longrightarrow\ x=y.
```

Dari relasi ketat, tambahkan pasangan $(x,x)$ untuk setiap $x$. Hasilnya relasi lemah. Dari relasi lemah, buang pasangan diagonal. Hasilnya relasi ketat. Pembuktian transitivitas saat membuang diagonal: jika $x\preceq y\preceq z$ dengan kedua perbandingan ketat dan $z=x$, antisimetris memaksa $x=y$, kontradiksi.

Untuk DAG, relasi $u\prec v$ berarti terdapat lintasan berarah positif dari $u$ ke $v$. Relasi ini transitif dan irrefleksif. Penutupan refleksif-transitif mengizinkan lintasan panjang nol dan menghasilkan poset lemah. Sisi awal sendiri belum tentu transitif.

**Diagram Hasse.** Untuk poset berhingga, tulis sisi dari $u$ ke $v$ hanya bila $u\prec v$ dan tidak ada $z$ dengan $u\prec z\prec v$. Kita mengatakan $v$ menutupi (*covers*) $u$. Diagram biasanya meletakkan unsur lebih besar di atas, tanpa menggambar semua sisi transitif.

Misalkan $\{1,2,3,6\}$ berurutan pembagian: $a\preceq b$ jika $a$ membagi $b$. Sisi penutup $1\to2$, $1\to3$, $2\to6$, $3\to6$. Sisi $1\to6$ tidak perlu, karena tersedia lintasan melalui 2 atau 3.

Mengapa penutupan transitif diagram Hasse memulihkan relasi? Untuk setiap $u\prec v$, jika tidak merupakan hubungan penutup, pilih $z$ di antaranya. Pecah menjadi $u\prec z$ dan $z\prec v$. Proses berhenti karena interval berhingga; lebih formal, induksi terhadap jumlah unsur antara dua ujung. Maka seluruh pasangan ketat mempunyai lintasan sisi penutup.

Mengapa transitive reduction (reduksi transitif) ini unik? Dalam setiap graf yang penutupan positifnya sama dengan relasi ketat, pasangan penutup harus menjadi sisi: suatu lintasan panjang dua atau lebih akan memberikan unsur antara. Semua sisi lain dapat dihapus karena telah dijangkau melalui sisi penutup. Dengan demikian graf minimum yang merepresentasikan relasi secara transitif unik.

Pada himpunan tak berhingga, argumen pemecahan interval mungkin tidak berakhir. Pada bilangan rasional dengan urutan biasa, tidak ada pasangan penutup: selalu terdapat rasional di tengah dua rasional berbeda. Maka diagram penutup kosong tidak memulihkan seluruh urutan tersebut.

## RDI08.05 — Downset, containment dan isomorfisme poset

*Containment* berarti hubungan termuat, atau inklusi himpunan. *Downset* (himpunan bawah) ialah subset $D$ dalam poset $P$ yang tertutup ke bawah: jika $y\in D$ dan $x\preceq y$, maka $x\in D$.

Himpunan bawah utama yang dibangkitkan oleh $a$ adalah

```math
\downarrow a=\{x\in P:x\preceq a\}.
```

Kita dapat mewakili setiap unsur poset sebagai suatu himpunan. Teorema representasinya:

```math
a\preceq b\quad\Longleftrightarrow\quad
\downarrow a\subseteq\downarrow b.
```

Bukti arah maju: jika $x\in\downarrow a$, berarti $x\preceq a$. Dengan $a\preceq b$ dan transitivitas, $x\preceq b$, sehingga $x\in\downarrow b$.

Bukti arah balik: $a\in\downarrow a$ karena refleksivitas. Jika inklusi benar, $a\in\downarrow b$. Artinya $a\preceq b$.

Representasi ini injektif. Jika $\downarrow a=\downarrow b$, berlaku kedua inklusi, sehingga $a\preceq b$ dan $b\preceq a$, maka $a=b$.

Isomorfisme (*iso-* sama, *morphē* bentuk) antara poset adalah bijeksi yang mempertahankan dan memantulkan urutan. Pemetaan $a\mapsto\downarrow a$ ialah isomorfisme antara $P$ dan koleksi himpunan bawah utamanya, berurutan inklusi. Tidak berarti setiap himpunan bawah merupakan himpunan bawah utama.

Contoh poset pembagian di atas, hasilnya:

```math
\downarrow1=\{1\},\quad
\downarrow2=\{1,2\},\quad
\downarrow3=\{1,3\},\quad
\downarrow6=\{1,2,3,6\}.
```

Subset $\{1,2,3\}$ adalah himpunan bawah, tetapi bukan utama.

Untuk urutan ketat, gunakan inklusi proper antara himpunan bawah utama yang tetap didefinisikan dengan relasi lemah. Jangan mengganti definisi menjadi semua pendahulu ketat. Pada antirantai dua unsur, keduanya mempunyai himpunan pendahulu ketat kosong, sehingga pemetaan itu tidak injektif.

**Epistemologi.** Isomorfisme tidak berarti benda aslinya sama secara fisik. Ia menyatakan struktur perbandingannya sama. Dengan ini kita boleh memindahkan teorema struktural tanpa menyamakan atribut luar seperti ukuran atau bahan.

## RDI08.06 — Urutan total, produk dan keterbandingan

Urutan parsial disebut total (*linear order*) jika setiap pasangan dapat dibandingkan: $a\preceq b$ atau $b\preceq a$. Kata total di sini berbeda dari relasi total sebagai relasi yang memberikan sedikitnya satu keluaran bagi setiap masukan.

Bilangan bulat dengan urutan biasa merupakan urutan total. Pembagian pada bilangan positif merupakan urutan parsial: 2 dan 3 tidak dapat dibandingkan. Inklusi subset juga tidak total jika ada dua subset masing-masing memiliki anggota yang tidak dimiliki yang lain.

Jika $P,Q$ poset, definisikan urutan produk pada $P\times Q$:

```math
(p,q)\preceq(p',q')\iff p\preceq_P p'\ \text{dan}\ q\preceq_Q q'.
```

Refleksivitas, transitivitas, dan antisimetris langsung mengikuti sifat di kedua koordinat. Namun, produk dua urutan total umumnya tidak total. Pada pasangan bilangan bulat, $(1,5)$ dan $(2,4)$ tidak dapat dibandingkan karena koordinat pertama dan kedua bertukar arah.

Urutan leksikografis membandingkan koordinat pertama dahulu, kemudian koordinat kedua jika yang pertama sama. Untuk dua urutan total, ini memberikan urutan total. Ia bukan urutan produk karena dapat memutuskan pasangan yang sebelumnya tidak sebanding.

Sebuah ekstensi linear dari poset berhingga adalah urutan total pada unsur yang sama yang mempertahankan semua hubungan lama. Ambil diagram Hasse dan pengurutan topologisnya; definisikan $u\preceq_L v$ bila posisi $u$ tidak lebih besar daripada posisi $v$. Seluruh relasi lama dipertahankan karena lintasan sisi penutup. Ekstensi tidak harus unik.

Contoh tiga bahan dengan pasangan (biaya, waktu) yang lebih kecil dianggap lebih baik: $(3,8),(4,5),(6,6)$. Pasangan pertama dan kedua tidak sebanding; kedua lebih baik pada kedua koordinat daripada ketiga. Urutan produk adalah parsial. Jika dua benda berbeda mempunyai pasangan yang sama, pembandingan koordinat pada benda tersebut hanya menghasilkan preorder, bukan antisimetris: kedua arah benar tetapi benda berbeda. Gunakan kelas ekivalen pasangan sama, atau pemecah seri bila memang hendak menghasilkan urutan total.

## RDI08.07 — Relasi ekuivalen, quotient dan SCC

Relasi ekuivalen $\sim$ memenuhi refleksivitas, simetri, transitivitas. Simetri berbeda dari antisimetris poset: hubungan dua arah tidak mewajibkan unsur identik.

Kelas ekuivalen suatu unsur $a$ ialah

```math
[a]=\{x:x\sim a\}.
```

Kelas selalu tidak kosong. Bila dua kelas bertumpang tindih, pilih $z$ dalam keduanya. Untuk setiap $x$ pada kelas pertama, transitivitas dan simetri menghasilkan $x\sim z\sim b$, jadi $x$ pada kelas kedua. Arah inklusi lain sama. Maka dua kelas identik atau saling lepas. Seluruh kelas mempartisi himpunan.

Sebaliknya, diberikan partisi menjadi blok tidak kosong saling lepas yang menutupi himpunan, definisikan $x\sim y$ jika berada dalam blok yang sama. Refleksivitas, simetri, transitivitas berlaku. Himpunan kelas disebut quotient (hasil bagi), dinotasikan $X/{\sim}$.

Jika $f:X\to Y$ fungsi total, definisikan $x\sim_f y$ jika $f(x)=f(y)$. Kesamaan keluaran memenuhi tiga sifat ekuivalensi. Kelas-kelas ialah serat dari nilai keluaran yang benar-benar dicapai.

Contoh $f:\{0,1,2,3,4,5\}\to\{0,1,2\}$, $f(x)=x\bmod3$. Kelasnya $\{0,3\},\{1,4\},\{2,5\}$.

Pada graf berarah umum, relasi ketercapaian yang mengizinkan panjang nol refleksif dan transitif, tetapi mungkin tidak antisimetris. Definisikan $u\sim v$ bila keduanya saling mencapai. Relasi ini ekuivalen; transitivitas diperoleh dengan menyambungkan lintasan masing-masing arah.

Kelas-kelasnya disebut *strongly connected components* (SCC), komponen terhubung kuat. Setelah setiap kelas diganti dengan satu simpul, tambahkan sisi antar kelas jika ada sisi lama antara anggotanya; abaikan sisi internal. Graf hasil disebut graf kondensasi.

**Teorema kondensasi.** Graf kondensasi ialah DAG. Bila ada siklus kelas berbeda, kita dapat menyambungkan sisi antarkelas dan lintasan internal dalam setiap SCC. Semua kelas dalam siklus menjadi saling mencapai. Mereka harus menjadi satu SCC, kontradiksi.

Jadi ketercapaian pada quotient SCC adalah poset. Hubungan antisimetris baru muncul setelah mengidentifikasi unsur yang saling mencapai.

Contoh sisi $a\to b$, $b\to a$, $b\to c$, $c\to d$, $d\to c$, $d\to e$: kelas $A=\{a,b\}$, $B=\{c,d\}$, $C=\{e\}$. Kondensasinya $A\to B\to C$. Pengurutan topologis dapat dilakukan atas kelas, bukan atas seluruh simpul awal.

**Batas.** Quotient mengikuti relasi tertentu. Pengelompokan simpul berdasarkan warna yang kebetulan sama, misalnya, belum tentu menghasilkan kondensasi DAG. Jangan mengganti SCC oleh pengelompokan visual tanpa bukti.

## Latihan bertahap

Gunakan definisi dan pembuktian, bukan hanya gambar. Pada soal yang meminta contoh, jawaban lain boleh benar jika memenuhi semua kondisi.

1. Uji apakah graf $a\to b,b\to c,a\to c$ merupakan DAG.
2. Apakah graf $x\to y,y\to z,z\to x$ memiliki pengurutan topologis?
3. Susun satu urutan topologis untuk $a\to d,b\to d,b\to c$.
4. Daftar seluruh urutan sah graf tiga simpul dengan hanya sisi $a\to b$.
5. Berikan DAG dua simpul yang tidak memiliki minimum.
6. Bilamana sebuah graf dengan sisi $a\to b,c\to b$ memiliki urutan dengan $b$ di awal?
7. Jelaskan mengapa sisi $x\to x$ mencegah urutan topologis.
8. Apakah penghapusan sembarang satu simpul DAG dapat menciptakan siklus?
9. Hitung kedalaman graf rantai empat simpul.
10. Untuk sisi $a\to c,b\to d,c\to e,d\to e$, tentukan semua kedalaman.
11. Tambahkan $e\to f$ pada soal 10. Berapa durasi unit optimum?
12. Dapatkah $a,e$ pada soal 10 ditempatkan pada slot sama?
13. Pada graf soal 10 dengan satu pekerja saja, berapa waktu minimum?
14. Buktikan rantai maksimum graf berhingga tidak lebih panjang daripada jumlah seluruh simpul.
15. Tentukan tinggi dan lebar antirantai lima simpul.
16. Tentukan tinggi dan lebar rantai enam simpul.
17. Dua rantai terpisah, ukuran 3 dan 5. Tentukan tinggi, lebar.
18. Poset 27 unsur memiliki tinggi 4. Beri batas bawah lebar.
19. Poset 20 unsur memiliki lebar 3. Beri batas bawah tinggi.
20. Dapatkah poset 19 unsur memiliki tinggi 4 dan lebar 4?
21. Bangun poset sembilan unsur dengan tinggi dan lebar 3.
22. Buktikan minimal satu dari tinggi dan lebar pada poset 50 unsur paling sedikit 8.
23. Uji apakah relasi $<$ pada bilangan bulat merupakan urutan ketat.
24. Uji apakah $\ne$ pada $\{1,2,3\}$ merupakan urutan ketat.
25. Uji apakah pembagian pada bilangan bulat positif merupakan urutan lemah.
26. Buat relasi refleksif dan simetris yang tidak antisimetri.
27. Tentukan penutupan positif graf $a\to b,b\to c$.
28. Tulis sisi Hasse poset pembagian $\{1,2,4,8\}$.
29. Tulis sisi Hasse poset inklusi seluruh subset $\{p,q\}$.
30. Jelaskan mengapa menambahkan diagonal pada urutan ketat masih transitif.
31. Hitung $\downarrow4$ pada poset pembagian $\{1,2,3,4,6,12\}$.
32. Hitung $\downarrow6$ pada poset soal 31.
33. Apakah $\downarrow4\subseteq\downarrow6$?
34. Berikan himpunan bawah bukan utama pada poset soal 31.
35. Mengapa himpunan pendahulu ketat antirantai tiga unsur tidak memberi representasi injektif?
36. Jika dua poset isomorfik, jelaskan mengapa tinggi keduanya sama.
37. Apakah $(2,1)\preceq(3,1)$ dalam urutan produk bilangan bulat?
38. Bandingkan $(2,8)$ dan $(3,7)$ dalam urutan produk.
39. Bandingkan pasangan soal 38 secara leksikografis.
40. Susun ekstensi linear selain $1,2,3,6$ dari poset pembagian $\{1,2,3,6\}$.
41. Beri dua benda berbeda dengan atribut sama yang menggagalkan antisimetris.
42. Uji apakah relasi sama sisa modulo 4 merupakan ekuivalensi pada bilangan bulat.
43. Tuliskan kelas modulo 4 pada $\{0,\ldots,9\}$.
44. Partisi $\{\{a,b\},\{c\}\}$ mendefinisikan berapa pasangan relasi terurut?
45. Mengapa kelas ekuivalen selalu memuat wakilnya?
46. Untuk $f(x)=x^2$ pada $\{-2,-1,0,1,2\}$, tulis kelas berdasarkan kesamaan keluaran.
47. Tentukan SCC graf rantai $a\to b\to c$.
48. Tentukan SCC graf $a\leftrightarrow b,\ b\to c,\ c\leftrightarrow d$; notasi panah dua arah berarti dua sisi.
49. Tentukan SCC satu siklus berarah empat simpul.
50. Mengapa graf kondensasi tidak boleh memiliki siklus antara dua kelas berbeda?

## Pembahasan latihan

**1.** Ya. Daftar $a,b,c$ memenuhi seluruh sisi; keberadaan urutan membuktikan asiklik.

**2.** Tidak. Syarat posisi meningkat di sepanjang tiga sisi kembali ke $x$.

**3.** Salah satu daftar ialah $b,a,d,c$. Posisi awal $b$ mendahului $d,c$ dan $a$ mendahului $d$.

**4.** $a,b,c$; $a,c,b$; $c,a,b$. Tiga permutasi lain menempatkan $b$ sebelum $a$.

**5.** Dua simpul tanpa sisi. Keduanya minimal, tidak ada yang mendahului simpul lainnya.

**6.** Tidak pernah. Dua sisi masuk membuat $b$ bukan sumber pada langkah pertama.

**7.** Syarat posisi menjadi $s(x)<s(x)$, mustahil.

**8.** Tidak. Semua sisi dan simpul yang tersisa juga terdapat sebelum penghapusan, sehingga siklus baru tidak mungkin.

**9.** Kedalaman sepanjang rantai adalah $1,2,3,4$.

**10.** $d(a)=d(b)=1$, $d(c)=d(d)=2$, $d(e)=3$. Untuk $e$, maksimum dua pendahulu adalah 2.

**11.** Kedalaman $f=4$. Batas rantai dan konstruksi kedalaman memberi optimum 4.

**12.** Tidak. Terdapat lintasan $a\to c\to e$ sehingga slot $e$ harus lebih besar.

**13.** Lima slot. Ada lima tugas berdurasi unit dan satu pekerja; urutan topologis mencapai batas.

**14.** Rantai adalah subset simpul. Ukurannya tidak mungkin melebihi ukuran himpunan seluruh simpul.

**15.** Tinggi 1, lebar 5.

**16.** Tinggi 6, lebar 1.

**17.** Tinggi 5, lebar 2. Rantai tak dapat melompat antar komponen; antirantai mengambil maksimal satu dari setiap rantai.

**18.** $w\ge\lceil27/4\rceil=7$.

**19.** $h\ge\lceil20/3\rceil=7$.

**20.** Tidak, $19>4\cdot4$.

**21.** Tiga rantai terpisah, masing-masing berukuran tiga.

**22.** Bila keduanya maksimal 7, maka $hw\le49$, padahal $n=50$.

**23.** Ya. $x<x$ salah dan transitivitas berlaku.

**24.** Tidak. Misalnya $1\ne2$ dan $2\ne1$ tetapi $1\ne1$ salah.

**25.** Ya. Setiap positif membagi dirinya, pembagian transitif, dan dua bilangan positif saling membagi hanya jika sama.

**26.** Relasi semua pasangan pada himpunan dua unsur. Kedua arah untuk dua unsur berbeda melanggar antisimetris.

**27.** $\{(a,b),(b,c),(a,c)\}$.

**28.** $1\to2,2\to4,4\to8$. Pasangan lain dapat dijangkau melalui sisi ini.

**29.** Empat sisi: $\varnothing\to\{p\}$, $\varnothing\to\{q\}$, $\{p\}\to\{p,q\}$, $\{q\}\to\{p,q\}$.

**30.** Jika salah satu hubungan dalam premis adalah diagonal, kesimpulannya sama dengan hubungan lain. Jika keduanya bukan diagonal, transitivitas awal berlaku.

**31.** $\{1,2,4\}$.

**32.** $\{1,2,3,6\}$.

**33.** Tidak: 4 tidak berada dalam himpunan kanan dan 4 tidak membagi 6.

**34.** $\{1,2,3\}$ tertutup ke bawah, tetapi tidak sama dengan downset utama unsur manapun.

**35.** Ketiga himpunan pendahulu ketat kosong, sehingga tiga unsur berbeda memperoleh citra sama.

**36.** Bijeksi yang mempertahankan dan memantulkan urutan membawa setiap rantai ke rantai berukuran sama, juga arah invers. Kedua maksimum sama.

**37.** Ya, kedua koordinat memenuhi ketidaksamaan lemah.

**38.** Tidak sebanding; koordinat pertama naik, kedua turun.

**39.** $(2,8)$ lebih dahulu karena koordinat pertama 2 lebih kecil daripada 3.

**40.** $1,3,2,6$. Keduanya 2 dan 3 harus di antara 1 dan 6, tetapi saling tidak sebanding.

**41.** Dua buku berbeda yang sama-sama memiliki (harga, berat) $(5,2)$. Perbandingan atribut berlaku kedua arah, walaupun buku berbeda.

**42.** Ya. Kesamaan sisa setara dengan kesamaan keluaran fungsi sisa total.

**43.** $\{0,4,8\}$, $\{1,5,9\}$, $\{2,6\}$, $\{3,7\}$.

**44.** $2^2+1^2=5$: empat pasangan dalam blok pertama, satu dalam blok kedua.

**45.** Refleksivitas memberi $a\sim a$.

**46.** $\{-2,2\},\{-1,1\},\{0\}$.

**47.** $\{a\},\{b\},\{c\}$. Tidak ada lintasan balik antara simpul berbeda.

**48.** $\{a,b\}$ dan $\{c,d\}$; kondensasinya satu sisi dari kelas pertama ke kelas kedua.

**49.** Satu kelas berisi semua empat simpul karena setiap simpul dapat mengelilingi siklus menuju simpul lain.

**50.** Siklus antarkelas memberikan lintasan kedua arah antara anggota kelas tersebut (sambungkan sisi antar kelas dengan lintasan internal), sehingga mereka harus berada dalam satu kelas.

## Evaluasi mandiri

Kerjakan tanpa membaca kunci. Beri empat poin per soal: satu untuk definisi tepat, dua untuk penalaran, satu untuk simpulan. Target 32 dari 40. Kesalahan pada pembuktian perlu diperbaiki sekalipun jawaban numerik benar.

1. Buktikan bahwa graf berarah berhingga tidak kosong tanpa sumber tidak dapat mempunyai urutan topologis.
2. Untuk graf dengan sisi $p\to r,q\to r,q\to s,r\to u,s\to u,p\to t,t\to v,u\to v$, hitung kedalaman, slot optimum, dan tunjuk satu rantai kritis.
3. Sebuah poset berisi 72 unsur dan tinggi paling banyak 8. Buktikan keberadaan antirantai minimal sembilan unsur. Beri contoh batas tepat.
4. Buktikan graf penutup dari poset berhingga tidak dapat kehilangan suatu sisi penutup tanpa mengubah penutupan positif.
5. Pada poset pembagian $\{1,2,3,5,6,10,15,30\}$, tentukan semua sisi Hasse dan $\downarrow15$.
6. Buktikan pemetaan $a\mapsto\downarrow a$ memantulkan urutan serta injektif.
7. Beri poset produk empat unsur yang bukan total. Susun dua ekstensi linear berbeda.
8. Jika fungsi $f:X\to Y$ total, buktikan bahwa quotient berdasarkan kesamaan keluaran bijektif dengan citra $f(X)$.
9. Graf berarah memiliki sisi $a\to b,b\to c,c\to a,c\to d,d\to e,e\to d,e\to f,g\to f$. Temukan SCC dan kondensasi; berapa sumber dan berapa minimal?
10. Tunjukkan mengapa mengambil kelompok berdasarkan ketercapaian satu arah saja bukan pembentukan kelas ekuivalen pada graf umum. Buktikan bagaimana syarat arah balik memperbaikinya.

## Pembahasan evaluasi

**1.** Dalam daftar topologis, simpul pertama tidak mungkin memiliki sisi masuk: pangkal sisi itu harus lebih awal, padahal daftar tidak memiliki posisi sebelum pertama. Karena tidak ada sumber, tidak mungkin ada simpul pertama.

**2.** Mulai dari sumber $p,q$. Perhitungan:

```math
d(p)=d(q)=1,\quad d(r)=d(s)=d(t)=2,\quad d(u)=3,\quad d(v)=4.
```

Slot optimum adalah $\{p,q\}$, $\{r,s,t\}$, $\{u\}$, $\{v\}$. Rantai kritis $p,r,u,v$ berukuran 4, sehingga tidak mungkin selesai dalam tiga slot.

**3.** Partisi kedalaman memiliki paling banyak delapan antirantai. Andaikan semuanya berisi maksimal delapan unsur, total maksimal 64, kontradiksi. Setidaknya satu berisi sembilan. Contoh sembilan rantai terpisah berukuran delapan: 72 unsur, tinggi 8 dan lebar 9.

**4.** Bila sisi penutup $u\to v$ hilang tetapi $u\prec v$ masih dijangkau, lintasan pengganti harus memiliki simpul tengah $z$. Ini memberikan $u\prec z\prec v$, melanggar definisi penutup. Karena itu setiap sisi penutup wajib.

**5.** Lapisan pertama $\{1\}$, kedua $\{2,3,5\}$, ketiga $\{6,10,15\}$, terakhir $\{30\}$. Sisi: 1 ke 2,3,5; 2 ke 6,10; 3 ke 6,15; 5 ke 10,15; 6,10,15 masing-masing ke 30. Total 12 sisi. $\downarrow15=\{1,3,5,15\}$.

**6.** Dari inklusi $\downarrow a\subseteq\downarrow b$ dan $a\in\downarrow a$ (refleksif), kita peroleh $a\preceq b$. Jika citra dua unsur sama, kedua inklusi memberi $a\preceq b$ dan $b\preceq a$. Antisimetris memberi kesamaan unsur, jadi injektif.

**7.** Ambil $\{0,1\}^2$. Pasangan $(0,1),(1,0)$ tidak sebanding. Dua daftar:

```math
(0,0),(0,1),(1,0),(1,1)
```

```math
(0,0),(1,0),(0,1),(1,1).
```

Keduanya mempertahankan semua relasi produk.

**8.** Definisikan $F([x])=f(x)$. Ia terdefinisi baik karena semua wakil kelas sama keluaran. Jika $F([x])=F([y])$, maka $x\sim y$ sehingga kelas sama, jadi injektif. Setiap $z\in f(X)$ memiliki $x$ dengan $f(x)=z$, sehingga surjektif ke citra. Tidak harus surjektif ke seluruh kodomain $Y$.

**9.** Kelas $A=\{a,b,c\}$, $B=\{d,e\}$, $C=\{f\}$, $D=\{g\}$. Kondensasi memiliki sisi $A\to B$, $B\to C$, $D\to C$. Sumber A dan D. Minimal terhadap urutan ketercapaian ialah A dan D juga: masing-masing tanpa pendahulu.

**10.** Pada graf $a\to b$, $a$ mencapai $b$ tetapi $b$ tidak mencapai $a$. Ketercapaian tidak simetris, jadi bukan ekuivalensi. Definisikan $a\sim b$ bila masing-masing mencapai yang lain. Refleksif dengan lintasan nol; simetri langsung dari definisi; transitivitas karena lintasan $a\leadsto b\leadsto c$ dan $c\leadsto b\leadsto a$ dapat disambung. Maka relasi baru ekuivalen.

## Kredit dan batas cakupan sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, edisi 18 Mei 2015, MIT, Bab 9 §§9.4–9.11, halaman cetak 326–343. [PDF resmi MIT OpenCourseWare](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).

Rujukan substantif: pengurutan dan DAG; rantai, antirantai dan penjadwalan; urutan ketat/lemah dan representasi melalui himpunan; urutan total, ekuivalensi. Contoh, pembuktian penjelas dan latihan di sini disusun ulang secara orisinal; bukan salinan tabel atau soal buku.

Penjelasan syarat slot mempertegas Definisi 9.5.7 halaman 333: dua tugas yang dapat dibandingkan tidak boleh memiliki slot yang sama. Batas tinggi-lebar mengikuti pelapisan; identitas partisi antirantai dibedakan dari teorema dual Dilworth. Reduksi transitif dan keterbatasan pada poset tak berhingga serta quotient SCC diperinci sebagai pengayaan konseptual.

Cakupan tidak mengklaim algoritme jadwal dengan sumber daya terbatas ataupun pembuktian semua teorema graf lanjutan.
