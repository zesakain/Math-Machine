# Panduan kerja Math-Machine

## Scope saat ini

- Hanya matematika dalam lima direktori kanonik: `books/basic-math/`, `books/precalculus/`, `books/calculus-1/`, `books/linear-algebra/`, dan `books/calculus-2/`.
- Basic Math mewajibkan seluruh cakupan tiga buku: R1 Lang (17 bab dan interlude), R2 Ellis–Burzynski (11 bab ajar, lampiran dan glosarium), R8 Lang–Murrow (12 bab, 55 seksi, dan pendahuluan). Ikuti audit cakupan pada `books/basic-math/README.md` dan peta seksi per seksi pada `books/basic-math/geometry/README.md`. Materi geometri, vektor konkret, isometri, serta fondasi jembatan R1 bab 11–17 tetap di Basic Math; pendalaman domain lain menyusul. Pertahankan subnavigasi geometri di dalam Basic Math, bukan sebagai domain keenam.
- Komputasi, C/C++, compiler, LLVM, graphics, Vulkan dan capstone ditunda sampai pemilik meminta fase tersebut. Rencana sebelumnya diarsipkan di `roadmap/COMPUTING-DEFERRED.md`.
- Bab 0.1–0.3 dan Bab 1.1–1.4 tersedia (Bab 1.3 A–B; Bab 1.4 mengaudit seluruh Interlude §§1–5 termasuk §5 pada tubuh cetak, dan R2 §2.2). Urutan umum berikutnya: 2.1 (R1 3 §1–2, R2 §2.3–2.4 dan §3.2–3.6, baca seluruh seksi termasuk latihan dan kasus batas; pecah menjadi installment bila perlu), lalu sisa unit B, semua subunit geometri (lanjut dari 5.2) lalu unit D (11–14) sebelum Precalculus. Bab geometri 5.1 telah tersedia. Setiap seksi pada peta wajib mendapat pembahasan, latihan, bukti atau dasar pengetahuan dan evaluasi; pecah menjadi installment jika perlu. Jangan memperlakukan placeholder sebagai materi selesai.

- Kontrak cakupan 1:1: `books/basic-math/COVERAGE.md` dan `books/basic-math/geometry/README.md` berjumlah 242 entri dari daftar isi ditambah satu seksi R1 I.5 pada tubuh buku = 243 entri kurikulum, serta 12 komponen tambahan R2 (255 total). Periksa perbedaan daftar isi dan tubuh buku saat membaca sumber, jangan hanya mengandalkan TOC. Jalankan `python tools/check_coverage.py` untuk memeriksa nomor seksi dan locator halaman. Untuk tiap seksi sumber baca seluruh teks terkait, periksa seluruh subkonsep, metode, bukti, contoh dan jenis keterampilan. Setelah benar-benar lengkap, catat pada `books/basic-math/coverage-evidence.json`: objek keyed ID sumber (contoh R1 1.1), `source_pages` (rentang aktual dibaca), `manuscript` (daftar objek `path` repo dan `heading` persis pada naskah canonical), `audit` (ringkasan pemeriksaan konsep/derivasi/bukti/latihan). Jangan mencatat bukti bila baru menulis sebagian seksi. Sebelum Precalculus jalankan `python tools/check_coverage.py --require-complete` dan audit isi semua bukti, selain gerbang penguasaan. Pemeriksaan otomatis memeriksa struktur, bukan kualitas semantik.

## Naskah dan situs

- Satu buku monolitik `BOOK.md` dibuat dari bagian sumber canonical di `books/`. Jangan edit BOOK secara terpisah; gunakan `python tools/prepare_site.py --write-book` atau susun keluaran yang identik, lalu verifikasi `--check-book`. Jika menambah bagian, gunakan judul H1 dan nomor file yang terurut, update indeks domain dan register sumber.
- Jalankan `python tools/prepare_site.py --check-book` dan `python -m mkdocs build --strict -f mkdocs.generated.yml`. Jangan commit hasil build, cache atau docs generated. GitHub Pages dibangun oleh Actions. Pertahankan lima bagian navigasi. Ketika menulis unit D bernomor 11–14, generator wajib menempatkan unit tersebut setelah subbagian geometri pada BOOK dan navigasi Basic Math, bukan mendahului Bab 5.
- Perbarui naskah, monolit, indeks, dan atribusi secara atomik; verifikasi isi hasil commit dan status deployment. Direktori `books/01-precalculus/` berisi tautan kompatibilitas lama saja.

## Pedagogi, sumber dan kualitas

- Setiap istilah teknis baru dijelaskan eksplisit: padanan, etimologi terverifikasi, definisi intuitif/formal, contoh/noncontoh dan syarat. Setiap klaim diberi dasar epistemologis yang tepat; pisahkan contoh/bukti/definisi/asumsi/model/pengukuran.
- Kredit sumber nyata di subbagian yang menggunakannya dengan edisi dan halaman yang telah diperiksa, kemudian perbarui `REFERENCES.md`. Jangan mengklaim membaca full text jika hanya daftar isi. Jangan memalsukan halaman atau etimologi.
- Seluruh bahan ajar, latihan dan ilustrasi ditulis orisinal dengan penalaran langkah demi langkah. Jangan menyalin PDF, isi buku berhak cipta, data privat atau kredensial. Periksa kekonsistenan definisi dan hitung semua kunci latihan secara independen.
- Commit scoped `docs:`, no force-push, jangan menghapus perubahan pengguna. Hasil verifikasi harus jujur.
