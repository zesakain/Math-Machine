# Peta cakupan Programming Language Design

**95/95 unit naskah terbit; PLD-v1, 12 bab.** Peta memisahkan desain bahasa dari parsing/IR CTE dan fondasi komputasi sebelumnya. Kelengkapan naskah berarti semua unit terpetakan mempunyai bukti, bukan pembacaan seluruh buku yang aksesnya terbatas, penguasaan pembaca, atau bahasa produksi siap pakai. Kredit dan batas sumber tercatat di setiap naskah dan register.

| Bab | Total | Terbit | Sisa |
|---|---:|---:|---:|
| PLD01 — Kontrak dan tujuan desain bahasa | 8 | 8 | 0 |
| PLD02 — Semantik operasional | 8 | 8 | 0 |
| PLD03 — Binding, scope dan closure | 8 | 8 | 0 |
| PLD04 — Mutasi, efek dan kendali | 8 | 8 | 0 |
| PLD05 — Sistem tipe statis | 8 | 8 | 0 |
| PLD06 — Inferensi, polimorfisme dan subtyping | 9 | 9 | 0 |
| PLD07 — Objek, kelas dan interface | 8 | 8 | 0 |
| PLD08 — Bytecode dan VM | 8 | 8 | 0 |
| PLD09 — Runtime dan garbage collection | 8 | 8 | 0 |
| PLD10 — Diagnostic, module dan tooling | 8 | 8 | 0 |
| PLD11 — Evaluasi desain bahasa | 8 | 8 | 0 |
| PLD12 — Proyek Teras Mini dan evaluasi akhir | 6 | 6 | 0 |

## Audit per unit

| ID | Unit | Sumber aktual / pengembangan | Status |
|---|---|---|---|
| PLD01.01 | Bahasa dan implementasinya | K44 Ch1–2 actual language vs implementation | Terbit: [Naskah](ch01-01-language-contract.md) |
| PLD01.02 | Kebutuhan pengguna dan tujuan desain | K44 Ch1 actual Why Learn This Stuff / DSL and Design Notes | Terbit: [Naskah](ch01-01-language-contract.md) |
| PLD01.03 | Sintaks, semantik statis dan semantik dinamis | K44 Ch2 actual static analysis, Ch3 language elements | Terbit: [Naskah](ch01-01-language-contract.md) |
| PLD01.04 | Model abstrak dan representasi dari program | K44 Ch2 actual Parsing and IR; original AST | Terbit: [Naskah](ch01-01-language-contract.md) |
| PLD01.05 | Pilihan nilai, operator dan presisi | K44 Ch3 actual Data Types/Expressions; original Teras contract | Terbit: [Naskah](ch01-01-language-contract.md) |
| PLD01.06 | Observasi, determinisme dan kesetaraan perilaku | K44 Ch2 actual implementation vs language; original observation relation | Terbit: [Naskah](ch01-01-language-contract.md) |
| PLD01.07 | Bahasa host, bahasa objek dan cara implementasi | K44 Ch1 actual first and second interpreter, Ch2 implementation alternatives | Terbit: [Naskah](ch01-01-language-contract.md) |
| PLD01.08 | Spesifikasi contoh dan uji regresi pertama | K44 Ch3 actual Data Types/Expressions; original typed observation fixture | Terbit: [Naskah](ch01-01-language-contract.md) |
| PLD02.01 | Nilai dan representasi | K44 Ch7 actual Representing Values; K45 2e §3.1–3.4 | Terbit: [Naskah](ch02-01-operational-semantics.md) |
| PLD02.02 | Aturan evaluasi | K44 Ch7 actual Evaluating Expressions; K45 2e §3.1–3.4 | Terbit: [Naskah](ch02-01-operational-semantics.md) |
| PLD02.03 | Urutan evaluasi | K44 Ch7 actual evaluating operators; K45 2e §3.1–3.4 | Terbit: [Naskah](ch02-01-operational-semantics.md) |
| PLD02.04 | Short-circuit | K44 Ch9 actual Logical Operators | Terbit: [Naskah](ch02-01-operational-semantics.md) |
| PLD02.05 | Truthiness | K44 Ch7 actual Truthiness | Terbit: [Naskah](ch02-01-operational-semantics.md) |
| PLD02.06 | Kesalahan dinamis | K44 Ch7 actual Runtime Errors | Terbit: [Naskah](ch02-01-operational-semantics.md) |
| PLD02.07 | Pernyataan dan kontrol | K44 Ch8–9 actual statements and control | Terbit: [Naskah](ch02-01-operational-semantics.md) |
| PLD02.08 | Pengujian semantik | K44 Ch7–9 actual; original evaluation observation fixture | Terbit: [Naskah](ch02-01-operational-semantics.md) |
| PLD03.01 | Binding | K44 Ch8/11 actual variable declarations; K45 2e §6.1–6.5 | Terbit: [Naskah](ch03-01-lexical-binding-closures.md) |
| PLD03.02 | Cakupan leksikal | K44 Ch8, Ch11 Static Scope; K45 2e §6.1–6.5 | Terbit: [Naskah](ch03-01-lexical-binding-closures.md) |
| PLD03.03 | Shadowing | K44 Ch11 Static Scope; K45 2e §6.1–6.5 | Terbit: [Naskah](ch03-01-lexical-binding-closures.md) |
| PLD03.04 | Rantai lingkungan | K44 Ch8/11 actual environment; K45 2e §6.1–6.5 | Terbit: [Naskah](ch03-01-lexical-binding-closures.md) |
| PLD03.05 | Variabel bebas | K44 Ch10–11 actual closures/resolution; K45 2e §7.1–7.5 | Terbit: [Naskah](ch03-01-lexical-binding-closures.md) |
| PLD03.06 | Closure capture | K44 Ch10–11 actual Functions and Resolving; K45 2e §7.1–7.5 | Terbit: [Naskah](ch03-01-lexical-binding-closures.md) |
| PLD03.07 | Rekursi | K44 Ch10 actual function calls; K45 2e §9.2–9.3 | Terbit: [Naskah](ch03-01-lexical-binding-closures.md) |
| PLD03.08 | Resolusi nama | K44 Ch11 actual resolution pass; K45 2e §6.1–6.5 | Terbit: [Naskah](ch03-01-lexical-binding-closures.md) |
| PLD04.01 | Store dan lokasi | K45 v3.2.5 pp88–91; K46 SF References Definitions | Terbit: [Naskah](ch04-01-effects-control.md) |
| PLD04.02 | Mutasi dan pembaruan keadaan | K45 v3.2.5 pp88–91; K46 SF References Syntax/Values | Terbit: [Naskah](ch04-01-effects-control.md) |
| PLD04.03 | Aliasing dan identitas objek | K45 v3.2.5 pp88–91 alias/private | Terbit: [Naskah](ch04-01-effects-control.md) |
| PLD04.04 | Efek dan urutan evaluasi | K45 v3.2.5 pp42–45; K44 Ch8 §8.1 | Terbit: [Naskah](ch04-01-effects-control.md) |
| PLD04.05 | Sequencing dan komposisi keadaan | K44 Ch8 §8.1, K45 v3.2.5 pp42–45,88–91 | Terbit: [Naskah](ch04-01-effects-control.md) |
| PLD04.06 | Exception, handler dan perambatan kendali | K45 v3.2.5 pp204–210; original handler model | Terbit: [Naskah](ch04-01-effects-control.md) |
| PLD04.07 | Continuation dan perbedaannya dari exception | K45 v3.2.5 pp204–210 CPS/continuation | Terbit: [Naskah](ch04-01-effects-control.md) |
| PLD04.08 | Kontrak efek dan batas klaim kemurnian | K45 v3.2.5 pp42–45,88–91,204–210; original effect contract | Terbit: [Naskah](ch04-01-effects-control.md) |
| PLD05.01 | Tipe dan nilai | K45 v3.2.5 pp110–112,118–126; K46 SF Stlc Types | Terbit: [Naskah](ch05-01-static-types.md) |
| PLD05.02 | Typing judgment | K46 SF Stlc Typing; K45 v3.2.5 pp118–126 | Terbit: [Naskah](ch05-01-static-types.md) |
| PLD05.03 | Aturan tipe dan derivasi | K46 SF Stlc Typing | Terbit: [Naskah](ch05-01-static-types.md) |
| PLD05.04 | Konteks, variabel dan scope | K46 SF Stlc Typing and StlcProp context invariance | Terbit: [Naskah](ch05-01-static-types.md) |
| PLD05.05 | Type checking sebagai algoritma | K45 v3.2.5 pp118–126,139–143; K46 SF Stlc rules | Terbit: [Naskah](ch05-01-static-types.md) |
| PLD05.06 | Tipe fungsi, abstraksi dan aplikasi | K44 Ch10 §10.1, K46 SF Stlc arrow/abstraction/application | Terbit: [Naskah](ch05-01-static-types.md) |
| PLD05.07 | Type soundness: progress dan preservation | K46 SF StlcProp canonical forms/progress/weakening/substitution/preservation/soundness | Terbit: [Naskah](ch05-01-static-types.md) |
| PLD05.08 | Batas tipe dinamis dan statis | K45 v3.2.5 pp110–112,139–143; K46 SF References scope | Terbit: [Naskah](ch05-01-static-types.md) |
| PLD06.01 | Variabel tipe | K45 v3.2.5 pp146–149; K46 Cornell 2016 Type Inference | Terbit: [Naskah](ch06-01a-inference-unification.md) |
| PLD06.02 | Kendala tipe | K45 v3.2.5 pp147–150; K46 Cornell 2016 constraint generation | Terbit: [Naskah](ch06-01a-inference-unification.md) |
| PLD06.03 | Unifikasi dan occurs check | K46 Cornell 2016 Type Inference; K45 v3.2.5 pp146–150 | Terbit: [Naskah](ch06-01a-inference-unification.md) |
| PLD06.04 | Algoritme inferensi | K46 Cornell 2016 inference; K45 v3.2.5 pp146–150 | Terbit: [Naskah](ch06-01a-inference-unification.md) |
| PLD06.05 | Polimorfisme parametrik | K45 v3.2.5 pp146–150; K46 Cornell let polymorphism | Terbit: [Naskah](ch06-01b-polymorphism-subtyping.md) |
| PLD06.06 | Generalisasi let dan value restriction | K46 Cornell 2021 §10.5.4 value restriction | Terbit: [Naskah](ch06-01b-polymorphism-subtyping.md) |
| PLD06.07 | Subtipe dan varians | K46 SF Sub Arrow/Records; K45 v3.2.5 pp166–171 | Terbit: [Naskah](ch06-01b-polymorphism-subtyping.md) |
| PLD06.08 | Koersi dan subsumsi | K46 SF Sub Subsumption Rule; K45 v3.2.5 pp166–171 | Terbit: [Naskah](ch06-01b-polymorphism-subtyping.md) |
| PLD06.09 | Batas abstraksi | K46 SF Sub; K45 v3.2.5 pp166–171; original limits | Terbit: [Naskah](ch06-01b-polymorphism-subtyping.md) |
| PLD07.01 | Record dan identitas objek | K44 Classes actual; K45 v3.2.5 pp85–107; K46 JLS SE21 §12.5 | Terbit: [Naskah](ch07-01a-object-state-class.md) |
| PLD07.02 | Metode dan receiver | K44 Classes actual methods/receiver | Terbit: [Naskah](ch07-01a-object-state-class.md) |
| PLD07.03 | Enkapsulasi dan invariant | K45 v3.2.5 pp85–105 private/state; K44 Classes | Terbit: [Naskah](ch07-01a-object-state-class.md) |
| PLD07.04 | Kelas dan instance | K44 Classes actual instantiation/initialization | Terbit: [Naskah](ch07-01a-object-state-class.md) |
| PLD07.05 | Delegasi dan pewarisan | K44 Inheritance actual; K45 v3.2.5 pp96–107 delegation/prototypes/mixins | Terbit: [Naskah](ch07-01b-dispatch-interfaces.md) |
| PLD07.06 | Dynamic dispatch | K44 Classes and Inheritance actual; K46 JLS SE21 §§15.11.1,15.12.1,15.12.4.4 | Terbit: [Naskah](ch07-01b-dispatch-interfaces.md) |
| PLD07.07 | Antarmuka | K45 v3.2.5 pp166–171 nominal/structural; K46 SF Sub | Terbit: [Naskah](ch07-01b-dispatch-interfaces.md) |
| PLD07.08 | Komposisi dan substitusi perilaku | K44 Inheritance actual; K45 v3.2.5 pp85–105,166–171; original contracts | Terbit: [Naskah](ch07-01b-dispatch-interfaces.md) |
| PLD08.01 | Encoding instruksi bytecode | K44 Chunks of Bytecode actual encoding | Terbit: [Naskah](ch08-01-bytecode-vm.md) |
| PLD08.02 | Stack effect dan disiplin operand | K44 A Virtual Machine actual stack | Terbit: [Naskah](ch08-01-bytecode-vm.md) |
| PLD08.03 | Dispatch loop dan keadaan mesin | K44 A Virtual Machine actual dispatch | Terbit: [Naskah](ch08-01-bytecode-vm.md) |
| PLD08.04 | Mesin stack dan mesin register | K44 A Virtual Machine / Optimization actual; original register comparison | Terbit: [Naskah](ch08-01-bytecode-vm.md) |
| PLD08.05 | Jump dan verifikasi bytecode | K44 Jumping Back and Forth actual; original verifier | Terbit: [Naskah](ch08-01-bytecode-vm.md) |
| PLD08.06 | Call frame dan pengembalian fungsi | K44 Calls and Functions actual | Terbit: [Naskah](ch08-01-bytecode-vm.md) |
| PLD08.07 | Upvalue dan penangkapan leksikal | K44 Closures actual | Terbit: [Naskah](ch08-01-bytecode-vm.md) |
| PLD08.08 | Dynamic values dan tag | K44 Types of Values actual | Terbit: [Naskah](ch08-01-bytecode-vm.md) |
| PLD09.01 | Graf objek dan referensi | K44 Garbage Collection actual object graph | Terbit: [Naskah](ch09-01-runtime-gc.md) |
| PLD09.02 | Alokasi, ownership dan umur objek | K44 Garbage Collection actual allocation; CSP prerequisite | Terbit: [Naskah](ch09-01-runtime-gc.md) |
| PLD09.03 | Reachability dan root set | K44 Garbage Collection actual roots | Terbit: [Naskah](ch09-01-runtime-gc.md) |
| PLD09.04 | Mark dan sweep | K44 Garbage Collection actual mark/sweep | Terbit: [Naskah](ch09-01-runtime-gc.md) |
| PLD09.05 | Siklus dan reference counting | K44 Garbage Collection actual cycles discussion; original example | Terbit: [Naskah](ch09-01-runtime-gc.md) |
| PLD09.06 | Invarian tracing dan bukti ketepatan | K44 Garbage Collection actual; original proof | Terbit: [Naskah](ch09-01-runtime-gc.md) |
| PLD09.07 | Generasi, relokasi dan write barrier | K44 Garbage Collection actual tri-color; original generational/relocation extension | Terbit: [Naskah](ch09-01-runtime-gc.md) |
| PLD09.08 | Keselamatan GC dan finalisasi teramati | K44 Garbage Collection + Closures actual; original limits/finalization extension | Terbit: [Naskah](ch09-01-runtime-gc.md) |
| PLD10.01 | Diagnosis leksikal, sintaksis, semantik dan runtime | K44 Scanning, Parsing Expressions, Evaluating Expressions, Resolving and Binding actual | Terbit: [Naskah](ch10-01-diagnostics-modules-tooling.md) |
| PLD10.02 | Source span dan provenance diagnostic | K44 Scanning actual; K45 v3.2.5 pp26–29 | Terbit: [Naskah](ch10-01-diagnostics-modules-tooling.md) |
| PLD10.03 | Recovery dan pengendalian diagnostic cascade | K44 Parsing Expressions actual recovery | Terbit: [Naskah](ch10-01-diagnostics-modules-tooling.md) |
| PLD10.04 | Module, namespace, export dan import | K47 Python 3.14 §§5.3–5.4; K46 Harper supplement pp1–3 fragments | Terbit: [Naskah](ch10-01-diagnostics-modules-tooling.md) |
| PLD10.05 | Inisialisasi modul, dependence graph dan siklus | K47 Python 3.14 §§5.3–5.4; original module graph | Terbit: [Naskah](ch10-01-diagnostics-modules-tooling.md) |
| PLD10.06 | Interface contract dan batas abstraksi | K46 Harper supplementary pp1–3 fragments; K45 v3.2.5 pp117–118 | Terbit: [Naskah](ch10-01-diagnostics-modules-tooling.md) |
| PLD10.07 | REPL, batch execution dan parity | K44 Scanning actual run-file/run-prompt | Terbit: [Naskah](ch10-01-diagnostics-modules-tooling.md) |
| PLD10.08 | Strategi pengujian semantik dan tooling | K45 v3.2.5 pp26–29; K44 actual; original semantic tests | Terbit: [Naskah](ch10-01-diagnostics-modules-tooling.md) |
| PLD11.01 | Use case, sasaran dan kriteria desain bahasa | K44 Ch1 Design Notes; K45 v3.2.5 pp38–45 | Terbit: [Naskah](ch11-01-language-design-tradeoffs.md) |
| PLD11.02 | Pilihan semantik dan spesifikasi yang dapat diuji | K44 Ch2 language vs implementation; K45 v3.2.5 pp38–45 | Terbit: [Naskah](ch11-01-language-design-tradeoffs.md) |
| PLD11.03 | Surface syntax, core language dan desugaring | K45 v3.2.5 pp70–82 desugaring; original core | Terbit: [Naskah](ch11-01-language-design-tradeoffs.md) |
| PLD11.04 | Extensibility, abstraction dan reification | K45 v3.2.5 pp70–82,96–97 macro/member names; original extensibility | Terbit: [Naskah](ch11-01-language-design-tradeoffs.md) |
| PLD11.05 | Efek, lifetime dan interoperability trade-off | K45 v3.2.5 pp141–142; K46 OCaml 5.3 Effects; K48 Rust Book §§4.1/10.3 | Terbit: [Naskah](ch11-01-language-design-tradeoffs.md) |
| PLD11.06 | Compatibility, versioning dan evolution | K44 design notes; original version compatibility | Terbit: [Naskah](ch11-01-language-design-tradeoffs.md) |
| PLD11.07 | Determinism, observability dan semantic trace | K45 v3.2.5 pp38–45; original observations | Terbit: [Naskah](ch11-01-language-design-tradeoffs.md) |
| PLD11.08 | Security capability dan pembatasan resource | K48 WebAssembly Core intro host embedding actual; original capability/fuel model | Terbit: [Naskah](ch11-01-language-design-tradeoffs.md) |
| PLD12.01 | Spesifikasi bahasa mini yang dapat dilaksanakan | K44 Ch1–3,7–11 actual; original Teras Mini contract | Terbit: [Naskah](ch12-01-implementation-capstone.md) |
| PLD12.02 | Evaluator referensi sebagai oracle | K44 Ch7–11 actual; original evaluator oracle | Terbit: [Naskah](ch12-01-implementation-capstone.md) |
| PLD12.03 | VM dan kompilasi sebagai realisasi semantik | K44 actual VM manuscript selected; original compiler/VM | Terbit: [Naskah](ch12-01-implementation-capstone.md) |
| PLD12.04 | Pengujian diferensial, negatif dan batas sumber daya | K44 implementation approach; original 343-case oracle + error/fuel fixtures | Terbit: [Naskah](ch12-01-implementation-capstone.md) |
| PLD12.05 | Ekstensi bahasa dan kompatibilitas | K44 design/implementation distinction; original compatibility exercise | Terbit: [Naskah](ch12-01-implementation-capstone.md) |
| PLD12.06 | Evaluasi lintas domain dan gerbang penguasaan | Integrative PLD01–PLD12.05 original 60 questions + four case rubrics | Terbit: [Naskah](ch12-02-final-assessment.md) |

[Daftar bab](README.md) · [Register sumber](../../REFERENCES.md). Gerbang struktur tidak menggantikan pemeriksaan semantik dan runtime. 
