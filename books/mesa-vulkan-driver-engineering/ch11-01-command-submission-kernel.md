# Bab 11.1 A — Command submission dan batas kernel

Kita menelusuri perjalanan command dari aplikasi menuju driver userspace, kernel dan GPU. Contoh implementasi utama adalah RADV pada Mesa 26.2.4 yang dipin. Linux v6.12 dipakai sebagai contoh source kernel yang terpisah; ini bukan bukti kedua versi tersebut telah dibangun atau diuji bersama.

## MDE11.01 — Vulkan command recording versus driver command stream

*Record* berarti mencatat. Vulkan command buffer mencatat kerja yang akan disubmit; command recording sendiri tidak berarti GPU telah menjalankan pekerjaan. Driver dapat menyimpan state dan menerjemahkan perintah menjadi representasi internal, yang bentuknya berbeda antar-implementation.

Pada RADV, source radv_cmd_buffer.c menunjukkan radv_BeginCommandBuffer memanggil runtime vk_command_buffer_begin, lalu menyiapkan state yang relevan untuk queue family. radv_EndCommandBuffer mengambil cmd_buffer->cs dan stream gang ACE bila ada, menangani flush state dan menyelesaikan command buffer. Ini bukti bahwa record/end juga menyentuh state driver, bukan hanya daftar nama API.

*Command stream* adalah urutan instruksi atau data command internal yang akan ditafsirkan oleh perangkat. Stream bukan SPIR-V shader: shader menguraikan program invocation, sedangkan stream mengatur kerja, state, referensi resource, dan dispatch/draw.

Contoh abstraksi: aplikasi record bind pipeline, bind buffer, draw 3. Driver dapat menyiapkan hardware state dan packet ketika record atau saat tahap lain yang sah. GPU belum wajib menggambar ketika fungsi record kembali.

<!-- python-test: mde11-record-submit-model -->
```python
commands=[]
completed=[]
def record(op):
    commands.append(op)
def execute(submitted):
    completed.extend(submitted)
record("bind")
record("draw")
assert completed==[]
snapshot=list(commands)
execute(snapshot)
assert completed==["bind","draw"]
```

Model tidak meniru format packet hardware dan tidak menjamin ordering semua Vulkan commands. Ia hanya membedakan waktu recording dan execution.

## MDE11.02 — Winsys, batch dan queue

*Winsys* adalah singkatan window system, tetapi pada driver Mesa istilah ini juga dipakai untuk lapisan abstraksi platform/kernel yang mengelola buffer, context dan submission. Jangan menyamakan winsys RADV dengan WSI swapchain.

*Batch* adalah kumpulan kerja yang dapat disubmit bersama. Queue API adalah objek Vulkan yang menerima submission. Di bawah API, driver memiliki queue/context dan channel perangkat sesuai hardware.

Source radv_queue.c memperlihatkan radv_queue_submit membedakan sparse binding, submission kosong, dan submission normal. radv_queue_submit_normal memperbarui preambles, memilih command stream array, dan memanggil jalur winsys. Pada source radv_amdgpu_cs.c, request mengandung IP type, ring, indirect buffers serta sequence number; struktur command stream memiliki daftar BO dan buffer IB.

Preamble mengandung kerja pendahuluan yang diperlukan sebelum batch; *indirect buffer* (IB) adalah buffer berisi command stream yang akan diambil perangkat. Penggabungan beberapa submit dapat mengurangi overhead, tetapi harus menjaga semantik wait/signal, ordering dan resource lifetime.

Contoh alur konseptual:

```text
vkQueueSubmit2
  -> vk_queue runtime
  -> radv_queue_submit / radv_queue_submit_normal
  -> device winsys cs_submit
  -> request dengan IB, BO, sync chunks
  -> kernel submission
```

Diagram menyederhanakan branches, termasuk threaded submit dan gang/empty paths. Bukan call graph universal.

## MDE11.03 — DRM ioctl boundary dan UAPI

DRM berarti Direct Rendering Manager, subsistem kernel graphics Linux. UAPI berarti user-space API: antarmuka yang dapat digunakan proses userspace. ioctl, singkatan input/output control, adalah operasi sistem pada file descriptor dengan command dan struktur yang ditentukan.

Render node memberi jalur penggunaan GPU tanpa seluruh fungsi display control primary node. Akses masih bergantung permission dan kernel driver. Vulkan loader dan Mesa userspace tidak identik dengan kernel DRM.

Pada Mesa pinned, radv_amdgpu_cs_submit menyusun drm_amdgpu_cs_chunk termasuk daftar BO, wait/signal synchronization, dan memanggil ac_drm_cs_submit_raw2. Pada Linux v6.12 include/uapi/drm/amdgpu_drm.h, DRM_IOCTL_AMDGPU_CS merujuk union drm_amdgpu_cs; struktur input memuat identifier context, jumlah chunk dan referensi daftar chunk. Source kernel amdgpu_cs_ioctl memiliki parser submission dan tahap validasi serta penanganan kegagalan. amdgpu_cs_submit memasang dependency jobs dan memasukkannya ke scheduler.

Ini dua jalur source teridentifikasi, bukan bukti trace runtime lintas patch/version. Kita tidak menjalankan ioctl atau membuat packet raw. UAPI tertentu memiliki kontrak kernel/version dan driver-specific behavior. Aplikasi sebaiknya memakai Vulkan sesuai spesifikasi, bukan membangun raw ioctl payload untuk mengganti driver.

## MDE11.04 — BO, relocation, VA dan dependencies

BO berarti buffer object, representasi alokasi memori yang dilacak driver/kernel. VA berarti virtual address, alamat dalam ruang virtual GPU. BO dapat dipetakan ke VA dengan izin dan lifetime tertentu. Alamat tidak selalu physical address atau pointer CPU.

Relocation adalah penyesuaian referensi alamat ketika lokasi atau mapping berubah. Implementasi GPU VA modern dapat memakai alamat yang stabil dalam virtual mapping; tidak semua command memerlukan relocation manual. Kernel memory management mencakup migrasi placement, mapping dan referensi BO sesuai driver.

Contoh model BO A size 4096 dengan VA 0x10000 dan B size 8192 dengan VA 0x20000. Akses A offset 128 memberikan VA 0x10080; rentang 128+256=384 berada dalam ukuran A. Akses offset 4000 length128 melewati 4096, maka ditolak pada model.

<!-- python-test: mde11-bo-range-model -->
```python
def addr(base,size,offset,length):
    if offset<0 or length<0 or offset>size or length>size-offset:
        return None
    return base+offset
assert addr(0x10000,4096,128,256)==0x10080
assert addr(0x10000,4096,4000,128) is None
assert addr(0x10000,4096,4096,0)==0x11000
```

Model hanya pemeriksaan aritmetika. VA allocation nyata, mapping permissions, memory residency dan binding perlu mekanisme kernel/driver. Pada RADV, radv_amdgpu_cs.c memuat request->handles pada AMDGPU_CHUNK_ID_BO_HANDLES. Kernel amdgpu_cs_submit melacak fence dan BO selama submit. Semantik lifetime objek tidak selesai hanya karena daftar BO selesai dibentuk.

## MDE11.05 — Syncobj binary dan timeline

Syncobj berarti synchronization object DRM. Objek ini menyimpan referensi synchronization primitive yang dapat diakses melalui antarmuka DRM sesuai kontrak. Syncobj binary mewakili state/fence terkait, sedangkan timeline syncobj menyematkan point bernilai integer.

Timeline Vulkan memiliki nilai monotonik menurut aturan signal. Wait pada point 5 dapat dipenuhi ketika progress yang dijamin mencapai 5 atau lebih; submit point 5 tidak berarti selesai point 5.

Pada Mesa vk_sync.c, vk_sync_signal memanggil fungsi signal pada sync type. vk_queue.c memiliki jalur threaded-on-demand yang memeriksa WAIT_PENDING; point yang sudah disubmit berbeda dari point yang telah lengkap. Pada RADV winsys, radv_amdgpu_cs_submit memilih chunk timeline wait/signal bila has_timeline_syncobj, atau chunk binary IN/OUT jika sesuai jalur non-timeline.

Linux v6.12 drm_syncobj_find_fence mencari fence untuk handle/point; flag WAIT_FOR_SUBMIT menangani point yang belum tersedia melalui mekanisme tertentu. Timeline signal ioctl mengecek dukungan DRIVER_SYNCOBJ_TIMELINE. Ini bukan ajakan membuat ioctl langsung.

<!-- python-test: mde11-timeline-model -->
```python
submitted=7
completed=3
def ready(point):
    return completed>=point
assert submitted>=5 and not ready(5)
completed=5
assert ready(5) and not ready(7)
completed=7
assert ready(7)
```

Model memakai satu domain progress monotonik. Binary semaphore consumption dan timeline sequencing lintas proses memiliki aturan tambahan.

## MDE11.06 — dma_fence dan scheduler jobs

Fence menandai penyelesaian kerja tertentu. Linux dma_fence adalah mekanisme sinkronisasi kernel yang digunakan lintas driver dan perangkat. Kernel dapat mereferensikan fence dengan context/signaling, mengaitkan callback, dan melaporkan status kerjanya. Jangan menganggap semua fence signaled berarti semua pekerjaan berhasil: fence dapat menyampaikan error.

Scheduler menerima job dalam entity/queue software dan memilih job siap menurut dependency serta kebijakan. Scheduler tidak melihat semua algoritme Vulkan sebagai satu perintah atomik.

Pada Linux v6.12 drm_sched_job_init menyimpan entity, credits, alokasi scheduler fence dan dependency array. drm_sched_run_job_work memilih entity, pop job, memanggil ops->run_job dan menautkan callback completion fence. *Scheduled* fence dan *finished* fence berbeda: penjadwalan ke backend bukan penyelesaian kerja.

<!-- python-test: mde11-job-dag -->
```python
deps={"upload":set(),"compute":{"upload"},"copy":{"compute"}}
complete=set()
def ready():
    return sorted(j for j,d in deps.items() if j not in complete and d<=complete)
assert ready()==["upload"]
complete.add("upload")
assert ready()==["compute"]
complete.add("compute")
assert ready()==["copy"]
```

Ini model DAG berhingga. Tidak ada kernel scheduler, preemption atau hardware priority nyata.

## MDE11.07 — Barriers, cache visibility versus execution

Barrier adalah batas dependency, bukan selalu "stop semua GPU". Execution dependency mengatur kapan operasi dapat berjalan relatif operasi lain. Memory dependency juga mengatur availability dan visibility untuk akses yang terkait.

Contoh: compute A menulis storage buffer, compute B membaca hasil. Menunggu A dijadwalkan tidak cukup. Memory dependency compute/storage-write menuju compute/storage-read membuat urutan dan visibilitas yang diperlukan pada scope yang tepat.

Pada radv_cmd_buffer.c, radv_CmdPipelineBarrier2 memilih alasan barrier berdasarkan context runtime render pass, lalu memanggil radv_barrier dengan VkDependencyInfo. State flush_bits dalam command buffer menampung keputusan terkait cache/flush. radv_EndCommandBuffer juga menangani flush tertentu. Implementasi detail bergantung GPU generation, image state, format dan queue type.

Cache writeback/invalidation adalah mekanisme hardware-specific; jangan mengganti Vulkan barrier dengan dugaan satu cache instruction. Shader/program yang tampak benar pada satu GPU bisa gagal pada GPU lain bila dependency salah.

Contoh trace: A write X; B read X. Bila hanya ada event "A dispatched" lalu B, data mungkin belum siap. Bila trace memiliki A completion dan memory visibility yang relevan, model producer-consumer bisa divalidasi. Fence scheduler bukan pengganti scope memory Vulkan secara universal.

## MDE11.08 — Queue priority dan scheduling bounds

Priority berarti tingkat pilihan relatif, bukan deadline. Vulkan queue priority memberi petunjuk sesuai aturan API. Global priority extension/feature, kernel policy, permission dan hardware dapat memberi kelas tambahan. Jangan menjanjikan preemption latency atau fairness yang tidak dijamin.

Kernel DRM scheduler memiliki entities dan priority run queues; credit accounting membatasi jumlah kerja di backend pada desain tertentu. Linux v6.12 drm_sched_job_init memerlukan credits bukan nol; drm_sched_run_job_work menambahkan credits ketika job dijalankan. Credit adalah accounting unit, bukan otomatis microsecond.

Model: budget 8 credits; job J1=3, J2=4, J3=3. J1 dan J2 dapat memakai 7; J3 tidak muat sampai kredit dilepas. Priority tinggi tidak membolehkan melanggar kapasitas dalam model.

<!-- python-test: mde11-credit-model -->
```python
capacity=8
used=0
def can_submit(credits):
    return 0<credits<=capacity-used
assert can_submit(3)
used+=3
assert can_submit(4)
used+=4
assert not can_submit(3)
used-=3
assert can_submit(3)
```

Model hanya admission accounting, bukan algoritme scheduler aktual. Scheduling bound yang benar harus menyatakan asumsi tentang job duration, preemption, queue contention, power state, dependency, dan kebijakan. Jangan menyimpulkan hard-real-time dari priority atau finite benchmark.

## MDE11.09 — GPU hang, reset dan device lost

*Hang* adalah gejala kerja tidak menunjukkan progress yang diharapkan. Timeout, GPU page fault, error submission, firmware/kernel bug, overheating atau invalid API usage dapat berkontribusi; satu status tidak membuktikan penyebab.

Kernel driver dapat mendeteksi timeout dan menjalankan recovery/reset menurut mekanisme dan support perangkat. Aplikasi Vulkan dapat menerima VK_ERROR_DEVICE_LOST. Di radv_queue.c, radv_queue_submit mempunyai failure branch yang melaporkan GPUVM fault dan memakai vk_device_set_lost ketika state submission dianggap tidak dapat dilanjutkan aman. Ini keputusan source tertentu, bukan semua kegagalan pasti berasal dari hang hardware.

Tindakan aman: hentikan submit baru, jangan sengaja membuat workload hang, simpan log aplikasi/kernel yang dapat diakses secara sah, rekam hardware/driver/commit dan reproducer kecil. Jangan mengubah parameter watchdog, reset, firmware atau permission sistem untuk eksperimen pemula. Jika device lost, cleanup dan recreation hanya bila device masih tersedia dan aplikasi dapat memulihkan state dari sumber yang tepercaya.

## MDE11.10 — Deterministic trace validation

Trace adalah rekaman peristiwa dan relasi. Validasi berarti memeriksa trace terhadap invariant, bukan sekadar mencetak command names. Trace minimum toy: record, submit, schedule, complete; resource acquire/release; wait/signal point dan error.

Contoh kontrak model: submit setelah record, schedule setelah submit, complete setelah schedule, destroy setelah complete. Jika job bergantung upload, schedule compute hanya ketika upload selesai. Dalam real driver, kapan fungsi return, job scheduled, hardware completion, memory visibility dan presentation merupakan peristiwa berbeda.

<!-- python-test: mde11-trace-validator -->
```python
def valid(trace):
    state={}
    for ident,event in trace:
        expected={"record":None,"submit":"record","schedule":"submit",
                  "complete":"schedule","destroy":"complete"}
        if event not in expected or ident in state and state[ident]=="destroy":
            return False
        if state.get(ident)!=expected[event]:
            return False
        state[ident]=event
    return True
good=[("A","record"),("A","submit"),("A","schedule"),
      ("A","complete"),("A","destroy")]
assert valid(good)
assert not valid([("A","submit")])
assert not valid(good[:3]+[("A","destroy")])
assert not valid(good+[("A","record")])
```

Model sengaja sederhana; tidak mencakup reset/re-record reusable command buffer, interleaving barriers, errors, atau multiple queue. Validasi actual harus memakai trace schema dan ownership/version identity nyata.

**Landasan epistemologi.** Source code menjelaskan jalur implementation yang dibaca pada revision tertentu. Kernel source terpisah menjelaskan mekanisme versi tertentu. Model CPU menguji suatu invariant buatan, bukan validasi GPU, ioctl, kernel schedule, hang/reset atau klaim latency.


## Latihan (50 soal)

1. Recording berarti GPU selesai?
2. Apa command stream?
3. SPIR-V sama dengan stream?
4. radv_BeginCommandBuffer memanggil apa?
5. Apa batas record/submit fixture?
6. Apa winsys?
7. Apa batch?
8. IB berarti apa?
9. Queue Vulkan sama dengan hardware queue?
10. Batching boleh menghapus wait/signal?
11. DRM singkatan?
12. UAPI singkatan?
13. ioctl dilakukan melalui apa?
14. API kernel contoh AMDGPU submit?
15. Bolehkah menyimpulkan trace nyata dari dua source revision?
16. BO singkatan?
17. VA singkatan?
18. VA sama dengan alamat fisik?
19. Base 0x10000 offset 0x20?
20. Size1024 offset1000 length32?
21. Apa syncobj?
22. Timeline submitted7 completed3, wait5 siap?
23. Point5 selesai, wait4?
24. Binary object sama dengan timeline?
25. WAIT_PENDING membuktikan completion?
26. Apa dma_fence?
27. Fence signaled selalu sukses?
28. Scheduled berarti finished?
29. A→B→C, A complete, siap?
30. Apakah DAG model merepresentasikan seluruh scheduler?
31. Apa execution dependency?
32. Apa memory dependency?
33. A scheduled berarti hasil visible?
34. RADV barrier Vulkan memanggil apa?
35. Flush packet sama pada seluruh GPU?
36. Priority berarti deadline?
37. Credit 8, digunakan7, job3 diterima?
38. Setelah melepas4, sisa penggunaan?
39. Credit sama dengan microsecond?
40. Finite benchmark membuktikan hard real-time?
41. Device lost pasti hang hardware?
42. Apa tindakan pertama saat device lost?
43. Sengaja membuat hang untuk uji pemula?
44. Reset logical device sama memulihkan?
45. Bukti log diperlukan untuk apa?
46. Trace berisi complete sebelum submit valid?
47. Destroy sebelum complete?
48. Trace diagnostic perlu identity?
49. Recording dan presentation event sama?
50. Apakah model validasi membuktikan benar semua Vulkan workload?

## Evaluasi (10 soal)

1. Jelaskan empat batas record/API, winsys, UAPI, kernel.
2. Mengapa amdgpu_cs source beda versi tidak otomatis menunjukkan jalur runtime Mesa?
3. BO base1000 size64, offset60 length8?
4. Timeline submitted11 completed8, wait9 dan7?
5. Scheduled job A tetapi finished fence belum signal. Dependency B membutuhkan finish. B siap?
6. Compute A write storage dan B read, jelaskan dua aspek dependency.
7. Budget10, jobs4,6,1. Setelah dua pertama dan sebelum completion, ketiga?
8. GPU loss setelah submit; langkah aman?
9. Trace record, submit, schedule, destroy. Valid?
10. Apa bukti tambahan untuk klaim latency nyata?

## Kunci latihan

1. Tidak.
2. Representasi perintah internal perangkat.
3. Tidak, shader program berbeda dari command stream.
4. vk_command_buffer_begin.
5. Model CPU, bukan eksekusi hardware.
6. Lapisan abstraksi platform/kernel untuk driver.
7. Kumpulan pekerjaan yang disubmit.
8. Indirect buffer.
9. Tidak selalu satu-ke-satu.
10. Tidak.
11. Direct Rendering Manager.
12. Userspace API.
13. File descriptor dan struktur command.
14. DRM_IOCTL_AMDGPU_CS.
15. Tidak.
16. Buffer object.
17. Virtual address.
18. Tidak.
19. 0x10020.
20. Invalid, melewati size.
21. Objek DRM yang mengelola synchronization primitive.
22. Tidak.
23. Siap pada model monotonik.
24. Tidak.
25. Tidak.
26. Primitive kernel untuk completion dan synchronization.
27. Tidak, bisa melaporkan error.
28. Tidak.
29. B.
30. Tidak.
31. Mengatur relasi waktu eksekusi.
32. Mengatur availability/visibility akses terkait.
33. Tidak.
34. radv_barrier.
35. Tidak.
36. Tidak.
37. Tidak.
38. 3.
39. Tidak.
40. Tidak.
41. Tidak.
42. Hentikan submit baru.
43. Tidak.
44. Tidak.
45. Membedakan penyebab yang mungkin.
46. Tidak pada model.
47. Tidak.
48. Ya, terkait object/job/revision.
49. Tidak.
50. Tidak.

## Kunci evaluasi

1. API menyatakan kontrak; driver membentuk stream; winsys mengemas request; kernel memvalidasi dan menjadwalkan.
2. Build/kernel/device config dan runtime dispatch harus dibuktikan.
3. Invalid karena 68>64.
4. 9 belum,7 siap.
5. Tidak.
6. Execution ordering dan availability/visibility pada source write/destination read.
7. Tidak muat; tunggu credit dilepas.
8. Hentikan submit, simpan diagnostic, cleanup sesuai kontrak, pulihkan hanya bila mungkin.
9. Tidak, completion hilang.
10. Actual timestamp/trace schema, device/config/version, expected outcomes, scope dan data sampel.

## Kredit dan batas sumber

- K57 Mesa [official tree 96cb43121031992b85767f9c1be8f3f48e22b1d2](https://gitlab.freedesktop.org/mesa/mesa/-/tree/96cb43121031992b85767f9c1be8f3f48e22b1d2), signed mesa-26.2.4 tag object 3c479d6ab629eb9f6e2219fc77173058798e9795 menurut baseline kurikulum; actual source transport mirror chaotic-cx/mesa-mirror: src/amd/vulkan/radv_cmd_buffer.c (blob a8319c60d33a059314c1e0116c4745108c1dbed2; radv_BeginCommandBuffer, radv_EndCommandBuffer, radv_CmdPipelineBarrier2); src/amd/vulkan/radv_queue.c (44090def7390a68785cda0e346b58b7cad67ff86; radv_queue_submit_normal, radv_queue_submit); src/amd/vulkan/winsys/amdgpu/radv_amdgpu_cs.c (3abb1ee199d858ba5ee345bc3431750439e6bb92; radv_amdgpu_cs_submit); src/vulkan/runtime/vk_queue.c (b6b8ba7e2b4d5b8a3f29f8d190a2fa7f5e5c9d33; vk_queue_submit, vk_queue_submit_final); src/vulkan/runtime/vk_sync.c (e5eb1346f4d1f3b14c8f6da7fc70538e19040e0f; vk_sync_signal, __vk_sync_wait_many).
- K59: [Linux kernel v6.12](https://github.com/torvalds/linux/tree/v6.12), include/uapi/drm/amdgpu_drm.h (efe5de6ce208a141499dd66d45b196f33e10886b; DRM_IOCTL_AMDGPU_CS, chunk definitions), drivers/gpu/drm/amd/amdgpu/amdgpu_cs.c (d891ab779ca7f5168f8fd4e80c4f100c9b643186; amdgpu_cs_ioctl, amdgpu_cs_submit), drivers/gpu/drm/scheduler/sched_main.c (e97c6c60bc96efc452b3045b3e0d359fd2d51ac0; drm_sched_job_init, drm_sched_run_job_work), drivers/gpu/drm/drm_syncobj.c (8e3d2d7060f80ec8035ad5de49b6d849e3fa49f6; drm_syncobj_find_fence, drm_syncobj_timeline_signal_ioctl), drivers/dma-buf/dma-fence.c (0393a9bba3a8a9b9977b6f7e00e0d20c6d890a33; fence documentation); [DRM memory management](https://docs.kernel.org/gpu/drm-mm.html), sections DRM Sync Objects/GPU Scheduler.
- Model dan soal asli. Tidak ada raw ioctl, hardware packet injection, kernel build, hang/reset atau benchmark aktual. Source Linux v6.12 merupakan contoh independen dan bukan pasangan runtime teruji dengan Mesa 26.2.4.
