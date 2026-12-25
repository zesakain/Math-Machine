# Peta cakupan Mesa / Vulkan Driver Engineering

**125/125 unit naskah; MDE-v1, 14 bab.** Seluruh 14 domain Math-Machine mencapai 2.009/2.009 unit naskah sesuai peta terpilih. MDE memakai Mesa upstream tag 26.2.4 exact commit 96cb43121031992b85767f9c1be8f3f48e22b1d2, actual source file/blob manifest dan sumber primer loader/DRM/CTS. Bukan full source build, GPU actual, CTS, upstream contribution, atau penguasaan pembaca.

| Bab | Total | Terbit | Sisa |
|---|---:|---:|---:|
| MDE01 — Arsitektur Mesa dan provenance | 8 | 8 | 0 |
| MDE02 — Loader, ICD dan dispatch | 9 | 9 | 0 |
| MDE03 — Common Vulkan runtime Mesa | 10 | 10 | 0 |
| MDE04 — SPIR-V menuju NIR | 9 | 9 | 0 |
| MDE05 — Struktur NIR dan passes | 10 | 10 | 0 |
| MDE06 — Backend, kompilasi dan cache | 9 | 9 | 0 |
| MDE07 — Lavapipe dan LLVMpipe | 9 | 9 | 0 |
| MDE08 — RADV dan ACO | 9 | 9 | 0 |
| MDE09 — ANV dan NVK | 9 | 9 | 0 |
| MDE10 — Memory/resource Linux | 9 | 9 | 0 |
| MDE11 — Command submission dan kernel | 10 | 10 | 0 |
| MDE12 — WSI dan interoperabilitas | 8 | 8 | 0 |
| MDE13 — Testing, debugging dan kontribusi | 9 | 9 | 0 |
| MDE14 — Source/runtime capstone dan evaluasi akhir | 7 | 7 | 0 |

## Audit per unit

| ID | Unit | Sumber aktual / pengembangan | Status |
|---|---|---|---|
| MDE01.01 | Mesa, API dan implementasi | K57 official Mesa source tree, README.rst and driver docs actual | Terbit: [Naskah](ch01-01-mesa-source-contract.md) |
| MDE01.02 | Lapisan user-mode, kernel-mode dan hardware | K57 source tree; K59 DRM UAPI official; original layer model | Terbit: [Naskah](ch01-01-mesa-source-contract.md) |
| MDE01.03 | Common Vulkan runtime dan backend | K57 vk_instance.c/vk_device.c/vk_queue.c actual | Terbit: [Naskah](ch01-01-mesa-source-contract.md) |
| MDE01.04 | NIR dan compiler shader dalam arsitektur | K57 spirv_to_nir.c, nir.h, lvp_pipeline.c actual | Terbit: [Naskah](ch01-01-mesa-source-contract.md) |
| MDE01.05 | Snapshot sumber, versi dan evidence attribution | K57 release 26.2.4 notes/official archive, signed tag and exact source hashes, archive index | Terbit: [Naskah](ch01-01-mesa-source-contract.md) |
| MDE01.06 | Membaca source tree dan mengenali batas proyek | K57 docs/sourcetree.rst and selected source tree actual | Terbit: [Naskah](ch01-01-mesa-source-contract.md) |
| MDE01.07 | Build staging, isolasi dan alat kerja | K57 README.rst/docs/meson.rst; official Meson documentation, unexecuted staging | Terbit: [Naskah](ch01-01-mesa-source-contract.md) |
| MDE01.08 | Tingkat bukti dan langkah kerja engineer | K57 exact source and GEV actual previous evidence; original provenance fixture | Terbit: [Naskah](ch01-01-mesa-source-contract.md) |
| MDE02.01 | Batas loader, layer dan ICD | K58 Vulkan-Loader v1.4.372 actual architecture/driver/layer docs | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE02.02 | Manifest dan discovery | K58 loader driver manifest/discovery actual | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE02.03 | Negosiasi interface version | K58 loader interface version negotiation actual | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE02.04 | Dispatch table loader | K58 loader.c/trampoline.c actual dispatch | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE02.05 | vkGetInstanceProcAddr dan vkGetDeviceProcAddr | K58 loader.c and K54 initialization procAddr table | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE02.06 | Instance, physical-device dan device dispatch | K58 loader.c/trampoline.c actual scopes | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE02.07 | Multi-ICD enumeration dan filtering | K58 loader.c multi-ICD enum/filter actual | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE02.08 | Availability, enablement dan feature | K54 initialization features/current spec; K58 entrypoint lookup | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE02.09 | Lifetime aman dan tracing debug | K58 loader docs lifetime/debug; original model | Terbit: [Naskah](ch02-01a-loader-icd-dispatch.md) |
| MDE03.01 | vk_object_base dan lifetime | K57 vk_object.h/.c actual | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.02 | vk_instance | K57 vk_instance.c actual, runtime docs base objs | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.03 | vk_physical_device | K57 vk_physical_device.c actual | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.04 | vk_device | K57 vk_device.c actual | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.05 | Table entrypoint dan extension yang dihasilkan | K57 runtime/meson.build, vk_entrypoints_gen.py, vk_extensions_gen.py, vk_dispatch_table_gen.py | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.06 | Common entrypoints dan override driver | K57 dispatch docs, vk_entrypoints_gen.py and override behavior | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.07 | Queue dan runtime submit | K57 vk_queue.c actual | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.08 | Command pool dan recycling | K57 vk_command_pool.c/vk_command_buffer.c actual | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.09 | Pipeline, graphics state dan common render pass | K57 vk_pipeline.c/vk_graphics_state.c/vk_render_pass.c actual | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE03.10 | Error, ownership dan teardown | K57 vk_device.c/vk_queue.c actual; original teardown model | Terbit: [Naskah](ch03-01a-mesa-vulkan-runtime.md) |
| MDE04.01 | Module, entry point, capability dan validasi SPIR-V | K55 SPIR-V official, K54 spirvenv; K57 spirv_to_nir.c | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE04.02 | Front-end Mesa spirv_to_nir | K57 spirv_to_nir.c and nir_spirv.h actual | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE04.03 | Tipe, storage class dan representasi pointer | K57 vtn_variables.c actual | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE04.04 | SSA, CFG dan pemetaan phi | K57 vtn_cfg.c actual temporary local phi then SSA | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE04.05 | Descriptor, resource index dan lowering akses | K57 vtn_variables.c, nir_lower_explicit_io.c, anv_nir_apply_pipeline_layout.c | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE04.06 | Barrier, scope dan memory semantics | K57 spirv_to_nir.c scope/memory semantics actual | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE04.07 | Specialization constants | K57 spirv_to_nir.c specialization, nir_spirv.h | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE04.08 | Stage-specific lowering | K57 vk_shader.c, spirv_to_nir.c actual stage options | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE04.09 | Diagnosis, validasi dan batas robustness | K57 _vtn_fail/vk_shader.c; K55 validation scope; original model | Terbit: [Naskah](ch04-01a-spirv-nir.md) |
| MDE05.01 | nir_shader, function dan block | K57 nir.h actual shader/function/block | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.02 | SSA definition, use dan ALU | K57 nir.h SSA/ALU actual | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.03 | Control flow, dominance dan phi | K57 nir.h CFG/phi and builder source | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.04 | Intrinsic instruction dan texture instruction | K57 nir.h intrinsic/texture actual | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.05 | Metadata, preservation dan invalidasi | K57 NIR metadata source actual | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.06 | Constant folding dan dead code elimination | K57 nir_opt_dce/constant folding actual | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.07 | Copy propagation dan CSE | K57 copy propagation/CSE pass source actual | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.08 | Lowering dan optimasi | K57 NIR lowering and optimization actual | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.09 | Pass ordering, progress dan fixed point | K57 NIR pass/progress actual | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE05.10 | NIR unit test dan invariant sebelum/sesudah IR | K57 NIR tests/meson registration actual; original pedagogic model | Terbit: [Naskah](ch05-01a-nir-passes.md) |
| MDE06.01 | Shader stage dan pipeline backend | K57 radv_shader.c, aco_interface.cpp actual | Terbit: [Naskah](ch06-01a-backend-register-scheduling.md) |
| MDE06.02 | NIR lowering ke backend IR | K57 RADV NIR lowering, ACO selection actual | Terbit: [Naskah](ch06-01a-backend-register-scheduling.md) |
| MDE06.03 | Instruction selection | K57 aco_select_nir.cpp/aco_select_nir_alu.cpp actual | Terbit: [Naskah](ch06-01a-backend-register-scheduling.md) |
| MDE06.04 | Register, liveness dan spilling | K57 aco_live_var_analysis.cpp/aco_spill.cpp/aco_register_allocation.cpp | Terbit: [Naskah](ch06-01a-backend-register-scheduling.md) |
| MDE06.05 | Scheduling dan tradeoff occupancy | K57 aco_scheduler.cpp/aco_ir.h actual; original budget model | Terbit: [Naskah](ch06-01a-backend-register-scheduling.md) |
| MDE06.06 | Subgroup, floating-point dan semantik memori | K57 ACO backend actual; K54 subgroup/FP/memory contract | Terbit: [Naskah](ch06-01b-pipeline-semantics-cache.md) |
| MDE06.07 | Specialization, linking dan pipeline key | K57 radv_pipeline.c/pipeline_graphics.c, vk_shader.c | Terbit: [Naskah](ch06-01b-pipeline-semantics-cache.md) |
| MDE06.08 | Pipeline cache key, versi dan serialisasi | K57 vk_pipeline_cache.c/radv_pipeline_cache.c actual | Terbit: [Naskah](ch06-01b-pipeline-semantics-cache.md) |
| MDE06.09 | Debug, disassembly dan reproduktibilitas | K57 aco_interface.cpp actual dump producer, docs/envvars.rst; original cache model | Terbit: [Naskah](ch06-01b-pipeline-semantics-cache.md) |
| MDE07.01 | Gallium interface, screen dan context | K57 Gallium official and Lavapipe actual source | Terbit: [Naskah](ch07-01a-gallium-lavapipe-workgroups.md) |
| MDE07.02 | Vulkan runtime dan device Lavapipe | K57 lvp_device.c actual | Terbit: [Naskah](ch07-01a-gallium-lavapipe-workgroups.md) |
| MDE07.03 | Pipeline dan NIR | K57 lvp_pipeline.c actual | Terbit: [Naskah](ch07-01a-gallium-lavapipe-workgroups.md) |
| MDE07.04 | Pipe/state mapping dan command execution | K57 lvp_execute.c/pipeline.c actual | Terbit: [Naskah](ch07-01a-gallium-lavapipe-workgroups.md) |
| MDE07.05 | Compute workgroup | K57 lvp_execute.c handle_dispatch and Gallium | Terbit: [Naskah](ch07-01a-gallium-lavapipe-workgroups.md) |
| MDE07.06 | Software raster, LLVMpipe JIT dan SIMD | K57 LLVMpipe docs and actual source selected | Terbit: [Naskah](ch07-01b-llvmpipe-sync-discovery.md) |
| MDE07.07 | Memory dan synchronization software backend | K57 lvp_device.c/lvp_execute.c synchronization | Terbit: [Naskah](ch07-01b-llvmpipe-sync-discovery.md) |
| MDE07.08 | Discovery, properties dan identitas software | K57 Lavapipe physical/device property actual; GEV runtime | Terbit: [Naskah](ch07-01b-llvmpipe-sync-discovery.md) |
| MDE07.09 | Validasi software dan batas bukti | K57 GEV actual prior workflow 51736967331, software limits; original model | Terbit: [Naskah](ch07-01b-llvmpipe-sync-discovery.md) |
| MDE08.01 | Penemuan perangkat fisik AMD | K57 radv_physical_device.c actual; K59 AMD DRM docs | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE08.02 | Device, queue dan batas winsys RADV | K57 radv_device.c/radv_queue.c, winsys actual | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE08.03 | Jalur kompilasi NIR menuju ACO | K57 radv_shader.c/aco_interface.cpp actual | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE08.04 | Instruction selection dan backend IR | K57 ACO selection/IR/register allocation actual | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE08.05 | Wave AMD dan tekanan register | K57 ACO registers and AMD docs selected; original model | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE08.06 | Pipeline state dan cache | K57 radv_pipeline.c/radv_pipeline_cache.c actual | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE08.07 | Tracking command buffer dan batas PM4 | K57 radv_cmd_buffer.c radv_get_pm4_cs actual; source boundary | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE08.08 | BO, resource dan barrier | K57 radv_device_memory.c / amdgpu winsys/CS actual | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE08.09 | Debug RADV dan ruang reproduksi | K57 docs/drivers/radv.rst, original source/repro model | Terbit: [Naskah](ch08-01a-radv-aco.md) |
| MDE09.01 | Capability perangkat dan batas vendor | K57 anv_physical_device.c/nvk_physical_device.c actual | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE09.02 | ANV, device, KMD backend dan compiler Intel | K57 anv_device.c/KMD backend i915/Xe, anv_shader_compile.c | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE09.03 | Lowering NIR ANV untuk graphics dan compute | K57 anv_nir_apply_pipeline_layout.c/anv_shader_compile.c actual | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE09.04 | NVK, device dan Nouveau winsys | K57 nvk_device.c/nvk_queue.c/nouveau winsys actual | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE09.05 | NAK compiler | K57 nvk_shader.c/nak api.rs/from_nir.rs/lib.rs actual | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE09.06 | Perbedaan antarmuka DRM kernel | K59 official DRM/Xe/Nouveau/amdgpu docs; K57 vendor backend sources | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE09.07 | Common Vulkan runtime dan backend vendor | K57 vk_device.c/vk_queue.c and vendor callback source | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE09.08 | Tabel feature dan limit independen | K57 physical device actual feature/limits independent | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE09.09 | Perbandingan semantis lintas driver | K57 vendor source actual; original driver contract model | Terbit: [Naskah](ch09-01a-anv-nvk.md) |
| MDE10.01 | BO, GEM dan namespace handle | K59 DRM GEM naming/lifetime; K57 radv_amdgpu_bo.c/nouveau_bo.c | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE10.02 | Memory type, heap dan alokasi driver | K57 radv_device_memory.c/nvk_device_memory.c/anv_allocator.c | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE10.03 | GPU virtual address, VM mapping dan residency | K59 GPUVM official; K57 nouveau winsys mapping actual | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE10.04 | CPU mapping, cache dan coherency | K59 dma-buf sync actual; K57 nvk_InvalidateMappedMemoryRanges | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE10.05 | Image tiling dan modifier | K59 DRM modifiers; K57 radv_image.c/anv_image.c/nvk_image.c | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE10.06 | Synchronization, dma_resv dan dma_fence | K59 dma_resv/dma_fence actual | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE10.07 | Resource lifetime, referensi dan eviction | K59 GEM lifetime/residency; K57 nouveau_bo.c actual | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE10.08 | External memory dan interoperabilitas | K59 external DMA-BUF docs; K57 memory/image source | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE10.09 | Source debugging dan invalidation yang aman | K57 memory source and K59 docs; original range/refcount model | Terbit: [Naskah](ch10-01a-linux-memory.md) |
| MDE11.01 | Vulkan command recording versus driver command stream | K57 radv_cmd_buffer.c actual | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.02 | Winsys, batch dan queue | K57 radv_queue.c/winsys amdgpu_cs.c actual | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.03 | DRM ioctl boundary dan UAPI | K59 Linux v6.12 UAPI amdgpu and amdgpu_cs_ioctl actual | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.04 | BO, relocation, VA dan dependencies | K57 radv_amdgpu_bo.c/radv_amdgpu_cs.c; K59 UAPI | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.05 | Syncobj binary dan timeline | K59 DRM syncobj v6.12 timeline actual | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.06 | dma_fence dan scheduler jobs | K59 Linux scheduler/dma_fence v6.12 actual | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.07 | Barriers, cache visibility versus execution | K57 radv_CmdPipelineBarrier2 actual; K59 memory semantics | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.08 | Queue priority dan scheduling bounds | K59 scheduler jobs/priority actual; original credit model | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.09 | GPU hang, reset dan device lost | K59 AMD/DRM kernel docs; K57 vk_queue.c and driver loss | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE11.10 | Deterministic trace validation | K57/K59 actual source; original deterministic trace model | Terbit: [Naskah](ch11-01-command-submission-kernel.md) |
| MDE12.01 | Common Mesa WSI | K57 wsi_common.c actual | Terbit: [Naskah](ch12-01-wsi-interoperability.md) |
| MDE12.02 | X11 dan Wayland surface platform backend | K57 wsi_common_x11.c/wsi_common_wayland.c actual | Terbit: [Naskah](ch12-01-wsi-interoperability.md) |
| MDE12.03 | Swapchain image allocation dan DRM modifier | K57 wsi_common_drm.c/modifier handling; K59 DRM | Terbit: [Naskah](ch12-01-wsi-interoperability.md) |
| MDE12.04 | Acquire/present contract dalam implementation | K57 wsi_common.c and platform backend acquire/present | Terbit: [Naskah](ch12-01-wsi-interoperability.md) |
| MDE12.05 | Per-image ownership, semaphore tracking dan present fences | K57 wsi_common.c, K54/K55 semaphore/present docs | Terbit: [Naskah](ch12-01-wsi-interoperability.md) |
| MDE12.06 | External memory dan synchronization FD sharing | K57 wsi_signal_dma_buf_from_semaphore; K59 dma-fence external FD | Terbit: [Naskah](ch12-01-wsi-interoperability.md) |
| MDE12.07 | Zink dan Venus versus native driver | K57 zink_context.c and vn_queue.c actual | Terbit: [Naskah](ch12-01-wsi-interoperability.md) |
| MDE12.08 | Platform limitation dan diagnostic | K57 WSI platform source; original lifecycle tests | Terbit: [Naskah](ch12-01-wsi-interoperability.md) |
| MDE13.01 | Exact source build dengan Meson/Ninja dan staging | K57 meson.options, docs/meson.rst actual; unexecuted source staging | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE13.02 | Minimal reproduction dan environment variables | K57 docs/envvars.rst actual; original repro | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE13.03 | Mesa shader dan NIR unit tests | K57 src/compiler/nir/meson.build and tests/dce_tests.cpp actual | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE13.04 | CTS dEQP selection, version dan conformance distinction | K60 VK-GL-CTS vulkan-cts-1.4.4.0 README/mustpass selected actual | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE13.05 | Driver hang atau misrendering: safe debugging | K57 official GPU debugging docs and safe scopes | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE13.06 | Regression bisect | K57 source and official git workflow; original bisect model | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE13.07 | Test matrix dan platform evidence | K57 docs/ci/index.rst actual; original matrix | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE13.08 | Upstream patch/issue process, style dan tests | K57 docs/submittingpatches.rst actual; no submitted patch | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE13.09 | Review dan responsible release evidence | K57 review/release guidance actual; original readiness model | Terbit: [Naskah](ch13-01-testing-debug-contribution.md) |
| MDE14.01 | Provenance source archive resmi | K57 release notes official archive and pinned source hashes; actual archive audit | Terbit: [Naskah](ch14-01a-mesa-source-runtime-capstone.md) |
| MDE14.02 | Trace source actual: pipeline compute Lavapipe | K57 lvp_pipeline.c and spirv_to_nir.c actual | Terbit: [Naskah](ch14-01a-mesa-source-runtime-capstone.md) |
| MDE14.03 | Trace source actual: command, submit dan eksekusi | K57 lvp_device.c, lvp_execute.c actual | Terbit: [Naskah](ch14-01a-mesa-source-runtime-capstone.md) |
| MDE14.04 | Menjalankan ulang shader dan menangkap jejak translator | K57 spirv_to_nir.c mesa_spirv_debug_init actual; K55 tools; GEV host runtime trace | Terbit: [Naskah](ch14-01a-mesa-source-runtime-capstone.md) |
| MDE14.05 | NIR DCE model dan penalaran sebelum usulan patch | K57 nir_opt_dce.c actual; original 1681 oracle model | Terbit: [Naskah](ch14-01a-mesa-source-runtime-capstone.md) |
| MDE14.06 | Gerbang kesiapan belajar dan kontribusi | All prior domains evidence and K57 contribution docs actual; scope | Terbit: [Naskah](ch14-01a-mesa-source-runtime-capstone.md) |
| MDE14.07 | Evaluasi integratif dan gerbang akhir kurikulum | Integrative MDE01–14.06 original 65 questions and five cases | Terbit: [Naskah](ch14-02-final-assessment.md) |

[Daftar bab](README.md) · [Register sumber](../../REFERENCES.md). Manifest file source exact tersedia sebagai source-files.json di repositori/ZIP. Kelengkapan peta tidak menggantikan uji runtime, CTS dan review.
