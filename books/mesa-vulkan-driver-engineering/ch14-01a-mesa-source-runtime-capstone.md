# Bab 14.1 A — Proyek akhir: mengikuti satu shader hingga Mesa

Kita menyelesaikan kurikulum dengan jejak nyata yang dapat diulang, bukan memodifikasi driver sistem. Kita menghubungkan source snapshot, kontrak Vulkan, shader SPIR-V, NIR, Lavapipe dan hasil compute sebelumnya.

Tujuan: menemukan titik masuk actual source, menguji bukti byte source, memeriksa instruksi shader, menjalankan packaged software ICD dengan diagnostic compiler, lalu menyusun rencana kontribusi yang tidak melebih-lebihkan hasil.

## MDE14.01 — Provenance source archive resmi

Kita mematok tag Mesa 26.2.4 serta membaca file dari mirror tag yang berisi commit yang sama. Rilis resmi tersedia pada [archive Mesa](https://archive.mesa3d.org/mesa-26.2.4.tar.xz), sekitar 65 MiB pada indeks resmi.

SHA256 yang diterbitkan release notes resmi:

```text
bce5f7fbebb934373b86c999a064d52fb5065878dc57f287f95346648ec832e9
```

Gerbang source membaca archive tanpa mengeksekusi file di dalamnya. Untuk setiap file source terpilih pada manifest:

1. Cocokkan SHA256 archive dengan digest resmi.
2. Ambil isi file yang namanya sesuai path.
3. Hitung Git blob SHA-1 dari prefiks `blob <length>\0` ditambah bytes.
4. Cocokkan dengan hash source yang sebelumnya dibaca pada commit pinned.

Kesesuaian menunjukkan isi file-file tersebut sama antara archive release dan snapshot tag. Kita tidak menyimpulkan archive ini membuktikan setiap file di tree atau build binary sama.

## MDE14.02 — Trace source actual: pipeline compute Lavapipe

Mulai dari kontrak vkCreateComputePipelines. Dalam snapshot, `src/gallium/frontends/lavapipe/lvp_pipeline.c` (blob a6a2a6aaf8e74f7f465dd5cb91cae3c2f6558c27) memperlihatkan `lvp_compute_pipeline_init` mengatur tipe pipeline, layout/descriptor state, lalu memanggil `lvp_shader_compile_to_ir`.

Fungsi itu memanggil `lvp_spirv_to_nir`. Bagian tersebut mengompilasi SPIR-V, menghubungkan informasi shader/pipeline/layout, mengisi robustness state dan memanggil lowering shader. Setelah berhasil, compute pipeline menyimpan state hasil kompilasi.

Di `lvp_shader_compile_stage`, cabang compute memasukkan NIR ke struktur pipe_compute_state dan memakai create_compute_state pada Gallium context. Ini jembatan nyata antara Vulkan frontend dan software backend.

Rantai ringkas, bukan call graph lengkap:

```text
Compute pipeline Vulkan
  lvp_compute_pipeline_init
  lvp_shader_compile_to_ir / lvp_spirv_to_nir
  lvp_shader_compile / lvp_shader_compile_stage
  Gallium create_compute_state
```

Bandingkan `src/compiler/spirv/spirv_to_nir.c` blob eea1dc99dd4ee58cd6b66a966ce4a6975ef3d689. Fungsi spirv_to_nir menerima words, word count, specialization, stage, entry point dan options. Penerjemahan membutuhkan konteks, bukan sekadar menyalin opcode.

## MDE14.03 — Trace source actual: command, submit dan eksekusi

Pada `lvp_device.c` blob 5dc1ace07e9a10a73b17fdf30718b62063cd61c8, lvp_queue_init menginisialisasi common queue, mengaktifkan submit thread dan membuat Gallium context. Ia memasang lvp_queue_submit sebagai callback driver.

lvp_queue_submit menunggu synchronization relevan, mengunci queue, memproses bind yang perlu lalu menjalankan command buffers melalui lvp_execute_cmds. Ia flush Gallium context jika command buffer ada dan menghubungkan signal synchronization dengan fence.

Pada `lvp_execute.c` blob b6d9ce44f3d88215436956137a0ec0ff828553d3, handle_dispatch mengisi tiga dimensi grid dari command entry dan memanggil launch_grid melalui Gallium pipe context.

Jangan mengasumsikan launch_grid langsung melakukan setiap invocation serial. Backend boleh menjadwalkan dan mengoptimalkan kerja sesuai kontrak. Baca implementasi context target bila perlu.

Jalur actual source ini menerangkan hubungan shader module, pipeline, descriptor, submission, fence, dan oracle readback pada GEV. Source trace belum membuktikan setiap fungsi internal dalam paket distro dieksekusi; debug run memberi bukti tambahan pada jalur tertentu.

## MDE14.04 — Menjalankan ulang shader dan menangkap jejak translator

GEV sebelumnya telah menjalankan C++ host dan GLSL compute dengan software ICD. Pada MDE runner memakai **source fixture GEV yang sama**, bukan menyalin kode ke varian yang tak sinkron.

Langkah CI:

- Ekstrak marker GLSL dan host program GEV dari naskah.
- Compile GLSL ke SPIR-V target Vulkan 1.0 dan jalankan validator.
- Disassemble modul dengan spirv-dis. Periksa entry point, local size dan akses storage yang diharapkan.
- Build host C++ dengan compiler yang diketahui, pilih Lavapipe ICD.
- Jalankan dengan environment process-local MESA_SPIRV_DEBUG=asm yang terkait fungsi mesa_spirv_debug_init di source. MESA_SHADER_CACHE_DISABLE=true meminta disk cache dinonaktifkan agar observasi translator lebih langsung.
- Simpan stdout/stderr dan periksa hasil 257 integer serta validation callback.

Jika trace compiler tidak muncul pada build tertentu, runner harus melaporkannya, bukan menyatakan tracing lulus dari hasil numerik saja. Jika trace memuat SPIR-V entry point, itu bukti diagnostic translator pada packaged driver. Disassembly offline dari spirv-dis adalah bukti terpisah.

Shader trace bukan NIR pass dump, bukan instruction machine code AMD/Intel/NVIDIA dan bukan pengukuran waktu GPU.

## MDE14.05 — NIR DCE model dan penalaran sebelum usulan patch

Salah satu jalur actual source yang diperiksa adalah `src/compiler/nir/nir_opt_dce.c` blob b83133afd1dc46d5da500451e458a86d078539fa. Fungsi nir_opt_dce_impl menggunakan himpunan SSA defs live, menangani control-flow list dan dead instructions. Ia melaporkan progress dan metadata yang tetap valid. nir_opt_dce mengunjungi function implementation.

Kita tidak mengeksekusi pass actual ini. Kita membuat model SSA single block (tanpa memory, phi atau side effect selain output eksplisit) untuk memahami oracle perubahan dataflow.

Diberikan daftar definisi berurutan, mulai dari root yang dikembalikan atau dipublikasikan, lalu temukan dependency transitif. Buang pure instruction yang tidak live. Karena semua definisi pure dan terdefinisi, hasil mempertahankan output untuk model ini.

<!-- python-test: mde-dce-capstone-model -->
```python
from itertools import product
ops=[
    ("a","arg",0),
    ("b","arg",1),
    ("c","add","a","b"),
    ("d","mul","c","b"),
    ("dead1","add","a","a"),
    ("dead2","mul","dead1","b"),
    ("e","add","d","a"),
]
def interpret(program, args, root):
    values={}
    for name,op,*xs in program:
        if op=="arg":
            values[name]=args[xs[0]]
        elif op=="add":
            values[name]=values[xs[0]]+values[xs[1]]
        elif op=="mul":
            values[name]=values[xs[0]]*values[xs[1]]
        else:
            raise ValueError(op)
    return values[root]

def dce(program, roots):
    live=set(roots)
    kept=[]
    for row in reversed(program):
        name,op,*xs=row
        if name in live:
            kept.append(row)
            if op!="arg":
                live.update(xs)
    return kept[::-1]

opt=dce(ops,["e"])
assert [x[0] for x in opt]==["a","b","c","d","e"]
assert dce(opt,["e"])==opt
for a,b in product(range(-20,21),repeat=2):
    expected=(a+b)*b+a
    assert interpret(ops,(a,b),"e")==expected
    assert interpret(opt,(a,b),"e")==expected
print("pure SSA DCE model: 1681 independent oracle cases")
```

Bukti bebas efek model sederhana tidak dapat dipindahkan begitu saja ke NIR. Actual NIR mempunyai texture, intrinsic, memory, atomic, barrier, control flow dan metadata.

Sebelum suatu patch nyata, tulis reproduksi minimum, test yang gagal sebelumnya, alasan invariant, test yang lulus setelah perubahan, dan konfigurasi/pemilik kode. Tidak perlu mengganti seluruh compiler atau menambah optimisasi yang tidak diminta.

## MDE14.06 — Gerbang kesiapan belajar dan kontribusi

| Tahap | Bukti yang diminta |
|---|---|
| Matematika | Definisi, derivasi, latihan, evaluasi |
| Prinsip komputasi dan representasi | Model dan batas komputasi |
| Arsitektur komputer | Model state/ISA/cache |
| C dan C++ | Fixture nyata compiler, ownership/lifetime |
| Compiler dan language design | IR nyata, evaluator/VM |
| Graphics dan Vulkan | CPU oracle, shader validation, software compute |
| Mesa | Source exact selected, model/test, runtime diagnostic dari paket software |

Jangan menyatakan full NIR unit test, perangkat AMD/Intel/NVIDIA, DRM submission, WSI, CTS atau build Mesa source telah diuji jika belum benar-benar dilakukan. Script source audit memeriksa file, tidak melakukan Meson setup pada tree yang diambil.

Untuk langkah karier berikut, ambil satu bug atau feature terdefinisi, periksa kebijakan upstream saat itu, buat reproduksi, baca source aktual, tulis perbaikan kecil yang kamu pahami sendiri dan uji lokal. Jangan mem-posting patch atau meminta maintainer review sebelum kamu siap bertanggung jawab atasnya.

### Latihan

1. Apa SHA256 archive membuktikan?
2. Mengapa source blob dibandingkan lagi dengan tag?
3. Apa beda source upstream dan packaged binary?
4. File mana yang mengandung lvp_compute_pipeline_init?
5. Apa peran lvp_spirv_to_nir?
6. Apa output lvp_shader_compile_stage?
7. Apa peran lvp_queue_init?
8. Apa yang dilakukan handle_dispatch?
9. Mengapa tidak menyimpulkan actual GPU executing dari source name?
10. Apa beda SPIR-V disassembly offline vs trace runtime?
11. Apa alasan process-local MESA_SPIRV_DEBUG?
12. Mengapa shader cache disable dapat membantu?
13. Berapa oracle expected untuk i=256?
14. Berapa banyak invocation invalid dari dispatch 5×64 untuk 257 elemen?
15. Mengapa dce model menjaga output?
16. Apa yang terjadi jika instruksi yang dibuang adalah barrier?
17. Mengapa metadata penting setelah pass?
18. Apa bukti bahwa test gagal sebelum fix?
19. Apa yang diperlukan untuk actual NIR pass test?
20. Apakah runtime packaged test berarti source build pass?
21. Bagaimana menyatakan klaim CTS yang jujur?
22. Apa yang belum diketahui tentang RADV/ANV/NVK dari Lavapipe?
23. Apa yang wajib dipertahankan saat optimizing driver?
24. Mengapa owner sebaiknya memahami patch sebelum kontribusi?
25. Bagaimana membedakan bug aplikasi Vulkan dari bug driver?

### Jawaban

1. Kesamaan byte archive terhadap digest resmi.
2. Membuktikan file yang dibaca cocok dengan release archive, bukan mirror fork.
3. Source upstream commit; package dibangun distro termasuk konfigurasi/patch sendiri.
4. src/gallium/frontends/lavapipe/lvp_pipeline.c.
5. Compile shader ke NIR, kaitkan state dan lowering.
6. Gallium compute/shader state yang dikembalikan backend sesuai cabang.
7. Inisialisasi queue common, context dan callback submit.
8. Mengisi grid dan memanggil Gallium launch_grid.
9. Source path bukan runtime trace; software driver berbeda dari GPU.
10. Offline menganalisis biner, runtime diagnostic muncul ketika translator berjalan dalam paket.
11. Membatasi perubahan behavior pada proses eksperimen.
12. Mengurangi peluang reuse disk cache melewati jalur yang ingin diamati, bukan jaminan semua cache kosong.
13. 775.
14. 63.
15. Hanya pure instruction yang tidak memengaruhi root dibuang, dependency ditelusuri.
16. Dapat merusak ordering/visibility; model tidak mencakup efek itu.
17. Analisis berikutnya harus tahu mana informasi masih valid.
18. Test terhadap revision awal, assertion yang sungguh gagal untuk bug dan log.
19. Build unit-test source dengan toolchain/dependency cocok, jalankan test actual dan simpan bukti.
20. Tidak.
21. Sebut suite/version/subset/platform/device dan status; full conformance membutuhkan bukti disyaratkan.
22. Vendor compiler, hardware, queue/DRM, performance dan capability aktual.
23. Semantik, valid usage, lifetime, error, synchronization; ukur perf setelah benar.
24. Agar dapat menjelaskan keputusan, review dan bertanggung jawab atas patch.
25. Validasi usage, reproduksi minimal, bandingkan implementasi dengan kontrak, periksa logs.

**Kredit.** K57 official Mesa upstream tag mesa-26.2.4, pinned 96cb43121031992b85767f9c1be8f3f48e22b1d2; actual lvp_pipeline.c/lvp_device.c/lvp_execute.c, nir_opt_dce.c dan spirv_to_nir.c sebagaimana hash di atas; release notes/archive SHA256. K54 Vulkan, K55 SPIR-V tools, K58 loader, K59 kernel DRM dan K60 CTS. Source/model/fixture dan runtime evidence adalah jenis berbeda; tidak ada klaim source build atau upstream patch.
