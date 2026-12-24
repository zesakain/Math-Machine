# Kurikulum Matematika Math-Machine

## Tujuan fase aktif

Menguasai lima domain matematika secara berurutan sebelum kembali ke komputasi. Seluruh materi adalah satu naskah terintegrasi dengan batas domain yang jelas; setiap domain dapat dibaca melalui navigasi sendiri. Komputasi, C/C++, compiler, LLVM, graphics dan Vulkan **ditunda**.

| Urutan | Domain | Batas materi |
|---|---|---|
| 1 | [Basic Math](books/basic-math/README.md) | Bilangan, aritmetika, aljabar elementer, pembuktian, seluruh geometri sekolah, dan fondasi jembatan Lang. |
| 2 | [Precalculus](books/precalculus/README.md) | Fungsi, grafik, polinomial, eksponensial, logaritma, trigonometri, dan jembatan limit. |
| 3 | [Calculus I](books/calculus-1/README.md) | Limit formal, kontinuitas, diferensial, turunan, dan integral dasar. |
| 4 | [Linear Algebra](books/linear-algebra/README.md) | Vektor, sistem persamaan, matriks, ruang vektor, transformasi, eigen, dan ortogonalitas. |
| 5 | [Calculus II](books/calculus-2/README.md) | Teknik integral lanjutan, deret, Taylor, analisis real/kompleks, kalkulus multivariabel, permukaan dan sistem diferensial. |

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

## Penulisan — lima domain matematika

Seluruh naskah yang direncanakan telah memiliki bukti menurut lima peta cakupan versi tetap. Total gabungan **942/942 entri atau unit pedagogis** (masing-masing domain mempunyai satuan cakupan yang didefinisikan dalam petanya).

| Domain | Cakupan | Peta bukti |
|---|---:|---|
| Basic Math | 255/255 | [Cakupan dan sumber](books/basic-math/COVERAGE.md) |
| Precalculus PC-v1 | 148/148 | [Cakupan dan sumber](books/precalculus/COVERAGE.md) |
| Calculus I CI-v1 | 147/147 | [Cakupan dan sumber](books/calculus-1/COVERAGE.md) |
| Linear Algebra LA-v1 | 147/147 | [Cakupan dan sumber](books/linear-algebra/COVERAGE.md) |
| Calculus II CII-v1 | 245/245 | [Cakupan dan sumber](books/calculus-2/COVERAGE.md) |

Basic Math mencakup seluruh High School Geometry Lang–Murrow (55 seksi). Calculus II mencakup pendalaman analisis dan seluruh jembatan kalkulus Korman yang dipetakan, termasuk kalkulus multivariabel, geometri permukaan, fungsi kompleks dan sistem ODE. [Gerbang akhir Calculus II: 96 soal dan empat tantangan dengan solusi](books/calculus-2/ch24-01e-final-mastery.md) melengkapi evaluasi domain sebelumnya. [Buku utuh](BOOK.md) tetap disusun dari bagian canonical.

Kelengkapan naskah tidak berarti pembaca sudah lulus, dan pemeriksaan otomatis tidak menjamin setiap interpretasi matematis sempurna. Remediasi dimulai dari hasil evaluasi tiap domain. Komputasi tetap ditunda sampai pemilik memutuskan fase berikutnya.

[Rencana komputasi sebelumnya disimpan untuk fase berikutnya](roadmap/COMPUTING-DEFERRED.md). Arsip itu bukan urutan aktif.
