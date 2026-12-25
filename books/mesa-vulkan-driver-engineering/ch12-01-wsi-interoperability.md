# Bab 12.1 A — WSI, interoperabilitas dan driver boundary

Bab Vulkan sebelumnya mempelajari WSI dari sisi pengguna API. Di sini kita mengikuti implementation Mesa 26.2.4 yang dipin, khususnya lapisan common WSI dan backend X11/Wayland/DRM. Source menyediakan bukti desain dan branch tertentu, bukan hasil display aktual.

## MDE12.01 — Common Mesa WSI

*Common* berarti bagian yang dipakai bersama. Common WSI membantu driver Vulkan mengimplementasikan fungsi surface, swapchain, acquire dan present dengan logika yang dapat digunakan pada beberapa platform.

Pada src/vulkan/wsi/wsi_common.c, wsi_CreateSwapchainKHR mengambil surface platform dari VkIcdSurfaceBase dan memilih wsi_interface di physical device WSI. Ada branch force_headless_swapchain. Interface tersebut mengandung callback terkait kemampuan platform dan pembuatan swapchain; backend platform memiliki implementasi spesifik.

Diagram konseptual:

```text
Vulkan entry point
  -> common WSI
  -> wsi_interface / wsi_swapchain callbacks
  -> backend X11, Wayland, headless, atau platform lainnya
  -> compositor / display system
```

Jalur headless berbeda dari display nyata. WSI common juga dapat memakai driver callbacks untuk memory allocation, image ownership dan semaphores. Abstraksi bersama tidak menghapus perbedaan platform. Saat membaca source, telusuri interface selection serta callback assignment, kemudian buka fungsi target.

**Landasan pengetahuan.** Common WSI adalah pola source Mesa ini, bukan tipe wajib Vulkan untuk setiap implementation.

## MDE12.02 — X11 dan Wayland surface platform backend

X11 dan Wayland adalah sistem/protokol window/display yang berbeda. X server menerima request display, sementara Wayland compositor mengoordinasikan surface/buffer melalui protokol Wayland. Detail release, synchronization, present timing dan capability tidak sama.

Pada wsi_common_x11.c, x11_acquire_next_image membaca status error swapchain, kemudian memakai jalur explicit sync release submission atau menarik indeks dari acquire_queue. Timeout nol dapat menghasilkan VK_NOT_READY. x11_queue_present memeriksa status, menyiapkan damage region X11 yang relevan dan mengikuti jalur presentasi backend.

Pada wsi_common_wayland.c, callback acquire dipilih antara fungsi wsi_wl_swapchain_acquire_next_image_explicit dan _implicit sesuai image_info.explicit_sync. wsi_wl_swapchain_queue_present menyesuaikan keadaan dan memanggil wl_surface_attach, wl_surface_commit dan wl_display_flush pada jalur terkait. buffer_handle_release menandai image busy=false saat event release yang sesuai diterima.

Perbedaan konseptual: release event bukan otomatis identik dengan present request, render fence, atau display timestamp. Compositor dapat menahan image lebih lama. Window resize, damage, scale dan protocol extensions harus ditangani menurut backend.

<!-- python-test: mde12-backend-selection-model -->
```python
def choose(platform, available, force_headless=False):
    key="headless" if force_headless else platform
    return key if key in available else None
assert choose("wayland",{"x11","wayland"})=="wayland"
assert choose("x11",{"wayland"}) is None
assert choose("x11",{"headless"},True)=="headless"
```

Model dispatch sederhana, bukan platform probe aktual.

## MDE12.03 — Swapchain image allocation dan DRM modifier

Modifier berarti informasi tambahan yang mengubah interpretasi layout. DRM format modifier menjelaskan layout buffer seperti tiling/compression tertentu; FourCC format menjelaskan format pixel. Format yang sama dapat memakai modifier berbeda, sehingga consumer harus memahami pasangan tersebut.

Di wsi_common_drm.c, wsi_drm_configure_image memilih wsi_configure_prime_image bila chain->blit.type merupakan WSI_SWAPCHAIN_BUFFER_BLIT, atau wsi_configure_native_image pada jalur lain. Source juga memeriksa kondisi seperti same_gpu, modifier lists dan scanout support dalam pemilihan jalur yang relevan. Buffer blit dapat diperlukan ketika native sharing/layout tidak cocok. Ini menunjukkan kerangka driver bukan sekadar "swapchain dibuat langsung scanout".

Contoh negosiasi abstrak: producer menawarkan modifier {linear,tiledA}; compositor menerima {linear,tiledB}. Irisan ialah {linear}. Jika tidak ada irisan, diperlukan jalur fallback/copy atau kegagalan yang sah; tidak boleh menafsirkan tiledA sebagai linear karena keduanya memiliki format warna sama.

<!-- python-test: mde12-modifier-intersection -->
```python
def shared(producer,consumer):
    return sorted(set(producer)&set(consumer))
assert shared(["linear","tiledA"],["linear","tiledB"])==["linear"]
assert shared(["tiledA"],["tiledB"])==[]
```

Model tidak mengonversi modifier nyata. Image allocation harus memenuhi alignment, usage flags, external format, planes, stride/offset dan platform restrictions. Memory layout merupakan kontrak lintas producer/consumer.

## MDE12.04 — Acquire/present contract dalam implementation

wsi_common_acquire_next_image2 memanggil swapchain->acquire_next_image, menerima VK_SUCCESS atau VK_SUBOPTIMAL_KHR, lalu mendapatkan wsi_image dan menandai image->acquired=true. Bila semaphore/fence aplikasi tidak null, common WSI menyiapkan signaling melalui helper terkait image. Jika driver menyediakan set_memory_ownership, callback dipanggil untuk memory image yang diperoleh.

Source ini menegaskan beda antara indeks dan synchronization. Backend mengetahui kapan image tersedia, common layer menerjemahkan ketersediaan ke primitive Vulkan yang diperlukan. Aplikasi tetap harus menunggu acquire signal.

Pada wsi_common_queue_present, common WSI menjalankan bagian throttle fences per image, mempersiapkan wait semaphores client, blit bila diperlukan, serta signal per-image synchronization. Pada jalur present, source memeriksa image->acquired, memberi false, dan menambah present_serial. Backend queue_present kemudian mengurus mekanisme platform.

Present dapat menerima error sebelum/selama berbagai tahap. Jangan menyimpulkan satu assignment acquired=false berarti image sudah ditampilkan. Ownership internal, swapchain status, synchronization release dan actual display berbeda.

<!-- python-test: mde12-acquire-present-model -->
```python
state=["free","free","free"]
def acquire(i):
    assert state[i]=="free"
    state[i]="acquired"
def present_request(i):
    assert state[i]=="acquired"
    state[i]="pending"
def release(i):
    assert state[i]=="pending"
    state[i]="free"
acquire(2)
present_request(2)
assert state==["free","free","pending"]
release(2)
assert state[2]=="free"
```

Model state sederhana. Actual WSI dapat mempunyai lebih banyak fase, acquire synchronization, blit queue, errors dan present completion fences.

## MDE12.05 — Per-image ownership, semaphore tracking dan present fences

Per-image berarti resource diindeks image swapchain, bukan frame slot aplikasi. Pada wsi_common_queue_present, fences[image_index] dipakai throttle sesuai logika WSI. Source juga mengumpulkan signal info untuk semaphore/fences per image. Struktur present_fence_info menambahkan fence aplikasi yang diminta menurut extension dan jalur terkait.

Jangan menyamakan internal throttle fence dengan fence submit aplikasi atau fence present extension. Masing-masing memiliki kontrak berbeda. Present fence extension mengizinkan pelacakan completion sesuai semantiknya; tidak semua platform/configuration mendukungnya. Vulkan Guide menjelaskan fallback per-image render-finished semaphore yang direcycle setelah acquire image sama dan menunggu acquire signal.

Kasus 2 frame slot dan 3 image: selesai submit slot 0 untuk image 2 tidak membuktikan image 2 selesai dipakai presentation engine. Jika slot 0 memperoleh image 1, semaphore per-image 1 digunakan; semaphore per-image 2 menunggu bukti reuse yang benar.

<!-- python-test: mde12-image-lifetime-model -->
```python
pending={"im2"}
frame0_done=True
assert frame0_done and "im2" in pending
assert "im1" not in pending
# Simulasi event completion/reacquire-wait yang memang sah dalam model.
pending.remove("im2")
assert not pending
```

Dalam source Wayland, busy flag dan release events membantu platform tracking. Dalam common layer, acquire state dan present serial membantu monitoring/API semantics. Jangan menggabungkan semuanya menjadi satu boolean tanpa memahami scope.

## MDE12.06 — External memory dan synchronization FD sharing

External memory memungkinkan resource backing dipakai antar-API/proses/device yang kompatibel. Pada Linux, dma-buf dapat diekspor sebagai file descriptor dan diimpor oleh consumer sesuai handle type dan format/layout. File descriptor adalah handle proses, bukan alamat memory GPU atau blob data yang dapat ditafsirkan tanpa kontrak.

External synchronization berbeda dari external memory. dma-buf dapat memiliki implicit synchronization melalui dma_resv; explicit synchronization dapat memakai sync_file atau syncobj FD sesuai handle type. sync_file mewakili fence tertentu, sedangkan syncobj menyimpan primitive yang dapat diperbarui menurut kontrak kernel. Vulkan external semaphore/fence handle types memiliki import/export dan temporary/permanent payload semantics masing-masing.

Contoh source wsi_common.c: jika swapchain->dma_buf_semaphore ada pada jalur implicit-sync, source memakai wsi_signal_dma_buf_from_semaphore sebelum present. Jalur explicit sync berbeda. Common DRM code mengelola pilihan image path ketika sharing diperlukan.

Kontrak interoperabilitas:

1. Query support handle type pada format/usage dan device yang tepat.
2. Sepakati modifier, planes, offset/stride, memory size/alignment yang relevan.
3. Sepakati siapa memiliki FD dan kapan close terjadi; aturan Vulkan dapat mengambil ownership FD pada successful import tertentu.
4. Atur memory synchronization dan release/acquire antara producer dan consumer.
5. Pertahankan resource sampai penggunaan berakhir.

Jangan membagikan handle lewat jaringan atau proses tak berwenang. Naskah tidak melakukan FD sharing aktual. Model kontrak hanya menunjukkan bahwa data sharing tanpa synchronization tidak cukup.

## MDE12.07 — Zink dan Venus versus native driver

Zink adalah driver Gallium yang menerjemahkan kerja graphics dari jalur OpenGL/Gallium ke Vulkan. Zink bukan native Vulkan driver baru yang mengganti RADV/ANV/NVK. Di zink_context.c, zink_flush menyiapkan state dan batch, menangani flush/clears serta resource semantics. Hasil Vulkan-nya masih diproses implementation Vulkan yang digunakan.

Venus adalah driver Vulkan untuk virtualisasi menggunakan protokol virtio-gpu/Venus. Jalur guest/host menambah lapisan transport/serialization dan synchronization. Di src/virtio/vulkan/vn_queue.c, vn_QueueSubmit2 melakukan vn_wsi_flush, mengiterasi submit info, memanggil vn_queue_submit_2 dan menangani fence, termasuk empty submit. vn_queue_submit menyiapkan submission, do_submit, signal syncs, cleanup.

Diagram perbandingan konseptual:

```text
Native Vulkan: app -> ICD RADV -> DRM -> GPU
Zink: OpenGL/Gallium -> Zink -> Vulkan ICD -> backend
Venus: guest Vulkan -> Venus guest transport -> renderer host -> backend
```

Diagram tidak menunjukkan seluruh loader/compositor, host renderer atau software path. Jangan mengasumsikan Venus selalu memakai GPU tertentu. Capability bisa berbeda dari host karena transport dan feature exposure. Debug harus mengidentifikasi lapisan yang gagal.

## MDE12.08 — Platform limitation dan diagnostic

Driver engineering berurusan dengan kombinasi OS, kernel, GPU, display server, compositor, Mesa build, loader, enabled extensions dan application workload. Keberhasilan X11 pada satu mesin tidak membuktikan Wayland pada mesin lain.

Saat issue WSI ditemukan:

- Catat Mesa SHA, driver name/UUID, Vulkan loader version, OS/kernel, GPU/firmware yang diketahui, compositor/backend dan surface type.
- Catat surface formats, present modes, usage caps, image count, extent dan queue support yang dilaporkan.
- Catat per-image acquire/present results, semaphore/fence lifecycle, resize/minimize dan format/modifier negotiation.
- Pisahkan error aplikasi valid usage dari driver bug, platform issue dan transport issue.
- Gunakan reproducer kecil dan aman; jangan berulang kali memaksa hang atau memodifikasi akses perangkat.

Comparison X11/Wayland dapat berguna bila konfigurasi sah dan tersedia. Headless rendering dapat mengisolasi shader/graphics correctness tetapi tidak menguji presentasi. Software driver dapat membantu isolasi logic, namun tidak membuktikan hardware layout/timing.

**Landasan epistemologi.** Source inspection membuktikan branch dan kontrak yang tertulis di Mesa revision ini. Diagnosis driver memerlukan reproduksi actual. Tidak ada WSI, compositor, external-memory import/export, Zink/Venus run atau scanout pada perangkat di naskah ini.


## Latihan (40 soal)

1. Apa common WSI?
2. wsi_CreateSwapchainKHR memilih apa?
3. Headless menguji present nyata?
4. Apa callback?
5. Apakah common WSI wajib untuk semua implementasi Vulkan?
6. X11 acquire membaca apa sebelum lanjut?
7. Wayland explicit/implicit dipilih berdasarkan apa?
8. wl_surface_attach di jalur mana?
9. Buffer release berarti pixel pasti tampil?
10. Timeout nol tanpa image dapat memberi apa?
11. Modifier menjelaskan apa?
12. FourCC dan modifier sama?
13. Irisan {A,B} dan {B,C}?
14. Jika irisan kosong?
15. wsi_drm_configure_image memilih jalur apa?
16. Common acquire menerima status sukses apa?
17. Apa yang ditandai setelah acquire?
18. Index cukup untuk langsung write?
19. Present serial bertambah berarti display selesai?
20. State model free→acquired→pending→?
21. Frame slot sama image index?
22. 3 images memerlukan berapa R semaphore per-image?
23. Fence submit membuktikan present selesai?
24. Present fence extension tersedia universal?
25. Apa syarat recycle R setelah reacquire?
26. dma-buf FD sama dengan VA?
27. Apa external memory?
28. Apa external sync?
29. Apa dma_resv?
30. Apa risiko close FD salah?
31. Zink menerjemahkan API apa?
32. Zink native Vulkan ICD?
33. Venus berhubungan apa?
34. VN submit empty path ada?
35. Apakah host GPU selalu sama?
36. Data minimal WSI diagnostic?
37. Software rendering membuktikan timing GPU hardware?
38. Headless membuktikan swapchain compositor?
39. Apakah X11 lulus otomatis Wayland lulus?
40. Jika validasi bersih tapi artifact ada?

## Evaluasi (10 soal)

1. Mengapa wsi interface selection bukan fungsi display tunggal?
2. X11 timeout tanpa image dalam model: apakah menandai image acquired?
3. Producer modifier A/B, consumer C/B. Apa pilihan?
4. SUBOPTIMAL acquire memperoleh image. Apa langkah?
5. Slot fence selesai dan present pending pada image2. Semaphore per-slot R2 aman?
6. External memory import berhasil, tetapi consumer baca sebelum producer selesai. Benar?
7. Bedakan sync_file dan syncobj.
8. Zink di atas RADV mengalami artifact. Di mana investigasi?
9. Venus guest berbeda capability dari host. Kenapa?
10. Tiga tahap bukti untuk issue Wayland?

## Kunci latihan

1. Lapisan implementasi bersama platform.
2. Backend interface sesuai surface platform/kebijakan.
3. Tidak.
4. Fungsi backend yang dipilih melalui interface.
5. Tidak.
6. Status swapchain.
7. image_info.explicit_sync.
8. wsi_wl_swapchain_queue_present.
9. Tidak.
10. VK_NOT_READY.
11. Layout memory/tiling/kompresi menurut format tertentu.
12. Tidak.
13. {B}.
14. Fallback/copy yang sah atau gagal.
15. Prime/buffer blit atau native image.
16. SUCCESS atau SUBOPTIMAL.
17. image->acquired=true.
18. Tidak, sinkronisasi acquire.
19. Tidak.
20. free setelah release.
21. Tidak.
22. 3 untuk pola ini.
23. Tidak.
24. Tidak.
25. Acquire image sama dan wait signal sesuai kontrak.
26. Tidak.
27. Resource backing dapat dibagi kompatibel.
28. Primitive koordinasi antar producer/consumer.
29. Objek reservation untuk fence implicit.
30. Leak atau kehilangan handle sesuai ownership.
31. Jalur OpenGL/Gallium ke Vulkan.
32. Tidak.
33. Vulkan virtualisasi via virtio transport.
34. Ya berdasarkan source vn_QueueSubmit2.
35. Tidak.
36. Revision, driver/device/platform/backend, capability dan result.
37. Tidak.
38. Tidak.
39. Tidak.
40. Periksa reproducer, interface, platform dan implementation; validasi bukan bukti pixel.

## Kunci evaluasi

1. Backend platform memakai callback berbeda dan capability berbeda.
2. Tidak, hasil gagal/NOT_READY tidak memberi image sukses.
3. B jika syarat lain cocok.
4. Ikuti synchronization/present atau release yang sah, lalu pertimbangkan recreate.
5. Tidak; per-image reuse setelah reacquire+wait atau mekanisme completion sah.
6. Tidak; butuh synchronization yang tepat.
7. sync_file mengacu fence tertentu, syncobj mengelola primitive/payload yang dapat diperbarui menurut kontrak.
8. Periksa OpenGL/Gallium translation, Vulkan valid usage/ICD, backend dan input; tidak langsung menyalahkan kernel.
9. Transport, virtualization dan feature exposure membatasi guest.
10. Pin environment/repro; log capability/lifecycle; reproduksi dan pisahkan application validity vs backend/driver issue.

## Kredit dan batas sumber

- K57 Mesa [official tree 96cb43121031992b85767f9c1be8f3f48e22b1d2](https://gitlab.freedesktop.org/mesa/mesa/-/tree/96cb43121031992b85767f9c1be8f3f48e22b1d2), source transport mirror chaotic-cx/mesa-mirror: src/vulkan/wsi/wsi_common.c blob 411ee3ea4bc7d3aa6caa1aaff7017d4c9f5819b4 (wsi_CreateSwapchainKHR, wsi_common_acquire_next_image2, wsi_common_queue_present, wsi_signal_dma_buf_from_semaphore); src/vulkan/wsi/wsi_common_x11.c a077afeb352546c62fc17ed071e5ab05611756d8 (x11_acquire_next_image, x11_queue_present); src/vulkan/wsi/wsi_common_wayland.c 33a4059617c0689ebc9c703a0ec1ae537692fe43 (wsi_wl_swapchain_acquire_next_image_explicit/_implicit, wsi_wl_swapchain_queue_present, buffer_handle_release); src/vulkan/wsi/wsi_common_drm.c dbf65b2d423cb3e00961a1d39926b1a540e59ebe (wsi_drm_configure_image, wsi_configure_prime_image, wsi_configure_native_image); src/virtio/vulkan/vn_queue.c 057842a524e248335a080755455b0e5bdf21d833 (vn_QueueSubmit2, vn_queue_submit); src/gallium/drivers/zink/zink_context.c e17815079ec671413e3bd386454cf8bd96b5aaa8 (zink_flush).
- K59: [Linux DRM Memory Management](https://docs.kernel.org/gpu/drm-mm.html), PRIME Buffer Sharing dan DRM Sync Objects; [DMA-BUF](https://docs.kernel.org/driver-api/dma-buf.html); Linux v6.12 drivers/dma-buf/dma-fence.c blob 0393a9bba3a8a9b9977b6f7e00e0d20c6d890a33 bagian documentation cross-driver fencing.
- K54/K55: Vulkan WSI dan [Vulkan Guide Swapchain Semaphore Reuse](https://docs.vulkan.org/guide/latest/swapchain_semaphore_reuse.html) sebagai basis kontrak aplikasi.
- Semua model asli. Tidak ada actual display, swapchain, WSI platform, external sharing, Zink/Venus execution atau GPU benchmark.
