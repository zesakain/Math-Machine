# Bab 8.1 A — RADV dan backend ACO

## MDE08.01 — Penemuan perangkat fisik AMD

Driver Vulkan adalah implementasi kontrak Vulkan. RADV merupakan driver user-mode AMD di Mesa; amdgpu adalah kernel-mode driver Linux. Jangan menyamakan keduanya.

Pada revisi Mesa yang dipelajari, radv_physical_device_try_create dalam src/amd/vulkan/radv_physical_device.c membuka render node DRM, memeriksa versi driver kernel dan meneruskan penentuan perangkat yang dapat diterima. Gagal membuka node bukan bukti GPU tidak ada; permission, driver kernel, dan lingkungan juga relevan.

Perangkat fisik Vulkan menyatakan capability yang dilaporkan implementasi. Jangan menyimpulkannya hanya dari nama pemasaran kartu. GFX generation dan IP block dapat berpengaruh berbeda terhadap fitur.

## MDE08.02 — Device, queue dan batas winsys RADV

Winsys adalah lapisan penghubung ke sistem/windowing dalam sejarah Mesa; pada RADV ia juga mengabstraksi interaksi dengan KMD melalui implementasi amdgpu. User-mode driver menyiapkan shader, state dan stream perintah. Kernel mengelola resource kernel, scheduling dan pengajuan perangkat sesuai uAPI.

radv_CreateDevice memeriksa parameter, membangun device dan menginisialisasi queue melalui radv_queue_init. File radv_queue.c menampung jalur submit dan sparse binding. winsys/amdgpu/radv_amdgpu_winsys.c menghubungkan operasi dengan DRM.

Alur konseptual: aplikasi → loader → entry point RADV → command/queue dan winsys → DRM amdgpu. Ini bukan call graph persis setiap extension.

## MDE08.03 — Jalur kompilasi NIR menuju ACO

NIR adalah IR shader Mesa. SPIR-V dari aplikasi diterjemahkan ke NIR, dioptimasi dan dilowering mengikuti stage, layout dan hardware target, baru diberikan pada backend.

Pada radv_shader.c, radv_optimize_nir menjalankan rangkaian pass seperti copy propagation. radv_shader_nir_to_asm memilih jalur compiler menurut compiler info dan membangun binary. ACO adalah default RADV; jalur LLVM yang tersedia secara bersyarat bukan alasan memaksa semua pengguna beralih.

Output NIR setelah lowering bergantung pipeline dan fitur; SPIR-V identik tidak selalu berarti ISA identik.

## MDE08.04 — Instruction selection dan backend IR

Instruction selection mengubah operasi IR menjadi representasi instruksi target. aco_compile_shader di aco_interface.cpp membuat Program, memanggil select_program, menjalankan aco_postprocess_shader lalu emit_program. Backend IR ada dalam aco_ir.h.

Postprocessing mencakup validasi CFG, dominator, repair SSA bila perlu, lower phi, optimasi dan pass backend berikutnya. Ini bukan sekadar terjemahan token NIR satu-ke-satu. Register allocation dan penempatan instruksi memenuhi batas target.

Contoh model: operasi IR "tambah konstanta 0" dapat disederhanakan sebelum selection. Jika hasil masih dibutuhkan, virtual temporary dipetakan ke register yang sah. Tidak menyatakan opcode AMD tertentu tanpa membaca tabel instruksi yang relevan.

## MDE08.05 — Wave AMD dan tekanan register

Dokumentasi RADV menjelaskan wave berukuran 32 atau 64 lane pada arsitektur terkait, VGPR per-lane dan SGPR nilai bersama pada wave. Jangan menjadikan angka tersebut universal untuk subgroup Vulkan.

Register pressure adalah kebutuhan nilai yang harus tersedia bersamaan. Jika model wave membutuhkan 40 slot register per wave dan budget model 160, batas aritmetis 4 wave. Jika 65, batas 2. Ini model sederhana; granularitas alokasi, SGPR/VGPR, wave size, LDS dan limit hardware lain membuat occupancy aktual berbeda.

aco_register_allocation.cpp berisi allocator backend nyata. Mengubah allocator memerlukan oracle ketepatan, bukan hanya melihat lebih sedikit register pada satu shader.

## MDE08.06 — Pipeline state dan cache

Pipeline mengikat stage, state dan kompatibilitas layout. Cache menyimpan hasil kompilasi dengan identitas yang cukup membedakan input relevan.

radv_pipeline_get_shader_key memasukkan state/flag terkait kompilasi, termasuk capture dan optimization flags. radv_pipeline_stage_init memproses stage dan entrypoint. radv_pipeline_skip_shaders_cache menunjukkan kondisi debug/capture yang melewatkan cache shader.

Cache key yang tidak memasukkan variabel semantis dapat mengembalikan program salah. Cache hit rate tidak membuktikan hasil benar. Bedakan cache Vulkan aplikasi, cache internal Mesa dan cache hardware.

## MDE08.07 — Tracking command buffer dan batas PM4

Command stream menyimpan representasi perintah yang diperlukan perangkat. Dokumentasi RADV menjelaskan PM4 untuk graphics/async compute, dan format berbeda untuk SDMA/video. Tidak semua queue memakai PM4.

radv_get_pm4_cs memilih stream sesuai hw_ip; pada jalur SDMA tertentu fungsi memilih gang.cs. radv_cmd_set_line_width menandai dirty state. Ini bukti tracking implementasi, bukan deskripsi bitfield paket yang tidak dibaca.

radv_amdgpu_cs.c mengelola informasi IB dan BO list. IB berarti indirect buffer. Jangan menerjemahkan satu vkCmd menjadi satu paket secara universal; state emission bisa menambah paket.

## MDE08.08 — BO, resource dan barrier

BO berarti buffer object, penyimpanan yang direferensikan command stream. VkDeviceMemory dan VkBuffer mempunyai relasi pengelolaan yang berbeda dari BO kernel.

radv_alloc_memory menafsirkan memory allocation info dan jalur import/export/dedicated. radv_amdgpu_cs_add_buffer_internal menghindari penambahan duplikat handle pada daftar CS serta menandai kegagalan alokasi host. Daftar resource bukan bukti visibility.

radv_CmdPipelineBarrier2 meneruskan ke radv_barrier dengan alasan barrier. radv_handle_image_transition menangani layout/range melalui jalur terkait. Detail cache hardware tergantung konfigurasi. Jangan menebak instruksi flush, dan jangan menggunakan implementasi yang mengembalikan sukses pada mapped-range sebagai izin aplikasi mengabaikan Vulkan memory flags.

## MDE08.09 — Debug RADV dan ruang reproduksi

Mulai dari reproduksi minimal yang valid. Catat Mesa commit, GPU, kernel, enabled features, shader module, state pipeline, validation output, serta hasil yang diharapkan dan aktual.

Dokumentasi RADV merujuk debug flags dan mekanisme dump. Source radv_pipeline_skip_shaders_cache bahkan menunjukkan bahwa mode dump dapat mengubah perilaku cache. Karena itu hasil debug bukan pengukuran performa produksi.

Jangan menghidupkan mode debug global tanpa tujuan atau mengeksekusi paket mentah ke perangkat. Gunakan test shader kecil, compiler test, CTS/Piglit yang sesuai, dan hardware yang memang diotorisasi. Model berikut membantu memeriksa cache key, batas register abstrak dan deduplikasi resource; bukan test RADV sebenarnya.

<!-- python-test: mde08-radv-model -->
```python
def key(shader,stage,gfx,robust,opt):
    return (shader,stage,gfx,robust,opt)
cache={key("s","compute","GFX-A",True,True):"binary-A"}
assert key("s","compute","GFX-A",True,True) in cache
assert key("s","compute","GFX-B",True,True) not in cache
assert key("s","compute","GFX-A",False,True) not in cache
assert key("s","compute","GFX-A",True,False) not in cache
def waves(budget,slots):
    assert slots>0 and budget>=0
    return budget//slots
assert waves(160,40)==4 and waves(160,65)==2
def bo_list(handles):
    return list(dict.fromkeys(handles))
assert bo_list([2,1,2,3,1])==[2,1,3]
```

### Audit sumber

K57 Mesa tag mesa-26.2.4, tag object 3c479d6ab629eb9f6e2219fc77173058798e9795, commit 96cb43121031992b85767f9c1be8f3f48e22b1d2 (transport mirror chaotic-cx/mesa-mirror; otoritas upstream [Mesa GitLab](https://gitlab.freedesktop.org/mesa/mesa/-/tree/96cb43121031992b85767f9c1be8f3f48e22b1d2)). Lokator dan blob yang dibaca:

- [docs/drivers/radv.rst](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/docs/drivers/radv.rst) d7c61ded9294b01be4be43bd2c5d2beb25418225; Basics, Responsibilities, Command submission, Shader compilation/execution, Debugging.
- src/amd/vulkan/radv_physical_device.c e23d3755745161d1492e76d4046c9665ccde25a5; radv_physical_device_try_create.
- src/amd/vulkan/radv_device.c 2e249deac6841148a9f1d981b56cb33e80d676b9; radv_CreateDevice; radv_queue.c 44090def7390a68785cda0e346b58b7cad67ff86.
- src/amd/vulkan/radv_shader.c a60972a110a4fee8bf6c6fc07d00f2aa81e7c974; radv_optimize_nir, radv_shader_nir_to_asm.
- src/amd/compiler/aco_interface.cpp 84a56cad109cf54cbf6bd91d37f43616c8cf60fe; aco_compile_shader, aco_postprocess_shader; aco_ir.h 4082a9519ed49ee6600c0af2745a2d511fc6154a; RegClass; aco_register_allocation.cpp 50bf1bc1550737e7e865f690c7ca5941235af71b.
- src/amd/vulkan/radv_pipeline.c c73afe08e149f4fbdbce774fbe8afdfd24db54b1; radv_pipeline_get_shader_key, radv_pipeline_stage_init, radv_pipeline_skip_shaders_cache; radv_cmd_buffer.c a8319c60d33a059314c1e0116c4745108c1dbed2; radv_get_pm4_cs, radv_CmdPipelineBarrier2.
- src/amd/vulkan/radv_device_memory.c dc137cfa890f0867b1de5b26f3d41638ddb45da9; radv_alloc_memory; winsys/amdgpu/radv_amdgpu_winsys.c c47d421456505f8fad4e421cf558db7d15523c0e; radv_amdgpu_cs.c 3abb1ee199d858ba5ee345bc3431750439e6bb92, radv_amdgpu_cs_add_buffer_internal.
- K59 [AMDGPU core infrastructure](https://docs.kernel.org/gpu/amdgpu/driver-core.html), GPU hardware structure; [DRM UAPI](https://docs.kernel.org/gpu/drm-uapi.html), render nodes dan user/kernel mode driver.

## Latihan

1. RADV UMD atau KMD?
2. KMD Linux AMD terkait?
3. Apa render node?
4. Gagal membuka node membuktikan GPU absent?
5. Capability Vulkan hanya berdasarkan nama kartu?
6. Apa fungsi radv_CreateDevice?
7. Winsys berhubungan dengan apa?
8. Loader langsung menjalankan shader GPU?
9. NIR adalah apa?
10. ACO default RADV?
11. SPIR-V identik selalu binary sama?
12. Apa fungsi instruction selection?
13. aco_compile_shader memanggil select_program?
14. Apa SSA repair lakukan secara konsep?
15. Apa emit_program hasilkan?
16. Apakah opcode AMD dapat ditebak dari NIR?
17. VGPR per-lane atau scalar wave?
18. SGPR digunakan untuk?
19. Budget 120, slot per wave 24. Batas model?
20. Budget 120, slot 31. Batas?
21. Model register menjamin occupancy nyata?
22. Apa pipeline key harus bedakan?
23. Cache hit menjamin benar?
24. Mode dump dapat memengaruhi cache?
25. Apakah PM4 semua queue?
26. IB singkatan?
27. Dirty state berarti?
28. Satu vkCmd satu paket selalu?
29. BO singkatan?
30. Daftar BO menjamin memory visible?
31. Source add_buffer_internal deduplikasi apa?
32. Jika realloc gagal, apa dicatat?
33. radv_CmdPipelineBarrier2 delegasi ke?
34. Apakah hasil no-op flush source berlaku semua driver?
35. Apa catatan minimal bug GPU?
36. Debug mode sama benchmark produksi?
37. Apakah CPU test menjalankan PM4?
38. Apa hazard cache key meninggalkan robust flag?
39. Handle [4,4,7,4] dedup?
40. Mengapa hardware validation terpisah?

## Evaluasi

1. Jelaskan batas aplikasi–RADV–amdgpu.
2. Jelaskan jalur SPIR-V→ISA.
3. Apa risiko pass backend salah meski SSA frontend valid?
4. Budget model 512, slot 80. Batas resident?
5. Buat dua input yang wajib berbeda cache key.
6. Mengapa PM4 tidak universal?
7. Apa fungsi daftar BO dibanding barrier?
8. Apa bug jika dirty flag tidak ditandai?
9. Apa alasan debug dump dan reproduksi berbeda dari benchmark?
10. Apa ruang bukti model ini?

## Kunci latihan

1. UMD.
2. amdgpu.
3. Antarmuka DRM untuk operasi render sesuai UAPI.
4. Tidak.
5. Tidak.
6. Membentuk logical device dan menginisialisasi state/queue.
7. Lapisan sistem/DRM untuk resource dan submission.
8. Tidak, dispatch ke implementasi.
9. IR shader Mesa.
10. Ya pada revisi sumber ini.
11. Tidak, target dan state bisa berbeda.
12. Menentukan operasi backend target.
13. Ya.
14. Memulihkan invariant SSA jika perubahan memerlukannya.
15. Kode target dan informasi relevan sesuai backend.
16. Tidak.
17. Per-lane.
18. Nilai bersama satu wave menurut model dokumentasi.
19. 5.
20. 3.
21. Tidak.
22. Input/state target dan semantik kompilasi relevan.
23. Tidak.
24. Ya, source menunjukkan pengecualian.
25. Tidak.
26. Indirect buffer.
27. State perlu diperbarui/dipertimbangkan sebelum emission.
28. Tidak.
29. Buffer object.
30. Tidak.
31. Handle BO.
32. VK_ERROR_OUT_OF_HOST_MEMORY.
33. radv_barrier.
34. Tidak.
35. Commit, hardware, kernel, fitur, input, expected/actual.
36. Tidak.
37. Tidak.
38. Reuse binary yang tidak sesuai kontrak.
39. [4,7].
40. Model tidak menguji perangkat/driver nyata.

## Kunci evaluasi

1. App memanggil loader/UMD; winsys menghubungkan UMD ke DRM KMD yang mengelola resource/submission.
2. Translate NIR, optimize/lower, link sesuai stage, ACO selection/postprocessing/emission.
3. Backend punya invariant dan constraint register/ISA sendiri.
4. 6, bukan occupancy nyata.
5. Shader sama tetapi target GFX atau robustness berbeda.
6. Format queue dan hardware generation berbeda.
7. Daftar resource pengajuan; barrier dependency akses.
8. State baru tidak diprogram sebelum operasi pengguna.
9. Dump/policy cache bisa mengubah jalur dan timing.
10. Hanya key, dedup dan budget model; tidak menguji shader/driver/hardware nyata.
