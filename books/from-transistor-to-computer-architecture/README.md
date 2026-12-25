# From Transistor to Computer Architecture

Domain ketiga fase komputasi, setelah Principles of Computation dan RDI. TCA-v1 menghubungkan sinyal tegangan dengan MOSFET, gerbang, ALU, register, memori, ISA, datapath, pipeline, cache dan sistem I/O. Semua 101 unit mempunyai naskah dan pembahasan. Praktikum menggunakan model orisinal dan diuji bila memungkinkan; tidak mengklaim perangkat nyata telah dibangun.

## Naskah tersedia

- [Bab 1.1 A — Dari besaran fisik ke sinyal digital](ch01-01a-physical-signals.md): 4 unit.
- [Bab 1.1 B — Ambang tegangan, noise margin dan kontrak digital](ch01-01b-digital-abstraction.md): 4 unit.
- [Bab 2.1 A — MOSFET dan gerbang CMOS](ch02-01a-cmos-gates.md): 5 unit.
- [Bab 2.1 B — Gerbang kompleks, delay, energi dan implementasi](ch02-01b-cmos-timing-power.md): 5 unit.
- [Bab 3.1 A — Jalur data kombinasi dan pemilihan sinyal](ch03-01a-combinational-routing.md): 4 unit.
- [Bab 3.1 B — Komposisi modul, waktu tunda dan pengujian](ch03-01b-combinational-timing.md): 4 unit.
- [Bab 4.1 A — Rangkaian penjumlah, pembawa dan pembanding](ch04-01a-adders-shifters.md): 5 unit.
- [Bab 4.1 B — ALU, perkalian, pembagian dan trade-off](ch04-01b-alu-multiply-divide.md): 4 unit.
- [Bab 5.1 A — Penyimpanan keadaan dan waktu](ch05-01a-storage-timing.md): 5 unit.
- [Bab 5.1 B — Keadaan, sinkronisasi dan kendali](ch05-01b-cdc-fsm.md): 4 unit.
- [Bab 6.1 A — Memori beralamat dan sel penyimpanan](ch06-01a-memory-array.md): 4 unit.
- [Bab 6.1 B — Persistensi, organisasi dan kinerja memori](ch06-01b-memory-hierarchy.md): 4 unit.
- [Bab 7.1 A — Kontrak mesin dan format instruksi RV32I](ch07-01a-isa-encoding.md): 5 unit.
- [Bab 7.1 B — Memori, kendali program dan batas kontrak](ch07-01b-memory-control-abi.md): 5 unit.
- [Bab 8.1 A — Dari kontrak instruksi menuju datapath](ch08-01a-datapath-control.md): 4 unit.
- [Bab 8.1 B — Waktu eksekusi dan verifikasi mesin kecil](ch08-01b-timing-verification.md): 4 unit.
- [Bab 9.1 A — Waktu CPU dan pipeline lima tahap](ch09-01a-pipeline-foundations.md): 5 unit.
- [Bab 9.1 B — Stall, prediksi, retirement dan batas kinerja](ch09-01b-pipeline-hazards.md): 5 unit.
- [Bab 10.1 A — Cache, mapping dan kebijakan penggantian](ch10-01a-cache-mapping.md): 5 unit.
- [Bab 10.1 B — Hierarki cache, layout dan coherence](ch10-01b-cache-hierarchy-coherence.md): 4 unit.
- [Bab 11.1 — Komunikasi sistem, I/O, proteksi dan paralelisme](ch11-01-system-io.md): 8 unit.
- [Bab 12.1 — Membangun komputer kecil dan evaluasi akhir](ch12-01-integrated-computer.md): 4 unit.

[Peta cakupan TCA-v1](COVERAGE.md) · [Evaluasi akhir 60 soal dan 4 kasus](ch12-01-integrated-computer.md)

## Urutan belajar

| Bab | Materi | Unit |
|---|---|---:|
| 1 | Besaran fisik dan abstraksi digital | 8 |
| 2 | Transistor, CMOS dan energi | 10 |
| 3 | Logika kombinasi dan koneksi | 8 |
| 4 | ALU dan aritmetika rangkaian | 9 |
| 5 | Logika sekuensial dan FSM | 9 |
| 6 | Memori fisik dan hierarki | 8 |
| 7 | ISA dan instruction encoding | 10 |
| 8 | CPU, datapath dan kendali | 8 |
| 9 | Pipeline dan performance | 10 |
| 10 | Cache dan koherensi | 9 |
| 11 | Sistem I/O, privilege dan concurrency | 8 |
| 12 | Komputer kecil dan evaluasi akhir | 4 |

Batas sumber dan status akses tercatat dalam [register](../../REFERENCES.md). Domain selanjutnya C Basic → Systems Programming sesudah CI/Pages sukses.
