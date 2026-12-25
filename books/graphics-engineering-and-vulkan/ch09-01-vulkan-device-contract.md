# Bab 9.1 A — Memasuki Vulkan melalui instance, device dan capability

Kita telah belajar apa yang dilakukan GPU dan shader. Sekarang kita mempelajari API yang dipakai aplikasi untuk menyampaikan pekerjaan.

Vulkan sengaja eksplisit. Ia tidak otomatis menjaga semua state yang salah digunakan. Programmer bertanggung jawab terhadap resource, dependency, dan valid usage.

## GEV09.01 — API, loader, layer dan implementasi

*API*, application programming interface, adalah antarmuka pemrograman aplikasi. Antarmuka memberi kontrak nama fungsi, parameter, hasil dan kondisi yang diwajibkan.

Vulkan adalah API, bukan GPU, bahasa shading, atau driver tunggal. Khronos menerbitkan spesifikasi; implementasi menyediakan perilaku yang memenuhi kontrak sesuai fitur yang didukung.

Secara konseptual, aplikasi membuat call menuju loader, dapat melewati layer yang aktif, lalu driver yang dipilih. Loader adalah penghubung discovery dan dispatch. Layer adalah komponen yang dapat mengamati atau meneruskan call, misalnya validation layer. Detail implementasi loader/ICD akan dipelajari pada Mesa.

Shader diproses menjadi SPIR-V, bukan diinterpretasikan langsung oleh API sebagai teks GLSL.

## GEV09.02 — Core version dan extension

*Version* berasal dari Latin *vertere*, mengubah. Core version menyatakan level kontrak API. Extension memberikan fungsi, struktur atau fitur tambahan dengan nama unik, dan mungkin dipromosikan ke core pada versi berikutnya.

Snapshot acuan kita Vulkan **1.4.372** dari situs resmi yang dibuat pada 18 Desember 2026, commit 52a587d618bb7be59f3ed023843ac813c65c2247. Tag v1.4.372 mengarah commit tersebut. Ini spesifikasi acuan, bukan versi yang pasti didukung perangkat pengguna.

Header terbaru dapat mendeklarasikan fungsi untuk versi yang perangkat tidak dukung. Jangan menggunakan keberadaan macro atau simbol linker sebagai bukti suatu fitur runtime tersedia.

Tiga pertanyaan harus dijawab: fitur apakah didefinisikan, didukung oleh runtime, dan diaktifkan untuk logical device?

Fixture akhir kita memakai subset core Vulkan 1.0 agar jalur sederhana dan dapat dijalankan pada ICD software. Bab berikut membedakan synchronization2 dan dynamic rendering modern dari jalur core 1.0. Jangan menyalin fungsi modern tanpa memeriksa versi serta fitur.

## GEV09.03 — VkInstance dan daftar instance extension

Instance adalah objek konteks tingkat aplikasi. *Instance* dari Latin *instantia*, keberadaan suatu kasus. Ia memungkinkan discovery properti implementasi dan memasok informasi aplikasi.

Untuk membuat instance, isi struktur aplikasi dan instance create info. `sType` mengidentifikasi jenis struktur. `pNext` adalah rantai struktur tambahan, bukan pointer ke sembarang data.

Contoh ilustrasi:

```cpp
VkApplicationInfo info{};
info.sType = VK_STRUCTURE_TYPE_APPLICATION_INFO;
info.apiVersion = VK_API_VERSION_1_0;
VkInstanceCreateInfo ci{};
ci.sType = VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO;
ci.pApplicationInfo = &info;
// Enumerate required extensions/layers first, then call vkCreateInstance.
```

Potongan itu tidak lengkap dan tidak ditandai executable. Check hasil `vkCreateInstance`; jangan memakai handle yang gagal dibuat.

Enumerate extension/layer untuk menguji dukungan. Aktifkan hanya yang dibutuhkan. Sebuah layer dapat menawarkan extension tertentu, sehingga syarat dukungan harus diperiksa pada konteks yang tepat.

## GEV09.04 — VkPhysicalDevice, properties, features dan limits

Physical device adalah representasi perangkat yang ditemukan lewat instance. Device yang dikategorikan CPU oleh Vulkan mungkin software implementation, tidak harus GPU fisik.

Properties memberi identitas dan limits. Features memberi capability yang dapat diaktifkan. Limits adalah batas seperti ukuran workgroup, range storage buffer atau banyaknya descriptor set.

Contoh jika compute shader membutuhkan local size 64 di dimensi x: periksa `maxComputeWorkGroupSize[0]` dan `maxComputeWorkGroupInvocations`. Batas per dimensi dan total invocation berbeda.

Untuk multi-dimensi $(x,y,z)$, produk $xyz$ harus memenuhi maksimum invocation, selain setiap dimensi sah. Jangan mengalikan nilai besar tanpa memeriksa overflow dalam implementasi.

Feature query bukan enable. Dalam device creation, aktifkan fitur yang diperlukan dan didukung; fitur opsional yang tidak didukung memerlukan alternatif atau penolakan.

## GEV09.05 — Queue family dan pemilihan pekerjaan

Queue adalah objek tempat kita menyampaikan pekerjaan. Queue family mengelompokkan queue menurut capabilities. *Queue* dari bahasa Prancis yang berarti ekor atau antrean.

Queue family dapat mendukung GRAPHICS, COMPUTE, TRANSFER, atau capability spesifik lain. Kemampuan present ke surface harus diperiksa terhadap surface, bukan diduga dari GRAPHICS.

Misalnya family 0 mempunyai GRAPHICS+COMPUTE, 1 COMPUTE, dan 2 TRANSFER. Bila aplikasi hanya compute, family 0 atau 1 mungkin memenuhi syarat. Dedicated compute tidak otomatis lebih cepat.

Jumlah queue yang diminta pada family tidak boleh melebihi queueCount. Jika family grafis dan present berbeda, nanti kita memerlukan kebijakan resource ownership atau sharing.

## GEV09.06 — Logical device, enable feature dan queue handle

Logical device adalah koneksi aplikasi ke physical device dengan set fitur, extension dan queue yang dipilih. Tidak sama dengan memilih slot GPU.

`vkCreateDevice` menerima daftar queue create info dan feature/extension request. Set `queueFamilyIndex` dan queue priority dalam rentang yang ditentukan. Masukkan extension dependencies jika dibutuhkan.

Queue handle diperoleh setelah logical device dibuat. Queue tidak mempunyai destroy terpisah; lifecycle terkait device.

Pada Vulkan modern, query/enable feature melalui struktur features2 dan pNext yang sesuai. Periksa apakah extension atau versi core menyediakan struktur itu sebelum menggunakan. Core 1.0 fixture tidak memakai feature modern.

Logical device dapat gagal dibuat walau physical device ditemukan, misalnya resource terbatas atau feature tidak tersedia. Error code adalah bagian kontrak yang ditangani, bukan pelanggaran valid usage otomatis.

## GEV09.07 — Handle, lifetime dan aturan valid usage

Vulkan handle adalah representasi opaque. *Opaque* dari Latin *opacus*, tidak tembus pandang. Aplikasi tidak mengetahui layout internal objeknya; jangan membongkar nilai handle dan menganggapnya alamat memori GPU.

Ada dispatchable dan non-dispatchable handles. Handle yang tidak dispatchable tidak secara umum harus unik lintas objek atau lintas waktu. Jangan memakainya sebagai identitas global aset.

Objek harus dimusnahkan saat tidak lagi diakses, termasuk saat command buffer pending. Parent hanya dapat dimusnahkan setelah children yang perlu dimusnahkan tidak ada lagi. Destructor C++ saja tidak memastikan queue selesai.

Valid Usage statements (VUID) menjelaskan kondisi tertentu pada call. Pelanggaran valid usage dapat menimbulkan perilaku tidak terdefinisi Vulkan; tidak selalu mengembalikan error code yang membantu.

Layer validasi membantu menemukan pelanggaran, tetapi absence laporan bukan pembuktian seluruh program benar.

## GEV09.08 — Result codes, device loss dan strategi diagnostik

`VkResult` mengomunikasikan keberhasilan, keadaan sementara, atau kegagalan tertentu. Tidak semua hasil nonzero merupakan error; beberapa fungsi mengembalikan status yang perlu diproses sesuai kontraknya.

Enumerasi dapat menghasilkan `VK_INCOMPLETE` bila array tidak cukup; implementasi robust memperbarui jumlah dan mengulang. Jangan menganggap dua call query count dan fill selalu stabil untuk semua enumerasi.

`VK_ERROR_DEVICE_LOST` berarti logical device lost tidak dapat dipulihkan menjadi sehat dengan reset sederhana. Child objects tetap mengikuti cleanup yang disyaratkan; data yang terdampak tidak boleh dianggap sah. Recreate device mungkin berhasil atau tidak tergantung physical device/platform.

Untuk debug, catat core version, driver/device name, fitur, extension, queue family, Result dan VUID. Hindari melaporkan penyebab fisik pasti dari satu error code.

## GEV09.09 — Model pemilihan device yang dapat diuji

Kita buat oracle CPU untuk pemilihan family. Ia tidak menjalankan loader. Tujuannya memastikan aturan aplikasi tepat sebelum menghubungkannya ke API nyata pada proyek akhir.

<!-- python-test: gev-device-selection -->
```python
def choose(devices, required, groupsize):
    for d in devices:
        if d["version"] < (1,0):
            continue
        if not required <= d["features"]:
            continue
        if groupsize > d["max_invoke"] or groupsize > d["max_x"]:
            continue
        for i, q in enumerate(d["families"]):
            if q["count"] >= 1 and "compute" in q["flags"]:
                return d["name"],i
    return None

a={"name":"A","version":(1,2),"features":{"f1"},
   "max_invoke":128,"max_x":32,
   "families":[{"count":1,"flags":{"compute"}}]}
b={"name":"B","version":(1,0),"features":{"f1","f2"},
   "max_invoke":128,"max_x":128,
   "families":[{"count":1,"flags":{"graphics"}},
               {"count":1,"flags":{"compute","transfer"}}]}
c={"name":"C","version":(1,3),"features":{"f1","f2"},
   "max_invoke":256,"max_x":128,
   "families":[{"count":0,"flags":{"compute"}}]}
assert choose([a,b],{"f1"},64)==("B",1)
assert choose([a,b],{"f1"},16)==("A",0)
assert choose([a,b],{"f2"},16)==("B",1)
assert choose([a,c],{"f1"},64) is None
assert choose([b],{"missing"},16) is None
assert choose([],set(),1) is None
print("device-selection: support/limits/queue guards")
```

Nama device dalam fixture bukan nama hardware. Kita memisahkan capability query, pemilihan, dan device creation karena masing-masing dapat gagal. Proyek akhir membuat real instance/device, memilih software CPU dan menguji compute/readback.

### Latihan

1. Apa beda Vulkan API dan driver?
2. Apa tugas loader dan layer?
3. Apa tujuan core version?
4. Apakah header terbaru cukup untuk memastikan dukungan runtime?
5. Apa itu instance?
6. Apa arti sType dan pNext?
7. Bedakan properties, limits dan features.
8. Apa beda supported dan enabled feature?
9. Device A max x=32 dan max invocation=128, local x=64. Valid?
10. Device B max x=128,y=128,invocation=128, local=16×16. Valid?
11. Apa beda compute dan present capability?
12. QueueCount=1, boleh meminta 2?
13. Apakah dedicated transfer selalu cepat?
14. Apa beda logical dan physical device?
15. Hancurkan queue sendiri?
16. Mengapa handle opaque tidak boleh dianggap pointer data?
17. Kapan resource yang dipakai command buffer pending boleh dihancurkan?
18. Apa peran VUID?
19. Apakah validation clean membuktikan benar universal?
20. Apa arti VK_INCOMPLETE pada enumerasi?
21. Apakah semua VkResult nonzero error?
22. Apa yang terjadi ketika device lost?
23. Pada fixture choose([c],set(),1), apa hasil?
24. Pada choose([b],{"f2"},64), apa hasil?
25. Sebutkan metadata yang perlu dicatat untuk bug Vulkan.

### Jawaban

1. API kontrak; driver implementasi.
2. Loader discovery/dispatch, layer intersepsi validasi atau fungsi lain.
3. Level core API.
4. Tidak.
5. Konteks aplikasi Vulkan.
6. Jenis struktur dan rantai struktur tambahan yang sah.
7. Identitas/batas/kemampuan opsional.
8. Didukung tersedia, enabled dinyatakan saat konfigurasi sesuai aturan.
9. Tidak karena batas x.
10. Tidak karena 256>128 invocation.
11. Compute menjalankan dispatch; present dinilai terhadap surface.
12. Tidak.
13. Tidak.
14. Logical adalah koneksi, feature dan antrean dipilih dari physical.
15. Tidak, lifecycle terkait device.
16. Representasi internal tidak ditentukan.
17. Setelah tidak lagi diakses, synchronization menjamin selesai.
18. Mengidentifikasi kondisi valid usage.
19. Tidak.
20. Hasil parsial karena kapasitas atau jumlah berubah sesuai kontrak fungsi.
21. Tidak, ada status non-error.
22. Pending/future execution bisa gagal; logical device lost tidak bisa di-reset sehat; tangani cleanup/recreate bila memungkinkan.
23. None karena queueCount 0.
24. B,1.
25. Device/driver/version, feature/extension, family, error/VUID, input dan langkah reproduksi.

### Evaluasi mandiri

E1. Buat matriks kebutuhan API dan fitur. E2. Pilih family untuk graphics, compute, present dengan pemeriksaan surface. E3. Rancang lifecycle instance→device→queue→resource. E4. Bedakan error code dan invalid usage. E5. Uji model capability dengan batas per-dimensi dan jumlah.

### Solusi

E1. Contoh compute core1.0, tanpa extension optional, local64, storage buffer dan host visible coherent memory; modern synchronization2 bukan kebutuhan fixture core. E2. Periksa flags dan query present; keluarga berbeda memungkinkan sharing/ownership protocol. E3. Buat parent lalu child, wait/sync, bersihkan resources lalu device lalu instance. E4. Feature tidak didukung dapat memberi error tertentu; VUID dilanggar dapat UB Vulkan dan validation laporan. E5. 64 > limit32 ditolak meski total128; family count0 ditolak.

**Kredit:** K54 Khronos Vulkan Docs v1.4.372 exact snapshot 52a587d618bb7be59f3ed023843ac813c65c2247, actual chapters fundamentals.adoc (host/device, execution, object lifetime, valid usage), initialization.adoc (instances, version, extensions), devsandqueues.adoc (physical device, device creation, queue family, loss). Sumber official [Vulkan specification](https://docs.vulkan.org/spec/latest/). Model pemilihan, contoh dan latihan asli.
