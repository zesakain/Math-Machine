# Bab 10.1 A — Resource, memori dan descriptor Vulkan

## GEV10.01 — Buffer, image, extent dan format

Buffer adalah wilayah byte logis. Image adalah resource dengan dimensi, format, mip level, array layer dan aspek yang tertentu. Usage flags menyatakan penggunaan yang akan didukung; fitur format dan properti perangkat perlu diperiksa.

Extent menyatakan dimensi image. Format menentukan representasi texel, termasuk ukuran blok pada format terkompresi. Contoh image 5×3 RGBA8 satu mip, satu layer, satu sample mempunyai payload texel nominal 60 byte. Itu bukan ukuran alokasi Vulkan: tiling, alignment dan implementasi dapat menambah ukuran.

Mip level pada image dua dimensi konvensional mengurangi tiap dimensi dengan pembagian bulat dan batas minimal satu. Untuk 9×5, level berikutnya 4×2, 2×1, 1×1.

## GEV10.02 — Memory type dan heap

Heap adalah kumpulan kapasitas memori perangkat yang dilaporkan. Memory type menjelaskan properti akses dan index heap yang terkait. Beberapa type dapat merujuk heap sama.

DEVICE_LOCAL tidak sama dengan HOST_VISIBLE. Suatu perangkat bisa menyediakan keduanya pada satu type, atau memisahkan type. Pilih type berdasarkan bit mask kompatibilitas resource serta property flags yang diperlukan.

Jika mask 0b1010 dan type 1 HOST_VISIBLE, type 3 DEVICE_LOCAL saja, type 1 kandidat upload mapping; type 0 tidak sah walau properti yang diinginkan tersedia.

## GEV10.03 — Memory requirements dan alignment

Setelah membuat resource, kueri memory requirements. Struktur memuat size, alignment dan memoryTypeBits. Alignment mengharuskan offset binding memenuhi kelipatan yang sesuai. Kebutuhan alokasi tidak selalu sama dengan logical size.

Untuk align A positif dan offset cursor x:

```math
\operatorname{alignUp}(x,A)=A\left\lceil x/A\right\rceil.
```

Contoh blok mulai 0; resource pertama membutuhkan 100 byte alignment 32, resource kedua 70 byte alignment 64. Offset pertama 0; offset kedua 128; total setidaknya 198 byte dari model dua alokasi, belum memperhitungkan syarat granularity dan dedicated allocation.

Pada ukuran integer mesin nyata, hindari overflow saat pembulatan.

## GEV10.04 — Allocation dan bind

Membuat VkBuffer/VkImage biasa belum mengasosiasikan memori. Layout umum non-sparse:

1. Buat resource dengan usage yang diperlukan.
2. Kueri requirements serta dedicated allocation requirements jika relevan.
3. Pilih type kompatibel, alokasikan VkDeviceMemory atau subalokasikan dari blok.
4. Bind resource ke offset yang sah sebelum penggunaan yang memerlukan binding.

Binding non-sparse biasa tidak dapat diubah selama umur resource. Disjoint multiplanar, sparse dan external memory mempunyai aturan khusus.

Buffer-image granularity dapat mengharuskan pemisahan resource tertentu dalam satu alokasi. Aliasing disengaja membutuhkan kontrak penggunaan dan sinkronisasi yang khusus; jangan hanya tumpang tindih offset karena dua resource jarang dipakai bersama.

## GEV10.05 — Host-visible, coherent dan noncoherent

HOST_VISIBLE berarti memori bisa di-map ke address space host. HOST_COHERENT menghapus kebutuhan operasi flush/invalidate eksplisit tertentu untuk visibilitas host/device domain, bukan kebutuhan sinkronisasi.

Untuk data noncoherent yang ditulis host, flush rentang yang sesuai sebelum operasi device yang membaca. Untuk device→host, tunggu sinkronisasi yang tepat dan invalidate range sebelum membaca.

nonCoherentAtomSize menetapkan granularitas range. Offset flush/invalidate harus merupakan kelipatan atom; size harus kelipatan atom atau berakhir pada ujung alokasi (atau aturan VK_WHOLE_SIZE yang berlaku). Range juga perlu berada dalam bagian mapped yang sah.

Contoh allocation 200, atom 64, perubahan byte [70,90): range [64,128). Perubahan [190,200): range [128,200), sah sebagai ujung allocation bila mapping mencakupnya. Perlu menghindari akses berkonflik pada atom yang sama meski logical byte yang disentuh terpisah.

## GEV10.06 — Staging upload dan readback

Staging buffer perantara memakai memory type yang dapat di-map. Alur upload ke buffer device-local:

1. Tulis staging, flush bila noncoherent.
2. Rekam copy dengan usage yang benar.
3. Pastikan submission dan dependency membuat hasil copy tersedia/visible untuk pembaca.
4. Tunggu completion yang tepat sebelum reuse atau destroy staging.

Readback berkebalikan: buat tujuan host-visible, copy hasil GPU, sinkronisasikan akses perangkat ke host, tunggu completion, invalidate bila diperlukan, baru baca. Mapping saja tidak menunggu GPU.

Pada unified memory mungkin tidak perlu staging dalam kasus tertentu, tetapi property, usage, dan dependency tetap harus sah. Jangan menggeneralisasi arsitektur.

## GEV10.07 — Subresource dan image layout

Subresource teridentifikasi oleh bagian aspek, mip level dan layer. Layout adalah keadaan penggunaan image subresource menurut kontrak, bukan format texel atau alamat CPU yang dijamin.

Satu image color dua mip dapat memiliki mip 0 dalam layout shader-read-only dan mip 1 sebagai transfer-destination jika penggunaan dan transisi sah. Depth/stencil memiliki pembatasan tambahan ketika separate layouts tidak didukung.

UNDEFINED sebagai oldLayout memberi izin membuang isi sebelumnya; bukan cara mempertahankan data. Transition yang mempertahankan isi harus sesuai layout aktual, range dan dependency.

## GEV10.08 — Image view dan sampler

Image view menentukan subset subresource serta interpretasi format/type yang kompatibel. View tidak menyalin texel. Shader dapat mengakses image melalui view yang sesuai dan descriptor.

Sampler menentukan kebijakan sampling, termasuk filter, address mode dan parameter mip LOD. Sampler bukan texture data. Fitur dan batas seperti anisotropy harus diperiksa sebelum mengaktifkan.

Contoh view mip 1–2 pada image 4 mip hanya mencakup dua level. Menghancurkan view tidak otomatis membebaskan image/memory. Semua objek tetap harus hidup selama penggunaan yang relevan.

## GEV10.09 — Descriptor layout, pool, set dan update

Descriptor menyediakan referensi shader ke buffer, image/view, sampler atau resource lain sesuai jenis descriptor. Descriptor set layout menentukan binding, type, count dan stage visibility. Pipeline layout memuat layout set dan push constant range.

Descriptor pool menyediakan kapasitas alokasi set dan descriptor per jenis. Descriptor set aktual dialokasikan dari pool dan di-update dengan resource yang sesuai. set=1,binding=2 pada SPIR-V harus cocok dengan layout slot 1 binding 2.

Misal dua set masing-masing membutuhkan satu uniform buffer dan tiga combined image sampler. Pool perlu maxSets minimal 2, jumlah uniform buffer minimal 2 dan sampler gabungan minimal 6 untuk kebutuhan itu, selain syarat/overhead yang berlaku.

Update descriptor biasa ketika sedang dipakai pending tidak bebas dilakukan; update-after-bind, partially bound, variable descriptor count mempunyai flag/fitur dan aturan spesifik. Jangan memperlakukan semuanya default.

## GEV10.10 — Masa hidup resource dan batas

Lifetime Vulkan dikelola eksplisit. Objek host handle yang dilepas tidak otomatis memberi waktu kepada GPU untuk menyelesaikan pekerjaan. Jaga memori, view, sampler, descriptor set dan resource tetap hidup selama perintah pending membutuhkannya.

Urutan contoh: tunggu completion yang sesuai, lepaskan descriptor/pool sesuai aturan, hancurkan view dan resource, lalu bebas memory allocation bila tak dipakai resource lain. Jangan melakukan free satu alokasi yang masih di-bind resource hidup yang dipakai.

Periksa maxMemoryAllocationCount, memory requirements, descriptor set limits, range/alignment buffer offset yang sesuai dan property device lain. Heap size bukan jaminan semua kapasitas tersedia untuk aplikasi.

### Laboratorium CPU: type bits, alokasi dan range cache

<!-- python-test: gev10-resource-model -->
```python
def align_up(x,a):
    assert x>=0 and a>0
    return ((x+a-1)//a)*a
def alloc(reqs):
    offsets=[]
    end=0
    for size,alignment in reqs:
        offset=align_up(end,alignment)
        offsets.append(offset)
        end=offset+size
    return offsets,end
assert alloc([(100,32),(70,64)])==([0,128],198)
for x in range(200):
    for a in (1,2,4,8,16,64):
        y=align_up(x,a)
        assert y>=x and y%a==0 and y-x<a
def candidate(mask,types,required):
    return [i for i,t in enumerate(types)
            if mask&(1<<i) and required<=t]
types=[{"host"},{"host"},{"local"},{"local"}]
assert candidate(0b1010,types,{"host"})==[1]
def atom_range(start,end,total,a):
    assert 0<=start<end<=total and a>0
    lo=(start//a)*a
    hi=min(total,align_up(end,a))
    assert lo%a==0 and ((hi-lo)%a==0 or hi==total)
    return lo,hi
assert atom_range(70,90,200,64)==(64,128)
assert atom_range(190,200,200,64)==(128,200)
def mips(w,h):
    assert w>0 and h>0
    out=[(w,h)]
    while w>1 or h>1:
        w,h=max(1,w//2),max(1,h//2)
        out.append((w,h))
    return out
assert mips(9,5)==[(9,5),(4,2),(2,1),(1,1)]
```

Model tidak mengalokasikan Vulkan memory atau mem-flush cache GPU. Ia menguji perhitungan interval pada asumsi mapping mencakup rentang tersebut; parameter aktual harus berasal dari perangkat.

### Rujukan

K54 Vulkan-Docs v1.4.372 commit 52a587d618bb7be59f3ed023843ac813c65c2247: [Resources](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/resources.adoc), Buffers, Images, Mip Level Sizing, Image Layouts/Views, Resource Memory Association, Buffer-Image Granularity; [Memory](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/memory.adoc), Device Memory Properties/Allocation, Host Access; [Descriptor Sets](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/descriptorsets.adoc), Layout, Allocation, Update, Binding; [Samplers](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/samplers.adoc). K55 actual Vulkan Guide [Memory Allocation](https://docs.vulkan.org/guide/latest/memory_allocation.html) dan [Synchronization Examples](https://docs.vulkan.org/guide/latest/synchronization_examples.html), bagian Transfer Dependencies (upload dan readback).

## Latihan

1. Buffer adalah resource apa?
2. Image 4×3 RGBA8 payload nominal?
3. Apakah payload nominal ukuran allocation?
4. Mip setelah 7×3?
5. Mip setelah 3×1?
6. Heap dan type identik?
7. Type host-visible pasti device-local?
8. Mask 0101 type kandidat?
9. Mask 0010 memilih type 0 dengan flags bagus?
10. AlignUp(65,64)?
11. AlignUp(64,64)?
12. Resource size 100 dan offset 0, selanjutnya align 32. Offset?
13. Mengapa requirements size dapat melebihi logical size?
14. Binding biasa boleh diubah kapan saja?
15. Dedicated allocation requirement wajib diabaikan jika suballocation?
16. Apa buffer-image granularity?
17. Aliasing offset otomatis legal jika jarang dipakai?
18. HOST_VISIBLE berarti apa?
19. HOST_COHERENT mengganti fence?
20. Flush dibutuhkan untuk arah mana?
21. Invalidate dibutuhkan untuk arah mana?
22. Atom 64, range [65,75). Flush?
23. Atom 64, total 180, [170,180). Range?
24. Apakah dua akses pada byte berbeda tetapi atom sama selalu aman?
25. Staging source perlu usage apa?
26. Readback selesai hanya dengan map?
27. Unified memory selalu perlu staging?
28. Layout ditentukan per seluruh image saja?
29. UNDEFINED mempertahankan isi?
30. View menyalin image data?
31. Sampler menyimpan texel?
32. View mip 2 dan count 2 mencakup?
33. Descriptor layout menentukan apa?
34. Set aktual dialokasikan dari?
35. 3 set masing-masing 2 UBO. Kapasitas UBO?
36. Update descriptor pending bebas?
37. Destroy image otomatis free memory?
38. Free memory saat GPU masih menggunakan resource?
39. Heap size menjamin budget aplikasi?
40. Apakah CPU test resource model mem-flush GPU?

## Evaluasi

1. Image 9×5 RGBA8, nominal mip chain seluruh level?
2. Mask 0b1100, type 2 host, type 3 local. Pilih mapped.
3. Resource 73 alignment 8, berikut 59 alignment 32, offset awal 0. Total?
4. Mengapa allocation/bind terpisah?
5. Atom 32,total 105, write [78,102). Range?
6. Tuliskan protokol upload.
7. Apa beda layout dan format?
8. 4 set masing-masing 2 UBO dan 5 image sampler. Pool minimum model?
9. Rancang lifetime aman setelah copy.
10. Mengapa passing model interval tidak berarti driver valid?

## Kunci latihan

1. Wilayah byte logis.
2. 48 byte.
3. Tidak.
4. 3×1.
5. 1×1.
6. Tidak; type properti dan heap index.
7. Tidak.
8. 0 dan 2.
9. Tidak.
10. 128.
11. 64.
12. 128.
13. Layout/alignment implementasi.
14. Tidak.
15. Tidak.
16. Aturan pemisahan resource terkait dalam allocation.
17. Tidak.
18. Bisa di-map ke host address space.
19. Tidak.
20. Host write ke device untuk noncoherent.
21. Device write ke host read noncoherent.
22. [64,128) jika mapped dan allocation cukup.
23. [128,180).
24. Tidak.
25. Transfer source pada copy yang sesuai.
26. Tidak, dependency/completion dan invalidate bila perlu.
27. Tidak.
28. Tidak, per subresource dengan pengecualian.
29. Tidak dijamin.
30. Tidak.
31. Tidak.
32. Mip 2 dan 3.
33. Binding,type,count,stage dan flags sesuai kontrak.
34. Descriptor pool.
35. Minimal 6 untuk kebutuhan itu.
36. Tidak, aturan fitur khusus.
37. Tidak.
38. Tidak sah.
39. Tidak.
40. Tidak.

## Kunci evaluasi

1. (45+8+2+1)×4=224 byte nominal, bukan allocation.
2. Type 2.
3. 0,96; total 155.
4. Resource virtual dibuat, memory dipilih berdasarkan requirements lalu diasosiasikan.
5. [64,105) dengan pengecualian akhir allocation.
6. Map/tulis/flush, submit copy, dependency ke pemakai, completion sebelum reuse staging.
7. Layout keadaan penggunaan subresource, format representasi texel.
8. 4 set,8 UBO,20 combined image sampler.
9. Tunggu completion, pertahankan resource/descriptor selama pemakaian, baru destroy/free.
10. Tidak menguji feature, limits, actual requirements, synchronization, API validity atau hardware.
