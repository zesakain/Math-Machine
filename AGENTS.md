# Panduan kerja Math-Machine

## Scope saat ini

- Hanya matematika dalam lima direktori kanonik: `books/basic-math/`, `books/precalculus/`, `books/calculus-1/`, `books/linear-algebra/`, dan `books/calculus-2/`.
- Basic Math mewajibkan fondasi aritmetika, elementary algebra, dan High School Geometry pada subfolder `books/basic-math/geometry/` berdasarkan R1 Lang, R2 Ellis–Burzynski, serta R8 Lang–Murrow (PDF edisi kedua sudah tersedia). Pertahankan subnavigasi geometri di dalam Basic Math, bukan sebagai domain keenam.
- Komputasi, C/C++, compiler, LLVM, graphics, Vulkan dan capstone ditunda sampai pemilik meminta fase tersebut. Rencana sebelumnya diarsipkan di `roadmap/COMPUTING-DEFERRED.md`.
- Urutan umum berikutnya: 0.2, 0.3, 1.3, lalu sisa Basic Math sebelum Precalculus. Bab geometri 5.1 telah tersedia; lanjutan geometri mengikuti subindeks 5.2–10.2. Jangan memperlakukan placeholder sebagai materi selesai.

## Naskah dan situs

- Satu buku monolitik `BOOK.md` dibuat dari bagian sumber canonical di `books/`. Jangan edit BOOK secara terpisah; gunakan `python tools/prepare_site.py --write-book` atau susun keluaran yang identik, lalu verifikasi `--check-book`. Jika menambah bagian, gunakan judul H1 dan nomor file yang terurut, update indeks domain dan register sumber.
- Jalankan `python tools/prepare_site.py --check-book` dan `python -m mkdocs build --strict -f mkdocs.generated.yml`. Jangan commit hasil build, cache atau docs generated. GitHub Pages dibangun oleh Actions. Pertahankan lima bagian navigasi.
- Perbarui naskah, monolit, indeks, dan atribusi secara atomik; verifikasi isi hasil commit dan status deployment. Direktori `books/01-precalculus/` berisi tautan kompatibilitas lama saja.

## Pedagogi, sumber dan kualitas

- Setiap istilah teknis baru dijelaskan eksplisit: padanan, etimologi terverifikasi, definisi intuitif/formal, contoh/noncontoh dan syarat. Setiap klaim diberi dasar epistemologis yang tepat; pisahkan contoh/bukti/definisi/asumsi/model/pengukuran.
- Kredit sumber nyata di subbagian yang menggunakannya dengan edisi dan halaman yang telah diperiksa, kemudian perbarui `REFERENCES.md`. Jangan mengklaim membaca full text jika hanya daftar isi. Jangan memalsukan halaman atau etimologi.
- Seluruh bahan ajar, latihan dan ilustrasi ditulis orisinal dengan penalaran langkah demi langkah. Jangan menyalin PDF, isi buku berhak cipta, data privat atau kredensial. Periksa kekonsistenan definisi dan hitung semua kunci latihan secara independen.
- Commit scoped `docs:`, no force-push, jangan menghapus perubahan pengguna. Hasil verifikasi harus jujur.
