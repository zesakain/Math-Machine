# Cakupan From Transistor to Computer Architecture

**TCA-v1: 101/101 unit dalam 12 bab.** Peta kompetensi dibekukan berdasarkan bagian sumber primer yang benar-benar diperiksa. Semua unit memiliki naskah dan pembahasan. Cakupan tidak sama dengan eksekusi hardware, kepatuhan ISA lengkap, desain manufaktur atau seluruh buku komersial.

| Bab | Unit | Naskah | Sisa |
|---|---:|---:|---:|
| TCA01 — Besaran fisik dan abstraksi digital | 8 | 8 | 0 |
| TCA02 — Transistor, CMOS dan energi | 10 | 10 | 0 |
| TCA03 — Logika kombinasi dan koneksi | 8 | 8 | 0 |
| TCA04 — ALU dan aritmetika rangkaian | 9 | 9 | 0 |
| TCA05 — Logika sekuensial dan FSM | 9 | 9 | 0 |
| TCA06 — Memori fisik dan hierarki | 8 | 8 | 0 |
| TCA07 — ISA dan instruction encoding | 10 | 10 | 0 |
| TCA08 — CPU, datapath dan kendali | 8 | 8 | 0 |
| TCA09 — Pipeline dan performance | 10 | 10 | 0 |
| TCA10 — Cache dan koherensi | 9 | 9 | 0 |
| TCA11 — Sistem I/O, privilege dan concurrency | 8 | 8 | 0 |
| TCA12 — Komputer kecil dan evaluasi akhir | 4 | 4 | 0 |

| Unit | Kompetensi | Sumber dan locator | Bukti |
|---|---|---|---|
| TCA01.01 | Muatan, arus, tegangan dan referensi | K29 L2 digital voltage representation; L3 model arus dan referensi; derivasi satuan orisinal | Terbit: [Naskah](ch01-01a-physical-signals.md) |
| TCA01.02 | Resistansi, rangkaian dan neraca arus | K29 L2–L3 IR drop, resistance; derivasi KCL/KVL dan resistor ideal | Terbit: [Naskah](ch01-01a-physical-signals.md) |
| TCA01.03 | Kapasitansi, energi dan waktu RC | K29 L3 actual RC model; L8 energy integral; derivasi ODE dan energi | Terbit: [Naskah](ch01-01a-physical-signals.md) |
| TCA01.04 | Sinyal kontinu, noise dan regenerasi | K29 L2 actual analog error accumulation, digital abstraction | Terbit: [Naskah](ch01-01a-physical-signals.md) |
| TCA01.05 | Ambang input/output dan daerah tak terjamin | K29 L2 actual four thresholds and forbidden zone | Terbit: [Naskah](ch01-01b-digital-abstraction.md) |
| TCA01.06 | Noise margin dan komposisi regeneratif | K29 L2 actual noise margins dan regeneration | Terbit: [Naskah](ch01-01b-digital-abstraction.md) |
| TCA01.07 | Voltage transfer characteristic dan gain | K29 L2 actual VTC and gain | Terbit: [Naskah](ch01-01b-digital-abstraction.md) |
| TCA01.08 | Abstraksi gerbang, model timing dan batas fisik | K29 L2 static discipline, acyclic composition; L3 propagation bounds | Terbit: [Naskah](ch01-01b-digital-abstraction.md) |
| TCA02.01 | Semikonduktor, doping dan terminal MOSFET | K29 L3 MOSFET terminal/substrate; K32 L8 pp2–4 | Terbit: [Naskah](ch02-01a-cmos-gates.md) |
| TCA02.02 | VGS, tegangan threshold dan wilayah operasi | K32 L8 pp8–14, L9 pp2–5,8 actual square-law and pinch-off; K29 L3 qualitative | Terbit: [Naskah](ch02-01a-cmos-gates.md) |
| TCA02.03 | nMOS, pMOS dan model sakelar | K29 L3 actual NMOS/PMOS switch model, pullup/down | Terbit: [Naskah](ch02-01a-cmos-gates.md) |
| TCA02.04 | Inverter CMOS dan jaringan komplementer | K29 L3 actual CMOS inverter complementary | Terbit: [Naskah](ch02-01a-cmos-gates.md) |
| TCA02.05 | NAND, NOR dan dualitas seri-paralel | K29 L3 actual NAND/NOR duality | Terbit: [Naskah](ch02-01a-cmos-gates.md) |
| TCA02.06 | Gerbang kompleks, AOI/OAI dan batas topologi | K29 L3 actual series-parallel complex gate and inverting functions | Terbit: [Naskah](ch02-01b-cmos-timing-power.md) |
| TCA02.07 | Kapasitansi beban, sizing dan delay gerbang | K29 L3 actual RC, load and transistor sizing; derivasi RC | Terbit: [Naskah](ch02-01b-cmos-timing-power.md) |
| TCA02.08 | Switching energy dan daya dinamis | K29 L8 slides2–5 actual energy and dynamic power, unit correction | Terbit: [Naskah](ch02-01b-cmos-timing-power.md) |
| TCA02.09 | Leakage, short-circuit dan pengurangan aktivitas | K29 L8 slides2–6 actual leakage, power transitions, isolation | Terbit: [Naskah](ch02-01b-cmos-timing-power.md) |
| TCA02.10 | Layout, teknologi dan tingkat verifikasi | K29 L3 actual device geometry, layer and historical scaling; L8 tradeoff; verification enrichment | Terbit: [Naskah](ch02-01b-cmos-timing-power.md) |
| TCA03.01 | Spesifikasi kombinasi, port dan acyclic netlist | K29 L2 static/DAG, L4 slides1–7; K30 Project1 | Terbit: [Naskah](ch03-01a-combinational-routing.md) |
| TCA03.02 | Multiplexer, demultiplexer dan dekoder | K29 L4 slides21–28; K30 Project1 | Terbit: [Naskah](ch03-01a-combinational-routing.md) |
| TCA03.03 | Encoder, priority encoder dan valid | K29 L4; MIT6.004 S09 tutor04 P3 actual; priority/valid derivation | Terbit: [Naskah](ch03-01a-combinational-routing.md) |
| TCA03.04 | Bus, tri-state dan konflik driver | K29 L4; MIT6.004 S09 tutor11 solutions P1A–B actual | Terbit: [Naskah](ch03-01a-combinational-routing.md) |
| TCA03.05 | Hierarki modul dan fan-out | K29 L4 slides5,8–20 actual; K30 Project1 | Terbit: [Naskah](ch03-01b-combinational-timing.md) |
| TCA03.06 | Jalur kritis, propagation dan contamination delay | K29 L3 slides13–19, L4 slides5,8–20; L8 slide10 | Terbit: [Naskah](ch03-01b-combinational-timing.md) |
| TCA03.07 | Hazard, glitch dan batas timing | K29 L3 slides13–19 lenience; L4 slides8–20 | Terbit: [Naskah](ch03-01b-combinational-timing.md) |
| TCA03.08 | HDL struktural dan verifikasi truth table | K30 Project1 contract; K29 L4 hierarchy; executable JS model | Terbit: [Naskah](ch03-01b-combinational-timing.md) |
| TCA04.01 | Half-adder dan full-adder sebagai rangkaian | K29 L4 slides25–26; K30 Project2 linked Ch2 §§2.2.1,2.3–4 pp32–39 | Terbit: [Naskah](ch04-01a-adders-shifters.md) |
| TCA04.02 | Ripple-carry dan waktu tunda | K29 L8 slides7–15; K30 Ch2 pp32–39 | Terbit: [Naskah](ch04-01a-adders-shifters.md) |
| TCA04.03 | Carry lookahead dan prefix | K29 L8 slides7–15; prefix derivation | Terbit: [Naskah](ch04-01a-adders-shifters.md) |
| TCA04.04 | Adder/subtractor, pemilihan operasi dan flag | K29 L4/L8; K30 Ch2 §§2.2.1,2.3–4 pp32–39 | Terbit: [Naskah](ch04-01a-adders-shifters.md) |
| TCA04.05 | Shifter, comparator dan zero detection | MIT6.004 S09 Lab3 pp6–9 actual; K29 L8 | Terbit: [Naskah](ch04-01a-adders-shifters.md) |
| TCA04.06 | ALU berlebar N dan dekode kontrol | K29 L8 slides1–6,16–22; K30 Project2 linked Ch2 §2.2.2, §§2.3–5 pp35–40 | Terbit: [Naskah](ch04-01b-alu-multiply-divide.md) |
| TCA04.07 | Perkalian shift-and-add dan signed hasil penuh | K29 L8 slides16–22; K30 Ch2 pp35–40 | Terbit: [Naskah](ch04-01b-alu-multiply-divide.md) |
| TCA04.08 | Pembagian restoring dan batas | UCSD CSE140 S03 §2.1 division p4 actual; restoring invariant orisinal; K29 L8 | Terbit: [Naskah](ch04-01b-alu-multiply-divide.md) |
| TCA04.09 | Trade-off area, latency, throughput dan pipeline | K29 L8 slides1–6,16–22; K30 Project2 | Terbit: [Naskah](ch04-01b-alu-multiply-divide.md) |
| TCA05.01 | Umpan balik, bistabilitas dan penyimpanan bit | K29 L5.1 actual; K30 Ch3 §§3.1–3.2/3.4 pp41–55 | Terbit: [Naskah](ch05-01a-storage-timing.md) |
| TCA05.02 | SR latch dan keadaan terlarang | K29 L5.1; K30 Ch3 pp41–55; original SR NOR/NAND derivation | Terbit: [Naskah](ch05-01a-storage-timing.md) |
| TCA05.03 | D latch, enable dan transparansi | K29 L5.1 actual D latch | Terbit: [Naskah](ch05-01a-storage-timing.md) |
| TCA05.04 | D flip-flop, edge dan register | K29 L5.1; K30 Project3 Ch3 pp41–55 | Terbit: [Naskah](ch05-01a-storage-timing.md) |
| TCA05.05 | Setup, hold dan batas clock | K29 L5.1 setup/hold; original skew/minmax inequalities | Terbit: [Naskah](ch05-01a-storage-timing.md) |
| TCA05.06 | Metastabilitas dan sinkronisasi lintas clock | K29 L5–6; Altera Handbook Ch11 pp11–4–11–6 actual CDC | Terbit: [Naskah](ch05-01b-cdc-fsm.md) |
| TCA05.07 | Reset sinkron/asinkron dan enable | AMD UG1387 2022.2 reset release actual; K29 L6.1 | Terbit: [Naskah](ch05-01b-cdc-fsm.md) |
| TCA05.08 | Counter, shift register dan register file | K30 Ch3 pp48–52; K29 L13.1 port excerpt | Terbit: [Naskah](ch05-01b-cdc-fsm.md) |
| TCA05.09 | Datapath sekuensial dan kendali FSM | K29 L6.1 actual; K30 Ch3; FSM accumulator proof | Terbit: [Naskah](ch05-01b-cdc-fsm.md) |
| TCA06.01 | Address, data, read/write dan decoder memori | K30 Ch3 §§3.1–3.3 pp43–52; K29 L14.1 memory organization | Terbit: [Naskah](ch06-01a-memory-array.md) |
| TCA06.02 | Register array, RAM hierarki dan port | K30 Ch3 §§3.1–3.3 pp43–52; K29 L14.1 | Terbit: [Naskah](ch06-01a-memory-array.md) |
| TCA06.03 | SRAM cell dan operasi bitline | K29 L14.1 actual SRAM and bitline | Terbit: [Naskah](ch06-01a-memory-array.md) |
| TCA06.04 | DRAM cell, refresh dan row buffer | K29 L14.1 actual DRAM, row buffer; charge-sharing derivation | Terbit: [Naskah](ch06-01a-memory-array.md) |
| TCA06.05 | ROM, flash dan persistensi | K29 L4.1 ROM, L14.1 flash/HDD; Micron technical brief p2 and Choosing Right NAND actual | Terbit: [Naskah](ch06-01b-memory-hierarchy.md) |
| TCA06.06 | Kapasitas, organisasi bank dan alignment | K30 Ch3 §§3.1–3.3 pp43–52; bank/alignment derivation; K29 L14.1 | Terbit: [Naskah](ch06-01b-memory-hierarchy.md) |
| TCA06.07 | Latensi memori, bandwidth dan burst | K29 L7.1 throughput, L14.1 row accesses; burst model orisinal | Terbit: [Naskah](ch06-01b-memory-hierarchy.md) |
| TCA06.08 | Hierarki register, cache, RAM dan penyimpanan | K29 L14/L16 actual hierarchical memory | Terbit: [Naskah](ch06-01b-memory-hierarchy.md) |
| TCA07.01 | ISA, arsitektur dan mikroarsitektur | K19 RV32I v2.1 §§1.1–1.4; K29 L9.1/13.1; K30 Project4/5 | Terbit: [Naskah](ch07-01a-isa-encoding.md) |
| TCA07.02 | Stored program, PC dan register RV32I | K19 RV32I §1.1; K29 L9.1 | Terbit: [Naskah](ch07-01a-isa-encoding.md) |
| TCA07.03 | Format R, I, S, B, U dan J | K19 RV32I §§1.2–1.3 | Terbit: [Naskah](ch07-01a-isa-encoding.md) |
| TCA07.04 | Encode/decode immediate dan instruksi ilegal | K19 RV32I §§1.2–1.3,1.5; original encoder | Terbit: [Naskah](ch07-01a-isa-encoding.md) |
| TCA07.05 | Arithmetic, logical dan compare instructions | K19 RV32I §1.4 | Terbit: [Naskah](ch07-01a-isa-encoding.md) |
| TCA07.06 | Load/store, byte addressing dan alignment | K19 RV32I §1.6 | Terbit: [Naskah](ch07-01b-memory-control-abi.md) |
| TCA07.07 | Branch, JAL/JALR dan control flow | K19 RV32I §1.5 | Terbit: [Naskah](ch07-01b-memory-control-abi.md) |
| TCA07.08 | Pseudoinstruction, assembler dan ABI boundary | K31 RISC-V ELF psABI v1.0 tag74936a9; K30 Project4 | Terbit: [Naskah](ch07-01b-memory-control-abi.md) |
| TCA07.09 | RV64, M dan ekstensi opsional | K19 RV64I §§3.1–3.3, M/Zmmul §§12.1–3 | Terbit: [Naskah](ch07-01b-memory-control-abi.md) |
| TCA07.10 | Kontrak trap, FENCE dan batas execution environment | K19 RV32I §§1.7–1.9, execution environment | Terbit: [Naskah](ch07-01b-memory-control-abi.md) |
| TCA08.01 | Siklus fetch-decode-execute dan state arsitektural | K29 L13.1 slides4–16,29–30; K19 RV32I §§1.1–1.6; K30 Project5 | Terbit: [Naskah](ch08-01a-datapath-control.md) |
| TCA08.02 | Datapath register file, immediate dan ALU | K29 L13.1 slides4–16; K19 RV32I §§1.1–1.4 | Terbit: [Naskah](ch08-01a-datapath-control.md) |
| TCA08.03 | Control unit dan truth table sinyal | K29 L13.1 actual control; K19 RV32I | Terbit: [Naskah](ch08-01a-datapath-control.md) |
| TCA08.04 | Load/store dan multiplexing writeback | K29 L13.1 actual load/store mux; K19 RV32I §1.6 | Terbit: [Naskah](ch08-01a-datapath-control.md) |
| TCA08.05 | Branch, next-PC dan invalid instruction | K29 L13.1; K19 RV32I §§1.2,1.5 | Terbit: [Naskah](ch08-01b-timing-verification.md) |
| TCA08.06 | Single-cycle critical path dan clock | K29 L13.1 critical path; original timing model | Terbit: [Naskah](ch08-01b-timing-verification.md) |
| TCA08.07 | Multi-cycle controller dan resource reuse | K29 L13.1 slides1–4,6–8,17–30; model multi-cycle orisinal | Terbit: [Naskah](ch08-01b-timing-verification.md) |
| TCA08.08 | Trace program, invariant x0 dan differential test | K19 RV32I §§1.1–1.6; tested original JS subset | Terbit: [Naskah](ch08-01b-timing-verification.md) |
| TCA09.01 | Waktu CPU, instruction count, CPI dan frequency | K29 L15.1/L21.1; K19 RV32I §1.1; CPU time model | Terbit: [Naskah](ch09-01a-pipeline-foundations.md) |
| TCA09.02 | Pipelining, latency dan throughput | K29 L15.1 actual pipeline timing | Terbit: [Naskah](ch09-01a-pipeline-foundations.md) |
| TCA09.03 | Lima tahap IF-ID-EX-MEM-WB dan register pipeline | K29 L15.1 actual stages; EX-forward model distinct from Beta | Terbit: [Naskah](ch09-01a-pipeline-foundations.md) |
| TCA09.04 | Structural hazard dan resource conflict | K29 L15.1 resource conflict | Terbit: [Naskah](ch09-01a-pipeline-foundations.md) |
| TCA09.05 | RAW dependence, forwarding dan interlock | K29 L15.1 data hazard; L21.1 dependence | Terbit: [Naskah](ch09-01a-pipeline-foundations.md) |
| TCA09.06 | Load-use hazard, stall dan bubble | K29 L15.1 load-to-use; one-stall model separate from Beta | Terbit: [Naskah](ch09-01b-pipeline-hazards.md) |
| TCA09.07 | Control hazard, flush dan branch prediction | K29 L15.1 control hazard and speculation; predictor model | Terbit: [Naskah](ch09-01b-pipeline-hazards.md) |
| TCA09.08 | Precise architectural effects dan exception boundary | K29 L15.1 exception and retirement, K19 M §12.2 | Terbit: [Naskah](ch09-01b-pipeline-hazards.md) |
| TCA09.09 | Superscalar, out-of-order dan retirement | K29 L21.1 actual OoO, ROB and renaming | Terbit: [Naskah](ch09-01b-pipeline-hazards.md) |
| TCA09.10 | Amdahl, CPI model dan batas benchmark | K29 L15/L21 actual CPI model, Amdahl derivation | Terbit: [Naskah](ch09-01b-pipeline-hazards.md) |
| TCA10.01 | Locality dan cache line | K29 L14.1 actual locality/cache line | Terbit: [Naskah](ch10-01a-cache-mapping.md) |
| TCA10.02 | Direct-mapped, index, tag dan offset | K29 L14.1 actual DM; worksheet14.3 | Terbit: [Naskah](ch10-01a-cache-mapping.md) |
| TCA10.03 | Set associative dan replacement | K29 L14.1 actual associativity/replacement | Terbit: [Naskah](ch10-01a-cache-mapping.md) |
| TCA10.04 | Hit/miss, compulsory/capacity/conflict | K29 L14.1 actual cache miss classes, FA-LRU baseline | Terbit: [Naskah](ch10-01a-cache-mapping.md) |
| TCA10.05 | Write-through/back, allocate dan dirty | K29 L14.1 actual write policy, worksheet14.3 | Terbit: [Naskah](ch10-01a-cache-mapping.md) |
| TCA10.06 | AMAT dan multilevel cache | K29 L14.1 actual AMAT and hierarchy | Terbit: [Naskah](ch10-01b-cache-hierarchy-coherence.md) |
| TCA10.07 | Data layout, stride, blocking dan false sharing | K29 L14/L21 actual locality/coherence; stride/blocking test | Terbit: [Naskah](ch10-01b-cache-hierarchy-coherence.md) |
| TCA10.08 | Coherence MESI sebagai model dan consistency | K29 L21.1 actual MESI; K19 RVWMO Ch16, RV32I §1.7 | Terbit: [Naskah](ch10-01b-cache-hierarchy-coherence.md) |
| TCA10.09 | Prefetch, TLB dan batas performance counters | K29 L14/L16; K19 Zicntr/Zihpm §§7.1–7.2 | Terbit: [Naskah](ch10-01b-cache-hierarchy-coherence.md) |
| TCA11.01 | Bus, interconnect dan memory-mapped I/O | K29 L18/L20 actual devices/interconnect; K19 RV32I | Terbit: [Naskah](ch11-01-system-io.md) |
| TCA11.02 | Polling, interrupt dan exception | K29 L18; K19 privileged Machine trap | Terbit: [Naskah](ch11-01-system-io.md) |
| TCA11.03 | DMA dan ownership buffer | K29 L20; Linux6.1 DMA official docs actual | Terbit: [Naskah](ch11-01-system-io.md) |
| TCA11.04 | Privilege, trap vector dan context boundary | K29 L17/L18; K19 Machine/Supervisor 20240411; K31 ABI boundary | Terbit: [Naskah](ch11-01-system-io.md) |
| TCA11.05 | Virtual address, page table dan TLB | K29 L16; K19 Supervisor satp/SFENCE.VMA | Terbit: [Naskah](ch11-01-system-io.md) |
| TCA11.06 | Atomic read-modify-write dan memory ordering | K29 L19; K19 A extension/RVWMO | Terbit: [Naskah](ch11-01-system-io.md) |
| TCA11.07 | Multicore, SIMD dan accelerator overview | K29 L21 parallel; K19 optional ISA/vector overview | Terbit: [Naskah](ch11-01-system-io.md) |
| TCA11.08 | Debug, simulation, formal verification dan hardware test | K29 L18–20; formal/system test original distinctions | Terbit: [Naskah](ch11-01-system-io.md) |
| TCA12.01 | Komputer kecil: kontrak ISA dan state diagram | K30 Project4/5 actual; K29 sequential lecture; original MM8 model | Terbit: [Naskah](ch12-01-integrated-computer.md) |
| TCA12.02 | Program dalam ROM, input output dan trace | K30 Project4/5 actual; K29 L18/L16; original MM8 trace | Terbit: [Naskah](ch12-01-integrated-computer.md) |
| TCA12.03 | Verifikasi end-to-end dan diagnosis kegagalan | K30 Project5 unit/integration; K19 RV32I comparison; JS oracle | Terbit: [Naskah](ch12-01-integrated-computer.md) |
| TCA12.04 | Evaluasi akhir From Transistor to Computer Architecture | Synthesis TCA01–12 actual source locators; original 60 questions and four cases | Terbit: [Naskah](ch12-01-integrated-computer.md) |

## Batas cakupan dan sumber

K29 MIT6.004 S17 actual L2–L9, L13–L21 pada bagian sesuai locator. L11/12 compiler/procedures disimpan untuk domain C/compiler berikutnya; topik logika abstrak RDI tidak dihitung ulang. K30 Nand2Tetris Project1–5 actual, linked Ch2 dan Ch3 actual pada locator; Project1 linked Ch1, Project4/5 linked Ch4/5 PDF tidak dapat diakses. Tidak mengklaim seluruh textbook, seluruh HDL suite, assembler atau Tetris selesai. K19 pinned RISC-V 20240411 dan K31 psABI v1.0 untuk subset yang dibahas; contoh JS bukan konformansi ISA, analog, FPGA atau chip. K32 MIT6.012 S09 source actual L8/9 pada locator. K18 Petzold 2000 scan tidak tersedia teks lengkap; Weste/Harris CMOS 4e, Harris/Harris DDCA RISC-V dan Patterson/Hennessy COD RISC-V 2e tidak dibaca penuh. Angka daya/clock/cache adalah contoh model, bukan angka perangkat nyata. Semua 942 matematika, 129 PCO dan 129 RDI tetap terpisah.
