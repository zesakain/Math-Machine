# Compiler Theory & Engineering

Domain kelima fase komputasi. CTE-v1 104/104 unit dalam 12 bab, dari kontrak compiler sampai lexical/syntax/semantic analysis, CFG, SSA, LLVM IR, dataflow, optimisasi dan backend. Proyek MiniExpr original menghasilkan IR yang dapat diuji native. Compiler examples yang lengkap diberi marker; potongan lain ilustrasi. Tidak ada klaim membangun LLVM dari source atau mengirim PR upstream.

## Naskah tersedia

- [Bab 1.1 A — Apa yang dilakukan compiler](ch01-01a-compiler-pipeline.md): 4 unit.
- [Bab 1.1 B — Kebenaran translasi, optimisasi dan pengujian](ch01-01b-correctness-llvm.md): 4 unit.
- [Bab 2.1 A — Dari spesifikasi token ke automaton scanner](ch02-01a-lexer-automata.md): 4 unit.
- [Bab 2.1 B — Manajemen prefiks, literal dan diagnostic lexer](ch02-01b-lexer-maximal-munch.md): 3 unit.
- [Bab 3.1 A — Grammar, ambiguity dan parser prediktif](ch03-01a-ll-grammar-prediction.md): 5 unit.
- [Bab 3.1 B — Pratt, parser LR dan diagnostic](ch03-01b-pratt-lr-recovery.md): 5 unit.
- [Bab 4.1 A — Dari bentuk program menuju identitas dan tipe](ch04-01a-names-types.md): 4 unit.
- [Bab 4.1 B — Konversi, aliran kontrol, diagnostic dan test semantik](ch04-01b-semantic-flow.md): 4 unit.
- [Bab 5.1 A — IR dan penurunan aliran kontrol](ch05-01a-ir-lowering.md): 5 unit.
- [Bab 5.1 B — Memori, verifikasi dan analisis graf kendali](ch05-01b-memory-cfg-analysis.md): 5 unit.
- [Bab 6.1 A — Membangun SSA dari graf kendali](ch06-01a-ssa-construction.md): 4 unit.
- [Bab 6.1 B — SSA yang hemat dan keluar kembali dari SSA](ch06-01b-ssa-promotion-verification.md): 4 unit.
- [Bab 7.1 A — Membaca LLVM IR dengan kontrak semantik](ch07-01a-llvm-values-semantics.md): 5 unit.
- [Bab 7.1 B — Target, metadata, toolchain dan verifikasi IR](ch07-01b-llvm-target-toolchain-tests.md): 5 unit.
- [Bab 8.1 A — Kerangka dataflow, lattice dan analisis fakta](ch08-01a-dataflow-sets.md): 5 unit.
- [Analisis dataflow global: informasi yang belum diketahui dan yang mungkin berubah](ch08-01b-global-dataflow.md): 5 unit.
- [Optimasi skalar tanpa mengubah kontrak program](ch09-01a-scalar-optimizations.md): 5 unit.
- [Optimasi loop dan antarfungsi](ch09-01b-loop-interprocedural.md): 5 unit.
- [Bab 10.1 A — Instruction selection dan alokasi register](ch10-01a-selection-register-allocation.md): 5 unit.
- [Bab 10.1 B — Scheduling, ABI, object dan validasi backend](ch10-01b-scheduling-abi-emission.md): 4 unit.
- [Bab 11.1 A — Membaca source LLVM dan membangun reproduksi kecil](ch11-01a-llvm-workbench.md): 5 unit.
- [Bab 11.1 B — Regression test, diagnosis compiler dan kontribusi yang bertanggung jawab](ch11-01b-llvm-testing-contribution.md): 4 unit.
- [Bab 12.1 A — Proyek akhir: compiler ekspresi modular ke LLVM IR](ch12-01a-miniexpr-compiler.md): 4 unit.
- [Bab 12.1 B — Evaluasi akhir Compiler Theory & Engineering](ch12-01b-final-assessment.md): 1 unit.

[Peta cakupan CTE-v1](COVERAGE.md) · [Evaluasi akhir 60 soal dan 4 kasus](ch12-01b-final-assessment.md)

## Praktikum

Dari ZIP atau clone repository, jalankan `python tools/check_compiler_examples.py` dengan Python dan Clang terpasang. Gate mencatat compiler/version, SHA256 per fixture, command/output dan exit. Python models bukan toolchain LLVM; marked LLVM IR diuji native O0/O2. MiniExpr menghasilkan IR dan menguji output native secara terpisah. Full LLVM build, lit/FileCheck atau kontribusi upstream belum dijalankan oleh gate ini.

## Urutan belajar

| Bab | Materi | Unit |
|---|---|---:|
| 1 | Compiler, semantik dan correctness | 8 |
| 2 | Lexical analysis | 7 |
| 3 | Syntax analysis | 10 |
| 4 | Semantic analysis | 8 |
| 5 | IR dan control-flow graph | 10 |
| 6 | SSA construction dan promotion | 8 |
| 7 | LLVM IR | 10 |
| 8 | Dataflow analysis | 10 |
| 9 | Optimisasi dan legalitas | 10 |
| 10 | Backend dan code generation | 9 |
| 11 | LLVM engineering dan kontribusi | 9 |
| 12 | MiniExpr compiler dan evaluasi | 5 |

[Register sumber](../../REFERENCES.md). Domain berikutnya Programming Language Design sesudah verified CI/Pages.
