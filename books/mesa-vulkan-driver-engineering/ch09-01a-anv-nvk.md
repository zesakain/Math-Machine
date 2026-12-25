# Bab 9.1 A — Perbandingan ANV, NVK dan RADV

## MDE09.01 — Capability perangkat dan batas vendor

Capability adalah kemampuan yang dilaporkan perangkat/driver. Sebuah aplikasi Vulkan harus meminta fitur yang diperlukan dan menguji nilai limit yang relevan. Nama vendor tidak cukup.

Misalkan A mendukung feature F dan subgroup maksimum 64; B mendukung F dan maksimum 32. Program yang memerlukan F dan subgroup 64 belum tentu portable pada B. Jika shader dapat memakai algoritme alternatif, pilih berdasarkan query, bukan nama vendor.

NVK nvk_get_device_features bahkan membedakan chip tertentu dalam generasi yang sama. Ini contoh konkret bahwa nama generasi saja tidak menentukan seluruh tabel feature.

## MDE09.02 — ANV, device, KMD backend dan compiler Intel

ANV adalah driver Vulkan Mesa untuk Intel. Source anv_physical_device_try_create membuka node DRM. anv_CreateDevice menginisialisasi logical device. anv_device_setup_context_or_vm memilih jalur i915 atau Xe menurut kmd_type.

anv_kmd_backend_get di anv_kmd_backend.c mengembalikan backend I915/XE dan jalur stub tertentu. Jangan menyamakan stub dengan GPU fisik. Pada source, subdirectory i915 dan xe memiliki implementasi berbeda.

Compiler Intel berada pada jalur terpisah dari administrasi device. Source anv_shader_compile.c memanggil brw_compile atau jay_compile bila intel_use_jay mengizinkan. Tidak sah menyebut ANV hanya memiliki satu backend compiler pada revisi tersebut.

## MDE09.03 — Lowering NIR ANV untuk graphics dan compute

NIR common tidak menghilangkan kebutuhan lowering yang khusus driver. anv_nir_apply_pipeline_layout menghubungkan representasi resource dengan layout pipeline ANV. Source compile membangun key stage, robustness dan parameter linking, termasuk fragment/tessellation/mesh.

Dokumentasi ANV membedakan state pipeline yang relatif statik dan dynamic state emission. Binding table dan surface state mempunyai representasi hardware yang diurus driver; descriptor Vulkan tidak identik dengan satu register.

Compute tidak memakai alur rasterizer, namun tetap membutuhkan program key, workgroup size, resource binding dan dispatch state. Stage key dapat memengaruhi binary.

## MDE09.04 — NVK, device dan Nouveau winsys

NVK adalah driver Vulkan Mesa NVIDIA. Kernel Nouveau menyediakan antarmuka DRM yang berbeda dari driver proprietary dan dari amdgpu/i915/Xe.

nvk_physical_device.c mengisi feature/extension/properties. nvk_device.c menyediakan state device, dan nvk_queue_submit_exec memproses submission, termasuk flush map tabel descriptor dan upload shader yang relevan. Source nouveau/winsys/nouveau_device.c menyediakan fungsi seperti nouveau_ws_device_new.

Dokumentasi NVK revisi ini menyebut batas kernel Linux 6.6 untuk dukungan driver. Itu tidak membuktikan setiap kernel/GPU/firmware lokal berfungsi; uji konfigurasi aktual.

## MDE09.05 — NAK compiler

NAK adalah backend shader compiler NVK. nvk_preprocess_nir memanggil nak_preprocess_nir, dengan lowering spesifik stage seperti input attachment fragment. nvk_shader.c memanggil nak_compile_shader dan menerima kode serta informasi shader.

src/nouveau/compiler/nak/lib.rs mendaftarkan modul from_nir, ir, liveness, assign_regs, legalization dan optimasi/scheduling. api.rs memuat nak_compile_shader_internal; from_nir.rs mencabangkan lowering nir_op_iadd menurut bit size. Ini source Rust dengan antarmuka ke C, bukan berarti seluruh NVK ditulis Rust.

Semantik operasi integer 32/64 bit perlu dijaga sekalipun backend mengeluarkan jumlah instruksi berbeda. Tidak perlu menebak instruction opcode GPU.

## MDE09.06 — Perbedaan antarmuka DRM kernel

Linux DRM memberi kerangka umum render nodes, memory sharing dan ioctl. UAPI spesifik driver tetap berbeda. AMD menggunakan amdgpu, Intel memakai i915 atau Xe sesuai perangkat dan konfigurasi, NVK menggunakan Nouveau.

IOCTL adalah operasi kontrol pada file descriptor. Jenis argumen, struktur resource, context/VM, synchronization dan error handling berbeda antar KMD. Jangan mengirim struktur ioctl vendor A ke vendor B. Gunakan backend yang cocok.

Intel Xe memiliki dokumentasi memory management dan execution queues; Nouveau dokumentasi NVKM; AMD dokumentasi core infrastructure. Ketiga dokumen membantu memahami batas kernel, bukan manual lengkap firmware.

## MDE09.07 — Common Vulkan runtime dan backend vendor

Mesa memiliki kode common pada src/vulkan/runtime. vk_device_init menginisialisasi bagian device common; vk_queue_init menyiapkan objek queue, lock, index dan mode submit. vk_queue_submit_alloc menyiapkan data submission.

Driver dapat menyisipkan operasi khusus di atas runtime common. Karena itu bug validasi object lifetime yang dapat ditelusuri ke routine common mungkin berdampak beberapa backend, sedangkan bug lowering target mungkin hanya backend tertentu. Jangan menyimpulkan cakupan tanpa reproduksi.

Gunakan pola debugging: cek call graph dan state common dahulu, lalu jalur khusus driver di mana data berubah.

## MDE09.08 — Tabel feature dan limit independen

Feature table memberi flag kemampuan. Extension table menyatakan dukungan extension. Properties/limits memberi nilai seperti alignment, jumlah descriptor atau ukuran subgroup. Hubungan masing-masing mengikuti Vulkan dan syarat fitur/extension.

nvk_get_device_extensions, nvk_get_device_features dan nvk_get_device_properties merupakan tiga lokator berbeda. anv_physical_device_init_heaps mengisi informasi heap yang bergantung perangkat. Jangan mengubah satu flag demi membuat aplikasi lolos validasi tanpa memastikan seluruh implementasi memenuhi kontrak.

Tabel di dokumentasi adalah peta awal, bukan pengganti query runtime. Sertakan revision Mesa, kernel, firmware, hardware dan enabled features pada laporan.

## MDE09.09 — Perbandingan semantis lintas driver

Perbandingan semantis memakai input yang valid dan oracle yang sama: misalnya compute menghasilkan integer tertentu, atau citra dibanding toleransi yang dijustifikasi. Floating point, filter, rasterization dan operasi implementation-dependent perlu oracle yang sesuai spesifikasi, bukan menuntut byte identik universal.

Jika RADV benar dan NVK salah pada input tertentu, itu bukti kasus reproduksi pada konfigurasi yang diuji, bukan bukti RADV selalu benar atau NVK selalu lebih lambat. Jika semua driver berbeda, cek undefined behavior aplikasi, state shader dan oracle dahulu.

Model CPU berikut mengecek feature negotiation dan oracle terdefinisi. Ini tidak melakukan query, compile atau dispatch driver.

<!-- python-test: mde09-driver-model -->
```python
drivers=[
    {"name":"A","features":{"compute","f"},"max_local":64},
    {"name":"B","features":{"compute","f"},"max_local":32},
    {"name":"C","features":{"compute"},"max_local":128},
]
def accepts(d,required,local):
    return required<=d["features"] and 0<local<=d["max_local"]
assert [d["name"] for d in drivers if accepts(d,{"f"},64)]==["A"]
assert [d["name"] for d in drivers if accepts(d,{"f"},32)]==["A","B"]
def oracle(xs):
    return [(x*3+1)%256 for x in xs]
xs=[0,2,255]
assert oracle(xs)==[1,7,254]
def matches(got):
    return got==oracle(xs)
assert matches([1,7,254])
assert not matches([1,7,255])
```

### Rujukan source

K57 Mesa tag mesa-26.2.4, object 3c479d6ab629eb9f6e2219fc77173058798e9795 → commit 96cb43121031992b85767f9c1be8f3f48e22b1d2. [Pohon upstream](https://gitlab.freedesktop.org/mesa/mesa/-/tree/96cb43121031992b85767f9c1be8f3f48e22b1d2). Transport mirror chaotic-cx/mesa-mirror. Blob aktual:

- [ANV docs](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/docs/drivers/anv.rst) 3e6b4b343e6ddd676fd3df81b660bea33c43a669, Binding Model, Pipeline state emission.
- src/intel/vulkan/anv_physical_device.c 86a86f72264042914dee81cb765c8894258f4d37; anv_physical_device_try_create, anv_physical_device_init_heaps; anv_device.c 58b7b36861665b9e4dc3f0c7d4fab03d60a62a77; anv_device_setup_context_or_vm; anv_kmd_backend.c 8ce882bba26aea281fcfc05ecdca36882cd5bb0a; anv_kmd_backend_get.
- src/intel/vulkan/i915/anv_kmd_backend.c d7e4e38e88a781eb3b795945b75da0a343c2a05f; xe/anv_kmd_backend.c 08252478ac296d2f8ed1d2318c32951cc2fefb1a.
- src/intel/vulkan/anv_shader_compile.c ea04075bacee1abdd41c73308dc91011a65144d8; anv_shader_hash_state, brw_compile/jay_compile; anv_nir_apply_pipeline_layout.c d77dce1c1c9b8beb8c591d0bbb664deb3daa9742.
- [NVK docs](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/docs/drivers/nvk.rst) 21475984595b7ecb61f376bc92e8ec7560dd5d64, Hardware, Kernel requirements, Debugging.
- src/nouveau/vulkan/nvk_physical_device.c 71242e72cd91dc34258f161860ee551394799f99; nvk_get_device_extensions/features/properties; nvk_device.c 40decf9b119e975f7743c63cee9b2335dbd70566; nvk_queue.c 4061705eb56056ba336bcf84ae7977d99fb5535b; nvk_queue_submit_exec; nvk_shader.c 6f649f8572649d11ec15895d188a47da9796da34; nvk_preprocess_nir, nak_compile_shader.
- src/nouveau/winsys/nouveau_device.c f5ad9d5db0f15d52162585258bda7bffc765e52a; nouveau_ws_device_new.
- src/nouveau/compiler/nak/lib.rs 55cb3e17d165377a0c99e9cba2661997e65a8ffa; api.rs f091e3d3702c648dd0e3ec61f0cc019f6cf102fc; from_nir.rs fa3dd21f507138cdf5efbf00242c6350e717ed53, nir_op_iadd.
- src/vulkan/runtime/vk_device.c 1b422dc8a6c5e8aab69622f13ac647a55f193087; vk_device_init; vk_queue.c b6b8ba7e2b4d5b8a3f29f8d190a2fa7f5e5c9d33; vk_queue_init, vk_queue_submit_alloc.
- K59 [DRM UAPI](https://docs.kernel.org/gpu/drm-uapi.html), [Xe](https://docs.kernel.org/gpu/xe/index.html), [Nouveau](https://docs.kernel.org/gpu/nouveau.html), [AMDGPU core](https://docs.kernel.org/gpu/amdgpu/driver-core.html).

## Latihan

1. Nama vendor cukup untuk feature?
2. F didukung tetapi limit local 32; program local64?
3. Feature query berasal dari apa?
4. Apa ANV?
5. ANV KMD bisa apa?
6. Apa kegunaan stub?
7. anv_CreateDevice menginisialisasi apa?
8. BRW satu-satunya backend pada revisi ini?
9. Apa fungsi anv_nir_apply_pipeline_layout?
10. Graphics dan compute sama state rasterizer?
11. Descriptor Vulkan identik register tunggal?
12. Kenapa key tahap penting?
13. Apa NVK?
14. KMD terkait NVK Linux?
15. nvk_queue_submit_exec mem-flush apa sebelum kerja yang relevan?
16. Apakah kernel 6.6 membuktikan setiap perangkat berjalan?
17. Backend compiler NVK?
18. NAK menggunakan bahasa apa dalam source yang dibaca?
19. Apakah semua NVK Rust?
20. from_nir membedakan iadd berdasarkan apa?
21. Mengapa opcode target tidak ditebak?
22. IOCTL adalah apa?
23. Boleh memakai ioctl vendor A pada driver B?
24. DRM common menghilangkan semua vendor difference?
25. Apa fungsi vk_queue_init?
26. Apa fungsi vk_queue_submit_alloc?
27. Bug common pasti berdampak semua driver?
28. Fitur table sama properties?
29. Limit 32 dan fitur benar, requirement local64 valid?
30. Extension tersedia menjamin semua fitur extension aktif?
31. Mengapa flag feature tidak boleh diaktifkan paksa?
32. Apakah dokumentasi mengganti runtime query?
33. Oracle integer modulo 256 untuk x=4,3x+1?
34. x=255?
35. Citra driver berbeda satu LSB selalu bug?
36. Satu kegagalan backend membuktikan semua perangkat gagal?
37. Semua driver gagal sama, apa cek pertama?
38. Model menguji feature A/B/C nyata?
39. Apa bukti runtime butuh?
40. Apa informasi penting pada laporan?

## Evaluasi

1. Driver A F+64, B F+32, C tanpa F+128. Program F+48 memilih?
2. Bedakan ANV device/KMD dan shader backend.
3. Jelaskan NIR lowering ANV resource.
4. Jelaskan NVK→NAK berdasarkan source.
5. Mengapa satu NIR tidak satu ISA universal?
6. Apa risiko mengganti ioctl tanpa backend?
7. Bagaimana menilai bug common vs vendor?
8. Apa beda extension, feature, property?
9. Rancang oracle floating point.
10. Apa batas hasil model?

## Kunci latihan

1. Tidak.
2. Tidak memenuhi.
3. Implementasi/perangkat runtime.
4. Driver Vulkan Mesa Intel.
5. i915 atau Xe sesuai konfigurasi.
6. Jalur backend model/tes sesuai source, bukan hardware fisik.
7. Logical device.
8. Tidak; terdapat jalur JAY bersyarat.
9. Lowering resource/interface layout ke representasi ANV.
10. Tidak.
11. Tidak.
12. State/kontrak dapat memengaruhi kompilasi.
13. Driver Vulkan Mesa NVIDIA.
14. Nouveau.
15. Map descriptor table dan shader heap sesuai source.
16. Tidak.
17. NAK.
18. Rust.
19. Tidak.
20. Bit size.
21. Harus berdasarkan source/ISA dan semantik target.
22. Operasi kontrol atas file descriptor.
23. Tidak.
24. Tidak.
25. Inisialisasi bagian common queue.
26. Menyiapkan data submission.
27. Belum, perlukan reproduksi.
28. Tidak.
29. Tidak.
30. Tidak.
31. Implementasi harus memenuhi seluruh kontrak.
32. Tidak.
33. 13.
34. 254.
35. Tidak; bergantung toleransi kontrak.
36. Tidak.
37. Validitas aplikasi dan oracle, lalu shared path.
38. Tidak, data fiktif.
39. Test nyata dengan device/driver/config yang diketahui.
40. Commit, kernel, GPU, enabled features, input dan hasil.

## Kunci evaluasi

1. A saja.
2. Device memilih i915/Xe untuk interaksi kernel; compiler BRW/JAY menghasilkan code target dengan kondisi.
3. Layout Vulkan dipetakan ke representasi driver/target via pass, lalu backend menggunakan key dan lowering.
4. nvk_preprocess_nir memanggil preprocessing NAK, nvk shader compile memanggil NAK, source Rust memilih IR dan register/code.
5. Target/constraint dan state berbeda.
6. Argumen/protokol tidak cocok dengan KMD, operasi gagal atau kontrak rusak.
7. Isolasi perubahan di call graph common/target, bandingkan reproduksi terkontrol.
8. Dukungan extension, kemampuan dapat diaktifkan, dan nilai/limit yang dilaporkan.
9. Tentukan hasil sesuai operasi, rounding dan toleransi yang dijustifikasi spesifikasi; jangan menuntut bit-identik sembarang.
10. Hanya negotiation dan integer oracle fiktif; tidak membuktikan Mesa/driver nyata.
