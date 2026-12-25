# Bab 8.1 A — GPU, shader dan model kerja paralel

## GEV08.01 — Perangkat GPU dan pengajuan pekerjaan

GPU (*graphics processing unit*) menjalankan banyak operasi grafis dan komputasi data-paralel. CPU mengatur resource, merekam perintah dan mengajukan pekerjaan ke queue. GPU mengeksekusi pekerjaan sesuai kontrak API; rekaman command bukan berarti pekerjaan sudah selesai.

Draw memproses geometri; dispatch meminta komputasi sejumlah workgroup. Keduanya dapat menggunakan shader, program yang dijalankan untuk invocation tertentu. Invocation berarti satu pelaksanaan logis shader.

Jumlah invocation tidak sama dengan jumlah inti fisik. Hardware menjadwalkan banyak invocation dengan sumber daya terbatas. Tidak setiap invocation harus berlangsung bersamaan.

## GEV08.02 — SIMT, subgroup dan warp

SIMT berarti *single instruction, multiple threads*. Banyak lane mengerjakan operasi yang sama pada data berbeda, dengan jalur kondisi yang dapat berbeda. Vulkan menggunakan abstraksi subgroup untuk sekumpulan invocation yang dapat berkomunikasi dengan operasi subgroup yang didukung.

Warp merupakan istilah NVIDIA, bukan nama universal subgroup Vulkan. Ukuran subgroup harus diperoleh dari properti perangkat dan fitur yang diaktifkan. Subgroup tidak selalu penuh; active lane dapat berbeda karena batas kerja dan alur kendali.

Jika ukuran subgroup model 8 tetapi hanya 5 invocation aktif, jumlah lane aktif ialah 5, bukan 8. Jangan memakai ukuran tetap 32 sebagai kontrak Vulkan.

## GEV08.03 — Antarmuka vertex dan fragment shader

Vertex shader membaca atribut vertex, menghitung posisi clip-space dan dapat mengirim atribut lain. Fragment shader menerima data yang telah diproses rasterizer, termasuk interpolasi bila sesuai.

Antarmuka user-defined memakai location dan component; variabel builtin seperti Position mempunyai aturan tersendiri. Nama variabel sumber boleh berbeda selama interface matching memenuhi Vulkan. Tipe, lokasi dan dekorasi harus kompatibel.

Contoh: vertex shader output location 2 berupa vec3 warna; fragment shader menerima location 2 dengan tipe kompatibel. Ini bukan descriptor binding 2. Location adalah ruang antarmuka tahapan, binding adalah pemetaan resource.

## GEV08.04 — Workgroup compute dan indeks

Workgroup adalah kelompok invocation yang dapat berbagi storage kelas Workgroup dan memakai barrier sesuai aturan. Untuk ukuran lokal L dan indeks grup g serta lokal l pada satu dimensi:

```math
i=gL+l,\qquad 0\le l<L.
```

Jika N data dan L positif, grup yang cukup adalah:

```math
G=\left\lceil\frac NL\right\rceil.
```

Untuk N=19,L=8, G=3, total 24 invocation. Lima invocation di luar domain $0\le i<19$ harus tidak mengakses data. Jika shader menggunakan barrier grup, jangan membuat invocation tail return sebelum barrier yang wajib diikuti semua invocation relevan; gunakan predicate pada akses dan jalankan barrier secara konvergen.

Untuk gambar lebar W dan tinggi H, indeks linear row-major dari (x,y) ialah $yW+x$ dalam model array rapat; image Vulkan optimal tiling bukan array CPU biasa.

## GEV08.05 — Registers, shared memory dan coalescing

Register adalah storage cepat yang umumnya dialokasikan compiler/hardware per invocation. Storage workgroup dapat menjadi memori bersama. Resource fisik terbatas; pressure register dan shared memory dapat membatasi jumlah pekerjaan resident.

Coalescing adalah penggabungan permintaan memori berdekatan menjadi transaksi yang lebih sedikit pada arsitektur tertentu. Ambil model transaksi aligned 16 byte, 4 invocation membaca masing-masing 4 byte.

Alamat [0,4,8,12] menyentuh satu segmen. Alamat [0,16,32,48] menyentuh empat. Ini perhitungan model, bukan transaksi terukur Vulkan. Cache, alignment, lebar akses, GPU dan compiler memengaruhi hasil nyata. NVIDIA CUDA menjelaskan coalescing warp pada perangkatnya; Vulkan tidak menjamin ukuran transaksi itu.

## GEV08.06 — Tahapan shader dan batas perangkat

Pipeline grafis klasik mencakup vertex, tahap tessellation/geometry bila digunakan dan didukung, rasterization dan fragment. Compute bekerja melalui pipeline compute; tahap mesh/ray tracing merupakan fitur/extension dengan kontrak tersendiri.

Batas maxComputeWorkGroupSize berlaku per dimensi, maxComputeWorkGroupInvocations pada hasil kali, maxComputeWorkGroupCount pada jumlah grup dispatch. Periksa juga shared memory dan resource descriptor. Contoh perangkat model membatasi per dimensi 16 dan total 64: (8,8,1) valid terkait batas itu, (16,16,1) tidak.

Batas spesifikasi merupakan syarat minimum atau properti konkret sesuai parameter, bukan alasan memilih ukuran yang sama untuk semua GPU.

## GEV08.07 — SPIR-V, environment dan entry point

SPIR-V adalah format intermediate biner terstandar Khronos. Module berisi instruction, type, decoration, capability dan entry point. Entry point memilih fungsi dan execution model, misalnya GLCompute atau Vertex.

Environment Vulkan membatasi modul yang sah dibanding SPIR-V umum. Versi Vulkan target menentukan versi SPIR-V yang didukung; capability tertentu membutuhkan feature, extension atau property. Modul dapat lulus validator standalone namun gagal aturan runtime jika fitur belum diaktifkan.

Pada pembuatan pipeline, nama entry point, tahap, interface dan layout resource harus cocok. Jangan menganggap setiap file .spv valid untuk setiap perangkat.

## GEV08.08 — GLSL layout, binding dan validasi

GLSL adalah bahasa shading. Dalam format Vulkan GLSL, layout(set=0,binding=1) menentukan resource descriptor. local_size_x menentukan ukuran workgroup pada compute shader. std140 dan std430 menentukan tata letak byte pada block; scalar block dan uniform buffer standard layout membutuhkan aturan fitur terkait.

Misalkan array float dua elemen. Dalam layout std140 klasik stride array scalar 16 byte; std430 array float dapat memakai stride 4 pada storage buffer yang sesuai. Offset/stride host harus cocok dengan deklarasi dan dekorasi SPIR-V, bukan sekadar sizeof struct C++.

Contoh tahap build, bukan klaim telah menjalankan tool:

```text
glslangValidator -V --target-env vulkan1.3 -S comp stage.comp -o stage.spv
spirv-val --target-env vulkan1.3 stage.spv
```

Versi tool dan target harus tersedia. Verifikasi kompilasi tidak menggantikan runtime validation dan pengujian shader.

## GEV08.09 — Divergence, derivative dan constraint race

Divergence terjadi ketika lane mengikuti cabang berbeda. Hardware dapat menjalankan jalur dengan subset aktif; biaya bergantung implementasi. Jangan memakai lockstep implisit untuk komunikasi data.

Derivative fragment (misalnya dFdx) memakai hubungan antarfragment dalam quad dan aturan konvergensi. Derivative implisit dalam control flow nonuniform dapat tidak terdefinisi; gunakan perhitungan sebelum divergensi atau gradien eksplisit bila semantiknya sesuai. Tidak setiap fragment memiliki tetangga biasa yang ditulis ke framebuffer; helper invocation dapat terlibat.

Dua invocation yang menulis alamat sama tanpa sinkronisasi/atomic yang sah menimbulkan hazard. Atomic pada satu lokasi tidak otomatis menjamin pengurutan semua storage. Barrier workgroup bukan barrier global seluruh dispatch. Untuk dependensi antar dispatch, API Vulkan harus menyatakan sinkronisasi yang sesuai.

### Laboratorium CPU: pembagian kerja dan model transaksi

<!-- python-test: gev08-workgroup-model -->
```python
def groups(n,l):
    assert n >= 0 and l > 0
    return (n+l-1)//l
def covered(n,l):
    return [g*l+i for g in range(groups(n,l))
            for i in range(l) if g*l+i<n]
for n in range(100):
    for l in range(1,18):
        assert covered(n,l)==list(range(n))
        assert groups(n,l)*l>=n
        if n:
            assert (groups(n,l)-1)*l<n
def segments(addrs,width,segment):
    return {byte//segment for a in addrs for byte in range(a,a+width)}
assert len(segments([0,4,8,12],4,16))==1
assert len(segments([0,16,32,48],4,16))==4
assert len(segments([14,18],4,16))==2
def valid_local(size,per_dim,max_inv):
    x,y,z=size
    return all(0<a<=b for a,b in zip(size,per_dim)) and x*y*z<=max_inv
assert valid_local((8,8,1),(16,16,16),64)
assert not valid_local((16,16,1),(16,16,16),64)
```

### Rujukan

K54 Vulkan-Docs v1.4.372 commit 52a587d618bb7be59f3ed023843ac813c65c2247: [Shaders](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/shaders.adoc), Shader Execution, Compute, Vertex, Fragment, Shader Memory Access Ordering; [Interfaces](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/interfaces.adoc), Location and Component, DescriptorSet and Binding; [SPIR-V environment](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/appendices/spirvenv.adoc), versions, capabilities, standalone/runtime validation; [Limits](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/limits.adoc). K55 Vulkan Guide [Subgroups](https://docs.vulkan.org/guide/latest/subgroups.html), [Shader memory layout](https://docs.vulkan.org/guide/latest/shader_memory_layout.html) dan [What is SPIR-V](https://docs.vulkan.org/guide/latest/what_is_spirv.html). Tambahan vendor aktual [CUDA Programming Guide: Writing SIMT Kernels](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/writing-cuda-kernels.html), coalescing dan SIMT khusus GPU NVIDIA. Model Python bukan eksekusi GPU.

## Latihan

1. Apakah merekam command membuat GPU selesai?
2. Invocation sama dengan inti fisik?
3. Draw dan dispatch bedanya?
4. Apa SIMT?
5. Warp Vulkan universal 32?
6. Subgroup 8 lane aktif 5, lane aktif berapa?
7. Apa location shader?
8. Location sama descriptor binding?
9. Output vec3 lokasi 1 dan input lokasi 2. Cocok?
10. N=20,L=8, grup?
11. N=32,L=8, grup?
12. N=0,L=4 model grup?
13. g=3,L=8,l=2. i?
14. N=25,L=8, tail berapa?
15. W=10,x=3,y=4. Indeks row major?
16. Boleh tail early return sebelum barrier grup wajib?
17. Apakah shared memory seluruh dispatch?
18. Alamat 0,4,8,12, lebar 4 dan segmen 16: segmen?
19. Alamat 0,16,32,48 pada model sama?
20. Akses alamat 14 lebar 4 segmen 16?
21. Apakah model transaksi merupakan benchmark?
22. Pressure register dapat memengaruhi apa?
23. Local size 8×4×2. Invocation?
24. Batas max 64, 8×8×2 valid?
25. Apa maxComputeWorkGroupCount mengukur?
26. Tessellation selalu aktif?
27. SPIR-V berupa apa?
28. Entry point menyatakan apa?
29. Validator standalone pass berarti semua fitur runtime tersedia?
30. Capability tertentu memerlukan apa?
31. std140 array float stride klasik?
32. std430 array float stride pada storage buffer?
33. Apa kegunaan binding/set?
34. Apa glslangValidator lakukan?
35. Apa spirv-val lakukan?
36. Apakah compile pass membuktikan race-free?
37. Apa divergence?
38. Derivative implisit pada nonuniform control flow selalu aman?
39. Barrier workgroup menyinkronisasi grup lain?
40. Atomic satu alamat otomatis sinkron semua memori?

## Evaluasi

1. N=103,L=16. Grup, total invocation, tail?
2. Local size (8,4,4), batas tiap dimensi 16 dan total 64. Valid?
3. Derive indeks i dari grup g dan lokal l.
4. Mengapa target tail guard tidak boleh menghilangkan barrier?
5. Bandingkan alamat [0,4,8,12] dan [0,32,64,96], segmen 16 byte.
6. Apa beda subgroup dan warp?
7. Buat diagnosis interface location salah.
8. Apa langkah shader sah secara runtime?
9. Mengapa std140 dan std430 memerlukan layout host eksplisit?
10. Buat solusi komunikasi antar dispatch.

## Kunci latihan

1. Tidak.
2. Tidak.
3. Draw grafis, dispatch compute.
4. Single instruction multiple threads.
5. Tidak.
6. 5.
7. Ruang interface antartahapan/vertex.
8. Tidak.
9. Tidak dari location.
10. 3.
11. 4.
12. 0.
13. 26.
14. 7.
15. 43.
16. Tidak.
17. Tidak, kelas Workgroup dalam grup.
18. 1.
19. 4.
20. 2.
21. Tidak.
22. Jumlah pekerjaan resident.
23. 64.
24. Tidak, 128.
25. Jumlah workgroup dispatch per dimensi.
26. Tidak.
27. Format intermediate biner.
28. Fungsi dan execution model.
29. Tidak.
30. Feature/extension/property sesuai Vulkan.
31. 16 byte.
32. 4 byte.
33. Pemetaan resource descriptor.
34. Kompilasi shader ke SPIR-V sesuai target.
35. Memvalidasi aturan SPIR-V target yang diketahui tool.
36. Tidak.
37. Lane mengikuti cabang berbeda.
38. Tidak.
39. Tidak.
40. Tidak.

## Kunci evaluasi

1. 7,112,9.
2. Tidak, 128.
3. Setiap grup dimulai gL, ditambah l.
4. Barrier konvergen memerlukan partisipasi invocation terkait; guard akses, bukan keluar sebelum barrier.
5. 1 vs 4 segmen, bukan prediksi GPU.
6. Subgroup API Vulkan abstrak, warp konsep CUDA/NVIDIA.
7. Cocokkan lokasi/komponen, tipe serta dekorasi dan builtin antara tahapan.
8. Kompilasi/validasi target, cocokkan entry/interface, cek feature, extension, limits dan pipeline.
9. Stride/padding berbeda dari representasi host biasa.
10. Nyatakan memory/execution dependency API, bukan barrier dalam satu workgroup.
