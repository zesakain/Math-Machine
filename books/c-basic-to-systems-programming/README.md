# C Basic to Systems Programming

Domain keempat fase komputasi. CSP-v1 119 unit dalam 13 bab, mulai dari program C pertama sampai pengelolaan resource, struct, pointer, linking/ABI, algoritma, OS, file, IPC dan concurrency. Contoh lengkap bermarker diuji dengan GCC dan Clang C17; contoh POSIX menggunakan runner Linux. Fitur C23 dibedakan dari baseline eksekusi. Kode tanpa marker merupakan ilustrasi, bukan klaim test runtime.

## Naskah tersedia

- [Bab 1.1 A — Program C pertama dan kontrak eksekusi](ch01-01a-first-program.md): 4 unit.
- [Bab 1.1 B — Nilai, state dan cara memeriksa program](ch01-01b-state-validation.md): 4 unit.
- [Bab 2.1 A — Tipe dasar, lebar dan rentang bilangan](ch02-01a-integer-types.md): 5 unit.
- [Bab 2.1 B — Floating, karakter, boolean dan konversi](ch02-01b-floating-char-conversions.md): 5 unit.
- [Bab 3.1 A — Ekspresi, konversi dan keselamatan aritmetika](ch03-01a-expressions-checked-arithmetic.md): 4 unit.
- [Bab 3.1 B — Kendali alur, perulangan dan input tervalidasi](ch03-01b-control-input-parsing.md): 4 unit.
- [Bab 4.1 A — Fungsi, lingkup dan array](ch04-01a-functions-arrays.md): 5 unit.
- [Bab 4.1 B — String C, kapasitas dan kontrak API](ch04-01b-strings-api-contract.md): 4 unit.
- [Bab 5.1 A — Pointer dan masa hidup objek](ch05-01a-pointers-lifetime.md): 5 unit.
- [Bab 5.1 B — Memori dinamis dan keamanan batas](ch05-01b-allocation-safety.md): 5 unit.
- [Bab 6.1 A — Agregat, varian dan batas antarmuka](ch06-01a-aggregates-handles.md): 5 unit.
- [Bab 6.1 B — Generic, preprocessor dan lifecycle module](ch06-01b-generic-resource.md): 5 unit.
- [Bab 7.1 A — Dari source C menuju executable](ch07-01a-translation-linking.md): 5 unit.
- [Bab 7.1 B — Diagnostik, debugger dan pengujian](ch07-01b-diagnostics-testing.md): 4 unit.
- [Bab 8.1 A — Hubungan kode C, instruksi dan ABI](ch08-01a-isa-abi-layout.md): 4 unit.
- [Bab 8.1 B — Locality, optimisasi aman dan pengukuran](ch08-01b-performance-verification.md): 5 unit.
- [Bab 9.1 A — Algoritma pencarian, pengurutan dan array dinamis](ch09-01a-search-sort-vector.md): 5 unit.
- [Bab 9.1 B — Struktur data dan algoritma graf](ch09-01b-structures-graph.md): 6 unit.
- [Bab 10.1 A — Sistem operasi, proses dan penjadwalan](ch10-01a-process-scheduling.md): 5 unit.
- [Bab 10.1 B — Virtual memory dan siklus hidup resource](ch10-01b-memory-lifecycle.md): 5 unit.
- [Bab 11.1 A — File, stream, descriptor dan penyimpanan](ch11-01a-file-storage.md): 5 unit.
- [Bab 11.1 B — Durability, komunikasi lokal dan format data](ch11-01b-durable-ipc-format.md): 5 unit.
- [Bab 12.1 A — Thread, mutex, condition variable dan koordinasi](ch12-01a-thread-coordination.md): 5 unit.
- [Bab 12.1 B — Atomics, happens-before, lifetime dan pengujian concurrent](ch12-01b-memory-order-lifetime.md): 5 unit.
- [Bab 13.1 A — Proyek integratif: pustaka rekaman biner yang dapat diuji](ch13-01a-record-library.md): 4 unit.
- [Bab 13.1 B — Evaluasi akhir C Basic hingga Systems Programming](ch13-01b-final-assessment.md): 1 unit.

[Peta cakupan CSP-v1](COVERAGE.md) · [Evaluasi akhir 65 soal dan 4 kasus](ch13-01b-final-assessment.md)

## Cara menjalankan fixture

Unduh ZIP naskah atau clone repository. Dari direktori yang berisi BOOK.md, jalankan `python tools/check_c_examples.py` pada Linux dengan GCC dan Clang terpasang. Runner mencatat source SHA-256 setiap fixture, compiler version dan flags serta output/exit code dalam csp-example-evidence.json. Gate CI GitHub menjalankan mode -O0 dan -O2+UBSan, bukan benchmark performa. Jangan menjalankan potongan kode ilustrasi yang tidak mandiri.

## Urutan belajar

| Bab | Materi | Unit |
|---|---|---:|
| 1 | Program pertama dan kontrak C | 8 |
| 2 | Tipe, nilai dan konversi | 10 |
| 3 | Ekspresi, kontrol dan validasi | 8 |
| 4 | Fungsi, array dan string | 9 |
| 5 | Pointer, objek dan memori | 10 |
| 6 | Aggregate, generic dan resource | 10 |
| 7 | Toolchain, linking dan pengujian | 9 |
| 8 | ABI, optimisasi dan profiling | 9 |
| 9 | Algoritma dan struktur data | 11 |
| 10 | OS, process dan virtual memory | 10 |
| 11 | File, storage, I/O dan IPC | 10 |
| 12 | Thread, concurrency dan atomic | 10 |
| 13 | Proyek integratif dan evaluasi akhir | 5 |

[Register sumber](../../REFERENCES.md). Domain berikutnya Compiler Theory & Engineering setelah strict CI/Pages sukses.
