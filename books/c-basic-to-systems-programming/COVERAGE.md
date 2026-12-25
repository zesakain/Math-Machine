# Cakupan C Basic to Systems Programming

**CSP-v1: 119/119 unit dalam 13 bab.** Peta kurikulum dibekukan dengan locator aktual dan batas akses. Setiap unit telah mempunyai naskah, pembahasan dan bukti cakupan. Code test aktual terpisah pada CI untuk 41 contoh lengkap bertanda; contoh ilustrasi, fitur C23 tanpa pengujian dan pengukuran yang belum dijalankan tidak boleh diklaim runtime.

| Bab | Unit | Naskah | Sisa |
|---|---:|---:|---:|
| CSP01 — Program pertama dan kontrak C | 8 | 8 | 0 |
| CSP02 — Tipe, nilai dan konversi | 10 | 10 | 0 |
| CSP03 — Ekspresi, kontrol dan validasi | 8 | 8 | 0 |
| CSP04 — Fungsi, array dan string | 9 | 9 | 0 |
| CSP05 — Pointer, objek dan memori | 10 | 10 | 0 |
| CSP06 — Aggregate, generic dan resource | 10 | 10 | 0 |
| CSP07 — Toolchain, linking dan pengujian | 9 | 9 | 0 |
| CSP08 — ABI, optimisasi dan profiling | 9 | 9 | 0 |
| CSP09 — Algoritma dan struktur data | 11 | 11 | 0 |
| CSP10 — OS, process dan virtual memory | 10 | 10 | 0 |
| CSP11 — File, storage, I/O dan IPC | 10 | 10 | 0 |
| CSP12 — Thread, concurrency dan atomic | 10 | 10 | 0 |
| CSP13 — Proyek integratif dan evaluasi akhir | 5 | 5 | 0 |

| Unit | Kompetensi | Sumber dan locator | Bukti |
|---|---|---|---|
| CSP01.01 | Program, bahasa sumber dan implementasi C | K23 N3096 §5.1.2; K33 official C23 page; Ritchie history actual Bell Labs | Terbit: [Naskah](ch01-01a-first-program.md) |
| CSP01.02 | Source file, compiler, executable dan proses | K23 N3096 §5.1.1.2; K36 GCC flags; illustrative toolchain | Terbit: [Naskah](ch01-01a-first-program.md) |
| CSP01.03 | main, header, statement dan return | K23 N3096 §§5.1.2.2.1–3,7.2,7.23.6.1; marked C17 example | Terbit: [Naskah](ch01-01a-first-program.md) |
| CSP01.04 | Token, identifier, literal dan struktur sintaks | K23 N3096 §6.4 actual; K33 Ch2 public intro | Terbit: [Naskah](ch01-01a-first-program.md) |
| CSP01.05 | Objek, nilai, deklarasi dan assignment | K23 N3096 §§6.2.4–5,6.5.16,6.7.10; K33 Ch2 public intro | Terbit: [Naskah](ch01-01b-state-validation.md) |
| CSP01.06 | Format output, tipe argumen dan status I/O | K23 N3096 §7.23.6.1/5; output contract | Terbit: [Naskah](ch01-01b-state-validation.md) |
| CSP01.07 | Spesifikasi, assertion dan invariant pertama | K23 N3096 §7.2; original invariant and test | Terbit: [Naskah](ch01-01b-state-validation.md) |
| CSP01.08 | Diagnostik, undefined dan pengujian yang jujur | K23 N3096 §§3,5.1.1.3,5.1.2.3; actual draf | Terbit: [Naskah](ch01-01b-state-validation.md) |
| CSP02.01 | Sistem tipe, domain nilai dan operasi yang sah | K23 N3096 §6.2.5; types | Terbit: [Naskah](ch02-01a-integer-types.md) |
| CSP02.02 | Byte C, CHAR_BIT, sizeof dan alignment | K23 N3096 §§5.2.4.2.1,6.2.8,6.5.3.4; marked implementation observation | Terbit: [Naskah](ch02-01a-integer-types.md) |
| CSP02.03 | signed, unsigned dan batas limits.h | K23 N3096 §§6.2.5–6.2.6.2,5.2.4.2.1; N1570 historical sign baseline | Terbit: [Naskah](ch02-01a-integer-types.md) |
| CSP02.04 | Tipe exact-width, least-width dan size_t | K23 N3096 §7.22.1–5 pp315–318; C17 stdint/inttypes | Terbit: [Naskah](ch02-01a-integer-types.md) |
| CSP02.05 | Integer constants, basis dan suffix | K23 N3096 §6.4.4.1 actual; K33 C23 author page | Terbit: [Naskah](ch02-01a-integer-types.md) |
| CSP02.06 | Floating types, representasi dan batas float.h | K23 N3096 §§5.2.4.2.2,6.2.5; RDI03 prerequisite | Terbit: [Naskah](ch02-01b-floating-char-conversions.md) |
| CSP02.07 | char, byte, encoding dan string literal | K23 N3096 §§6.2.5,6.4.4.4,6.4.5; K33 library notes Unicode | Terbit: [Naskah](ch02-01b-floating-char-conversions.md) |
| CSP02.08 | Boolean, kondisi dan perbandingan | K23 N3096 §6.3.1.2; bool change C23; C17 marked test | Terbit: [Naskah](ch02-01b-floating-char-conversions.md) |
| CSP02.09 | const, initialization dan representasi nilai | K23 N3096 §§6.7.3,6.7.10; K33 author official summary | Terbit: [Naskah](ch02-01b-floating-char-conversions.md) |
| CSP02.10 | Konversi eksplisit, unit pengukuran dan kontrak numerik | K23 N3096 §§6.3.1.4–5,6.5.4; original unit conversion | Terbit: [Naskah](ch02-01b-floating-char-conversions.md) |
| CSP03.01 | Ekspresi, operator dan precedence | K23 N3096 §6.5 actual; K33 Ch3/4 public intro | Terbit: [Naskah](ch03-01a-expressions-checked-arithmetic.md) |
| CSP03.02 | Konversi implisit, promotions dan usual arithmetic conversions | K23 N3096 §6.3.1 actual; N1570 baseline | Terbit: [Naskah](ch03-01a-expressions-checked-arithmetic.md) |
| CSP03.03 | Short-circuit, sequencing dan unsequenced behavior | K23 N3096 §6.5 actual; sequencing and logical operators | Terbit: [Naskah](ch03-01a-expressions-checked-arithmetic.md) |
| CSP03.04 | Checked arithmetic dan validasi overflow | K23 N3096 §7.20.1 and §6.5 actual; checked helper original | Terbit: [Naskah](ch03-01a-expressions-checked-arithmetic.md) |
| CSP03.05 | if/else, switch dan fallthrough | K23 N3096 §6.8.4; K33 Ch3 public intro | Terbit: [Naskah](ch03-01b-control-input-parsing.md) |
| CSP03.06 | Loop, break, continue dan invariant | K23 N3096 §6.8.5–6; loop proof | Terbit: [Naskah](ch03-01b-control-input-parsing.md) |
| CSP03.07 | Nested loop, early return dan goto cleanup | K23 N3096 §6.8.2–6; cleanup pattern original | Terbit: [Naskah](ch03-01b-control-input-parsing.md) |
| CSP03.08 | Input parsing, batas dan kontrak kesalahan | K23 N3096 §§7.23.7.1–2,7.24.1.7; parser fixture | Terbit: [Naskah](ch03-01b-control-input-parsing.md) |
| CSP04.01 | Deklarasi, definisi dan prototype fungsi | K23 N3096 §§6.7.6,6.9.1; N1570 §6.7.6.3; K33 Ch7 intro | Terbit: [Naskah](ch04-01a-functions-arrays.md) |
| CSP04.02 | Pass-by-value, parameter dan return | K23 N3096 §6.5.2.2,6.9.1; pass-by-value | Terbit: [Naskah](ch04-01a-functions-arrays.md) |
| CSP04.03 | Scope, linkage dan recursion | K23 N3096 §§6.2.1–4,6.9.1; recursion | Terbit: [Naskah](ch04-01a-functions-arrays.md) |
| CSP04.04 | Array, indexing dan batas | K23 N3096 §§6.3.2.1,6.5.2.1,6.7.6 | Terbit: [Naskah](ch04-01a-functions-arrays.md) |
| CSP04.05 | Array parameter, length dan multidimensional array | K23 N3096 §§6.3.2.1,6.7.6; N1570 baseline | Terbit: [Naskah](ch04-01a-functions-arrays.md) |
| CSP04.06 | C string, terminator dan length | K23 N3096 §7.26.2–4,7.26.6.4; K33 Ch6/7 intro | Terbit: [Naskah](ch04-01b-strings-api-contract.md) |
| CSP04.07 | String parsing, copying dan capacity | K23 N3096 §§7.26.2–4,7.23.6.5; parsed bounded string | Terbit: [Naskah](ch04-01b-strings-api-contract.md) |
| CSP04.08 | Struct awal, output parameter dan API contract | K23 N3096 §6.7.2.1 and string functions; original contract | Terbit: [Naskah](ch04-01b-strings-api-contract.md) |
| CSP04.09 | Test kasus batas dan decomposition fungsi | K23 N3096 §7.2/7.26; independent boundary fixture | Terbit: [Naskah](ch04-01b-strings-api-contract.md) |
| CSP05.01 | Objek, alamat, pointer dan null pointer | K23 N3096 §§6.2.4,6.3.2.1–4; K33 Ch11/12 intro | Terbit: [Naskah](ch05-01a-pointers-lifetime.md) |
| CSP05.02 | Pointer arithmetic, one-past dan perbandingan | K23 N3096 §§6.5.6/8/9; pointer arithmetic | Terbit: [Naskah](ch05-01a-pointers-lifetime.md) |
| CSP05.03 | Array decay, pointer to array dan pointer-to-pointer | K23 N3096 §§6.3.2.1,6.5.2,6.7.6 | Terbit: [Naskah](ch05-01a-pointers-lifetime.md) |
| CSP05.04 | Const, volatile, restrict dan akses | K23 N3096 §6.7.3 qualifiers; restrict | Terbit: [Naskah](ch05-01a-pointers-lifetime.md) |
| CSP05.05 | Lifetime, storage duration dan dangling | K23 N3096 §6.2.4 lifetime | Terbit: [Naskah](ch05-01a-pointers-lifetime.md) |
| CSP05.06 | malloc/calloc/realloc/free dan ownership | K23 N3096 §7.24.3 actual; K33 Ch12 intro | Terbit: [Naskah](ch05-01b-allocation-safety.md) |
| CSP05.07 | Alignment, padding, object representation dan effective type | K23 N3096 §§6.2.6/8,6.5 p6–7 effective type | Terbit: [Naskah](ch05-01b-allocation-safety.md) |
| CSP05.08 | Aliasing, memcpy, union dan batas type punning | K23 N3096 §§6.5 p6–7,7.26.2.1–3 | Terbit: [Naskah](ch05-01b-allocation-safety.md) |
| CSP05.09 | Buffer bounds, size_t dan checked allocation | K23 N3096 §7.24.3,6.5; checked allocation fixture | Terbit: [Naskah](ch05-01b-allocation-safety.md) |
| CSP05.10 | Error path, cleanup dan failure atomicity | K23 N3096 §7.24.3; original failure atomicity | Terbit: [Naskah](ch05-01b-allocation-safety.md) |
| CSP06.01 | Struct dan layout kontrak | K23 N3096 §§6.7.2.1–2,6.5.2.3; aggregate layout | Terbit: [Naskah](ch06-01a-aggregates-handles.md) |
| CSP06.02 | Union, tag dan variant manual | K23 N3096 §§6.5.2.3,6.7.2.1; tagged variant original | Terbit: [Naskah](ch06-01a-aggregates-handles.md) |
| CSP06.03 | Enum, bit-field dan portabilitas | K23 N3096 §§6.7.2.1–2; C17 baseline N1570 | Terbit: [Naskah](ch06-01a-aggregates-handles.md) |
| CSP06.04 | Function pointer dan callback | K23 N3096 §§6.3.2.3,6.5.2.2; callback | Terbit: [Naskah](ch06-01a-aggregates-handles.md) |
| CSP06.05 | Opaque type, API handle dan ownership | K23 N3096 §6.7.2; opaque handle test | Terbit: [Naskah](ch06-01a-aggregates-handles.md) |
| CSP06.06 | Preprocessor macro, include guard dan evaluation | K23 N3096 §6.10.4 macro/repeated evaluation actual | Terbit: [Naskah](ch06-01b-generic-resource.md) |
| CSP06.07 | _Generic, static assert dan type-generic interface | K23 N3096 §§6.5.1.1,6.7.11 actual generic/static assertion | Terbit: [Naskah](ch06-01b-generic-resource.md) |
| CSP06.08 | C23 nullptr, typeof, auto, constexpr dan attribute | K23 N3096 §§6.7.9 auto,6.7.2.5 typeof,6.7.1 constexpr,6.3.2.3 nullptr; K33 official notes | Terbit: [Naskah](ch06-01b-generic-resource.md) |
| CSP06.09 | Flexible array member dan variable-length array | K23 N3096 §§6.7.6.2 VLA,6.7.2.1p20 FAM actual | Terbit: [Naskah](ch06-01b-generic-resource.md) |
| CSP06.10 | Resource lifecycle dan robust module boundary | K23 N3096 §§6.2.4,7.24.3; original module lifecycle | Terbit: [Naskah](ch06-01b-generic-resource.md) |
| CSP07.01 | Translation unit, preprocessing dan token | K23 N3096 §§5.1.1.2,6.10 actual; K36 GCC14.2 | Terbit: [Naskah](ch07-01a-translation-linking.md) |
| CSP07.02 | Object file, symbol dan relocation | K35 CSAPP Ch7 main-relo.d/main.c; K36 GNU binutils2.44 | Terbit: [Naskah](ch07-01a-translation-linking.md) |
| CSP07.03 | Linkage, tentative definition dan separate compilation | K23 N3096 §§6.2.2,6.9.2; C17 fixture | Terbit: [Naskah](ch07-01a-translation-linking.md) |
| CSP07.04 | Static library, shared library dan loader | K35 CSAPP Ch7 selected actual; K36 GNU ld/loader docs | Terbit: [Naskah](ch07-01a-translation-linking.md) |
| CSP07.05 | Build dependency, Make/CMake dan reproducibility | K36 GCC14.2/binutils2.44/CMake3.30 actual docs | Terbit: [Naskah](ch07-01a-translation-linking.md) |
| CSP07.06 | Compiler diagnostics, standard modes dan feature detection | K23 N3096 pp11/194/672; K36 GCC14.2 Diagnostics/Dialect, Clang18.1.8 | Terbit: [Naskah](ch07-01b-diagnostics-testing.md) |
| CSP07.07 | Debug info, debugger dan stack trace | K36 GCC14.2 debug docs, GDB current trace actual | Terbit: [Naskah](ch07-01b-diagnostics-testing.md) |
| CSP07.08 | Sanitizer, static analysis dan differential testing | K36 Clang18.1.8 ASan/UBSan/TSan and GCC14.2 analyzer actual | Terbit: [Naskah](ch07-01b-diagnostics-testing.md) |
| CSP07.09 | Unit/integration test, assert dan contract | K23 N3096 §7.2; K35 CSAPP vec.c; original tests | Terbit: [Naskah](ch07-01b-diagnostics-testing.md) |
| CSP08.01 | Mapping C ke ISA dan as-if rule | K23 N3096 as-if and conversions; K19 RV32I; K36 GCC | Terbit: [Naskah](ch08-01a-isa-abi-layout.md) |
| CSP08.02 | Calling convention, register dan stack frame | K31 RISC-V psABI v1.0; x86-64 SysV pinned commit730c89b4 Scalar Types/Register Usage/Stack Frame | Terbit: [Naskah](ch08-01a-isa-abi-layout.md) |
| CSP08.03 | ABI, padding, alignment dan interoperability | K23 N3096 struct layout; K31 and x86-64 SysV pinned Parameter Passing | Terbit: [Naskah](ch08-01a-isa-abi-layout.md) |
| CSP08.04 | Assembly inspection dan signed/unsigned ops | K19 RV32I actual; K36 GCC/ABI; marked C17 semantic comparison | Terbit: [Naskah](ch08-01a-isa-abi-layout.md) |
| CSP08.05 | Cache locality, loop stride dan data layout | K35 CSAPP3e Ch6 mountain.c actual, Ch5 vec.c; K36 GCC14.2 | Terbit: [Naskah](ch08-01b-performance-verification.md) |
| CSP08.06 | Optimization, aliasing, inlining dan LTO | K23 N3096 §§5.1.2.3,6.7.3.1; K36 GCC14.2 optimize options/LTO actual | Terbit: [Naskah](ch08-01b-performance-verification.md) |
| CSP08.07 | Profiling, timer, warmup dan measurement bias | K23 N3096 §7.29.2.1 clock; K35 mountain.c actual; K36 kernel perf docs | Terbit: [Naskah](ch08-01b-performance-verification.md) |
| CSP08.08 | Defensive arithmetic, bounds dan portable bit manipulation | K23 N3096 §§6.3.1.1–3,6.5/.7; manual checked/rotate fixture | Terbit: [Naskah](ch08-01b-performance-verification.md) |
| CSP08.09 | Performance investigation dan reproducible benchmark | K33 Ch16 public intro; K35 mountain.c/vec.c; K36 GCC14.2 optimize options and Linux kernel perf docs | Terbit: [Naskah](ch08-01b-performance-verification.md) |
| CSP09.01 | Algorithm, invariant dan complexity by operation | K37 MIT6.006 L1–3 pp1–4/5; K23 original invariant | Terbit: [Naskah](ch09-01a-search-sort-vector.md) |
| CSP09.02 | Linear/binary search dan ordered range | K37 MIT6.006 L1–3; K23 §7.24.5.1–2 | Terbit: [Naskah](ch09-01a-search-sort-vector.md) |
| CSP09.03 | Selection, insertion dan merge sort | K37 MIT6.006 L1–3 actual sorting; K23 qsort/fixture | Terbit: [Naskah](ch09-01a-search-sort-vector.md) |
| CSP09.04 | Quicksort partition dan worst-case | K37 MIT6.046J S15 L6 pp3–6; quicksort threeway/randomization | Terbit: [Naskah](ch09-01a-search-sort-vector.md) |
| CSP09.05 | Dynamic array, amortized growth dan allocation | K37 MIT6.006 L1–3; K23 §§7.24.3.6–7 | Terbit: [Naskah](ch09-01a-search-sort-vector.md) |
| CSP09.06 | Linked list, stack dan queue | K37 MIT6.006 L2/4/6 actual; K23 allocation and lifetime | Terbit: [Naskah](ch09-01b-structures-graph.md) |
| CSP09.07 | Hash table, collision dan load factor | K37 MIT6.006 L8 actual hashing | Terbit: [Naskah](ch09-01b-structures-graph.md) |
| CSP09.08 | Binary search tree, heap dan priority queue | K37 MIT6.006 L4/6 actual trees and priority | Terbit: [Naskah](ch09-01b-structures-graph.md) |
| CSP09.09 | Graph representation, BFS dan DFS | K37 MIT6.006 L9–13 actual BFS/DFS | Terbit: [Naskah](ch09-01b-structures-graph.md) |
| CSP09.10 | Shortest path, topological sort dan complexity | K37 MIT6.006 L9–13 actual shortest paths and DAG | Terbit: [Naskah](ch09-01b-structures-graph.md) |
| CSP09.11 | Algorithm selection, testing dan error contract | K37 L1–13 selected; original independent tests | Terbit: [Naskah](ch09-01b-structures-graph.md) |
| CSP10.01 | OS, kernel, user mode dan system call | K34 OSTEP v1.10 Ch4 §§4.1–5, Ch6 §§6.1–3 | Terbit: [Naskah](ch10-01a-process-scheduling.md) |
| CSP10.02 | Process, state dan context switch | K34 Ch4 §§4.1–5,Ch6 §§6.1–3 | Terbit: [Naskah](ch10-01a-process-scheduling.md) |
| CSP10.03 | fork, exec/wait dan exit status | K34 Ch5 §§5.1–4; K38 Linux fork/execve/waitpid/_exit actual | Terbit: [Naskah](ch10-01a-process-scheduling.md) |
| CSP10.04 | Scheduling FIFO, SJF, STCF dan round robin | K34 Ch7 §§7.1–7.7 actual | Terbit: [Naskah](ch10-01a-process-scheduling.md) |
| CSP10.05 | MLFQ, priority, starvation dan fairness | K34 Ch8 §§8.1–6 actual | Terbit: [Naskah](ch10-01a-process-scheduling.md) |
| CSP10.06 | Virtual memory, address space dan protection | K34 Ch13,15 actual VM | Terbit: [Naskah](ch10-01b-memory-lifecycle.md) |
| CSP10.07 | Segmentation, paging dan TLB model | K34 Ch16,18,19 actual segmentation/paging/TLB | Terbit: [Naskah](ch10-01b-memory-lifecycle.md) |
| CSP10.08 | Demand paging, replacement dan swapping | K34 Ch21,22 actual replacement/swapping | Terbit: [Naskah](ch10-01b-memory-lifecycle.md) |
| CSP10.09 | mmap/munmap, copy-on-write dan allocator boundary | K34 Ch13/18/21; K38 Linux mmap/munmap actual | Terbit: [Naskah](ch10-01b-memory-lifecycle.md) |
| CSP10.10 | Signals, process lifecycle dan resource cleanup | K38 Linux sigaction/sigprocmask/fork/wait actual; K34 Ch5 | Terbit: [Naskah](ch10-01b-memory-lifecycle.md) |
| CSP11.01 | File descriptor, stream dan buffering | K23 N3096 §7.23; K34 Ch39/40 actual | Terbit: [Naskah](ch11-01a-file-storage.md) |
| CSP11.02 | open/read/write/close dan short I/O | K38 Linux man-pages6.20 open/read/write/close actual; K34 Ch39 | Terbit: [Naskah](ch11-01a-file-storage.md) |
| CSP11.03 | errno, EINTR, partial write dan cleanup | K38 Linux man-pages6.20 read/write/close actual EINTR boundary | Terbit: [Naskah](ch11-01a-file-storage.md) |
| CSP11.04 | Seek, metadata, directory dan permission | K38 Linux man-pages6.20 lseek; K34 Ch39 | Terbit: [Naskah](ch11-01a-file-storage.md) |
| CSP11.05 | File-system layout, inode dan persistence | K34 OSTEP Ch39/40 actual inode/filesystem | Terbit: [Naskah](ch11-01a-file-storage.md) |
| CSP11.06 | Cache, fsync, crash consistency dan atomic rename | K34 Ch42 actual; K38 Linux fsync/rename actual | Terbit: [Naskah](ch11-01b-durable-ipc-format.md) |
| CSP11.07 | Pipe, redirection dan bounded IPC | K38 Linux pipe actual; local fork/pipe fixture | Terbit: [Naskah](ch11-01b-durable-ipc-format.md) |
| CSP11.08 | TCP/UDP, socket API dan framing | K38 Linux man-pages6.20 tcp/udp actual; framing model | Terbit: [Naskah](ch11-01b-durable-ipc-format.md) |
| CSP11.09 | Robust serialization dan endian-safe I/O | K23 N3096 byte/stdio; original serialization fixture | Terbit: [Naskah](ch11-01b-durable-ipc-format.md) |
| CSP11.10 | Logging, diagnostics dan reproducible file-format tests | K34 storage chapters; original fixture/diagnostics | Terbit: [Naskah](ch11-01b-durable-ipc-format.md) |
| CSP12.01 | Thread, shared memory dan race | K34 OSTEP Ch26 actual; K23 N3096 §5.1.2.4 | Terbit: [Naskah](ch12-01a-thread-coordination.md) |
| CSP12.02 | Mutex, critical section dan invariant | K34 Ch28 actual; K23 threads/atomic contracts | Terbit: [Naskah](ch12-01a-thread-coordination.md) |
| CSP12.03 | Condition variable, predicate dan spurious wakeup | K34 Ch30 actual predicate | Terbit: [Naskah](ch12-01a-thread-coordination.md) |
| CSP12.04 | Semaphore, bounded buffer dan producer-consumer | K34 Ch31 actual semaphore | Terbit: [Naskah](ch12-01a-thread-coordination.md) |
| CSP12.05 | Deadlock, livelock dan lock order | K34 Ch32 actual deadlock | Terbit: [Naskah](ch12-01a-thread-coordination.md) |
| CSP12.06 | Atomic object, RMW dan data-race freedom | K23 N3096 §5.1.2.4 and stdatomic; K34 concurrency | Terbit: [Naskah](ch12-01b-memory-order-lifetime.md) |
| CSP12.07 | Memory ordering relaxed/acquire/release/seq_cst | K23 N3096 stdatomic actual memory order | Terbit: [Naskah](ch12-01b-memory-order-lifetime.md) |
| CSP12.08 | Happens-before, publication dan litmus model | K23 N3096 §5.1.2.4 actual happens-before | Terbit: [Naskah](ch12-01b-memory-order-lifetime.md) |
| CSP12.09 | Thread lifetime, cancellation dan ownership | K34 concurrency; K38 pthread lifecycle actual | Terbit: [Naskah](ch12-01b-memory-order-lifetime.md) |
| CSP12.10 | Concurrent testing, TSan limitation dan liveness | K36 Clang TSan docs; K34 Ch32; concurrency test boundary | Terbit: [Naskah](ch12-01b-memory-order-lifetime.md) |
| CSP13.01 | Spesifikasi format dan API yang dapat diaudit | K23 N3096 §§6.3.1.3,6.5,7.22; original 7-byte record format | Terbit: [Naskah](ch13-01a-record-library.md) |
| CSP13.02 | Implementasi C17, ownership dan kontrak kegagalan | K23 N3096 §§7.24.3,6.3.1.3; marked original C17 record library | Terbit: [Naskah](ch13-01a-record-library.md) |
| CSP13.03 | Berkas, buffering dan batas persistensi | K23 N3096 §7.23; K34 OSTEP Ch39 actual, original stream boundary test | Terbit: [Naskah](ch13-01a-record-library.md) |
| CSP13.04 | Concurrency, benchmark dan ledger pengujian | K34 OSTEP Ch26 actual, K35 selected official resources; original evidence ledger | Terbit: [Naskah](ch13-01a-record-library.md) |
| CSP13.05 | Evaluasi akhir C Basic hingga Systems Programming | Synthesized CSP01–13 actual locators K23,K33–K38; original evaluation | Terbit: [Naskah](ch13-01b-final-assessment.md) |

## Batas cakupan

K23 N3096 April 2023 draf C23 actual dan N1570 draf 2011; N2310 early C2x diff dari C17, N3220 early C2y sesudah C23. Bukan norma final ISO lengkap. K33 Modern C3 Gustedt author page dan public publisher introductions actual; HAL PDF penuh mengembalikan Access Denied. Tidak mengklaim membaca seluruh Modern C, K&R atau CLRS. K34 official OSTEP v1.10 actual bab terpilih, K35 CSAPP official selected code dan sample, bukan buku 3e penuh. K36 GCC14.2, Clang18.1.8, binutils2.44 dan pinned ABI docs serta GDB current actual; K37 MIT 6.006 S20 dan 6.046J S15 actual; K38 Linux man-pages6.20 dan selected POSIX yang benar-benar terbaca (Open Group tidak dapat dibuka pada beberapa bagian). Pengujian POSIX hanya runner Linux dalam temporary local environment; tidak mengklaim platform lain, full C23, hardware benchmark, crash consistency atau seluruh jadwal concurrency. Semua ledger matematika/PCO/RDI/TCA terpisah.
