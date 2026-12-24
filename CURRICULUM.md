# Kurikulum Matematika Math-Machine

## Tujuan fase aktif

Menguasai lima domain matematika secara berurutan sebelum kembali ke komputasi. Seluruh materi adalah satu naskah terintegrasi dengan batas domain yang jelas; setiap domain dapat dibaca melalui navigasi sendiri. Komputasi, C/C++, compiler, LLVM, graphics dan Vulkan **ditunda**.

| Urutan | Domain | Batas materi |
|---|---|---|
| 1 | [Basic Math](books/basic-math/README.md) | Bilangan, aritmetika, aljabar elementer, pembuktian, seluruh geometri sekolah, dan fondasi jembatan Lang. |
| 2 | [Precalculus](books/precalculus/README.md) | Fungsi, grafik, polinomial, eksponensial, logaritma, trigonometri, dan jembatan limit. |
| 3 | [Calculus I](books/calculus-1/README.md) | Limit formal, kontinuitas, diferensial, turunan, dan integral dasar. |
| 4 | [Linear Algebra](books/linear-algebra/README.md) | Vektor, sistem persamaan, matriks, ruang vektor, transformasi, eigen, dan ortogonalitas. |
| 5 | [Calculus II](books/calculus-2/README.md) | Teknik integral lanjutan, deret, Taylor, kurva parametrik/polar, dan pengantar kalkulus lanjut. |

[Referensi dan kredit](REFERENCES.md) · [Naskah monolitik](BOOK.md)

## Metode pedagogis wajib

- Ajarkan dari objek konkret, pertanyaan pemicu, intuisi, simbol, dan definisi. Periksa prasyarat sebelum menaikkan abstraksi.
- Beri setiap jargon baru kartu istilah: padanan Indonesia/Inggris, etimologi yang dapat diperiksa, makna teknis formal, contoh, noncontoh, kondisi dan pembatasan. Tidak mengarang riwayat kata.
- Epistemologi: bedakan definisi, aksioma, teorema, asumsi model, contoh, eksperimen, dan bukti. Nyatakan apa yang membenarkan klaim dan apa yang belum dibuktikan. Jangan membuktikan hukum umum hanya dari contoh.
- Derivasi langkah demi langkah, sebutkan aturan dan syarat tiap perubahan; tunjukkan kasus batas dan penyangkal. Penjelasan tidak boleh berakhir pada "sudah jelas" untuk langkah penting.
- Latihan berjenjang dengan pembahasan yang dipisahkan; pemeriksaan penguasaan tanpa kunci di bagian yang sama.
- Setiap pengambilan konsep atau metode diberi kredit di subbagian, lengkap dengan sumber dan halaman yang telah diperiksa; daftar referensi memperjelas status sudah dibaca dan baru direncanakan.
- Pengembangan kontinu dan orisinal, tidak menyalin terjemahan buku. Tidak mengejar halaman dengan repetisi.

## Prasyarat dan rute

Basic Math mengintegrasikan seluruh cakupan 17 bab dan interlude R1 Lang, 11 bab ajar serta lampiran R2 Ellis–Burzynski, dan 12 bab/55 seksi [High School Geometry](books/basic-math/geometry/README.md) R8 Lang–Murrow. [Audit cakupan dan urutan belajar](books/basic-math/README.md) memetakan ketiganya (lihat [audit 243 entri seksi dan unit (242 daftar isi + R1 I.5)](books/basic-math/COVERAGE.md)), termasuk fondasi jembatan R1 (trigonometri, geometri analitik, fungsi, pemetaan, kompleks, induksi, penjumlahan, dan determinan dasar). Pendalaman di domain berikutnya tidak menggugurkan materi fondasi. Setelah prasyarat ini, Precalculus mengorganisasi fungsi dan trigonometri yang dibutuhkan Kalkulus. Calculus I membangun limit, turunan dan integral dasar. Linear Algebra memperluas geometri menjadi sistem linear dan ruang vektor. Calculus II meneruskan integrasi dan deret.

Kelulusan per domain: mampu menjelaskan definisi sendiri, melakukan derivasi, menyelesaikan soal baru, memberikan kontra-contoh, dan membaca syarat teorema. Target 80% dengan remediasi konsep kritis. Tidak ada jadwal wajib lulus.

## Penulisan

**Status fase Basic Math:** seluruh 255 entri sumber memiliki bukti dan naskah, termasuk bab penutup [14.2 — Matriks, determinan dan Cramer](books/basic-math/ch14-02-matrices-determinants.md). Daftar lengkap naskah dan tautan semua bab berada pada [peta Basic Math](books/basic-math/README.md) dan [peta geometri](books/basic-math/geometry/README.md), buku utuh di [BOOK.md](BOOK.md).

Gerbang naskah Basic Math telah melewati pemeriksaan dan fase Precalculus dimulai. Baca [peta sumber Precalculus](books/precalculus/README.md) dan [PC 1.1 A](books/precalculus/ch01-01a-functions.md). R3, R4 dan R7 kini sudah diperiksa pada bagian yang relevan; catatan bacaan dan alokasi ke domain lain dibedakan dari naskah yang selesai. Lanjutkan menurut checkpoint peta, tanpa mengulang fondasi sebagai pengisi halaman.

[Rencana komputasi sebelumnya disimpan untuk fase berikutnya](roadmap/COMPUTING-DEFERRED.md). Arsip itu bukan urutan aktif.
