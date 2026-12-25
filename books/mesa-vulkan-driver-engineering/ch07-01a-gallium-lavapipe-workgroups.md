# Bab 7.1 A — Lavapipe sebagai frontend Vulkan di Gallium

Software Vulkan driver adalah cara menjalankan kontrak Vulkan melalui implementasi perangkat lunak. Di Mesa, Lavapipe dan LLVMpipe bekerja pada lapisan berbeda. Kita akan mengikuti jalur panggilan tanpa menyamakan nama driver Vulkan dengan seluruh backend.

Referensi K57 sama dengan bab sebelumnya: official Mesa 26.2.4, commit 96cb43121031992b85767f9c1be8f3f48e22b1d2. Source dibaca melalui mirror transport; official upstream GitLab path dan blob dicatat di akhir.

## MDE07.01 — Gallium interface, screen dan context

Interface adalah batas komunikasi antar komponen. Gallium adalah infrastruktur Mesa yang menyediakan abstraksi driver grafik/compute, termasuk interface pipe. Ia bukan Vulkan API dan bukan GPU ISA.

Dokumentasi Gallium membedakan screen dan context:

- pipe_screen berisi layanan dan kemampuan relatif independen dari context, seperti resource creation, format, context creation, limits dan fence.
- pipe_context menyimpan state operasi rendering/compute, binding, draw, dispatch dan flush.
- pipe_resource mewakili resource driver yang dikelola melalui aturan lifetime dan referensi.

Screen di sini bukan jendela atau monitor. Context bukan VkDevice secara otomatis. Resource allocation per-screen memungkinkan beberapa context memakai resource screen yang sama sesuai kontrak, tetapi tidak membebaskan sinkronisasi.

Constant State Object (CSO) mengemas state seperti blend/rasterizer, dengan pola create, bind dan delete. State kecil dapat diubah langsung. Gallium juga memiliki set_constant_buffer, set_framebuffer_state, set_vertex_buffers dan operasi lain. Tidak semua implementasi mengaktifkan seluruh capability.

Contoh konseptual: screen S membuat resource R dan dua context C1,C2. C1 bind R sebagai target, C2 sebagai input. Resource yang sama tidak perlu dicopy hanya karena context berbeda. Namun akses baca/tulis yang saling bertentangan memerlukan ordering dan sinkronisasi yang tepat.

Epistemologi: pembagian ini berasal dari interface aktual dan dokumentasi Mesa, bukan definisi Vulkan. Nama fungsi dan struktur berikut dikunci pada source pin.

## MDE07.02 — Vulkan runtime dan device Lavapipe

ICD (*Installable Client Driver*) menyediakan implementasi API yang dipanggil Vulkan loader. Lavapipe adalah frontend Vulkan yang menggunakan layanan runtime Mesa dan Gallium software backend. LLVMpipe adalah driver Gallium yang menghasilkan kode CPU dengan LLVM. Nama dari vkGetPhysicalDeviceProperties dapat memuat llvmpipe, meskipun API yang digunakan Vulkan.

Jalur tingkat tinggi:

```text
Vulkan application
    -> Vulkan loader / optional layers
    -> Lavapipe ICD
    -> Vulkan runtime helpers + lvp state/commands
    -> Gallium pipe_screen / pipe_context
    -> LLVMpipe CPU backend
```

Di lvp_device.c pinned, jalur enumerasi physical device memakai software pipe loader, menginisialisasi lvp_physical_device dan menambahkan hasil pada daftar. lvp_CreateDevice mengalokasikan struktur device dan mengisi dispatch table dengan entrypoints, termasuk enqueue commands. lvp_queue_init membuat pipe context dari screen, CSO dan uploader, serta mengaktifkan submit thread runtime.

Perhatikan: diagram menyederhanakan call flow dan tidak mengatakan setiap entrypoint langsung meneruskan satu panggilan Gallium. Driver memelihara state dan dapat menggabungkan beberapa operasi internal.

Device reference adalah handle sesuai aturan Vulkan. Data pointer internal struktur lvp_device tidak boleh diperlakukan sebagai API publik; instance/device destruction dan object lifetime tetap sesuai kontrak Vulkan.

## MDE07.03 — Pipeline dan NIR

Lavapipe menggunakan compiler frontend SPIR-V ke NIR, tetapi backend kompilasinya berbeda dari RADV/ACO.

Pada lvp_pipeline.c, lvp_spirv_to_nir memanggil helper konversi stage melalui vk_pipeline_shader_stage_to_nir dengan opsi addressing dan environment Vulkan. lvp_shader_lower menjalankan berbagai pass, termasuk system values, subgroup dan lower material khusus. Stage NIR disimpan dalam pipeline_nir sesuai jalur.

lvp_shader_compile memanggil pscreen->finalize_nir, mengambil lock queue jika diperlukan dan memanggil lvp_shader_compile_stage. Compute memakai pipe_compute_state IR NIR dan create_compute_state. Graphics memilih callback create_fs_state, create_vs_state, dan lainnya berdasarkan stage.

Ini adalah jembatan penting: Lavapipe menyajikan state shader dalam format Gallium. LLVMpipe mengelola variant untuk kode CPU berdasarkan shader serta state yang relevan. Waktu pembentukan NIR, pembuatan state Gallium, pembentukan variant/JIT tidak harus semuanya terjadi pada satu panggilan create pipeline.

Source lvp_pipeline.c bahkan melakukan lower blend dengan representasi IO yang berbeda kemudian mengembalikan representasi sesuai kebutuhan llvmpipe. Ini menegaskan pilihan IR dipengaruhi target, bukan hanya nama pass.

Jangan membaca pipeline cache sebagai penyimpanan seluruh pointer LLVM JIT secara universal. Cache bisa berada di layer runtime, shader NIR, backend variant dan disk; tiap layer memiliki data dan lifecycle sendiri.

## MDE07.04 — Pipe/state mapping dan command execution

Command buffer Vulkan merekam operasi; submit memungkinkan operasi tersebut dikerjakan menurut aturan. Lavapipe tidak harus menjalankan setiap draw ketika aplikasi memanggil vkCmdDraw.

Pada lvp_execute.c pinned, rendering_state menyimpan info draw dan dispatch, dirty state dan binding. Saat menangani VK_CMD_DRAW, implementasi memanggil emit_state kemudian handle_draw. handle_draw mengisi pipe_draw_start_count_bias serta info instance, lalu memanggil pctx->draw_vbo. Saat VK_CMD_DISPATCH, implementasi emit_compute_state lalu handle_dispatch, yang mengatur grid info dan memanggil launch_grid.

Dirty flag menandakan state yang perlu ditransmisikan kembali ke backend. Jika tiga perubahan blend terjadi sebelum draw tanpa operasi observabel yang membutuhkan state perantara, implementasi dapat menerapkan state terakhir. Ini bukan izin untuk mengurutkan ulang draw yang sudah tercatat.

Di lvp_device.c, lvp_queue_submit menunggu submit wait sync, memproses sparse binds dan command buffers, flush context jika ada command buffer, lalu signal sync menggunakan fence yang berkaitan. Dengan submit thread dan backend tasks, jangan berasumsi aplikasi bisa membaca hasil segera setelah call tanpa sinkronisasi.

Contoh konseptual: record bind pipeline P, bind buffer A, dispatch D1, bind buffer B, dispatch D2. Executor harus mengaitkan D1 dengan A dan D2 dengan B. Jika menyimpan satu binding global dan menggunakannya pada seluruh dispatch, D1 akan salah dengan B.

## MDE07.05 — Compute workgroup

Workgroup adalah kelompok invocation shader compute yang berbagi local invocations dan workgroup storage menurut model Vulkan. Dispatch menetapkan jumlah workgroup, bukan langsung jumlah scalar invocation. Dengan grid G=(Gx,Gy,Gz), local size L=(Lx,Ly,Lz), local coordinate l dan group coordinate g:

```math
\mathbf{GlobalID}=(g_xL_x+l_x,\ g_yL_y+l_y,\ g_zL_z+l_z)
```

Jika dispatch base bukan nol, group coordinate harus memperhitungkan base sesuai API. Jumlah invocation logis:

```math
G_xG_yG_z L_xL_yL_z
```

Pada local size (4,2,1), grid (3,2,1), total 48. Invocation dengan group (2,1,0), local (3,0,0) mempunyai GlobalID=(11,2,0). Jika dibutuhkan 257 elemen dengan local size 64, jumlah group satu dimensi ceil(257/64)=5, sehingga 320 invocation; shader harus memeriksa index sebelum akses bagi 63 invocation berlebih.

Di LLVMpipe lp_state_cs.c, llvmpipe_launch_grid mengisi job_info dari grid_size, grid_base, block_size dan req_local_mem, mengantre task ke thread pool lalu menunggu task. cs_exec_fn memperoleh koordinat grid dari iter_idx dan menyiapkan shared memory; zero initialization dilakukan jika disyaratkan oleh flag shader. Jalur pembentukan compute LLVM memakai coroutine ketika nir->info.uses_control_barrier atau kondisi mesh yang relevan. Ini bukti mekanisme implementasi, bukan model bahwa satu invocation = satu OS thread.

Barrier dalam shader yang valid mengatur operasi antara invocation sesuai scope dan semantics. Mengelompokkan fungsi CPU atau menjalankan seluruh loop satu per satu tanpa meniru shared memory serta barrier tidak otomatis ekuivalen.

### Praktikum CPU: model dispatch dan rekaman state

Fixture ini bukan Vulkan/Lavapipe. Ia merekam perintah bind dan dispatch, mengeksekusi state saat command diproses, menghitung local/global ID, membatasi akses buffer, serta memeriksa dispatch base. Tidak ada concurrency, synchronization GPU, descriptor validation atau LLVM JIT.

<!-- python-test: mde07-command-workgroups -->
```python
from itertools import product
def invocations(grid,local,base=(0,0,0)):
    for gz,gy,gx in product(range(grid[2]),range(grid[1]),range(grid[0])):
        g=(gx+base[0],gy+base[1],gz+base[2])
        for lz,ly,lx in product(range(local[2]),range(local[1]),range(local[0])):
            l=(lx,ly,lz)
            yield g,l,tuple(g[i]*local[i]+l[i] for i in range(3))
ids=list(invocations((3,2,1),(4,2,1)))
assert len(ids)==48
assert len({r[2] for r in ids})==48
assert ((2,1,0),(3,0,0),(11,2,0)) in ids
seq=list(invocations((1,1,1),(2,1,1),(3,0,0)))
assert [r[2] for r in seq]==[(6,0,0),(7,0,0)]
assert not list(invocations((0,2,1),(4,2,1)))

def execute(cmds,buffers):
    bound=None; events=[]
    for op,arg in cmds:
        if op=="bind":
            bound=arg
        elif op=="dispatch":
            if bound not in buffers:raise ValueError("unbound")
            n,local,groups,scale=arg
            if not (0<=n<=len(buffers[bound]) and local>0 and groups>=0):
                raise ValueError("invalid dispatch model")
            touched=0
            for _,_,gid in invocations((groups,1,1),(local,1,1)):
                i=gid[0]
                if i<n:
                    buffers[bound][i]=scale*i+1
                    touched+=1
            events.append((bound,touched))
        else:raise ValueError(op)
    return events
# Extra canary element must remain untouched.
buffers={"A":[-1]*258,"B":[-1]*258}
commands=[("bind","A"),("dispatch",(257,64,5,2)),
          ("bind","B"),("dispatch",(257,64,5,3))]
assert execute(commands,buffers)==[("A",257),("B",257)]
assert buffers["A"]==[2*i+1 for i in range(257)]+[-1]
assert buffers["B"]==[3*i+1 for i in range(257)]+[-1]
assert sum(1 for _,_,g in invocations((5,1,1),(64,1,1)) if g[0]>=257)==63
try:
    execute([("dispatch",(1,1,1,1))],{})
except ValueError:
    pass
else:
    raise AssertionError("dispatch without binding")
```

Uji outcome 257×2 elemen, canary untouched dan identitas semua 48 invocations. Ini model pedagogis berbeda dari prior GEV compute capstone yang benar-benar menjalankan ICD software.

### Locator K57

Official upstream base https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/ :

- docs/gallium/screen.rst (303502ee48832be28df7c01bf2a2a8f32752d5dc), docs/gallium/context.rst (acfc6ed712cd1d218acd7d3c0863e6f8361a29dc); official HTML https://docs.mesa3d.org/gallium/screen.html dan context.html actual.
- src/gallium/include/pipe/p_screen.h (f17ea2110a42e6ae9c587814bf12aa6b065c986c), p_context.h (51bb420ea8a255fe132f8f6746ea68b28aee8df2).
- src/gallium/frontends/lavapipe/lvp_device.c (5dc1ace07e9a10a73b17fdf30718b62063cd61c8), physical device, lvp_CreateDevice, lvp_queue_init/submit.
- src/gallium/frontends/lavapipe/lvp_pipeline.c (a6a2a6aaf8e74f7f465dd5cb91cae3c2f6558c27), lvp_spirv_to_nir, lvp_shader_lower/compile/stage.
- src/gallium/frontends/lavapipe/lvp_execute.c (b6d9ce44f3d88215436956137a0ec0ff828553d3), emit_state, handle_draw, handle_dispatch, switch command.
- src/gallium/drivers/llvmpipe/lp_state_cs.c (6577ba52f896b25efbc5e0a7215602d4d6f49e1e), llvmpipe_launch_grid, cs_exec_fn, coroutine condition.


## Latihan bertahap

**L1.** Apa Gallium?

**L2.** Apa pipe_screen?

**L3.** Apa pipe_context?

**L4.** Apakah pipe_screen selalu monitor?

**L5.** Apa CSO?

**L6.** Apa pipe_resource?

**L7.** Resource per-context atau per-screen?

**L8.** Dua context berbagi resource; sinkronisasi otomatis selalu aman?

**L9.** Apa ICD?

**L10.** Lavapipe dan LLVMpipe sama lapisan?

**L11.** Loader bisa memakai validation layer?

**L12.** lvp_CreateDevice mengisi apa?

**L13.** lvp_queue_init membuat apa?

**L14.** Apakah handle Vulkan selalu pointer yang bisa didereferensi aplikasi?

**L15.** Jalur SPIR-V ke NIR helper?

**L16.** lvp_shader_lower berfungsi apa?

**L17.** pscreen->finalize_nir dipanggil oleh apa?

**L18.** Compute stage menuju create state mana?

**L19.** Fragment stage menuju create state mana?

**L20.** Apakah semua JIT selesai tepat pada vkCreatePipeline?

**L21.** vkCmdDraw langsung mengerjakan draw?

**L22.** Handle VK_CMD_DRAW pinned melakukan apa?

**L23.** Callback Gallium draw?

**L24.** Callback Gallium compute?

**L25.** Dirty flag menunjukkan apa?

**L26.** Record bind A, dispatch, bind B, dispatch. Dispatch pertama memakai?

**L27.** Dispatch kedua?

**L28.** Submit mengabaikan wait semaphores?

**L29.** Flush sama dengan hasil pasti siap bagi host?

**L30.** Apa workgroup?

**L31.** Grid (3,2,1), local (4,2,1), jumlah group?

**L32.** Jumlah invocation?

**L33.** g=(2,1,0), l=(3,0,0), L=(4,2,1), global?

**L34.** 257 elemen local64; dispatch group count?

**L35.** Invocation ekstra?

**L36.** Apa tujuan bounds check shader?

**L37.** Dispatch base (3,0,0), local x2; global x?

**L38.** Apakah satu invocation = satu OS thread?

**L39.** Shared memory selalu di-zero initialize?

**L40.** Apakah fixture mengeksekusi Vulkan?

## Evaluasi mandiri

**E1.** Gambarkan jalur Vulkan application sampai software backend.

**E2.** Apa perbedaan screen dan context saat dua command streams memakai buffer yang sama?

**E3.** Uraikan jalur vk_pipeline_shader_stage_to_nir ke fragment state.

**E4.** Mengapa dirty flag tidak boleh menggabungkan state melintasi draw?

**E5.** Bagaimana flush dan fence berhubungan di lvp_queue_submit?

**E6.** Grid (2,3,2), local (8,2,1), invocation?

**E7.** Group (1,2,1), local (7,1,0), L=(8,2,1), GlobalID?

**E8.** N=1025, local128; groups/excess?

**E9.** Mengapa coroutine diperlukan dalam contoh workgroup barrier?

**E10.** Apa yang dibuktikan model dua dispatch 257 elemen?

## Solusi latihan

**L1.** Abstraksi driver Mesa, bukan Vulkan API/ISA.

**L2.** Bagian perangkat independen context, caps/resource/services.

**L3.** State operasi rendering/compute dan fungsi eksekusi.

**L4.** Tidak.

**L5.** Constant State Object yang dibuat, di-bind dan dihancurkan.

**L6.** Representasi resource driver.

**L7.** Per-screen menurut interface.

**L8.** Tidak.

**L9.** Installable Client Driver.

**L10.** Tidak; Vulkan frontend vs Gallium CPU backend.

**L11.** Ya, sesuai konfigurasi.

**L12.** Struktur device dan dispatch table.

**L13.** Pipe context, CSO, uploader dan submit thread runtime.

**L14.** Tidak; opaque sesuai spec.

**L15.** vk_pipeline_shader_stage_to_nir.

**L16.** Pass lowering untuk target/kontrak.

**L17.** lvp_shader_compile pada source pin.

**L18.** create_compute_state.

**L19.** create_fs_state.

**L20.** Tidak wajib; state dan variant berbeda fase.

**L21.** Tidak harus; record command.

**L22.** emit_state lalu handle_draw.

**L23.** draw_vbo.

**L24.** launch_grid.

**L25.** State perlu dipancarkan ulang.

**L26.** A.

**L27.** B.

**L28.** Tidak; lvp_queue_submit menunggu sync sesuai jalur.

**L29.** Tidak otomatis tanpa completion/sync yang sesuai.

**L30.** Kelompok local invocation yang berbagi scope/state tertentu.

**L31.** 6.

**L32.** 48.

**L33.** (11,2,0).

**L34.** 5.

**L35.** 63.

**L36.** Mencegah akses di luar N.

**L37.** 6 dan 7 untuk satu group.

**L38.** Tidak.

**L39.** Tidak; sesuai syarat/flag yang berlaku.

**L40.** Tidak; model command dan ID CPU.

## Solusi evaluasi

**E1.** App→loader/layers→Lavapipe ICD→Mesa Vulkan runtime/lvp→Gallium→LLVMpipe CPU.

**E2.** Screen menangani resource/caps, context menyimpan binding dan state; resource shared tetap perlu lifetime dan sinkronisasi.

**E3.** Convert SPIR-V dengan entry point/spec/options, lvp lowering, finalize_nir, lvp_shader_compile_stage create_fs_state.

**E4.** Draw sebelumnya mengamati state sebelumnya; menggantinya mengubah output.

**E5.** Setelah command buffers context flush menghasilkan last_fence; signal sync dikaitkan fence.

**E6.** 2×3×2×8×2×1=192.

**E7.** (15,5,1).

**E8.** 9 group, 1152 invocation, 127 ekstra.

**E9.** Backend CPU perlu mempertahankan progress beberapa lane/subgroup sehingga semua mencapai kontrol barrier sesuai semantik, bukan menjalankan satu invocation tuntas sebelum lainnya.

**E10.** Binding resolusi per perintah, jumlah write, nilai expected dan canary; tidak membuktikan Vulkan driver, memory semantics, concurrency atau JIT.

