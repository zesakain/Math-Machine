# Audit kualitas Basic Math

Pemilik meminta perbaikan keterbacaan dan rumus, bukan penambahan cakupan. Baseline produksi sebelum audit: b22122e46072f859ba6cf31761849785faaf34ff, 249/255 locator. Progres materi baru dihentikan sampai audit dan validasi publikasi selesai.

## Temuan awal (24 Desember 2026)

- Pemeriksaan HTML publik 89/89 halaman pada baseline menemukan 22 halaman dengan perintah TeX mentah, dan 25 halaman dengan dolar literal di sebelah wrapper matematika; contoh nyata ch13.01 tabel modulus terpotong pada `(`, dan bentuk polar pada `r=`.
- 638 perintah LaTeX dengan backslash ganda yang bukan pemisah baris dalam dua bab aljabar; sembilan bentuk kontrol `\\lex`/`\\ley` salah pada E7.
- Tiga baris tabel nilai mutlak/modulus mempunyai pipe sebagai pemisah sel; pecahan dan perintah TeX mentah tersebar di beberapa bab.
- Penjelasan akhir mencampur fragmen Inggris dan Indonesia, langkah pembuktian terkumpul dalam paragraf panjang. Coverage locator tetap tidak berubah oleh penyuntingan kualitas.

## Perbaikan tahap pertama

- Bentuk display diseragamkan menjadi fenced math dengan pemisahan paragraf; inline dollar terproteksi, superskrip glyph dalam TeX dinormalisasi, sel tabel menggunakan perintah nilai mutlak. Scanner semua bab memastikan tidak ada perintah TeX mentah yang terdeteksi di luar delimiter canonical.
- Revisi bahasa aljabar pada 11 berkas dari audit cabang `qa/readability-algebra` commit e5766a446f82a3c79321641ded7e9c4971c8ca70; revisi menyeluruh Bab 13.1, dengan semua 141 latihan dan 25 evaluasi dipertahankan. Dua judul terkait ledger diterjemahkan dan referensi diperbarui.
- Tambah validasi source-to-HTML untuk tiap rumus, dan kompilasi TeX oleh MathJax 3.2.2 tanpa menyembunyikan perintah tak dikenal. Ini gerbang build, bukan klaim kualitas semantik otomatis.
- Audit bahasa bab lain dan pengujian publik setelah deploy masih berlangsung; jangan mulai Precalculus sebelum gerbang Basic Math dan peninjauan kualitas selesai.

## Perbaikan tahap kedua

- CI tahap pertama menghentikan deploy: pengubah fenced math keliru menghasilkan dolar tunggal. Diperbaiki dan pengujian selanjutnya dilakukan tanpa mem-bypass gerbang.
- Integrasi cabang geometry 63287029d4699075cd28187396b747f4bb14222b: 11 bab, koreksi tiga kekeliruan matematika/notasi dan pembuktian, perbaikan bahasa dan langkah terstruktur. Revisi utama Bab 10.1, 10.2 A/B, 9.1, serta 8.3 A. Peninjauan tiap jawaban numerik secara menyeluruh masih diperlukan.
- Bab 14.1: penjelasan induksi, sigma, perhitungan jumlah, fungsi dan model pantulan diurai langkah demi langkah, tidak menambah locator baru.

## Pemeriksaan ritme membaca

Pemeriksaan seluruh 89 bab mengidentifikasi paragraf panjang. Sebanyak 571 pemisah paragraf ditambahkan di 81 berkas pada batas kalimat yang tidak berada di dalam rumus, kode, tautan, heading, tabel atau daftar. Perubahan tahap ini hanya whitespace dan diverifikasi ekuivalen jika whitespace diabaikan; bukan klaim bahwa semua gaya bahasa telah ditulis ulang. Lebar paragraf dan ruang sebelum/sesudah display math diperbaiki untuk layar desktop dan ponsel.

- Strict source/HTML comparison identified another real defect: link rebasing parsed `[(2a+1)(b-3)](c+6)` in TeX as a link; now excludes math and code from rebasing. Monolithic canonical and HTML formula multiset checks added, as well as standalone link-rewrite regression.

## Verifikasi deployment tahap ketiga

Commit fcd0da4901c86b0fc04203071f40b0872647131c, workflow 51631685426, build dan deploy PASS. Sumber, BOOK dan HTML bab cocok pada 46.198 rumus; 32.363 masukan TeX unik dikompilasi MathJax 3.2.2 tanpa galat. Pemeriksaan independen seluruh 89 halaman publik setelah deploy: HTTP 200 89/89, 46.198 wrapper, nol perintah TeX mentah dan nol dolar literal bersebelahan dengan wrapper. Baseline sebelumnya memiliki 126 node TeX mentah pada 22 halaman, dan 188 kemunculan dolar literal pada 25 halaman. Jumlah galat MathJax baseline lama belum diukur.

## Perbaikan bahasa lanjutan

- Integrasi cabang bridge11 81b5d47bd47cebf77dd6dcc39197f8213b4b4e38: 3 bab radian, trig dan geometri analitik. 1.444 baris latihan/pembahasan dipertahankan; audit numerik independen terpilih: 186 cek trig dan 568 cek lain tanpa kegagalan; bukan klaim semua jawaban diverifikasi ulang.
- Integrasi cabang bridge12 f0a7b9a360d5c44b9f9c9c222e56b001a93aaf2e: 3 bab fungsi/polinomial, eksponensial/logaritma, pemetaan/permutasi; 1.290 baris latihan/pembahasan dipertahankan, gaya bahasa Indonesia, rumus dan hasil desimal yang pernah terpengaruh floating point dibenahi. 21 judul bilingual/Inggris dialihbahasakan dan referensi heading pada ledger diperbarui.
- Integrasi cabang geometry2 bf9a66cdc4a52ffa3c79884354d9c0fa6fd8ea14: 4 bab (tali busur/poligon, kongruensi, vektor/proyeksi, garis/bidang), 149 paragraf teori ditulis ulang; 1.260 entri bernomor dan 499 rumus latihan dipertahankan, koreksi arah chord/proyeksi dan istilah sudut.
- Tidak ada locator baru ditambahkan. Evaluasi menyeluruh atas pedagogi setiap soal masih berlanjut; automasi tidak menilai kualitas penjelasan.

## Verifikasi tahap keempat dan penyuntingan akhir

Commit abac950e02a1c5f839f9cc393dd2e81af7583ec6, workflow 51632437309, build/deploy PASS. Sumber, monolit dan HTML cocok pada 53.581 rumus, 36.484 input TeX unik dikompilasi tanpa galat. Audit ulang 89/89 halaman publik HTTP 200: 53.581 wrapper, nol perintah mentah, nol dolar literal berdampingan. Judul bahasa Indonesia baru pada 11.2 dan 12.2 dikonfirmasi pada HTML publik.

Heuristik peninjauan naskah (bukan pengukuran kemampuan belajar): setelah tahap kedua, 346 baris prosa >500 karakter dan 150 baris dengan ≥5 token Inggris pada daftar heuristik; pasca revisi tahap keempat, masing-masing tinggal 22 dan 17, kebanyakan catatan audit/referensi atau pengulangan istilah domain/bilangan bulat. Tahap akhir mengurai fragmen pembahasan lama di 1.2, model radikal, definisi segiempat, aplikasi geometri, daftar istilah bab 14.1, serta target pembelajaran; semua ID sumber tetap.

## Penutup Basic Math

Tahap kelima: commit 01399dabb74eeaf0f5e4cd88ba7bbca30623ed1c, workflow 51632920942, build/deploy PASS. 53.608 rumus, 36.507 TeX unik dikompilasi tanpa galat.

Bab 14.2 ditambahkan setelah perbaikan kualitas: 126 latihan, 25 evaluasi, 151 jawaban, 89 cek pembentukan soal dan 296 pemeriksaan independen dari teks soal/jawaban, tiga diagram, bukti sumber R1 §§17.1–17.6. Pengantar strategi belajar dan geometri (R1 Foreword/pengantar Bagian II/III, R2 Preface, R8 Introduction) dilengkapi. Seluruh 255 entri direview secara struktural dan halaman mulai berada dalam rentang yang dicatat; heading bukti cocok, tidak ada duplikasi/kekosongan. CI kini mengharuskan `--require-complete`.

Ditemukan masalah navigasi nyata pada HTML beranda lama: tautan menuju halaman situs telah diubah menjadi URL repo yang tidak ada (web/basic-math/index.md, web/curriculum.md, dst). Tautan beranda yang sudah berformat relatif situs dipertahankan, dengan regresi tautan seluruh lima domain, geometri, cakupan, kurikulum, referensi dan monolit.

Catatan historis status yang sangat panjang dipindahkan tanpa menghapus teks ke `books/basic-math/AUDIT-HISTORY.md`. Ringkasan situs, peta dan halaman cakupan kini menunjukkan status terkini secara singkat; ledger per locator tetap menjadi bukti utama. Pemeriksaan build dan publikasi berikutnya diperlukan sebelum menyebut baseline final tervalidasi.

## Verifikasi akhir naskah dan situs

Commit 9fbfd710532c2bbca414984a45748f0fe9bacbab, workflow 51633810167: build/deploy PASS; perintah aktual `python tools/check_coverage.py --require-complete` mencatat 255/255 dan tidak gagal. Seluruh lima domain dan 90 bab terbukti dapat dibangun. 54.168 formula cocok pada sumber, chapter HTML dan monolit; 36.995 input TeX unik dikompilasi MathJax tanpa galat. Pemeriksaan live 90/90 HTTP 200, tepat 54.168 wrapper, nol TeX mentah dan nol dolar literal; monolit juga 54.168 wrapper tanpa cacat tersebut. Beranda publik memiliki tautan relatif yang benar ke seluruh domain, geometri, ledger, kurikulum, referensi dan monolit. Halaman cakupan menampilkan status 255.

Verifikasi runtime nyata di Chrome publik Bab 14.2: 557 wrapper matematika, 557 container MathJax telah dirender, nol galat dan nol belum dirender. Namun tampilan Markdown mereset nomor daftar latihan tambahan 111–126 menjadi 1–16. Ekstensi sane_lists diaktifkan agar mulai daftar sesuai nomor naskah, dengan regresi dua daftar pertanyaan/pembahasan yang wajib mulai 111. Isi naskah dan locator tidak berubah.

Penulisan Precalculus ditahan hingga pemilik meninjau hasil Basic Math. Ini merupakan kelengkapan bukti cakupan penulisan, bukan sertifikasi bahwa penguasaan pembaca atau setiap interpretasi matematis sempurna.

## Penutup lima domain

Gerbang Basic Math sebelumnya dibuka setelah audit kualitas dan pemilik menginstruksikan penerusan lima domain. Penyebut tetap: Basic Math 255, PC-v1 148, CI-v1 147, LA-v1 147, CII-v1 245. CII01–21 lulus build dan Pages pada f3f9b951debdd98511aa32fd5b1b118a6543f9b1 (workflow 51670070916; 281 halaman bab, 148.393 formula, 87.451 input MathJax unik, nol galat). Instalmen final menambahkan CII22–24, semua bukti ledger, evaluasi 96+4 soal, audit hipotesis. Independent source QA memeriksa R5b Hamiltonian pp237–240,243 dan R3 Appendix pp296–325, termasuk koreksi konveksitas cork, batas bukti minimum/Prince Rupert, pairing dan spektrum. Gerbang final mewajibkan lima ledger lengkap, monolit identik sumber, MkDocs strict, status dan link beranda, wrapper HTML dan MathJax aktual. Hasil eksekusi melekat pada workflow commit final. Klaim selesai dibatasi pada bukti naskah, bukan penguasaan pembaca. Komputasi tetap ditunda.
