# Bab 3.1 A — Mesa Vulkan runtime: object, dispatch, queue dan common rendering

Kita sudah mengenal loader. Sekarang masuk ke kode Mesa setelah panggilan mencapai ICD. Runtime Mesa menyediakan bagian Vulkan yang dapat digunakan ulang antar-driver, tetapi backend tetap harus mengimplementasikan tanggung jawab hardware atau software miliknya.

Agar dapat mengikuti file dan symbol yang sama, bab ini mematok Mesa tag mesa-26.2.4 pada commit 96cb43121031992b85767f9c1be8f3f48e22b1d2 (signed tag object 3c479d6ab629eb9f6e2219fc77173058798e9795). Source dibaca melalui transport mirror chaotic-cx/mesa-mirror pada commit identik; alamat upstream resmi adalah GitLab Mesa. Bukti byte terhadap official source archive merupakan pemeriksaan terpisah, bukan hasil build. Nomor versi ini tidak menjanjikan semua platform telah menggunakannya.

## MDE03.01 — vk_object_base dan lifetime

Base berarti fondasi. Mesa memakai composition struktur C untuk pola pewarisan manual: object driver yang menggunakan runtime meletakkan vk_object_base atau struktur turunannya sebagai member pertama. Ini memungkinkan address base sama dengan address object driver sebagaimana kontrak helper.

Di src/vulkan/runtime/vk_object.h, struct vk_object_base memuat VK_LOADER_DATA di awal, type (VkObjectType), client_visible, referensi device atau instance, serta metadata object. VK_DEFINE_HANDLE_CASTS dan VK_DEFINE_NONDISP_HANDLE_CASTS menghasilkan helper untuk cast antara handle Vulkan dan pointer struct driver. Macro memakai pemeriksaan type dan static assertion offset sesuai aturan. Helper bukan alat memvalidasi semua handle stale atau sembarang pointer dari attacker.

Di vk_object.c, vk_object_base_init mengisi ICD_LOADER_MAGIC, type, client_visible=false, parent device, instance=NULL, object_name dan sparse private_data. Untuk object instance-level tersedia vk_object_base_instance_init, dengan parent instance dan device=NULL. vk_object_base_finish merapikan private data dan object name; vk_object_free memanggil base_finish kemudian allocator yang sesuai.

Perhatikan:
- Allocate storage tidak sama dengan object selesai.
- Object di-init belum tentu client_visible.
- Base finish bukan penghancur seluruh resource backend; driver harus menghancurkan miliknya.
- Pointer hasil cast tidak menambah ownership.
- Allocator dan parent perlu hidup saat cleanup bergantung padanya.

Epistemologi: ikuti lifecycle dari create sampai publish handle, return failure, dan destroy. Jika satu tahap gagal, tanyakan resource mana sudah diperoleh. Jangan sekadar mencari free di akhir fungsi dan menganggap semua jalur aman.

## MDE03.02 — vk_instance

Instance runtime mewakili konteks instance milik driver, bukan seluruh loader global. Struct vk_instance memuat allocator, app_info, supported dan enabled instance extensions, dispatch table, daftar/callback physical devices, debug state.

Trace di vk_instance.c:
1. vk_instance_init mengosongkan base struct, melakukan instance init dan menyimpan allocator.
2. Debug callback untuk create/destroy dipersiapkan awal agar diagnostic tersedia selama creation.
3. Versi aplikasi dan extension yang diminta diproses sesuai kontrak.
4. Dispatch table driver dapat ditambah common entrypoints.
5. Physical device management memakai daftar dan callback yang ditentukan driver.
6. vk_instance_finish menjalankan destroy_physical_devices, teardown callback debug dan resource runtime sesuai konfigurasi.

vk_common_EnumeratePhysicalDevices memanggil enumerate_physical_devices(instance), menggunakan output-array helper dan menyalin handle dari daftar physical_devices. Callback driver boleh menemukan nol perangkat yang kompatibel tanpa mengubahnya menjadi kegagalan seluruh enumeration, menurut dokumen runtime. Kegagalan nyata seperti out-of-memory tetap error.

Pada common runtime, try_create_for_drm dapat digunakan untuk enumerasi DRM yang sesuai. Tidak semua platform menggunakan DRM; jangan menggeneralisasi Linux mechanism ke Windows/macOS atau renderer software.

Periksa official docs Base object structs untuk kontrak callback dan source pinned untuk implementasi. Jika latest docs berbeda dari tag, gunakan source tag sebagai fakta implementasi.

## MDE03.03 — vk_physical_device

Physical device merepresentasikan kemampuan perangkat yang dipilih oleh aplikasi dari suatu instance. Ia menyimpan properties, supported features dan supported extensions sebelum logical device dibuat.

Dalam vk_physical_device.c, vk_physical_device_init mengosongkan struct, menginisialisasi base instance-level, menyimpan pointer instance, menyalin table support/properties bila pointer yang diberikan tidak NULL, dan menyusun physical-device dispatch table. Bila pointer support NULL, awalnya nol; driver wajib mengisi kemampuan yang benar sebelum mengeksposnya.

Khronos API membedakan daftar device extensions, features bit, limits/properties, queue families, memory properties. Satu fitur bisa memerlukan beberapa syarat. Jangan mengiklankan extension karena entrypoint ada saja; resource limits, semantics, synchronization, shader support dan test conformance harus memenuhi kontrak.

Trace vk_common_EnumerateDeviceExtensionProperties memakai support table physical device. vk_physical_device_check_device_features dipakai saat logical device initialization untuk memeriksa permintaan feature.

Contoh P1 mendukung timelineSemaphore, P2 tidak. Common runtime bisa membantu representasi sync dan emulasi di backend yang sesuai, tetapi driver harus tetap melaporkan kemampuan berdasarkan implementasi lengkap. Nama hardware yang sama tidak menjamin dukungan semua build/OS.

## MDE03.04 — vk_device

Logical device memiliki enabled extensions/features, allocator, physical parent, device-level dispatch table, queue list, sync/timeline mode serta resource runtime lainnya. Metadata supported physical dan metadata enabled logical tidak boleh disatukan.

Source vk_device_init:
- Memulai base device dan memilih allocator dari parameter atau instance fallback.
- Menyimpan physical parent.
- Menyalin driver dispatch table yang diberikan, menambahkan common entries tanpa overwrite.
- Memeriksa setiap requested device extension terhadap table support physical.
- Memanggil vk_physical_device_check_device_features, lalu collect_enabled_features.
- Menyiapkan queue list, timeline/submit mode dan resource runtime lain.

Jika extension tidak tersedia, hasil dapat VK_ERROR_EXTENSION_NOT_PRESENT; bila feature tidak didukung dapat VK_ERROR_FEATURE_NOT_PRESENT sesuai check. Source actual menggunakan VkDeviceCreateInfo::ppEnabledExtensionNames; halaman latest docs Base object structs bagian penjelasan vk_device_init menyebut VkInstanceCreateInfo di satu kalimat, tetapi itu ketidaksesuaian dokumentasi dengan signature dan source. Jangan mengikuti nama struct yang salah.

vk_device_get_proc_addr memakai vk_device_dispatch_table_get_if_supported dengan API version instance, instance enabled extensions, device enabled extensions. Function pointer lookup masih bukan pemeriksaan setiap valid usage command.

vk_device_finish mengasumsikan driver telah merapikan queue sendiri (assert list kosong), finalize sync dan cleanup runtime. Driver yang memanggil finish sebelum queue/thread selesai dapat melanggar invariant. Tanggung jawab backend harus dibuktikan pada create/destroy driver nyata, bukan diasumsikan dari common runtime.

## MDE03.05 — Table entrypoint dan extension yang dihasilkan

Generate berarti menghasilkan. Registry Vulkan XML mendeskripsikan command, parameter, alias, extension dan version/guard. Mesa menggunakan script Python/Meson untuk membentuk table C yang konsisten dengan registry.

Source pinned:
- src/vulkan/util/vk_entrypoints.py mengurai data entrypoint/alias dari XML.
- vk_entrypoints_gen.py membentuk declaration, prefix-specific entrypoint tables, weak optional symbol pada platform yang mendukung atau mekanisme alternatename MSVC. Simbol yang tidak diimplementasikan dapat menjadi NULL dalam table tertentu.
- vk_extensions_gen.py menghasilkan VkExtensionProperties arrays dan bool extension table terpisah instance/device.
- vk_dispatch_table_gen.py membentuk table dispatch dan lookup logic; alias dapat berbagi slot, tetapi nama lookup masih mengikuti syarat support.
- runtime/meson.build menambahkan custom targets untuk vk_common_entrypoints, vk_cmd_queue, vk_cmd_enqueue_entrypoints, vk_dispatch_trampolines.

Perbedaan entrypoint table dan dispatch table penting. Entry table mencatat simbol konkrit yang tersedia dalam source driver; dispatch table menggabungkan alias/implementasi yang seharusnya dipanggil runtime. Guard platform menjaga layout table tetap sesuai konfigurasi; jangan edit file generated langsung ketika perbaikannya berasal dari XML atau generator.

Pada official Dispatch docs, table driver dapat dihasilkan dengan prefix tertentu. Runtime menawarkan fungsi vk_instance_dispatch_table_from_entrypoints, vk_physical_device_dispatch_table_from_entrypoints, vk_device_dispatch_table_from_entrypoints dengan parameter overwrite. Untuk alias yang digabung, cek source generator: konflik dua implementasi alias tidak boleh diasumsikan bebas; tujuan alias adalah semantics yang sama sesuai API. Model di bawah menolak konflik dalam satu kelompok agar lebih jelas; ini kebijakan model, bukan klaim semua rincian generator.

Epistemologi: untuk perubahan generator, bukti bukan hanya satu output yang terlihat baik. Regenerate, cek diff yang dimaksud, compile berbagai guard/platform yang relevan, dan test lookup alias serta unsupported names. Kita tidak melakukan build tersebut di fixture.

## MDE03.06 — Common entrypoints dan override driver

Override berarti mengganti atau mengungguli. Common runtime menyediakan fallback untuk sebagian command yang hardware-agnostic atau wrapper lama, tetapi driver dapat memberikan implementasi sendiri.

Pola inisialisasi umum:
1. Isi table dari entrypoint driver dengan overwrite true.
2. Tambahkan table WSI atau komponen lain sesuai urutan driver.
3. vk_*_init menambahkan common entrypoints tanpa menimpa slot yang sudah diisi.
4. Panggilan kemudian memakai slot sesuai object.

Official docs memberi pola BindBufferMemory lama yang membentuk struct BindBufferMemoryInfo lalu meneruskan ke BindBufferMemory2 melalui device dispatch table. Ini membantu satu implementasi modern melayani wrapper, dengan valid usage yang tetap harus dipenuhi.

Jika fungsi common memanggil slot yang menunjuk balik padanya tanpa kemajuan, recursion. Jika driver mengganti slot yang tidak mengimplementasikan semua semantics yang dipakai wrapper common, masalah backend. Periksa actual call graph antar-slot, unit test wrapper dengan stub, dan jalankan CTS yang relevan sebelum menyatakan extension tersedia.

Jangan menyamakan "slot function pointer tidak NULL" dengan conformance. Dispatch map hanya menunjukkan alamat implementasi yang dipilih, bukan kebenaran GPU operation.

## MDE03.07 — Queue dan runtime submit

Queue berarti antrean. Submit berarti menyerahkan pekerjaan. Dalam Vulkan, vkQueueSubmit2 menerima waits, command buffers, signals dan fence yang sesuai. Host call yang berhasil bukan bukti semua GPU pekerjaan telah selesai.

Di src/vulkan/runtime/vk_queue.c:
- vk_queue_init menginisialisasi base queue, lock, memasukkan queue dalam daftar device, menyimpan family/index, dan menyiapkan submit mode/list.
- vk_common_QueueSubmit2 memeriksa device loss, menangani submitCount=0 (jika fence ada, jalur signal sync), membentuk vulkan_submit_info, membuat vk_queue_submit, dan dapat menggabungkan beberapa submission. Fence terkait submission terakhir pada struktur ini.
- vk_queue_submit memilih immediate, deferred atau threaded sesuai mode dan kondisi.
- vk_queue_submit_final mencapai driver_submit callback dengan lock yang relevan, menangani hasil dan memasang signal timeline points sesuai jalurnya.

Timeline mode di vk_device.c/header:
- NONE atau NATIVE biasanya memilih immediate.
- EMULATED memakai deferred queue; runtime membantu menyelesaikan dependensi wait-before-signal melalui vk_device_flush dan vk_queue_flush.
- ASSISTED dapat memakai thread atau on-demand sesuai konfigurasi; vk_queue_submit memeriksa VK_SYNC_WAIT_PENDING untuk melihat apakah dependensi telah diserahkan kepada kernel.
- Pending berarti operasi/kepastian signal telah diajukan pada jalur yang relevan, tidak sama dengan signal selesai.

Contoh Q0 menunggu timeline value 5 yang belum submitted, Q1 kemudian menyerahkan pekerjaan signal value 5. Dalam model deferred, informasi bahwa signal point telah dipasang dapat membuat Q0 layak disubmit ke backend, tetapi Q0 belum boleh dianggap selesai sebelum dependency benar-benar terpenuhi. Queue ordering dan aturan stage/access Vulkan tetap menentukan execution/memory dependency; jangan mengganti semuanya dengan FIFO CPU.

Untuk failure, vk_queue_submit mempunyai jalur cleanup; device loss ditangani menurut contract runtime. Jangan mengasumsikan kegagalan batch selalu berarti semua pekerjaan sebelumnya rollback, sebab implementasi dapat telah submit beberapa bagian sebelum error tertentu. Jika butuh membuktikan transactional semantics, audit seluruh jalur dan spesifikasi yang relevan.

## MDE03.08 — Command pool dan recycling

Pool adalah tempat menyimpan resource yang dapat digunakan ulang. Command pool Vulkan mengelola command buffer terkait queue family dan lifetime. External synchronization tetap harus dipenuhi oleh aplikasi; common pool bukan jaminan thread-safe untuk akses liar.

Source vk_command_pool.c:
- vk_command_pool_init menyimpan flags, queue family, allocator, ops dari device, list aktif dan free lists.
- should_recycle_command_buffers hanya mengaktifkan recycling jika AllocateCommandBuffers menunjuk common implementation dan callback reset tersedia.
- vk_common_AllocateCommandBuffers mengambil object bebas dengan level yang sesuai atau memanggil ops->create. Jika allocation gagal di tengah, ia recycle/destroy yang sudah dibuat dan menulis NULL pada semua output slots.
- vk_common_FreeCommandBuffers melakukan recycle_or_destroy untuk handle nonnull.
- vk_common_ResetCommandPool meneruskan reset ke live buffers, dengan flag yang terkait.
- vk_command_pool_trim dan finish menghancurkan free cached objects; finish merapikan active list juga.

vk_command_buffer.c, vk_command_buffer_recycle memanggil ops->reset dengan RELEASE_RESOURCES_BIT lalu vk_object_base_recycle. vk_command_buffer_reset meluruskan dynamic graphics state, recording result, render pass state, command queue/meta objects, debug labels. vk_command_buffer_finish melepaskan resource common dan base. Driver ops bertanggung jawab pada batch buffers, upload buffers dan state backend.

Recycling membedakan logical lifetime dari storage. Sesudah vkFreeCommandBuffers, aplikasi tidak lagi memiliki handle hidup, walaupun runtime menyimpan object untuk dipakai alokasi baru. Alamat dapat sama pada object baru. Debug oracle sebaiknya memakai generation identifier; Mesa tidak diklaim mengimplementasikan generation token persis seperti model.

Jangan reset/free command buffer pending yang masih dipakai GPU. Tunggu completion sesuai Vulkan synchronization. Pool recycling tidak memaksa pekerjaan GPU selesai. Trim juga bukan mekanisme synchronization.

## MDE03.09 — Pipeline, graphics state dan common render pass

Pipeline adalah susunan tahap kerja. Graphics pipeline mencakup shader stages, input assembly, rasterization, multisample, depth/stencil dan blend state, serta kebutuhan interface rendering. Mesa common runtime menyediakan representasi state yang dapat dipakai driver.

Source vk_graphics_state.c:
- vk_graphics_pipeline_state_fill mengambil VkGraphicsPipelineCreateInfo dan membentuk sub-state yang relevan, memperhitungkan state dynamic dan bagian yang hilang.
- State yang tidak diperlukan (misal karena rasterizer discard atau seluruh group dynamic) bisa NULL.
- Driver dapat memakai struct all_state sementara pada stack atau mengalokasikan state untuk lifetime pipeline/library sesuai kontrak.
- vk_dynamic_graphics_state_init/clear membentuk state default runtime dan mempertahankan storage pointer tertentu sambil mengosongkan isi yang perlu.
- Merge state pipeline libraries hanya sah menurut asumsi kompatibilitas/identik untuk field yang tumpang tindih; bukan bebas overwrite conflict.

vk_pipeline.c menyediakan vk_common_CreateGraphicsPipelines dan helper compile logic untuk driver yang mengadopsi common pipeline path. Source memeriksa cache dan batch creation; kegagalan sebagian pipeline mengikuti aturan API, bukan klaim seluruh batch atomik. Backend shader ops tetap harus menghasilkan representasi yang benar.

Render pass common di vk_render_pass.c, vk_common_CreateRenderPass2 membentuk state attachment/subpass/dependency. Common implementation dapat menurunkan subpass ke dynamic rendering:
- vk_common_CmdBeginRenderPass2 mengikat render_pass/framebuffer/render_area pada command buffer.
- begin_subpass menyusun attachments, load ops dan layout transition, meneruskan CmdBeginRendering melalui dispatch.
- vk_common_CmdNextSubpass2 mengakhiri subpass sebelumnya dan memulai berikutnya.
- vk_common_CmdEndRenderPass2 mengakhiri subpass dan menyusun transition final layouts/barriers sesuai state.

Official Render Passes docs menjelaskan common code tidak menghilangkan semua kewajiban driver. Input attachments dapat memerlukan lowering NIR dan dukungan feedback/self-dependencies. Dynamic rendering sendiri bukan otomatis layout transition umum atau synchronization lengkap. Jangan menerjemahkan seluruh render pass menjadi satu begin/end tanpa mempertahankan dependency, resolve, multiview, initial/final layout dan state lain yang diwajibkan.

## MDE03.10 — Error, ownership dan teardown

Teardown berarti membongkar komponen dalam urutan sesuai dependensi. Driver harus membuktikan setiap object yang dibuat memiliki owner dan cleanup, termasuk partial initialization.

Prinsip praktis:
- Buat resource dengan allocator yang sesuai, rilis menggunakan pasangan yang benar.
- Catat tahap yang sudah berhasil; unwind hanya tahap tersebut.
- Jangan publish handle sebelum object siap.
- Jalur device lost harus merapikan queue/thread/submit sesuai kontrak dan melaporkan error yang tepat; jangan menyembunyikan error dengan mengembalikan sukses.
- Bedakan assertion internal (invariant programmer) dari dukungan input/feature yang harus menghasilkan VkResult sesuai API.

Source _vk_device_set_lost di vk_device.c menandai state lost dan melaporkan VK_ERROR_DEVICE_LOST. Ada opsi debug abort pada konfigurasi tertentu, bukan mekanisme recovery umum. vk_queue_finish menghentikan submit thread bila mode threaded, mengosongkan queued submissions sesuai kondisi device lost, lalu cleanup sync/list. vk_device_finish memeriksa queue kosong. Ini memberi contoh urutan queue dahulu, device kemudian, tetapi aplikasi juga wajib mematuhi object lifetime Vulkan.

Trace ownership dari root:
```text
vk_instance
  └─ vk_physical_device (parent instance, capabilities)
      └─ vk_device (logical enablement, allocator, dispatch)
          ├─ vk_queue (submit state, driver callback)
          └─ vk_command_pool
              ├─ command buffers live
              └─ cached free slots (internal storage)
```
Diagram menunjukkan ancestry dan resource grouping; vk_physical_device tidak otomatis meng-own semua logical device untuk dihancurkan melalui instance. Aplikasi harus mematuhi urutan destruction dan driver harus menangani backend ownership miliknya.

### Fixture CPU model runtime

Model ini menguji table override, supported/enablement, lifecycle, allocation failure rollback, cached slot reuse dan dependency pending vs completion. Generation handle hanya model, bukan format handle Mesa. Scheduler kecil ini merepresentasikan satu kondisi wait-before-signal, bukan implementasi vk_sync atau Vulkan memory model.

<!-- python-test: mde-runtime-dispatch-pool-submit -->
```python
from dataclasses import dataclass

def overlay(table, entries, overwrite=False):
    for name,func in entries.items():
        if func is not None and (overwrite or table.get(name) is None):
            table[name]=func

def compact(entries, aliases):
    result={}
    for name,func in entries.items():
        slot=aliases.get(name,name)
        if func is None: continue
        if slot in result and result[slot]!=func:
            raise ValueError("alias conflict")
        result[slot]=func
    return result

def init_device(supported_ext,supported_feat,requested_ext,requested_feat):
    if not set(requested_ext)<=set(supported_ext):
        return "EXTENSION_NOT_PRESENT", None
    if not set(requested_feat)<=set(supported_feat):
        return "FEATURE_NOT_PRESENT", None
    return "SUCCESS",(frozenset(requested_ext),frozenset(requested_feat))

@dataclass(frozen=True)
class Handle:
    slot: int
    generation: int

class Pool:
    def __init__(self):
        self.next_slot=0
        self.free=[]
        self.live={}
        self.generations={}
    def alloc(self):
        if self.free:
            s=self.free.pop()
        else:
            s=self.next_slot
            self.next_slot+=1
        gen=self.generations.get(s,0)+1
        self.generations[s]=gen
        h=Handle(s,gen)
        self.live[h]="initial"
        return h
    def batch(self,n,fail_at=None):
        result=[]
        for i in range(n):
            if fail_at==i:
                for h in reversed(result): self.release(h)
                return [None]*n
            result.append(self.alloc())
        return result
    def record(self,h):
        assert self.live.get(h)=="initial"
        self.live[h]="executable"
    def submit(self,h):
        assert self.live.get(h)=="executable"
        self.live[h]="pending"
    def complete(self,h):
        assert self.live.get(h)=="pending"
        self.live[h]="executable"
    def release(self,h):
        if h not in self.live or self.live[h]=="pending":
            raise ValueError("invalid or pending")
        del self.live[h]
        self.free.append(h.slot)
    def trim(self):
        self.free.clear()

@dataclass
class Job:
    name: str
    waits: frozenset
    signals: frozenset
    submitted: bool=False
    complete: bool=False

class Scheduler:
    def __init__(self):
        self.queues=[[],[]]
        self.pending=set()
        self.signaled=set()
        self.lost=False
        self.log=[]
    def push(self,q,job):
        if self.lost: raise ValueError("device lost")
        self.queues[q].append(job)
    def flush(self):
        if self.lost: raise ValueError("device lost")
        while True:
            progress=False
            for queue in self.queues:
                # Head of each queue in this abstract submission model.
                for j in queue:
                    if j.submitted: continue
                    if j.waits<=self.pending:
                        j.submitted=True
                        self.pending.update(j.signals)
                        self.log.append(j.name)
                        progress=True
                    break
            if not progress: return
    def complete_job(self,q,job):
        if not job.submitted or not job.waits<=self.signaled:
            raise ValueError("dependency incomplete")
        for j in self.queues[q]:
            if j is job: break
            if not j.complete: raise ValueError("queue order")
        job.complete=True
        self.signaled.update(job.signals)

def rejects(f,msg):
    try: f()
    except ValueError as e: assert str(e)==msg
    else: raise AssertionError("expected error")

aliases={"DrawKHR":"Draw"}
assert compact({"Draw":None,"DrawKHR":"driver-draw"},aliases)=={"Draw":"driver-draw"}
rejects(lambda:compact({"Draw":"A","DrawKHR":"B"},aliases),"alias conflict")
table={}
overlay(table,{"Create":"driver-create","Draw":"driver-draw"},True)
overlay(table,{"Draw":"common-draw","Destroy":"common-destroy"})
assert table=={"Create":"driver-create","Draw":"driver-draw","Destroy":"common-destroy"}
assert init_device({"X"},{"f"},{"Y"},set())[0]=="EXTENSION_NOT_PRESENT"
assert init_device({"X"},{"f"},{"X"},{"g"})[0]=="FEATURE_NOT_PRESENT"
assert init_device({"X"},{"f"},{"X"},{"f"})==("SUCCESS",(frozenset({"X"}),frozenset({"f"})))
p=Pool()
h=p.alloc(); p.record(h); p.submit(h)
rejects(lambda:p.release(h),"invalid or pending")
p.complete(h); p.release(h)
h2=p.alloc()
assert h2.slot==h.slot and h2.generation!=h.generation
rejects(lambda:p.release(h),"invalid or pending")
before=set(p.live)
assert p.batch(3,fail_at=2)==[None,None,None]
assert set(p.live)==before
p.release(h2); p.trim()
assert not p.live and not p.free

s=Scheduler()
waiting=Job("wait",frozenset({5}),frozenset({6}))
producer=Job("signal",frozenset(),frozenset({5}))
s.push(0,waiting); s.flush()
assert s.log==[]
s.push(1,producer); s.flush()
assert s.log==["signal","wait"]
assert s.pending=={5,6} and s.signaled==set()
rejects(lambda:s.complete_job(0,waiting),"dependency incomplete")
s.complete_job(1,producer); s.complete_job(0,waiting)
assert s.signaled=={5,6}
s.lost=True
rejects(lambda:s.push(0,Job("later",frozenset(),frozenset())),"device lost")
```

Fixture pending set menandai signal point yang dapat menjadi dependency backend setelah submission, bukan hasil GPU selesai. Ia tidak memodelkan semaphore binary, external import/export, partial pipeline failure, threading, memory visibility, queue family transfers atau device-lost races. Uji ini hanya local reasoning dengan expected outputs; bukan CTS, driver build, conformance atau hardware run.

### Sumber aktual dan trace pinned

K57 — official Mesa [Base object structs](https://docs.mesa3d.org/vulkan/base-objs.html), [Dispatch](https://docs.mesa3d.org/vulkan/dispatch.html), [Command Pools](https://docs.mesa3d.org/vulkan/command-pools.html), [Graphics state](https://docs.mesa3d.org/vulkan/graphics-state.html), [Render Passes](https://docs.mesa3d.org/vulkan/renderpass.html). Dokumentasi latest menjelaskan desain; source pinned menentukan rincian versi.

Source upstream resmi: [Mesa GitLab mesa-26.2.4](https://gitlab.freedesktop.org/mesa/mesa/-/tree/mesa-26.2.4), tag object 3c479d6ab629eb9f6e2219fc77173058798e9795, commit 96cb43121031992b85767f9c1be8f3f48e22b1d2. Daftar blob Git yang dibaca via mirror transport commit identik berikut menunjukkan exact attribution; mirror bukan upstream resmi. Perbandingan dengan official archive adalah pekerjaan verifikasi terpisah.

| Path dalam source | Git blob | Symbol/isi yang diaudit |
| --- | --- | --- |
| src/vulkan/runtime/vk_object.h | 6bbfaa412f8533d2ac313234b74357f528468b24 | vk_object_base, cast macros |
| src/vulkan/runtime/vk_object.c | c1e9535315f4c4dea7a7b0a9e4bdead42be869c6 | base init/finish/recycle, alloc/free |
| src/vulkan/runtime/vk_instance.c | 420ab21cd0b92a57d8b2d642b3245f6f867221bb | init/finish, EnumeratePhysicalDevices, get_proc_addr |
| src/vulkan/runtime/vk_physical_device.c | 35703867c797bcb3c767de0e02335e5c6eac047e | init/finish, extension enumeration, feature check |
| src/vulkan/runtime/vk_device.c | 1b422dc8a6c5e8aab69622f13ac647a55f193087 | init/finish, get_proc_addr, flush, device lost |
| src/vulkan/runtime/meson.build | 7da99c886ea4dce01ff5c74cb820101009d031f3 | generated custom targets |
| src/vulkan/util/vk_entrypoints.py | a8280bae2ffc6919c722bf3397ea614061c9ba9d | parsing entrypoint definitions |
| src/vulkan/util/vk_entrypoints_gen.py | 9dbe00eefbe35c0d165c986366211df085d34144 | templates, weak/multiple dispatch-level tables |
| src/vulkan/util/vk_extensions_gen.py | 556e8fcb9e052956ee90ed9a5e4f58fac5921000 | instance/device extension generation |
| src/vulkan/util/vk_dispatch_table_gen.py | c2776d26083539157566cef9272143ef6e694baa | alias compaction, generated dispatch lookup |
| src/vulkan/runtime/vk_queue.c | b6b8ba7e2b4d5b8a3f29f8d190a2fa7f5e5c9d33 | init/finish, QueueSubmit2, submit/final/flush |
| src/vulkan/runtime/vk_command_pool.c | 3eea789135323bd8162c51cc8dddc2e81fb060b5 | should_recycle, allocation rollback, free/reset/trim |
| src/vulkan/runtime/vk_command_buffer.c | f23ad4b0211a5ec7b1d1076af568c68249861c7d | init/reset/recycle/finish |
| src/vulkan/runtime/vk_pipeline.c | 4c06e7db9067394192dd44f554a95f1c161e0855 | common graphics pipelines |
| src/vulkan/runtime/vk_graphics_state.c | 990c3d5f3781db770aff201834fc2b5be834b0d2 | state fill, dynamic initialization/clear |
| src/vulkan/runtime/vk_render_pass.c | 446ad828ad458b46145ee9c7521c3b2a8712e1e3 | CreateRenderPass2, Begin/EndRenderPass2, begin_subpass |

K54 — Vulkan-Docs v1.4.372 pinned 52a587d618bb7be59f3ed023843ac813c65c2247, [fundamentals.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/v1.4.372/chapters/fundamentals.adoc) Object Model, Object Lifetime, Queue Operation, Valid Usage; [initialization.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/v1.4.372/chapters/initialization.adoc) Command Function Pointers. K58 — official loader Driver Interface v1.4.372, Driver Dispatchable Object Creation. Semua contoh, oracle dan latihan adalah model pendidikan asli.

## Latihan bertahap

1. Mengapa vk_object_base diletakkan pertama?
2. Apa tujuan VK_LOADER_DATA?
3. Apa fungsi VkObjectType pada base?
4. Apakah helper cast membuktikan handle stale aman?
5. Apa client_visible saat base baru di-init?
6. Apa beda base init device vs instance-level?
7. Apakah base_finish membebaskan seluruh resource backend?
8. Siapa harus menjaga allocator hidup?
9. Apa saja state vk_instance?
10. Apa tujuan callback debug awal?
11. Bagaimana common physical enumeration menangani hasil array?
12. Apakah nol perangkat kompatibel selalu error?
13. Apakah DRM enumeration wajib semua platform?
14. Apa isi vk_physical_device?
15. Apa arti support pointer NULL saat init?
16. Apakah ada entrypoint cukup untuk menyatakan extension support?
17. Beda supported vs enabled feature?
18. vk_device_init memakai allocator mana bila parameter NULL?
19. Bagaimana common table ditambahkan ke driver table?
20. Apa error untuk extension yang tidak didukung?
21. Apa error untuk feature yang tidak didukung?
22. Apakah procaddr lookup memvalidasi segala valid usage?
23. Apa invariant queue pada vk_device_finish?
24. Apa input generator Vulkan?
25. Apa beda entrypoint table dan dispatch table?
26. Mengapa tidak mengedit generated file langsung?
27. Apa maksud weak symbol optional?
28. Mengapa extension tables terpisah instance dan device?
29. Jika slot Draw diisi driver dan common, mana menang ketika overwrite=false?
30. Apa guna wrapper Foo menjadi Foo2?
31. Kapan common wrapper bisa menyebabkan recursion?
32. Apakah slot nonnull membuktikan conformance?
33. Apakah QueueSubmit2 sukses berarti GPU selesai?
34. Apa komponen penting vk_queue_submit?
35. Fence dalam batch submit common dipasang pada bagian mana?
36. Apa fungsi driver_submit callback?
37. Apa beda pending dan signaled?
38. Apa strategi umum EMULATED timeline mode?
39. Apa tujuan WAIT_PENDING dalam on-demand submit thread?
40. Apakah failure batch pasti rollback semua submit?
41. Kapan recycling command buffer common diaktifkan?
42. Apa yang terjadi pada batch allocation jika item ke-3 gagal?
43. Apakah alamat buffer reuse berarti object lama masih hidup?
44. Apa tujuan trim command pool?
45. Bolehkah free buffer pending?
46. Apa tujuan graphics_pipeline_state_fill?
47. Apakah semua sub-state harus nonnull?
48. Apa asumsi merge overlapping pipeline library state?
49. Apa yang common renderpass turunkan saat begin_subpass?
50. Mengapa common rendering tidak otomatis menyelesaikan semua synchronization?
51. Apa tugas driver terhadap input attachment?
52. Mengapa device lost tidak boleh disamarkan sebagai success?
53. Apa urutan queue dan device finish?
54. Apa arti generation token dalam fixture?
55. Apakah Python model membuktikan Mesa conformance?

## Evaluasi mandiri

1. Jelaskan lifecycle object driver dari allocation sampai publish dan destroy, termasuk base metadata dan cleanup.
2. Beri dua contoh kesalahan yang muncul jika physical supported dan logical enabled disatukan.
3. Jelaskan hubungan registry XML, generator, entrypoint table, dispatch table, lookup alias dan support gate.
4. Driver menyediakan Draw dan Create; common menyediakan Draw dan Destroy. Hasil overlay tanpa overwrite?
5. Dua queue, Q0 wait5 signal6, Q1 signal5. Jelaskan kapan Q0 dapat disubmit dan kapan selesai dalam model pending/completion.
6. Pada batch command allocation 4, gagal saat index 2. Jelaskan rollback dan output contract.
7. Satu cached command buffer slot 8 dibebaskan dan dipakai ulang. Mengapa handle lama tetap tidak sah? Apa yang diuji model generation?
8. Jelaskan dua strategi penyimpanan state pipeline (stack sementara dan owned allocation) serta risiko lifetime.
9. Sebutkan empat tanggung jawab common render pass dan dua tanggung jawab yang masih diperlukan backend.
10. Buat checklist debugging device creation / submit failure yang memisahkan source evidence, CPU model, driver build dan GPU runtime.

## Pembahasan latihan

1. Agar address driver object dan base sesuai kontrak cast dan runtime logging.
2. Slot ABI loader untuk magic/dispatch terkait.
3. Pemeriksaan runtime type object pada helper/debug.
4. Tidak, pointer dangling tidak aman.
5. False.
6. Device base menyimpan device, instance-level menyimpan instance.
7. Tidak, backend mesti cleanup resource miliknya.
8. Owner object sesuai hierarchy/lifecycle.
9. Allocator, app info, extensions, dispatch, physical management, debug state.
10. Diagnostic selama create/destroy tersedia.
11. Menggunakan output-array helper, isi dari daftar perangkat setelah enumeration.
12. Tidak, driver dapat sukses dengan daftar kosong.
13. Tidak.
14. Instance parent, support/features/properties, physical dispatch dan state lain.
15. Awalnya nol; driver mengisi kemampuan yang benar sebelum expose.
16. Tidak, semantics dan kemampuan aktual harus lengkap.
17. Supported dapat diiklankan physical, enabled dipilih logical device.
18. Allocator parent instance.
19. Common entrypoint ditambahkan tanpa overwrite driver.
20. VK_ERROR_EXTENSION_NOT_PRESENT.
21. VK_ERROR_FEATURE_NOT_PRESENT.
22. Tidak.
23. Queue list harus kosong setelah driver tear down.
24. Vulkan API XML registry.
25. Entrypoint table mencatat simbol, dispatch table menggabungkan slot implementation/alias.
26. Regenerasi dapat menghapus edits; perbaiki sumber pembentuknya.
27. Simbol yang tidak ada dapat menjadi NULL sesuai mekanisme platform.
28. Scope dan enablement berbeda.
29. Driver Draw.
30. Satu implementasi modern melayani command lama dengan translasi input.
31. Jika slot yang dipanggil menunjuk kembali wrapper tanpa kemajuan.
32. Tidak.
33. Tidak, pekerjaan dapat asinkron.
34. Waits, command buffers, signals, fence/state tambahan.
35. Submission terakhir dalam pembentukan info normal.
36. Menyerahkan kerja ke backend driver sesuai kontrak.
37. Signal point sudah diajukan/pending beda dari signal telah selesai.
38. Deferred dan flush saat dependency bisa diselesaikan.
39. Mengetahui apakah dependency belum submitted sehingga thread mungkin perlu dibuat.
40. Tidak otomatis; sebagian pekerjaan mungkin telah diserahkan.
41. Common AllocateCommandBuffers dan reset callback tersedia.
42. Recycle/destroy yang sudah berhasil, seluruh output NULL.
43. Tidak; reuse storage berbeda dari hidupnya handle.
44. Melepaskan cached free resources.
45. Tidak, harus menunggu sesuai aturan.
46. Membentuk canonical graphics sub-state dari create info.
47. Tidak; state yang tidak relevan/sepenuhnya dynamic dapat NULL.
48. Umumnya identik; render pass state ada pengecualian spesifik.
49. Dynamic rendering attachments/state, dengan transitions/barriers yang perlu.
50. Dependensi, layout dan memory scopes harus tetap diwujudkan sesuai semantics.
51. Lowering sesuai pipeline/compiler dan support input/feedback yang relevan.
52. Kontrak VkResult harus benar, caller harus mengetahui device tidak tersedia.
53. Queue teardown dahulu, device finish sesudah list kosong.
54. Mendeteksi stale logical object walau cached slot reuse; bukan ABI Mesa.
55. Tidak.

## Pembahasan evaluasi

1. Allocate storage dengan allocator benar; init base type/loader data/parent/metadata; init backend state; publish handle setelah siap. Jika gagal, unwind bagian yang sudah dibangun. Destroy resource backend, finish base metadata, lalu free storage sesuai allocator.
2. Menganggap feature yang didukung tetapi tidak diminta sudah aktif dapat melanggar valid usage; membuat logical enablement global dapat mempengaruhi device lain yang memilih set fitur berbeda.
3. XML sumber metadata command/extension/alias. Generator membentuk declarations, entrypoint arrays dan compact dispatch maps. Alias dapat share implementasi, tetapi retrieval nama harus memenuhi core/extension availability. Jangan mengubah generated output tanpa source rule.
4. Create driver, Draw driver, Destroy common.
5. Saat Q1 submit memasang signal point 5, pendency menjadi diketahui sehingga backend dapat menerima Q0 dengan wait dependency. Q0 belum complete sampai 5 benar-benar signaled; model lalu menghasilkan signal6 setelah Q0 selesai.
6. Item 0 dan 1 sudah sukses, recycle/destroy keduanya, hasil VkResult failure, output semua NULL sebanyak 4.
7. Storage dipakai ulang tetapi logical lifetime pertama berakhir. Generation model membedakan (8,g) dan (8,g+1), sehingga release/use token lama ditolak. Actual Vulkan handle tidak boleh dipakai setelah free.
8. Stack all_state efisien untuk pemakaian segera selama stack hidup; state yang disimpan pipeline/library membutuhkan owned allocation yang bertahan cukup lama. Menyimpan pointer stack ke pipeline menciptakan dangling. Owned state harus dibebaskan pada teardown.
9. Common membentuk attachments/subpasses/dependencies, memilih load/store, menurunkan begin/end rendering dan menjamin transition/barrier yang diimplementasikan. Backend tetap melakukan rendering, shader lowering dan hardware synchronization/input feedback menurut kontrak.
10. Catat exact revision/manifest, instance API version, physical support dan requested device features; trace create/submit symbol dan VkResult. Uji model logis dahulu, lalu build exact driver jika tersedia, kemudian test runtime yang relevan pada perangkat/OS/driver tertentu dengan validation/CTS. Jangan menyatakan hardware PASS dari model saja.
