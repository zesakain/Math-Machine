# Panduan kerja Math-Machine

## Scope saat ini

- Hanya matematika dalam lima direktori kanonik: `books/basic-math/`, `books/precalculus/`, `books/calculus-1/`, `books/linear-algebra/`, dan `books/calculus-2/`.
- Basic Math mewajibkan seluruh cakupan tiga buku: R1 Lang (17 bab dan interlude), R2 Ellis–Burzynski (11 bab ajar, lampiran dan glosarium), R8 Lang–Murrow (12 bab, 55 seksi, dan pendahuluan). Ikuti audit cakupan pada `books/basic-math/README.md` dan peta seksi per seksi pada `books/basic-math/geometry/README.md`. Materi geometri, vektor konkret, isometri, serta fondasi jembatan R1 bab 11–17 tetap di Basic Math; pendalaman domain lain menyusul. Pertahankan subnavigasi geometri di dalam Basic Math, bukan sebagai domain keenam.
- Komputasi, C/C++, compiler, LLVM, graphics, Vulkan dan capstone ditunda sampai pemilik meminta fase tersebut. Rencana sebelumnya diarsipkan di `roadmap/COMPUTING-DEFERRED.md`.
- Status terkini: Basic Math Bab 0.1–14.2 memiliki 255/255 entri bukti (69 R1, 119 R2, 12 komponen tambahan R2, 55 R8). Bab 14.2 menutup R1 §§17.1–17.6. Riwayat lengkap catatan audit incremental dipertahankan dalam `books/basic-math/AUDIT-HISTORY.md`; bukti per entri dalam `books/basic-math/coverage-evidence.json`. Jangan kembali ke checkpoint sejarah. Gerbang naskah Basic Math telah diverifikasi pada main 69003ac: 255/255 bukti, 90 bab, build/deploy dan pemeriksaan MathJax lulus. Arahan pemilik yang berlaku adalah meneruskan lima domain; penulisan Precalculus kini aktif. Kelengkapan naskah tidak menyatakan penguasaan pembaca. Gunakan `books/precalculus/README.md` sebagai peta sumber dan checkpoint; jangan mengklaim persentase sampai penyebut lingkup domain dibekukan berdasarkan bacaan aktual. Pertahankan gerbang Basic Math pada setiap build.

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

## Keterbacaan dan pengujian rumus

- Bahasa pengantar Indonesia utuh dan natural. Padanan Inggris hanya ketika diperkenalkan atau membantu pencarian; hindari fragmen campuran, singkatan telegrafik, dan istilah tanpa definisi.
- Satu gagasan utama per paragraf (idealnya 2–4 kalimat). Pisahkan definisi, alasan, langkah hitung, contoh dan noncontoh. Gunakan rumus display untuk derivasi; jangan menumpuk banyak kesetaraan dalam satu paragraf.
- Sumber matematika: inline `$...$`, display fenced `math` dengan baris kosong sebelum/sesudah. Gunakan `\lvert`/`\rvert` atau `\vert` dalam sel tabel, bukan pipe literal. Jangan menggandakan backslash perintah TeX; `\\` hanya untuk baris lingkungan matematika. Pisahkan nama perintah dari variabel dengan spasi/braces. Gunakan superskrip TeX `^{...}`, bukan glyph superskrip di dalam rumus.
- Setelah MkDocs, `tools/check_math_markup.py` mencocokkan formula sumber dengan wrapper HTML dan mendeteksi perintah TeX mentah. `tools/check_mathjax.cjs` mengompilasi formula aktual dengan versi MathJax situs. Semua harus lulus sebelum pelaporan. Audit otomatis bukan pengganti pembacaan halaman dan verifikasi matematis/pedagogis.
