# Bab 10.1 A — Memori GPU Linux, resource dan interoperability

## MDE10.01 — BO, GEM dan namespace handle

BO (*buffer object*) merepresentasikan penyimpanan atau objek backing yang dikelola driver. GEM (*Graphics Execution Manager*) ialah dukungan pengelolaan objek memori pada DRM, bukan hanya nama allocator userspace.

Handle GEM bersifat lokal pada DRM file, bukan identitas global objek dan bukan pointer CPU. Dua aplikasi yang membuka DRM file terpisah dapat menerima angka handle sama untuk objek berbeda; dua descriptor yang menduplikasi file description juga perlu dibedakan dari dua pembukaan independen.

PRIME/dma-buf menyediakan pertukaran file descriptor yang merujuk buffer bersama melalui kontrak kernel. Angka FD juga lokal pada tabel descriptor proses; mengirim integer tanpa memindahkan hak referensi yang sah tidak membagikan buffer.

Source nouveau_ws_bo_from_dma_buf_locked menggunakan drmPrimeFDToHandle, mencari handle pada tabel BO, dan menambah referensi jika BO sudah dikenal. Ini contoh bahwa import tidak selalu berarti membuat backing storage baru.

## MDE10.02 — Memory type, heap dan alokasi driver

Memory type Vulkan menentukan properti dan heap terkait. Driver mentranslasikan pilihan type serta flag alokasi ke kebijakan backing storage perangkat. GEM/TTM dan allocator vendor memberi mekanisme berbeda sesuai perangkat.

Source radv_alloc_memory memproses import/export dan dedicated allocation info. anv_device_alloc_bo serta nvk_AllocateMemory berada pada jalur Intel/NVIDIA yang sesuai. Jangan mengasumsikan alokasi selalu benar-benar di VRAM atau semua heap independen secara fisik.

Jika dua type merujuk heap sama berukuran 1024 unit, satu allocation 600 dan lainnya 500 tidak berarti tersedia 2048 unit hanya karena ada dua type. Ketersediaan nyata juga bergantung budget dan resource yang telah dipakai.

## MDE10.03 — GPU virtual address, VM mapping dan residency

VA adalah virtual address. GPU VM memetakan rentang VA ke backing penyimpanan dengan aturan page/mapping. Reservasi rentang address tidak selalu berarti backing telah tersedia/resident.

Residency berarti backing dapat dipakai perangkat sesuai kontrak saat operasi yang relevan; detail page fault/migrasi tergantung driver dan hardware. GPU VA bukan alamat virtual CPU. VkDeviceAddress yang valid tidak berarti host dapat dereference pointer itu.

Dokumentasi DRM GPUVM menjelaskan drm_gpuvm dan mapping drm_gpuva yang melacak GEM backing. Source radv_amdgpu_bo_va_op mengatur operasi VA AMD; nouveau_ws_bo_bind_vma menyiapkan DRM_NOUVEAU_VM_BIND_OP_MAP beserta handle/range/offset. Mekanisme berbeda, kebutuhan dasar menjaga mapping dan lifetime serupa.

Contoh model page 4096 byte: mapping backing 8192 byte pada VA 0x2000 meliputi [0x2000,0x4000). VA 0x4000 di luar range. Ini aritmetika interval, bukan format page table perangkat.

## MDE10.04 — CPU mapping, cache dan coherency

Mapping host menyediakan akses virtual CPU ke penyimpanan yang sesuai. Coherency mengatur kesesuaian tampilan data, ordering mengatur kapan akses berkonflik boleh terjadi. Keduanya bukan hal sama.

Kernel dma-buf menetapkan penanda start/end akses CPU melalui DMA_BUF_IOCTL_SYNC untuk pengelolaan coherency bila mapping dma-buf dipakai. Ini bukan mekanisme mutual exclusion; aplikasi harus menunggu pekerjaan perangkat/driver lain sesuai kontrak sebelum mengakses, lalu menerbitkan pekerjaan berikutnya setelah akses selesai. EINTR/EAGAIN pada ioctl perlu ditangani sesuai dokumentasi.

Vulkan vkFlushMappedMemoryRanges/vkInvalidateMappedMemoryRanges merupakan kontrak lain, pada allocation noncoherent Vulkan yang relevan. Jangan mencampur API. Source RADV pinned memiliki fungsi flush/invalidate yang mengembalikan sukses tanpa kerja tambahan pada jalur tersebut; source NVK mempunyai jalur invalidate dengan granularitas atom. Perbedaan itu tidak memberi aplikasi izin mengabaikan memory properties.

## MDE10.05 — Image tiling dan modifier

Tiling berarti menata texel dalam blok untuk pola akses hardware, bukan hanya matriks row-major biasa. DRM format modifier mendeskripsikan layout tertentu bersama FourCC/format, plane, offset, pitch dan parameter terkait. Modifier dapat mencakup aspek kompresi/layout yang spesifik.

Dua image berformat nominal sama dapat memiliki modifier berbeda. Mengirim dma-buf FD saja tidak memberi importer pengetahuan layout texel. Format, dimensi, plane, pitch, offset, modifier dan kemampuan penggunaan perlu disepakati.

Source radv_select_modifier memilih modifier sesuai format dan daftar yang diizinkan; nvk_get_drm_format_modifier_properties_list melaporkan properti modifier; nvk_image_plane_bind memeriksa alignment plane dan kondisi compression. Jangan menyimpulkan algoritme swizzle nyata tanpa definisi layout source yang relevan.

## MDE10.06 — Synchronization, dma_resv dan dma_fence

dma_fence merepresentasikan completion pekerjaan asinkron kernel. dma_resv mengelola himpunan fence yang terkait buffer untuk protokol implicit synchronization; detail usage category/locking merupakan kontrak kernel.

Reservation di sini bukan memesan byte heap. Ia berkaitan dengan dependency/resource synchronization. Jangan menyamakan fence kernel dengan VkFence secara langsung: driver dapat memetakan lewat sync objects, sync files atau mekanisme lain.

Device A menulis buffer, device B akan membaca. B harus memperoleh dependency completion dan visibility yang sesuai interop, bukan sekadar menerima FD. Implicit synchronization mengandalkan protokol dan fence yang dikelola kernel; explicit synchronization melalui signal/wait yang disepakati. Kedua pihak harus mengetahui kontrak yang mereka pakai.

## MDE10.07 — Resource lifetime, referensi dan eviction

Eviction memindahkan atau menarik resource dari lokasi tertentu karena kebutuhan memori, tanpa selalu menghapus identitas logis. Destruction mengakhiri kepemilikan objek menurut API. Unbind menghapus mapping virtual. Ketiganya berbeda.

GEM memiliki reference counting; handle, attachment, mapping dan pekerjaan terkait dapat memperpanjang lifetime sesuai mekanisme driver. Melepas satu handle tidak otomatis membebaskan objek jika referensi lain masih hidup.

TTM menangani resource placement dan migration sesuai driver. Source allocator Intel anv_device_release_bo dan RADV winsys bo_destroy menunjukkan jalur pelepasan, tetapi setiap sumber harus diperiksa locking/refcount dan error path sebelum perubahan.

Jangan memaksa eviction atau unbind pada resource pending tanpa protokol yang menjamin keselamatan. Device lost juga bukan izin mengabaikan semua cleanup API.

## MDE10.08 — External memory dan interoperabilitas

Interoperability berarti komponen berbeda bekerja bersama melalui kontrak yang sama. External memory Vulkan membutuhkan query dan handle type yang sesuai, import/export flags, parameter resource, ownership dan synchronization. OPAQUE_FD dan DMA_BUF adalah handle type dengan semantik berbeda; jangan mengganti satu dengan yang lain.

Source anv_device_import_bo/export_bo, radv_amdgpu_winsys_bo_from_fd dan nouveau_ws_bo_from_dma_buf menunjukkan jalur backing import/export vendor. ANV export memeriksa BO bertanda external. Source ini tidak menyatakan setiap resource Vulkan bisa dibagikan.

Untuk interop image, sepakati modifier/layout dan batas fitur format, serta protocol release/acquire yang relevan. Untuk FD, ikuti aturan ownership spesifik API sukses/gagal: beberapa operasi mengonsumsi FD, yang lain membiarkan pemanggil menutup. Jangan memakai atau menutup FD yang sudah dipindah kepemilikannya.

## MDE10.09 — Source debugging dan invalidation yang aman

Invalidation dapat berarti menghapus cache CPU, mengubah validitas mapping atau cache bookkeeping driver. Selalu sebutkan lapisannya. Cache invalidation host tidak menyelesaikan dependency eksekusi GPU, dan invalidating entry internal driver tidak otomatis membuat pointer lama sah.

Audit bug memori: catat identity BO dan namespace handle, ukuran/alignment, range mapping, import/export lifetime, modifier, fence/dependency dan hasil syscall. Reproduksi dengan resource milik test sendiri, jangan membaca memori perangkat yang tidak diotorisasi. Jangan menjalankan ioctl mentah, merusak mapping atau mengusik resource sistem demi coba-coba.

Model Python berikut menggunakan namespace dan referensi abstrak. Ia tidak membuka DRM device, FD, atau mmap, serta tidak mereproduksi ioctl/kernel nyata.

<!-- python-test: mde10-memory-model -->
```python
class Handles:
    def __init__(self):
        self.refs={}
        self.table={}
    def add(self,file,h,obj):
        assert (file,h) not in self.table
        self.table[file,h]=obj
        self.refs[obj]=self.refs.get(obj,0)+1
    def close(self,file,h):
        obj=self.table.pop((file,h))
        self.refs[obj]-=1
        if self.refs[obj]==0:
            del self.refs[obj]
h=Handles()
h.add("drm-A",7,"BO1")
h.add("drm-B",7,"BO2")
h.add("drm-C",2,"BO1")
assert h.table["drm-A",7]!=h.table["drm-B",7]
assert h.refs["BO1"]==2
h.close("drm-A",7)
assert h.refs["BO1"]==1
h.close("drm-C",2)
assert "BO1" not in h.refs
assert h.refs["BO2"]==1
def translate(va,start,size,backing_offset):
    if not start<=va<start+size:
        raise ValueError("outside mapping")
    return backing_offset+va-start
assert translate(0x2000,0x2000,8192,0)==0
assert translate(0x3fff,0x2000,8192,0)==8191
try: translate(0x4000,0x2000,8192,0)
except ValueError: pass
else: raise AssertionError("range")
def allow_read(completed,visible,layout_matches):
    return completed and visible and layout_matches
assert not allow_read(True,False,True)
assert not allow_read(False,True,True)
assert not allow_read(True,True,False)
assert allow_read(True,True,True)
```

Model refcount hanya menghitung handle model, tidak meliputi attachment, FD, mapping atau pending jobs. Mapping tidak memodelkan page faults maupun residency. Predicate read hanya tiga prasyarat abstrak, bukan bukti lengkap Vulkan/DRM.

### Audit sumber

K57 Mesa mesa-26.2.4, object 3c479d6ab629eb9f6e2219fc77173058798e9795 → commit 96cb43121031992b85767f9c1be8f3f48e22b1d2. [Pohon upstream](https://gitlab.freedesktop.org/mesa/mesa/-/tree/96cb43121031992b85767f9c1be8f3f48e22b1d2); transport mirror chaotic-cx/mesa-mirror. Blob aktual:

- src/amd/vulkan/radv_device_memory.c dc137cfa890f0867b1de5b26f3d41638ddb45da9; radv_alloc_memory, radv_FlushMappedMemoryRanges, radv_InvalidateMappedMemoryRanges.
- src/amd/vulkan/winsys/amdgpu/radv_amdgpu_bo.c 8e66ef80e79a584dbe9e711e0213ae41aa05e972; radv_amdgpu_bo_va_op, radv_amdgpu_winsys_bo_map/from_fd/destroy.
- src/amd/vulkan/radv_image.c 2fc9a4a5be159d1d8f4fd0f82e2a5acfc5c81990; radv_select_modifier, radv_bind_image_memory; radv_buffer.c 645654f153cbfcfae1412e10b0684b6429f12493; radv_get_buffer_memory_requirements, radv_bo_virtual_bind.
- src/intel/vulkan/anv_allocator.c 51e36e44c4032ad7df1a32286aef2349178a9ced; anv_device_alloc_bo, anv_device_import_bo/export_bo/release_bo; anv_image.c 270f885274b4e194c7d97138b3fb947085ad74c4; anv_bind_image_memory, anv_image_get_memory_requirements.
- src/nouveau/winsys/nouveau_bo.c 2859b751071b559e275251c362454a79aa1b01ae; nouveau_ws_bo_bind_vma, nouveau_ws_bo_from_dma_buf_locked, nouveau_ws_bo_map/destroy.
- src/nouveau/vulkan/nvk_device_memory.c c035c4712694b436dd4c74b6338ce2ea3310b5c3; nvk_AllocateMemory, nvk_InvalidateMappedMemoryRanges; nvk_image.c e5267ef20ce313dd17d96bd990d8bf0760ac3487; nvk_get_drm_format_modifier_properties_list, nvk_image_plane_bind.
- K59 [DRM Memory Management](https://docs.kernel.org/gpu/drm-mm.html), GEM Lifetime/Naming/Mapping, TTM, PRIME, GPUVM; [dma-buf](https://docs.kernel.org/driver-api/dma-buf.html), export/import, dma-fence/resv, DMA_BUF_IOCTL_SYNC; [DRM UAPI](https://docs.kernel.org/gpu/drm-uapi.html), framebuffer modifiers, dma-buf interoperability, render/cross-device UAPI.

## Latihan

1. BO singkatan?
2. GEM singkatan?
3. Handle GEM global?
4. FD 8 pada dua proses pasti buffer sama?
5. Import dma-buf selalu copy data?
6. Dua handle ke objek sama, lepas satu. Objek pasti bebas?
7. Dua memory type satu heap 1024, kapasitas 2048?
8. Vulkan memory type sama dengan GEM handle?
9. Apa VA?
10. Reservasi VA berarti backing resident?
11. GPU VA boleh dereference CPU?
12. Mapping [4096,8192), VA 8191 valid?
13. Mapping itu VA 8192 valid?
14. VA 4200, start4096, backing offset100. Terjemahan?
15. Apa coherency?
16. Apakah coherency memastikan mutual exclusion?
17. DMA_BUF_IOCTL_SYNC START/END mengganti wait device?
18. EINTR/EAGAIN harus bagaimana?
19. Vulkan flush dan dma-buf sync identik?
20. No-op flush RADV berarti semua allocation coherent?
21. Tiling selalu row-major?
22. Modifier menggambarkan apa?
23. Dua image format sama modifier berbeda. Interpretasi sama?
24. FD saja cukup menginterpretasi image?
25. dma_fence mewakili apa?
26. dma_resv menyimpan apa?
27. dma_resv memesan ukuran memory heap?
28. Menerima FD membuktikan write selesai?
29. Eviction sama destruction?
30. Unbind sama free objek?
31. Boleh unbind pending resource tanpa bukti?
32. External memory semua resource didukung?
33. OPAQUE_FD dan DMA_BUF dapat dipertukarkan bebas?
34. Siapa menutup FD setelah import?
35. Apa yang perlu disepakati interop image?
36. Invalidation CPU cache menyelesaikan GPU execution?
37. Apa log minimal bug mapping?
38. Model handle menghitung attachment nyata?
39. Model VA membuktikan residency?
40. CPU test membuka DRM?

## Evaluasi

1. Dua DRM file memiliki handle 7. Mengapa perlu pair (file,handle)?
2. BO memiliki 3 referensi, dua lepas. Bebas?
3. Mapping start 0x8000 size 4096. Alamat akhir inklusif?
4. Mapping CPU coherent tetapi device sedang menulis. Boleh baca?
5. Jelaskan DMA_BUF_IOCTL_SYNC boundary.
6. Apa risiko importer menebak stride image tiled?
7. Bedakan dma_fence dan dma_resv.
8. Bedakan eviction, unbind dan destroy.
9. Rancang audit transfer buffer external.
10. Apa batas proof model?

## Kunci latihan

1. Buffer object.
2. Graphics Execution Manager.
3. Tidak, lokal DRM file.
4. Tidak.
5. Tidak.
6. Tidak.
7. Tidak.
8. Tidak.
9. Virtual address.
10. Tidak.
11. Tidak secara umum.
12. Ya.
13. Tidak.
14. 204.
15. Kesesuaian tampilan data menurut domain/kontrak.
16. Tidak.
17. Tidak.
18. Tangani/retry sesuai dokumentasi.
19. Tidak, API/kontrak berbeda.
20. Tidak dapat disimpulkan universal.
21. Tidak.
22. Layout spesifik bersama metadata format.
23. Tidak dijamin.
24. Tidak.
25. Completion operasi asinkron.
26. Informasi fence terkait buffer sesuai usage.
27. Tidak.
28. Tidak.
29. Tidak.
30. Tidak.
31. Tidak.
32. Tidak, query handle/usage compatibility.
33. Tidak.
34. Sesuai aturan API sukses/gagal dan transfer ownership.
35. Format, plane, modifier, pitch, offset, dimensi, ownership/sync.
36. Tidak.
37. Namespace/identity, range/size, flags, lifetime, dependency, syscall result.
38. Tidak.
39. Tidak.
40. Tidak.

## Kunci evaluasi

1. Angka handle hanya unik lokal file; pair menghindari salah identitas.
2. Tidak, satu referensi masih hidup.
3. 0x8fff; 0x9000 di luar.
4. Tidak tanpa sinkronisasi akses yang diperlukan.
5. START sebelum CPU akses, END sesudah, flag yang sesuai; wait/ordering eksternal terpisah.
6. Membaca lokasi texel salah atau melanggar kontrak layout.
7. Fence completion tunggal; reservation mengelola himpunan dependency fence buffer.
8. Eviction mengubah placement/residency, unbind menghapus mapping, destroy mengakhiri objek.
9. Cek handle type kompatibel, rights/ownership FD, parameter resource, metadata dan dependency sinkronisasi.
10. Hanya namespace/refcount sederhana, interval VA dan predicate; bukan validasi kernel/GPU nyata.
