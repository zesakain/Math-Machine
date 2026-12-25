# Mesa / Vulkan Driver Engineering

Domain kesembilan fase komputasi dan domain terakhir dari kurikulum pemilik. MDE-v1 125/125 unit dalam 14 bab. Kita membaca source Mesa 26.2.4 yang dipatok, common runtime, loader/ICD, NIR, Lavapipe, RADV/ACO, ANV/NVK, resource/kernel/WSI, testing dan kontribusi. Source official archive verification dan packaged software translator trace terpisah dari model CPU dan future source build.

## Naskah tersedia

- [Bab 1.1 A — Mesa: dari kontrak aplikasi menuju implementasi driver](ch01-01-mesa-source-contract.md): 8 unit.
- [Bab 2.1 A — Vulkan Loader, ICD dan dispatch lintas driver](ch02-01a-loader-icd-dispatch.md): 9 unit.
- [Bab 3.1 A — Mesa Vulkan runtime: object, dispatch, queue dan common rendering](ch03-01a-mesa-vulkan-runtime.md): 10 unit.
- [Bab 4.1 A — Front-end SPIR-V menuju NIR](ch04-01a-spirv-nir.md): 9 unit.
- [Bab 5.1 A — Struktur NIR, optimasi dan regression test](ch05-01a-nir-passes.md): 10 unit.
- [Bab 6.1 A — Backend shader, register dan scheduling](ch06-01a-backend-register-scheduling.md): 5 unit.
- [Bab 6.1 B — Semantik shader, specialization dan pipeline cache](ch06-01b-pipeline-semantics-cache.md): 4 unit.
- [Bab 7.1 A — Lavapipe sebagai frontend Vulkan di Gallium](ch07-01a-gallium-lavapipe-workgroups.md): 5 unit.
- [Bab 7.1 B — LLVMpipe, memori dan bukti software Vulkan](ch07-01b-llvmpipe-sync-discovery.md): 4 unit.
- [Bab 8.1 A — RADV dan backend ACO](ch08-01a-radv-aco.md): 9 unit.
- [Bab 9.1 A — Perbandingan ANV, NVK dan RADV](ch09-01a-anv-nvk.md): 9 unit.
- [Bab 10.1 A — Memori GPU Linux, resource dan interoperability](ch10-01a-linux-memory.md): 9 unit.
- [Bab 11.1 A — Command submission dan batas kernel](ch11-01-command-submission-kernel.md): 10 unit.
- [Bab 12.1 A — WSI, interoperabilitas dan driver boundary](ch12-01-wsi-interoperability.md): 8 unit.
- [Bab 13.1 A — Testing, debugging dan kontribusi Mesa](ch13-01-testing-debug-contribution.md): 9 unit.
- [Bab 14.1 A — Proyek akhir: mengikuti satu shader hingga Mesa](ch14-01a-mesa-source-runtime-capstone.md): 6 unit.
- [Bab 14.2 A — Evaluasi akhir Mesa / Vulkan Driver Engineering](ch14-02-final-assessment.md): 1 unit.

[Peta MDE-v1](COVERAGE.md) · [Evaluasi akhir 65 soal dan lima kasus](ch14-02-final-assessment.md)

## Praktikum dan audit

Jalankan `python tools/check_mesa_examples.py` dari clone/ZIP pada Linux Debian/Ubuntu dengan Python, curl, GCC dan paket Vulkan/GLSL/validation/Mesa yang digunakan GEV. Runner mengambil **official public release archive**, verifikasi SHA256 dan mencocokkan 114 path/blob terpilih dari source-files.json tanpa extract atau execute source. Ia menjalankan model CPU original dan menggunakan ulang shader+host compute GEV untuk offline SPIR-V disassembly serta packaged CPU ICD diagnostic translator MESA_SPIRV_DEBUG=asm dan readback. Versi dan hash exact dalam artifact. Tidak membangun Mesa dari source, tidak menjalankan GPU fisik, raw DRM ioctl, WSI atau CTS; bukan klaim conformance maupun upstream patch.

## Urutan belajar

| Bab | Materi | Unit |
|---|---|---:|
| 1 | Arsitektur Mesa dan provenance | 8 |
| 2 | Loader, ICD dan dispatch | 9 |
| 3 | Common Vulkan runtime Mesa | 10 |
| 4 | SPIR-V menuju NIR | 9 |
| 5 | Struktur NIR dan passes | 10 |
| 6 | Backend, kompilasi dan cache | 9 |
| 7 | Lavapipe dan LLVMpipe | 9 |
| 8 | RADV dan ACO | 9 |
| 9 | ANV dan NVK | 9 |
| 10 | Memory/resource Linux | 9 |
| 11 | Command submission dan kernel | 10 |
| 12 | WSI dan interoperabilitas | 8 |
| 13 | Testing, debugging dan kontribusi | 9 |
| 14 | Source/runtime capstone dan evaluasi akhir | 7 |

[Register sumber](../../REFERENCES.md). **Seluruh 14 domain naskah berjumlah 2.009 unit (942 matematika + 1.067 komputasi).** Pelatihan selanjutnya adalah praktikum proyek, penguasaan mandiri dan kontribusi aktual setelah siap, bukan domain baru otomatis.
