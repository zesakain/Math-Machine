# Bab 12.1 A — Graphics pipeline Vulkan

Pipeline adalah rangkaian tahap pengolahan. Dalam Vulkan, graphics pipeline menyatukan program shader, konfigurasi tahap fixed-function, dan kontrak resource. Di bab ini kita memakai jalur primitive shading konvensional. Mesh shading dan ray tracing mempunyai kontrak lain.

## GEV12.01 — Vertex input dan primitive assembly

*Vertex* berasal dari Latin yang berarti puncak. Pada graphics, vertex merupakan data yang menyatakan posisi dan atribut. Vertex input mengambil data dari buffer sesuai deskripsi binding dan attribute, bukan berdasarkan tebakan terhadap struct C++.

Binding menyatakan stride dan input rate. Attribute menyatakan location, binding sumber, format, dan offset byte. Misalnya satu binding berisi posisi vec2 pada offset 0 dan warna vec3 pada offset 8, stride 20 byte jika semua komponen float 32-bit tanpa padding tambahan.

Model alamat untuk vertex index i dengan base 100 dan offset 8:

```math
a_i=100+20i+8.
```

Untuk i=3, alamat model ialah 168. Format menentukan interpretasi byte. Vertex input rate per-instance menggunakan perhitungan index yang berbeda; jangan memakai model per-vertex untuk semua kasus.

Input assembly mengubah urutan vertex/index menjadi primitive sesuai topology. Triangle list mengambil kelompok tiga. Triangle strip menghasilkan triangle yang saling berbagi vertex, dengan aturan orientasi tertentu. Primitive restart hanya tersedia sesuai topology dan konfigurasi.

<!-- python-test: gev12-vertex-assembly -->
```python
def address(base, stride, offset, index):
    return base + stride * index + offset
assert address(100, 20, 8, 3) == 168
def triangle_list(indices):
    return [tuple(indices[i:i+3]) for i in range(0,len(indices)-2,3)]
assert triangle_list([0,1,2,2,3,0,4]) == [(0,1,2),(2,3,0)]
```

Fixture ini model CPU terbatas. Ia tidak membaca VkBuffer atau menguji fetch hardware.

## GEV12.02 — Vertex shader dan fragment interface

Vertex shader mengolah atribut vertex dan menghasilkan posisi clip-space, biasanya disimpan di gl_Position. Atribut keluaran dapat diteruskan menuju fragment shader melalui interpolasi. Interface berarti batas pertukaran data yang terdefinisi.

Contoh dua shader asli berikut memberi setiap vertex warna dan meneruskan warna tersebut ke fragment. Host harus memasok location/format sesuai deklarasi, viewport, topology, dan attachment yang cocok.

<!-- glsl-vert-test: gev12-colored-vertex -->
```glsl
#version 450
layout(location=0) in vec2 xy;
layout(location=1) in vec3 rgb;
layout(location=0) out vec3 tint;
void main() {
    gl_Position = vec4(xy, 0.5, 1.0);
    tint = rgb;
}
```

<!-- glsl-frag-test: gev12-colored-fragment -->
```glsl
#version 450
layout(location=0) in vec3 tint;
layout(location=0) out vec4 color;
void main() {
    color = vec4(tint, 1.0);
}
```

Location vertex input 0 tidak sama dengan location keluaran vertex 0 secara semantik; keduanya berada pada interface berbeda. Output vertex vec3 location 0 cocok dengan input fragment vec3 location 0 pada contoh ini. Perbedaan tipe atau dekorasi dapat membuat interface tidak valid; lihat persyaratan matching aktual termasuk pengecualian yang bergantung fitur.

Shader compilation dan SPIR-V validation menguji representasi program, bukan membuktikan lighting atau rendering nyata. Pasangan di atas belum dijalankan pada GPU.

## GEV12.03 — Pipeline layout, descriptor dan push constant

Layout berarti susunan. Pipeline layout menyatakan descriptor set layouts yang dapat dipakai pipeline dan rentang push constant. Descriptor merupakan identifikasi resource beserta metadata yang dibutuhkan untuk akses, bukan buffer data itu sendiri.

Misalnya set 0 binding 0 adalah uniform buffer kamera, set 1 binding 2 adalah combined image sampler material. Descriptor set layout mengungkap tipe descriptor, jumlah dan stage visibility pada binding. Descriptor set aktual mengikat resource yang memenuhi kontrak itu.

Push constant adalah data kecil yang dipakai shader melalui range byte dan stage flags. Batas ukuran berasal dari maxPushConstantsSize. Contoh range offset 0 size 16 untuk empat float fragment, tidak otomatis memberi akses vertex bila stage flags tidak mencakup vertex.

Urutan konseptual, bukan program Vulkan utuh:

1. Buat descriptor set layout dan pipeline layout.
2. Buat pipeline dengan shader yang interface resource-nya cocok.
3. Allocate/update descriptor set sesuai penggunaan resource.
4. Record bind pipeline, bind sets kompatibel, push data sesuai range, draw.

Compatibility bukan sekadar pointer layout sama. Ikuti aturan kesetaraan layout dan push range pada set terkait; mengganti pipeline bisa membuat descriptor binding yang sebelumnya dipakai tidak valid untuk akses baru. Dynamic descriptor offsets juga memiliki alignment/limit.

## GEV12.04 — Fixed-function raster state

*Raster* berakar pada gagasan kisi. Rasterizer mengubah primitive menjadi fragment dan coverage pada sampel. Fixed-function berarti tahap dengan perilaku yang dikonfigurasi melalui state, bukan shader arbitrer.

Viewport memetakan koordinat normalized menjadi area framebuffer. Scissor membatasi area pixel yang boleh ditulis. Culling membuang sisi primitive berdasarkan front-face dan cull mode. Polygon mode menentukan fill/line/point sesuai fitur, bukan kebebasan tanpa batas.

Contoh viewport origin (10,20), width 200, height 100 positif; titik NDC (0,0) menjadi (110,70). Untuk x=1, hasil x=210. Untuk y=-1, hasil y=20. Ini model transform viewport sederhana; negative height mengubah orientasi sesuai aturan dan fitur.

Jika gambar hilang setelah mengubah y, jangan otomatis menonaktifkan culling permanen. Periksa winding, viewport, projection, scissor, depth, attachment dan state dinamis. Diagnosis tiap tahap dengan primitive sederhana.

## GEV12.05 — Depth dan stencil

Depth menyatakan nilai kedalaman yang dipakai perbandingan dengan depth attachment. Stencil adalah nilai diskret yang dipakai untuk kontrol masking melalui compare operation dan mask. Keduanya opsional; format dan attachment mendukung aspek yang tepat.

Misalnya depth attachment clear 1, depth compare LESS, depth write on. Fragment 0,6 lolos dan menyimpan 0,6; fragment berikut 0,7 gagal; fragment 0,2 lolos. Reversed depth memakai konvensi terbalik dan compare yang sesuai, bukan solusi otomatis semua near/far.

Stencil compare menggunakan reference dan value yang dimask. Dengan compare EQUAL, stored 0b1011, reference 0b0011, mask 0b0011, keduanya bernilai 3 sehingga lolos. Stencil operation dapat berbeda untuk gagal stencil, gagal depth, atau berhasil keduanya. Write mask dan compare mask memiliki peran berbeda.

<!-- python-test: gev12-depth-stencil-model -->
```python
depth=1.0
hits=[]
for z in (0.6,0.7,0.2):
    passed=z<depth
    hits.append(passed)
    if passed:
        depth=z
assert hits==[True,False,True] and depth==0.2
assert (0b1011 & 0b0011)==(0b0011 & 0b0011)
```

Model tidak menyimulasikan multisampling, early/late fragment tests, atau seluruh stencil operation.

## GEV12.06 — Blending dan attachment format

Blending mencampur warna sumber dengan destination attachment melalui faktor dan operasi. Untuk RGB straight-alpha source-over sederhana, dengan keduanya linear dan destination dianggap opaque:

```math
C_o=\alpha C_s+(1-\alpha)C_d.
```

Sumber merah (1,0,0), destination biru (0,0,1), alpha 0,25 memberikan (0,25,0,0,75). Premultiplied alpha menyimpan warna sumber yang sudah dikalikan alpha dan menggunakan faktor berbeda. Mengalikan dua kali membuat hasil terlalu gelap.

Blending dipilih per color attachment. Format integer tidak selalu mendukung blending; cek format features. Format sRGB memiliki aturan konversi komponen warna untuk operasi yang relevan, sementara alpha bukan komponen sRGB. Jangan menghitung blend pada encoded values begitu saja. Format, sample count, color write mask dan output komponen shader harus konsisten.

<!-- python-test: gev12-alpha-model -->
```python
from fractions import Fraction as F
def over(src,dst,a):
    return tuple(a*s+(1-a)*d for s,d in zip(src,dst))
assert over((1,0,0),(0,0,1),F(1,4))==(F(1,4),0,F(3,4))
assert over((1,0,0),(0,0,1),F(0))==(0,0,1)
```

## GEV12.07 — Dynamic versus static pipeline state

Static state dibekukan dalam pipeline sesuai konfigurasi. Dynamic state diatur lewat command pada command buffer, jika pipeline menyatakan state tersebut dynamic dan fitur/versi mendukungnya. Contoh viewport dan scissor adalah state yang lazim dibuat dinamis.

Jika viewport dynamic, command draw tidak boleh mengandalkan nilai static dari creation untuk state itu. Record nilai yang diperlukan dengan command yang tepat, dan perhatikan perubahan pipeline atau command yang membuat state tidak berlaku. Dynamic state tidak berarti setiap field pipeline bisa diubah kapan pun.

Keputusan praktis: buat state yang berubah sering dinamis bila didukung dan bermanfaat; kurangi kombinasi pipeline yang tidak perlu. Ukur biaya creation, cache hit dan bind secara terpisah. Jangan menjamin dynamic state selalu lebih cepat.

Contoh matriks konfigurasi: 3 shader variant, 2 cull variant, 4 viewport size menghasilkan 24 kombinasi jika semuanya static; bila viewport sah dynamic, model combinations menjadi 6. Ini hitungan kombinatorial, bukan klaim driver akan mengompilasi 24 binary berbeda.

## GEV12.08 — Render pass, subpass dan dynamic rendering

Render pass traditional mendeskripsikan attachments, subpasses dan dependencies. Attachment description memiliki format, samples dan perlakuan isi awal/akhir. Subpass adalah fase yang menggunakan subset attachment, termasuk input attachment atau color/depth output.

LOAD mempertahankan isi sebelumnya bila kontrak terpenuhi. CLEAR mengisi nilai awal. DONT_CARE tidak menuntut preservasi. STORE diperlukan jika nilai hasil dipakai kemudian; jangan mengasumsikan hasil tetap tersedia bila store operation membuangnya.

Dynamic rendering sejak Vulkan 1.3 atau extension yang relevan memungkinkan record rendering dengan attachment info langsung, tanpa VkRenderPass/VkFramebuffer tradisional. Device feature dynamicRendering tetap harus diaktifkan sesuai konfigurasi. Pipeline perlu format rendering yang sesuai melalui creation information. Dynamic rendering tidak menghapus kewajiban layout/synchronization. Subpass tradisional dan dynamic rendering local read mempunyai mekanisme berbeda; tidak otomatis dapat saling ditukar.

Urutan contoh bukan executable: transition color/depth, begin rendering dengan attachment info, bind pipeline, record draw, end rendering, transition untuk penggunaan berikutnya. Load/store dan resolve dipilih sesuai kebutuhan.

## GEV12.09 — Depth/color image transitions

Image layout menyatakan cara image subresource dipakai oleh implementation. Image memory barrier dapat menyatakan old/new layout, source/destination stage dan access scope, serta subresource range dan ownership yang relevan.

Untuk render-to-texture pada queue sama:

1. Image color attachment ditulis melalui color attachment output.
2. Barrier setelah rendering membuat color writes tersedia dan visible bagi pembacaan shader berikutnya.
3. Layout berubah dari COLOR_ATTACHMENT_OPTIMAL ke SHADER_READ_ONLY_OPTIMAL jika sesuai penggunaan.
4. Fragment shader berikut dapat sampling melalui descriptor dengan layout yang cocok.

Contoh scope Synchronization2 ialah source COLOR_ATTACHMENT_OUTPUT / COLOR_ATTACHMENT_WRITE, destination FRAGMENT_SHADER / SHADER_SAMPLED_READ. Untuk depth write, sumber early/late fragment tests sesuai operasi dan DEPTH_STENCIL_ATTACHMENT_WRITE. Pilih aspek depth/stencil serta range mip/layer. Jika membaca depth, gunakan layout read-only yang mendukung aspek/fitur terkait.

UNDEFINED sebagai old layout mengizinkan isi dibuang; bukan cara memulihkan isi lama atau menghindari hazard. Transition sendiri bisa mengakses memori. Jika queue family berbeda dan resource exclusive, ownership transfer memerlukan release/acquire yang benar dan synchronization antarqueue.

## GEV12.10 — Shader/pipeline cache dan resource lifetime

Cache menyimpan informasi untuk digunakan lagi. VkPipelineCache dapat dipakai saat creation dan diserialisasi sesuai aturan kompatibilitas. Cache dikelola implementation; binary data bukan format universal antar-device. Header memiliki version dan identity termasuk vendorID, deviceID, pipelineCacheUUID pada format bersangkutan.

Pisahkan tiga hal: shader source, SPIR-V module, pipeline object aktual. Shader module yang dipakai pada creation biasa dapat dilepas menurut kontrak setelah tidak lagi diperlukan oleh operasi creation; pipeline object yang sudah direferensikan submitted commands tidak boleh dihancurkan sampai eksekusi itu selesai. Descriptor-backed resource dan memory juga harus hidup sampai akses terkait selesai.

Definisi kebijakan retirement:

- Saat mengganti pipeline aktif, alihkan draw baru ke pipeline baru.
- Catat completion token bagi submit terakhir yang menggunakan pipeline lama.
- Hancurkan pipeline lama hanya setelah semua penggunaan pending selesai.

<!-- python-test: gev12-retirement-model -->
```python
retired={"old-A":5,"old-B":9}
def ready(completed):
    return sorted(k for k,v in retired.items() if v<=completed)
assert ready(4)==[]
assert ready(5)==["old-A"]
assert ready(9)==["old-A","old-B"]
```

Model memakai completion monotonik dari satu domain. Multi-queue perlu bukti semua queue yang memakai objek selesai, bukan satu counter tanpa semantik yang jelas.

**Landasan pengetahuan bab.** Pipeline dan resource binding dinilai melalui spesifikasi, validation, oracle shader dan hasil runtime. Tidak satu pun fixture CPU di sini membuktikan output piksel aktual; shader fixture hanya menguji compile/validation bila gate benar-benar dijalankan.


## Latihan (50 soal)

1. Vertex binding memuat apa?
2. Attribute memuat apa?
3. Base 20 stride 16 index 4 offset 8, alamat?
4. Triangle list 8 index membentuk berapa triangle?
5. Vertex per instance sama dengan per vertex?
6. Apa gl_Position?
7. Output vec3 location 0 cocok dengan input vec3 location 0?
8. Apakah location vertex input dan vertex output satu namespace?
9. Apakah shader valid membuktikan pixel benar?
10. Apa fungsi interpolasi?
11. Apa pipeline layout?
12. Descriptor adalah data buffer itu sendiri?
13. Apa maksud set 1 binding 2?
14. Push range fragment saja boleh dibaca vertex?
15. Apa pembatas ukuran push constant?
16. Viewport origin (0,0) width 80, height 40, NDC center?
17. Scissor berfungsi apa?
18. Apa culling?
19. Kenapa winding penting?
20. Polygon line mode selalu didukung?
21. Depth clear 1 LESS: 0,4 lalu 0,6?
22. LESS pada depth yang sama?
23. Stencil mask 3, reference 7, stored 11: equal?
24. Apa write mask stencil?
25. Depth write off, apakah attachment pasti berubah?
26. Alpha 0,5 merah atas biru linear?
27. Alpha 1 hasil?
28. Premultiplied alpha sudah mengandung apa?
29. Apakah sRGB encoded values langsung blend?
30. Semua attachment integer blend?
31. Apa static state?
32. Apa dynamic state?
33. 3 variant × 5 viewport jika static?
34. Viewport dynamic, berapa kombinasi tadi?
35. Dynamic state selalu lebih cepat?
36. Apa attachment traditional render pass?
37. Apa subpass?
38. STORE vs DONT_CARE?
39. Dynamic rendering perlu VkFramebuffer tradisional?
40. Dynamic rendering membuang kebutuhan synchronization?
41. UNDEFINED old layout mempertahankan isi?
42. Source stage color write?
43. Destination sample read fragment?
44. Depth write source stage?
45. Exclusive resource pindah queue family perlu apa?
46. Apa pipeline cache?
47. Cache blob portabel semua GPU?
48. Pipeline lama direferensikan pending command boleh destroy?
49. Completion 6, old tokens 5,9: mana ready?
50. Multi-queue lifetime butuh apa?

## Evaluasi (10 soal)

1. Base 256, stride 24, offset 12, index 7?
2. Vertex output float2 vs fragment float3 location sama. Kesimpulan?
3. Push data 20 B tetapi range 16 B. Solusi?
4. Gambar hilang setelah viewport flip. Diagnosis?
5. Depth LESS clear 1; 0,4;0,3;0,8;0,3 dengan write on?
6. Sumber putih alpha 1/4 atas hitam linear?
7. 4 shader × 2 state × 6 viewport, viewport dynamic: kombinasi sebelum/sesudah?
8. Render-to-texture kemudian sample fragment, nyatakan dependency.
9. Token queue A=4 selesai, B=7 masih pending. Objek dipakai keduanya. Boleh destroy?
10. Apa batas bukti semua fixture ini?

## Kunci latihan

1. Stride dan input rate.
2. Location, binding, format, offset.
3. 92.
4. 2 lengkap dan 2 sisa.
5. Tidak, index fetch berbeda.
6. Output posisi clip-space.
7. Ya jika dekorasi lain relevan cocok.
8. Tidak.
9. Tidak.
10. Menghasilkan nilai atribut untuk fragment dari primitive.
11. Kontrak set layout dan push constant ranges.
12. Tidak.
13. Binding bernomor 2 pada set 1.
14. Tidak tanpa konfigurasi stage yang cocok.
15. Limit device maxPushConstantsSize.
16. (40,20).
17. Membatasi area sampel yang ditulis.
18. Membuang primitive berdasarkan sisi dan aturan.
19. Menentukan front-face bersama konvensi transform.
20. Tidak, periksa fitur.
21. Pertama lolos, kedua gagal jika depth write aktif.
22. Gagal.
23. Ya, masing-masing 3.
24. Mengatur bit yang boleh diubah.
25. Tidak.
26. (0,5,0,0,5).
27. Sumber RGB.
28. RGB dikalikan alpha.
29. Tidak; ikuti konversi format.
30. Tidak, cek format feature.
31. State yang dipatok creation pipeline.
32. State diatur lewat command jika didukung/ditetapkan.
33. 15 kombinasi model.
34. 3.
35. Tidak.
36. Resource render dengan perlakuan serta format yang ditentukan.
37. Fase yang menggunakan subset attachment.
38. STORE menuntut penyimpanan, DONT_CARE tidak.
39. Tidak.
40. Tidak.
41. Tidak, isi boleh dibuang.
42. COLOR_ATTACHMENT_OUTPUT.
43. FRAGMENT_SHADER / SHADER_SAMPLED_READ.
44. Early/late fragment tests yang relevan.
45. Ownership release/acquire dan sync.
46. Informasi construction yang dapat dipakai ulang menurut implementasi.
47. Tidak.
48. Tidak.
49. Token 5 saja.
50. Bukti completion semua penggunaan relevan.

## Kunci evaluasi

1. 436.
2. Tidak otomatis match; validasi tipe/dekorasi dan fitur sesuai spesifikasi.
3. Perbaiki range/layout/shader, cek maxPushConstantsSize; jangan menulis di luar range.
4. Periksa winding, culling, viewport/scissor, depth dan shader output.
5. Lolos,lolos,gagal,gagal.
6. RGB tiap komponen 1/4.
7. 48 dan 8.
8. Color output/write → fragment sampled read, image layout transition dan range yang tepat.
9. Tidak.
10. Model CPU dan validasi shader, bukan eksekusi host Vulkan atau render GPU.

## Kredit dan batas sumber

- K54: [Vulkan Docs v1.4.372 pinned](https://github.com/KhronosGroup/Vulkan-Docs/tree/52a587d618bb7be59f3ed023843ac813c65c2247/chapters): pipelines.adoc (Graphics Pipelines, Dynamic State, Pipeline Destruction, Pipeline Cache), fxvertex.adoc (Vertex Input Description/Address Calculation), interfaces.adoc (Interface Matching, Push Constant Interface), descriptorsets.adoc (Pipeline Layouts), vertexpostproc.adoc, fragops.adoc (Depth Comparison, Depth Attachment Writes), framebuffer.adoc (Blending), renderpass.adoc (Render Pass Objects, Dynamic Rendering, load/store), synchronization.adoc (Image Layout Transitions), resources.adoc.
- K55: SPIR-V interface decorations dan GLSL shader declarations sebagaimana direferensikan oleh Vulkan Docs. Shader serta soal merupakan karya baru. Fixture CPU/GLSL menunggu gate aktual, bukan klaim device execution.
