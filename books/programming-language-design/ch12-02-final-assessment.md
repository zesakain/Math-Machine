# Bab 12.2 A — Evaluasi akhir Programming Language Design

## PLD12.06 — Evaluasi lintas domain dan gerbang penguasaan

Kerjakan tanpa solusi. Enam puluh soal masing-masing bernilai 3 poin. Empat studi kasus masing-masing 15 poin. Total 240; target 192/240 dan minimal 10/15 pada setiap kasus. Bila belum lulus, kembali ke unit sumber yang belum dipahami.

### Soal

1. Apa perbedaan bahasa dan implementasi?
2. DSL valid untuk material tanpa I/O. Apakah larangan I/O membuat DSL gagal?
3. Mengapa bool host tidak selalu integer bahasa objek?
4. Berikan perbedaan sintaks statis dan dinamis.
5. Dalam observasi return+output, apakah dua program return 1 tetapi output berbeda setara?
6. Tentukan hasil evaluasi kiri ke kanan x+(3) jika x tak terikat.
7. Apa bedanya short-circuit dan evaluasi eager?
8. Bolehkah 0 selalu dianggap false?
9. Tentukan observasi ekspresi yang menghasilkan 9 lalu membuang nilainya.
10. Kenapa uji urutan harus memakai efek atau error berbeda?
11. Dalam lexical scope, fungsi ditulis dengan x=4, dipanggil dari scope x=8. Nilai x mana?
12. Apa beda shadowing dan assignment?
13. Apa arti variabel bebas?
14. Dua closure menangkap cell sama; A menaikkan dari 0 ke 1. Apa yang B baca?
15. Kenapa resolver boleh menelusuri semua cabang?
16. Bila dua nama menunjuk lokasi sama, apa akibat mutasi via satu nama?
17. Apa yang dibedakan environment dan store?
18. Apakah exception dan continuation identik?
19. Jelaskan invariant efek untuk fungsi murni.
20. Apakah sebuah efek bisa sah tetapi tidak deterministik?
21. Apa peran konteks tipe?
22. Jika fungsi menerima Int dan menghasilkan Bool, argumen string sah?
23. Apa perbedaan type checker dan interpreter?
24. Apa makna preservation?
25. Apakah progress menjamin terminasi?
26. Mengapa unifikasi menolak alpha = alpha → Int pada tipe hingga?
27. Apa perbedaan polimorfisme parametris dan subtyping?
28. Mengapa generalisasi let mutable perlu pembatasan?
29. Apa akibat apabila input fungsi subtype justru lebih sempit?
30. Jelaskan subsumption vs coercion.
31. Apa beda class dan instance?
32. Mengapa dispatch dinamis belum tentu sama dengan lookup field statis?
33. Apa tujuan enkapsulasi?
34. Mengapa inheritance struktur tidak otomatis menjamin substitusi perilaku?
35. Komposisi atau inheritance untuk menggabungkan dua perilaku tanpa hubungan is-a?
36. Stack awal [4,6], ADD mengubahnya menjadi apa?
37. Apa tugas program counter?
38. Mengapa jump ke tengah operand encoding salah?
39. Apa yang harus dipulihkan saat fungsi kembali?
40. Apa yang membedakan upvalue terbuka dan tertutup?
41. Graf A→B, C→C, root A. Mana reachable?
42. Mengapa reference counting saja gagal pada C→C?
43. Apa tugas write barrier?
44. Mengapa temporary value perlu root saat alokasi yang memicu GC?
45. Apa yang membatasi klaim GC model reachability?
46. Diagnostic nama tak terikat sebaiknya melaporkan apa?
47. Mengapa module import order harus ditentukan?
48. Apa beda recovery parser dan menganggap program valid?
49. Bagaimana mendeteksi perbedaan REPL dan batch yang tidak diinginkan?
50. Apa yang harus ditetapkan saat grammar desugar mengubah urutan efek?
51. Apakah menambah akses file ke DSL selalu kompatibel?
52. Mengapa execution fuel bukan pengukur waktu universal?
53. Teras Mini let x=6 in let x=8 in x+2 menghasilkan?
54. Teras Mini ifzero(0,4,unknown) menghasilkan?
55. Apa invariant hasil ekspresi VM?
56. Jika dua backend salah dengan cara sama, apakah differential testing cukup?
57. Sebutkan batas Teras Mini yang bukan sekadar bug kode.
58. Perubahan dari integer condition ke boolean ketat, apakah kompatibel?
59. Apa alasan tidak boleh mengklaim produksi aman hanya karena fixture pass?
60. Bagaimana menambah opcode baru tanpa merusak dua backend?

### Studi kasus

**Kasus 1 — Model binding.** Rancang lingkungan singleton x=1 dan dua closure yang berbagi cell. Uji shadowing, assignment, dan closure yang selamat setelah scope keluar.

**Kasus 2 — Model tipe.** Buat judgment untuk add integer dan fungsi identitas; uji aplikasi bool dan int; pisahkan monomorfik/polimorfik.

**Kasus 3 — VM dan GC.** Rancang instruksi PUSH, ADD, JNZ, HALT dan graf root. Sertakan underflow, jump invalid, siklus garbage.

**Kasus 4 — Perubahan bahasa.** Tambahkan operator perkalian pada Teras Mini. Tentukan spesifikasi, dua backend, tes dan batas jaminan.

### Jawaban soal

1. Bahasa adalah kontrak bentuk dan arti; implementasi mewujudkannya.
2. Tidak jika perannya memang konfigurasi; pembatasan memenuhi kontrak domain.
3. Tipe host dan tipe objek berbeda; aturan bahasa objek menentukan legalitas.
4. Sintaks bentuk, semantik statis legalitas tanpa eksekusi, dinamis hasil dan efek.
5. Tidak.
6. Error unbound sebelum evaluasi kanan.
7. Short-circuit melewati operand kedua bila hasil ditentukan oleh pertama; eager tidak.
8. Hanya bila definisi truthiness bahasa menyatakan demikian.
9. Efek samping, jika ada; hasil ekspresi tidak digunakan oleh konteks.
10. Nilai murni dapat sama meski urutan berubah.
11. Binding dari lingkungan definisi, yaitu 4 jika binding tidak dimutasi.
12. Shadowing membuat binding lain, assignment mengubah nilai binding yang ada.
13. Occurrence yang tidak terikat di dalam ekspresi; bisa terikat lingkungan luar.
14. 1 jika bahasa menangkap cell yang sama.
15. Ia memeriksa struktur statis, bukan melaksanakan efek cabang.
16. Pembacaan melalui nama lain melihat nilai baru.
17. Environment memetakan nama ke lokasi atau nilai; store memetakan lokasi ke nilai yang mutable.
18. Tidak. Exception mengalihkan kendali menurut penanganan error; continuation merepresentasikan kelanjutan komputasi.
19. Output bergantung input; tidak memodifikasi state teramati atau I/O.
20. Ya, misalnya pembacaan waktu, bila kontrak mengizinkan.
21. Menetapkan asumsi tipe nama dalam judgment.
22. Tidak tanpa konversi atau aturan lain yang dinyatakan.
23. Checker menentukan legalitas tipe; interpreter menghitung perilaku runtime.
24. Dalam model yang diteoremakan, satu langkah evaluasi mempertahankan tipe.
25. Tidak; langkah berikutnya dapat selalu tersedia tanpa selesai.
26. Occurs check mencegah tipe yang mengandung dirinya sendiri secara tak hingga.
27. Parametris mengabstraksi tipe melalui parameter; subtyping mengizinkan nilai subtype di konteks supertype.
28. Akses dengan instansiasi tipe berbeda dapat membaca/menulis cell sama secara tak aman.
29. Substitusi pada konteks yang mengirim seluruh input supertype dapat gagal.
30. Subsumption menilai tipe lebih umum tanpa harus mengubah nilai; coercion mengubah/memetakan representasi atau nilai.
31. Class menetapkan struktur/perilaku; instance adalah objek yang memiliki state/identitas.
32. Metode dipilih berdasarkan receiver runtime dan aturan bahasa.
33. Menjaga invariant lewat interface akses yang terkendali.
34. Subclass bisa melanggar kontrak pre/postcondition atau observasi superclass.
35. Komposisi biasanya lebih cocok; jelaskan kontrak tiap komponen.
36. [10], stack effect -1.
37. Menunjuk instruksi selanjutnya menurut increment/jump.
38. Tidak menuju batas instruksi legal; perlu validasi target.
39. Frame caller, return address, stack sesuai calling convention, kecuali hasil yang dikembalikan.
40. Yang terbuka mengacu slot frame aktif; yang tertutup menyimpan cell/representasi yang bertahan setelah frame keluar.
41. A,B. C tidak reachable.
42. Siklus memiliki hitungan reference nonnol walau unreachable.
43. Menjaga invariant kolektor ketika graf mutasi, misalnya merekam old→young edge.
44. Nilai mungkin belum terhubung dalam graf root tetap; kolektor dapat membebaskannya prematur.
45. Model tidak membuktikan thread safety, latency, resource release, atau implementasi moving collector lengkap.
46. Nama, span sumber, jenis kesalahan dan konteks yang relevan.
47. Inisialisasi dapat mengubah state; siklus dan urutan menentukan observasi.
48. Recovery mencoba melanjutkan pengumpulan diagnostic; program masih invalid.
49. Jalankan kontrak yang sama pada input ekuivalen dan bandingkan state/output yang seharusnya identik.
50. Semantik konstruksi permukaan, urutan efek dan kesetaraan dengan bentuk inti.
51. Tidak; dapat mengubah keamanan/kapabilitas dan sumber daya.
52. Biaya instruksi bervariasi dan representasi/resource berbeda.
53. 10.
54. 4.
55. Stack bertambah satu, jumlah scope tetap, nilai sesuai spesifikasi.
56. Tidak; perlukan oracle tangan atau independen.
57. Tak ada parser, GC, fungsi, tipe lengkap, sandbox; ruang lingkup sengaja kecil.
58. Tidak bagi program lama yang menggunakan integer; perlu versi/migrasi.
59. Fixture menguji scope input terbatas dan tidak mencakup keamanan/platform/resource lengkap.
60. Tulis semantik, stack effect, aturan error, implementasi masing-masing dan tes positif-negatif lama/baru.

### Rubrik studi kasus

**Kasus 1.** Satu cell awal; shadowing mencipta cell berbeda; assignment luar mengubah cell yang ditangkap; keduanya mengamati nilai baru; scope berakhir tidak menghapus cell reachable. Beri 5 poin kontrak, 5 poin penalaran, 5 poin tes dan batas model.

**Kasus 2.** Untuk add: kedua operand Int, hasil Int; identitas memiliki tipe α→α, generalisasi sah dalam konteks murni; instansiasi Bool dan Int terpisah. Beri 5 poin kontrak, 5 poin penalaran, 5 poin tes dan batas model.

**Kasus 3.** PUSH +1, ADD -1 dan mensyaratkan 2; JNZ -1; HALT tepat satu hasil; root traversal menahan reachable; siklus tak reachable dapat diambil tracing. Beri 5 poin kontrak, 5 poin penalaran, 5 poin tes dan batas model.

**Kasus 4.** Integer×integer eksak; oracle tangan dan kedua backend; stack effect -1; bool error, cabang nonaktif tidak dievaluasi; tidak mengklaim parser, resource, keamanan atau performa production. Beri 5 poin kontrak, 5 poin penalaran, 5 poin tes dan batas model.

**Kriteria penguasaan.** Jangan hanya menghafal istilah. Jelaskan mengapa perubahan spesifikasi menghasilkan perubahan implementasi, tunjukkan observasi konkret, dan gunakan uji negatif. K44–K47 merupakan rujukan section-scope yang diaudit, bukan klaim pembacaan setiap halaman buku Pierce dan Harper. Soal serta jawaban merupakan karya orisinal.
