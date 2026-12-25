# Bab 14.2 A — Evaluasi akhir Mesa / Vulkan Driver Engineering

## MDE14.07 — Evaluasi integratif dan gerbang akhir kurikulum

65 soal ×3 =195, lima kasus ×15 =75. Total 270; target 216/270 serta minimal 10/15 tiap kasus. Gunakan sumber exact, jelaskan asumsi dan batas bukti. Jangan mengirim kontribusi atau mengubah driver global sebagai bagian ujian.

### Soal

1. Apa beda API Vulkan dan Mesa?
2. Apa beda UMD dan KMD?
3. Apa fungsi NIR?
4. Mengapa source pin 26.2.4 bukan latest?
5. Apa bukti archive checksum dan blob hash?
6. Apa hubungan loader dan ICD?
7. Apa fungsi manifest ICD?
8. Kapan vkGetInstanceProcAddr dipakai?
9. Mengapa pointer procAddr nonnull tidak cukup?
10. Mengapa validation layer bukan ICD?
11. Apa itu vk_object_base?
12. Apa peran vk_physical_device?
13. Apa peran generated dispatch/extension tables?
14. Apa risiko reuse command pending?
15. Apa beda common queue dan callback driver submit?
16. Mengapa SPIR-V harus sesuai target environment?
17. Apa selain words diperlukan spirv_to_nir?
18. Apa peran storage class?
19. Apa peran phi pada CFG?
20. Mengapa lowering barrier menjaga memory semantics?
21. Apa peran nir_shader/function_impl?
22. Apa beda ALU dan intrinsic?
23. Mengapa DCE mengenali side effects?
24. Apa metadata invalidation?
25. Kenapa fixed point butuh progress benar?
26. Apa beda NIR lowering dan instruction selection?
27. Apa live range?
28. Apa akibat spilling?
29. Mengapa occupancy bukan throughput?
30. Apa yang dicakup pipeline cache key?
31. Apa peran Gallium pipe_screen/context?
32. Apa fungsi lvp_compute_pipeline_init?
33. Apa yang dilakukan create_compute_state?
34. Apa bukti software device llvmpipe?
35. Apa bukti 257 readback?
36. Apa beda RADV dan ACO?
37. Apa peran winsys AMD?
38. Mengapa wave/reg pressure vendor-specific?
39. Apa beda NIR dan PM4?
40. Apa risiko menilai semua driver dari satu benchmark?
41. Apa beda ANV dan NVK?
42. Apa peran BRW/JAY dan NAK?
43. Bagaimana common runtime mengurangi duplikasi?
44. Apa BO?
45. Apa beda GEM handle dan dma-buf FD?
46. Apa GPU virtual address?
47. Apakah DMA_BUF_IOCTL_SYNC mutex semua akses?
48. Apa beda dma_fence dan storage?
49. Apa peran DRM ioctl?
50. Apa syncobj timeline?
51. Apa dikelola scheduler job?
52. Apa akibat GPU reset?
53. Apa WSI common Mesa?
54. Apakah submit fence cukup untuk reuse semaphore present?
55. Apa peran modifier external image?
56. Apa beda Zink dan Venus?
57. Mengapa staging bukan install global?
58. Apa beda NIR test dan CTS?
59. Apa syarat reproduksi bug?
60. Apa kegunaan bisect?
61. Apa beda source trace dan Mesa runtime debug?
62. Apa batas spirv-val?
63. Apa syarat MR Mesa?
64. Bagaimana membedakan model, runtime dan hardware?
65. Apakah kurikulum selesai berarti upstream PR terkirim?

### Studi kasus

**Kasus 1 — Trace loader/runtime.** Diberikan dua ICD dan feature opsional, rancang discovery/enable/dispatch, lifecycle dan log.

**Kasus 2 — NIR pass.** Rancang pure SSA DCE dengan instruksi output dan memory side effect; oracle, failure, metadata.

**Kasus 3 — Resource submission.** Jelaskan BO/GPU VA/syncobj/submit/fence/present dan satu hazard.

**Kasus 4 — Contribution readiness.** Rancang kontribusi tanpa mengganti system driver, dari bug sampai review.

**Kasus 5 — Audit software driver.** Jelaskan checksum archive, source blob, SPIR-V offline, runtime debug dan readback.

### Jawaban soal

1. Vulkan kontrak, Mesa kumpulan implementasi driver dan compiler.
2. User-mode API/backend vs kernel interface/resource/hardware sesuai platform.
3. Intermediate representation plus optimization/lowering shader.
4. Mencocokkan basis versi software runtime sebelumnya dan menjaga reproducibility.
5. Kesamaan byte archive/file terhadap digest, bukan correctness.
6. Loader discovery/dispatch, ICD implementasi vendor/software.
7. Menyatakan library dan metadata discovery sesuai loader contract.
8. Untuk memperoleh entrypoint menurut instance/global lookup contract.
9. Tidak menjamin support/enablement dan valid usage.
10. Layer mengintersep/meneruskan, ICD mewujudkan API.
11. Struktur common runtime untuk metadata/lifetime object sesuai source.
12. Representasi common physical device dan capability tertentu.
13. Pemetaan entrypoint/extension dari registry dengan override/lookup.
14. Masih diakses; invalid lifecycle.
15. Common mengelola submit/synchronization, callback memetakan kerja backend.
16. Valid universal saja belum menjamin Vulkan capability/rules.
17. Stage, entry point, specialization dan options.
18. Menggolongkan storage/access dan lowering.
19. Memilih SSA berdasarkan predecessor yang dieksekusi.
20. Mengubah order/visibility merusak program walau nilai lokal benar.
21. Representasi shader serta implementasi fungsi/control flow.
22. ALU operasi nilai; intrinsic operasi khusus termasuk resource/efek.
23. Output/memory/barrier tetap penting walau hasil tidak digunakan.
24. Analisis tidak lagi sah setelah transformasi; perlu hitung ulang atau preserve.
25. Progress salah bisa berhenti terlalu awal atau loop tak selesai.
26. Lowering menyesuaikan representasi; selection memilih operasi backend/ISA.
27. Wilayah penggunaan nilai masih diperlukan.
28. Nilai disimpan/dimuat lewat storage, biaya target-specific.
29. Bottleneck/workload berbeda, occupancy tinggi bukan guarantee.
30. Input yang mengubah semantik/cache compatibility, specialization/version/backend.
31. Screen capability/resource, context state/operation interface.
32. Mengatur pipeline, compile ke IR dan state compute.
33. Membentuk state backend dari NIR/parameter.
34. DeviceType CPU, name/API/package aktual; bukan hardware.
35. Outcome workload di software ICD/configuration itu.
36. RADV driver AMD; ACO shader compiler backend terkait.
37. Jembatan memory/resource/submit ke kernel.
38. Hardware/compiler generations berbeda.
39. NIR shader IR; PM4 command packet AMD, fungsi berbeda.
40. Workload/device/version/features/memory berbeda.
41. Driver Intel vs NVIDIA/nouveau, backend/kernel path berbeda.
42. Jalur compiler vendor sesuai generation dan fitur aktual; NAK di NVK.
43. Shared object/dispatch/state helpers.
44. Buffer object dengan lifetime/handle sesuai driver/kernel.
45. Handle namespace lokal vs FD shared object menurut transfer contract.
46. Alamat virtual GPU dengan mapping/residency.
47. Tidak; CPU coherency, exclusion/ordering perlu protokol.
48. Fence dependency/completion, bukan isi buffer.
49. UAPI request userspace→kernel dengan validasi/resource rules.
50. Objek sinkronisasi bertitik nilai sesuai UAPI.
51. Dependency, eligibility/run, completion/error; bukan latency guarantee.
52. Eksekusi/data dapat gagal atau invalid, tangani device loss.
53. Kode bersama platform/surface/swapchain.
54. Tidak umum; bukti wait presentation selesai diperlukan.
55. Mengomunikasikan layout/tiling/compression kompatibel.
56. OpenGL-on-Vulkan vs virtio Vulkan virtualization/protocol.
57. Menghindari mengganti library/ICD sebelum verifikasi.
58. Unit IR/function vs suite API conformance/platform.
59. Exact version/device/input/command, expected vs actual, minimal case/log.
60. Mencari perubahan kandidat berdasarkan predicate test.
61. Source jalur potensial, runtime diagnostic jalur pada eksperimen paket.
62. Memeriksa modul/environment, bukan proof binding/hardware/performance.
63. Pemilik memahami patch, ikuti current policy, reproduksi/test/review.
64. Catat jenis pelaksanaan, device/driver/revision/workload.
65. Tidak; perlu kontribusi nyata manusia yang dipahami dan diuji.

### Rubrik

**Kasus 1.** Periksa manifest/runtime support, instance/device enable, queue; jangan call unsupported; track handles/pending resources. Beri 5 poin kontrak/source, 5 penalaran, 5 evidence/batas.

**Kasus 2.** Roots termasuk efek. Model bukan actual pass; before/after NIR test, validate metadata/control-flow, actual build/unit tests. Beri 5 poin kontrak/source, 5 penalaran, 5 evidence/batas.

**Kasus 3.** Handle namespace/ownership, mapping, kernel deps, memory vs execution, fence completion, present proof; tidak raw ioctl. Beri 5 poin kontrak/source, 5 penalaran, 5 evidence/batas.

**Kasus 4.** Exact source, staging Meson, reproduksi, failing actual test, narrow patch, current policy/review dan verifikasi. Beri 5 poin kontrak/source, 5 penalaran, 5 evidence/batas.

**Kasus 5.** Archive+selected blob identity, source trace, compile/validation, actual packaged CPU driver diagnostic/result; tidak source build/hardware/CTS/upstream. Beri 5 poin kontrak/source, 5 penalaran, 5 evidence/batas.

**Kredit dan batas.** K57–K61 dan K54/K55 actual selected sources. Pertanyaan, model dan pembahasan baru. Kelengkapan naskah 14 domain bukan sertifikasi pembaca atau bukti kontribusi Mesa, driver production, CTS atau upstream LLVM. Pembelajaran berikutnya adalah proyek dan kontribusi nyata yang dipahami serta diuji oleh pemilik.
