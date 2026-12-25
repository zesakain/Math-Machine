# Bab 13.1 B — Evaluasi akhir C Basic hingga Systems Programming

## CSP13.05 — Evaluasi akhir C Basic hingga Systems Programming

Tujuan evaluasi ini bukan menghafal semua syntax. Kamu harus mampu menerangkan bagaimana kode berperilaku menurut bahasa C, mengelola batas dan lifetime, menerapkan kontrak API, serta membedakan correctness dari kinerja, dan correctness lokal dari jaminan OS atau konkurensi.

Siapkan kertas untuk trace dan tulis asumsi setiap kali suatu hasil bergantung pada tipe, compiler, ABI, OS atau spesifikasi eksternal. Evaluasi terbagi menjadi 65 soal pendek dan 4 studi kasus masing-masing 5 bagian.

### Aturan pengerjaan

- Baseline portable teaching: C17 kecuali tertulis C23. Bagian OS menyebut target Linux/POSIX dengan sengaja, bukan bagian standar bahasa C.
- Kode atau pseudocode pada soal dan pembahasan adalah ilustrasi untuk dianalisis. Tidak ada tuntutan mengeksekusi contoh UB, input invalid yang melanggar precondition, atau operasi file yang berpotensi merusak data.
- Jawab mandiri dahulu. Setelah seluruh jawaban ditulis, gunakan pembahasan. Jika menemukan bug dalam kode yang kamu tulis, revisi dan catat alasan; bukan sekadar mengubah output expected.
- Jika pertanyaan menyebut rentang model tertentu, gunakan rentang tersebut, bukan asumsi mesin pribadi. Pada record wire, satu oktet = 8 bit.
- Jawaban alternatif sah bila memenuhi kontrak dan dapat diterangkan.

### Skor dan kriteria ketuntasan

| bagian | jumlah | skor |
|---|---:|---:|
| A, 13 bab × 5 soal pendek | 65 | 130 (2 per soal) |
| B, 4 studi kasus × 5 bagian | 20 | 120 (6 per bagian) |
| Total | 85 | 250 |

Soal pendek: 2 poin bila jawaban benar dengan sebab/asumsi ketika relevan; 1 poin bila gagasan inti benar tetapi syarat penting atau perhitungan hilang; 0 bila salah atau tidak dijawab. Soal studi kasus memakai pembagian poin yang disebutkan di pembahasan. Tidak ada pengurangan nilai karena jawaban salah.

Target ketuntasan minimum adalah **200/250**, dengan sedikitnya **6/10 pada setiap kelompok bab** dan **18/30 pada setiap studi kasus**. Ketiga syarat harus terpenuhi; nilai tinggi pada topik yang sudah dikuasai tidak boleh menutupi kelemahan topik lain.

Selain itu, jangan menganggap siap mengimplementasikan program systems secara mandiri bila masih menggunakan perilaku yang jelas tidak terdefinisi, melanggar lifetime atau batas array, kehilangan ownership saat realloc, menelan kegagalan I/O tanpa status, atau menganggap data race dan volatile sebagai aman. Perbaiki bagian tersebut, tulis tes regresi aman dan jawab ulang konsep terkait sebelum melanjutkan. Ini kriteria remediasi kompetensi, bukan klaim bahwa nilai ujian adalah sertifikasi profesional.

## Bagian A — Soal pendek per bab

### A01 — Program, main dan diagnostic

1. Apa perbedaan program sumber C, source file, translation unit, dan executable?
2. Untuk hosted C, tulis signature main tanpa argumen dan jelaskan return 0.
3. Kesalahan constraint terdeteksi saat translation vs undefined behavior pada program yang valid secara sintaks. Apa beda jaminannya?
4. Mengapa compiler menerima kode dengan warning belum cukup sebagai verifikasi?
5. Output dari tool build berhasil, tetapi user berkata program menghasilkan angka salah. Sebutkan langkah pertama yang terukur.

### A02 — Tipe, representasi dan edisi bahasa

6. Apa beda byte C, bit dan oktet?
7. Bila int 32 bit dan unsigned int 32 bit, berapa rentang unsigned int?
8. Mengapa `sizeof(long)==8` tidak boleh diasumsikan dari mesin 64 bit?
9. Sebutkan dua perbedaan C17/C23 yang memengaruhi kode buku ini.
10. Jika protocol mewajibkan oktet dan uint16_t, syarat apa yang perlu diverifikasi saat porting?

### A03 — Ekspresi, kontrol dan checked arithmetic

11. Apa hasil `11 - 2 * 3` dan `-11 % 4`?
12. `-1 < 1u` memberikan apa dalam C17?
13. Perbaiki `f(i++,i++)` untuk menyampaikan nilai i dan i+1 dalam urutan, asumsi dua increment representable.
14. Diberi size_t n dan s positif. Sebelum n*s, tes apa untuk menghindari wrap ukuran?
15. Pada `for (int i=0;i<6;++i)`, continue saat genap, break saat i=5 sebelum penambahan. Berapa jumlah i yang diproses?

### A04 — Fungsi, array dan string

16. Mengapa `void scan(int a[9])` tidak memberikan panjang 9 ke callee?
17. Deklarasi `int run();` pada C17 dan C23 bermakna sama?
18. Diberi `char s[6]="abc"`. Nilai sizeof s dan strlen(s)?
19. Mengapa `strncpy(dst,src,cap)` tidak menjamin dst merupakan string?
20. Fungsi output max mengembalikan false pada length=0 dan out awal 15. Apa postcondition bila kontrak failure-unmodified?

### A05 — Pointer, lifetime dan alokasi

21. Array a[4] mempunyai pointer `a+4`. Apakah membentuk pointer dan membaca `*(a+4)` legal?
22. Mengapa fungsi tidak boleh mengembalikan alamat variabel otomatis lokal untuk dipakai sesudah return?
23. Apa bahaya `p = realloc(p,new_count)` ketika alokasi nonzero gagal?
24. Bila realloc sukses, pointer alias ke objek alokasi lama boleh tetap digunakan karena alamat numerik sama?
25. Buat urutan pemeriksaan sebelum malloc untuk n elemen berukuran s.

### A06 — Aggregate, generik dan opaque API

26. Apa perbedaan struct dengan union?
27. Mengapa `memcmp(&a,&b,sizeof a)==0` bukan tes equality universal untuk struct?
28. Bolehkah mengirim struct mentah sebagai format jaringan stabil?
29. Apa tujuan `_Generic` di C17?
30. Bagaimana opaque API menyembunyikan layout object?

### A07 — Translation, link, build dan tes

31. Preprocessing, compile, assemble, link: bedakan artefak utama menurut pipeline lazim compiler.
32. Dua file mendefinisikan fungsi external sama dengan body biasa. Mengapa masalah?
33. Source meng-include header yang mendeklarasikan fungsi, tetapi object definisinya tidak disertakan saat linking. Hasil lazim?
34. Mengapa test dengan assert yang punya side effect buruk untuk release?
35. Sebutkan kegunaan serta batas ASan/UBSan dan perbedaan test debug vs optimized release.

### A08 — ABI, optimasi dan profil

36. ABI berbeda dari API bagaimana?
37. Apa maksud aturan as-if dalam optimasi C?
38. Mengapa volatile bukan pengganti mutex untuk shared counter?
39. Dua rangkaian tes: satu memakai hasil fungsi, satu membuang hasil fungsi murni. Mengapa benchmark kedua dapat menyesatkan?
40. Sampel latency 2, 3, 3, 5, 100 µs. Median dan apa yang tampak?

### A09 — Algoritma dan struktur data

41. Linear search pada array n elemen yang tidak memuat key: jumlah perbandingan equality?
42. Binary search mencari dengan invariant [lo,hi) dan target terurut. Mengapa `lo+(hi-lo)/2` lebih aman dari `(lo+hi)/2`?
43. Mengapa push dynamic array yang doubling memiliki amortized O(1), bukan worst-case O(1)?
44. Queue FIFO berbentuk ring buffer. Nilai head dan tail sama ambigu apa?
45. Hash table dengan collision: apakah lookup selalu O(1)?

### A10 — OS, process dan virtual memory

46. Pada host Linux, fork sukses memberikan apa kepada parent dan child?
47. Apa tujuan waitpid setelah child selesai?
48. Mengapa pointer virtual sama di dua process tidak membuktikan mereka menunjuk objek fisik sama?
49. Apa beda page fault dan segmentation fault?
50. Apa beda process dan thread terhadap address space?

### A11 — File, stream, crash dan IPC

51. Apa beda file descriptor POSIX dan FILE* C stdio?
52. Pada read(fd,buf,8) di Linux, hasil 3 berarti error?
53. Fwrite berhasil dan fflush sukses. Apakah otomatis persisten setelah listrik padam?
54. Sebutkan bagaimana pipe byte-stream mempertahankan framing record ukuran 7.
55. Mengapa `fclose(fp)` dapat menjadi langkah penting pemeriksaan error?

### A12 — Threads, atomic dan synchronization

56. Dua thread menulis integer biasa sama tanpa happens-before. Bagaimana status C?
57. Relaxed atomic increment untuk counter independen memberi apa yang tidak diberikan volatile?
58. Kapan store release flag dan load acquire flag dapat memublikasikan data nonatomik sebelumnya?
59. Mengapa condition variable wait lazim dikelilingi while predicate belum terpenuhi?
60. Dua thread masing-masing memiliki counter berbeda di cache line sama. Apa itu false sharing?

### A13 — Record integratif dan verifikasi

61. Record wire berukuran 7: byte version 1, id uint16 BE, measurement int16 two's complement BE quarter units, flag 0/1, checksum sum 6 byte mod256. Berapa banyak byte id dan measurement masing-masing?
62. Byte record `01 00 02 00 04 00 07` valid? Decode.
63. Byte measurement `FF FE` mewakili apa?
64. Mengapa validasi version, flags, length dan checksum sebelum mengubah output?
65. Apakah checksum sum modulo 256 menjamin autentikasi atau deteksi semua corruption?

## Bagian B — Studi kasus terintegrasi

### Kasus A — Record codec dan transaksi append

Sebuah koleksi record tunggal memakai format wire tetap (lihat CSP13 A). Satu oktet 8 bit; platform mendukung integer exact-width yang diperlukan. Setiap record terdiri dari 7 byte:

| offset | field |
|---:|---|
| 0 | version, wajib 1 |
| 1–2 | id uint16 big-endian |
| 3–4 | measurement int16 two's complement big-endian, unit raw adalah seperempat unit fisik |
| 5 | flag, hanya 0 atau 1 |
| 6 | checksum jumlah enam byte sebelumnya modulo 256 |

API decode menerima panjang exact 7; output tidak berubah bila salah. Append koleksi single-owner menolak invalid record dan tidak mengubah state bila alokasi gagal.

a. Encode id=0x2345, measurement −12,75 unit, flag1. Tunjukkan raw signed, pola dua byte, dan checksum lengkap.

b. Decode `01 12 34 80 00 00 C7`. Beri id, measurement, flag dan validitas.

c. Buat dua input invalid dari record A1: satu checksum salah karena data berubah, satu checksum benar tetapi flag ilegal. Apa yang harus terjadi pada output lama?

d. Koleksi punya len=cap=8, pointer valid. Susun langkah append satu record yang bisa gagal, target kapasitas 16 jika representable.

e. Bedakan bukti failure atomicity API, validasi integritas wire, dan atomicity persistence/concurrency. Apakah checksum membuktikan ketiganya?

### Kasus B — Algoritma C, bounds dan pengujian

Sebuah array int monoton nondecreasing A berisi [-3,-1,-1,0,4,4,9]. API lower_bound menerima n dan key. Ia mengembalikan indeks pertama i yang memenuhi A[i]≥key, atau n jika tidak ada. Pointer A boleh null hanya bila n=0. Gunakan indeks size_t dan interval [lo,hi).

a. Untuk key −1, 3, 10, dan array kosong, tentukan keluaran.

b. Tulis pseudocode lower_bound dengan midpoint aman dan kondisi pembaruan yang tepat.

c. Nyatakan invariant yang cukup untuk membuktikan hasil, jelaskan preservation dan termination.

d. Tentukan worst-case jumlah iterasi untuk n=7, dan mengapa linear scan tidak sama complexity.

e. Buat rencana test deterministic termasuk duplicate, empty, target INT_MIN/INT_MAX, dan satu implementation defect yang setiap test relevan dapat mendeteksi.

### Kasus C — Framing file, error dan crash consistency

Pada Linux, sebuah file atau byte-stream menyimpan rangkaian record 7 byte. Pembaca memakai read dengan request positif dan mengumpulkan data sampai tepat 7 sebelum decode. Penulis hendak mengganti file snapshot keadaan koleksi, dengan satu writer. File sementara dibuat aman di direktori target yang sama.

a. Urutan hasil read dari satu record: 2 byte, 3 byte, 2 byte. Berapa decode yang sah? Apa yang dilakukan dengan tiap fragmen?

b. Jika hasil read berikut variabel: (i) 0 ketika offset0; (ii) 0 ketika offset3; (iii) −1 EINTR sebelum transfer; (iv) −1 EIO. Klasifikasikan.

c. Sebutkan perbedaan fflush, fsync pada file, rename dalam direktori sama, fsync direktori. Apa batas jaminan?

d. Rancang urutan publikasi snapshot baru tanpa menimpa file produksi sebelum snapshot lengkap; apa bila disk penuh saat menulis?

e. Seorang worker process memproduksi record lewat pipe untuk parent. Mengapa parent membaca sampai EOF (menutup write end yang tidak dipakai) dan memanggil waitpid?

### Kasus D — Concurrency, cache dan profil ilmiah

Satu producer mengisi struct Record payload dan kemudian menetapkan atomic ready flag dari 0 ke 1. Satu consumer menunggu flag lalu membaca payload. Payload tidak diubah lagi hingga consumer selesai melalui mekanisme koordinasi lain; flag diinisialisasi sebelum kedua thread mulai. Sistem terpisah memakai shared queue dynamic untuk record, yang awalnya hanya single-owner. Lalu tim mengukur latensi append.

a. Apakah ready volatile int memberi jaminan sinkronisasi payload? Jelaskan.

b. Gunakan store release dan load acquire untuk pola one-shot. Nyatakan kondisi yang membuat pembacaan payload sah.

c. Bolehkah mengganti ready pada queue multi-producer dengan atomic len saja sementara realloc berlangsung? Beri desain yang benar dahulu.

d. Dua counter atomik yang berbeda mengalami latency buruk ketika ditulis dua core. Apa false sharing dan eksperimen pembeda yang berkualitas?

e. Latensi lima operasi 2,3,3,5,100 µs, lalu satu run lain 2,2,3,4,10 µs setelah perubahan. Apa yang dapat dan tidak dapat disimpulkan?

## Pembahasan Bagian A

### A01 — Program, main dan diagnostic

1. Source file berisi kode sebelum preprocessing. Translation unit adalah hasil sumber termasuk header/konfigurasi preprocessing yang relevan. Program dapat terdiri dari beberapa translation unit; executable merupakan produk build yang dapat dimuat untuk dijalankan oleh lingkungan yang sesuai.

2. `int main(void)`; return 0 menyatakan terminasi berhasil ke host. Pada main hosted, mencapai akhir body ekuivalen return 0.

3. Pelanggaran syntax/constraint mengharuskan diagnostic sesuai aturan standar; tidak menjamin compiler menolak seluruh executable. UB berarti bahasa tidak menentukan hasil eksekusi pada keadaan tersebut; diagnostic tidak selalu diwajibkan.

4. Warning menemukan pola potensial, bukan bukti correctness. Perlu kontrak, pemeriksaan hasil tes, boundary dan untuk UB analisis/sanitizer; compiler yang berbeda juga dapat menemukan hal berbeda.

5. Reproduksi dengan input dan hasil expected yang tepat, catat versi/build/environment, kemudian buat tes pembeda antara fungsi yang seharusnya dan output aktual. Kompilasi sukses tidak menjamin fungsi benar.

### A02 — Tipe, representasi dan edisi bahasa

6. Bit adalah pilihan biner. Byte C adalah unit sizeof(char)=1 dengan CHAR_BIT bit, pada C minimal 8. Oktet tepat 8 bit.

7. 0 sampai 2^32−1=4,294,967,295; untuk unsigned gunakan nilai modulo 2^32.

8. Ukuran long ditentukan ABI/implementasi dan tidak otomatis mengikuti ukuran pointer; LP64 vs LLP64 berbeda. Gunakan sizeof dan batas dari limits.h, atau fixed-width yang ada jika format wajib.

9. Contohnya daftar parameter kosong berubah menjadi nol parameter (C17 deklarasi tanpa prototype), stdckdint.h untuk checked add/sub/mul C23, dan C23 two's complement signed. Periksa compiler/library sebelum memakai fitur.

10. CHAR_BIT==8 untuk array byte biasa mewakili oktet dan tipe exact-width uint16_t tersedia. Definisikan urutan byte eksplisit, jangan bergantung endian host.

### A03 — Ekspresi, kontrol dan checked arithmetic

11. 5 dan −3. Perkalian mengikat dahulu; quotient −2 menuju nol sehingga remainder −3.

12. False; int −1 dikonversi ke unsigned int menjadi UINT_MAX.

13. `int a=i; ++i; int b=i; ++i; f(a,b);`. Statement berurutan; bentuk awal dua perubahan unsequenced pada i adalah UB.

14. Tolak jika `n > SIZE_MAX / s`. Pembagi s positif, syarat setara produk matematika melebihi batas. Jika n nol hasil nol sah.

15. 4 = 1+3. Continue tetap melakukan increment for; break pada 5 keluar tanpa menjumlah.

### A04 — Fungsi, array dan string

16. Deklarasi parameter array disesuaikan menjadi pointer. Angka 9 tidak menjadi metadata panjang; kirim length eksplisit atau kontrak minimum.

17. Tidak. Dalam deklarasi C17 ia tidak memberikan informasi parameter; C23 daftar kosong berarti nol parameter. Pakai `int run(void);` lintas edisi.

18. 6 dan 3; kapasitas total berbeda dari data sebelum terminator.

19. Jika tidak ada null dalam cap byte sumber, hasil tidak memiliki terminator. Ia juga menulis hingga cap byte dan mensyaratkan region tujuan valid.

20. out tetap 15; tidak membaca a[0]. Bool/status diperlukan sebab tidak ada maksimum biasa untuk koleksi kosong.

### A05 — Pointer, lifetime dan alokasi

21. Membentuk one-past pointer legal untuk array sama; dereference yang dievaluasi tidak.

22. Masa hidup objek berakhir ketika blok/fungsi ditinggalkan, sehingga alamat tidak boleh dipakai mengakses objek lama.

23. Null menimpa satu-satunya pointer lama, sehingga allocation lama yang masih hidup bocor. Pakai temporary, cek null, baru commit. Ukuran nol punya aturan edisi berbeda, hindari bila kontrak tidak mengizinkan.

24. Tidak. Objek lama berakhir, pointer lama/alias tidak lagi boleh digunakan mengaksesnya; pakai pointer hasil dan bentuk ulang alias yang sah.

25. Validasi n dan s sesuai kontrak, tolak `s != 0 && n > SIZE_MAX/s`, tangani requested zero secara eksplisit, hitung bytes, panggil malloc, cek hasil null sebelum dereference dan tetapkan ownership.

### A06 — Aggregate, generik dan opaque API

26. Struct memiliki objek anggota yang berbeda, umumnya tersusun menurut urutan deklarasi dengan padding. Union menyimpan anggota pada storage yang tumpang tindih; penggunaan tag/active member dan batas representasi perlu dipahami.

27. Padding dan encoding representasi dapat berbeda bagi field semantik sama; bandingkan anggota menurut kontrak (termasuk string/float khusus).

28. Tidak secara portabel; padding, alignment, endian, dan ukuran tipe bisa berbeda. Encode field berlebar tertentu secara eksplisit.

29. Pemilihan ekspresi berdasarkan tipe controlling expression saat translation; bukan switch tipe runtime. Asosiasi harus memenuhi constraint, dan controlling expression tidak dievaluasi.

30. Header mendeklarasikan tag incomplete misalnya `struct Engine;`, mengekspos pointer dan fungsi create/destroy/read; definisi struct berada di implementation. Ownership dan lifetime harus jelas; pengguna tidak dapat sizeof incomplete object.

### A07 — Translation, link, build dan tes

31. Preprocessing mengolah directive/macro/header; compile menerjemahkan TU ke bentuk target/IR/assembly; assembler menghasilkan object machine code/relocation; linker memadukan object/library menyelesaikan symbol. Compiler bisa menggabungkan fase menurut implementasi.

32. Program melanggar requirement definisi external tunggal; linker umumnya memberi duplicate symbol. Nama internal dari static terpisah antar TU.

33. Unresolved external / undefined reference pada link, bukan bukti bahwa prototype tidak benar. Tambahkan object/library yang menyediakan definisi kompatibel.

34. Bila NDEBUG disetel, assert dapat tidak mengevaluasi ekspresi sehingga side effect hilang. Lakukan pekerjaan bersyarat di luar assert.

35. Sanitizer membantu mendeteksi kelas akses/lifetime dan UB tertentu pada jalur teruji, bukan bukti bebas semua bug. Debug/release bisa berbeda karena optimization, assert, layout dan timing; jalankan tests keduanya.

### A08 — ABI, optimasi dan profil

36. API adalah kontrak pemanggilan tingkat sumber; ABI mengatur interaksi binary: calling convention, ukuran/alignment, layout, mangling/link symbol, register/stack dan aturan platform.

37. Compiler bebas mentransformasi program selama perilaku teramati yang diwajibkan model abstrak tetap dipertahankan. UB tidak menyediakan kontrak yang sama.

38. Volatile tidak menyediakan atomic read-modify-write atau hubungan happens-before yang diperlukan. Data race nonatomik tetap UB.

39. Optimizer dapat menghapus pekerjaan yang tidak memengaruhi hasil teramati. Pastikan output yang benar-benar dikonsumsi dan harness tidak mengukur kerja kosong.

40. Median 3 µs; satu tail outlier 100 µs. Jangan mengatakan semua operasi 3 µs; nyatakan sampel, workload, metode pengukuran dan distribusi.

### A09 — Algoritma dan struktur data

41. n, kasus terburuk Θ(n).

42. Jika 0≤lo≤hi≤n maka hi−lo aman; midpoint tidak melebihi hi. lo+hi dapat overflow size_t meski kedua indeks valid.

43. Realloc/copy saat kapasitas penuh dapat O(n), tetapi total copy dari kapasitas geometris sampai n berjumlah O(n). Biaya keseluruhan n push O(n), per push rata-rata amortized konstan; gagal alokasi ditangani.

44. Dapat berarti kosong atau penuh bergantung kontrak. Gunakan count, status, atau sisakan satu slot; jangan menebak.

45. Tidak; expected O(1) memerlukan asumsi hash/load factor dan penanganan collision. Kasus terburuk dapat linear; correctness tetap membutuhkan equality key.

### A10 — OS, process dan virtual memory

46. Parent menerima PID child (positif), child menerima 0; jika gagal parent menerima −1 dan errno, tidak ada child baru. Bukan satu alur dengan dua nilai return pada satu objek proses.

47. Mengambil state/status child dan melepaskan resource status child yang telah terminasi. Tanpa wait/reaping yang sesuai, child dapat menjadi zombie.

48. Masing-masing memiliki address-space mappings dan proteksi sendiri; alamat numerik yang sama dapat diterjemahkan ke physical page berbeda atau shared mapping disengaja.

49. Page fault adalah exception translasi/proteksi yang dapat ditangani OS (misalnya load page/demand allocation). Akses yang tidak sah bisa menghasilkan SIGSEGV pada Linux; tidak setiap page fault fatal.

50. Process biasanya punya address space terpisah; threads dalam process berbagi address space dan resource tertentu, masing-masing punya alur eksekusi/stack. Shared data memerlukan sinkronisasi.

### A11 — File, stream, crash dan IPC

51. Descriptor adalah handle integer OS untuk open file description; FILE* mengacu objek stream C dengan buffering/state library. Jangan mencampur I/O keduanya tanpa aturan sinkronisasi yang benar.

52. Tidak; short read sukses. Proses 3 byte dan lanjut baca sisa jika kontrak menuntut tepat 8. Return 0 untuk request nonzero pada EOF/stream end sesuai objek; −1 error dengan errno.

53. Tidak. fflush membawa buffered stdio ke lapisan bawah, belum menjamin device durable. Pada Linux perlu cek fsync untuk file dan, bila nama file baru/rename harus persisten, sync direktori serta kontrak filesystem/storage.

54. Penerima mengakumulasi byte hingga buffer tepat 7 sebelum decode. Short read bukan batas pesan. EOF sebelum record berikut bersih berbeda EOF setelah sebagian record (truncated).

55. fclose dapat gagal menyelesaikan write/flush tertunda; periksa hasil dan jangan menganggap semua data sukses hanya karena fwrite sebelumnya. Pointer stream tidak boleh dipakai sesudah close.

### A12 — Threads, atomic dan synchronization

56. Dua akses conflicting, minimal satu nonatomik dan tanpa urutan happens-before menghasilkan data race dan UB.

57. Atomic read-modify-write dan per-object modification order; tidak dengan sendirinya memublikasikan nonatomik payload atau menyinkronkan data lain.

58. Jika load acquire membaca store release atau nilai dari release sequence yang relevan; write payload sequenced-before release, read payload setelah acquire, membentuk happens-before. Harus cegah overwrite/race lain.

59. Wakeup bisa terjadi tanpa predicate benar, dan thread lain dapat mengubah keadaan sebelum mutex diperoleh. Predicate dibaca dengan mutex yang sama, ulangi pemeriksaan.

60. Secara logis objek berbeda, tetapi coherence line yang sama dipindah/invalidate ketika ditulis, berpotensi memperlambat. Bukan data race otomatis; ukur sebelum/selesai memperbaiki layout.

### A13 — Record integratif dan verifikasi

61. Dua byte untuk id dan dua untuk measurement. Posisi 1..2 dan 3..4 jika indeks awal 0; flag byte5, checksum byte6.

62. Ya: checksum 1+0+2+0+4+0=7. id=2, measurement raw4=1 unit, flag0.

63. Unsigned pola 65534, signed two's complement 65534−65536=−2 quarter units, yaitu −0,5 unit.

64. Jika error, output lama harus tetap sesuai kontrak. Decode ke temporary lalu commit; partial write merusak failure atomicity program.

65. Tidak. Dua kenaikan/penurunan yang saling mengimbangi atau pertukaran byte bisa lolos. Ia hanya pemeriksaan integritas sederhana, bukan MAC atau tanda tangan.

## Pembahasan Bagian B

### Kasus A — Record codec dan transaksi append

a. −12,75×4=−51. Pola uint16 adalah 65536−51=65485=0xFFCD. Id=0x23 0x45. Enam byte 01 23 45 FF CD 01, jumlah desimal 1+35+69+255+205+1=566. 566 mod256=54=0x36. Record final `01 23 45 FF CD 01 36`. **6 poin:** raw 2, pola/field 2, checksum/final 2.

b. Checksum dihitung 1+18+52+128+0+0=199=0xC7, valid. id=0x1234=4660. Measurement 0x8000 adalah −32768 raw, =−8192 unit. Flag0, version1. **6 poin:** checksum 2, id 1, signed conversion 2, flag/version 1.

c. Pertama ubah id byte 23 menjadi 24, pertahankan 36: `01 24 45 FF CD 01 36`; checksum mestinya 37, invalid. Kedua ubah flag01 menjadi02 dan checksum36 menjadi37: `01 23 45 FF CD 02 37`; checksum benar tetapi flag bukan 0/1, invalid. Output lama tetap pada kedua kasus. **6 poin:** invalid checksum 2, flag+checksum 2, unchanged 2.

d. Validasi record dulu ke temp. Pastikan len+1 representable dan target pertumbuhan 16 sesuai invariant len≤cap. Cek cap baru ≤SIZE_MAX/sizeof *data. Untuk ukuran nonzero gunakan pointer tmp=realloc(data,new_cap*sizeof *data); jika null, pointer/length/cap lama tetap. Jika sukses jangan pakai alias lama, update pointer dan cap; tulis record temp pada indeks len, baru increment len. Tidak ada langkah yang masih dapat gagal setelah commit kecuali kontrak lain yang belum ditangani; penulisan record temp sah dengan alias aman. **6 poin:** validation/overflow 2, temporary realloc dan failure 2, publish state/index 2.

e. Failure atomicity API: fungsi error tidak mengubah state yang dapat diamati sesuai kontrak single-owner, dicapai dengan validasi/temp/commit. Integritas wire: panjang/version/flag/checksum menguji properti format, checksum bukan autentikasi dan dapat collision. Persistence/concurrency memerlukan protokol file durable atau synchronization; struct assignment, realloc dan checksum bukan atomics atau crash transaction. **6 poin:** setiap kategori 2.

### Kasus B — Algoritma C, bounds dan pengujian

a. −1→1 (duplikat pertama); 3→4 (A[4]=4); 10→7 (sentinel n); array kosong→0. **6 poin:** 1,5 per hasil.

b. `lo=0; hi=n; while(lo<hi){ mid=lo+(hi-lo)/2; if(A[mid]<key) lo=mid+1; else hi=mid; } return lo;` Jika n=0 loop tidak membaca A. Untuk n positif A harus menunjuk n elemen sah. **6 poin:** midpoint 2, kedua update 2, terminasi dan n0 2.

c. 0≤lo≤hi≤n; semua indeks `j<lo` memiliki `A[j]<key`; semua j≥hi, `j<n` memiliki A[j]≥key. Awalnya kedua wilayah hasil empty. mid∈[lo,hi); bila `A[mid]<key`, urutan menjamin semua indeks sampai mid kurang dari key; lo=mid+1 aman. Sebaliknya semua indeks ≥mid memenuhi ≥key, hi=mid. Panjang hi−lo turun ketat. Saat lo=hi, kedua wilayah menyatu sehingga batas pertama ditemukan. **6 poin:** invariant 2, dua cabang 2, terminasi/hasil 2.

d. Pada n=7, setelah setiap iterasi interval tersisa maksimal floor(length/2), jadi 7→3→1→0, paling banyak 3 iterasi. Linear scan bisa memeriksa 7 dibanding 3. Untuk umum lower_bound berbiaya O(log(n+1)), linear O(n); precondition sorted dan akses acak penting. **6 poin:** 3 dan trace 2, complexity 2, precondition 2.

e. Tes existing array key −1 untuk duplikat (deteksi salah `<=` yang melewati equals), key 3 (insertion), key 10 (sentinel), NULL n=0 (tidak membaca), singleton, semua sama, nilai ekstrem array `{INT_MIN,0,INT_MAX}` dengan dua key batas. Model acuan linear first ≥key, bukan menyalin binary search. Defect `hi=mid-1` bisa menghilangkan kandidat dan underflow; test target di indeks0 menemukan. Jalankan debug, optimized dan sanitizer pada input valid. **6 poin:** jenis tes 2, oracle dan mutant 2, boundary/safety/CI 2.

### Kasus C — Framing file, error dan crash consistency

a. Satu decode setelah 2+3+2=7. Simpan offset 2 kemudian5; request berikutnya maksimal sisa 5 lalu2. Jangan parse fragmen pendek atau reset offset. **6 poin:** jumlah 2, offset 2, batas/request 2.

b. (i) EOF bersih (request nonzero pada stream yang dimodelkan). (ii) truncated record, bukan EOF bersih dan tidak commit. (iii) retry dengan offset sama untuk EINTR sesuai kontrak Linux read sebelum data. (iv) laporan I/O error, jangan menganggap EOF normal. **6 poin:** masing-masing kasus 1,5.

c. fflush membuang buffer stdio ke OS; fsync file meminta data/metadata file durable sebelum lanjut, cek error. Rename same-filesystem mengubah namespace secara atomik dari sudut pandang observer (bukan otomatis durable seluruh transaksi). fsync direktori membantu persistensi nama/rename pada Linux filesystem yang mendukung. Hardware/filesystem dan penanganan error tetap berpengaruh; tidak ada jaminan universal hanya dari nama syscalls. **6 poin:** 4 fungsi masing-masing 1,5, termasuk batas.

d. Buat temporary eksklusif di direktori target; tulis seluruh data (ulang short writes sesuai kontrak, deteksi error), flush stdio jika dipakai, fsync file dan cek close. Jika semua berhasil, rename ke target pada filesystem sama, lalu fsync direktori. Jika disk penuh sebelum rename, laporkan error dan hapus/recover temporary milik program, snapshot lama tidak diganti. Jika error setelah rename, jangan mengklaim rollback otomatis; laporkan state durability uncertain/recovery. **6 poin:** write/temp dan checks 2, rename/sync 2, failure sebelum/sesudah 2.

e. Setiap process harus menutup ujung pipe yang tidak digunakan; EOF baru muncul setelah seluruh writer descriptors yang relevan ditutup. Parent membaca fragmen sesuai framing dan membedakan record truncated. waitpid mengambil status child dan reap resource. Baca sambil child menghasilkan data untuk menghindari deadlock buffer penuh bila parent menunggu terlebih dahulu. **6 poin:** close/EOF 2, framing 1, wait 2, deadlock 1.

### Kasus D — Concurrency, cache dan profil ilmiah

a. Tidak. Volatile bukan atomic atau synchronization. Akses flag konflik nonatomik sendiri dapat data race. Payload write/read tanpa happens-before juga race. **6 poin:** volatile vs atomic 2, data-race flag 2, payload ordering 2.

b. Producer menulis seluruh payload, kemudian atomic_store_explicit(&ready,1,memory_order_release). Consumer melakukan atomic_load_explicit(&ready,memory_order_acquire) dan membaca payload hanya setelah membaca 1 dari store release yang relevan. Sequenced-before + synchronizes-with membentuk happens-before. Payload tidak diubah/diakhiri lifetime sampai consumer selesai sesuai precondition. **6 poin:** producer 2, consumer/reads-from 2, happens-before/lifetime 2.

c. Tidak. Atomic len tidak melindungi pointer data, capacity, lifetime maupun penulisan record. Gunakan mutex melindungi invariant bersama: lock saat check/grow/realloc/append dan access/snapshot; reader tidak menyimpan alias setelah unlock bila writer dapat realloc. Alternatif handoff ownership dengan lifetime protocol eksplisit. **6 poin:** invariant/atomic len insufficiency 2, desain 2, lifetime alias 2.

d. Dua objek dapat berbagi cache coherence line dan menyebabkan invalidation meski tidak ada data race. Bandingkan layout berdampingan dan terpisah menurut alignment/cache-line target yang diverifikasi, sama operasi, jumlah thread, affinity/CPU configuration, compiler/optimization/workload. Catat ukuran dan efek locality lain. Gunakan counter/event profil yang tersedia dan beberapa run, bukan menebak. **6 poin:** penjelasan 2, desain A/B 2, control/profil 2.

e. Run pertama median3, max100; kedua median3,max10. Pada sampel kecil ini median sama dan maksimum observasi turun. Tidak dapat mengklaim tail guarantee atau peningkatan universal, P99 tidak stabil pada n=5. Ulangi banyak observasi pada workload jelas, simpan raw samples dan state platform, ukur distribusi dan deadline misses, validasi kesamaan hasil/semantik. **6 poin:** statistik 2, batas 2, metodologi 2.

## Rekap dan jalur remediasi

Isi tabel setelah mengoreksi. Untuk setiap kelompok dengan skor kurang dari 6, kembali ke subbab terkait dan kerjakan dua contoh baru tanpa membaca kunci. Untuk setiap kasus kurang dari 18, ulangi seluruh kontrak dan trace, bukan hanya bagian yang salah.

| Kelompok | Maksimum | Skor |
|---|---:|---|
| A01 Program, main dan diagnostic | 10 | |
| A02 Tipe, representasi dan edisi bahasa | 10 | |
| A03 Ekspresi, kontrol dan checked arithmetic | 10 | |
| A04 Fungsi, array dan string | 10 | |
| A05 Pointer, lifetime dan alokasi | 10 | |
| A06 Aggregate, generik dan opaque API | 10 | |
| A07 Translation, link, build dan tes | 10 | |
| A08 ABI, optimasi dan profil | 10 | |
| A09 Algoritma dan struktur data | 10 | |
| A10 OS, process dan virtual memory | 10 | |
| A11 File, stream, crash dan IPC | 10 | |
| A12 Threads, atomic dan synchronization | 10 | |
| A13 Record integratif dan verifikasi | 10 | |
| Kasus A — Record codec dan transaksi append | 30 | |
| Kasus B — Algoritma C, bounds dan pengujian | 30 | |
| Kasus C — Framing file, error dan crash consistency | 30 | |
| Kasus D — Concurrency, cache dan profil ilmiah | 30 | |
| Total | 250 | |

Latihan lanjutan yang disarankan berdasarkan pola kesalahan:

- **Bab 1–4:** reproduksi ekspresi/flow kecil dan tulis kontrak fungsi, pertahankan tipe, pemeriksaan overflow, terminator, dan boundary.
- **Bab 5–7:** gambar graf ownership/lifetime lalu uji error alokasi secara terkendali. Pisahkan compile-time error, link-time error dan runtime failure.
- **Bab 8–9:** buktikan invariant, buat model acuan terpisah dan baru ukur biaya. Jangan menyimpulkan correctness hanya dari profil.
- **Bab 10–12:** tulis klasifikasi hasil system call dan status, lalu urutkan synchronization dan lifetime. Bedakan file buffer, crash persistence, atomicity, race, dan performance contention.
- **Bab 13:** encode/decode golden vector, tes invalid format, failure injection yang terkontrol pada langkah append, framing fragment, lalu validasi state lama saat error.

## Kredit dan batas evaluasi

Soal, angka, trace, kasus dan pembahasannya asli, dirancang dari cakupan kurikulum CSP01–13, bukan soal yang disalin dari buku. Rujukan pokok K23: [WG14 N3096 2023 working draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), bagian 5.1.2, 5.2.4.2.1, 6.2–6.9, 7.17, 7.20, 7.23, 7.24, 7.26, 7.28; untuk aturan pre-C23 yang digunakan dalam subset C17, [WG14 N1570 C11 committee draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) khususnya 6.3.1.8 dan 6.7.6.3. Dokumen tersebut adalah draft masing-masing edisi, tidak diklaim naskah final lengkap C17 atau C23.

K33 Jens Gustedt, Modern C edisi ketiga, [preview Ch3](https://livebook.manning.com/book/modern-c-third-edition/chapter-3/8), [Ch4](https://livebook.manning.com/book/modern-c-third-edition/chapter-4), [Ch6](https://livebook.manning.com/book/modern-c-third-edition/chapter-6) dan [Ch7](https://livebook.manning.com/book/modern-c-third-edition/chapter-7): pengantar yang dapat diakses, bukan pembacaan lengkap buku. Ruang lingkup OS/Linux diperiksa terhadap [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), [fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html), [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html) [waitpid(2)](https://man7.org/linux/man-pages/man2/waitpid.2.html), [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html) dan [pipe(7)](https://man7.org/linux/man-pages/man7/pipe.7.html), bagian Description/Return Value. Rujukan bab CSP10–12 sebelumnya untuk VM, pipe, rename, threads, atomics dan profiling tetap berlaku; tidak memperluas jaminan Linux menjadi jaminan portable ISO C atau semua storage.

Evaluasi adalah pengukuran pemahaman oleh pembelajar, bukan klaim bahwa kode yang belum ditulis telah lolos compiler, sanitizer, concurrency stress atau crash recovery. Program dan project aktual memerlukan verifikasi terpisah.
