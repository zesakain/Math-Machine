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
