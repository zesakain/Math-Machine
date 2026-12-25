# Bab 2.1 A — Vulkan Loader, ICD dan dispatch lintas driver

Aplikasi Vulkan memanggil fungsi dengan nama standar, tetapi komputer dapat mempunyai dua GPU, driver software, dan layer diagnostik sekaligus. Siapa memilih fungsi yang benar? Bab ini memisahkan API publik, loader, layer, dan driver. Kita tidak memasang driver atau mengubah konfigurasi sistem; fixture hanya memodelkan identitas dan routing di CPU.

## MDE02.01 — Batas loader, layer dan ICD

Loader berarti komponen yang memuat. Dalam Vulkan desktop, loader menjadi perantara antara aplikasi dan implementasi driver. Ia menemukan driver, membuat jalur panggilan, dan menyediakan entrypoint publik yang sesuai dengan API Vulkan.

Layer adalah lapisan perantara opsional, misalnya validasi atau observasi. Layer dapat mencegat beberapa command, meneruskan ke chain berikutnya, atau memberi sebagian implementasi sesuai kontraknya. Layer bukan shader stage dan tidak otomatis menjadi GPU driver.

ICD adalah Installable Client Driver, istilah historis untuk driver yang dapat ditemukan loader. Driver mengimplementasikan command Vulkan dan memetakan kewajiban API ke backend tertentu. Driver dapat memakai Mesa common runtime atau implementasi lain.

```text
Aplikasi
  ↓ entrypoint publik / function pointer
Vulkan Loader
  ↓ chain layer yang aktif
Layer A → Layer B
  ↓ terminator atau dispatch yang sesuai
ICD / driver A atau B
  ↓ runtime/hardware-specific backend
Kernel / firmware / GPU (atau CPU software renderer)
```

Diagram ini adalah peta peran, bukan jaminan setiap call selalu melewati semua node fisik. Device function pointer dapat langsung ke lokasi chain yang lebih relevan. Vulkan loader tidak mengimplementasikan seluruh shader compiler atau hardware command stream driver.

Epistemologi: untuk mengetahui siapa penyebab error, kita perlu bukti per batas. Jika driver belum ditemukan, memperbaiki NIR pass tidak akan menyelesaikan discovery. Jika submit telah sampai backend dan GPU gagal, log discovery saja tidak membuktikan benar atau salahnya command stream.

## MDE02.02 — Manifest dan discovery

Manifest berasal dari manifestus, nyata atau terlihat. ICD manifest adalah dokumen JSON metadata yang memberi petunjuk loader tentang shared library driver dan API version. Discovery adalah proses mencari manifest yang layak, bukan otomatis memilih GPU terbaik.

Contoh konfigurasi ilustratif, tidak untuk dipasang:
```json
{
  "file_format_version": "1.0.1",
  "ICD": {
    "library_path": "./libcontoh.so",
    "api_version": "1.3.0",
    "library_arch": "64",
    "is_portability_driver": false
  }
}
```
Field library_path relatif terhadap direktori manifest jika berupa relative pathname; jika hanya filename, pencarian shared library mengikuti mekanisme sistem. Manifest tidak membuktikan binary ada, cocok ABI, atau dapat di-load. API version di manifest bukan versi loader-driver interface.

Lokasi discovery berbeda menurut platform. Dokumen K58 memiliki bagian Windows, Linux, macOS, Android dan lainnya. Pada desktop loader yang dibahas, VK_DRIVER_FILES menggantikan default driver discovery (versi baru mengutamakan variabel itu dari VK_ICD_FILENAMES lama). VK_ADD_DRIVER_FILES menambahkan lokasi bila tidak menggunakan override pengganti. Separator berbeda: colon Linux/macOS, semicolon Windows. Untuk jalan belajar, gunakan proses/VM terisolasi dan manifest milik sendiri; jangan mengubah konfigurasi mesin orang lain.

Pada elevated privilege, beberapa environment variables tidak dihormati demi keamanan. Jangan meminta proses privileged untuk mengabaikan kebijakan. Manifest third-party merupakan masukan, tidak boleh dianggap perintah untuk mengeksekusi sesuatu.

Trace source v1.4.372: loader/trampoline.c, vkCreateInstance memanggil loader_icd_scan; loader/loader.c, loader_parse_icd_manifest memproses file_format_version dan field ICD, kemudian loader_scanned_icd_add memuat driver dan mencari entrypoint. Kegagalan file, parsing, loading atau simbol adalah masalah yang berbeda.

## MDE02.03 — Negosiasi interface version

Negotiation adalah kesepakatan. Ada setidaknya tiga angka versi yang terpisah:
- Versi API Vulkan yang diminta aplikasi.
- Versi API yang dilaporkan loader pada instance level dan physical device.
- Versi private loader–driver interface (bukan Vulkan 1.x).

Dokumen K58 versi interface 2 ke atas mendefinisikan vk_icdNegotiateLoaderICDInterfaceVersion. Loader mengirim versi interface yang ia inginkan, driver mengubah nilai menjadi versi saat keduanya kompatibel. Untuk rentang dukungan kontigu, versi umum tertinggi adalah minimum dari dua maksimum, asalkan memenuhi minimum masing-masing.

Contoh loader mendukung 4..7, driver 2..5. Irisan 4..5, pilih 5. Driver 2..3 tidak kompatibel dengan loader yang minimum 4. Model yang tidak mendukung seluruh versi intermediate harus memeriksa himpunan, bukan sekadar min(max).

Private interface 4 memberi vk_icdGetPhysicalDeviceProcAddr untuk membantu menangani physical-device command yang belum dikenal loader. Interface 5 menandai loader mampu menangani validasi versi API yang diminta (ada rincian kompatibilitas legacy). Interface 6 menambah mekanisme sorting physical device pada Windows. Interface 7 melonggarkan kewajiban mengekspor beberapa simbol negosiasi/physical procaddr secara langsung: simbol tersebut harus dapat diperoleh via vk_icdGetInstanceProcAddr dengan NULL instance. Export lama masih boleh untuk kompatibilitas.

Jangan menganggap negosiasi sukses berarti physical device mendukung Vulkan 1.4 atau extension tertentu. Itu hanya kesepakatan jalur ABI privat. Pada kegagalan kompatibilitas driver, loader dapat tidak menggunakan driver itu; aplikasi masih mungkin menemukan driver lain.

## MDE02.04 — Dispatch table loader

Dispatch berarti mengirim ke tujuan. Dispatch table memetakan nama/index command ke function pointer yang perlu dipanggil untuk object tertentu. Karena ada beberapa driver, bukan satu global table yang aman untuk semua VkDevice.

K58 mensyaratkan struktur object dispatchable driver dapat dipakai loader untuk menemukan slot dispatch (awal object dapat diakses sebagai pointer-pointer). Driver mengisi magic yang ditentukan ICD_LOADER_MAGIC sebelum loader mengisi lokasi dispatch yang diperlukan. Untuk C++ object, layout vtable compiler dapat mengganggu ABI ini; driver harus memenuhi kontrak struktur yang ditentukan.

Dispatchable handles mencakup VkInstance, VkPhysicalDevice, VkDevice, VkQueue, VkCommandBuffer. Non-dispatchable handle seperti VkBuffer/VkImage tidak dijadikan object pertama untuk routing command ini; command device-level menerima parent dispatchable object yang sesuai.

Trampoline adalah pintu masuk umum yang menemukan chain dari dispatchable handle; terminator adalah bagian akhir loader yang mengarahkan ke driver/menangani pekerjaan loader. Dalam layer chain, layer harus menggunakan next dispatch table yang sesuai, bukan memanggil kembali entrypoint publik tanpa kendali. Kesalahan chain bisa menyebabkan recursion.

Source trace K58: loader/trampoline.c, vkGetDeviceProcAddr mengembalikan wrapper loader untuk beberapa command yang perlu pengelolaan loader seperti DestroyDevice, GetDeviceQueue, AllocateCommandBuffers; untuk kasus lain ia melakukan routing sesuai chain. Tidak semua device function pointer merupakan alamat raw driver yang langsung menghindari seluruh loader.

## MDE02.05 — vkGetInstanceProcAddr dan vkGetDeviceProcAddr

ProcAddr berarti procedure address. Query function pointer menggunakan PFN_vkVoidFunction, kemudian caller harus cast ke tipe function pointer command yang tepat (calling convention dan signature benar).

K54 Command Function Pointers menjelaskan:
- vkGetInstanceProcAddr(NULL, nama global yang sah) memberi fungsi global. Contoh CreateInstance, EnumerateInstanceExtensionProperties, EnumerateInstanceLayerProperties, EnumerateInstanceVersion bila versi mendukung. Vulkan 1.2 memungkinkan query diri vkGetInstanceProcAddr dari NULL.
- Dengan instance valid, vkGetInstanceProcAddr dapat memberi core dispatchable command, enabled instance extension command, dan command dari available device extension. Available device extension di sini berarti didukung oleh paling tidak satu physical device dalam instance.
- Pointer yang diperoleh harus dipakai dengan instance yang sama atau child yang sesuai.
- vkGetDeviceProcAddr memakai device valid dan nama device-level command versi core yang diminta atau extension enabled. Physical-device-level command bukan device-level untuk query ini.

Untuk core device command setelah versi API yang diminta, pointer yang tidak NULL belum memberi izin panggil. K54 menyatakan aturan tambahan maintenance5; tanpa feature itu implementasi bisa memilih NULL atau pointer untuk core command lebih baru yang didukung, tetapi caller tidak boleh menggunakannya melalui versi API lama.

Alias command akibat promosi extension mempunyai kondisi retrieval masing-masing. Nama dengan akhiran KHR dan nama core dapat mempunyai efek identik, namun retrieval tidak interchangeable tanpa mengecek versi/extension yang memperkenalkan alias.

Contoh: GIPA instance dapat memberi pointer device-extension X karena GPU A mendukung X, tetapi GPU B tidak. Memanggil fungsi itu pada device B tanpa kondisi sah salah. GDPA khusus device membantu menghindari routing yang salah, tetapi bukan pengganti valid usage.

Pada private interface driver, vk_icdGetInstanceProcAddr berbeda dari API publik GIPA. Application tidak seharusnya mengasumsikan symbol internal ICD sebagai entrypoint normal.

## MDE02.06 — Instance, physical-device dan device dispatch

Instance adalah ruang state aplikasi. VkPhysicalDevice mewakili pilihan perangkat/implementasi yang ditemukan dalam instance, tidak identik dengan logical device yang dibuat aplikasi. VkDevice adalah state logical device dengan fitur dan extension yang diaktifkan tertentu.

Instance-level chain dapat menyentuh banyak ICD untuk enumeration. Physical-device-level call (misal GetPhysicalDeviceProperties2) memakai identitas physical yang merujuk driver tertentu, meski diperoleh via GIPA. Device-level call (misal QueueSubmit2) memakai device atau child queue/command buffer tertentu.

Tiga pertanyaan saat men-debug:
1. Apa first dispatchable parameter pada signature?
2. Parent instance atau device mana yang memiliki handle?
3. Table chain mana yang harus dipakai sebelum mencapai backend?

Contoh dua GPU A dan B, D_A dibuat dari A dan D_B dari B. Command buffer C_A milik D_A. Pointer GDPA(D_B,"vkCmdDraw") tidak boleh dipakai dengan C_A meski nama sama dan tipe Vulkan sama. Hubungan ancestry dan lifetime tetap mengikat.

Instance-layer intercept dapat digabung ke jalur device sesuai aturan creation chain. Device-specific pointer dapat mengurangi pekerjaan internal dispatch, bukan jaminan penghematan latency tertentu. Pengukuran workload dan driver sebenarnya diperlukan.

## MDE02.07 — Multi-ICD enumeration dan filtering

Enumeration berarti menyebut anggota suatu himpunan. vkEnumeratePhysicalDevices dapat mengembalikan perangkat dari banyak ICD. Dua-call idiom: panggil dengan pPhysicalDevices NULL untuk mendapatkan jumlah, sediakan buffer cukup, panggil lagi; count dapat berubah dan VK_INCOMPLETE memerlukan penanganan ulang bila caller ingin daftar penuh.

Jangan membuat asumsi device pertama selalu discrete GPU atau driver tertentu. Ordering dapat dipengaruhi kebijakan loader/platform, layer atau sorting. Ambil properties, queue families, device extensions dan features, kemudian pilih sesuai kebutuhan.

Filter driver discovery berbeda dari pemilihan physical device atas daftar. K58 desktop filter VK_LOADER_DRIVERS_SELECT dan VK_LOADER_DRIVERS_DISABLE (loader dibangun dengan header 1.3.234 ke atas) bekerja terhadap nama manifest yang sudah ditemukan, dengan daftar glob dipisah koma. Select yang tidak cocok semua dapat membuat tak ada driver. Ini alat diagnostik dalam lingkungan terkendali, bukan syarat aplikasi produksi.

Portability driver dapat memerlukan VK_KHR_portability_enumeration dan flag ENUMERATE_PORTABILITY pada instance agar perangkat yang relevan ikut enumerasi; dukungan extension/flag tetap harus diperiksa. Tidak terlihatnya suatu device bukan bukti hardware tidak ada.

Dalam mixed-driver instance extension, loader bisa menyaring requested extension names per-ICD dan menyediakan emulasi yang terdefinisi untuk sebagian extension yang dikenal. Jangan menyimpulkan semua device mempunyai support yang sama dari satu daftar instance extensions. Verifikasi per physical device.

## MDE02.08 — Availability, enablement dan feature

Available berarti tersedia atau didukung. Enabled berarti diaktifkan untuk object yang bersangkutan melalui kontrak creation. Feature adalah kemampuan spesifik yang sering memiliki bit atau struct tersendiri.

Contoh extension device X didukung P_A. Saat vkCreateDevice, hanya extension yang diminta dan didukung menjadi enabled. Jika X mempunyai feature flag f yang harus aktif, caller juga mengisi struct feature pNext sesuai ketentuan, setelah query support. Extension enabled tanpa feature yang disyaratkan belum cukup.

Core promosi dapat menyediakan command tanpa nama extension lama enabled apabila aplikasi menggunakan versi yang memenuhi syarat. Tetapi feature tertentu yang optional tetap memerlukan enablement. Jangan menggeneralisasi semua promosi sebagai fitur otomatis.

Untuk physical-device-level command dari device extension, K54 memperbolehkan pemakaian sebelum logical device dibuat bila extension tersebut tersedia pada physical device dan persyaratan properties2/core yang relevan terpenuhi. Ini alasan GIPA dapat mengembalikan pointer physical-device command tanpa device enablement; bukan izin memanggil physical handle yang tidak mendukung.

Bukti minimal saat query gagal: API version instance, API version physical, daftar extension supported/enabled yang tepat, feature pNext supported/enabled, nama alias command, dan object yang dipakai. Validation layer dapat mendeteksi banyak pelanggaran namun bukan bukti seluruh program benar.

## MDE02.09 — Lifetime aman dan tracing debug

Lifetime adalah masa object sah untuk dipakai. Ptr function yang valid saat query tidak menghidupkan kembali parent device yang dihancurkan. Dispatch yang menggunakan child handle setelah parent destroy merupakan masalah lifetime. Jangan menguji dengan sengaja menjalankan invalid Vulkan handles di GPU.

Log yang berguna: urutan instance creation, driver discovery, negosiasi, enumeration, selection, device creation, entrypoint lookup, hasil VkResult, dan destruction. Simpan identifier logis untuk parent-child relasi, bukan sekadar alamat yang dapat dipakai ulang. Redaksi path pribadi jika log dibagikan.

K58 LoaderInterfaceArchitecture bagian Debugging Issues menjelaskan VK_LOADER_DEBUG untuk pesan diagnostik. Logging bisa meningkatkan waktu dan mengubah timing, sehingga bukan alat mengklaim latency release. Jangan memakai environment overrides global pada mesin produksi tanpa alasan; gunakan child process eksplisit dan kembalikan setelan.

Fixture Python berikut model tertutup dengan dua ICD dan function pointer token. Ia menguji mismatch ancestry, extension support/enablement, negosiasi versi dan salah urutan penghancuran. Tidak memuat shared library, mengubah environment atau membuat VkInstance sungguhan.

<!-- python-test: mde-multi-icd-dispatch-model -->
```python
from dataclasses import dataclass
from fnmatch import fnmatchcase

def negotiate(loader, driver):
    common=set(loader)&set(driver)
    return max(common) if common else None

def select_manifests(known, select=(), disable=()):
    # Simplified policy: selected then disabled. Only known basenames.
    return [n for n in known
            if (not select or any(fnmatchcase(n,p) for p in select))
            and not any(fnmatchcase(n,p) for p in disable)]

@dataclass(frozen=True)
class Physical:
    instance: int
    id: str
    driver: str
    extensions: frozenset
    features: frozenset

@dataclass
class Device:
    id: int
    physical: Physical
    enabled_extensions: frozenset
    enabled_features: frozenset
    live: bool = True

@dataclass
class Child:
    parent: Device
    live: bool=True

@dataclass(frozen=True)
class Pointer:
    scope: str
    owner: object
    command: str

class Loader:
    def __init__(self, instance, physicals):
        self.instance=instance
        self.physicals=list(physicals)
        self.live=True
        self.devices=[]
    def create(self,p,ext,feat):
        assert self.live and p in self.physicals
        if not set(ext)<=p.extensions:
            raise ValueError("extension")
        if not set(feat)<=p.features:
            raise ValueError("feature")
        d=Device(len(self.devices)+1,p,frozenset(ext),frozenset(feat))
        self.devices.append(d)
        return d
    def gipa(self,name):
        assert self.live
        if name=="Draw" or name=="Properties":
            return Pointer("instance",self.instance,name)
        if name=="DrawX" and any("X" in p.extensions for p in self.physicals):
            return Pointer("instance",self.instance,name)
        return None
    def gdpa(self,d,name):
        assert self.live and d.live and d in self.devices
        if name=="Draw" or (name=="DrawX" and "X" in d.enabled_extensions):
            return Pointer("device",d,name)
        return None
    def call(self,ptr,d,child=None):
        if not self.live or not d.live:
            raise ValueError("dead")
        if child is not None and (not child.live or child.parent is not d):
            raise ValueError("child ownership")
        if ptr.scope=="instance" and ptr.owner!=d.physical.instance:
            raise ValueError("instance ownership")
        if ptr.scope=="device" and ptr.owner is not d:
            raise ValueError("device ownership")
        if ptr.command=="Properties":
            raise ValueError("physical command")
        if ptr.command=="DrawX" and ("X" not in d.enabled_extensions
                                      or "xFeature" not in d.enabled_features):
            raise ValueError("extension/feature not enabled")
        return d.physical.driver, ptr.command
    def finish(self):
        if any(d.live for d in self.devices):
            raise ValueError("live devices")
        self.live=False

def rejects(f,msg):
    try: f()
    except ValueError as e: assert str(e)==msg
    else: raise AssertionError("expected error")

assert negotiate(range(4,8),range(2,6))==5
assert negotiate({4,6},{5,7}) is None
assert select_manifests(["a.json","b.json","soft.json"],("*",),("soft*",))==["a.json","b.json"]
assert select_manifests(["a.json"],("missing*",))==[]
A=Physical(7,"gpu-a","A",frozenset({"X"}),frozenset({"xFeature"}))
B=Physical(7,"gpu-b","B",frozenset(),frozenset())
L=Loader(7,[A,B])
a=L.create(A,{"X"},{"xFeature"})
b=L.create(B,set(),set())
a0=L.create(A,{"X"},set())
rejects(lambda:L.create(B,{"X"},set()),"extension")
rejects(lambda:L.create(B,set(),{"xFeature"}),"feature")
px=L.gipa("DrawX")
assert px is not None and L.gdpa(b,"DrawX") is None
assert L.gdpa(a,"Properties") is None
assert L.call(px,a)==("A","DrawX")
rejects(lambda:L.call(px,b),"extension/feature not enabled")
rejects(lambda:L.call(px,a0),"extension/feature not enabled")
pa=L.gdpa(a,"Draw")
c=Child(a)
assert L.call(pa,a,c)==("A","Draw")
rejects(lambda:L.call(pa,b),"device ownership")
rejects(lambda:L.call(L.gdpa(b,"Draw"),b,c),"child ownership")
rejects(L.finish,"live devices")
c.live=False
rejects(lambda:L.call(pa,a,c),"child ownership")
a.live=b.live=a0.live=False
L.finish()
rejects(lambda:L.call(pa,a),"dead")
```

Model filter disederhanakan (case-sensitive Python glob dan urutan sendiri), bukan emulasi lengkap environment priority/case rules K58. Pointer adalah token pedagogis, bukan alamat executable. Per-device fitur dan extension X bersifat fiktif. Tidak ada klaim runtime Vulkan, driver build atau hardware.

### Sumber aktual

K58 — Khronos Vulkan-Loader, tag v1.4.372: [LoaderInterfaceArchitecture.md](https://github.com/KhronosGroup/Vulkan-Loader/blob/v1.4.372/docs/LoaderInterfaceArchitecture.md), Instance Versus Device, Dispatch Tables and Call Chains, Elevated Privilege Caveats, Debugging Issues (blob d6c74baa21092caa4b72ef857f420202b756036d); [LoaderDriverInterface.md](https://github.com/KhronosGroup/Vulkan-Loader/blob/v1.4.372/docs/LoaderDriverInterface.md), Driver Discovery, Manifest, Entry Point Discovery, Mixed Driver Instance Extension Support, Driver Dispatchable Object Creation, Interface Version Negotiation (blob 281ed80f2e93579841999b5e1c74b2ab1dcefd1a); [LoaderLayerInterface.md](https://github.com/KhronosGroup/Vulkan-Loader/blob/v1.4.372/docs/LoaderLayerInterface.md), Call Chains and Distributed Dispatch (blob baefca611245b11b79b6a21e317490d9a384c8c7); actual source [loader.c](https://github.com/KhronosGroup/Vulkan-Loader/blob/v1.4.372/loader/loader.c) loader_parse_icd_manifest, loader_scanned_icd_add, loader_icd_scan (blob 04463666bd5a1fa09e8d7dc5c4f36414b85415f2), [trampoline.c](https://github.com/KhronosGroup/Vulkan-Loader/blob/v1.4.372/loader/trampoline.c) vkGetInstanceProcAddr, vkGetDeviceProcAddr, vkCreateInstance (blob 780bb4b096f830fea8667a2b215ebf608a1f4a94).

K54 — Vulkan-Docs v1.4.372 exact commit 52a587d618bb7be59f3ed023843ac813c65c2247, [initialization.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/v1.4.372/chapters/initialization.adoc), Command Function Pointers, Extending Physical Device From Device Extensions, Instances (blob fe8b519f8744ce415620561dbb118902deb6fe33), [fundamentals.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/v1.4.372/chapters/fundamentals.adoc), Object Model/Lifetime, Array Results, Valid Usage (blob 9df294e5aded67a86a65e0fddd4366fd8cca3cc6). Semua model, contoh dan soal asli.

## Latihan bertahap

1. Apa peran loader?
2. Apa peran layer?
3. Apa kepanjangan ICD?
4. Apakah loader selalu mengirim GPU command stream sendiri?
5. Apakah layer wajib aktif?
6. Fungsi manifest driver JSON?
7. Apakah manifest valid membuktikan library bisa di-load?
8. Relative library_path terhadap apa?
9. Apakah API version dan private interface version sama?
10. VK_DRIVER_FILES menambah atau mengganti default?
11. VK_ADD_DRIVER_FILES menambah atau mengganti?
12. Mengapa elevated privilege dapat mengabaikan override?
13. Loader mendukung 2..7, driver 2..4, hasil negosiasi?
14. Loader 5..7, driver 2..4, hasil?
15. Interface 4 menambah private function apa?
16. Apa perubahan interface 7?
17. Apakah negosiasi sukses menjamin Vulkan 1.4?
18. Dispatch table berisi apa?
19. Apa peran trampoline?
20. Apa peran terminator?
21. Sebutkan dua contoh dispatchable handle.
22. Apakah VkBuffer adalah first dispatchable routing object untuk vkDestroyBuffer?
23. Apa risiko layer memanggil ulang entrypoint publik sendiri?
24. GIPA(NULL,"vkCreateInstance") berguna?
25. Dari Vulkan 1.2 dapatkah GIPA query diri dengan NULL?
26. Apakah GDPA dapat memperoleh physical-device-level commands?
27. Pointer GDPA D_A boleh dipakai command buffer D_B?
28. Apakah pointer tidak NULL menjamin extension/feature aktif?
29. Apakah alias KHR dan core selalu punya retrieval sama?
30. VkPhysicalDevice dan VkDevice identik?
31. Apakah semua instance call hanya ke satu ICD?
32. Physical properties command melibatkan handle apa?
33. Apa manfaat two-call enumeration?
34. Apa yang dilakukan saat VK_INCOMPLETE bila ingin seluruh daftar?
35. Apakah device pertama selalu GPU diskret?
36. Apakah select glob dapat menyisakan nol manifest?
37. Apa beda discovery filter dan physical selection?
38. Apakah portability enumeration otomatis selalu ada?
39. Apakah daftar extension instance membuktikan semua physical device sama?
40. Beda supported dan enabled?
41. Extension X aktif, feature f tidak; boleh memakai operasi yang mewajibkan f?
42. Kapan physical-device-level device extension command bisa dipakai sebelum device dibuat?
43. Apakah function pointer membuat device tetap hidup?
44. Mengapa identifier logis berguna?
45. Mengapa debug logging bukan benchmark release?
46. Apa arti VkResult error di discovery dibanding error submit?
47. Model negotiate himpunan {2,4,6} dan {3,4,7}?
48. Model select ["a","b"] select a*, disable a*?
49. Mengapa model Python bukan actual loader test?
50. Apakah validasi layer tanpa error menjamin driver benar?

## Evaluasi mandiri

1. Gambarkan jalur fungsi dari aplikasi ke perangkat untuk sistem dua ICD, dengan batas layer dan backend.
2. Jelaskan perbedaan manifest version, API version dan interface version menggunakan contoh.
3. Loader dukung {3,4,5,6,7}, driver {1,2,3,4}; versi? Apakah Vulkan API bisa disimpulkan?
4. Jelaskan aturan interface 7 terhadap export negosiasi.
5. Dua physical device, hanya A mendukung extension X. GIPA memberi pointer X. Mengapa call pada B berbahaya?
6. Berikan langkah memilih device yang memenuhi grafik dan feature tertentu, tanpa mengandalkan urutan.
7. Apa yang berbeda dari physical-device command dibanding device-level command untuk retrieval dan ancestry?
8. Jelaskan bagaimana layer recursion terjadi dan bagaimana distributed dispatch menjaganya.
9. Buat skenario destruction dengan dua logical device dan satu child yang menjelaskan urutan ownership.
10. Beri satu kesalahan discovery, satu kesalahan feature enablement, dan bukti minimal untuk memisahkannya.

## Pembahasan latihan

1. Discovery, entrypoint publik, dispatch dan koordinasi multi-driver/layer.
2. Intercept/penerusan command sesuai kontrak, misalnya validasi.
3. Installable Client Driver.
4. Tidak, backend driver yang memetakan ke hardware.
5. Tidak.
6. Metadata library dan versi/platform tertentu untuk discovery.
7. Tidak.
8. Direktori file JSON.
9. Tidak.
10. Mengganti default.
11. Menambah jika override pengganti tidak digunakan.
12. Mengurangi risiko memuat library tidak terpercaya dengan privilege tinggi.
13. 4.
14. Tidak kompatibel, irisan kosong.
15. vk_icdGetPhysicalDeviceProcAddr.
16. Fungsi interface terkait dapat di-query melalui private GIPA NULL, export langsung opsional.
17. Tidak.
18. Pemetaan entrypoint ke function pointer sesuai chain/object.
19. Masuk ke dispatch chain yang sesuai.
20. Akhir chain loader dan routing ke driver yang tepat.
21. VkInstance dan VkDevice, misalnya.
22. Tidak, VkDevice adalah first dispatchable parameter.
23. Dapat berulang kembali memasuki layer.
24. Ya, command global.
25. Ya.
26. Tidak.
27. Tidak, beda parent.
28. Tidak.
29. Tidak, kondisi retrieval alias berbeda.
30. Tidak.
31. Tidak, enumeration dapat banyak ICD.
32. VkPhysicalDevice.
33. Mengetahui kapasitas sebelum mengambil array.
34. Ulangi query/allocate sampai sukses atau kebijakan batas retry.
35. Tidak.
36. Ya.
37. Filter menyaring manifest; selection memilih physical yang memenuhi kebutuhan.
38. Tidak, perlu support dan flag/extension relevan.
39. Tidak.
40. Didukung implementasi vs diaktifkan instance/device tertentu.
41. Tidak.
42. Jika extension ter-enumerasi pada physical itu dan syarat properties2/core terpenuhi.
43. Tidak.
44. Menelusuri hubungan meskipun alamat dapat digunakan ulang.
45. Logging mengubah workload/timing.
46. Discovery terjadi sebelum driver dipakai; submit setelah device/queue, membutuhkan diagnosis lain.
47. 4.
48. Daftar kosong pada model.
49. Tidak memuat library/ABI/hardware; hanya model token.
50. Tidak.

## Pembahasan evaluasi

1. Aplikasi melewati loader/chain layer; loader membentuk instance yang dapat menggabungkan ICD A/B. Physical selection menentukan driver logical device. Device/child dispatch kemudian menuju ICD terkait dan backendnya.
2. Format manifest 1.0.1 menjelaskan struktur JSON; api_version 1.3.0 menyatakan kemampuan API yang diiklankan; interface 7 adalah versi ABI privat antara loader dan ICD.
3. Irisan 3,4, pilih 4. Tidak menyimpulkan API 1.x.
4. Fungsi interface yang ditentukan dapat tidak diekspor langsung, tetapi wajib dapat di-query private GIPA dengan NULL; export lama opsional untuk kompatibilitas.
5. GIPA available device extension berarti paling tidak satu physical mendukung. B tidak memenuhi support/enablement yang dibutuhkan, pointer nonnull bukan izin.
6. Enumerasi dengan count dan buffer, tangani INCOMPLETE. Query properties, queue family untuk grafik, ext/features support per physical. Pilih yang memenuhi seluruh kebutuhan, lalu enable fitur/extension saat device creation.
7. Physical-level diperoleh melalui GIPA, handle harus child instance dan memenuhi physical support. GDPA device-level hanya untuk device/child yang tepat, bukan physical command.
8. Jika layer memakai entrypoint publik yang kembali menemuinya, call berulang tanpa jalan keluar. Next dispatch table yang disediakan saat chain dibentuk meneruskan call ke bagian berikutnya.
9. Selesaikan pekerjaan yang memakai child, lepaskan resource sesuai aturan Vulkan, lalu destroy D_A; destroy D_B juga sebelum instance. Tidak boleh menggunakan child atau pointer device setelah parent berakhir.
10. Manifest salah path menyebabkan binary tidak ditemukan; bukti log discovery/path/library. Feature gagal karena bit unsupported/tidak enabled; bukti physical feature query serta VkDeviceCreateInfo pNext, API result dan command valid usage.
