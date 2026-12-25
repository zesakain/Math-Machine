# Peta cakupan Graphics Engineering & Vulkan

**135/135 unit naskah; GEV-v1, 15 bab.** Cakupan terpilih PBRT4 actual dan Khronos Vulkan specification v1.4.372 (exact commit 52a587d618bb7be59f3ed023843ac813c65c2247), termasuk teori CPU, shaders, dan application API. Bukan pembacaan lengkap setiap textbook atau jaminan GPU/performa/WSI/CTS. Fixture software compute target subset Vulkan 1.0, bukan seluruh 1.4.372.

| Bab | Total | Terbit | Sisa |
|---|---:|---:|---:|
| GEV01 — Fondasi citra, scene dan sampling | 8 | 8 | 0 |
| GEV02 — Transformasi, kamera dan clipping | 9 | 9 | 0 |
| GEV03 — Rasterisasi, coverage dan depth | 9 | 9 | 0 |
| GEV04 — Tekstur, color space dan filtering | 9 | 9 | 0 |
| GEV05 — Radiometri, material dan BRDF | 9 | 9 | 0 |
| GEV06 — Ray intersection, BVH dan tracer CPU | 9 | 9 | 0 |
| GEV07 — Transport cahaya dan path tracing | 10 | 10 | 0 |
| GEV08 — GPU, shader dan SPIR-V | 9 | 9 | 0 |
| GEV09 — Vulkan instance, device, queue dan capability | 9 | 9 | 0 |
| GEV10 — Resource, memory dan descriptor | 10 | 10 | 0 |
| GEV11 — Command, synchronization dan lifecycle | 10 | 10 | 0 |
| GEV12 — Graphics pipeline dan rendering | 10 | 10 | 0 |
| GEV13 — WSI, swapchain dan frame lifecycle | 9 | 9 | 0 |
| GEV14 — Compute, diagnostic dan engineering | 9 | 9 | 0 |
| GEV15 — Proyek software Vulkan dan evaluasi akhir | 6 | 6 | 0 |

## Audit per unit

| ID | Unit | Sumber aktual / pengembangan | Status |
|---|---|---|---|
| GEV01.01 | Rendering dan masalah invers | K53 PBRT4 §1.2 actual photorealistic rendering model | Terbit: [Naskah](ch01-01-graphics-principles.md) |
| GEV01.02 | Scene, mesh dan primitive | K53 PBRT4 §1.2 actual geometry/rendering; original cross product | Terbit: [Naskah](ch01-01-graphics-principles.md) |
| GEV01.03 | Pixel, sample dan citra diskret | K53 PBRT4 §8.1 sample/reconstruction; K54 resources; original padded offset | Terbit: [Naskah](ch01-01-graphics-principles.md) |
| GEV01.04 | Geometri kamera dan visibilitas | K53 PBRT4 §1.2 camera rays; original simple pinhole model | Terbit: [Naskah](ch01-01-graphics-principles.md) |
| GEV01.05 | Warna linear dan encoding tampilan | K53 PBRT4 §4.6 actual color/spectrum; K56 Khronos data format transfer | Terbit: [Naskah](ch01-01-graphics-principles.md) |
| GEV01.06 | Sampling, rekonstruksi dan aliasing | K53 PBRT4 §8.1 actual sampling and reconstruction; original area oracle | Terbit: [Naskah](ch01-01-graphics-principles.md) |
| GEV01.07 | Dua pendekatan: rasterization dan ray tracing | K53 PBRT4 §1.2 ray-tracing model; K54 rasterization chapters | Terbit: [Naskah](ch01-01-graphics-principles.md) |
| GEV01.08 | Oracle pertama: sample dan buffer CPU | K53 PBRT4 §§1.2,4.6,8.1; original CPU oracle | Terbit: [Naskah](ch01-01-graphics-principles.md) |
| GEV02.01 | Koordinat homogen | K53 PBRT4 §§3.1,3.9 | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV02.02 | Matriks affine dan komposisi | K53 PBRT4 §§3.9,3.10 | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV02.03 | Basis kamera dan view | K53 PBRT4 §5.2 camera model; §3.9 | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV02.04 | Derivasi proyeksi perspektif | K53 PBRT4 §5.2; K54 vertexpostproc clip coordinates | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV02.05 | Proyeksi ortografis | K53 PBRT4 §5.2 projective camera | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV02.06 | Clip space Vulkan | K54 vertexpostproc actual default clip volume and extension | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV02.07 | Homogeneous clipping | K54 vertexpostproc actual clipping/interpolants | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV02.08 | NDC dan viewport | K54 vertexpostproc actual viewport/depth | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV02.09 | Transformasi normal dan handedness | K53 PBRT4 §3.10; K54 vertexpostproc | Terbit: [Naskah](ch02-01a-transforms-camera.md) |
| GEV03.01 | Edge function triangle | K54 primsrast actual coverage/area; original edge function | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV03.02 | Winding dan face culling | K54 primsrast actual frontFace/cullMode | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV03.03 | Signed area dan barycentric coordinates | K54 primsrast actual signed area; original barycentric | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV03.04 | Sample pixel dan aturan shared edge | K54 primsrast actual shared-edge coverage; original convention | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV03.05 | Atribut perspective-correct | K54 primsrast interpolation actual; original derivation | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV03.06 | Depth buffer dan pengujian | K54 fragops depth test, vertexpostproc viewport; original reverse Z | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV03.07 | Viewport, scissor dan batas image | K54 primsrast/fragops scissor, viewport | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV03.08 | MSAA, coverage mask dan sample shading | K54 primsrast raster samples, fragops; original masks | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV03.09 | CPU rasterizer oracle | K54 primsrast/fragops; original exhaustive CPU oracle | Terbit: [Naskah](ch03-01a-rasterization-depth.md) |
| GEV04.01 | Image texture, koordinat UV dan addressing | K53 PBRT4 §§10.1,10.4; K54 samplers/textures | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV04.02 | Nearest dan interpolasi bilinear | K53 PBRT4 §10.4 image texture; K54 textures | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV04.03 | Mipmapping, footprint dan turunan | K53 PBRT4 §10.4 filtering footprint, §8.1 | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV04.04 | Trilinear dan anisotropic filtering | K53 PBRT4 §10.4; K54 samplers anisotropy | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV04.05 | Ruang warna, linear light dan sRGB | K53 PBRT4 §4.6; K56 Khronos Data Format §13.3 | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV04.06 | Alpha straight dan premultiplied blending | K54 framebuffer/blending format; K56 glTF §5.22.2 | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV04.07 | HDR, exposure dan tone mapping | K53 PBRT4 §4.6 color; original tone mapping | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV04.08 | Format tekstur, kompresi dan dukungan fitur | K54 formats/features/images actual compression/feature support | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV04.09 | Aliasing, sampling dan rekonstruksi | K53 PBRT4 §8.1; K53 §10.4 | Terbit: [Naskah](ch04-01a-textures-color.md) |
| GEV05.01 | Flux, intensity, irradiance dan radiance | K53 PBRT4 §4.1 radiometry actual | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV05.02 | Sudut ruang, proyeksi dan hukum kosinus | K53 PBRT4 §4.1 solid angle/cos; original integral | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV05.03 | Spektrum, representasi RGB dan keterbatasan | K53 PBRT4 §4.6 Color intro/XYZ | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV05.04 | BSDF, BRDF dan satuan | K53 PBRT4 §§4.3.1,9.1.1 actual BRDF/BTDF/orientation | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV05.05 | Penyusunan model diffuse Lambert | K53 PBRT4 §9.2 Diffuse Reflection; original Lambert integral | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV05.06 | Fresnel, dielectric dan conductor | K53 PBRT4 §§9.3.1–2,9.3.4–6 Fresnel, dielectric/conductor | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV05.07 | Microfacet, distribusi, masking dan shadowing | K53 PBRT4 §§9.6.1–4,9.4,9.7 selected; original normalization | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV05.08 | PBR metallic–roughness | K56 Khronos glTF2 §§3.9.2,5.22; K53 PBRT4 Reflection Models selected | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV05.09 | Direct illumination dan visibility | K53 PBRT4 §§12.2,12.4 point/area lights; original visibility estimator | Terbit: [Naskah](ch05-01a-radiometry-materials.md) |
| GEV06.01 | Parameter ray dan transformasi | K53 PBRT4 §§3.10,6.1 | Terbit: [Naskah](ch06-01a-ray-shape-intersections.md) |
| GEV06.02 | Interseksi sphere dan akar kuadrat stabil | K53 PBRT4 §6.2 sphere intersection | Terbit: [Naskah](ch06-01a-ray-shape-intersections.md) |
| GEV06.03 | Interseksi triangle dan barycentric coordinates | K53 PBRT4 §6.5.3 triangle intersection | Terbit: [Naskah](ch06-01a-ray-shape-intersections.md) |
| GEV06.04 | AABB dan metode slab | K53 PBRT4 §6.1/6.8 actual bounds/slabs | Terbit: [Naskah](ch06-01a-ray-shape-intersections.md) |
| GEV06.05 | Closest hit, interval t dan self-intersection | K53 PBRT4 §§6.2,6.5.3,6.8; original closest hit | Terbit: [Naskah](ch06-01a-ray-shape-intersections.md) |
| GEV06.06 | Konstruksi BVH | K53 PBRT4 §7.3 BVH construction | Terbit: [Naskah](ch06-01b-bvh-cpu-tracer.md) |
| GEV06.07 | Traversal BVH | K53 PBRT4 §7.3 traversal | Terbit: [Naskah](ch06-01b-bvh-cpu-tracer.md) |
| GEV06.08 | Surface area heuristic dan biaya | K53 PBRT4 §7.3 SAH | Terbit: [Naskah](ch06-01b-bvh-cpu-tracer.md) |
| GEV06.09 | Batas robust dan CPU tracer | K53 PBRT4 §§6.1–6.8,7.3 selected; original CPU oracle | Terbit: [Naskah](ch06-01b-bvh-cpu-tracer.md) |
| GEV07.01 | Rendering equation, BRDF dan faktor cosine | K53 PBRT4 §§13.1,4.1,9.2 actual transport | Terbit: [Naskah](ch07-01a-rendering-equation-sampling.md) |
| GEV07.02 | Estimator Monte Carlo dan support PDF | K53 PBRT4 §§2.1.1–4,2.2.2–4 actual MC | Terbit: [Naskah](ch07-01a-rendering-equation-sampling.md) |
| GEV07.03 | PDF solid angle dan area | K53 PBRT4 §§2.1–2.3, A.5.1–3 PDF conversion; original derivation | Terbit: [Naskah](ch07-01a-rendering-equation-sampling.md) |
| GEV07.04 | Importance sampling | K53 PBRT4 §2.2.2–4 importance | Terbit: [Naskah](ch07-01a-rendering-equation-sampling.md) |
| GEV07.05 | Sampling cosine hemisphere | K53 PBRT4 A.5.1–3 cosine hemisphere | Terbit: [Naskah](ch07-01a-rendering-equation-sampling.md) |
| GEV07.06 | Direct lighting dan visibilitas | K53 PBRT4 §§13.1–13.4 direct lighting | Terbit: [Naskah](ch07-01b-direct-mis-path-tracing.md) |
| GEV07.07 | Multiple importance sampling dan bobot | K53 PBRT4 §2.2–2.3,13.1–4 MIS | Terbit: [Naskah](ch07-01b-direct-mis-path-tracing.md) |
| GEV07.08 | Path throughput dan bounce | K53 PBRT4 §§13.1–4 path throughput | Terbit: [Naskah](ch07-01b-direct-mis-path-tracing.md) |
| GEV07.09 | Russian roulette dan unbiasedness | K53 PBRT4 §§2.2.2–4,13.1–4 Russian roulette | Terbit: [Naskah](ch07-01b-direct-mis-path-tracing.md) |
| GEV07.10 | Varians, konvergensi dan bias denoise | K53 PBRT4 §§2.1–2.3,13.1–4; K56 OIDN RT filter docs; original variance model | Terbit: [Naskah](ch07-01b-direct-mis-path-tracing.md) |
| GEV08.01 | Perangkat GPU dan pengajuan pekerjaan | K54 shaders/devsandqueues actual; K56 NVIDIA CUDA architecture vendor model | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV08.02 | SIMT, subgroup dan warp | K55 Vulkan Guide subgroups, K56 NVIDIA SIMT | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV08.03 | Antarmuka vertex dan fragment shader | K54 shaders/interfaces actual | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV08.04 | Workgroup compute dan indeks | K54 dispatch/limits actual; original invocation model | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV08.05 | Registers, shared memory dan coalescing | K56 official CUDA coalescing vendor model; K54 limits | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV08.06 | Tahapan shader dan batas perangkat | K54 shaders/limits actual | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV08.07 | SPIR-V, environment dan entry point | K54 spirvenv; K55 official SPIR-V introduction | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV08.08 | GLSL layout, binding dan validasi | K54 interfaces, K55 shader_memory_layout and validator | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV08.09 | Divergence, derivative dan constraint race | K54 shader/spirvenv and K56 SIMT vendor model; original divergence constraints | Terbit: [Naskah](ch08-01a-gpu-shaders.md) |
| GEV09.01 | API, loader, layer dan implementasi | K54 fundamentals host/device, execution, object model; official loader Guide | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV09.02 | Core version dan extension | K54 v1.4.372 snapshot and current versions Guide; original core1.0 boundary | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV09.03 | VkInstance dan daftar instance extension | K54 initialization instances, enabled layer/extension | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV09.04 | VkPhysicalDevice, properties, features dan limits | K54 devsandqueues Physical Devices and limits | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV09.05 | Queue family dan pemilihan pekerjaan | K54 devsandqueues Queue Family Properties | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV09.06 | Logical device, enable feature dan queue handle | K54 devsandqueues Device Creation, Queue Creation | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV09.07 | Handle, lifetime dan aturan valid usage | K54 fundamentals Object Model/Object Lifetime/Valid Usage | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV09.08 | Result codes, device loss dan strategi diagnostik | K54 fundamentals valid usage, devsandqueues Lost Device | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV09.09 | Model pemilihan device yang dapat diuji | K54 devsandqueues device discovery/queues; original CPU model | Terbit: [Naskah](ch09-01-vulkan-device-contract.md) |
| GEV10.01 | Buffer, image, extent dan format | K54 resources buffer/image/format | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.02 | Memory type dan heap | K54 memory Device Memory Properties | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.03 | Memory requirements dan alignment | K54 resources memory requirements and memory alignment | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.04 | Allocation dan bind | K54 memory allocation/resources bind | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.05 | Host-visible, coherent dan noncoherent | K54 memory Host Access; K55 sync examples | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.06 | Staging upload dan readback | K54 memory/resources, K55 Synchronization Examples | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.07 | Subresource dan image layout | K54 resources image subresources and synchronization layouts | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.08 | Image view dan sampler | K54 resources image views, samplers | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.09 | Descriptor layout, pool, set dan update | K54 descriptorsets layout/pool/update | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV10.10 | Masa hidup resource dan batas | K54 fundamentals Object Lifetime, memory limits | Terbit: [Naskah](ch10-01a-memory-resources.md) |
| GEV11.01 | Command pool, buffer dan lifecycle | K54 cmdbuffers lifecycle/command pool | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.02 | Queue submit dan fence | K54 devsandqueues Queue Submission, synchronization Fences | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.03 | Execution dependency dan memory dependency | K54 synchronization Execution and Memory Dependencies | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.04 | Pipeline stages dan access masks | K54 synchronization Pipeline Stages/Access Types | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.05 | Image layout transition | K54 synchronization Image Layout Transitions | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.06 | Semaphore binary dan timeline | K54 synchronization Semaphores | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.07 | Barrier2 dan synchronization2 | K54 synchronization Pipeline Barriers, synchronization2 | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.08 | Queue family ownership | K54 synchronization memory range barriers/ownership, K55 Queues | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.09 | Frame in flight dan aturan reuse | K54 cmdbuffers pending + K55 sync examples | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV11.10 | Hazard, validator dan pembuktian | K54 synchronization, K55 sync examples; original hazard model | Terbit: [Naskah](ch11-01a-command-sync.md) |
| GEV12.01 | Vertex input dan primitive assembly | K54 pipelines Vertex Input State, interfaces | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.02 | Vertex shader dan fragment interface | K54 interfaces, pipelines shader state | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.03 | Pipeline layout, descriptor dan push constant | K54 descriptorsets Pipeline Layouts/Push Constants | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.04 | Fixed-function raster state | K54 primsrast/pipelines raster state | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.05 | Depth dan stencil | K54 fragops depth/stencil | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.06 | Blending dan attachment format | K54 framebuffer/fragment output blend | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.07 | Dynamic versus static pipeline state | K54 pipelines Dynamic State | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.08 | Render pass, subpass dan dynamic rendering | K54 renderpass Dynamic Rendering and subpasses | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.09 | Depth/color image transitions | K54 synchronization Image Layout Transitions, resources | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV12.10 | Shader/pipeline cache dan resource lifetime | K54 pipelines Pipeline Cache/Destruction, fundamentals lifetime | Terbit: [Naskah](ch12-01-graphics-pipelines.md) |
| GEV13.01 | Platform surface dan capabilities | K54 WSI surface capabilities | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV13.02 | Swapchain formats, color space dan present modes | K54 WSI swapchain formats/colorspace/present modes | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV13.03 | Image count dan extent | K54 WSI image count/extent | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV13.04 | Acquire synchronization | K54 WSI acquire next image | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV13.05 | Submit dan present sequence | K54 WSI queue present/submit; synchronization | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV13.06 | Per-frame versus per-image semaphore reuse hazards | K54 WSI; K55 Guide Swapchain Semaphore Reuse | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV13.07 | OUT_OF_DATE, SUBOPTIMAL, recreate dan minimized | K54 WSI result status/recreation | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV13.08 | Queue ownership dan surface present support | K54 WSI present support, devsandqueues ownership | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV13.09 | Frame pacing dan teardown | K54 WSI teardown; K55 present semaphore guide | Terbit: [Naskah](ch13-01-wsi-frame-lifecycle.md) |
| GEV14.01 | Compute pipeline dan workgroup sizes | K54 dispatch, pipelines compute, limits | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV14.02 | Storage buffer, SSBO dan layout | K54 interfaces shader storage/layout; K55 layout | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV14.03 | Dispatch bounds dan barriers | K54 dispatch and synchronization, K55 examples | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV14.04 | Transfer dan readback | K54 memory/transfer synchronization | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV14.05 | GPU versus CPU timing dan timestamp query | K54 queries timestamp availability and validity | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV14.06 | Validation layer dan debug labels | K54 fundamentals usage validation; K55 validation overview | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV14.07 | Shader reflection dan SPIR-V validation | K55 SPIRV-Tools official validator, K54 spirvenv | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV14.08 | Device loss, recovery dan capability query | K54 devsandqueues Lost Device/capability | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV14.09 | Reproducible captures, benchmark dan diagnostics | K54 queries/device status; original benchmark/repro model | Terbit: [Naskah](ch14-01-compute-engineering.md) |
| GEV15.01 | Kontrak workload dan oracle | K54 dispatch, shaders, limits; original oracle | Terbit: [Naskah](ch15-01a-vulkan-compute-capstone.md) |
| GEV15.02 | Shader dan interface storage buffer | K54 interfaces, descriptorsets, spirvenv; K55 compiler/validator; original shader | Terbit: [Naskah](ch15-01a-vulkan-compute-capstone.md) |
| GEV15.03 | Host program, memory dan sinkronisasi | K54 memory, descriptorsets, pipelines, cmdbuffers, synchronization; original host | Terbit: [Naskah](ch15-01a-vulkan-compute-capstone.md) |
| GEV15.04 | Reproduksi dan interpretasi bukti | K54 fundamentals Valid Usage, K55 validator; original software smoke/evidence | Terbit: [Naskah](ch15-01a-vulkan-compute-capstone.md) |
| GEV15.05 | Dari compute menuju renderer dan driver | K54 graphics/WSI, K55 guide; scope and next driver lessons | Terbit: [Naskah](ch15-01a-vulkan-compute-capstone.md) |
| GEV15.06 | Evaluasi lintas rendering dan API | Integrative GEV01–15.05 original 65 questions and 4 case rubrics | Terbit: [Naskah](ch15-02-final-assessment.md) |

[Daftar bab](README.md) · [Register sumber](../../REFERENCES.md). Bukti fixture dicatat di GitHub Actions; pemeriksaan struktur dan formula tidak menggantikan validasi semantik/device.
