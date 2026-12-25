# Bab 8.2 B — Matching dan konflik pilihan

Ketika beberapa peserta perlu mendapatkan satu tempat masing-masing, kita tidak hanya menghitung jumlah tempat. Kita perlu memeriksa hubungan kelayakan: peserta mana boleh atau mampu mengerjakan tugas mana.

Pada bab ini, kita juga membedakan kelayakan alokasi dari preferensi. Alokasi yang sah belum tentu stabil terhadap preferensi kedua pihak.

## RDI08.18 — Matching bipartit dan teorema Hall

*Matching* adalah himpunan sisi yang tidak berbagi simpul. Pada graf bipartit $G=(L\cup R,E)$, matching memasangkan unsur kiri dengan unsur kanan tanpa pengulangan.

Matching maksimal (*maximal matching*) berarti tidak dapat ditambah sisi baru tanpa konflik. Matching maksimum (*maximum matching*) berarti mempunyai ukuran terbesar di antara semua matching. Maksimal belum tentu maksimum.

Contoh $L=\{a,b\},R=\{x,y\}$ dengan sisi $ax,ay,bx$. Matching $\{ax\}$ maksimal (sisi tersisa berbagi ujung dengannya), tetapi bukan maksimum karena $\{ay,bx\}$ berukuran dua.

Matching sempurna menutupi semua simpul di kedua bagian. Matching yang menutupi seluruh $L$ disebut matching pemenuh kiri; ia tidak harus sempurna jika bagian kanan lebih besar.

Untuk $S\subseteq L$, definisikan himpunan tetangganya:

```math
N(S)=\{r\in R:\exists s\in S,\ \{s,r\}\in E\}.
```

**Teorema Hall.** Ada matching yang menutupi seluruh $L$ jika dan hanya jika untuk setiap $S\subseteq L$ berlaku $|N(S)|\ge |S|$.

Arah perlu mudah: jika semua anggota $S$ mendapat pasangan berbeda, paling sedikit $|S|$ tetangga harus tersedia.

Arah cukup kita buktikan dengan induksi terhadap $n=|L|$. Untuk $n=0$, matching kosong menutupi kiri. Untuk $n=1$, syarat Hall memastikan satu tetangga.

Asumsikan teorema untuk jumlah kiri lebih kecil. Ada dua kasus.

**Kasus 1: ada subset tak kosong proper $S$ yang ketat**, yakni $|N(S)|=|S|$. Graf bipartit terinduksi pada $S$ dan $N(S)$ mewarisi syarat Hall, sebab semua tetangga subset $S$ memang ada di $N(S)$. Induksi memberi matching pemenuh $S$.

Hapus $S$ dan $N(S)$. Kita tunjukkan syarat Hall pada sisa. Untuk setiap $T\subseteq L\setminus S$,

```math
|N(T)\setminus N(S)|
=|N(S\cup T)|-|N(S)|
\ge |S|+|T|-|S|=|T|.
```

Maka induksi memberi matching pemenuh kiri yang tersisa. Kedua matching tidak berbagi simpul, sehingga gabungannya memenuhi semua $L$.

**Kasus 2: semua subset tak kosong proper memiliki tetangga lebih banyak daripada anggotanya.** Pilih sembarang $a\in L$ dan tetangga $b\in R$ (ada karena Hall). Pasangkan keduanya dan hapus mereka. Setiap subset tak kosong $T$ dari kiri tersisa adalah proper di $L$, sehingga sebelumnya $|N(T)|\ge |T|+1$. Penghapusan satu simpul kanan menghilangkan maksimal satu tetangga. Jadi masih $|N'(T)|\ge|T|$. Induksi memberi matching pemenuh kiri tersisa. Tambahkan sisi $ab$.

Dua kasus meliputi semuanya. Bukti selesai.

Contoh $L=\{a,b,c\}$, $R=\{x,y,z,w\}$ dengan tetangga $a:\{x,y\}$, $b:\{x\}$, $c:\{y,z\}$. Untuk subset $\{b\}$ berlaku kesamaan. Pasangkan $b$ dengan $x$, hapus keduanya; $a$ kini hanya memiliki $y$, dan $c$ bisa memperoleh $z$. Matching $\{bx,ay,cz\}$ menutupi kiri, bukan seluruh kanan.

**Akibat derajat.** Andaikan setiap simpul kiri berderajat paling sedikit $d>0$, setiap simpul kanan berderajat paling banyak $d$. Untuk $S\subseteq L$, hitung sisi yang keluar dari $S$. Paling sedikit $d|S|$, dan paling banyak $d|N(S)|$ karena semua ujung kanan berada pada $N(S)$. Membagi dengan $d>0$ memberi syarat Hall.

Khusus graf bipartit reguler derajat $d>0$, penghitungan sisi memberi $d|L|=d|R|$, jadi ukuran kedua bagian sama. Hall memberi matching sempurna.

Syarat $d>0$ penting. Jika $L$ berisi satu simpul terisolasi dan $R$ kosong, semua derajat nol tetapi tidak ada matching pemenuh kiri.

Algoritme dan pembuktian kebenaran berbeda. Teorema Hall menjawab keberadaan. Kita tidak mengklaim bahwa memeriksa semua subset adalah cara efisien untuk graf besar. Pada algoritme matching maksimum, lintasan augmentasi mengganti sisi terpilih dan tak terpilih; pembuktian formal optimalitas algoritme menjadi topik tersendiri.

## RDI08.19 — Stabilitas matching dan contoh kegagalan

Sekarang diasumsikan ada $n$ peserta dan $n$ proyek, masing-masing memiliki peringkat ketat dan lengkap terhadap pihak lain. Setiap peserta maupun proyek hanya mendapat satu pasangan. Peringkat ketat berarti tidak ada seri; lengkap berarti setiap pihak diurutkan.

Matching sempurna belum tentu stabil.

Sebuah pasangan $(p,q)$ yang tidak dipasangkan disebut *blocking pair* (pasangan pemblokir) jika peserta $p$ lebih menyukai proyek $q$ daripada pasangan sekarang, dan proyek $q$ juga lebih menyukai $p$ daripada peserta pasangannya sekarang. Matching stabil berarti tidak memiliki pasangan pemblokir.

Contoh dua peserta A,B dan dua proyek X,Y:

- A: X lebih disukai daripada Y.
- B: Y lebih disukai daripada X.
- X: A lebih disukai daripada B.
- Y: B lebih disukai daripada A.

Matching A–Y, B–X sempurna tetapi tidak stabil: A dan X saling menginginkan satu sama lain dibandingkan pasangan sekarang. Matching A–X, B–Y stabil.

Stabil bukan sama dengan memaksimalkan jumlah skor. Stabilitas menguji preferensi relatif dua pihak; skor numerik tidak ditentukan oleh daftar peringkat saja.

Penting pula bahwa teorema stabilitas yang akan dibuktikan berlaku pada model bipartit. Pada *stable roommates* (satu kelompok orang yang saling memilih partner), matching stabil mungkin tidak ada.

Contoh empat orang A,B,C,D, peringkat:

- A: B, C, D.
- B: C, A, D.
- C: A, B, D.
- D: A, B, C.

Ada tiga cara memasangkan seluruh kelompok. Uji masing-masing:

- AB dan CD diblokir BC: B memilih C di atas A, C memilih B di atas D.
- AC dan BD diblokir AB: A memilih B di atas C, B memilih A di atas D.
- AD dan BC diblokir AC: A memilih C di atas D, C memilih A di atas B.

Tidak ada matching stabil. Jadi jumlah peserta genap dan preferensi lengkap saja tidak menjamin stabilitas ketika struktur dua pihak tidak ada.

## RDI08.20 — Deferred acceptance, invariant dan terminasi

Metode Gale–Shapley sering disebut *deferred acceptance*, penerimaan yang ditunda. Proyek boleh memegang pengajuan sementara, tetapi pasangan belum final sampai proses berhenti.

Prosedur pada dua pihak berukuran sama dengan peringkat lengkap dan ketat:

1. Pilih peserta bebas yang masih memiliki proyek yang belum diajukan.
2. Ia mengajukan ke pilihan tertinggi yang belum dicoba.
3. Jika proyek belum memegang peserta, ia menerima sementara.
4. Jika proyek memegang peserta lain, ia mempertahankan peserta yang lebih disukainya dan menolak yang lain.
5. Ulangi selama ada peserta bebas.

Setiap peserta mengajukan pada proyek yang sama paling banyak sekali. Jadi maksimal $n^2$ pengajuan. Proses pasti berhenti.

Invarian pertama: setiap peserta memegang paling banyak satu hubungan sementara dan setiap proyek juga paling banyak satu.

Invarian kedua: begitu menerima sementara, proyek tidak menjadi kosong lagi. Ia hanya mempertahankan atau menukar dengan peserta yang lebih disukai.

Invarian ketiga: peserta mengajukan mengikuti urutan preferensinya, dari terbaik ke terburuk; daftar proyek yang telah dicoba menjadi semakin panjang.

Mengapa tidak ada peserta bebas setelah semua kemungkinan habis? Andaikan peserta $p$ bebas dan telah ditolak semua $n$ proyek. Setiap proyek pernah menerima pengaju dan menurut invarian kedua sekarang masih memegang seseorang. Maka $n$ proyek memegang $n$ peserta berbeda. Padahal $p$ bebas, berarti paling banyak $n-1$ peserta dipegang. Kontradiksi.

Jadi proses menghasilkan matching sempurna.

**Bukti stabilitas.** Andaikan $(p,q)$ adalah pasangan pemblokir pada hasil akhir. Karena $p$ lebih menyukai $q$ daripada proyek akhirnya, ia pasti telah mengajukan ke $q$ lebih awal dan ditolak, atau kemudian diganti. Ketika ditolak, $q$ mempertahankan peserta yang lebih baik menurut peringkatnya. Sesudah itu kualitas peserta yang dipegang $q$ hanya meningkat. Maka $q$ pada akhir lebih menyukai pasangannya daripada $p$. Ini bertentangan dengan definisi blocking pair. Jadi hasil stabil.

Contoh tiga peserta:
- A: X,Y,Z.
- B: X,Z,Y.
- C: Y,X,Z.

Proyek:
- X: B,A,C.
- Y: A,C,B.
- Z: C,B,A.

Jalankan dalam urutan bebas A,B,C. A mengajukan X, dipegang. B mengajukan X, X memilih B dan A bebas. C mengajukan Y, dipegang. A mengajukan Y, Y memilih A sehingga C bebas. C mengajukan X, X tetap memilih B. C mengajukan Z dan dipegang. Hasil A–Y, B–X, C–Z. Enam pengajuan. Uji stabilitas: A lebih suka X tetapi X memilih B. C lebih suka Y dan X tetapi keduanya memilih pasangan sekarang. B mendapat pilihan pertama. Tidak ada pengajuan yang dapat menjadi blocking pair.

**Batas.** Dengan daftar tidak lengkap, ketidakseimbangan ukuran, atau seri preferensi, definisi penolakan, stabilitas, dan jaminan hasil sempurna perlu disesuaikan. Teorema di sini tidak otomatis memberikan semua pihak pasangan dalam model tersebut.

## RDI08.21 — Optimalitas proposer dan batas utilitas

Proposer adalah pihak yang mengajukan (peserta). Receiver adalah pihak yang memegang/menolak pengajuan (proyek). Deferred acceptance memihak struktur pengajuan dalam arti matematis yang sangat tertentu.

**Lemma penolakan.** Jika proyek $q$ menolak peserta $p$ pada proses, tidak ada matching stabil yang memasangkan $p$ dengan $q$.

Buktikan melalui penolakan pertama yang melanggar klaim. Andaikan $q$ menolak $p$ tetapi ada matching stabil $M$ dengan $M(p)=q$. Saat menolak, $q$ memegang peserta $p'$ yang lebih disukai daripada $p$.

Ketika $p'$ mengajukan pada $q$, ia sudah ditolak semua proyek yang lebih disukainya daripada $q$. Penolakan tersebut terjadi lebih awal daripada penolakan yang kita pilih. Berdasarkan pilihan penolakan salah pertama, tidak satu pun pasangan yang ditolak sebelumnya dapat muncul pada matching stabil manapun.

Dalam $M$, $p'$ tidak dapat dipasangkan dengan $q$ karena $q$ sudah bersama $p$. Ia juga tidak dapat memperoleh proyek yang lebih disukainya daripada $q$, sebab telah ditolak oleh semua itu. Jadi $p'$ lebih menyukai $q$ daripada pasangannya di $M$. Tetapi $q$ lebih menyukai $p'$ daripada $p$. Pasangan $(p',q)$ memblokir $M$. Kontradiksi.

Akibat: setiap proposer menerima pasangan terbaik di antara semua pasangan yang mungkin baginya dalam suatu matching stabil. Alasannya, semua proyek yang ia sukai lebih tinggi daripada hasil akhir telah menolaknya, sehingga menurut lemma tidak bisa menjadi pasangan stabil.

Ini juga menunjukkan hasil peserta tidak bergantung pada urutan pemilihan peserta bebas: setiap eksekusi memberi matching stabil yang masing-masing proposer-optimal. Karena preferensi ketat, pilihan stabil terbaik unik bagi tiap peserta. Maka matching akhir sama.

**Receiver-pessimal.** Setiap receiver mendapat pasangan terburuk di antara pasangan yang mungkin baginya pada matching stabil. Andaikan ada matching stabil $M$ yang memberi proyek $q$ peserta $p$ yang lebih buruk daripada peserta hasil deferred acceptance $p'$. Peserta $p'$ pada hasil proposer-optimal memperoleh $q$. Jika $M$ tidak memasangkannya pada $q$, ia lebih suka $q$ daripada pasangan $M$. Dan $q$ lebih suka $p'$ daripada $p$, sehingga memblokir $M$. Kontradiksi.

Contoh dua peserta A,B:
- A: X,Y; B: Y,X.
- X: B,A; Y: A,B.

Ada dua matching stabil. Jika peserta mengajukan, A–X, B–Y memberi pilihan pertama peserta. Jika proyek mengajukan (peran dibalik), A–Y, B–X memberi pilihan pertama proyek. Keduanya stabil karena setiap potensi blocking pair tidak diinginkan oleh paling sedikit satu pihak.

Optimalitas proposer hanya dibandingkan dengan matching stabil lain, bukan semua matching, bukan distribusi utilitas sosial, bukan keadilan menurut suatu ukuran eksternal. Bila dua proyek berbeda peringkat hanya satu posisi, daftar ordinal tidak memberi tahu jarak nilai antara preferensi tersebut.

## RDI08.22 — Pewarnaan graf dan batas greedy

Pewarnaan simpul dengan $k$ warna adalah fungsi $c:V\to\{1,\ldots,k\}$ sedemikian sehingga setiap sisi menghubungkan warna berbeda. Bilangan kromatik $\chi(G)$ adalah minimum jumlah warna yang diperlukan. Untuk graf kosong, konvensi $\chi=0$.

Salah satu aplikasi abstrak ialah penjadwalan kegiatan yang tidak kompatibel. Simpul berarti kegiatan; sisi berarti dua kegiatan tidak boleh memakai slot yang sama. Warna berarti slot. Model ini bukan graf ketergantungan DAG: tidak ada relasi mendahului, hanya konflik simultan.

Clique adalah subset simpul yang setiap pasangnya bertetangga. Jika clique berukuran $r$, seluruh anggota perlu warna berbeda. Maka

```math
\chi(G)\ge\omega(G),
```

dengan $\omega(G)$ ukuran clique terbesar.

Batas ini tidak selalu tepat. Siklus lima memiliki clique maksimum dua karena tidak ada segitiga, tetapi tidak bipartit, jadi $\chi\ge3$. Tiga warna cukup, sehingga $\chi=3$.

Batas atas: jika graf tidak kosong memiliki derajat maksimum $\Delta$, maka $\chi\le\Delta+1$.

Bukti konstruktif *greedy* (pilihan lokal). Susun simpul dalam urutan sembarang. Warnai tiap simpul dengan salah satu dari $\Delta+1$ warna yang belum dipakai tetangga yang sudah diwarnai. Karena simpul memiliki maksimal $\Delta$ tetangga, paling banyak $\Delta$ warna terlarang. Selalu ada warna tersisa. Setelah semua simpul diwarnai, setiap sisi sah karena ujung yang diwarnai belakangan menghindari warna ujung sebelumnya.

Greedy tidak selalu optimum. Ambil path empat simpul $a-b-c-d$. Urutan $a,d,b,c$ dengan pilihan warna terkecil: $a=1,d=1,b=2,c=3$ karena $c$ bertetangga dengan $b$ dan $d$. Padahal warna bergantian $1,2,1,2$ cukup.

Contoh konflik lima sesi: sisi AB, BC, CD, DE, EA (siklus lima). Dua slot tidak cukup; tiga slot cukup. Warnai A=1, B=2, C=1, D=2, E=3. Maka kebutuhan optimum tiga slot menurut model.

Dalam alokasi register abstrak, simpul dapat berarti nilai yang perlu disimpan dan sisi berarti dua nilai hidup bersamaan sehingga tidak boleh berbagi lokasi. Pewarnaan memberi alokasi jika tersedia sejumlah warna. Namun waktu hidup, arsitektur, register kelas khusus dan kondisi aktual memerlukan model yang lebih kaya.

### Ringkasan

Matching mengatur alokasi satu-ke-satu. Stabilitas memperhitungkan preferensi dua pihak. Pewarnaan mengatur kelompok yang bebas konflik. Ketiga struktur dapat menggunakan graf, tetapi syarat kebenarannya tidak sama.

## Latihan bertahap

1. Apakah dua sisi $ax,ay$ dapat berada dalam matching yang sama?
2. Untuk sisi $ax,ay,bx$, beri matching maksimal yang bukan maksimum.
3. Pada $K_{2,4}$, berapa ukuran matching maksimum?
4. Apakah matching yang menutupi seluruh kiri $K_{2,4}$ sempurna?
5. Jika $L=\{a,b\}$ keduanya hanya bertetangga $x$, apakah Hall berlaku?
6. Pada graf $a:\{x,y\},b:\{x\}$, beri matching pemenuh kiri.
7. Jika subset tiga simpul memiliki hanya dua tetangga, apa simpulannya?
8. Jelaskan mengapa syarat Hall bagi subset kosong selalu benar.
9. Jika setiap kiri mempunyai derajat minimal 3 dan kanan maksimal 3, apakah ada matching pemenuh kiri?
10. Jika semua simpul memiliki derajat 0, dapatkah akibat derajat positif diterapkan?
11. Graf bipartit reguler derajat 2 memiliki tujuh simpul kiri. Berapa simpul kanan?
12. Pada $K_{3,3}$, apakah ada matching sempurna?
13. Pada $K_{3,2}$, apakah ada matching pemenuh kiri?
14. Untuk $a:\{x\},b:\{x,y\},c:\{y,z\}$ temukan subset proper ketat.
15. Dalam kasus Hall dengan subset ketat, mengapa kita menghapus semua tetangganya?
16. Pada dua peserta yang keduanya memilih X, dapatkah keduanya dipasangkan ke X?
17. Apakah matching sempurna selalu stabil?
18. Definisikan blocking pair dengan dua kondisi preferensi.
19. Jika A lebih suka X daripada pasangannya, tetapi X lebih suka pasangannya sekarang, apakah mereka blocking pair?
20. Jika setiap peserta mendapat pilihan pertama dan proyek satu-ke-satu, apakah hasil stabil?
21. Uji matching A–X, B–Y untuk preferensi A:Y,X; B:X,Y; X:B,A; Y:A,B.
22. Berapa jumlah matching sempurna yang mungkin pada dua pihak masing-masing tiga anggota?
23. Pada model roommates empat orang, berapa cara memasangkan seluruhnya?
24. Apakah keberhasilan matching stabil pada graf bipartit menjamin hasil roommates?
25. Pada deferred acceptance, apakah proyek boleh menjadi kosong setelah menerima peserta sementara?
26. Apakah satu peserta boleh mengajukan ke proyek yang sama dua kali?
27. Berapa batas pengajuan untuk lima peserta dan lima proyek?
28. Jika proyek memegang A tetapi lebih suka B yang baru mengajukan, apa tindakan?
29. Jika proyek memegang A dan lebih suka A daripada B, apa tindakan?
30. Mengapa kualitas pasangan sementara proyek monotone menurut peringkatnya?
31. Apakah peserta yang ditolak langsung berhenti permanen?
32. Jika setiap peserta memiliki pilihan pertama berbeda, berapa pengajuan sampai stabil?
33. Tiga peserta A,B,C semua memilih X,Y,Z; semua proyek memilih C,B,A. Tentukan hasil jika peserta mengajukan.
34. Berapa pengajuan pada soal 33 jika urutan peserta bebas A,B,C dan masing-masing melanjutkan ketika bebas?
35. Untuk soal 33, apakah A–X, B–Y, C–Z stabil?
36. Jika peserta ditolak proyek X, apakah lemma penolakan melarang mereka muncul pada matching tidak stabil?
37. Jika peserta mendapat pilihan kedua setelah ditolak pilihan pertama, apakah pilihan pertama mungkin baginya pada matching stabil lain?
38. Apakah proposer-optimal berarti semua peserta mendapat pilihan pertama?
39. Jika dua eksekusi menghasilkan hasil proposer-optimal pada preferensi ketat sama, apakah hasilnya dapat berbeda?
40. Apakah receiver-pessimal mengatakan receiver mendapat pasangan terburuk dari semua peserta?
41. Hitung $\chi(K_5)$.
42. Hitung $\chi(P_5)$.
43. Hitung $\chi(C_4)$.
44. Hitung $\chi(C_5)$.
45. Pada graf terisolasi empat simpul, hitung $\chi$ dan $\Delta$.
46. Jika graf memiliki clique enam simpul, beri batas bawah $\chi$.
47. Jika derajat maksimum lima, beri batas atas $\chi$.
48. Mengapa greedy selalu berhasil dengan $\Delta+1$ warna?
49. Beri contoh greedy menggunakan lebih dari optimum.
50. Pada $K_{5,6}$, hitung bilangan kromatik dan bandingkan dengan batas $\Delta+1$.

## Pembahasan latihan

**1.** Tidak, keduanya berbagi $a$.

**2.** $\{ax\}$ maksimal; $\{ay,bx\}$ maksimum.

**3.** Dua. Setiap matching memakai simpul kiri berbeda dan dua sisi dengan ujung berbeda tersedia.

**4.** Tidak; dua simpul kanan tidak terpasangkan.

**5.** Tidak. Untuk $S=\{a,b\}$, $|N(S)|=1<2$.

**6.** $\{ay,bx\}$.

**7.** Tidak ada matching yang menutupi seluruh kiri, karena syarat perlu Hall gagal.

**8.** Tetangga subset kosong juga kosong; $0\ge0$.

**9.** Ya, akibat penghitungan ganda dengan $d=3>0$ memenuhi Hall.

**10.** Tidak. Membagi dengan nol tidak sah; simpul kiri terisolasi tidak dapat terpasangkan.

**11.** Tujuh. Jumlah sisi dihitung dari kedua bagian, $2\cdot7=2|R|$.

**12.** Ya, pasangkan setiap unsur kiri dengan satu unsur kanan unik secara sembarang.

**13.** Tidak. Seluruh kiri berukuran tiga tetapi hanya dua tetangga.

**14.** $\{a\}$ memiliki hanya $x$; juga $\{a,b\}$ bertetangga $\{x,y\}$.

**15.** Matching pemenuh $S$ memakai tepat semua $|S|$ tetangganya karena kesamaan ukuran. Matching kedua harus bebas simpul dari matching pertama.

**16.** Tidak, satu proyek hanya boleh memiliki satu pasangan.

**17.** Tidak. Permutasi dapat memiliki blocking pair.

**18.** Pasangan tidak terpasangkan yang kedua pihaknya masing-masing lebih menyukai satu sama lain daripada pasangan sekarang.

**19.** Tidak. Kedua kondisi harus terpenuhi.

**20.** Ya, tidak ada peserta yang dapat menemukan proyek lebih disukai daripada hasil.

**21.** Tidak stabil: A dan Y lebih menyukai satu sama lain daripada pasangan sekarang. B dan X juga demikian.

**22.** $3!=6$.

**23.** Tiga, pilih pasangan orang pertama dari tiga pilihan, sisa dua dipasangkan.

**24.** Tidak. Roommates tidak memiliki pembagian dua pihak; contoh empat orang pada bab ini tidak memiliki matching stabil.

**25.** Tidak, proyek hanya menukar dengan pengaju lebih disukai.

**26.** Tidak. Daftar proyek dicoba berurutan tanpa pengulangan.

**27.** Paling banyak $5^2=25$.

**28.** Proyek menahan B sementara, menolak A; A kembali bebas.

**29.** Pertahankan A dan tolak B.

**30.** Proyek tidak mengganti pasangan dengan peserta lebih rendah peringkat.

**31.** Tidak, ia mengajukan ke pilihan tertinggi yang belum dicoba bila masih bebas.

**32.** $n$ pengajuan. Tidak ada konflik pilihan pertama.

**33.** C–X, B–Y, A–Z. X selalu memilih C, Y memilih B dibandingkan A, dan A memperoleh Z.

**34.** Enam. A mengajukan X; B mengajukan X dan menggantikan A; C mengajukan X dan menggantikan B; A mengajukan Y; B mengajukan Y dan menggantikan A; A mengajukan Z.

**35.** Tidak. C lebih suka X daripada Z dan X lebih suka C daripada A; blocking pair C–X.

**36.** Tidak. Lemma hanya melarang pasangan itu pada matching stabil.

**37.** Tidak. Penolakan pilihan pertama memicu lemma penolakan.

**38.** Tidak. Terbaik di antara pasangan yang mungkin pada semua matching stabil, bukan semua proyek.

**39.** Tidak. Setiap peserta mempunyai pasangan stabil terbaik unik karena peringkat ketat.

**40.** Tidak. Terburuk di antara peserta yang dapat menjadi pasangannya dalam matching stabil.

**41.** Lima. Semua pasangan simpul bertetangga.

**42.** Dua. Ada sisi, dan pola warna bergantian cukup.

**43.** Dua.

**44.** Tiga. Tidak bipartit; tiga warna dapat diberikan seperti contoh bab.

**45.** $\chi=1,\Delta=0$.

**46.** $\chi\ge6$.

**47.** $\chi\le6$.

**48.** Setiap langkah menghadapi paling banyak $\Delta$ warna tetangga yang melarangnya, sehingga tersedia satu warna.

**49.** Path empat simpul $a-b-c-d$ dengan urutan greedy warna terkecil $a,d,b,c$ menghasilkan $1,1,2,3$ (sesuai urutan), sedangkan dua warna cukup.

**50.** Dua, karena bipartit dan memiliki sisi. $\Delta=6$, jadi batas umum $\chi\le7$ tidak ketat.

## Evaluasi mandiri

Empat poin setiap soal, target 32 dari 40. Untuk soal konstruksi, beri alasan bahwa semua syarat dipenuhi.

1. Graf bipartit $a:\{w,x\},b:\{w,x\},c:\{x,y\},d:\{y,z\}$. Temukan subset Hall ketat dan matching sempurna.
2. Graf bipartit reguler derajat $r>0$ mempunyai bagian kiri dan kanan berhingga. Buktikan jumlah anggota kedua bagian sama dan ada matching sempurna.
3. Buktikan matching maksimum selalu maksimal; beri contoh konvers gagal.
4. Dalam bukti Hall, andaikan tidak ada subset proper tak kosong dengan kesamaan. Jelaskan mengapa menghapus satu pasangan masih memenuhi Hall.
5. Preferensi peserta D,E,F: D:P,Q,R; E:P,R,Q; F:Q,R,P. Proyek P:E,F,D; Q:D,F,E; R:F,E,D. Jalankan deferred acceptance dan cek stabilitas.
6. Buktikan proses deferred acceptance tidak dapat berhenti dengan peserta bebas yang telah ditolak semua proyek, pada model seimbang lengkap.
7. Buktikan bahwa proyek yang menolak seorang proposer tidak mungkin dipasangkan dengannya dalam matching stabil; gunakan penolakan salah pertama.
8. Tentukan dua matching stabil pada preferensi A:X,Y; B:Y,X; X:B,A; Y:A,B. Mana hasil proposer A,B dan mana hasil bila proyek mengajukan?
9. Sebuah graf memiliki clique berukuran empat, derajat maksimum lima. Apa batas yang dapat dibuktikan untuk $\chi$ dari kedua teorema? Terpisah dari graf itu, beri contoh umum di mana batas clique tidak tepat.
10. Untuk siklus tujuh simpul, buktikan bilangan kromatik tepat tiga dan tulis pewarnaan sah.

## Pembahasan evaluasi

**1.** $S=\{a,b\}$ memiliki tetangga $\{w,x\}$, sehingga ketat. Pasangkan $a-w,b-x$. Hapus kedua sisi bagian ini; $c$ memperoleh $y$, $d$ memperoleh $z$. Matching sempurna $\{aw,bx,cy,dz\}$.

**2.** Hitung sisi dari kiri maupun kanan: $r|L|=|E|=r|R|$. Karena $r>0$, ukuran sama. Untuk setiap subset $S\subseteq L$, terdapat $r|S|$ sisi yang keluar; setiap tetangga kanan menerima maksimal $r$ sisi, sehingga $r|S|\le r|N(S)|$. Bagi dengan $r$, Hall berlaku. Matching menutupi kiri; ukuran kanan sama, jadi juga menutupi kanan.

**3.** Jika matching maksimum dapat ditambah sisi tanpa konflik, matching baru berukuran lebih besar, kontradiksi. Jadi maksimal. Konvers gagal dengan sisi $ax,ay,bx$: matching $\{ax\}$ tidak dapat ditambah, tetapi matching $\{ay,bx\}$ lebih besar.

**4.** Pilih satu simpul kiri dan salah satu tetangganya. Hapus keduanya. Untuk subset tak kosong $T$ kiri tersisa, $T$ merupakan proper di kiri awal, sehingga $|N(T)|\ge |T|+1$. Penghapusan satu simpul kanan mengurangi tetangga maksimal satu. Karena itu $|N'(T)|\ge|T|$. Subset kosong otomatis memenuhi. Induksi berlaku pada sisa.

**5.** D mengajukan P, dipegang sementara. E mengajukan P dan mengganti D. F mengajukan Q. D mengajukan Q dan mengganti F. F kemudian mengajukan R. Hasil D–Q,E–P,F–R. Total lima pengajuan. D lebih suka P, tetapi P memilih E. F lebih suka Q, tetapi Q memilih D. E mendapat pilihan pertama. Jadi tidak ada blocking pair.

**6.** Jika $p$ ditolak semua proyek, masing-masing pernah memegang suatu pengaju. Proyek tidak pernah kembali kosong setelah menerima. Maka semua $n$ proyek memegang $n$ peserta berbeda. Tetapi $p$ bebas, sehingga hanya $n-1$ peserta dapat dipegang. Kontradiksi.

**7.** Andaikan ada penolakan pertama $q$ menolak $p$ padahal matching stabil $M$ memasangkannya. Saat menolak, $q$ memegang $p'$ yang lebih disukai. Semua proyek yang disukai $p'$ lebih daripada $q$ telah menolaknya sebelumnya; oleh pilihan penolakan salah pertama, proyek-proyek tersebut tidak menjadi pasangan $p'$ dalam $M$. Karena $M(p)=q$, maka pasangan $p'$ di $M$ lebih buruk daripada $q$. Jadi $p',q$ memblokir $M$, kontradiksi.

**8.** Peserta mengajukan pilihan pertama berbeda: A–X, B–Y. Proyek mengajukan pilihan pertama berbeda: X–B,Y–A. Dalam hasil pertama setiap peserta memperoleh pilihan pertama, jadi stabil. Dalam hasil kedua setiap proyek memperoleh pilihan pertama, jadi stabil. Kedua hasil sesuai optimalitas pihak pengaju.

**9.** $4\le\chi\le6$. Kedua teorema memberikan interval, bukan nilai eksak. Contoh umum batas clique yang tidak tepat adalah $C_5$: clique maksimum berukuran dua, tetapi karena siklus ganjil ia memerlukan tiga warna. Untuk mengetahui nilai eksak graf pertama, diperlukan informasi tambahan tentang struktur sisi.

**10.** Siklus panjang tujuh tidak bipartit, sehingga $\chi\ge3$. Urutkan simpul 1 sampai 7 mengelilingi siklus dan beri warna $1,2,1,2,1,2,3$. Setiap sisi, termasuk 7 ke 1, memiliki warna berbeda. Jadi $\chi\le3$, kesamaan terbukti.

## Kredit dan batas cakupan sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, MIT, edisi 18 Mei 2015, Bab 11 §§11.5–11.7 halaman cetak 401–417. [PDF resmi MIT OpenCourseWare](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).

Cakupan substantif: Hall, dua kasus induksi, penghitungan derajat untuk matching, kegagalan stabilitas dalam model satu pihak, deferred acceptance, terminasi, stabilitas, optimalitas proposer, batas kromatik. Syarat positif pada akibat derajat dinyatakan eksplisit (lihat Teorema 11.5.6 dan Corollary 11.5.8 sumber; kasus derajat nol tidak memenuhi kesimpulan umum). Contoh dan latihan baru disusun dari konsep, bukan menyalin alokasi atau soal sumber.
