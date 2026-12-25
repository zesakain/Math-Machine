# Kurikulum Math-Machine

## Tujuan fase aktif

Lima domain matematika selesai sesuai peta cakupannya. Fase baru membangun komputasi dari prinsip pertama, tetap dengan satu naskah terintegrasi dan batas domain yang jelas. Principles of Computation PCO-v1 selesai sesuai peta 129/129 unit. Pemilik mengizinkan semua delapan domain hingga Mesa pada 25 Desember 10:42 WIB. Representation of Information & Discrete Mathematics RDI-v1 129/129 unit dalam 14 bab berdasarkan peta cakupan terpilih; RDI strict CI/Pages sukses. TCA-v1 selesai 101/101 unit dalam 12 bab; TCA strict CI/Pages sukses; CSP-v1 119/119 unit dalam 13 bab; CSP compiler gate 164/164 dan strict CI/Pages sukses; CTE-v1 selesai naskah 104/104 unit dalam 12 bab; gate runtime/CI/Pages sukses; Programming Language Design PLD-v1 95/95 naskah dalam 12 bab; gerbang verifikasi/Pages sukses; C++ Basic to Wizard CPW-v1 130/130 naskah dalam 15 bab; gerbang runtime/CI/Pages sukses; Graphics Engineering & Vulkan GEV-v1 135/135 naskah dalam 15 bab, gate actual software Vulkan/CI/Pages sukses; Mesa / Vulkan Driver Engineering MDE-v1 memiliki 125/125 naskah dalam 14 bab. Seluruh 14 domain, 2.009/2.009 unit (942 matematika + 1.067 komputasi), terpetakan selesai naskah; final verification via CI/Pages.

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

Kelengkapan naskah tidak berarti pembaca sudah lulus, dan pemeriksaan otomatis tidak menjamin setiap interpretasi matematis sempurna. Remediasi dimulai dari hasil evaluasi tiap domain. Pemilik telah memutuskan fase berikutnya pada 25 Desember: Principles of Computation.

## Fase komputasi — urutan baru

| Urutan | Domain | Status |
|---|---|---|
| 6 | [Principles of Computation](books/principles-of-computation/README.md) | Selesai PCO-v1 129/129 unit dalam 12 bab; konsep komputasi, implementasi fisik, model formal dan batas |
| 7 | [Representation of Information & Discrete Mathematics](books/representation-and-discrete-math/README.md) | 129/129: encoding bilangan/simbol/data, logika dan struktur diskret lanjutan |
| 8 | [From Transistor to Computer Architecture](books/from-transistor-to-computer-architecture/README.md) | 101/101: CMOS, gate, rangkaian, memori, CPU, ISA dan abstraksi perangkat keras |
| 9 | [C Basic to Systems Programming](books/c-basic-to-systems-programming/README.md) | 119/119: object representation, pointer, algoritma, memory, OS/ABI, C17/POSIX fixtures |
| 10 | [Compiler Theory & Engineering](books/compiler-theory-and-engineering/README.md) | 104/104: parsing, semantik, IR/SSA, analisis, code generation, LLVM |
| 11 | [Programming Language Design](books/programming-language-design/README.md) | 95/95: semantik, tipe, VM, runtime, desain dan implementasi bahasa |
| 12 | [C++ Basic to Wizard](books/cpp-basic-to-wizard/README.md) | 130/130: language semantics, object lifetime, STL, templates, concurrency, ABI, engineering |
| 13 | [Graphics Engineering & Vulkan](books/graphics-engineering-and-vulkan/README.md) | 135/135: transforms, raster, transport, shaders, Vulkan resource/synchronization/WSI, software compute |
| 14 | [Mesa / Vulkan Driver Engineering](books/mesa-vulkan-driver-engineering/README.md) | 125/125: loader/ICD, Vulkan runtime, NIR, software/vendor backend, DRM/WSI, CTS and contribution |

Referensi akademik dan implementasi primer tercatat di register. Jangan mengklaim sumber penuh dibaca jika hanya judul, abstrak, atau sebagian halaman yang tersedia. Materi komputasi baru tidak masuk hitungan 942 unit matematika. [Rencana komputasi sebelum 25 Desember](roadmap/COMPUTING-DEFERRED.md) tersimpan sebagai arsip, bukan urutan aktif.
