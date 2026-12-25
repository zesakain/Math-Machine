# Programming Language Design

Domain keenam fase komputasi. PLD-v1: 95/95 unit dalam 12 bab. Mulai dari kontrak bahasa sampai operasi, lingkungan, closure, efek, tipe statis/inferensi, objek, VM, runtime, tooling, dan proyek akhir Teras Mini. Bahasa host Python hanya alat pengujian; model dan contoh adalah orisinal, bukan build Lox atau runtime produksi.

## Naskah tersedia

- [Bab 1.1 A — Merancang bahasa sebagai kontrak yang dapat diuji](ch01-01-language-contract.md): 8 unit.
- [Bab 2.1 A — Semantik operasional dan evaluasi](ch02-01-operational-semantics.md): 8 unit.
- [Bab 3.1 A — Pengikatan nama, cakupan leksikal dan closure](ch03-01-lexical-binding-closures.md): 8 unit.
- [Bab 4.1 A — Perubahan keadaan, efek dan kendali](ch04-01-effects-control.md): 8 unit.
- [Bab 5.1 A — Sistem tipe statis dan jaminan semantik](ch05-01-static-types.md): 8 unit.
- [Bab 6.1 A — Inferensi tipe dan unifikasi](ch06-01a-inference-unification.md): 4 unit.
- [Bab 6.1 B — Polimorfisme, subtipe dan batas abstraksi](ch06-01b-polymorphism-subtyping.md): 5 unit.
- [Bab 7.1 A — Objek, receiver, keadaan dan kelas](ch07-01a-object-state-class.md): 4 unit.
- [Bab 7.1 B — Pewarisan, dispatch dan substitusi perilaku](ch07-01b-dispatch-interfaces.md): 4 unit.
- [Bab 8.1 A — Mesin virtual bytecode](ch08-01-bytecode-vm.md): 8 unit.
- [Bab 9.1 A — Runtime dan pengelolaan memori](ch09-01-runtime-gc.md): 8 unit.
- [Bab 10.1 A — Diagnosis, modul dan pengalaman memakai bahasa](ch10-01-diagnostics-modules-tooling.md): 8 unit.
- [Bab 11.1 A — Mengevaluasi keputusan desain bahasa](ch11-01-language-design-tradeoffs.md): 8 unit.
- [Bab 12.1 A — Merancang dan menguji Teras Mini](ch12-01-implementation-capstone.md): 5 unit.
- [Bab 12.2 A — Evaluasi akhir Programming Language Design](ch12-02-final-assessment.md): 1 unit.

[Peta cakupan PLD-v1](COVERAGE.md) · [Evaluasi akhir 60 soal dan empat studi kasus](ch12-02-final-assessment.md)

## Praktikum

Dari clone atau unduhan ZIP, jalankan `python tools/check_language_examples.py` dengan Python 3.12. Script menguji hanya fixture lengkap yang ditandai serta mencatat versi Python, command, hash, exit dan output. Tidak menjalankan pipeline produksi Lox, Coq, OCaml, JVM atau Rust. Teras Mini membandingkan evaluator dan VM pada 343 kasus kombinatorial, 6 boundary cases dan 3 bytecode invalid; ini pengujian finite, bukan jaminan semantik universal.

## Urutan belajar

| Bab | Materi | Unit |
|---|---|---:|
| 1 | Kontrak dan tujuan desain bahasa | 8 |
| 2 | Semantik operasional | 8 |
| 3 | Binding, scope dan closure | 8 |
| 4 | Mutasi, efek dan kendali | 8 |
| 5 | Sistem tipe statis | 8 |
| 6 | Inferensi, polimorfisme dan subtyping | 9 |
| 7 | Objek, kelas dan interface | 8 |
| 8 | Bytecode dan VM | 8 |
| 9 | Runtime dan garbage collection | 8 |
| 10 | Diagnostic, module dan tooling | 8 |
| 11 | Evaluasi desain bahasa | 8 |
| 12 | Proyek Teras Mini dan evaluasi akhir | 6 |

[Register sumber](../../REFERENCES.md). Lanjut C++ Basic to Wizard setelah gerbang aktual.
