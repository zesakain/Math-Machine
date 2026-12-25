# Principles of Computation

**Domain komputasi pertama**, setelah lima domain matematika yang selesai. Pertanyaan pusatnya: apa itu komputasi, kapan suatu medium mengimplementasikannya, apa batas kemampuan model komputasi, dan mengapa komputer digital bisa direalisasikan secara fisik?

Tidak ada prasyarat bahasa C. Gunakan konsep fungsi, relasi, bilangan, induksi, logika pembuktian dan analisis galat dari lima domain matematika. Pembaca boleh kembali ke domain tersebut jika diperlukan.

## Naskah yang sudah tersedia

- [Bab 1.1 — Apa yang dimaksud dengan komputasi?](ch01-01-computation.md): empat unit, 24 latihan dan 10 evaluasi penguasaan dengan pembahasan.
- [Bab 2.1 — Abstraksi, representasi, informasi dan mesin penghitung](ch02-01-representation.md): enam unit, 36 latihan dan 12 evaluasi dengan pembahasan, termasuk jembatan Difference Engine dan bukti beda hingga.
- [Bab 3.1 — Logika, relasi, graf, invarian dan terminasi](ch03-01-logic-invariants.md): enam unit, 36 latihan dan 12 evaluasi.
- [Bab 4.1 A — Automata berhingga](ch04-01a-finite-automata.md): lima unit, 50 latihan dan 10 evaluasi.
- [Bab 4.1 B — Bahasa reguler dan bukti keterbatasan](ch04-01b-regular-language-proofs.md): lima unit, 50 latihan dan 10 evaluasi.
- [Peta dan bukti cakupan](COVERAGE.md): membedakan bagian yang sudah diaudit, rencana baca, dan yang belum tersedia.

## Rencana domain

| Bab | Materi utama | Praktikum tanpa bahasa pemrograman |
|---|---|---|
| 1 | Hakikat komputasi, algoritma, model/implementasi, kategori perangkat | Model roda dan lampu; tabel transisi dan uji alternatif |
| 2 | Abstraksi, representasi, informasi, simbol, encoding/decoding dan kesetaraan | Kode manual dua medium dan uji ambiguitas |
| 3 | Logika diskret, graf, relasi, invarian dan bukti mesin | Bukti invarian serta pencarian keadaan terjangkau |
| 4 | Mesin keadaan berhingga, transduser dan regular languages | Bangun mesin pengenal kata dan minimisasi |
| 5 | Bahasa formal, grammar, pushdown automata | Turunan bahasa dan simulasi stack di kertas |
| 6 | Mesin Turing, register machine, lambda calculus, kesetaraan model | Simulasi pita dan translasi algoritma kecil |
| 7 | Universality, computability, decidability, reductions dan batas halting | Argumen diagonal dan reduksi masalah |
| 8 | Complexity, sumber daya serta batas ruang/waktu | Bandingkan algoritma dalam model biaya yang sama |
| 9 | Medium mekanik, elektromekanik, elektrik, optik dan fluida; anti-pancomputationalism, analog/hibrida | Rancang sistem pembawa keadaan dan uji kondisi operasi |
| 10 | Fisika informasi, irreversibilitas, noise, energi dan keandalan | Bandingkan operasi logis reversible/irreversible tanpa menyamakan semua biaya perangkat |
| 11 | Model paralel, nondeterministik, probabilistik, pengantar kuantum; batas tesis Church–Turing | Bedakan model ideal dan perangkat dapat direalisasi |
| 12 | Sintesis definisi komputer; perancangan mesin kecil, bukti dan pengujian | Evaluasi akhir dan jembatan ke Representation of Information |

Bab 2 memberi fondasi representasi agar model komputasi bermakna. Representasi bilangan mesin, bit/byte, signed integers, IEEE 754, encoding teks, material digital dan encoding data lebih dalam ditangani domain berikutnya. Bab medium fisik memperkenalkan relasi abstraksi dan syarat operasi, sedangkan detail transistor CMOS, gate, register, ISA, CPU dan microarchitecture menjadi domain From Transistor to Computer Architecture. Jangan menghitung ulang fondasi.

Rencana ini **belum merupakan penyebut cakupan final**. Bekukan versi unit setelah sumber terkait tersedia dan seksi aktual diperiksa, bukan berdasarkan jumlah judul atau target persentase. Piccinini 2015 telah diunggah dan tersedia sebagai teks; pembacaan sumber sedang memperluas peta. Petzold 2000 diunggah sebagai scan, dan pembacaan lengkap belum dapat diverifikasi. Referensi yang belum tersedia sebagai naskah penuh ditandai pada register sumber. Tidak ada klaim bahwa seluruh buku tersebut dibaca.

## Standar pedagogi

Setiap bab mendahulukan pertanyaan, contoh konkret, definisi formal, asumsi, batas, kontra-contoh, langkah pembuktian, ilustrasi orisinal, latihan berjenjang dan pembahasan terpisah. Jelaskan istilah dan etimologi yang dapat diverifikasi; pisahkan teorema matematika dari hipotesis fisik dan posisi filosofis. Tes langsung representasi dan transisi, jangan menyebut hasil eksperimen dari rancangan yang belum dibuat.

[Referensi lengkap](../../REFERENCES.md) · [Kurikulum keseluruhan](../../CURRICULUM.md).
