# Bab 7.1 B — LLVMpipe, memori dan bukti software Vulkan

## MDE07.06 — Software raster, LLVMpipe JIT dan SIMD

Rasterization menerjemahkan primitive menjadi coverage pada grid sampel pixel (lihat GEV03). Software rasterizer menjalankan perhitungan tersebut melalui CPU, bukan otomatis hardware rasterizer GPU. LLVMpipe menggunakan LLVM untuk pembentukan kode runtime, serta multithreading dan SIMD untuk memproses pekerjaan yang bisa dikelompokkan.

JIT (*just in time*) berarti menghasilkan kode saat program berjalan untuk digunakan dalam pekerjaan berikutnya. Ia berbeda dari interpreter yang mengeksekusi IR melalui loop instruksi virtual, dan berbeda dari AOT compilation sebelum program dijalankan. Biaya kompilasi JIT dapat muncul pada penggunaan variant baru; biaya eksekusi berikutnya bisa berbeda dari cold start.

Pada lp_state_fs.c pinned, generate_variant menghubungkan NIR dengan fragment variant key dan pemeriksaan disk cache. Pada jalur yang membentuk LLVM IR, fragment variant memperoleh function pointer melalui gallivm_jit_function. lp_state_cs.c juga memakai gallivm_jit_function untuk compute variant. gallivm_compile_module dari lp_bld_init.c menginisialisasi execution engine, menggunakan pass manager jika diperlukan, serta memiliki jalur cache. gallivm_jit_function mengambil pointer kode dari execution engine. lp_bld_misc.cpp memuat lp_build_create_jit_compiler_for_module, yang menggunakan mekanisme MCJIT/engine builder. String dalam source debug mungkin mencetak mnemonic/command LLVM generasi tertentu; jangan menganggap semua command lama valid pada LLVM 22.

Pada rasterizer lp_rast.c, lp_rast_queue_scene menempatkan scene ke queue dan thread dapat memprosesnya; bila thread count nol ada jalur non-threaded. lp_rast_shade_quads_mask_sample bekerja dengan masks dan fragment variant. Ini bukan klaim setiap pixel pipeline memakai satu jalur yang sama.

SIMD (Single Instruction Multiple Data) menjalankan operasi terhadap beberapa elemen secara bersamaan pada satu representasi instruksi. Misalnya vector 256 bit dengan elemen 32 bit memiliki 8 lane nominal. Backend bisa memilih lebar berbeda untuk operasi tertentu. Lebar SIMD CPU bukan subgroup size Vulkan yang wajib sama, dan bukan jumlah core CPU.

Contoh mask: olah 10 elemen dengan vector width 4. Ada 3 batch. Dua batch awal mempunyai 4 lane valid; batch terakhir 2 lane valid. Store pada lane dengan index ≥10 harus dicegah. Divergence antara lane pada control-flow perlu mask atau mekanisme lain. Menjadikan masked lane output nol saja tidak mencegah out-of-bounds jika memory load/store sudah dilakukan sebelum mask.

JIT state variant memungkinkan specialize format, blend, sampler dan parameter tertentu sesuai key. Namun terlalu banyak variant dapat memperbesar compile time dan cache footprint. Ukur cold/warm dan jumlah variant, bukan menyimpulkan software selalu lambat/cepat tanpa data.

## MDE07.07 — Memory dan synchronization software backend

Lavapipe menggunakan host CPU memory untuk implementasi resource, tetapi model Vulkan tetap berlaku. Host-visible artinya memory type dapat di-map untuk akses host. Host-coherent menghilangkan kebutuhan explicit flush/invalidate untuk kasus yang tercakup, bukan menghapus kebutuhan execution/memory ordering.

Pada lvp_device.c pinned, salah satu jalur GetPhysicalDeviceMemoryProperties mengumumkan memory type dengan device-local, host-visible, host-coherent, host-cached. Device-local di CPU device ini tidak berarti VRAM kartu grafis. lvp_MapMemory2KHR mengembalikan pointer internal ditambah offset; flush dan invalidate return success tanpa pekerjaan tambahan dalam implementasi tersebut. Ini fakta revisi, bukan saran membuang flush untuk driver yang memory-nya noncoherent.

Dalam lvp_queue_submit, driver menunggu wait sync, mengeksekusi command buffers dan flush ke fence. Jalur lvp_pipe_sync di lvp_pipe_sync.c mempunyai mutex, condition variable, signaled state/fence; wait dapat menunggu fence atau perubahan state. lvp_execute.c handle_pipeline_barrier memanggil finish_fence, yang flush dan menunggu backend fence. Implementasi konservatif yang lebih kuat dari barrier tertentu dapat benar walau tidak optimal; jangan mengasumsikan hardware driver akan selalu melakukan finish global.

Race: host menulis buffer sementara job CPU mungkin membaca buffer yang sama tanpa sinkronisasi aplikasi. Fakta kedua pihak memakai RAM yang dapat diakses CPU tidak membuat race valid. Vulkan lifecycle dan synchronization tetap berlaku, termasuk external synchronization untuk handle yang membutuhkannya.

Perbedaan istilah:

- Fence adalah sinkronisasi completion yang dapat digunakan host sesuai API.
- Semaphore menghubungkan submission/wait-signal sesuai aturan.
- Pipeline barrier menyatakan dependency di dalam command stream dan scope tertentu.
- Flush memory noncoherent adalah operasi visibilitas host-device, bukan pengganti completion wait.

Jangan sengaja menjalankan akses data race agar "melihat apakah error"; hasil race yang kebetulan nol atau benar bukan bukti valid.

## MDE07.08 — Discovery, properties dan identitas software

Loader menemukan driver melalui mekanisme manifest/platform. Pada target Lavapipe pinned, src/gallium/targets/lavapipe/meson.build membentuk shared library vulkan_lvp yang menghubungkan liblavapipe_st, Gallium dan driver_llvmpipe, serta menghasilkan manifest ICD. Build development environment menyetel VK_DRIVER_FILES ke manifest yang dihasilkan. Ini menjelaskan jalur source build, bukan klaim bahwa kita sudah membangunnya.

Contoh Linux debugging yang ilustratif:

```bash
VK_DRIVER_FILES=/path/to/lvp_icd.json vulkaninfo --summary
```

Path harus diganti dengan manifest aktual yang valid. Tidak mengubah instalasi global. Variable ini mengatur pemilihan driver melalui loader yang mendukungnya; periksa output perangkat aktual. LIBGL_ALWAYS_SOFTWARE adalah pengaturan libGL/OpenGL, bukan otomatis pemilih ICD Vulkan.

Di lvp_device.c source pin:

- deviceType ditetapkan VK_PHYSICAL_DEVICE_TYPE_CPU.
- driverID ditetapkan VK_DRIVER_ID_MESA_LLVMPIPE.
- driverName diisi llvmpipe; driverInfo menyertakan Mesa version dan LLVM version bila tersedia.
- LVP_API_VERSION memakai Vulkan 1.4 plus VK_HEADER_VERSION pada LLVM major ≥10 dalam source tersebut, dan cabang lebih lama pada kondisi lain.
- deviceName dapat berasal dari screen atau override debug. Jangan jadikan string deviceName satu-satunya bukti.

API version yang dilaporkan bukan bukti semua optional feature aktif. Periksa VkPhysicalDeviceFeatures2, properties, limits, extensions, queue family dan format capability. ConformanceVersion juga bukan hal yang sama dengan apiVersion. CPU device tidak menyatakan keberadaan kartu GPU fisik tertentu.

## MDE07.09 — Validasi software dan batas bukti

Sebelumnya, GEV capstone menjalankan compute shader pada packaged Lavapipe di CI. Ini evidence riil yang berbeda dari fixture Python pedagogis di bab ini.

Atribusi exact:

- GEV main revision 00f5b6a03f91f1af52e086867ebcad13fd8ff09d.
- CI + Pages SUCCESS: https://github.com/zesakain/Math-Machine/actions/runs/51736967331 ; job 159938760468, artifact bukti https://github.com/zesakain/Math-Machine/actions/runs/51736967331/artifacts/17830110617 .
- Package Mesa 26.2.4-1ubuntu1~26.04.1; device llvmpipe (LLVM 22.1.2, 256 bits), Vulkan apiVersion 1.4.354, driverVersion 109060100, queue family 0.
- lvp_icd.json SHA-256 8468db31369dbd0140b68783f1a7943e6158cadcf5314e949e6be31f42068e13.
- Build host C++ dengan g++ dan clang++ O2 + UBSan, shader compiled/validated, compute dispatch menghasilkan 257/257 sesuai oracle, validation error count=0. Manifest software eksplisit dan host menolak device bukan CPU.

Evidence ini mendukung bahwa workload compute tertentu berjalan benar pada packaged software ICD tersebut, melalui loader dan host code yang diuji. Ia bukan bukti build Mesa source pada pin upstream, bukan bukti compiler pass internal teruji seluruhnya, bukan CTS full, bukan proof tidak ada bug, bukan hardware GPU run, bukan performa real-time. Package distro mungkin menyertakan patch/build flags berbeda walau version number sesuai upstream.

Vertex+fragment shader yang dikompilasi/validasi di GEV tidak menjadi bukti graphics draw/presentation aktual. Untuk menguji rasterisasi, kita membutuhkan pipeline graphics nyata, framebuffer/render target, vertex/fragment, readback serta oracle pixel. Untuk WSI, kita membutuhkan swapchain/surface dan present yang valid. Untuk hardware, pilih driver/device target secara nyata dan rekam identity.

### Praktikum: masked SIMD dan dependency model

Kode Python berikut adalah model scalar batched, bukan SIMD instruksi, LLVM IR/JIT, atau Vulkan synchronization. Ia menunjukkan dua masalah: masked lane tidak boleh mengakses elemen yang tidak valid; dan dependency wait harus terjadi sebelum consumer membaca data. Count write dipakai untuk mendeteksi pekerjaan yang hilang atau ganda.

<!-- python-test: mde07-masked-lanes-sync-model -->
```python
def batched(values,width):
    out=[None]*len(values)
    writes=[0]*len(values)
    for base in range(0,len(values),width):
        for lane in range(width):
            idx=base+lane
            if idx>=len(values):continue
            out[idx]=values[idx]*2+5
            writes[idx]+=1
    return out,writes
for n in range(0,65):
    data=list(range(n))
    for width in (1,2,4,8,16):
        out,w=batched(data,width)
        assert out==[2*x+5 for x in data]
        assert w==[1]*n

# A toy state machine with one job. State rules require completion
# before a consumer can read. Not a Vulkan sync implementation.
class Job:
    def __init__(self):
        self.phase="recorded"
        self.value=None
    def submit(self):
        if self.phase!="recorded":raise ValueError("bad submit")
        self.phase="pending"
    def complete(self):
        if self.phase!="pending":raise ValueError("bad complete")
        self.value=42
        self.phase="completed"
    def wait(self):
        if self.phase!="completed":return False
        self.phase="observed"
        return True
    def read(self):
        if self.phase!="observed":raise ValueError("no completion observed")
        return self.value
j=Job()
j.submit()
assert not j.wait()
try:
    j.read()
except ValueError:
    pass
else:
    raise AssertionError("premature read accepted")
j.complete()
assert j.wait() and j.read()==42
```

Fixture memeriksa 325 kombinasi panjang vector/width dengan hasil scalar oracle, lalu model job synchronization sederhana. Tidak mengukur kinerja LLVMpipe dan tidak menyimulasikan visibility tiap scope Vulkan. Model mensyaratkan wait explicit sebagai satu-satunya jalur observed untuk pelajaran; Vulkan memiliki mekanisme sinkronisasi lebih kaya.

### Locator K57 dan K61

Official upstream base https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/ :

- docs/drivers/llvmpipe.rst (a6dced4c6bd564907a5ade44c264ba3ce01ab9a9), official HTML https://docs.mesa3d.org/drivers/llvmpipe.html (Introduction/Requirements; jangan gunakan seluruh instruksi historis sebagai minimum version modern).
- src/gallium/drivers/llvmpipe/lp_state_fs.c (8d08c144f3a532fa1548307b63a345f90abdc3ff), generate_variant / gallivm_jit_function.
- src/gallium/drivers/llvmpipe/lp_state_cs.c (6577ba52f896b25efbc5e0a7215602d4d6f49e1e), compute variant.
- src/gallium/drivers/llvmpipe/lp_rast.c (64de2cebdc95e0cde47c2639d163674b531945d7), lp_rast_queue_scene, lp_rast_shade_quads_mask_sample.
- src/gallium/auxiliary/gallivm/lp_bld_init.c (f5b6110f91206c50c0ee6c20149380d404ab129b), gallivm_compile_module/jit_function.
- src/gallium/auxiliary/gallivm/lp_bld_misc.cpp (be8bb6e7223b45e852069cd3a0f63962dd750d92), lp_build_create_jit_compiler_for_module.
- src/gallium/frontends/lavapipe/lvp_pipe_sync.c (02348f4768c91f8f52bcc732d6d925370528f675), wait, fence and signal.
- src/gallium/frontends/lavapipe/lvp_device.c (5dc1ace07e9a10a73b17fdf30718b62063cd61c8), memory properties, map/flush/invalidate, queue submit, device identity.
- src/gallium/frontends/lavapipe/lvp_execute.c (b6d9ce44f3d88215436956137a0ec0ff828553d3), handle_pipeline_barrier/finish_fence.
- src/gallium/targets/lavapipe/meson.build (41de1e5a0f1166d12632fd6cafd4a8e96538101d), target, ICD manifest, development environment.

K61 LLVM backend discussion here rests on actual Gallivm source calling LLVM execution engine, not an assertion that all LLVM JIT mechanisms match a specific tutorial. Prior GEV source and artifact above are distinct from upstream code inspection.


## Latihan bertahap

**L1.** Apa software rasterizer?

**L2.** Apa JIT?

**L3.** JIT sama dengan interpreter?

**L4.** Apa SIMD?

**L5.** 256-bit vector dengan item32-bit, lane?

**L6.** Lebar SIMD selalu sama subgroup Vulkan?

**L7.** N10 width4, berapa batch?

**L8.** Batch terakhir lane valid?

**L9.** Apakah masked store aman jika load sudah OOB sebelum mask?

**L10.** Apa variant key LLVMpipe?

**L11.** Cold/warm JIT berbeda karena apa?

**L12.** Apakah fixture benar-benar SIMD?

**L13.** Host-visible berarti apa?

**L14.** Host-coherent menghapus kebutuhan completion wait?

**L15.** Device-local pada Lavapipe berarti VRAM GPU?

**L16.** Flush mapped range no-op source LVP berarti boleh hilangkan global?

**L17.** Fence berhubungan dengan apa?

**L18.** Semaphore?

**L19.** Pipeline barrier?

**L20.** Apakah flush memori sama dengan fence wait?

**L21.** CPU shared memory otomatis race-free?

**L22.** Apa manifest ICD?

**L23.** Apa nama shared target Lavapipe?

**L24.** Apa VK_DRIVER_FILES?

**L25.** LIBGL_ALWAYS_SOFTWARE otomatis memilih ICD Vulkan?

**L26.** deviceType Lavapipe pinned?

**L27.** driverID?

**L28.** deviceName string selalu bukti tunggal?

**L29.** apiVersion berarti semua optional feature aktif?

**L30.** Apa perlu query selain apiVersion?

**L31.** GEV packaged Mesa version?

**L32.** LLVM device string?

**L33.** API version evidence?

**L34.** GEV compute hasil?

**L35.** Validation error count?

**L36.** GEV membangun Mesa dari source pin?

**L37.** GEV membuktikan GPU fisik?

**L38.** GEV menjamin seluruh Vulkan 1.4?

**L39.** Model Job boleh read setelah submit sebelum wait?

**L40.** Model batch n=7,width4: valid terakhir?

## Evaluasi mandiri

**E1.** Jelaskan perbedaan ACO dan Gallivm JIT.

**E2.** N17,width8. Berapa batch dan mask valid terakhir?

**E3.** Mengapa menghitung payload zero pada lane inactive tidak cukup?

**E4.** Apa kontrak memory yang tetap berlaku walau Lavapipe pakai CPU RAM?

**E5.** Jelaskan bagaimana lvp_pipe_sync merepresentasikan completion.

**E6.** Bagaimana memilih software ICD secara lokal dan memverifikasi?

**E7.** Mengapa apiVersion 1.4.354 bukan conformance test lengkap?

**E8.** Apa tepatnya bukti GEV dan batasnya?

**E9.** Rancang uji graphics software melampaui shader compile.

**E10.** Bagaimana memperkuat uji model synchronization menjadi Vulkan evidence?

## Solusi latihan

**L1.** Rasterization dengan CPU implementation.

**L2.** Runtime code generation.

**L3.** Tidak.

**L4.** Single Instruction Multiple Data.

**L5.** 8 nominal.

**L6.** Tidak.

**L7.** 3.

**L8.** 2.

**L9.** Tidak.

**L10.** Identitas shader/state yang relevan untuk variant.

**L11.** Pembentukan/lookup code dan cache.

**L12.** Tidak, scalar batched.

**L13.** Memory type dapat dipetakan ke host.

**L14.** Tidak.

**L15.** Tidak.

**L16.** Tidak.

**L17.** Completion sesuai API.

**L18.** Dependency wait/signal antar operasi/submission.

**L19.** Dependency dan scope yang ditentukan.

**L20.** Tidak.

**L21.** Tidak.

**L22.** Metadata discovery/library driver bagi loader.

**L23.** vulkan_lvp.

**L24.** Pemilihan manifest driver pada loader yang mendukung.

**L25.** Tidak.

**L26.** VK_PHYSICAL_DEVICE_TYPE_CPU.

**L27.** VK_DRIVER_ID_MESA_LLVMPIPE.

**L28.** Tidak.

**L29.** Tidak.

**L30.** Features, limits, extension, queue dan format properties.

**L31.** 26.2.4-1ubuntu1~26.04.1.

**L32.** llvmpipe (LLVM 22.1.2, 256 bits).

**L33.** 1.4.354.

**L34.** 257/257 sesuai oracle.

**L35.** 0 untuk workload itu.

**L36.** Tidak.

**L37.** Tidak.

**L38.** Tidak.

**L39.** Tidak.

**L40.** 3.

## Solusi evaluasi

**E1.** ACO memilih instruksi GPU AMD; Gallivm LLVMpipe membentuk LLVM IR dan kode CPU. Keduanya bukan backend tunggal.

**E2.** 3 batch; terakhir satu lane valid, tujuh masked.

**E3.** Predikasi harus mencegah load/store invalid sebelum terjadi, bukan hanya ubah hasil.

**E4.** Execution/memory ordering, object lifetime, host access/extern sync, coherent vs noncoherent rules.

**E5.** Signaled/fence dengan mutex dan condition variable; wait path menunggu keadaan atau backend fence.

**E6.** Gunakan manifest aktual dengan VK_DRIVER_FILES pada loader yang mendukung, catat manifest hash, query deviceType, driverID, properties, library/versions.

**E7.** Version properti menunjukkan level API yang diiklankan; optional capabilities dan seluruh test suite memerlukan verifikasi terpisah.

**E8.** Compute 257 hasil benar pada packaged Mesa26.2.4/LLVM22.1.2 CPU, GCC/Clang O2 UBSan, validation0; bukan source build, WSI, graphics draw, CTS atau hardware.

**E9.** Buat target offscreen, pipeline draw minimal, command+sync, readback pixel dengan expected tertentu, identitas device dan validation.

**E10.** Gunakan workload API valid, buffer dan dependencies sesuai specification, completion wait, readback oracle, validation layer dan exact logs, bukan hanya kode state machine.

