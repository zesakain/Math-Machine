# Bab 13.1 A — Window system dan frame lifecycle

Vulkan dapat menghitung tanpa window. Untuk menampilkan gambar ke layar, kita memakai Window System Integration (WSI), suatu keluarga extension yang menghubungkan API dengan sistem window.

## GEV13.01 — Platform surface dan capabilities

*Surface* berarti permukaan. VkSurfaceKHR adalah handle abstrak bagi target presentasi yang berasal dari objek platform. Pada Win32, Wayland, atau Android, proses pembuatan berbeda. Buat instance dengan extension instance yang diperlukan, gunakan library window atau API native yang sesuai, kemudian buat surface.

Surface bukan image yang dapat langsung di-render. Surface menentukan target presentasi dan menjadi input query pada physical device. VK_KHR_swapchain adalah extension device yang perlu diaktifkan untuk jalur presentasi standar.

Langkah query:

1. Periksa platform extension dan VK_KHR_surface pada instance.
2. Buat surface dari window yang hidup.
3. Periksa vkGetPhysicalDeviceSurfaceSupportKHR pada setiap queue family yang dipertimbangkan.
4. Query capabilities, format pairs, dan present modes.
5. Pilih physical device dan buat logical device dengan extension serta queue yang dibutuhkan.

Capabilities mencakup jumlah image minimum/maksimum, extent, image usage, transform dan composite alpha. Nilai query dapat berubah ketika window berubah. Jangan menyimpan asumsi dari GPU lain.

**Epistemologi.** Daftar extension menunjukkan dukungan yang dilaporkan, bukan bukti bahwa swapchain tertentu berhasil dibuat; parameter dan hasil call masih harus dicek.

## GEV13.02 — Swapchain formats, color space dan present modes

*Swap chain* adalah koleksi image presentable yang dikelola melalui pertukaran akses aplikasi dengan presentation engine. Format menyatakan representasi data image, sementara colorSpace menyatakan interpretasi warna untuk presentasi. Pilih pasangan format/colorSpace yang dilaporkan surface, bukan dua nilai independen.

Contoh umum, bukan jaminan: B8G8R8A8_SRGB bersama SRGB_NONLINEAR_KHR. sRGB format mengatur interpretasi dan konversi komponen RGB melalui operasi yang sesuai; color space presentasi mengatur target interpretasi tampilan. Salah satu bukan pengganti yang lain. HDR membutuhkan pasangan format/color space, platform dan output serta pipeline tone-mapping yang benar.

Present mode mengatur perilaku pengajuan image kepada presentation engine:

- FIFO: antrian presentasi mengikuti refresh vertikal; mode ini didukung untuk jalur swapchain standard.
- MAILBOX: pending presentation dapat diganti oleh image baru, sehingga image yang lama mungkin tidak ditampilkan.
- IMMEDIATE: presentasi tidak menunggu vertical blank dengan cara yang sama; tearing dapat terjadi.
- FIFO_RELAXED: dapat mengizinkan tearing pada keadaan refresh tertentu.

Pilih mode berdasarkan daftar aktual dan tujuan aplikasi. FIFO merupakan fallback yang wajar untuk presentasi konvensional, bukan janji latency rendah. Jumlah image, compositor dan timing input berpengaruh. Jangan menyimpulkan satu mode pasti menghasilkan FPS tertentu.

## GEV13.03 — Image count dan extent

Jumlah minimum image ditentukan minImageCount. maxImageCount = 0 berarti tidak memiliki batas maksimum eksplisit dari field itu, bukan berarti tidak boleh membuat image. Memori dan resource lain masih membatasi.

Kebijakan contoh: pilih minImageCount+1, batasi bila maxImageCount bukan nol. Setelah vkCreateSwapchainKHR, panggil vkGetSwapchainImagesKHR untuk jumlah aktual dan handles; hasil aktual dapat lebih banyak dari jumlah minimum yang diminta. Jangan menghancurkan VkImage swapchain dengan vkDestroyImage; image dimiliki swapchain. Hancurkan image view buatan aplikasi pada waktu yang benar.

Extent adalah lebar dan tinggi. Bila currentExtent tidak memakai sentinel, gunakan extent yang disediakan. Bila sentinel, pilih ukuran framebuffer dalam pixel dan clamp pada min/max extent. Ukuran window logical bukan selalu ukuran framebuffer. Jika minimization menghasilkan nol, tunda creation sampai ukuran valid; jangan clamp nol menjadi image kecil lalu menganggap window pulih.

<!-- python-test: gev13-swapchain-policy-model -->
```python
def count(lo, hi):
    want = lo + 1
    return min(want,hi) if hi else want
assert count(2,0)==3
assert count(2,2)==2
assert count(3,4)==4
def extent(w,h,lo,hi):
    if w==0 or h==0:
        return None
    return (min(max(w,lo[0]),hi[0]),min(max(h,lo[1]),hi[1]))
assert extent(0,720,(16,16),(1600,900)) is None
assert extent(1920,30,(64,64),(1600,900))==(1600,64)
```

Model ini hanya kebijakan sentinel extent dan input capability sah; bukan query WSI nyata.

## GEV13.04 — Acquire synchronization

*Acquire* berarti memperoleh akses. vkAcquireNextImageKHR memberikan index image yang dapat diperoleh. Success atau SUBOPTIMAL berarti image diperoleh, dengan synchronization yang harus dihormati. Timeout dan NOT_READY bukan keberhasilan. OUT_OF_DATE tidak menghasilkan image baru yang dapat digunakan jalur draw normal.

Acquisition dapat signal binary semaphore atau fence yang ditentukan. Index yang dikembalikan bukan izin bagi GPU untuk langsung menulis tanpa menunggu signal yang sesuai. Gunakan acquire semaphore sebagai wait pada submit pertama yang mengakses image menurut stage scope yang tepat. Jika penggunaan pertama ialah transfer, jangan secara buta memilih COLOR_ATTACHMENT_OUTPUT.

Semaphores dan fences berbeda: fence memungkinkan host menunggu penyelesaian yang disinyalkan, binary semaphore dipakai untuk sinkronisasi operasi device/WSI. Acquire semaphore harus memenuhi syarat unsignaled dan tidak memiliki operasi pending yang dilarang. Jangan reset atau recycle sambil masih digunakan.

## GEV13.05 — Submit dan present sequence

Frame index adalah index resource aplikasi yang dipakai bergantian. Image index berasal dari acquire. Kedua index tidak harus sama.

Alur ilustratif steady-state untuk satu graphics/present family:

1. Wait fence slot frame sebelum reuse command buffer dan resource frame itu.
2. Acquire image dengan semaphore milik slot frame.
3. Tangani result sebelum reset fence.
4. Record command yang menggunakan image yang diperoleh, dengan transition yang legal.
5. Reset fence hanya bila submit yang akan signal benar-benar disiapkan.
6. Submit dengan wait acquire, signal render-finished binary semaphore milik image, signal fence slot.
7. Present image index dengan wait render-finished semaphore.
8. Tangani present result; lanjutkan slot frame jika lifecycle valid.

Jika command recording/submit gagal setelah reset, jangan lanjut menunggu fence yang tidak akan disignal. Tangani kegagalan melalui state machine yang jelas; device loss bukan status frame biasa.

Untuk present, image harus berada di layout yang diterima, lazimnya PRESENT_SRC_KHR. Present wait semaphore mengurutkan present terhadap work sebelum signal, tetapi bukan sinyal balik bahwa present selesai pada host.

## GEV13.06 — Per-frame versus per-image semaphore reuse hazards

Per-frame fence menunjukkan submit frame tersebut selesai; ia tidak membuktikan vkQueuePresentKHR selesai menggunakan wait semaphore. Present queue dapat berjalan dengan lifecycle yang berbeda dari graphics submit.

Solusi sederhana dari Vulkan Guide: satu render-finished semaphore per swapchain image, bukan per slot frame. Ketika image index itu diperoleh lagi dan acquire signal ditunggu, prior presentation yang terkait telah menyelesaikan penggunaan semaphore sebelumnya. Baru gunakan semaphore per-image untuk signal submit baru. Acquired image index saja, sebelum menunggu signal, belum cukup.

Misal 2 frame slots dan 3 swapchain images:

- Frame 0 memperoleh image 2; signal R2 dan present menunggu R2.
- Frame 1 memperoleh image 0; signal R0.
- Slot frame 0 selesai; dapat reuse resource frame slot 0, tetapi jangan otomatis reuse R2.
- Slot frame 0 memperoleh image 1; gunakan R1.
- Setelah image 2 diperoleh lagi serta acquire synchronization selesai, R2 dapat digunakan sesuai aturan.

<!-- python-test: gev13-semaphore-index-model -->
```python
schedule=[(0,2),(1,0),(0,1),(1,2)]
assert [slot for slot,image in schedule]==[0,1,0,1]
assert [image for slot,image in schedule]==[2,0,1,2]
# Model: image 2 remains pending after first graphics fence.
pending={2}
frame_fence_done=True
assert frame_fence_done and 2 in pending
assert 1 not in pending
# Complete reacquire wait for image 2 (abstract event, not actual Vulkan).
pending.remove(2)
assert 2 not in pending
```

Extension swapchain maintenance menyediakan mekanisme present fence jika tersedia/diaktifkan dengan kontrak yang tepat; pendekatan lifecycle dapat memakai itu. Tidak semua platform memilikinya.

## GEV13.07 — OUT_OF_DATE, SUBOPTIMAL, recreate dan minimized

SUBOPTIMAL menandakan swapchain masih dapat digunakan untuk presentasi tetapi tidak lagi cocok optimal dengan surface. OUT_OF_DATE menandakan swapchain tidak lagi cocok dan harus diganti sebelum jalur normal berjalan. Bedakan acquire result dari present result. Pada SUBOPTIMAL dari acquire, image sudah diperoleh; selesaikan lifecycle synchronization sesuai aturan sebelum recreate.

Recreation bukan hanya mengganti width/height. Query ulang capabilities dan pilih format/mode/extent. Buat swapchain baru, views, depth attachments, framebuffer bila diperlukan, per-image synchronization resources, dan ubah pipeline bila interface attachment format berubah. Dynamic viewport menghindari sebagian recreation pipeline saja.

oldSwapchain dapat dipakai untuk creation replacement sesuai kontrak retirement; jangan menganggap oldSwapchain otomatis membuat resource lama aman dihancurkan. Bahkan creation baru yang gagal dapat memiliki implikasi retirement terhadap swapchain lama; selalu periksa aturan serta result.

Minimized: bila framebuffer nol, tunggu event resize atau kembali ke event loop. Jangan spin tanpa kebutuhan atau memanggil create dengan 0 width/height. Surface lost dan device lost perlu jalur recovery lebih luas.

<!-- python-test: gev13-acquire-result-model -->
```python
def acquire_action(status, extent_valid):
    if not extent_valid:
        return "wait-window"
    if status=="OUT_OF_DATE":
        return "recreate"
    if status=="SUBOPTIMAL":
        return "render-then-reconsider"
    if status=="SUCCESS":
        return "render"
    if status in ("TIMEOUT","NOT_READY"):
        return "retry-later"
    return "error-recovery"
assert acquire_action("OUT_OF_DATE",True)=="recreate"
assert acquire_action("SUBOPTIMAL",True)=="render-then-reconsider"
assert acquire_action("SUCCESS",False)=="wait-window"
assert acquire_action("DEVICE_LOST",True)=="error-recovery"
```

## GEV13.08 — Queue ownership dan surface present support

Queue family adalah kelompok queue dengan kemampuan tertentu. Graphics flag tidak otomatis menyatakan support present ke surface tertentu. Gunakan vkGetPhysicalDeviceSurfaceSupportKHR. Device dapat mempunyai graphics queue family G dan presentation family P yang berbeda.

Jika resource menggunakan concurrent sharing untuk G/P sesuai creation info, ownership family transfer tidak diperlukan antara family yang termasuk; synchronization akses/visibility tetap perlu. Pada exclusive sharing, ikuti aturan ownership transfer, termasuk release/acquire dan WSI-specific behavior untuk presentation. Jangan mengambil contoh satu family dan langsung menyalinnya pada konfigurasi terpisah. Queue ownership tidak sama dengan possession image hasil acquire.

Host synchronization untuk pemanggilan queue juga wajib: jangan submit/present bersamaan dari thread tanpa memenuhi externally synchronized object contract. Satu queue dapat memiliki fungsi yang berbeda, tetapi family dan support harus dipilih berdasarkan data aktual.

## GEV13.09 — Frame pacing dan teardown

Frame pacing berarti pengaturan jarak waktu antara frame yang ditampilkan atau diproses. FPS rata-rata 60 tidak menjamin setiap frame berjarak 16,67 ms. Untuk refresh 60 Hz ideal, interval periodik satu refresh adalah:

```math
T=1000/60\approx16.667\ \text{ms}.
```

Aplikasi dapat mempunyai CPU frame production, GPU render completion, submit, present request dan actual display yang berbeda. Timestamp GPU memberi informasi kerja device, tidak otomatis mengukur waktu pixel tampil. Present timing extension hanya bila didukung dan dipakai sesuai kontrak.

Teardown yang disiplin:

1. Berhenti menerima frame baru.
2. Pastikan pekerjaan yang menggunakan swapchain, views, framebuffer, depth resources, semaphore dan command buffers telah selesai menurut aturan.
3. Gunakan mekanisme completion yang sesuai termasuk present completion/retirement; core present tidak menyediakan fence completion langsung. Jangan menganggap fence submit cukup.
4. Hancurkan dependents sebelum parent resource, termasuk image view yang dibuat aplikasi.
5. Hancurkan swapchain dengan aturan pending presentation dan image usage yang terpenuhi.
6. Hancurkan device resources/device, surface setelah swapchain tidak diperlukan, kemudian instance dan window sesuai lifecycle platform.

Untuk contoh pendidikan, device idle dapat membantu mengosongkan submitted device work, tetapi lifecycle present wait semaphore dan retire swapchain membutuhkan perhatian WSI khusus. Gunakan extension present fence bila tersedia atau pendekatan retirement yang dibuktikan oleh Guide resmi, dan jangan use-after-destroy.

**Landasan pengetahuan.** Semua state machine di bab ini adalah model. WSI yang benar perlu validasi pada window, surface, physical device, driver dan platform aktual. Tidak ada eksekusi WSI dalam naskah ini.


## Latihan (45 soal)

1. Apa WSI?
2. Surface dapat langsung di-render?
3. Apakah semua graphics family mendukung present?
4. API query support surface?
5. Capabilities dapat berubah?
6. Format vs colorSpace?
7. FIFO atau MAILBOX tanpa query?
8. Apa potensi MAILBOX?
9. Apa risiko IMMEDIATE?
10. HDR hanya memilih format 10 bit?
11. min 2 max 0, kebijakan min+1?
12. min 2 max 2?
13. Jumlah actual selalu sama dengan request?
14. Window 0×0?
15. Sentinel extent: request 2000×800 max1600×900?
16. Siapa punya swapchain image?
17. Acquire index berarti langsung boleh GPU menulis?
18. TIMEOUT punya image siap?
19. SUBOPTIMAL dari acquire punya image?
20. Acquire semaphore biasanya binary atau timeline?
21. Frame index harus sama image index?
22. Kapan reset fence frame?
23. OUT_OF_DATE sebelum reset: mengapa penting?
24. Layout umum untuk present?
25. Present wait semaphore menunggu apa?
26. Frame fence membuktikan present selesai?
27. 3 image 2 slot: berapa semafor render-finished per-image?
28. Kapan boleh reuse per-image semafor?
29. Acquire index saja cukup?
30. Present maintenance extension selalu ada?
31. Apa OUT_OF_DATE?
32. Apa SUBOPTIMAL?
33. Apakah recreate hanya width/height?
34. oldSwapchain otomatis destroy aman?
35. Minimized spin-loop bagus?
36. Concurrent sharing menghapus synchronization?
37. Exclusive family berbeda perlu apa?
38. Present support sama dengan queue graphics flag?
39. Thread submit satu VkQueue perlu apa?
40. 60 Hz ideal interval?
41. FPS rata-rata memberi semua frame duration sama?
42. GPU timestamp mengukur photon?
43. Apakah actual present timing tersedia universal?
44. Teardown langkah awal?
45. Surface dihancurkan sebelum swapchain?

## Evaluasi (10 soal)

1. Surface min3 max0, viewport 1920×1080, max extent1600×900 sentinel: pilih count dan extent.
2. FIFO tersedia, MAILBOX tidak. Pilihan?
3. 2 slot, 4 images, acquire urutan 3,1,0,3. Tulis indeks render-finished.
4. Acquire OUT_OF_DATE setelah wait fence dan sebelum reset: tindakan?
5. Acquire SUBOPTIMAL: boleh abaikan image dan semaphore begitu saja?
6. Submit fence selesai tetapi present pending; reuse semaphore frame?
7. Graphics family A, present family B. Dua pilihan sharing?
8. Extent nol dan format lama mungkin berubah. Langkah?
9. Frame time 10,10,30 ms: rata-rata FPS dari total?
10. Apa hasil yang dibuktikan CPU fixture?

## Kunci latihan

1. Window System Integration.
2. Tidak.
3. Tidak.
4. vkGetPhysicalDeviceSurfaceSupportKHR.
5. Ya.
6. Representasi image dan interpretasi presentasi.
7. FIFO fallback standar; mode lain perlu query.
8. Pending image dapat diganti.
9. Tearing.
10. Tidak, pasangan color space dan pipeline/display harus cocok.
11. 3.
12. 2.
13. Tidak.
14. Tunda recreation.
15. 1600×800 bila min tidak mengubah.
16. Swapchain.
17. Tidak, tunggu acquire synchronization.
18. Tidak.
19. Ya.
20. Binary.
21. Tidak.
22. Setelah acquire/result valid dan submit disiapkan.
23. Mencegah fence reset tanpa submit signal.
24. PRESENT_SRC_KHR.
25. Signal work yang mendahului present.
26. Tidak.
27. 3.
28. Setelah acquire image sama dan menunggu acquire signal sesuai kontrak.
29. Tidak.
30. Tidak.
31. Swapchain tak lagi kompatibel.
32. Masih dapat dipakai, kondisi tidak optimal.
33. Tidak.
34. Tidak.
35. Tidak; tunggu event atau proses event loop.
36. Tidak.
37. Ownership transfer sesuai aturan dan synchronization.
38. Tidak.
39. Penuhi external host synchronization.
40. Sekitar 16,667 ms.
41. Tidak.
42. Tidak.
43. Tidak.
44. Hentikan submission/frame baru.
45. Tidak, penuhi dependency/lifetime.

## Kunci evaluasi

1. 4 image minimum request, 1600×900.
2. FIFO; tidak memaksa unsupported mode.
3. 3,1,0,3; slot frame 0,1,0,1 bukan resource present index.
4. Jangan reset; recreate setelah memenuhi retirement/lifetime.
5. Tidak; tangani lifecycle image yang sudah diperoleh, rend atau release sesuai kontrak, lalu recreate.
6. Tidak untuk semaphore render-finished yang masih mungkin dipakai present.
7. Concurrent sesuai family list + sync; exclusive dengan ownership transfer + sync.
8. Tunggu extent valid, query ulang capabilities/format, recreate resource sesuai perubahan.
9. 3 frame/0,05 s=60 FPS, tetapi pacing tidak rata.
10. Kebijakan dan contoh state transition saja; bukan Vulkan WSI runtime atau latency.

## Kredit dan batas sumber

- K54: [Vulkan Docs v1.4.372 pinned](https://github.com/KhronosGroup/Vulkan-Docs/tree/52a587d618bb7be59f3ed023843ac813c65c2247/chapters), VK_KHR_surface/wsi.adoc (WSI Platform, WSI Surface, Querying for WSI Support, capabilities, vkCreateSwapchainKHR, vkAcquireNextImageKHR, vkQueuePresentKHR), synchronization.adoc (Fences, Semaphores, Queue Family Ownership Transfer), resources.adoc dan devsandqueues.adoc.
- K55 Guide: [Swapchain Semaphore Reuse](https://docs.vulkan.org/guide/latest/swapchain_semaphore_reuse.html), problem dan solution, khususnya per-image reuse setelah acquire wait. Panduan bergerak dan extension harus diverifikasi pada device target.
- Semua model dan pertanyaan asli; tidak ada window, device, present, GPU timestamp atau frame-pacing nyata dalam naskah.
