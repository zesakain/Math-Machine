# Panduan kerja Math-Machine

## Naskah

- Pengguna membaca satu naskah terintegrasi melalui `BOOK.md`; buku ditulis menurut `CURRICULUM.md`. Bagian sumber bernomor pada folder `books/` membantu menyunting dan menyusun naskah secara bertahap.
- Perbarui bagian sumber, monolit, indeks, dan referensi secara atomik. Jangan membuat tulisan yang lepas dari urutan prasyarat atau meninggalkan monolit usang. Jangan menyatakan bagian selesai sebelum isi, nomor, perhitungan, dan latihan diverifikasi.
- Pada posisi saat ini, urutan berikut adalah Bab 0.2, 0.3, 1.3, lalu Bab 2 dan seterusnya. Bab 1.1–1.2 telah ada namun ditempatkan setelah fondasi agar alur pembacaan berkesinambungan.
- Format judul dan penomoran konsisten; saat menyusun monolit, ubah tautan relatif bab ke lokasi yang tepat di root, serta pertahankan semua blok persamaan dan referensi.

## Rujukan dan pedagogi

- Setiap kali memakai suatu sumber, catat ID, judul, pengarang, edisi/tahun, bagian dan halaman yang telah dibaca atau tautan sumber primer. Beri kredit sedekat mungkin pada subbagian materi. Tambahkan ke `REFERENCES.md` dalam commit yang sama. Bedakan sumber yang diperiksa dengan bacaan direncanakan. Gunakan Lang dan Ellis–Burzynski secara mendalam pada fondasi aljabar/aritmetika; gunakan buku lain menurut peta kurikulum dan bukti yang diperiksa.
- Tiap istilah baru diberi etimologi yang dapat diverifikasi (atau tandai riwayat belum terverifikasi), definisi intuitif dan formal, contoh/noncontoh, batas penggunaan, serta kredit. Tiap klaim diberi status epistemologis: definisi, aturan dasar, teorema, asumsi, model, uji, atau estimasi.
- Tulis uraian dan soal orisinal, jangan menyalin atau menerjemahkan bab buku referensi, jangan memasukkan PDF atau informasi privat.
- Periksa matematis seluruh contoh, solusi dan kunci latihan secara independen. Evaluasi penguasaan dibuat tanpa kunci dalam bagian yang sama. Jangan membuat klaim sudah diuji tanpa hasil aktual.
- Commit bertipe `docs:` yang jelas; hindari force-push, penghapusan konten pengguna, atau perubahan repository yang tidak berkaitan dengan penulisan.
