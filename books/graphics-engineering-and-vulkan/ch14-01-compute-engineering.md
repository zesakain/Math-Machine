# Bab 14.1 A — Compute, pengukuran GPU dan diagnosis engineering

Compute shader memungkinkan program paralel tanpa harus menghasilkan triangle atau fragment. Vulkan tetap memakai kontrak resource, execution dan memory synchronization. Jangan menganggap GPU sebagai CPU yang sekadar memiliki lebih banyak thread.

## GEV14.01 — Compute pipeline dan workgroup sizes

*Compute* berasal dari Latin computare, menghitung. Compute pipeline terdiri dari compute stage dan pipeline layout yang mendefinisikan interface resource.

Workgroup adalah kelompok invocation yang dapat menggunakan shared workgroup storage dan synchronization yang sesuai. Jumlah local invocations ditentukan shader atau specialization, sementara dispatch menentukan jumlah grup. Ukuran lokal perlu memenuhi maxComputeWorkGroupSize pada tiap dimensi dan maxComputeWorkGroupInvocations. Banyaknya grup memenuhi maxComputeWorkGroupCount.

Contoh satu dimensi: N=130, workgroup lokal 64, jumlah grup adalah ceiling 130/64 = 3. Total 192 invocation; 62 harus melewati kerja di luar domain. Untuk N=0, kebijakan sederhana tidak dispatch. Untuk bilangan mesin besar, hindari rumus N+group-1 jika bisa overflow; gunakan quotient dan remainder.

```math
G=\left\lfloor\frac{N}{L}\right\rfloor+
\begin{cases}1,&N\bmod L\ne 0,\\0,&N\bmod L=0.\end{cases}
```

<!-- python-test: gev14-dispatch-count -->
```python
def groups(n,l):
    assert n>=0 and l>0
    return n//l + int(n%l!=0)
assert groups(130,64)==3
assert groups(128,64)==2
assert groups(0,64)==0
for n in range(513):
    g=groups(n,64)
    assert g*64>=n and (g==0 or (g-1)*64<n)
```

Ukuran workgroup faktor performance yang tergantung target. Occupancy, register pressure, shared memory dan divergensi berpengaruh; tidak ada ukuran universal terbaik. Query limit, verifikasi hasil, ukur variasi.

## GEV14.02 — Storage buffer, SSBO dan layout

SSBO adalah shader storage buffer object dalam bahasa GLSL. Vulkan menggunakan storage buffer descriptor untuk akses data shader; data dan descriptor berbeda. Buffer perlu usage flag STORAGE_BUFFER dan allocation/binding yang sah. Descriptor offset/range serta alignment harus memenuhi limits.

Contoh shader GLSL berikut menambah 3 ke setiap uint 32-bit. Kontrak data: descriptor set 0 binding 0 menunjuk N uint yang hidup dan writable, push constant n sesuai jumlah elemen. Aritmetika unsigned modular adalah perilaku yang disengaja.

<!-- glsl-comp-test: gev14-bounded-buffer-add -->
```glsl
#version 450
layout(local_size_x=64) in;
layout(set=0,binding=0,std430) buffer Data {
    uint values[];
} data_block;
layout(push_constant) uniform Count {
    uint n;
} params;
void main() {
    uint i=gl_GlobalInvocationID.x;
    if (i >= params.n) return;
    data_block.values[i] += 3u;
}
```

Shader ini dapat dikompilasi tanpa host Vulkan, tetapi hasil device belum diuji. Descriptor bound range harus mencakup setiap elemen yang sah. n tidak boleh lebih besar dari kapasitas yang sebenarnya.

Layout menentukan offset dan stride byte. Vulkan mendefinisikan alignment constraints, dipengaruhi resource interface dan feature aktif. std430 lazim untuk storage buffer. Array uint 32-bit memiliki stride 4 byte pada contoh. Array vec3 float pada std430 memakai alignment 16 byte dan stride 16, meskipun tiga float memuat 12 byte konten. Jangan menyimpulkan semua vec3 selalu diikuti padding 4 di semua jenis struct/fitur.

Host harus menyesuaikan layout eksplisit, bukan hanya mengandalkan sizeof dari C++. Refleksi SPIR-V dapat menunjukkan Offset, ArrayStride, MatrixStride dan dekorasi lain yang diperlukan.

<!-- python-test: gev14-storage-layout-model -->
```python
def round_up(v,a):
    assert a>0
    return ((v+a-1)//a)*a
assert round_up(12,16)==16
assert [i*16 for i in range(3)]==[0,16,32]
assert [i*4 for i in range(3)]==[0,4,8]
```

Model layout untuk dua array sederhana, bukan implementasi seluruh aturan GLSL/Vulkan.

## GEV14.03 — Dispatch bounds dan barriers

Batas domain adalah kontrak: invocation global id harus berada di range data yang valid. Dalam dispatch 130 data dengan 3×64 invocation, shader tadi memeriksa i>=n dan return. Tidak ada akses untuk 62 invocation tambahan.

Workgroup barrier hanya menyinkronkan invocation dalam grup menurut scope dan memory semantics yang sesuai. Bila shader memakai barrier, seluruh invocation yang disyaratkan harus mencapai barrier secara seragam sesuai aturan; early return sebelum barrier dalam sebagian invocation dapat menjadi salah. Untuk algoritme dengan shared memory, invocation di luar N dapat tetap berpartisipasi dengan kontribusi netral lalu hanya menyimpan hasil untuk index yang sah.

Tidak ada global barrier lintas workgroup arbitrer di tengah satu dispatch yang dapat menggantikan dependency Vulkan. Untuk dua pass compute, buat dua dispatch dan sisipkan dependency yang sesuai.

Contoh source COMPUTE_SHADER / SHADER_STORAGE_WRITE dan destination COMPUTE_SHADER / SHADER_STORAGE_READ untuk pass kedua membaca buffer hasil pass pertama. Jika pass kedua menulis pula, destination scope juga mencakup write yang relevan. Jika output menjadi vertex buffer, destination stage/access harus menyatakan jenis penggunaan vertex input yang sebenarnya.

<!-- python-test: gev14-compute-oracle -->
```python
def dispatch_model(data,g,l):
    n=len(data)
    out=list(data)
    for i in range(g*l):
        if i<n:
            out[i]=(out[i]+3)%(2**32)
    return out
assert dispatch_model([1,5,2**32-1],1,64)==[4,8,2]
data=list(range(130))
assert dispatch_model(data,3,64)==[v+3 for v in data]
assert dispatch_model([],0,64)==[]
```

Oracle menjalankan model sequential. Ia tidak memeriksa memory visibility atau concurrency GPU.

## GEV14.04 — Transfer dan readback

GPU memory mungkin device-local dan tidak host-visible. Untuk upload ke device-local buffer kita dapat menulis staging buffer host-visible, flush mapped noncoherent range bila perlu, copy ke device resource, kemudian dependency transfer write ke shader/vertex read. Jika memory host-coherent, cache management flush/invalidate eksplisit tidak diperlukan untuk coherency, tetapi synchronization tetap wajib.

Readback sebaliknya:

1. Dispatch menghasilkan storage write.
2. Dependency source compute shader/storage write ke transfer read.
3. Copy buffer ke readback buffer dengan usage TRANSFER_DST dan host-visible memory.
4. Pastikan transfer write tersedia untuk host read melalui memory dependency yang tepat dan tunggu completion pada host.
5. Jika memory noncoherent, invalidate range yang benar sebelum membaca.
6. Bandingkan hasil dengan oracle CPU, kemudian reuse resource hanya setelah lifecycle selesai.

Range flush/invalidate harus mengikuti aturan nonCoherentAtomSize serta boundaries allocation. Contoh atom 64: wilayah [70,100) dalam allocation yang cukup panjang diperluas menjadi [64,128) untuk model cache management. Pastikan range mapping dan bytes yang berbagi atom aman terhadap akses lain. VK_WHOLE_SIZE dan akhir allocation mempunyai aturan khusus.

Readback dapat mengganggu benchmark asynchronous; jangan memasukkan wait/transfer ke "kernel only" tanpa menyatakannya. Unified memory atau integrated GPU pun tidak membebaskan aplikasi dari kontrak synchronization.

## GEV14.05 — GPU versus CPU timing dan timestamp query

Timestamp adalah nilai counter perangkat yang menandai kejadian eksekusi. Vulkan timestamp query disimpan pada query pool, bukan angka langsung saat command direkam. Query family timestampValidBits harus bukan nol, timestampPeriod menyatakan nanosecond per tick. Gunakan stage yang sesuai dan baca result ketika tersedia; query harus direset sesuai lifecycle sebelum reuse.

Misal ticks awal 1000 dan akhir 1600, periode 2,5 ns. Selisih 600 tick memberi 1500 ns = 1,5 µs. Jika valid bits 8, awal 250 dan akhir 6, model satu wrap menghasilkan delta 12:

```math
d=(6-250)\bmod 2^8=12.
```

Asumsi penting: interval lebih pendek daripada satu periode wrap, timestamp berasal dari domain yang cocok, dan stage/location measurement sesuai kontrak. Jangan menganggap timestamp dari dua queue atau clock CPU langsung sebanding tanpa mekanisme dan data korelasi.

<!-- python-test: gev14-timestamp-model -->
```python
from fractions import Fraction
def delta(start,end,bits):
    assert bits>0
    return (end-start)%(1<<bits)
assert delta(250,6,8)==12
assert delta(1000,1600,32)*Fraction(5,2)==1500
assert delta(0,0,8)==0
```

CPU wall clock dapat mengukur record/submit/wait tetapi bukan identik dengan GPU execution. GPU timestamp dapat mengukur interval stage yang dipilih, bukan keseluruhan display latency. Availability flag atau hasil vkGetQueryPoolResults diperlukan agar angka yang belum tersedia tidak dianggap durasi nol. Timestamp query tidak memakai begin/end query seperti tipe query lain.

## GEV14.06 — Validation layer dan debug labels

*Validation* adalah pemeriksaan terhadap aturan. Jika tersedia, VK_LAYER_KHRONOS_validation dapat diaktifkan dalam instance. Extension VK_EXT_debug_utils memberi debug messenger, labels dan object names. Gunakan objek bernama, misalnya Compute.Sum.StorageA dan Frame3.CopyReadback, sehingga diagnostic dapat dihubungkan dengan lifecycle tertentu.

Khronos Vulkan Spec menyatakan Valid Usage dan identitas VUID. Saat menerima laporan, simpan VUID, object handles/names, command order dan detail kondisi. Cari VUID pada versi spec yang tepat. Jangan mematikan warning agar aplikasi tampak bersih.

Synchronization validation dapat membantu menemukan hazard; GPU-assisted validation dapat menemukan subset akses shader dan descriptor yang tidak terlihat dari host saja. Masing-masing membutuhkan konfigurasi dan dukungan yang sesuai. Layer overhead dan instrumentation dapat memengaruhi performa, jadi pisahkan correctness run dari benchmark run.

Tidak ada VkInstance layer execution di sini. Source validation dan fixture compile bukan pengganti runtime validation.

## GEV14.07 — Shader reflection dan SPIR-V validation

*Reflection* berarti memperoleh informasi struktur dari suatu artefak. Pada SPIR-V, informasi seperti entry point, execution mode, descriptor set/binding, storage class, location, offsets dan stride membantu menyesuaikan host interface.

Alur tool ilustratif:

```text
glslangValidator -V --target-env vulkan1.3 -S comp add.comp -o add.spv
spirv-val --target-env vulkan1.3 add.spv
spirv-dis add.spv -o add.spvasm
```

Versi tool dan target environment harus cocok dengan Vulkan/SPIR-V feature target. Perintah manual ini tidak diklaim dijalankan di luar fixture CI yang sebenarnya. Validation SPIR-V dapat memeriksa struktur/instruksi dan aturan environment yang diterapkan validator. Ia tidak membuktikan host descriptor binding benar atau shader menghasilkan output yang benar.

Reflection membantu membangun/check interface, bukan menebak intent. Dekorasi DescriptorSet 0 Binding 0 harus dipetakan ke descriptor set layout binding 0; shader storage class dan type menentukan descriptor interface yang diperlukan. Push constant range juga harus mencakup member yang digunakan pada stage terkait. Untuk specialization constants, periksa nilai yang dipilih saat pipeline dibuat.

Gunakan build deterministik: simpan source shader, tool version, flags, SPIR-V hash dan reflection output. Jika hot reload mengubah interface, buat pipeline/layout yang cocok dan retire resource lama secara aman.

## GEV14.08 — Device loss, recovery dan capability query

VK_ERROR_DEVICE_LOST menunjukkan logical device telah menjadi lost. Pending/future work dapat gagal dan data resource mungkin tidak dapat dipercaya. Jangan hanya mengulang vkQueueSubmit pada device yang sama dan menganggapnya pulih.

Tindakan engineering:

1. Hentikan submission baru dan tandai state device lost.
2. Simpan diagnosis yang tersedia; device fault extension hanya bila didukung.
3. Kelola cleanup handle sesuai aturan lost-device dan hentikan thread yang mengaksesnya.
4. Bila memungkinkan, buat logical device baru setelah query physical device dan capability diperlukan.
5. Recreate resource dari source CPU atau aset persisten yang dapat dipercaya.
6. Jika physical device juga tidak tersedia, fallback atau laporkan kegagalan secara jujur.

Recovery bukan jaminan. Pisahkan device error, host/device out-of-memory, surface loss, dan swapchain out-of-date. Masing-masing mempunyai kebijakan yang berbeda.

Capability query adalah bagian desain, bukan hanya logging. Query physical device features, properties/limits, extension availability, queue families, format properties, memory types dan surface capabilities bila diperlukan. API version saja tidak memastikan semua optional features aktif. Saat create logical device, enable hanya feature yang didukung dan dibutuhkan. Jika shader menggunakan fitur yang tidak didukung, pilih shader fallback atau tolak workload dengan pesan tepat.

<!-- python-test: gev14-capability-policy -->
```python
def select_compute(features,limits,local):
    if not features.get("compute_queue"):
        return "unsupported"
    if local>limits["size_x"] or local>limits["invocations"]:
        return "smaller-workgroup"
    return "candidate"
assert select_compute({"compute_queue":True},
                      {"size_x":128,"invocations":64},128)=="smaller-workgroup"
assert select_compute({"compute_queue":False},
                      {"size_x":64,"invocations":64},32)=="unsupported"
assert select_compute({"compute_queue":True},
                      {"size_x":64,"invocations":64},64)=="candidate"
```

Policy model tidak memanggil Vulkan dan tidak menentukan optimal occupancy.

## GEV14.09 — Reproducible captures, benchmark dan diagnostics

*Capture* adalah rekaman pekerjaan graphics/compute yang dapat diinspeksi. Capture tool dapat membantu melihat command, state, resource dan hasil intermediate, tetapi replay mungkin dibatasi driver, extension dan alat. Capture juga berpotensi memuat aset atau data privat aplikasi; simpan scope minimal dan bagikan hanya bila berwenang.

Prosedur reproduksi:

- Catat commit aplikasi, shader hash, asset set, build flags dan driver/device/OS.
- Catat Vulkan API version dan enabled features/extensions, resolution, workload dan seed.
- Pisahkan run validation, capture dan benchmark.
- Rekam command order yang relevan, timing scope, expected outcome, shader/CPU oracle dan actual outcome.
- Untuk bug, kurangi reproducer sambil mempertahankan gejala. Simpan VUID atau hasil mismatch yang konkret.
- Untuk performance, rekam sampel mentah, warmup, repetitions, percentile definition dan kondisi daya/clock jika tersedia. Jangan memilih subset terbaik secara diam-diam.

Contoh angka sintetis: CPU submit call 12 µs, interval timestamp GPU 80 µs, wait readback end-to-end 140 µs. Ketiga angka menjawab pertanyaan berbeda dan tidak bisa dijumlahkan tanpa mengetahui overlap. Workload shader N=130, data uint, expected output CPU adalah x+3 modulo 2^32. Bandingkan semua nilai, bukan hanya satu checksum yang rawan collision.

Jika capture menunjukkan resource state tidak cocok, kembali ke kontrak buffer usage/layout, descriptor interface, stage/access masks dan ownership. Jika shader output salah meskipun validation bersih, periksa domain, arithmetic, dispatch, layout dan oracle. Performance diagnosis dilakukan setelah correctness.

**Landasan pengetahuan.** GPU debugging memerlukan kombinasi spesifikasi, reproducible execution, instrumentation dan oracle. Model Python dan SPIR-V compilation dalam naskah ini hanyalah titik awal. Tidak ada pengukuran GPU atau driver, capture, readback, device loss injection, atau validation layer run yang diklaim selesai.


## Latihan (45 soal)

1. Compute pipeline memiliki stage apa?
2. N130 L64 berapa grup?
3. Total invocation?
4. Berapa invocation luar domain?
5. N0 kebijakan model?
6. SSBO berarti apa?
7. Storage descriptor menunjuk apa?
8. std430 uint array stride?
9. std430 vec3 float array stride?
10. Apakah semua vec3 dalam struct memiliki padding identik?
11. Kenapa guard i<n?
12. Apakah barrier grup menjangkau semua grup?
13. Return sebelum barrier divergent aman?
14. Compute write → compute read: access?
15. Apa stage tersebut?
16. Apa staging buffer?
17. Host-visible noncoherent sebelum GPU membaca data host?
18. Setelah GPU write ke readback noncoherent?
19. Atom64 range [70,100) model?
20. Coherent memory menghapus wait?
21. timestampValidBits=0 artinya?
22. Period 2 ns, delta 200 tick?
23. 8 bit start 254 end2 delta?
24. Query result belum tersedia berarti zero time?
25. Apakah GPU timestamp merupakan waktu layar tampil?
26. Apa VUID?
27. Apa manfaat object names?
28. Validation layer bebas semua bug?
29. Apa synchronization validation?
30. Benchmark layer enabled selalu setara release?
31. Apa reflection?
32. Apa spirv-val?
33. Apa spirv-dis?
34. SPIR-V sah menjamin descriptor host cocok?
35. Apa dekorasi binding?
36. Device lost: dapat reset logical device sama?
37. Apakah physical device selalu masih hidup?
38. Recovery perlu source resource dari mana?
39. Version terbaru menjamin feature optional?
40. Workgroup limit 64, request128?
41. Apa capture?
42. Kenapa capture bisa sensitif?
43. Mengapa catat shader hash?
44. Kernel 80 µs, wait end-to-end 140 µs boleh otomatis dijumlah?
45. Validation bersih tetapi hasil salah. Langkah?

## Evaluasi (10 soal)

1. N1000 L128, grup, total dan ekstra?
2. Shader n=130 tetapi range storage hanya 128 uint. Guard cukup?
3. Shared reduction dengan N70 L64, invocation ekstra return sebelum barrier. Perbaiki.
4. Pass compute menghasilkan data vertex, scope contoh?
5. Readback noncoherent tanpa invalidate. Mengapa salah?
6. 12-bit timestamp start 4090 end 14, period 4 ns. Delta?
7. VUID melapor lifetime; reproduksi?
8. Shader reflection mengubah vec3 array stride12 ke16. Apa risiko host?
9. Device lost dan queue submit menampilkan error terus. Strategi?
10. Bukti CPU oracle dan compilation shader lulus. Boleh mengiklankan GPU kernel performance?

## Kunci latihan

1. Compute shader stage dan pipeline layout.
2. 3.
3. 192.
4. 62.
5. Tidak dispatch.
6. Shader storage buffer object.
7. Buffer dan range sesuai kontrak.
8. 4 byte untuk uint32 contoh.
9. 16 byte.
10. Tidak.
11. Mencegah akses invocation ekstra.
12. Tidak.
13. Tidak otomatis; penuhi uniform participation.
14. SHADER_STORAGE_WRITE → SHADER_STORAGE_READ.
15. COMPUTE_SHADER pada keduanya.
16. Buffer perantara transfer.
17. Flush range sesuai aturan dan synchronization.
18. Dependency host read, wait, invalidate.
19. [64,128).
20. Tidak.
21. Queue family tidak mendukung timestamp.
22. 400 ns.
23. 4 tick, jika kurang dari satu wrap.
24. Tidak.
25. Tidak.
26. Identitas aturan Valid Usage.
27. Mengaitkan pesan diagnostic ke resource/lifecycle.
28. Tidak.
29. Pemeriksaan hazard yang didukung layer.
30. Tidak.
31. Inspeksi struktur/interface artefak shader.
32. Validator SPIR-V dengan target environment.
33. Mendisassembly SPIR-V.
34. Tidak.
35. Identifikasi binding resource dalam set.
36. Tidak.
37. Tidak.
38. Aset/state CPU atau persisten yang tepercaya.
39. Tidak.
40. Pilih ukuran yang memenuhi limit atau tolak.
41. Rekaman kerja untuk analisis.
42. Dapat memuat aset dan state/resource privat.
43. Menghubungkan bukti ke artefak tepat.
44. Tidak, scope dan overlap dapat berbeda.
45. Periksa oracle, data, layout, dispatch, arithmetic dan synchronization.

## Kunci evaluasi

1. 8 grup, 1024 invocation, ekstra24.
2. Tidak. Kontrak host harus menyediakan minimal130 elemen valid atau n dibatasi.
3. Semua invocation yang diwajibkan mencapai barrier, kontribusi neutral untuk i>=N, store hasil sesuai guard.
4. COMPUTE_SHADER/SHADER_STORAGE_WRITE ke vertex attribute input/vertex attribute read sesuai stage/access penggunaan nyata.
5. Host belum dijamin melihat data terbaru walau completion ada; penuhi dependency dan cache management.
6. 20 tick, 80 ns, dengan asumsi satu wrap maksimum.
7. Simpan command order, names/handles, spec version, result dan completion evidence; kurangi kasus.
8. Data misaligned/offset salah; ubah packing dan verifikasi metadata plus output.
9. Hentikan submit, simpan diagnostics, cleanup sesuai kontrak, recreate device/resource jika physical device masih tersedia.
10. Tidak; perlu actual device execution, readback oracle, timestamp/measurement scope dan kondisi.

## Kredit dan batas sumber

- K54: [Vulkan Docs v1.4.372 pinned](https://github.com/KhronosGroup/Vulkan-Docs/tree/52a587d618bb7be59f3ed023843ac813c65c2247/chapters), pipelines.adoc (Compute Pipelines), dispatch.adoc (vkCmdDispatch), interfaces.adoc (Offset and Stride Assignment), synchronization.adoc (Memory Dependencies, Global Memory Barriers), memory.adoc (Host Access to Device Memory Objects), queries.adoc (Query Operation, Timestamp Queries), devsandqueues.adoc (Lost Device, Queue Family Properties), resources.adoc.
- K55: [Shader Memory Layout](https://docs.vulkan.org/guide/latest/shader_memory_layout.html), [Vulkan Validation Overview](https://docs.vulkan.org/guide/latest/validation_overview.html), [SPIRV-Tools](https://github.com/KhronosGroup/SPIRV-Tools) official tools and validation. Source tools evolve; pin actual version in run record.
- Latihan, shader dan model original; tidak ada klaim GPU execution atau capture. CI compile/validation hanya jika gate dilaporkan lulus.
