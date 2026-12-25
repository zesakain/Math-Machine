# Graphics Engineering & Vulkan

Domain kedelapan fase komputasi. GEV-v1 135/135 unit dalam 15 bab, dari geometri/citra, transformasi, raster, texture, BRDF, ray tracing, path tracing, sampai GPU/shader, resource/sync/pipeline/WSI dan proyek headless compute Vulkan. Contoh CPU dan shader ditandai dengan jenis fixture; model dan latihan ditulis baru.

## Naskah tersedia

- [Bab 1.1 A — Dari geometri, cahaya dan angka menuju citra](ch01-01-graphics-principles.md): 8 unit.
- [Bab 2.1 A — Transformasi, kamera dan ruang clip Vulkan](ch02-01a-transforms-camera.md): 9 unit.
- [Bab 3.1 A — Rasterisasi triangle, coverage dan depth](ch03-01a-rasterization-depth.md): 9 unit.
- [Bab 4.1 A — Tekstur, sampling dan pengolahan warna](ch04-01a-textures-color.md): 9 unit.
- [Bab 5.1 A — Radiometri dan representasi material fisik](ch05-01a-radiometry-materials.md): 9 unit.
- [Bab 6.1 A — Ray dan perpotongan geometri](ch06-01a-ray-shape-intersections.md): 5 unit.
- [Bab 6.1 B — BVH dan tracer CPU](ch06-01b-bvh-cpu-tracer.md): 4 unit.
- [Bab 7.1 A — Rendering equation dan sampling](ch07-01a-rendering-equation-sampling.md): 5 unit.
- [Bab 7.1 B — Cahaya langsung, lintasan dan konvergensi](ch07-01b-direct-mis-path-tracing.md): 5 unit.
- [Bab 8.1 A — GPU, shader dan model kerja paralel](ch08-01a-gpu-shaders.md): 9 unit.
- [Bab 9.1 A — Memasuki Vulkan melalui instance, device dan capability](ch09-01-vulkan-device-contract.md): 9 unit.
- [Bab 10.1 A — Resource, memori dan descriptor Vulkan](ch10-01a-memory-resources.md): 10 unit.
- [Bab 11.1 A — Command Vulkan dan sinkronisasi yang dapat diaudit](ch11-01a-command-sync.md): 10 unit.
- [Bab 12.1 A — Graphics pipeline Vulkan](ch12-01-graphics-pipelines.md): 10 unit.
- [Bab 13.1 A — Window system dan frame lifecycle](ch13-01-wsi-frame-lifecycle.md): 9 unit.
- [Bab 14.1 A — Compute, pengukuran GPU dan diagnosis engineering](ch14-01-compute-engineering.md): 9 unit.
- [Bab 15.1 A — Proyek akhir: Vulkan compute ke buffer dan kembali ke CPU](ch15-01a-vulkan-compute-capstone.md): 5 unit.
- [Bab 15.2 A — Evaluasi akhir Graphics Engineering & Vulkan](ch15-02-final-assessment.md): 1 unit.

[Peta GEV-v1](COVERAGE.md) · [Evaluasi akhir 65 soal dan empat kasus](ch15-02-final-assessment.md)

## Praktikum yang diuji

`python tools/check_graphics_examples.py` dari clone/ZIP pada lingkungan Linux Debian/Ubuntu dengan Python, GCC, Clang, Vulkan headers/loader, glslang-tools, spirv-tools, mesa-vulkan-drivers serta vulkan-validationlayers. Gate mencatat versi paket/compiler, kode, hash SPIR-V, output dan exit. Pemilihan manifest software Lavapipe eksplisit; host menolak device selain CPU. Shader vertex/fragment/compute diperiksa compile dan SPIR-V validation; pasangan vertex/fragment bukan pipeline draw yang diuji. Capstone compute shader + host melakukan 257 hasil, validation callback dan readback. Tidak ada klaim GPU fisik, WSI, seluruh Vulkan 1.4, renderer production, performance, CTS, atau Mesa source build. Ilustrasi lain tidak otomatis dieksekusi.

## Urutan belajar

| Bab | Materi | Unit |
|---|---|---:|
| 1 | Fondasi citra, scene dan sampling | 8 |
| 2 | Transformasi, kamera dan clipping | 9 |
| 3 | Rasterisasi, coverage dan depth | 9 |
| 4 | Tekstur, color space dan filtering | 9 |
| 5 | Radiometri, material dan BRDF | 9 |
| 6 | Ray intersection, BVH dan tracer CPU | 9 |
| 7 | Transport cahaya dan path tracing | 10 |
| 8 | GPU, shader dan SPIR-V | 9 |
| 9 | Vulkan instance, device, queue dan capability | 9 |
| 10 | Resource, memory dan descriptor | 10 |
| 11 | Command, synchronization dan lifecycle | 10 |
| 12 | Graphics pipeline dan rendering | 10 |
| 13 | WSI, swapchain dan frame lifecycle | 9 |
| 14 | Compute, diagnostic dan engineering | 9 |
| 15 | Proyek software Vulkan dan evaluasi akhir | 6 |

[Register sumber](../../REFERENCES.md). Domain berikutnya Mesa / Vulkan Driver Engineering setelah gate terverifikasi.
