# Bab 1.1 A — Mesa: dari kontrak aplikasi menuju implementasi driver

Domain terakhir ini mempertemukan matematika, C/C++, compiler, grafik dan Vulkan. Kita tidak akan mencoba memodifikasi kernel atau driver sistem utama secara membabi buta. Kita belajar membaca jalur aktual, menguji asumsi, dan membuat reproduksi yang cukup kecil untuk kontribusi upstream di kemudian hari.

Kurikulum tidak menyatakan pembaca otomatis menjadi pengembang Mesa hanya karena selesai membaca. Keterampilan itu ditunjukkan oleh pemahaman source, test yang dapat diulang, review, dan kerja nyata.

## MDE01.01 — Mesa, API dan implementasi

Mesa adalah proyek implementasi 3D graphics yang mencakup beberapa API dan driver. Vulkan adalah kontrak aplikasi, bukan nama proyek Mesa atau hardware vendor.

Satu aplikasi Vulkan dapat berjalan melalui driver yang berbeda. RADV adalah driver Vulkan keluarga AMD, ANV untuk Intel, NVK untuk NVIDIA tertentu, Lavapipe menggunakan jalur software melalui Gallium. Dukungan perangkat, versi dan extension harus dicek pada driver/perangkat tertentu.

Nama Mesa tidak berarti setiap driver mempunyai implementasi internal sama. Kita memakai common runtime sebagai titik temu dan vendor backend sebagai jalur berbeda.

*Driver* berarti penggerak atau perantara yang memungkinkan software meminta kerja dari sistem/perangkat. Implementasi nyata dapat berada di user mode dan kernel mode, serta melibatkan compiler shader.

## MDE01.02 — Lapisan user-mode, kernel-mode dan hardware

User-mode driver (UMD) menjalankan banyak pekerjaan API, pengelolaan pipeline/resource, dan compiler shader. Kernel-mode driver (KMD) menangani antarmuka kernel tertentu, proteksi resource, pengajuan pekerjaan dan interaksi hardware sesuai platform.

Satu jalur contoh:

```text
Aplikasi Vulkan
  → Loader / ICD user space
  → Mesa Vulkan runtime + driver spesifik
  → compiler shader dan command stream
  → winsys / DRM UAPI / kernel driver
  → perangkat GPU
```

Jalur ini sengaja skema tinggi. Pada Lavapipe, tidak berarti ada command stream fisik GPU atau DRM submission untuk shader compute. Ia dapat mengeksekusi kerja melalui CPU software.

*Kernel* berasal dari gagasan inti. Kode kernel tidak sama dengan API pengguna. UAPI adalah kontrak antara userspace dan kernel; jangan mencampur alamat virtual userspace, GPU VA dan physical memory.

## MDE01.03 — Common Vulkan runtime dan backend

Mesa menyediakan kode bersama pada `src/vulkan/runtime/` untuk bagian hardware-agnostic, misalnya struktur instance/device, queue dan command buffer. Driver dapat memasukkan struktur common sebagai anggota dan menyediakan fungsi spesifik.

Periksa source aktual:

- `src/vulkan/runtime/vk_instance.c` menyediakan `vk_instance_init` dan `vk_instance_finish`.
- `src/vulkan/runtime/vk_device.c` menyimpan pengelolaan device bersama.
- `src/vulkan/runtime/vk_queue.c` mengelola mekanisme queue yang dapat dihubungkan ke callback driver.

Ini bukan inheritance bahasa C++ yang otomatis. Implementasi banyak memakai komposisi struktur C dan konvensi callback.

Driver-specific code menggunakan common runtime tetapi menentukan bagaimana resource dan operasi dipetakan ke backend. Kita harus menelusuri field/function pointer aktual sebelum menyimpulkan siapa yang melakukan pekerjaan.

## MDE01.04 — NIR dan compiler shader dalam arsitektur

NIR adalah intermediate representation dan kumpulan pass compiler shader di Mesa. *Intermediate* berarti berada di antara bahasa masukan dan hasil backend.

SPIR-V Vulkan memuat instruction, tipe, control flow dan execution environment. `src/compiler/spirv/spirv_to_nir.c` memiliki fungsi `spirv_to_nir` yang membuat builder, membuat `nir_shader` dan menerjemahkan input sesuai stage/options.

NIR bukan kode mesin GPU dan bukan sekadar string shader GLSL. Backend melakukan lowering serta kompilasi menuju target.

Untuk CPU Lavapipe, source `lvp_pipeline.c` menunjukkan aliran NIR dan Gallium state. Untuk RADV, ACO dapat mengolah NIR yang telah diturunkan. ANV dan NVK memiliki backend/opsi berbeda. Tidak benar mengasumsikan semua memakai LLVM.

## MDE01.05 — Snapshot sumber, versi dan evidence attribution

Kita membekukan source Mesa **26.2.4**, rilis 1 Oktober 2026. [Release notes resmi](https://docs.mesa3d.org/relnotes/26.2.4.html) menjelaskan rilis perbaikan bug dan memperingatkan bahwa versi Vulkan bergantung driver. [Indeks archive resmi](https://archive.mesa3d.org/) juga sudah mencatat 26.3.3 tanggal 21 Desember 2026. Kita sengaja mematok 26.2.4 karena source ini cocok dengan basis versi eksperimen software sebelumnya, bukan karena mengklaim rilis paling baru.

Upstream resmi adalah [GitLab freedesktop Mesa](https://gitlab.freedesktop.org/mesa/mesa). Alat pembacaan pada sesi ini memakai replica GitHub `chaotic-cx/mesa-mirror` sebagai transport file, bukan proyek upstream. Tag `mesa-26.2.4` mengarah objek 3c479d6ab629eb9f6e2219fc77173058798e9795, commit 96cb43121031992b85767f9c1be8f3f48e22b1d2; connector melaporkan signature tag valid. Mirror independen Sikarugir-App memberikan objek tag yang sama.

Untuk memastikan isi file bukan perubahan fork, gerbang final mengambil archive rilis resmi dan memeriksa SHA256 terhadap angka resmi, lalu menghitung Git blob hash pada file yang dirujuk. Ini bukti kesamaan source file terpilih, bukan claim membangun seluruh tree.

Runtime GEV sebelumnya memakai paket distro `mesa-vulkan-drivers 26.2.4-1ubuntu1~26.04.1`; perangkat software melaporkan API 1.4.354. Itu bukan proof package binary dibangun dari commit upstream yang persis sama tanpa patch distro.

## MDE01.06 — Membaca source tree dan mengenali batas proyek

Peta resmi source tree membedakan direktori compiler, vulkan common runtime, frontend dan vendor-specific code.

| Area | Lokasi contoh dalam snapshot |
|---|---|
| SPIR-V frontend | `src/compiler/spirv/` |
| NIR | `src/compiler/nir/` |
| Shared Vulkan runtime | `src/vulkan/runtime/` |
| AMD Vulkan / ACO | `src/amd/vulkan/`, `src/amd/compiler/` |
| Intel Vulkan | `src/intel/vulkan/` |
| Nouveau Vulkan | `src/nouveau/vulkan/` |
| Lavapipe | `src/gallium/frontends/lavapipe/` |
| Docs | `docs/` |

Jangan mulai dengan membaca jutaan baris secara berurutan. Tetapkan pertanyaan, cari titik masuk, ikuti caller/callee dan field yang berperan, lalu baca test sejajar.

Contoh pertanyaan: dari mana `vkCmdDispatch` akhirnya menjadi kerja compute pada Lavapipe? Kita mencari command recording, common dispatch table, handler backend, Gallium context dan batas shader-state.

## MDE01.07 — Build staging, isolasi dan alat kerja

*Build* membuat artifact dari source dan konfigurasi. *Staging* menempatkan artifact pada direktori terisolasi agar dapat diuji tanpa mengganti driver sistem.

Mesa memakai Meson/Ninja. Instruksi resmi dapat diperiksa pada `docs/meson.rst`, tetapi opsi valid bergantung revisi. Jangan menjalankan sudo install untuk sekadar belajar source.

Contoh prosedur konseptual, **belum dieksekusi sebagai build source pada buku ini**:

```text
git clone https://gitlab.freedesktop.org/mesa/mesa.git mesa-study
cd mesa-study
git checkout mesa-26.2.4
meson setup build-study
meson configure build-study
ninja -C build-study
```

Konfigurasi nyata perlu dependencies, opsi driver yang dipilih (misalnya software), prefix/staging dan alat Meson sesuai revisi. Cek output konfigurasi sebelum build. Jangan memasang hasil ke `/usr` atau mengganti ICD sistem.

Gunakan process-local manifest selection untuk uji, tidak mengubah setting global. Catat source revision dan environment per run.

## MDE01.08 — Tingkat bukti dan langkah kerja engineer

Bukti source adalah nama fungsi, isi jalur aktual dan revision. Bukti model adalah perhitungan/fixture orisinal yang membantu memahami konsep. Bukti runtime adalah hasil program nyata pada implementasi tertentu. Bukti hardware dan conformance membutuhkan alat/perangkat/test suite sendiri.

Jangan menukar satu jenis bukti dengan yang lain.

Fixture berikut adalah model source locator dan provenance. Ia tidak membaca source Mesa, tidak memverifikasi signature, tidak membuat driver. Tujuannya melatih identitas evidence yang tepat.

<!-- python-test: mde-provenance-model -->
```python
from hashlib import sha1, sha256

def git_blob(data):
    return sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def check_ref(expected, observed):
    return all(observed.get(k)==v for k,v in expected.items())

a=b"revision A\n"
b=b"revision B\n"
assert git_blob(a)!=git_blob(b)
assert git_blob(a)==git_blob(bytes(a))
assert sha256(a).hexdigest()!=sha256(b).hexdigest()
expected={"source":"26.2.4","kind":"software-icd","test":"compute"}
assert check_ref(expected,{"source":"26.2.4","kind":"software-icd","test":"compute"})
assert not check_ref(expected,{"source":"26.2.4","kind":"physical-gpu","test":"compute"})
assert not check_ref(expected,{"source":"26.2.4","kind":"software-icd","test":"CTS"})
print("provenance model: revision, workload, implementation identity")
```

Hash membuktikan kesamaan byte dengan kepercayaan terhadap expected digest, bukan benar/salah semantik. Tag signed dan release hash membantu provenance, tetapi tetap tidak mengklaim full runtime safety.

### Latihan

1. Apakah Mesa sama dengan Vulkan?
2. Sebutkan empat contoh driver Vulkan Mesa.
3. Apa perbedaan UMD dan KMD?
4. Apakah Lavapipe perlu GPU fisik untuk compute?
5. Apa kegunaan winsys?
6. Apa location common runtime?
7. Apa lokasi NIR?
8. Apa fungsi spirv_to_nir?
9. Apakah semua backend menggunakan LLVM?
10. Apa snapshot source yang dipatok?
11. Apa perbedaan tag object dan commit?
12. Mengapa mirror bukan upstream?
13. Apa arti archive SHA256?
14. Apakah Git blob hash membuktikan algorithm benar?
15. Apakah package Mesa distro sama persis upstream tag?
16. Mengapa source build perlu staging?
17. Apa risiko sudo install?
18. Mengapa version header bukan runtime capability?
19. Mengapa source tree dibaca berdasarkan pertanyaan?
20. Tunjukkan satu fungsi pada common runtime.
21. Apa bukti fixture Python?
22. Apa bukti real compute GEV?
23. Apa yang tidak dibuktikan compute 257 hasil?
24. Sebutkan empat metadata reproduksi.
25. Apakah kelengkapan kurikulum berarti siap mengirim PR?

### Jawaban

1. Tidak; Vulkan kontrak API, Mesa proyek implementasi.
2. RADV, ANV, NVK, Lavapipe.
3. UMD API/device-facing user space; KMD kernel/hardware resource sesuai UAPI.
4. Tidak, software CPU.
5. Jembatan backend ke window/system/kernel interface yang diperlukan.
6. src/vulkan/runtime.
7. src/compiler/nir.
8. Menerjemahkan shader SPIR-V menjadi NIR.
9. Tidak.
10. Mesa 26.2.4 commit 96cb43121031992b85767f9c1be8f3f48e22b1d2.
11. Tag object menunjuk commit dan metadata/signature; commit menunjuk tree serta sejarah.
12. Official upstream GitLab; mirror hanya byte transport, tidak berwenang menentukan kebijakan source.
13. Digest untuk file archive rilis; perbandingan menunjukkan kesamaan bytes dengan rujukan.
14. Tidak.
15. Belum tentu, distro dapat menerapkan patch.
16. Uji hasil tanpa mengganti system driver.
17. Bisa memodifikasi library/ICD global dan memengaruhi program lain.
18. Header compile-time, perangkat mengumumkan support runtime.
19. Fokus pada caller/callee dan invariant, bukan hafal direktori.
20. vk_instance_init atau fungsi sesuai kode actual.
21. Model provenance, bukan actual source runtime.
22. Software Lavapipe CPU, dua compiler, 257 nilai benar/validation error nol, versi paket tercatat.
23. GPU hardware, WSI, latency, CTS, source build, full Vulkan coverage.
24. Exact source/version, compiler, OS, driver/device, input/command, output.
25. Tidak; harus benar-benar memahami perubahan, test, berkomunikasi sesuai upstream dan membuat kontribusi manusia yang bertanggung jawab.

### Evaluasi

E1. Gambar layer aplikasi hingga hardware dan alternatif software. E2. Tentukan file yang dibaca untuk SPIR-V→NIR dan queue. E3. Sebutkan source provenance dan package runtime provenance secara terpisah. E4. Rancang eksperimen staging yang tidak mengganti sistem. E5. Definisikan empat tingkat bukti.

### Solusi

E1. Loader/ICD/runtime/backend/KMD/hardware; Lavapipe dapat menuju Gallium/software CPU. E2. spirv_to_nir.c, vk_queue.c, lvp_device.c/lvp_pipeline.c. E3. Signed tag+commit/archive digest; package distro versi/build mungkin patched, device/api version aktual. E4. Checkout exact tag, pilih build dir/prefix, dependencies sesuai docs, process-local driver manifest, tanpa install global; metadata dicatat. E5. Source, model, runtime software, hardware/CTS; setiap tingkat tidak menggantikan yang lain.

**Kredit:** K57 Mesa official [source code tree](https://docs.mesa3d.org/sourcetree.html), [Vulkan runtime](https://docs.mesa3d.org/vulkan/index.html), [NIR](https://docs.mesa3d.org/nir/index.html), [26.2.4 release notes](https://docs.mesa3d.org/relnotes/26.2.4.html), pinned actual README.rst, VERSION, docs/sourcetree.rst, vk_instance.c, vk_device.c, vk_queue.c, nir.h dan spirv_to_nir.c di commit tersebut. Diagram, fixture dan latihan asli; bukan full Mesa build atau upstream patch.
