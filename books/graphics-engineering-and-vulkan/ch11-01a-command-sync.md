# Bab 11.1 A — Command Vulkan dan sinkronisasi yang dapat diaudit

## GEV11.01 — Command pool, buffer dan lifecycle

Command pool mengelola penyimpanan command buffer dan terkait queue family tertentu. Command buffer merekam rangkaian perintah. State mencakup initial, recording, executable, pending dan invalid. Perintah vkCmd* direkam pada state recording.

Alur biasa: allocate → begin → record → end → submit → completion. Pending tidak boleh di-reset atau dibebaskan. Reset pool memengaruhi seluruh buffer terkait; pastikan semua penggunaan pending selesai. Individual reset perlu flag pool dan prasyarat yang tepat.

ONE_TIME_SUBMIT menyebabkan command buffer keluar dari pending ke invalid ketika eksekusi selesai; SIMULTANEOUS_USE mengizinkan penggunaan pending tertentu sesuai aturan, bukan izin reset. Pool juga membutuhkan external synchronization saat akses host yang terkait.

## GEV11.02 — Queue submit dan fence

Queue adalah antarmuka pengajuan kerja. vkQueueSubmit2 memakai informasi wait semaphore, command buffer dan signal semaphore. Fence submission memberi host sarana menunggu completion yang dicakup.

Fence signaled berarti kondisi completion yang dijanjikan fence terpenuhi; bukan otomatis seluruh perangkat idle. Tunggu fence sebelum me-reuse payload host atau command buffer yang masih dipakai submission itu.

Fence perlu berada pada keadaan yang sah sebelum submission. Reset setelah wait dan sebelum submit baru hanya jika memang ada submission yang akan memberi signal. Bila jalur keluar dini setelah reset tanpa submission, frame berikutnya dapat menunggu fence yang tidak pernah disignal.

## GEV11.03 — Execution dependency dan memory dependency

Execution dependency mengatur hubungan eksekusi dua scope operasi. Memory dependency juga mengatur availability dan visibility akses memori pada scope relevan.

RAW (*read after write*): pembaca membutuhkan hasil writer. Perlu pengurutan eksekusi serta ketersediaan/visibilitas penulisan. WAR (*write after read*): penulis harus menunggu pembaca; execution dependency dapat cukup pada hazard murni ini. WAW (*write after write*): urutan penulisan yang berkonflik, umumnya memerlukan memory dependency yang tepat.

Jangan menyamakan submission order dengan bukti bahwa semua akses selesai dan visible. Queue yang sama pun membutuhkan dependency antara akses berkonflik bila tidak ada jaminan implisit yang relevan.

## GEV11.04 — Pipeline stages dan access masks

Stage mask memilih scope operasi pipeline. Access mask memilih jenis akses memori yang dicakup. Keduanya harus sepadan dengan operasi sumber dan tujuan serta queue yang mendukung tahap tersebut.

Contoh compute shader menulis storage buffer lalu compute berikutnya membaca:

```text
srcStageMask = COMPUTE_SHADER
srcAccessMask = SHADER_WRITE
dstStageMask = COMPUTE_SHADER
dstAccessMask = SHADER_READ
```

Contoh compute menulis buffer indeks, lalu draw membaca sebagai index buffer: destination stage INDEX_INPUT dan access INDEX_READ dalam model synchronization2. Jangan memilih FRAGMENT_SHADER hanya karena operasi draw akhirnya merender fragmen.

Scope yang terlalu lebar dapat menghilangkan overlap yang sah; terlalu sempit dapat gagal mencakup hazard. Pilih berdasarkan operasi konkret.

## GEV11.05 — Image layout transition

Layout transition mengubah layout image pada subresource range tertentu melalui dependency yang sah. Transition dapat mengakses memori image; write yang perlu dipertahankan harus available sebelum transition.

Contoh upload image: setelah transfer writes, ubah TRANSFER_DST_OPTIMAL ke SHADER_READ_ONLY_OPTIMAL untuk sampling fragment. Barrier yang sesuai mencakup transfer write sebagai sumber, fragment shader sampled read sebagai tujuan, old/new layout dan range aspek/mip/layer yang benar.

UNDEFINED sebagai old layout dapat membuang isi. Ini cocok saat tidak membutuhkan data lama; bukan jalan pintas untuk membuat data lama visible. Layout bukan pengganti dependency.

## GEV11.06 — Semaphore binary dan timeline

Semaphore menghubungkan pekerjaan antar submission atau queue. Binary semaphore memiliki protokol signal dan wait konsumtif; jangan signal lagi sebelum state penggunaan mengizinkan. Ia tidak membawa hitungan bebas.

Timeline semaphore mempunyai counter uint64 dan operasi wait/signal dengan nilai. Signal harus mengikuti kontrak peningkatan nilai; wait dapat terpenuhi jika counter telah mencapai nilai target atau lebih besar. Satu counter bisa mengungkap milestone pekerjaan, tetapi nilai counter tidak otomatis membuat setiap resource aman kecuali dependency scope mendukungnya.

Fence terutama digunakan host untuk completion submission. Semaphore terutama koordinasi antar operasi device, meskipun timeline punya operasi host juga. Binary semaphore masih dipakai pada banyak kontrak swapchain acquire/present.

## GEV11.07 — Barrier2 dan synchronization2

Synchronization2 menjadi core Vulkan 1.3; pada versi sebelumnya extension dan feature yang relevan perlu tersedia/diaktifkan. Periksa feature synchronization2 dan API version.

vkCmdPipelineBarrier2 menerima VkDependencyInfo dengan beberapa barrier. MemoryBarrier2 mendeskripsikan scope global; BufferMemoryBarrier2 range buffer/ownership; ImageMemoryBarrier2 subresource, layout dan ownership.

Illustrasi field synchronization2 untuk compute→compute RAW (potongan deskriptif, bukan program Vulkan lengkap):

```text
VkMemoryBarrier2:
  srcStageMask = VK_PIPELINE_STAGE_2_COMPUTE_SHADER_BIT
  srcAccessMask = VK_ACCESS_2_SHADER_WRITE_BIT
  dstStageMask = VK_PIPELINE_STAGE_2_COMPUTE_SHADER_BIT
  dstAccessMask = VK_ACCESS_2_SHADER_READ_BIT
VkDependencyInfo:
  memoryBarrierCount = 1
  pMemoryBarriers = &barrier
vkCmdPipelineBarrier2(commandBuffer, &dependency)
```

Inisialisasi sType dan field lain serta prasyarat recording tidak ditampilkan. Barrier ini tepat hanya untuk operasi yang terlingkup dan tidak menjamin sinkronisasi queue lain secara otomatis.

## GEV11.08 — Queue family ownership

Resource EXCLUSIVE umumnya dimiliki satu queue family pada satu waktu. Transfer penggunaan ke family berbeda memerlukan release/acquire ownership transfer dengan parameter yang cocok, plus mekanisme synchronization yang mengatur dependency antar queue.

Contoh transfer family 1 mengisi buffer, graphics family 3 mengonsumsinya. Lakukan release pada queue family 1, koordinasikan semaphore, acquire pada queue family 3 dengan index family/range resource yang sesuai. Scope release/acquire mempunyai aturan khusus; jangan hanya menyalin barrier biasa tanpa menilai semantics ownership.

Jika queue berbeda tetapi family sama, tidak perlu ownership transfer antarfamily; sinkronisasi antar queue tetap diperlukan. CONCURRENT untuk family yang ditentukan dapat menghindari transfer kepemilikan internal tersebut, bukan menghilangkan hazard.

## GEV11.09 — Frame in flight dan aturan reuse

Frame in flight berarti lebih dari satu rangkaian pekerjaan frame belum selesai. Resource per-slot, misalnya command buffer, upload slice dan descriptor yang dapat berubah, harus memiliki bukti bahwa penggunaan sebelumnya selesai.

Untuk dua slot, frame k memakai slot k mod 2. Sebelum memulai slot itu, tunggu completion terakhir slot. Namun image swapchain yang diperoleh tidak harus sama index slot. Semaphore yang dipakai present perlu lifecycle yang benar; fence submit render tidak otomatis membuktikan present engine sudah selesai memakai wait semaphore. Jadikan reuse terkait present image/kontrak completion yang tepat.

Lebih banyak slot dapat memberi overlap, dengan biaya alokasi dan kemungkinan latency tambahan. Jangan menebak bahwa dua atau tiga slot selalu optimal.

## GEV11.10 — Hazard, validator dan pembuktian

Audit resource dengan daftar akses. Untuk setiap pasangan berkonflik pada rentang/subresource yang beririsan, periksa ordering, availability/visibility, layout, ownership dan lifetime. Barrier satu lokasi tidak otomatis mencakup semua resource lain.

Validation layers dapat menemukan banyak kesalahan, synchronization validation memperluas deteksi hazard yang dimodelkan. Ia tidak membuktikan seluruh penggunaan shader bebas race, seluruh algoritme benar, atau semua kondisi driver/perangkat akan identik.

Laboratorium CPU berikut memodelkan range hazard dan state sederhana. Ia tidak mengimplementasikan Vulkan memory model lengkap, scopes transitif, semaphore aktual, atau layout ownership transfer. Dependency diberikan sebagai bukti model untuk satu pasangan operasi.

<!-- python-test: gev11-sync-model -->
```python
def overlap(a,b):
    return max(a[0],b[0])<min(a[1],b[1])
def hazard(first,second):
    r1,mode1=first
    r2,mode2=second
    if not overlap(r1,r2) or mode1==mode2=="R":
        return None
    return mode2+"A"+mode1
assert hazard(((0,8),"W"),((4,12),"R"))=="RAW"
assert hazard(((0,8),"R"),((4,12),"W"))=="WAR"
assert hazard(((0,8),"W"),((4,12),"W"))=="WAW"
assert hazard(((0,8),"W"),((8,12),"W")) is None
def safe(first,second,execution,memory):
    kind=hazard(first,second)
    if kind is None:
        return True
    return execution and (memory or kind=="WAR")
assert not safe(((0,8),"W"),((4,12),"R"),True,False)
assert safe(((0,8),"R"),((4,12),"W"),True,False)
assert safe(((0,8),"W"),((4,12),"R"),True,True)
class Command:
    def __init__(self):
        self.state="initial"
    def step(self,op):
        routes={("initial","begin"):"recording",
                ("recording","end"):"executable",
                ("executable","submit"):"pending",
                ("pending","complete"):"executable",
                ("executable","reset"):"initial"}
        if (self.state,op) not in routes:
            raise ValueError("invalid lifecycle in model")
        self.state=routes[self.state,op]
c=Command()
for op in ("begin","end","submit"):
    c.step(op)
try:
    c.step("reset")
except ValueError:
    pass
else:
    raise AssertionError("pending reset")
c.step("complete")
c.step("reset")
assert c.state=="initial"
# Two-slot reuse: completion flags are independent of index.
slots=[False,False]
def start(k):
    i=k%2
    if slots[i]:
        raise ValueError("pending slot")
    slots[i]=True
    return i
assert start(0)==0 and start(1)==1
try:
    start(2)
except ValueError:
    pass
else:
    raise AssertionError("slot reused early")
slots[0]=False
assert start(2)==0
```

### Rujukan

K54 Vulkan-Docs v1.4.372 commit 52a587d618bb7be59f3ed023843ac813c65c2247: [Command Buffers](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/cmdbuffers.adoc), Lifecycle, Command Pools, Recording/Submission; [Devices and Queues](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/devsandqueues.adoc), Queue Family and Queue Submission; [Synchronization](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/synchronization.adoc), Execution and Memory Dependencies, Image Layout Transitions, Pipeline Stages/Access Types, Fences, Semaphores, Pipeline/Memory Barriers dan Queue Family Ownership Transfer. K55 actual Vulkan Guide [Synchronization Examples](https://docs.vulkan.org/guide/latest/synchronization_examples.html), Compute to Compute/Graphics, Transfer dan interactions with semaphores; [Queues](https://docs.vulkan.org/guide/latest/queues.html). Model CPU bukan bukti runtime Vulkan.

## Latihan

1. Command pool terkait apa?
2. State awal buffer setelah allocate?
3. Perintah vkCmd* saat state apa?
4. Setelah end sukses?
5. Reset pending boleh?
6. ONE_TIME_SUBMIT selesai menjadi?
7. Fence submission berarti seluruh device idle?
8. Reset fence sebelum submit yang ternyata tidak dilakukan. Risiko?
9. Apa execution dependency?
10. Apa memory dependency tambahkan?
11. W lalu R pada range sama?
12. R lalu W?
13. W lalu W?
14. R/R pada range sama hazard mutasi?
15. RAW hanya execution cukup?
16. WAR murni execution dependency dapat cukup?
17. Stage mask memilih apa?
18. Access mask memilih apa?
19. Compute menulis storage, compute baca. Sumber access?
20. Buffer indeks dibaca draw. Stage tujuan synchronization2?
21. Layout transition sekadar metadata host?
22. UNDEFINED mempertahankan isi lama?
23. Transition harus tentukan range?
24. Binary semaphore counter bebas?
25. Timeline wait nilai 10, counter 12. Terpenuhi?
26. Timeline mencapai 12 otomatis resource lain semua visible?
27. Fence digunakan terutama untuk siapa?
28. Present selalu menerima timeline semaphore?
29. Barrier2 tersedia core mulai?
30. MemoryBarrier2 scope resource apa?
31. ImageMemoryBarrier2 memuat apa selain scope?
32. Queue family 2→3 exclusive perlu?
33. Dua queue family sama perlu transfer family?
34. CONCURRENT menghapus hazard?
35. 2 slot frame k=7 memakai slot?
36. Slot 0 masih pending, frame 2 boleh reset?
37. Swapchain image index selalu sama frame slot?
38. Fence render membuktikan present selesai menggunakan semaphore?
39. Apakah validation clean membuktikan shader bebas race?
40. Apa batas CPU fixture?

## Evaluasi

1. Urutan state command buffer normal hingga dapat reset.
2. Range [0,16) write lalu [12,20) read. Hazard?
3. Range [0,16) read lalu [16,20) write. Hazard overlap?
4. Jelaskan staging hasil transfer→fragment sampled image.
5. Beda timeline wait dengan binary wait.
6. Mengapa barrier salah stage gagal?
7. Rancang transfer family 5→2.
8. Frame slot dan image index beda. Apa yang harus dilacak?
9. Sebutkan lima audit resource.
10. Mengapa validation dan uji visual belum cukup?

## Kunci latihan

1. Queue family.
2. Initial.
3. Recording.
4. Executable.
5. Tidak.
6. Invalid dalam lifecycle itu.
7. Tidak.
8. Wait berikutnya bisa menunggu signal yang tak terjadi.
9. Hubungan happens-before antar scope operasi.
10. Availability dan visibility yang relevan.
11. RAW.
12. WAR.
13. WAW.
14. Tidak.
15. Tidak pada model data producer/consumer.
16. Ya.
17. Scope tahapan pipeline.
18. Jenis akses memori.
19. SHADER_WRITE.
20. INDEX_INPUT.
21. Tidak, dapat mengakses memory.
22. Tidak dijamin.
23. Ya.
24. Tidak.
25. Ya menurut syarat nilai.
26. Tidak.
27. Host.
28. Tidak; banyak kontrak acquire/present binary.
29. Vulkan 1.3, perlu feature sesuai.
30. Global pada scope operasi/memory yang dipilih.
31. Subresource range, old/new layout, ownership terkait.
32. Ownership transfer release/acquire + dependency.
33. Tidak, tetap bisa perlu sinkronisasi.
34. Tidak.
35. 1.
36. Tidak.
37. Tidak.
38. Tidak secara umum.
39. Tidak.
40. Range hazard dan lifecycle model, bukan API/hardware.

## Kunci evaluasi

1. Initial→recording→executable→pending→completion (executable biasa)→reset initial, sesuai prasyarat.
2. RAW overlap [12,16); execution dan memory dependency sesuai.
3. Tidak karena interval setengah terbuka tidak beririsan.
4. Transfer write scope sumber, fragment shader sampled read tujuan, range dan transition layout yang sesuai.
5. Timeline menunggu nilai counter, binary memakai protokol state signal/wait.
6. Operasi aktual di luar scope tidak diliputi dependency.
7. Release sumber dengan parameter resource/range/family, semaphore dependency, acquire tujuan yang cocok.
8. Completion penggunaan resource per slot dan lifecycle per image/present semaphore secara terpisah.
9. Ordering, memory availability/visibility, layout, ownership, lifetime ditambah scope/range.
10. Coverage terbatas, race timing/driver berbeda dan shader correctness memerlukan bukti/tes tambahan.
