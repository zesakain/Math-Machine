# C++ Basic to Wizard

Domain ketujuh fase komputasi. CPW-v1 130/130 unit dalam 15 bab, dari bahasa dan program pertama sampai lifetime, RAII, OO, STL, generic, compile-time, concurrency, coroutine, runtime, ABI, data layout dan engineering. Proyek akhir Registry generasional menguji identitas, stale handle, retirement, ownership dan exception safety.

## Naskah tersedia

- [Bab 1.1 A — Belajar C++ dengan kontrak, program kecil dan bukti](ch01-01-cpp-contract-first-program.md): 8 unit.
- [Bab 2.1 A — Ekspresi, tipe dan konversi C++](ch02-01a-expressions-types-conversions.md): 8 unit.
- [Bab 3.1 A — Fungsi, reference dan kontrak antarmuka](ch03-01a-functions-reference-interfaces.md): 8 unit.
- [Bab 4.1 A — Class, objek dan lifetime](ch04-01a-class-object-lifetime.md): 10 unit.
- [Bab 5.1 A — Kepemilikan, RAII dan pemulihan kegagalan](ch05-01a-ownership-raii.md): 9 unit.
- [Bab 6.1 A — Polimorfisme, hierarki dan komposisi objek](ch06-01a-polymorphism.md): 8 unit.
- [Bab 7.1 A — STL, kontainer, iterator dan range](ch07-01a-stl.md): 10 unit.
- [Bab 8.1 A — Template fungsi, kelas dan deduksi](ch08-01a-template-deduction.md): 5 unit.
- [Bab 8.1 B — Pack, instansiasi dan constraints](ch08-01b-template-lookup-constraints.md): 5 unit.
- [Bab 9.1 A — Metaprogramming dan pemilihan kode](ch09-01a-compiletime-forwarding.md): 8 unit.
- [Bab 10.1 A — Nilai majemuk, kegagalan, resource dan modul](ch10-01a-modern-values-resources-modules.md): 8 unit.
- [Bab 11.1 A — Konkurensi C++ dan protokol penghentian](ch11-01a-concurrency.md): 10 unit.
- [Bab 12.1 A — Runtime lanjutan, coroutine dan batas ABI](ch12-01a-runtime-coroutine.md): 9 unit.
- [Bab 13.1 A — Data layout, locality dan biaya pemindahan nilai](ch13-01a-data-layout.md): 5 unit.
- [Bab 13.1 B — Allocation, vectorization, representasi byte dan benchmark](ch13-01b-allocation-vectorization-benchmark.md): 4 unit.
- [Bab 14.1 A — Build, ABI, diagnostics dan debugging](ch14-01a-build-abi-diagnostics.md): 5 unit.
- [Bab 14.1 B — Sanitizer, pengujian, reproduksi dan review](ch14-01b-testing-benchmark-review.md): 4 unit.
- [Bab 15.1 A — Proyek akhir: registry aset yang memegang invariant](ch15-01a-capstone-asset-registry.md): 5 unit.
- [Bab 15.2 A — Evaluasi akhir C++ Basic to Wizard](ch15-02-final-assessment.md): 1 unit.

[Peta CPW-v1](COVERAGE.md) · [Evaluasi akhir 65 soal dan empat kasus](ch15-02-final-assessment.md)

## Praktikum

Jalankan `python tools/check_cpp_examples.py` dari clone atau ZIP, dengan GCC dan Clang yang menyediakan C++20/23 dan library yang relevan. Fixture bertanda diuji masing-masing pada O0 dan O2+UBSan dengan `-pthread`, assertion aktif dan warning ketat. Runner mencatat hash/kode versi/command/output/exit. Potongan lain adalah ilustrasi, bukan klaim actual CMake, modules, DLL, ASan/TSan, hardware timing atau ABI cross-platform. Kegagalan support C++23 harus dinyatakan, bukan disembunyikan.

## Urutan belajar

| Bab | Materi | Unit |
|---|---|---:|
| 1 | Kontrak C++ dan program pertama | 8 |
| 2 | Ekspresi, tipe dan konversi | 8 |
| 3 | Fungsi, referensi dan interface | 8 |
| 4 | Class, object lifetime dan value semantics | 10 |
| 5 | Ownership, RAII dan exception safety | 9 |
| 6 | Polimorfisme dan komposisi | 8 |
| 7 | Standard library, container dan ranges | 10 |
| 8 | Templates dan generic programming | 10 |
| 9 | Compile-time dan forwarding | 8 |
| 10 | Abstraksi nilai, error dan module | 8 |
| 11 | Concurrency dan memory model | 10 |
| 12 | Coroutine, runtime dan ABI | 9 |
| 13 | Data layout dan performance | 9 |
| 14 | Build, test dan engineering tools | 9 |
| 15 | Proyek registry dan evaluasi akhir | 6 |

[Register sumber](../../REFERENCES.md). Berikutnya Graphics Engineering & Vulkan setelah verifikasi.
