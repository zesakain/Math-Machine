# Bab 12.3 — Gerbang penguasaan Principles of Computation

## PCO12.04 — Evaluasi akhir Principles of Computation

Evaluasi ini mengukur kemampuan menghubungkan spesifikasi, representasi, pembuktian mesin, sumber daya, dan realisasi fisik. Bukan ujian hafalan seluruh daftar istilah.

Peta PCO-v1 terdiri atas **129 unit dalam 12 bab**. Itu penyebut cakupan kurikulum yang dibekukan berdasarkan sumber yang terpetakan, bukan 129 soal ujian dan bukan klaim bahwa seluruh isi semua buku referensi telah dibaca. Enam puluh soal berikut mewakili kompetensi lintas bab, diikuti empat studi kasus integratif. Bila suatu bagian belum dikuasai, kembali ke unit sumbernya sebelum mengulang.

### Aturan pengerjaan

Kerjakan tanpa membuka kunci. Boleh memakai kertas, diagram, tabel, dan penalaran aljabar. Tidak memerlukan bahasa pemrograman atau perangkat elektronik nyata. Waktu boleh dibagi menjadi dua atau lebih sesi.

Untuk klaim yang salah, tulis koreksi dan alasan, bukan hanya label "salah". Untuk pembuktian, sebutkan asumsi, arah implikasi, invarian atau prinsip yang dipakai. Untuk perhitungan, tunjukkan persamaan antara, bukan hanya hasil.

**Skor:** setiap soal 1–60 bernilai tiga poin, jumlah 180. Setiap kasus I–IV bernilai sepuluh poin, jumlah 40. Total 220. Ambang penguasaan yang disarankan:

- Skor keseluruhan minimal 176/220 (80%).
- Setiap kelompok bab minimal 11/15.
- Setiap kasus integratif minimal 7/10.
- Koreksi dahulu bila masih menyamakan model dengan perangkat, reduksi dengan arah terbalik, batas atas dengan batas bawah masalah, atau tesis empiris dengan teorema formal.

Ambang ini adalah rekomendasi pedagogis, bukan pengukuran kemampuan yang dilakukan otomatis.

## Bagian A — 60 soal

### Kelompok 1 — Hakikat komputasi (PCO01)

1. Suatu alat menerima bilangan $n$, mengeluarkan $n^2+1$. Bedakan spesifikasi, algoritme, dan satu contoh implementasi mekanistis hipotetis.

2. Sebuah alat tetap menghitung penjumlahan tanpa memori instruksi yang dapat diubah. Apakah ia dapat melakukan komputasi tanpa mengeksekusi program tersimpan? Jelaskan pembedaan fungsi dan arsitektur.

3. Prosedur pada input bilangan asli $n$ mengulang pengurangan satu sampai nol, mencatat banyak langkah. Buat jejak untuk $n=3$, dan nyatakan kapan ia berhenti.

4. Bandingkan kalkulator operasi tetap dan komputer yang dapat membaca instruksi tersimpan. Apakah keduanya harus universal? Berikan alasan.

5. Sebuah simulasi numerik memperkirakan lintasan bola. Seseorang menyatakan bahwa bola itu sendiri pasti menjalankan program yang sama. Jelaskan apa yang kurang dari klaim implementasi tersebut.

### Kelompok 2 — Representasi dan kode berkonteks (PCO02)

6. Tiga simbol A, B, C dikodekan menjadi 00, 01, 10. Decode string bit 100001, dan tentukan apakah kode 0011 sah.

7. Dua kode untuk simbol A dan B adalah A→0, B→01. Tunjukkan bahwa kode ini tidak prefix-free. Apakah hal tersebut sendiri cukup membuktikan bahwa kode tidak uniquely decodable? Jelaskan dengan memeriksa cara membaca kata sah.

8. Dalam kode berkonteks orisinal, pembaca mulai pada mode huruf. Simbol S menukar mode (huruf ↔ angka) tanpa mengeluarkan karakter. Simbol X,Y mengeluarkan A,B pada mode huruf; 2,3 pada mode angka. Decode X S Y X S Y dan sebutkan mode akhir. Mengapa membaca simbol X tanpa mengetahui mode dapat ambigu?

9. Sumber memilih empat simbol seragam. Berapa entropi Shannon dalam bit? Jika satu simbol muncul pasti, berapa entropi?

10. Register beda maju memuat nilai $f(0)=2,\Delta f(0)=3,\Delta^2f(0)=4$. Jika beda kedua tetap, gunakan pembaruan serentak $f\leftarrow f+\Delta f$ dan $\Delta f\leftarrow\Delta f+\Delta^2 f$ untuk menentukan $f(1),f(2),f(3)$.

### Kelompok 3 — Logika, graf dan bukti (PCO03)

11. Negasikan $\forall x\in\mathbb N\,\exists y\in\mathbb N:\ R(x,y)$ secara logis.

12. Relasi $R=\{(1,2),(2,3)\}$ dan $S=\{(2,4),(3,5)\}$. Dengan konvensi $S\circ R$ berarti ikuti R lalu S, hitung komposisi.

13. Graf berarah memiliki busur $a\to b,b\to c,d\to b,c\to a$. Tentukan semua simpul yang terjangkau dari $a$, dan jelaskan mengapa tidak termasuk $d$.

14. Algoritme mempunyai keadaan $(x,y)$ dengan $x+y=12$. Setiap langkah mengganti $(x,y)$ menjadi $(x-1,y+1)$ ketika $x>0$. Buktikan invarian yang dimaksud.

15. Mulai dari $(x,y)=(5,7)$ pada soal 14. Beri ukuran penurunan, bukti terminasi, dan keadaan akhir.

### Kelompok 4 — DFA, NFA dan bahasa reguler (PCO04)

16. Rancang DFA dua keadaan untuk bahasa kata biner dengan jumlah angka satu genap. Nyatakan keadaan awal, keadaan menerima, dan aturan transisi.

17. Jalankan DFA soal 16 pada kata 10111. Tentukan keadaan setelah setiap simbol dan penerimaan.

18. Misalkan DFA A menerima kata dengan jumlah 1 genap, DFA B menerima kata yang berakhir dengan 0. Jelaskan konstruksi produk yang menerima irisan. Apakah $\epsilon$ diterima? Gunakan keadaan awal B yang menolak.

19. NFA mempunyai keadaan awal p, keadaan menerima r, transisi epsilon $p\to q$, transisi pada 1 $q\to r$, dan tidak ada transisi lain. Hitung himpunan awal pada konstruksi subset dan himpunan setelah membaca 1. Apakah $\epsilon$ diterima?

20. Buktikan $\{0^m1^m:m\ge0\}$ bukan reguler dengan prefiks pembeda atau lemma pemompaan yang sah.

### Kelompok 5 — Tata bahasa dan PDA (PCO05)

21. Dari grammar $S\to 0S1\mid\epsilon$, buat derivasi 0011 dan nyatakan bahasa yang dihasilkan.

22. Grammar $E\to E+E\mid E*E\mid a$ menghasilkan $a+a*a$. Beri dua struktur kurung dan jelaskan ambiguitas.

23. Untuk grammar CNF $S\to AB,\ A\to a,\ B\to CC,\ C\to b$, apakah kata abb diterima? Jelaskan fakta tabel interval yang diperlukan.

24. Jelaskan rancangan PDA untuk $\{a^m b^m:m\ge0\}$ memakai fase push, pop, dan penanda dasar. Apa yang harus dilakukan bila simbol a muncul setelah fase b?

25. Apakah irisan dua bahasa bebas konteks selalu bebas konteks? Gunakan contoh bahasa $\{a^ib^ic^j:i,j\ge0\}$ dan $\{a^ib^jc^j:i,j\ge0\}$ serta nyatakan hasil irisan dan teorema yang diperlukan.

### Kelompok 6 — Mesin Turing dan model ekuivalen (PCO06)

26. Dalam model TM deterministik, dua instruksi memiliki pasangan keadaan/simbol yang sama tetapi tindakan berbeda. Mengapa deskripsi itu bukan tabel deterministik yang sah?

27. Mesin unary membaca pita berisi 111 diikuti blank, bergerak kanan sampai membaca blank, lalu menulis 1 dan berhenti. Nyatakan perubahan konfigurasi tingkat tinggi dan hasil jika unary merepresentasikan jumlah simbol.

28. Prosedur menghitung $f(n)=n/2$ bagi input genap dan tidak berhenti bagi input ganjil. Apakah fungsi parsial atau total pada $\mathbb N$? Apakah cukup menjadi pemutus bahasa "genap"?

29. Reduksi beta $(\lambda x.\lambda y.x)\,y$ membutuhkan penggantian nama variabel terikat agar tidak terjadi penangkapan. Berikan hasil reduksi yang benar, dengan nama baru $z$.

30. Dari fungsi dasar nol dan successor, definisikan penjumlahan dengan rekursi primitif. Jelaskan mengapa minimalisasi tak terbatas dapat menghasilkan fungsi parsial tanpa menyangkal totalitas fungsi rekursif primitif.

### Kelompok 7 — Komputabilitas dan ketakterputusan (PCO07)

31. Asumsikan ada pemutus HALT untuk semua kode mesin valid dan input. Definisikan mesin diagonal yang menggunakan prediksi itu pada kode mesin sendiri, dan jelaskan kontradiksinya.

32. Jika suatu bahasa $L$ dan komplemennya masing-masing Turing-recognizable, tunjukkan algoritme pemutus $L$ dengan simulasi diselang-seling.

33. Jika $A$ tidak dapat diputus, $A\le_m B$ melalui reduksi pemetaan efektif, apakah $B$ dapat diputus? Jelaskan arah pembuktian.

34. Mengapa memeriksa bahwa suatu riwayat berhingga benar-benar terdiri atas konfigurasi awal, transisi legal dan konfigurasi menerima dapat dilakukan efektif, walaupun pertanyaan keberadaan riwayat menerima untuk mesin sembarang belum tentu dapat diputus?

35. Kodekan ekspresi tiga simbol dengan kode bilangan positif 3,5,7 memakai pangkat prima berurutan $2,3,5$. Tulis kode Gödel dan jelaskan peran faktorisasi prima. Mengapa satu bilangan kode riwayat bukan otomatis nilai keluaran universal?

### Kelompok 8 — Kompleksitas sumber daya (PCO08)

36. Bilangan $N=1023$ ditulis biner tanpa nol awal. Berapa panjangnya? Algoritme melakukan $N$ iterasi; nyatakan pertumbuhan terburuk dalam panjang biner.

37. Beri saksi konstanta untuk $4n^2+3n+7\in\Theta(n^2)$ pada $n\ge1$.

38. Jelaskan mengapa SAT berada di NP dengan menyatakan sertifikat dan cara periksa. Apakah ini membuktikan SAT di luar P?

39. Jika $A\le_p B$ berarti $A$ mereduksi polinomial many-one ke $B$ dan $B\in P$, apa kesimpulannya bagi $A$? Jika $A$ diketahui NP-complete dan $B\in NP$, apa lagi kesimpulannya?

40. Mesin satu pita mempunyai lima keadaan, alfabet tiga simbol dan daerah representasi enam sel. Berapa batas atas jumlah konfigurasi menurut model satu kepala? Jelaskan bagaimana hitungan konfigurasi memberi batas waktu untuk pemutus deterministik.

### Kelompok 9 — Medium, mekanisme dan komponen (PCO09)

41. Tiga jejak lampu cocok dengan tiga jejak mesin keadaan berhingga. Apa evidence tambahan yang dibutuhkan untuk menunjukkan bahwa perangkat mengimplementasikan relasi transisi, bukan hanya cocok kebetulan?

42. Beri satu contoh fungsi komputasional yang dapat direalisasikan melalui dua medium berbeda, dan sebutkan apa yang harus dipertahankan dari satu medium ke medium lain.

43. Jelaskan perbedaan "sistem dapat dimodelkan secara komputasional" dan "sistem itu merupakan mekanisme komputasi" dalam teori mekanistik Piccinini. Beri satu kontra-contoh terhadap penyamaan keduanya.

44. Jika mekanisme dirancang menghasilkan AND tetapi akibat kerusakan menghasilkan OR pada input tertentu, jelaskan mengapa ini dapat disebut miscomputation dan bukan otomatis perubahan fungsi yang dimaksud.

45. Susun rangkaian yang menghasilkan XOR dengan AND, OR dan NOT. Periksa keluaran pada 00,01,10,11. Apakah pembuktian rangkaian abstrak memberi pengukuran delay fisik?

### Kelompok 10 — Informasi, fisika dan jaringan (PCO10)

46. Dua bit independen adil $X,Y$. Hitung $H(X,Y)$, $H(X|Y)$ dan $I(X;Y)$.

47. Bit melalui kanal yang membaliknya secara independen dengan peluang 0,1. Dengan input adil, berapa peluang output benar dan entropi output? Jika memakai tiga pengiriman ulang dengan keputusan mayoritas dan flip independen, berapa galat?

48. Operasi logis reset satu bit adil tak diketahui ke nol menghapus informasi. Nyatakan batas kalor ideal Landauer pada suhu absolut $T$ (dalam kondisi termodinamika standar yang diasumsikan) dan jelaskan mengapa ia bukan angka total energi komputer.

49. Sinyal sensor berkorelasi dengan hujan, tetapi papan bertuliskan "hujan" dapat dipasang meski cuaca cerah. Bedakan informasi natural, informasi non-natural/representasional, dan Shannon pada contoh tersebut.

50. Jaringan feedforward tetap menerima dua bit dan memberi output biner deterministik, sedangkan jaringan biologis berubah kontinu dengan keadaan internal yang belum diketahui cara abstraksinya. Mengapa jaringan pertama dapat digambarkan oleh fungsi Boolean, tetapi klaim yang sama untuk semua aktivitas biologis memerlukan evidence tambahan? Bedakan trainability dan eksekusi program.

### Kelompok 11 — Model probabilistik, paralel, kuantum dan fisik (PCO11)

51. Algoritme RP menerima masukan ya dengan peluang minimal $1/2$, tidak pernah menerima masukan tidak. Jalankan lima kali independen dengan OR. Berapa batas kedua jenis galat? Mengapa ini tidak sama dengan NTM?

52. DAG kerja $W=72$ dan span $S=9$, dijalankan pada delapan prosesor unit. Beri batas bawah waktu dan batas atas Brent yang tajam untuk jadwal rakus.

53. Keadaan qubit $(|0\rangle-|1\rangle)/\sqrt2$. Berapa probabilitas ukur standar? Jika H diterapkan dahulu, apa hasil? Jelaskan perbedaan fase dan peluang.

54. Bandingkan kesimpulan $BQP\subseteq PSPACE$ dengan dugaan bahwa simulasi klasik untuk BQP berbiaya waktu polinomial. Apa yang telah dibuktikan dan apa yang belum?

55. Bedakan bold Physical CT, modest Physical CT dan extended CT. Mengapa model matematis supertask dengan limit waktu berhingga bukan refutasi fisik modest tanpa evidence tambahan?

### Kelompok 12 — Sintesis dan audit (PCO12)

56. Data $s110c0e$ pada validator Bab 12.1. Beri hasil target, keadaan tepat sebelum membaca $c$, dan keadaan akhir.

57. Pada validator tersebut, sebutkan dua kesalahan format yang dapat dideteksi, dan satu kerusakan isi data yang mungkin lolos paritas.

58. Berikan alasan mengapa bukti invarian tabel tidak otomatis berlaku pada realisasi one-hot jika dua penanda keadaan aktif bersamaan. Apa yang perlu didefinisikan dan diuji?

59. Sebuah model menyisipkan konstanta real nonkomputabel yang dapat dibaca eksak. Jelaskan perbedaan memberi informasi sebagai oracle dan menghitung nilai itu dari prosedur efektif. Sebutkan dua kriteria usability yang perlu dipenuhi untuk klaim perangkat fisik.

60. Heuristik memilih solusi yang bagus pada sebagian input tetapi tidak menjamin solusi optimal bagi semua input. Jelaskan perbedaan antara menjalankan proses yang efektif untuk menghasilkan keluaran aktual dan memenuhi spesifikasi masalah optimasi. Mengapa ini bukan refutasi matematis Church–Turing?

## Bagian B — Empat kasus integratif

### Kasus I — Decoder dengan mode dan verifikasi independen

Sebuah protokol data orisinal memakai token $A,B,T,F$. Mode awal 0. Token T menukar mode, tidak mengeluarkan bit. Dalam mode 0: A→0, B→1; mode 1: A→1, B→0. Token F mengakhiri bingkai dan tidak mengeluarkan bit. Bingkai harus mengandung setidaknya satu bit keluaran dan tidak boleh mengandung simbol tambahan setelah F.

I.a. Decode A T A B T B F dan hitung paritas keluaran. (2 poin)

I.b. Definisikan himpunan keadaan yang cukup bagi rancangan Anda untuk menyimpan mode, paritas, apakah ada data, status akhir/gagal. Tidak perlu membuktikan minimisasi. (2 poin)

I.c. Berikan aturan transisi untuk T, A, B dan F, serta akhir masukan. (2 poin)

I.d. Buktikan invarian mode/paritas atas prefiks yang sah; jelaskan mengapa data kosong dan simbol sesudah F ditolak. (2 poin)

I.e. Berikan dua kasus uji negatif dan satu positif yang membedakan kesalahan mode dan format. Jelaskan mengapa satu jejak bukan bukti fisik. (2 poin)

### Kasus II — Bahasa, pencarian dan biaya

Diberikan graf berarah eksplisit dengan $v$ simpul, pertanyaan target adalah apakah ada lintasan dari $s$ ke $t$. Graf contoh memiliki busur $s\to a,\ a\to b,\ c\to s,\ b\to t$.

II.a. Tentukan simpul yang terjangkau dari $s$ pada graf contoh dan hasil pertanyaan. (2 poin)

II.b. Buat prosedur penandaan deterministik untuk graf umum dan buktikan invarian bahwa setiap simpul bertanda terjangkau. (2 poin)

II.c. Buktikan prosedur menemukan semua simpul terjangkau saat tidak ada tanda baru dan berhenti. (2 poin)

II.d. Untuk matriks adjacency eksplisit, beri batas jumlah pemeriksaan dengan sapuan semua pasangan. Apakah ini memberi keanggotaan P? Sebutkan representasi. (2 poin)

II.e. Ubah pertanyaan menjadi lintasan dari $s$ ke $t$ yang mengunjungi setiap simpul tepat sekali. Beri sertifikat pendek dan cara mengeceknya. Jelaskan mengapa batas pencarian lengkap bukan batas bawah seluruh algoritme. (2 poin)

### Kasus III — Informasi, logika reversibel dan kuantum

Sebuah sumber menghasilkan dua bit adil independen $a,b$. Alat mengeluarkan $q=a\oplus b$.

III.a. Hitung $H(a,b)$ dan $H(q)$. (2 poin)

III.b. Periksa apakah transformasi dua bit menjadi satu bit $q$ invertibel; beri dua input berbeda yang menghasilkan output sama. (2 poin)

III.c. Rancang pemetaan reversibel $(a,b,c)\mapsto(a,b,c\oplus a\oplus b)$ dengan target awal $c=0$. Buktikan inversnya. (2 poin)

III.d. Untuk tiga qubit basis awal $|000\rangle$, terapkan H pada qubit pertama, lalu CNOT dari pertama ke ketiga (qubit kedua dibiarkan nol). Tulis keadaan akhir dan peluang hasil basis lengkap. (2 poin)

III.e. Jelaskan mengapa pemetaan logis reversibel bukan bukti perangkat menggunakan energi nol, dan mengapa satu pengukuran keadaan kuantum tidak mengeluarkan semua nilai amplitudo. (2 poin)

### Kasus IV — Penilaian klaim komputasi fisik

Seorang peneliti mendefinisikan mesin ideal yang memakai konstanta real $r$ yang menyimpan semua jawaban HALT dalam digitnya. Mesin dapat membaca digit ke-$n$ secara eksak dalam satu langkah. Ia melaporkan lima input yang berhasil di sebuah simulasi numerik terbatas, kemudian menyimpulkan tesis Church–Turing matematis dan modest Physical CT telah terbantah.

IV.a. Identifikasi fungsi target dan sumber daya tambahan dalam model ideal. (2 poin)

IV.b. Jelaskan apa yang dapat disimpulkan secara kondisional dari model dengan asumsi akses eksak terhadap konstanta, dan apa yang tidak dibuktikan oleh simulasi numerik lima input. (2 poin)

IV.c. Gunakan minimal tiga kriteria usability Piccinini untuk menilai klaim. (2 poin)

IV.d. Bedakan tesis matematis, modest fisik dan extended efisiensi dalam kasus tersebut. (2 poin)

IV.e. Tulis pernyataan hasil yang layak dipublikasikan berdasarkan evidence yang diberikan, tanpa klaim yang melampaui evidence. (2 poin)

## Kunci Bagian A dan rubrik

Untuk setiap soal, tiga poin terdiri atas: satu untuk mengenali target/asumsi atau aturan yang tepat, satu untuk derivasi atau penalaran, dan satu untuk kesimpulan. Jika soal meminta beberapa nilai, bagikan poin menurut bagian yang setara. Jangan memberi poin penuh kepada tebakan benar tanpa alasan.

### Kelompok 1

1. Spesifikasi adalah fungsi $n\mapsto n^2+1$. Algoritme, misalnya mengalikan $n$ dengan $n$ lalu menambah satu (operasi masing-masing masih dapat dijabarkan). Implementasi hipotetis dapat berupa rangkaian kalkulator atau perangkat program tersimpan yang mengodekan input/output dan melakukan dua operasi itu. Keberadaan rancangan tidak menyatakan prototype telah dibuat.

2. Ya. Operasi tambah mungkin diwujudkan mekanisme dengan aturan tetap. Program tersimpan adalah sarana mengendalikan peranti melalui instruksi yang disimpan dan ditafsirkan; bukan syarat perlu untuk setiap komputasi.

3. Jejak nilai $3\to2\to1\to0$, jumlah langkah tiga. Ketika nilai nol, kondisi mengulang tidak terpenuhi. Ukuran penurunan adalah nilai bilangan sendiri yang tak negatif dan turun satu setiap langkah.

4. Kalkulator tetap memiliki fungsi tertentu; perangkat program tersimpan dapat mengubah perilaku melalui instruksi yang dibaca. Keduanya tidak harus universal; program tersimpan dapat memiliki memori berhingga/pilihan instruksi terbatas. Universalitas adalah kemampuan formal yang perlu dibuktikan pada batas model.

5. Simulasi adalah model yang merepresentasikan lintasan, bukan bukti bahwa bola mempunyai komponen, struktur transisi, fungsi atau pembawa keadaan yang mengimplementasi program. Perlu evidence hubungan konkret mekanisme dengan aturan pada kasus nyata dan alternatif yang relevan.

### Kelompok 2

6. $10,00,01$ memberi CAB. Kode 0011 mempunyai blok terakhir 11 yang tidak sah.

7. Kode 0 merupakan prefiks 01, jadi bukan prefix-free. Tetapi kode itu masih uniquely decodable pada kata sah: setiap 1 harus merupakan simbol kedua dari satu blok 01, dan setiap nol yang tidak diikuti satu dalam kata sah adalah blok 0. Pindai dari kiri: bila nol diikuti satu pilih B, selain itu A. Tidak ada kode yang dimulai dengan satu, sehingga pilihan tersebut terpaksa. Kegagalan prefix-free bukan bukti ambiguitas global.

8. Mode awal huruf: X→A; S menukar ke angka; Y→3; X→2; S menukar ke huruf; Y→B. Hasil A32B, mode akhir huruf. X dapat berarti A atau 2 sesuai mode ketika X dibaca.

9. $H=-4(1/4)\log_2(1/4)=2$ bit. Untuk kejadian pasti, $H=-1\log_2 1=0$.

10. Awal $(f,\Delta f,\Delta^2 f)=(2,3,4)$. Pembaruan serentak:
$(5,7,4)$, $(12,11,4)$, $(23,15,4)$. Jadi $f(1)=5,f(2)=12,f(3)=23$. Penting bahwa pembaruan $f$ memakai nilai beda lama.

### Kelompok 3

11. $\exists x\in\mathbb N\,\forall y\in\mathbb N:\ \neg R(x,y)$.

12. $S\circ R=\{(1,4),(2,5)\}$.

13. $\{a,b,c\}$. $a$ dapat menuju $b,c$ dan kembali ke $a$; tidak ada busur keluar dari himpunan itu menuju $d$. Busur $d\to b$ arahnya masuk, bukan keluar.

14. Jika $x+y=12$ sebelum langkah, sesudahnya $(x-1)+(y+1)=x+y=12$. Basis benar pada keadaan awal yang memenuhi syarat; induksi mempertahankan invarian.

15. Ukuran $x\in\mathbb N$ turun satu ketika $x>0$. Setelah lima langkah mencapai $x=0$, loop selesai. Invarian memberi $y=12$. Keadaan akhir $(0,12)$.

### Kelompok 4

16. Keadaan E (genap) dan O (ganjil). Awal dan menerima E. Simbol 0 mempertahankan keadaan, simbol 1 menukar E↔O.

17. Awal E. Baca 1→O, 0→O, 1→E, 1→O, 1→E. Empat angka satu, diterima.

18. Keadaan produk adalah pasangan $(q_A,q_B)$, keadaan awal pasangan awal, transisi pada setiap simbol menjalankan kedua transisi komponen. Terima tepat bila kedua komponen menerima. $\epsilon$ tidak diterima karena B menolak kata kosong.

19. Epsilon-closure awal $\{p,q\}$. Membaca 1 menghasilkan $\{r\}$, yang menerima. Kata kosong tidak diterima karena himpunan awal tidak mengandung r.

20. Untuk setiap $i\ge0$, prefiks $0^i$ harus dapat dibedakan dari $0^j$ bila $i\ne j$. Tambah kelanjutan $1^i$: $0^i1^i$ diterima, tetapi $0^j1^i$ tidak. DFA berhingga tidak bisa memiliki keadaan berbeda untuk tak hingga banyak prefiks, sehingga bahasa bukan reguler. Pembuktian pumping lemma yang memenuhi urutan kuantor juga diterima.

### Kelompok 5

21. $S\Rightarrow0S1\Rightarrow00S11\Rightarrow0011$. Bahasa semua $0^m1^m$ dengan $m\ge0$, karena tiap penerapan aturan menambahkan satu nol kiri dan satu satu kanan.

22. Bentuk $(a+a)*a$ dan $a+(a*a)$ menghapus kurung menjadi kata simbol sama, tetapi memiliki akar pohon berbeda (perkalian vs penjumlahan). Grammar memiliki dua pohon parse, sehingga ambigu untuk kata tersebut.

23. Ya. Pada interval panjang satu, A menghasilkan posisi pertama a, C menghasilkan posisi kedua dan ketiga b. Pada interval 2–3, aturan $B\to CC$ menghasilkan bb; lalu $S\to AB$ menghasilkan abb. Maka entri S untuk interval penuh benar.

24. Simpan penanda dasar. Pada fase a, push satu penanda untuk setiap a; ketika b pertama muncul masuk fase b dan pop satu per b; tolak jika pop melebihi penanda, atau a muncul setelah fase b. Terima pada akhir input jika tumpukan kembali tepat ke dasar (kata kosong juga diterima).

25. Tidak. Masing-masing bahasa contoh bebas konteks (PDA dapat mencocokkan dua blok yang diperlukan dan mengabaikan batas jumlah blok lain). Irisannya $\{a^nb^nc^n:n\ge0\}$, yang bukan CFL menurut lemma pemompaan CFL atau pembuktian standar lain. Hasil ini cukup sebagai kontra-contoh ketertutupan irisan.

### Kelompok 6

26. Dalam determinisme, pasangan keadaan aktif dan simbol yang dibaca menentukan paling banyak satu transisi berikut. Dua tindakan berbeda membuat langkah tak unik.

27. Kepala berpindah melewati ketiga angka satu, membaca blank pada posisi berikut, menulis satu dan masuk keadaan berhenti. Pita menjadi 1111, yang merepresentasikan bilangan empat pada konvensi jumlah simbol.

28. Parsial pada $\mathbb N$, karena tidak terdefinisi pada input ganjil. Bukan pemutus bahasa genap karena pada input ganjil tidak berhenti dengan penolakan. Dapat menjadi pengenal jika kondisi output penerimaan pada input genap ditetapkan.

29. Ganti nama terikat: $(\lambda x.\lambda z.x)y\to_\beta\lambda z.y$. Variabel $y$ tetap bebas; hasil $\lambda y.y$ salah karena menangkap variabel bebas tersebut.

30. Gunakan $a(x,0)=x$ (proyeksi) dan $a(x,t+1)=\operatorname{succ}(a(x,t))$. Rekursi primitif mengevaluasi langkah berhingga sesuai $t$, total dari fungsi dasar total. Minimalisasi tak terbatas mencari saksi paling kecil; jika tak ada saksi, pencarian tidak berhenti dan fungsi parsial. Ini tidak memengaruhi bukti totalitas kelas yang hanya memakai komposisi dan rekursi primitif.

### Kelompok 7

31. Bentuk D yang pada masukan kode M menjalankan HALT(M,M), kemudian berulang tanpa henti bila prediksi berhenti, dan berhenti bila prediksi tidak berhenti. Jalankan D pada kode D sendiri. Jika prediksi berkata berhenti, D tidak berhenti; jika prediksi berkata tidak berhenti, D berhenti. Kontradiksi terhadap pemutus HALT.

32. Pada input $x$, selang-seling satu langkah pengenal untuk $L$ dan satu langkah pengenal untuk $\overline L$. Tepat satu dari keduanya akan menerima pada input itu. Ketika pengenal $L$ menerima, terima; ketika pengenal komplemen menerima, tolak. Karena setiap input berada dalam salah satu bahasa, proses berhenti.

33. Tidak dapat diputus. Jika B memiliki pemutus, hitung $f(x)$ lalu jalankan pemutus B. Ekuivalensi $x\in A\iff f(x)\in B$ memberi pemutus A, kontradiksi.

34. Riwayat berhingga adalah data yang dapat diperiksa: periksa konfigurasi awal, tiap pasangan berurutan terhadap tabel transisi, dan keadaan menerima terakhir. Keberadaan riwayat yang tidak disediakan memerlukan pencarian dengan panjang tak terbatas; bila tidak ada, pencarian bisa terus berjalan. Jadi verifikasi kandidat berbeda dari keputusan keberadaan.

35. Kode $2^3\cdot3^5\cdot5^7$, dengan eksponen merepresentasikan simbol. Faktorisasi prima unik memungkinkan decoding urutan eksponen. Kode riwayat merupakan catatan seluruh eksekusi; keluaran harus diekstraksi dari konfigurasi akhir melalui fungsi output yang ditentukan. Kode itu sendiri umumnya bukan nilai hasil.

### Kelompok 8

36. $1023=2^{10}-1$, panjang sepuluh bit. Untuk panjang umum $n$, nilai terbesar $2^n-1$, sehingga biaya terburuk prosedur itu $\Theta(2^n)$. Ini bukan batas bawah semua algoritme bagi masalah.

37. Untuk $n\ge1$, $4n^2\le4n^2+3n+7\le14n^2$. Ambil $c_1=4,c_2=14,n_0=1$.

38. Sertifikat adalah penetapan nilai bagi tiap variabel. Panjang polinomial dalam ukuran rumus; evaluasi pohon rumus dan periksa apakah semua klausa benar dalam waktu polinomial. Pada masukan tidak tidak ada penetapan menerima. Ini menunjukkan SAT di NP, tidak menunjukkan SAT di luar P.

39. $A\in P$ dari komposisi reduksi dan pemutus B. Jika A NP-complete dan B berada di NP, B NP-hard lewat transitivitas dan berada di NP, jadi NP-complete. Dengan B juga berada di P sebagaimana premis awal, kesimpulan bersyaratnya $P=NP$.

40. $5\cdot6\cdot3^6=21870$ konfigurasi. Pemutus deterministik yang berhenti tidak dapat mengulang konfigurasi nonakhir, karena kelanjutan akan sama dan menciptakan pengulangan tak berhenti. Batas jumlah konfigurasi memberi batas waktu untuk model dan daerah yang ditetapkan.

### Kelompok 9

41. Bukti pemetaan konkret-abstrak, mekanisme kausal yang mempertahankan transisi, dan perilaku pada masukan/keadaan alternatif yang relevan. Satu set jejak bisa cocok secara kebetulan tanpa organisasi implementasi.

42. Contoh rangkaian logika AND dapat direalisasikan sakelar elektrik atau mekanisme pengalih lain. Harus ada kode untuk 0/1, aturan kombinasi input-output, dan perilaku konkret yang sesuai tabel benar untuk semua input dalam kondisi operasi, bukan sekadar bahan sama.

43. Sistem dapat direpresentasikan melalui simulasi matematika tanpa menjalankan aturan komputasi pada medium-independent vehicle yang memiliki fungsi komputasi. Dalam pendekatan Piccinini, mekanisme komputasi memiliki fungsi dan organisasi yang memproses pembawa keadaan sesuai aturan. Contoh simulasi badai atau benda yang bergerak; simulasi dapat menghitung perilakunya, tetapi ini belum evidence bahwa badai atau benda mengeksekusi algoritme simulasi.

44. Fungsi yang dimaksud berdasarkan rancangan adalah AND. Kerusakan membuat operasi aktual berbeda, sehingga terjadi miscomputation relatif terhadap fungsi tersebut. Mengubah label menjadi OR hanya karena kerusakan menutupi perbedaan fungsi normatif dan perilaku aktual.

45. XOR $=(a\land\neg b)\lor(\neg a\land b)$. Pada 00: 0, 01: 1, 10: 1, 11: 0. Ini membuktikan tabel logika, bukan delay perangkat; realisasi dan pengukuran timing diperlukan.

### Kelompok 10

46. Empat pasangan sama mungkin, sehingga $H(X,Y)=2$ bit. Independensi memberi $H(X|Y)=H(X)=1$ bit, dan $I(X;Y)=H(X)-H(X|Y)=0$.

47. Peluang output benar $0{,}9$. Dengan input adil dan flip yang tidak bergantung nilai input, output juga adil, entropi satu bit. Galat mayoritas tiga pengiriman independen adalah $3(0{,}1)^2(0{,}9)+(0{,}1)^3=0{,}028$.

48. Dalam kondisi ideal standar reset logis bit tak diketahui seragam, batas Landauer adalah $k_B T\ln2$ kalor minimal yang dilepas ke lingkungan. Batas mengasumsikan proses dan kondisi termodinamika yang sesuai; energi keseluruhan perangkat juga mencakup kontrol, transmisi, kerja lain dan rugi fisik. Ini bukan biaya pasti setiap operasi logika.

49. Sinyal sensor membawa informasi natural lewat korelasi yang andal (dapat probabilistik) terhadap hujan. Tulisan membawa representational meaning melalui konvensi, dan bisa salah. Shannon mengukur peluang/ketidakpastian distribusi sinyal atau tulisan, tidak langsung mengukur kebenaran isi atau maknanya.

50. Dua bit memberi domain empat input; fungsi deterministik total pada domain ini dapat direpresentasikan oleh tabel kebenaran dan rangkaian Boolean. Jaringan biologis kontinu belum tentu memiliki abstraksi digit dan aturan yang sesuai; perlu evidence fungsi, dinamika, pembawa dan input-output yang relevan. Trainability berarti parameter dapat berubah melalui pelatihan, bukan bukti jaringan saat inferensi menafsirkan instruksi tersimpan.

### Kelompok 11

51. Pada masukan ya, peluang semua lima ulangan menolak paling banyak $2^{-5}=1/32$. Pada masukan tidak, tidak pernah ada penerimaan salah, sehingga galat nol. RP menggunakan distribusi probabilitas dan batas galat; NTM menerima jika ada cabang menerima tanpa penetapan peluang.

52. Batas bawah $\max(\lceil72/8\rceil,9)=9$. Batas atas rakus tajam $72/8+(1-1/8)9=9+63/8=16{,}875$. Karena waktu bulat, paling banyak 16 putaran. Batas tidak menentukan waktu tepat.

53. Masing-masing $1/2$ pada basis standar. Keadaan adalah $|-\rangle$, sehingga $H|-\rangle=|1\rangle$. Tanda minus adalah fase relatif yang tidak mengubah distribusi ukur langsung, tetapi mengubah interferensi setelah gerbang H.

54. Simulasi klasik ruang polinomial untuk sirkuit BQP efektif memberi pemutus klasik (mungkin waktu eksponensial). Itu tidak membuktikan algoritme klasik waktu polinomial atau $BQP\subseteq BPP$. Komputabilitas berbeda dari efisiensi.

55. Bold membahas semua proses fisik; modest membahas fungsi yang dapat dihitung melalui proses yang bisa digunakan pengamat berhingga; extended membahas efisiensi simulasi (misal overhead polinomial klasik). Supertask ideal menambahkan penyelesaian langkah tak hingga pada waktu berhingga dan pembacaan limit sebagai asumsi; belum ada evidence keterbacaan, constructibility dan reliabilitas fisik yang mengikutinya hanya dari deret waktu.

### Kelompok 12

56. Data 110 mempunyai dua angka satu. Target OK0. Sebelum $c$, $Q_E$; setelah $c,0,e$ menjadi $Q_{CE},Q_{PE},Q_{FE}$.

57. Misalnya data kosong dan penutup ganda ditolak. Kerusakan dua bit data yang mengubah 00 menjadi 11 mungkin lolos karena paritas sama; klaim ini mengasumsikan format tetap sah dan pemeriksa tidak berubah.

58. Dua penanda aktif melanggar invarian representasi one-hot, sehingga kondisi konkret tidak mewakili satu keadaan abstrak pada bukti. Tetapkan deteksi kode tidak sah, aturan pemulihan/error, timing perubahan penanda dan stimulus gangguan; uji realisasi itu. Tabel formal sehat tidak menjadi salah hanya karena representasi fisik gagal.

59. Konstanta dapat diberikan sebagai sumber informasi oracle yang sudah tersedia pada model; pembacaan digit eksak mengambil informasi yang dianugerahkan itu, tidak menghasilkan konstanta dari algoritme efektif biasa. Kriteria relevan antara lain keterbacaan input-output dan keterbangunan fisik dengan presisi yang diperlukan; aturan target independen, kemampuan memilih indeks serta reliabilitas juga perlu.

60. Proses dapat efektif menghasilkan keluaran aktual, tetapi klaim "menyelesaikan optimasi secara tepat" mensyaratkan keluaran optimal pada seluruh input yang sah. Heuristik tidak memenuhi jaminan itu meskipun berguna. Tidak ada fungsi baru yang terbukti efektif tetapi tak Turing-computable; target dan keluaran aktual harus dibedakan.

## Kunci Bagian B dan rubrik kasus

Setiap subbagian bernilai dua poin: satu untuk pernyataan/hasil yang tepat, satu untuk alasan atau derivasi yang diminta. Jumlah sepuluh poin per kasus.

### Kasus I

I.a. A pada mode 0→0; T menukar ke mode 1; A→1, B→0; T menukar ke mode 0; B→1. F penutup. Keluaran data 0101, dua angka satu, paritas nol.

I.b. Gunakan keadaan aktif $(m,p,h)$, dengan mode $m\in\{0,1\}$, paritas $p\in\{0,1\}$, indikator sudah ada data $h\in\{0,1\}$. Tambahkan keadaan selesai $F_0,F_1$ yang mengingat paritas dan keadaan gagal D. Awal $(0,0,0)$. Ini rancangan dengan paling banyak sebelas keadaan (delapan triple dan tiga tambahan), tidak mengklaim jumlah minimum yang mungkin.

I.c. Pada keadaan aktif, T mengganti $m\leftarrow1-m$ tanpa mengubah lainnya. A mengeluarkan bit $b=m$, B mengeluarkan $b=1-m$. Untuk keduanya perbarui $p\leftarrow(p+b)\bmod2$ dan $h\leftarrow1$. F mengakhiri ke $F_p$ jika $h=1$, selain itu D. Setelah $F_p$, simbol tambahan membawa ke D, dan D menyerap. Akhir masukan hanya memberi status sah dan paritas jika berada pada $F_p$; keadaan aktif atau D memberi status tidak sah. Jika peranti juga mengeluarkan data decode sambil membaca, data yang sudah dikeluarkan sebelum kesalahan harus diberi status INVALID, atau disimpan sampai validasi pada lapisan lain; jangan menganggap output streaming dibatalkan secara fisik. Dengan demikian output akhir yang diverifikasi adalah status/paritas, dan perhitungan data dapat diperiksa dari jejak.

I.d. Basis $(0,0,0)$ mewakili mode huruf nol, paritas kosong nol, belum ada keluaran. T tepat menukar mode tanpa menghasilkan bit. A/B menghasilkan bit sesuai mode, sehingga penjumlahan modulo dua memperbarui paritas dan $h$ menjadi satu. Induksi memberi makna tuple pada prefiks. F pada $h=0$ menolak data kosong, F pada $h=1$ pindah ke status final. Semua simbol berikutnya menolak karena spesifikasi satu bingkai.

I.e. Negatif format: TF (tidak ada bit keluaran, ERR) dan AF B (simbol tambahan sesudah F, ERR; gunakan kata AFB tanpa spasi). Positif pembeda mode: TAF mengeluarkan 1 dan paritas satu; tanpa penukaran, AF mengeluarkan 0 dan paritas nol. Positif tersebut menguji kesalahan interpretasi mode, negatif menguji format. Satu jejak abstrak cocok tidak menunjukkan setiap transisi perangkat fisik memenuhi aturan, timing dan kondisi alternatif.

### Kasus II

II.a. Simpul terjangkau $\{s,a,b,t\}$, jadi jawaban ya. $c$ tidak terjangkau dari $s$ karena satu busurnya hanya menuju $s$.

II.b. Tandai $s$. Ulangi pemeriksaan semua pasangan $(u,w)$; jika $u$ bertanda dan ada busur $u\to w$, tandai $w$. Invarian: $s$ terjangkau oleh lintasan panjang nol; tanda baru memperpanjang lintasan dari simpul yang telah terjangkau melalui satu busur.

II.c. Setelah sapuan tanpa tanda baru, tidak ada busur dari simpul bertanda ke simpul tidak bertanda. Induksi sepanjang lintasan dari $s$ memberi bahwa setiap ujung lintasan bertanda. Setiap sapuan yang mengubah tanda menambah paling sedikit satu simpul, jumlah simpul berhingga, sehingga proses berhenti.

II.d. Satu sapuan memeriksa $v^2$ pasangan; paling banyak $v$ sapuan termasuk sapuan terakhir tanpa perubahan, memberi $O(v^3)$. Matriks eksplisit memiliki ukuran sedikitnya $v^2$ simbol adjacency; pengodean indeks dan pemeriksaan yang digunakan mempunyai overhead polinomial. Maka prosedur waktu polinomial memberi keanggotaan P.

II.e. Sertifikat berupa urutan semua simpul dengan $s$ pertama dan $t$ terakhir. Periksa jumlah, tidak ada pengulangan, pasangan berurutan punya busur. Semua polinomial dalam ukuran graf eksplisit. Menelusuri seluruh permutasi memberi batas atas bagi prosedur pencarian itu; belum menunjukkan tidak ada prosedur lebih cepat. Masalah berbeda dari keterjangkauan biasa.

### Kasus III

III.a. Pasangan bit punya empat nilai seragam, $H(a,b)=2$ bit. XOR bernilai 0 pada 00 dan 11, 1 pada 01 dan 10, sehingga $H(q)=1$ bit.

III.b. Tidak invertibel, misalnya 00 dan 11 sama-sama memberi 0.

III.c. Target diganti menjadi $c\oplus a\oplus b$, sedangkan input asli tetap. Terapkan pemetaan sama dua kali:

```math
(c\oplus a\oplus b)\oplus a\oplus b=c.
```

Karena XOR bit dengan dirinya menghasilkan nol, ini invers diri. Dengan ancilla $c=0$, keluaran ketiga benar-benar $q$.

III.d. H pertama memberi $(|000\rangle+|100\rangle)/\sqrt2$. CNOT dari qubit pertama ke ketiga mengubah 100→101, sehingga $(|000\rangle+|101\rangle)/\sqrt2$. Hasil 000 dan 101 masing-masing peluang $1/2$, enam string lainnya nol.

III.e. Reversibel logis berarti pemetaan keadaan satu-satu; perangkat tetap memerlukan sumber daya fisik untuk kontrol, komunikasi dan mengatasi gangguan. Tidak ada klaim energi total nol. Satu pengukuran basis memilih satu string dengan peluang kuadrat modulus amplitudo, bukan menampilkan semua amplitudo. Interferensi adalah proses sebelum mengukur.

### Kasus IV

IV.a. Target independen adalah fungsi indikator berhenti untuk program dan input yang dikodekan. Model diberi konstanta real eksak yang telah mengandung semua jawaban dan operasi membaca digit secara eksak unit-cost. Ini sumber daya melampaui model efektif klasik.

IV.b. Jika akses digit dan pengodean diasumsikan benar untuk setiap indeks, model secara kondisional mengembalikan nilai HALT. Lima contoh simulasi numerik hanya menunjukkan keluaran pada lima kasus atau kondisi terbatas; tidak membuktikan konstanta tak komputabel dapat dibangun, presisi tidak terbatas tersedia, dan operasi bekerja semua kasus.

IV.c. Misalnya readability: apakah digit jauh dapat dibaca andal dan hasil akhir dikenali? Constructibility: bagaimana konstanta tak komputabel dipersiapkan secara fisik? Settability: apakah indeks arbitrer dapat dipilih? Reliability: apakah galat kendali/ukur merusak bit? Repeatability: apakah pembacaan pada alat yang relevan dapat diulang? Target HALT sendiri independen, tetapi syarat lainnya belum didukung. Minimal tiga dengan implikasi konkret sudah cukup.

IV.d. Matematis CT membatasi prosedur efektif biasa; pemberian konstanta/oracle tak komputabel adalah perubahan asumsi, bukan prosedur efektif klasik. Modest CT akan ditentang oleh perangkat yang sungguh menghasilkan HALT dan memenuhi usability, bukan hanya model. Extended CT menanyakan overhead polinomial simulasi; di sini masalah utama bahkan menyangkut komputabilitas, dan biaya satu akses eksak adalah asumsi, bukan hasil kinerja.

IV.e. Contoh pernyataan jujur: "Model ideal yang mengasumsikan konstanta real dengan bit HALT dan akses digit eksak dapat mengembalikan target tersebut secara kondisional. Simulasi terbatas pada lima masukan menghasilkan hasil yang dilaporkan. Keterbangunan konstanta, pembacaan presisi arbitrer, reliabilitas seluruh input, dan refutasi tesis fisik belum ditunjukkan." Tidak menyatakan adanya perangkat fisik atau refutasi tesis matematis.

## Setelah evaluasi

Catat skor kelompok secara terpisah. Bila skor belum memenuhi ambang, fokus pada unit yang relevan dan kerjakan ulang soal dengan data baru; jangan hanya menghafal jawaban. PCO01–03 menguji definisi, representasi dan bukti dasar; PCO04–07 menguji mesin, bahasa dan ketakterputusan; PCO08–11 menguji sumber daya, fisika, informasi dan model lanjutan; PCO12 serta kasus integratif menguji kemampuan memadukan seluruhnya.

Sumber evaluasi adalah kompetensi aktual pada peta PCO-v1: K1 Turing, K2/K2a Chalmers, K3 Piccinini, K4 Shannon, K5 Computer History Museum, K6 Mathematics for Computer Science, K7 catatan resmi MIT 18.404J, K8 Pitts–Kohn, K9 Shannon 1938, K10 Landauer, K11 Bennett, K12 von Neumann (bagian relevan), K13 CMU Scheduling, K14 Arora–Barak, K15 Watrous IBM Quantum Learning, K16 MIT 6.845, K17 Piccinini 2015, K18 Petzold edisi pertama (sampel yang benar-benar tersedia). Locator dan batas akses dicatat di [COVERAGE.md](COVERAGE.md) dan [REFERENCES.md](../../REFERENCES.md). Soal dan kasus seluruhnya baru. Tidak ada klaim pembacaan buku penuh yang tidak tersedia, dan kelulusan ujian tidak mengesahkan klaim perangkat keras yang belum diuji.

