# Peta cakupan C++ Basic to Wizard

**130/130 unit naskah; CPW-v1, 15 bab.** Peta mengacu N4950 versi C++23 working draft pinned dan primary sources aktual. Ini bukan klaim membaca penuh PPP3/Tour3/Meyers, seluruh standard library, C++26 atau C++29, maupun sertifikasi produksi. CPW tidak menghitung ulang C, compiler atau teori desain bahasa. Setiap unit punya bukti naskah dan audit. Gerbang executable C++20/23 sesuai marker dan versi compiler aktual.

| Bab | Total | Terbit | Sisa |
|---|---:|---:|---:|
| CPW01 — Kontrak C++ dan program pertama | 8 | 8 | 0 |
| CPW02 — Ekspresi, tipe dan konversi | 8 | 8 | 0 |
| CPW03 — Fungsi, referensi dan interface | 8 | 8 | 0 |
| CPW04 — Class, object lifetime dan value semantics | 10 | 10 | 0 |
| CPW05 — Ownership, RAII dan exception safety | 9 | 9 | 0 |
| CPW06 — Polimorfisme dan komposisi | 8 | 8 | 0 |
| CPW07 — Standard library, container dan ranges | 10 | 10 | 0 |
| CPW08 — Templates dan generic programming | 10 | 10 | 0 |
| CPW09 — Compile-time dan forwarding | 8 | 8 | 0 |
| CPW10 — Abstraksi nilai, error dan module | 8 | 8 | 0 |
| CPW11 — Concurrency dan memory model | 10 | 10 | 0 |
| CPW12 — Coroutine, runtime dan ABI | 9 | 9 | 0 |
| CPW13 — Data layout dan performance | 9 | 9 | 0 |
| CPW14 — Build, test dan engineering tools | 9 | 9 | 0 |
| CPW15 — Proyek registry dan evaluasi akhir | 6 | 6 | 0 |

## Audit per unit

| ID | Unit | Sumber aktual / pengembangan | Status |
|---|---|---|---|
| CPW01.01 | C dan C++ sebagai bahasa yang berbeda | K51 PPP3 Preface pp ix–x and Ch0 §§0.1–0.2 actual; K49 intro.scope | Terbit: [Naskah](ch01-01-cpp-contract-first-program.md) |
| CPW01.02 | Standar bahasa, implementasi dan versi | K49 intro.compliance.general and intro.abstract; N4951 version report; K51 PPP3 Preface; N5071 2026-12-15 current draft report and N5069 actual | Terbit: [Naskah](ch01-01-cpp-contract-first-program.md) |
| CPW01.03 | Program pertama, entry point dan namespace | K49 basic.start.main, narrow.stream.objects, basic.scope.namespace | Terbit: [Naskah](ch01-01-cpp-contract-first-program.md) |
| CPW01.04 | Deklarasi, tipe, nilai dan scope | K49 basic.def, basic.scope.block, basic.life | Terbit: [Naskah](ch01-01-cpp-contract-first-program.md) |
| CPW01.05 | Membaca teks dan menangani error input | K49 ios.iostate, istream.formatted.reqmts, istream.unformatted, narrow.stream.objects | Terbit: [Naskah](ch01-01-cpp-contract-first-program.md) |
| CPW01.06 | Percabangan, iterasi dan invariant | K49 stmt.if, stmt.for, stmt.ranged; original loop proof | Terbit: [Naskah](ch01-01-cpp-contract-first-program.md) |
| CPW01.07 | Undefined, unspecified dan implementation-defined behavior | K49 intro.abstract, intro.compliance.general | Terbit: [Naskah](ch01-01-cpp-contract-first-program.md) |
| CPW01.08 | Menulis, mengompilasi dan membuktikan program kecil | K49 basic.start.main, istream.formatted.reqmts; original invoice fixture | Terbit: [Naskah](ch01-01-cpp-contract-first-program.md) |
| CPW02.01 | Tipe fundamental dan tipe extended | K49 basic.fundamental, basic.types, conv.rank | Terbit: [Naskah](ch02-01a-expressions-types-conversions.md) |
| CPW02.02 | CV qualifier dan reference | K49 dcl.ref, dcl.type.cv, dcl.init.ref | Terbit: [Naskah](ch02-01a-expressions-types-conversions.md) |
| CPW02.03 | Kategori nilai | K49 basic.lval, expr.pre | Terbit: [Naskah](ch02-01a-expressions-types-conversions.md) |
| CPW02.04 | Inisialisasi dan narrowing | K49 dcl.init.general, dcl.init.list | Terbit: [Naskah](ch02-01a-expressions-types-conversions.md) |
| CPW02.05 | Operator dan precedence | K49 expr.pre, expr.call; K50 ES.23 | Terbit: [Naskah](ch02-01a-expressions-types-conversions.md) |
| CPW02.06 | Promosi dan konversi | K49 conv.prom, conv.integral, conv.fpint, expr.arith.conv; K50 ES.46/100 | Terbit: [Naskah](ch02-01a-expressions-types-conversions.md) |
| CPW02.07 | Dasar overload resolution | K49 over.match.viable, over.match.best | Terbit: [Naskah](ch02-01a-expressions-types-conversions.md) |
| CPW02.08 | Kontrol dan batas kesalahan | K49 stmt.select/stmt.iter, intro.abstract; K50 ES.20 | Terbit: [Naskah](ch02-01a-expressions-types-conversions.md) |
| CPW03.01 | Signature dan overload fungsi | K49 dcl.fct, dcl.fct.default, expr.call | Terbit: [Naskah](ch03-01a-functions-reference-interfaces.md) |
| CPW03.02 | Pass by value, reference dan const reference | K49 dcl.ref, dcl.init.ref; K50 F.16/18 | Terbit: [Naskah](ch03-01a-functions-reference-interfaces.md) |
| CPW03.03 | Forwarding dan rvalue reference | K49 forward, temp.deduct.call; K50 F.19 | Terbit: [Naskah](ch03-01a-functions-reference-interfaces.md) |
| CPW03.04 | Return dan lifetime reference | K49 basic.life, class.temporary; K50 F.43 | Terbit: [Naskah](ch03-01a-functions-reference-interfaces.md) |
| CPW03.05 | Lambda capture | K49 expr.prim.lambda.closure, expr.prim.lambda.capture; K50 F.53/54 | Terbit: [Naskah](ch03-01a-functions-reference-interfaces.md) |
| CPW03.06 | Function object | K49 func.wrap.func, func.wrap.move | Terbit: [Naskah](ch03-01a-functions-reference-interfaces.md) |
| CPW03.07 | Optional dan expected | K49 optional.observe, expected.object.obs (C++23) | Terbit: [Naskah](ch03-01a-functions-reference-interfaces.md) |
| CPW03.08 | Precondition, postcondition dan noexcept | K49 except.spec; K50 F.16/18/19 | Terbit: [Naskah](ch03-01a-functions-reference-interfaces.md) |
| CPW04.01 | Class dan invariant objek | K49 class.ctor.general; K50 C.41 | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.02 | Constructor dan urutan inisialisasi | K49 class.base.init; K50 C.47 | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.03 | Destructor dan RAII | K49 class.dtor, except.ctor | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.04 | Lifetime dan storage duration | K49 basic.life, basic.stc | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.05 | Copy semantics | K49 class.copy.ctor, class.copy.assign; K50 C.20/21 | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.06 | Move semantics | K49 class.copy.ctor, lib-intro moved-from, unique.ptr.single.ctor; K50 C.64/66 | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.07 | Rule of zero dan rule of five | K49 class.copy.ctor, class.copy.assign, class.dtor; K50 C.20/21 | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.08 | Generasi special member functions | K49 class.default.ctor, dcl.fct.def.default/delete | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.09 | Copy elision | K49 class.copy.elision, stmt.return | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW04.10 | Temporary lifetime dan dangling | K49 basic.life, class.temporary, dcl.init.ref | Terbit: [Naskah](ch04-01a-class-object-lifetime.md) |
| CPW05.01 | RAII dan siklus hidup resource | K49 memory.tex, except.ctor; K50 R.1 | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW05.02 | Unique ownership dengan unique_ptr | K49 unique.ptr.single.ctor/dtor/modifiers; K50 R.23 | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW05.03 | Shared ownership dengan shared_ptr | K49 util.smartptr.shared.general/dest | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW05.04 | Weak_ptr dan siklus kepemilikan | K49 util.smartptr.weak.obs; K50 R.24 | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW05.05 | Pinjaman dan view yang tidak memiliki resource | K49 basic.life; K50 R.3/ownership | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW05.06 | Deleter dan pengelola resource khusus | K49 unique.ptr.single.dtor/modifiers | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW05.07 | Jaminan exception safety | K49 except.ctor, except.spec, except.terminate; K50 C.35/36 | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW05.08 | Kepemilikan dalam bentuk API | K49 unique.ptr, shared_ptr; K50 R.20/R.23/24 | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW05.09 | Kegagalan alokasi dan cleanup parsial | K49 allocator.members, except.ctor; K51 Tour3 §12.7 pp167–168 | Terbit: [Naskah](ch05-01a-ownership-raii.md) |
| CPW06.01 | Enkapsulasi dan representasi | K49 class.access; K50 C.2 | Terbit: [Naskah](ch06-01a-polymorphism.md) |
| CPW06.02 | Virtual dispatch dan tipe dinamis | K49 class.virtual, class.derived | Terbit: [Naskah](ch06-01a-polymorphism.md) |
| CPW06.03 | Antarmuka abstrak | K49 class.abstract | Terbit: [Naskah](ch06-01a-polymorphism.md) |
| CPW06.04 | Override, final dan penghancuran polimorfik | K49 class.virtual, class.dtor, expr.delete; K50 C.35/C.127 | Terbit: [Naskah](ch06-01a-polymorphism.md) |
| CPW06.05 | Object slicing | K49 class.copy.ctor; K50 C.145 | Terbit: [Naskah](ch06-01a-polymorphism.md) |
| CPW06.06 | Multiple inheritance dan diamond | K49 class.mi, class.base.init | Terbit: [Naskah](ch06-01a-polymorphism.md) |
| CPW06.07 | Polimorfisme statis | K49 expr.prim.req, templates.tex | Terbit: [Naskah](ch06-01a-polymorphism.md) |
| CPW06.08 | Komposisi dan substitusi Liskov | K49 class.derived; K50 guidelines; K51 Tour3 §12.2.1; original contracts | Terbit: [Naskah](ch06-01a-polymorphism.md) |
| CPW07.01 | Iterator, sentinel dan model range | K49 iterators.tex iterator requirements, ranges | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.02 | Vector dan string | K49 containers.tex vector and string requirements; K51 Tour3 Ch12 sample | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.03 | Deque dan list | K49 deque/list requirements | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.04 | Map, set dan relasi urutan | K49 associative.reqmts | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.05 | Unordered container dan hash | K49 unord.req | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.06 | Stack, queue dan priority_queue | K49 container adaptors | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.07 | Invalidasi dan kompleksitas | K49 vector.capacity/modifiers, container requirements | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.08 | Algoritma generik dan sorting | K49 algorithms.tex sorting/requirements | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.09 | Ranges, projection dan lazy views | K49 ranges.tex views/projections | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW07.10 | Span, string_view dan kontrak lifetime | K49 views/span and string.view | Terbit: [Naskah](ch07-01a-stl.md) |
| CPW08.01 | Function template | K49 temp.param, temp.deduct | Terbit: [Naskah](ch08-01a-template-deduction.md) |
| CPW08.02 | Class template | K49 temp.class, temp.param | Terbit: [Naskah](ch08-01a-template-deduction.md) |
| CPW08.03 | Deduksi argumen template | K49 temp.deduct.call | Terbit: [Naskah](ch08-01a-template-deduction.md) |
| CPW08.04 | Specialization | K49 temp.spec, temp.class.spec | Terbit: [Naskah](ch08-01a-template-deduction.md) |
| CPW08.05 | Non-type template parameter | K49 temp.param, temp.arg.nontype | Terbit: [Naskah](ch08-01a-template-deduction.md) |
| CPW08.06 | Parameter pack dan fold expression | K49 temp.variadic, expr.prim.fold | Terbit: [Naskah](ch08-01b-template-lookup-constraints.md) |
| CPW08.07 | Dependent name dan two-phase lookup | K49 temp.res.general, temp.dep, temp.dep.candidate | Terbit: [Naskah](ch08-01b-template-lookup-constraints.md) |
| CPW08.08 | Instansiasi dan ODR | K49 temp.inst, temp.explicit, basic.def.odr | Terbit: [Naskah](ch08-01b-template-lookup-constraints.md) |
| CPW08.09 | SFINAE | K49 temp.deduct.general | Terbit: [Naskah](ch08-01b-template-lookup-constraints.md) |
| CPW08.10 | Concepts dan requires | K49 temp.constr, temp.concept, expr.prim.req; K50 T.10/T.20 | Terbit: [Naskah](ch08-01b-template-lookup-constraints.md) |
| CPW09.01 | Constexpr, consteval dan constinit | K49 dcl.constexpr, dcl.constinit, expr.const | Terbit: [Naskah](ch09-01a-compiletime-forwarding.md) |
| CPW09.02 | Type traits | K49 meta type traits; K50 templates guidance | Terbit: [Naskah](ch09-01a-compiletime-forwarding.md) |
| CPW09.03 | If constexpr | K49 stmt.if constexpr | Terbit: [Naskah](ch09-01a-compiletime-forwarding.md) |
| CPW09.04 | Tag dispatch | K49 overload/deduction; original tag dispatch | Terbit: [Naskah](ch09-01a-compiletime-forwarding.md) |
| CPW09.05 | Perfect forwarding dan reference collapsing | K49 temp.deduct.call, dcl.ref, forward | Terbit: [Naskah](ch09-01a-compiletime-forwarding.md) |
| CPW09.06 | Forwarding constructor dan hijacking | K49 temp.deduct.call, class.copy.ctor; original forwarding guard | Terbit: [Naskah](ch09-01a-compiletime-forwarding.md) |
| CPW09.07 | Constrained overload dan partial ordering | K49 temp.constr, temp.func.order | Terbit: [Naskah](ch09-01a-compiletime-forwarding.md) |
| CPW09.08 | CRTP, policy dan type erasure | K49 temp, class.derived, func.wrap; original design comparison | Terbit: [Naskah](ch09-01a-compiletime-forwarding.md) |
| CPW10.01 | Pair, tuple dan structured binding | K49 utilities pair/tuple, dcl.struct.bind | Terbit: [Naskah](ch10-01a-modern-values-resources-modules.md) |
| CPW10.02 | Optional | K49 optional | Terbit: [Naskah](ch10-01a-modern-values-resources-modules.md) |
| CPW10.03 | Variant dan visitation | K49 variant and visitation | Terbit: [Naskah](ch10-01a-modern-values-resources-modules.md) |
| CPW10.04 | Expected C++23 | K49 expected (C++23) | Terbit: [Naskah](ch10-01a-modern-values-resources-modules.md) |
| CPW10.05 | Error code | K49 diagnostics/error_code | Terbit: [Naskah](ch10-01a-modern-values-resources-modules.md) |
| CPW10.06 | Allocation dan polymorphic memory resources | K49 memory PMR and memory_resource | Terbit: [Naskah](ch10-01a-modern-values-resources-modules.md) |
| CPW10.07 | Type-erased function wrapper | K49 func.wrap.func/move | Terbit: [Naskah](ch10-01a-modern-values-resources-modules.md) |
| CPW10.08 | Modul, unit terjemahan dan dukungan build | K49 module.unit/module.import; exact support limitation | Terbit: [Naskah](ch10-01a-modern-values-resources-modules.md) |
| CPW11.01 | Execution thread dan task | K49 thread.thread.member; K50 CP.2–4 | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.02 | std::jthread dan stop_token | K49 thread.jthread.cons/mem/stop, thread.stoptoken.intro | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.03 | Mutex, lock dan RAII | K49 thread.mutex.requirements; K50 CP.20–26 | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.04 | Condition variable dan predicate | K49 thread.condition.condvar; K50 CP.42 | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.05 | Data race dan happens-before | K49 intro.multithread, basic.tex | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.06 | Atomic dan read-modify-write | K49 atomics.order/lockfree | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.07 | Memory order dan acquire-release | K49 atomics.order, intro.multithread | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.08 | Relaxed counter dan publikasi | K49 atomics.order, atomics.wait | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.09 | Future, promise dan kebijakan async | K49 futures.promise, futures.async | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW11.10 | Bounded queue, protokol dan teardown | K49 thread.condition.condvar, jthread; K50 CP.42–44/50; original bounded queue | Terbit: [Naskah](ch11-01a-concurrency.md) |
| CPW12.01 | Coroutine, promise dan handle | K49 dcl.fct.def.coroutine, coroutine.traits | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW12.02 | Suspend, resume dan masa hidup state | K49 coroutine.handle.resumption/promise | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW12.03 | Awaiter, penjadwalan dan pembatalan | K49 expr.await; K50 CP.51–53 | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW12.04 | Generator dan co_yield | K49 expr.yield; original generator | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW12.05 | Pengangkutan exception | K49 dcl.fct.def.coroutine, exception transport | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW12.06 | Allocator, PMR dan monotonic resource | K49 mem.res.class, mem.poly.allocator.class, mem.res.monotonic.buffer | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW12.07 | Alignment, object storage dan placement new | K49 basic.align/basic.life, new.delete.placement | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW12.08 | Dynamic library dan batas ABI | K52 Microsoft official CRT DLL boundary; K49 dcl.link | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW12.09 | C ABI, FFI dan ownership | K49 dcl.link; original same-TU C boundary, not DLL | Terbit: [Naskah](ch12-01a-runtime-coroutine.md) |
| CPW13.01 | Array of Structures dan Structure of Arrays | K49 basic.types.general, containers; K50 Per.16–19 | Terbit: [Naskah](ch13-01a-data-layout.md) |
| CPW13.02 | Alignment, padding dan object layout | K49 basic.align, class.mem.general, class.prop | Terbit: [Naskah](ch13-01a-data-layout.md) |
| CPW13.03 | Locality, cache dan pengukuran | K49 containers, class layout; K50 Per.1–7 | Terbit: [Naskah](ch13-01a-data-layout.md) |
| CPW13.04 | False sharing dan partitioning kerja | K49 intro.multithread; K50 Per.16–19; original partition work | Terbit: [Naskah](ch13-01a-data-layout.md) |
| CPW13.05 | Copy, move, biaya dan value semantics | K49 class.copy.ctor, class.copy.elision, lib-intro; K50 C.61/64–66 | Terbit: [Naskah](ch13-01a-data-layout.md) |
| CPW13.06 | Allocation, polymorphic memory resource dan profiling | K49 memory_resource/allocator; K50 Per and K52 profiler scope | Terbit: [Naskah](ch13-01b-allocation-vectorization-benchmark.md) |
| CPW13.07 | SIMD, autovectorization dan optimization report | K52 GCC/Clang official vectorization docs; original model | Terbit: [Naskah](ch13-01b-allocation-vectorization-benchmark.md) |
| CPW13.08 | Undefined behavior, aliasing dan representasi objek C++ | K49 basic.types, basic.life, expr; K50 ES | Terbit: [Naskah](ch13-01b-allocation-vectorization-benchmark.md) |
| CPW13.09 | Benchmark design dan efek optimizer | K50 Per.1–7; K52 compiler optimization documentation; original benchmark design | Terbit: [Naskah](ch13-01b-allocation-vectorization-benchmark.md) |
| CPW14.01 | Separate compilation, header, module dan ODR | K49 basic.def.odr, basic.link, modules | Terbit: [Naskah](ch14-01a-build-abi-diagnostics.md) |
| CPW14.02 | CMake target interface | K52 CMake target docs actual | Terbit: [Naskah](ch14-01a-build-abi-diagnostics.md) |
| CPW14.03 | ABI, library visibility dan versioning | K49 dcl.link; K52 ABI/visibility docs actual | Terbit: [Naskah](ch14-01a-build-abi-diagnostics.md) |
| CPW14.04 | Warnings dan static checks | K52 compiler warning/static analysis docs actual | Terbit: [Naskah](ch14-01a-build-abi-diagnostics.md) |
| CPW14.05 | Debugger dan lifetime bugs | K52 debugger/lifetime docs actual; K49 basic.life | Terbit: [Naskah](ch14-01a-build-abi-diagnostics.md) |
| CPW14.06 | Sanitizer scope | K52 sanitizer official docs actual | Terbit: [Naskah](ch14-01b-testing-benchmark-review.md) |
| CPW14.07 | Unit test, property test dan fuzz test | K52 fuzz/test diagnostics actual; original test strategy | Terbit: [Naskah](ch14-01b-testing-benchmark-review.md) |
| CPW14.08 | Reproducible benchmark | K50 Per.1–7; original reproducible benchmark protocol | Terbit: [Naskah](ch14-01b-testing-benchmark-review.md) |
| CPW14.09 | Code review dan API contracts | K50 I/F/C/R/CP; original review checklist | Terbit: [Naskah](ch14-01b-testing-benchmark-review.md) |
| CPW15.01 | Kontrak domain dan invariant | K49 basic.life, optional; original handle contract | Terbit: [Naskah](ch15-01a-capstone-asset-registry.md) |
| CPW15.02 | Desain tipe dan ownership RAII | K49 class.copy.ctor, optional; K50 C.20/R.1 | Terbit: [Naskah](ch15-01a-capstone-asset-registry.md) |
| CPW15.03 | Algoritma publikasi dan exception safety | K49 vector.capacity/modifiers, optional; original transactional design | Terbit: [Naskah](ch15-01a-capstone-asset-registry.md) |
| CPW15.04 | Program lengkap dan uji identitas | K49 optional, vector.modifiers; original C++ fixture | Terbit: [Naskah](ch15-01a-capstone-asset-registry.md) |
| CPW15.05 | Analisis biaya, batas dan tindak lanjut | K49 vector.capacity, complexity; K50 performance guidance, original limits | Terbit: [Naskah](ch15-01a-capstone-asset-registry.md) |
| CPW15.06 | Evaluasi integratif dan gerbang penguasaan | Integrative CPW01–CPW15.05 original 65 questions and four cases | Terbit: [Naskah](ch15-02-final-assessment.md) |

[Daftar bab](README.md) · [Register sumber](../../REFERENCES.md). Tidak ada klaim seluruh hardware, ABI, library, sanitizers, performance atau produksi hanya dari model dan uji finite.
