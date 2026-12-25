# Cakupan Compiler Theory & Engineering

**CTE-v1: 104/104 unit dalam 12 bab.** Peta dibekukan dari locator primer aktual. Semua unit mempunyai naskah dan pembahasan. Marked Python/LLVM IR test dan MiniExpr generated IR melewati gate terpisah; tidak diklaim full LLVM source build, cross-target validation atau upstream PR.

| Bab | Unit | Naskah | Sisa |
|---|---:|---:|---:|
| CTE01 — Compiler, semantik dan correctness | 8 | 8 | 0 |
| CTE02 — Lexical analysis | 7 | 7 | 0 |
| CTE03 — Syntax analysis | 10 | 10 | 0 |
| CTE04 — Semantic analysis | 8 | 8 | 0 |
| CTE05 — IR dan control-flow graph | 10 | 10 | 0 |
| CTE06 — SSA construction dan promotion | 8 | 8 | 0 |
| CTE07 — LLVM IR | 10 | 10 | 0 |
| CTE08 — Dataflow analysis | 10 | 10 | 0 |
| CTE09 — Optimisasi dan legalitas | 10 | 10 | 0 |
| CTE10 — Backend dan code generation | 9 | 9 | 0 |
| CTE11 — LLVM engineering dan kontribusi | 9 | 9 | 0 |
| CTE12 — MiniExpr compiler dan evaluasi | 5 | 5 | 0 |

| Unit | Kompetensi | Sumber dan locator | Bukti |
|---|---|---|---|
| CTE01.01 | Bahasa sumber, bahasa target dan compiler | K39 MIT6.035 S10 L1 PDF pp13–25 actual; K29 L11 compiler overview | Terbit: [Naskah](ch01-01a-compiler-pipeline.md) |
| CTE01.02 | Interpreter, AOT, JIT dan trade-off | K39 L1 PDF p25, K29 L11 interpreter/compile; original break-even model | Terbit: [Naskah](ch01-01a-compiler-pipeline.md) |
| CTE01.03 | Frontend, middle-end, backend dan toolchain boundaries | K39 L1 PDF pp26–39; K29 L11 actual pipeline | Terbit: [Naskah](ch01-01a-compiler-pipeline.md) |
| CTE01.04 | Syntax, static semantics dan dynamic semantics | K39 L1 PDF pp27–35; K29 L11 lexical/syntax/semantic; marked Python | Terbit: [Naskah](ch01-01a-compiler-pipeline.md) |
| CTE01.05 | Observational equivalence dan correctness relation | K39 L1 translation meaning; K29 L11 actual; observation model original | Terbit: [Naskah](ch01-01b-correctness-llvm.md) |
| CTE01.06 | Soundness, completeness dan batas analisis | K39 L1/L9 general analysis; PCO computational limits prerequisite | Terbit: [Naskah](ch01-01b-correctness-llvm.md) |
| CTE01.07 | Pass, invariant, verifier dan regression test | K29 L11 actual passes; K40 LangRef lines1–140 verifier; marked Python | Terbit: [Naskah](ch01-01b-correctness-llvm.md) |
| CTE01.08 | LLVM ecosystem, versi pin dan evidence | K40 LangRef.rst pinned21.1.8 lines1–140 actual; signed tag commit; marked LLVM IR | Terbit: [Naskah](ch01-01b-correctness-llvm.md) |
| CTE02.01 | Token, lexeme, source span dan scanner | K39 L2 pp2–39; K40 LangImpl01 actual; K41 Cornell 2023sp leximpl | Terbit: [Naskah](ch02-01a-lexer-automata.md) |
| CTE02.02 | Pola regular sebagai spesifikasi token | K39 L2 pp2–39 regular token spec; K41 leximpl | Terbit: [Naskah](ch02-01a-lexer-automata.md) |
| CTE02.03 | Thompson NFA dan epsilon closure untuk lexer | K39 L2 pp2–39 NFA closure; original tagged Thompson model | Terbit: [Naskah](ch02-01a-lexer-automata.md) |
| CTE02.04 | Subset construction dan DFA scanner | K39 L2 pp2–39 subset construction; K41 leximpl | Terbit: [Naskah](ch02-01a-lexer-automata.md) |
| CTE02.05 | Maximal munch, prioritas dan error recovery | K41 Cornell static leximpl actual rewind/Reps; K39 L2 lexical categories | Terbit: [Naskah](ch02-01b-lexer-maximal-munch.md) |
| CTE02.06 | Literal, keyword, identifier dan preprocessing boundary | K40 LangImpl01 actual; K23 WG14 translation phases/pp-number | Terbit: [Naskah](ch02-01b-lexer-maximal-munch.md) |
| CTE02.07 | Implementasi lexer deterministik dan tests | K41 leximpl actual; original DFA scanner test | Terbit: [Naskah](ch02-01b-lexer-maximal-munch.md) |
| CTE03.01 | Context-free grammar dan parse tree | K39 L2 pp40–53; K41 Cornell grammars/topdown; K40 LangImpl02 actual | Terbit: [Naskah](ch03-01a-ll-grammar-prediction.md) |
| CTE03.02 | Ambiguity, precedence dan associativity | K39 L2 pp40–53; K41 grammars/topdown ambiguity | Terbit: [Naskah](ch03-01a-ll-grammar-prediction.md) |
| CTE03.03 | Nullable, FIRST dan FOLLOW | K39 L4 pp35–62; K41 topdown fixed-point | Terbit: [Naskah](ch03-01a-ll-grammar-prediction.md) |
| CTE03.04 | LL(1) table dan predictive parsing | K39 L4 pp35–62; original SELECT-table model | Terbit: [Naskah](ch03-01a-ll-grammar-prediction.md) |
| CTE03.05 | Left recursion, left factoring dan batas | K39 L4 pp35–62; K41 topdown factoring | Terbit: [Naskah](ch03-01a-ll-grammar-prediction.md) |
| CTE03.06 | Recursive descent dan Pratt parser | K40 LangImpl02 actual; K39 L4 pp59–63; Pratt model | Terbit: [Naskah](ch03-01b-pratt-lr-recovery.md) |
| CTE03.07 | Shift/reduce, LR(0) item dan closure/goto | K39 L3 pp37–59/L3b pp13–14,43–51; K41 Cornell LR notes | Terbit: [Naskah](ch03-01b-pratt-lr-recovery.md) |
| CTE03.08 | SLR/LR(1), LALR dan konflik | K39 L3/L3b actual; K41 LR notes; original LALR counterexample | Terbit: [Naskah](ch03-01b-pratt-lr-recovery.md) |
| CTE03.09 | Parser recovery, diagnostics dan source span | K39 L4 pp59–63; K40 LangImpl02 and original spans/recovery | Terbit: [Naskah](ch03-01b-pratt-lr-recovery.md) |
| CTE03.10 | Parser generator vs hand-written dan test | K39 L3/L4; K41 LR/topdown; original Python test | Terbit: [Naskah](ch03-01b-pratt-lr-recovery.md) |
| CTE04.01 | AST, concrete syntax tree dan source span | K39 L5 PDF pp34–62, L6 slides10–23; K41 Cornell 2022 semantic notes | Terbit: [Naskah](ch04-01a-names-types.md) |
| CTE04.02 | Symbol table, scope, binding dan shadowing | K39 L6 slides10–23; K41 semantic | Terbit: [Naskah](ch04-01a-names-types.md) |
| CTE04.03 | Name resolution dan lexical environment | K39 L6 slides29–36; K41 semantic | Terbit: [Naskah](ch04-01a-names-types.md) |
| CTE04.04 | Type checking, typing judgment dan error | K39 L6 slides45–59; K41 typesystems | Terbit: [Naskah](ch04-01a-names-types.md) |
| CTE04.05 | Implicit conversion, coercion dan overload boundary | K39 L6 slides14–19,35–43; K41 typesystems | Terbit: [Naskah](ch04-01b-semantic-flow.md) |
| CTE04.06 | Definite assignment, control transfer dan semantic constraints | K39 L6 slides35–43,45–59; K41 semantic; definite assignment model | Terbit: [Naskah](ch04-01b-semantic-flow.md) |
| CTE04.07 | Typed AST, diagnostic dan recovery | K39 L6 slides45–59; K41 typesystems; diagnostic recovery | Terbit: [Naskah](ch04-01b-semantic-flow.md) |
| CTE04.08 | Semantic checker tests dan contract | K39 L6; K41 semantics; marked checker | Terbit: [Naskah](ch04-01b-semantic-flow.md) |
| CTE05.01 | Intermediate representation, tree IR dan three-address code | K39 L5/L7 actual intermediate formats; K40 LangRef and tutorial | Terbit: [Naskah](ch05-01a-ir-lowering.md) |
| CTE05.02 | Basic block, leader dan terminator | K39 L5/L7 actual basic block; K41 cflow | Terbit: [Naskah](ch05-01a-ir-lowering.md) |
| CTE05.03 | Control-flow graph dan reachability | K39 L5/L7 actual control flow; K41 cflow | Terbit: [Naskah](ch05-01a-ir-lowering.md) |
| CTE05.04 | Lowering expression, branch, loop dan short-circuit | K39 L7/8 actual lowering; K40 LangRef | Terbit: [Naskah](ch05-01a-ir-lowering.md) |
| CTE05.05 | Calling convention boundary dan explicit effects | K39 L7/8 actual; K40 LangRef call/effects | Terbit: [Naskah](ch05-01a-ir-lowering.md) |
| CTE05.06 | Memory load/store, address dan alias | K40 LangRef memory; K39 L5/7; K41 alias boundary | Terbit: [Naskah](ch05-01b-memory-cfg-analysis.md) |
| CTE05.07 | IR verification, undefined/poison boundary | K40 pinned LangRef well-formedness/poison/undef; K41 verification | Terbit: [Naskah](ch05-01b-memory-cfg-analysis.md) |
| CTE05.08 | Dominator, immediate dominator dan dominance frontier | K41 Cornell reachdef static 2022, 2019 L26 pp1–4 and CS6120 lesson5 actual; strict DF | Terbit: [Naskah](ch05-01b-memory-cfg-analysis.md) |
| CTE05.09 | Natural loop, back edge dan reducibility | K41 Cornell 2019 L26 pp1–4 actual natural loop/irreducibility | Terbit: [Naskah](ch05-01b-memory-cfg-analysis.md) |
| CTE05.10 | CFG transformation dan preservation | K41 cflow/reachdef, K40 LangRef; original deletion-reachability tests | Terbit: [Naskah](ch05-01b-memory-cfg-analysis.md) |
| CTE06.01 | SSA, definition-use chain dan single assignment | K42 Cytron et al pp452–455, K41 Reachdef; K40 LangRef SSA | Terbit: [Naskah](ch06-01a-ssa-construction.md) |
| CTE06.02 | Phi node dan edge semantics | K40 pinned LangRef phi edge semantics; K42 Cytron | Terbit: [Naskah](ch06-01a-ssa-construction.md) |
| CTE06.03 | Dominance frontier dan penempatan phi | K42 Cytron pp465–466,470–473; K41 Reachdef strict dominance | Terbit: [Naskah](ch06-01a-ssa-construction.md) |
| CTE06.04 | Rename dengan dominator tree | K42 Cytron pp470–473; K39 L10; original renaming | Terbit: [Naskah](ch06-01a-ssa-construction.md) |
| CTE06.05 | Pruned SSA, liveness dan critical edge | K40 pinned PromoteMemoryToRegister ComputeLiveInBlocks/IDF; K42 | Terbit: [Naskah](ch06-01b-ssa-promotion-verification.md) |
| CTE06.06 | Mem2reg, promotable alloca dan batas | K40 actual Mem2Reg/PromoteMemoryToRegister predicate; original IR test | Terbit: [Naskah](ch06-01b-ssa-promotion-verification.md) |
| CTE06.07 | Out-of-SSA, parallel copy dan cycle breaking | K40 pinned SSA/phi; original parallel-copy cycle model | Terbit: [Naskah](ch06-01b-ssa-promotion-verification.md) |
| CTE06.08 | SSA invariants dan verifier examples | K40 pinned Verifier source duplicate-edge check; actual LangRef; marked tests | Terbit: [Naskah](ch06-01b-ssa-promotion-verification.md) |
| CTE07.01 | LLVM module, function, basic block dan types | K40 pinned LangRef module/function/basic block/types | Terbit: [Naskah](ch07-01a-llvm-values-semantics.md) |
| CTE07.02 | LLVM integer, poison, undef, freeze dan flags | K40 pinned LangRef poison/undef/freeze/integer flags | Terbit: [Naskah](ch07-01a-llvm-values-semantics.md) |
| CTE07.03 | Opaque pointer, alloca, load/store dan GEP | K40 pinned LangRef opaque pointer, getelementptr/alloca/load/store | Terbit: [Naskah](ch07-01a-llvm-values-semantics.md) |
| CTE07.04 | Arithmetic, comparison, branch, select dan PHI | K40 pinned LangRef arithmetic/icmp/br/select/phi | Terbit: [Naskah](ch07-01a-llvm-values-semantics.md) |
| CTE07.05 | Call, calling convention, attributes dan linkage | K40 pinned LangRef call/calling convention/attrs/linkage | Terbit: [Naskah](ch07-01a-llvm-values-semantics.md) |
| CTE07.06 | DataLayout, target triple dan address spaces | K40 pinned LangRef DataLayout, target triple, address space | Terbit: [Naskah](ch07-01b-llvm-target-toolchain-tests.md) |
| CTE07.07 | Intrinsic, metadata dan debug information | K40 pinned LangRef intrinsics/metadata, SourceLevelDebugging.rst actual | Terbit: [Naskah](ch07-01b-llvm-target-toolchain-tests.md) |
| CTE07.08 | Bitcode, textual IR, llvm-as/dis dan verifier | K40 pinned llvm-as/dis, verifier, FileCheck/lit actual | Terbit: [Naskah](ch07-01b-llvm-target-toolchain-tests.md) |
| CTE07.09 | Clang IR lowering dan correct use of opt/llc | K40 pinned Clang/llc/opt/NewPM documentation actual | Terbit: [Naskah](ch07-01b-llvm-target-toolchain-tests.md) |
| CTE07.10 | IR semantics differential tests dan regression | K40 LangRef actual, complete 65,536 i8-pair loop marked test | Terbit: [Naskah](ch07-01b-llvm-target-toolchain-tests.md) |
| CTE08.01 | Dataflow facts, transfer function dan meet/join | K39 L10/11–12 actual; K41 Cornell dataflow | Terbit: [Naskah](ch08-01a-dataflow-sets.md) |
| CTE08.02 | Lattice, partial order dan finite-height convergence | K39 L11–12 partial order/lattice; K41 dataflow | Terbit: [Naskah](ch08-01a-dataflow-sets.md) |
| CTE08.03 | Forward reaching definitions dan gen/kill | K39 L10/11–12 reaching definitions; K41 dataflow | Terbit: [Naskah](ch08-01a-dataflow-sets.md) |
| CTE08.04 | Backward liveness dan use/def | K39 L10/11–12 liveness; K41 livevar | Terbit: [Naskah](ch08-01a-dataflow-sets.md) |
| CTE08.05 | Available expressions dan anticipability | K39 L10/11–12 available expressions; anticipability | Terbit: [Naskah](ch08-01a-dataflow-sets.md) |
| CTE08.06 | Constant propagation, lattice TOP/BOTTOM dan executable edge | K39 L10/L11–12; K40 pinned SCCPSolver actual | Terbit: [Naskah](ch08-01b-global-dataflow.md) |
| CTE08.07 | Worklist, monotonicity dan fixed point | K39 L11–12; K41 dataflow worklist | Terbit: [Naskah](ch08-01b-global-dataflow.md) |
| CTE08.08 | Must vs may, intersection/union dan soundness | K39 L10/L11–12; must/may | Terbit: [Naskah](ch08-01b-global-dataflow.md) |
| CTE08.09 | Alias analysis, memory effects dan interprocedural boundary | K40 pinned AliasAnalysis/MemorySSA/LangRef actual | Terbit: [Naskah](ch08-01b-global-dataflow.md) |
| CTE08.10 | Dataflow verification dan counterexample | K39 L10/11–12; original worklist/SCCP marker | Terbit: [Naskah](ch08-01b-global-dataflow.md) |
| CTE09.01 | Optimization legality, as-if dan observable behavior | K39 L9/L10 actual; K40 pinned LangRef semantics | Terbit: [Naskah](ch09-01a-scalar-optimizations.md) |
| CTE09.02 | Constant folding/propagation dan algebraic simplification | K39 L9/L10; K40 Passes | Terbit: [Naskah](ch09-01a-scalar-optimizations.md) |
| CTE09.03 | Dead code elimination dan dead store boundary | K39 L9/L10; K40 LangRef/Passes DCE/DSE | Terbit: [Naskah](ch09-01a-scalar-optimizations.md) |
| CTE09.04 | CSE/GVN dan dominance | K39 L9/L10; K40 Passes GVN and dominance | Terbit: [Naskah](ch09-01a-scalar-optimizations.md) |
| CTE09.05 | Copy propagation, CFG simplification dan jump threading | K40 pinned Passes CFG/copy/jump-threading; model | Terbit: [Naskah](ch09-01a-scalar-optimizations.md) |
| CTE09.06 | LICM, loop preheader dan speculation | K39 L13/14/15/18 actual; K41 cflow; K40 Passes | Terbit: [Naskah](ch09-01b-loop-interprocedural.md) |
| CTE09.07 | Loop induction, strength reduction dan canonicalization | K39 L14/15 actual induction; K40 Passes | Terbit: [Naskah](ch09-01b-loop-interprocedural.md) |
| CTE09.08 | Loop unroll, vectorization dan cost model | K39 L13/14/15/18 actual; K40 Passes vectorization/unroll | Terbit: [Naskah](ch09-01b-loop-interprocedural.md) |
| CTE09.09 | Inlining, interprocedural summaries dan LTO | K40 pinned Passes inlining/LTO; K39 L9 | Terbit: [Naskah](ch09-01b-loop-interprocedural.md) |
| CTE09.10 | Optimization pipeline, phase order dan differential verification | K40 pinned Passes; original Python unroll test | Terbit: [Naskah](ch09-01b-loop-interprocedural.md) |
| CTE10.01 | Instruction selection, pattern matching dan legalization | K40 pinned CodeGenerator, GlobalISel, WritingAnLLVMBackend; K41 tiling | Terbit: [Naskah](ch10-01a-selection-register-allocation.md) |
| CTE10.02 | DAG/tree covering dan dynamic programming | K41 Cornell tiling; K40 CodeGenerator; original tree DP | Terbit: [Naskah](ch10-01a-selection-register-allocation.md) |
| CTE10.03 | Machine IR, register class dan target description | K40 pinned CodeGenerator, GlobalISel, WritingAnLLVMBackend | Terbit: [Naskah](ch10-01a-selection-register-allocation.md) |
| CTE10.04 | Register allocation, interference graph dan coloring | K41 liveness/regalloc; K39 Project5 actual; K40 CodeGenerator | Terbit: [Naskah](ch10-01a-selection-register-allocation.md) |
| CTE10.05 | Linear scan, spill/reload dan coalescing | K41 regalloc, K40 CodeGenerator; linear scan model | Terbit: [Naskah](ch10-01a-selection-register-allocation.md) |
| CTE10.06 | Instruction scheduling, dependence dan latency model | K39 MIT L13 pp9–25; K40 CodeGenerator; marked scheduling | Terbit: [Naskah](ch10-01b-scheduling-abi-emission.md) |
| CTE10.07 | ABI lowering, stack frame dan calling convention | K41 actual Calling Conventions; K40 CodeGenerator | Terbit: [Naskah](ch10-01b-scheduling-abi-emission.md) |
| CTE10.08 | Assembly, MC layer, object format dan relocation | K40 pinned CodeGenerator/WritingBackend; original relocation model | Terbit: [Naskah](ch10-01b-scheduling-abi-emission.md) |
| CTE10.09 | Target backend testing dan correctness boundary | K40 pinned TestingGuide; K39 L13; target correctness caveat | Terbit: [Naskah](ch10-01b-scheduling-abi-emission.md) |
| CTE11.01 | Struktur repository LLVM dan commit pin | K40 pinned release tag/repo; actual GettingStarted | Terbit: [Naskah](ch11-01a-llvm-workbench.md) |
| CTE11.02 | LLVMContext, Module, Value dan IRBuilder concepts | K40 pinned tutorial IRBuilder, Module, Value | Terbit: [Naskah](ch11-01a-llvm-workbench.md) |
| CTE11.03 | Analysis/pass manager, preserved analyses dan invalidation | K40 pinned NewPassManager actual preserved analyses | Terbit: [Naskah](ch11-01a-llvm-workbench.md) |
| CTE11.04 | Build LLVM, CMake/Ninja, target selection dan assertions | K40 GettingStarted/CMake docs actual | Terbit: [Naskah](ch11-01a-llvm-workbench.md) |
| CTE11.05 | llvm-as/dis, opt, llc dan Clang diagnostics | K40 CommandGuide llvm-as/dis,opt,llc,Clang | Terbit: [Naskah](ch11-01a-llvm-workbench.md) |
| CTE11.06 | lit/FileCheck, regression test dan verifier | K40 TestingGuide/lit/FileCheck actual | Terbit: [Naskah](ch11-01b-llvm-testing-contribution.md) |
| CTE11.07 | Bug reproduction, minimalization dan differential diagnosis | K40 TestingGuide/debugging; original bug minimalization | Terbit: [Naskah](ch11-01b-llvm-testing-contribution.md) |
| CTE11.08 | Contribution workflow, review, formatting dan AI disclosure | K43 official LLVM contribution/AI policy actual current | Terbit: [Naskah](ch11-01b-llvm-testing-contribution.md) |
| CTE11.09 | Cross-target, codegen test dan reproducible CI | K40 TestingGuide actual cross-target tests; K43 workflow | Terbit: [Naskah](ch11-01b-llvm-testing-contribution.md) |
| CTE12.01 | Kontrak bahasa dan oracle semantik | K39 L2–L7 actual via chapters; K40 LangRef arithmetic; MiniExpr spec original | Terbit: [Naskah](ch12-01a-miniexpr-compiler.md) |
| CTE12.02 | Lexer, parser, AST, folding dan code emission | K40 LangRef actual; original MiniExpr generates native-tested IR | Terbit: [Naskah](ch12-01a-miniexpr-compiler.md) |
| CTE12.03 | Validasi transformation dan negative regression | K40 LangRef flags; original regression and negative checks | Terbit: [Naskah](ch12-01a-miniexpr-compiler.md) |
| CTE12.04 | Membawa metode ini menuju LLVM upstream | K43 official LLVM contribution/AI policy; original method | Terbit: [Naskah](ch12-01a-miniexpr-compiler.md) |
| CTE12.05 | Evaluasi akhir Compiler Theory & Engineering | Synthesis CTE01–12, K39–K43 original evaluation | Terbit: [Naskah](ch12-01b-final-assessment.md) |

## Batas sumber dan praktik

K39 MIT6.035 S10 actual selected L1–18 dan Project5; K40 official LLVM 21.1.8 tag signed commit 2078da43e25a4623cab2d0d60decddf709aaea28, actual source/docs selected. HTML release 21.1.8 inaccessible, official Git source used. K41 actual Cornell CS4120 notes static 2019–2026 sections selected; K42 Cytron et al 1991 SSA paper actual selected pp452–455,465–466,470–473; K43 public current upstream contribution and AI Tool Use Policy actual. Dragon Book, Cooper/Torczon & Appel full textbooks inaccessible/not read. Batas K40 LLVM actual fixture execution Clang IR vs full upstream build/API/tool pass pipeline; no lit/FileCheck/opt run unless explicitly evidenced. LLVM policy: human review and authorship of PR description, AI disclosure, no AI fixing good-first-issue; cek ulang current upstream before action. PCO automata/CFG dan RDI graphs serta CSP systems prerequisites tidak dihitung ulang. Language design/VM/type systems lebih dalam domain berikutnya.
