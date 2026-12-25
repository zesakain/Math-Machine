# Bab 4.1 A — Front-end SPIR-V menuju NIR

Dalam bab ini kita membuka batas antara shader portable yang diserahkan aplikasi Vulkan dan representasi internal compiler Mesa. Tujuan kita bukan menghafal ribuan opcode, melainkan memahami invariant yang harus dipelihara ketika bentuk program berubah.

Rujukan kode Mesa dipatok pada tag mesa-26.2.4, tag object 3c479d6ab629eb9f6e2219fc77173058798e9795, commit 96cb43121031992b85767f9c1be8f3f48e22b1d2. Nama fungsi dan perilaku yang disebut merujuk revisi tersebut, bukan janji API internal tidak pernah berubah.

## MDE04.01 — Module, entry point, capability dan validasi SPIR-V

SPIR-V adalah representasi antara shader berbentuk stream word 32 bit. Module adalah unit yang memuat deklarasi dan instruksi, bukan satu invocation shader yang sedang berjalan.

Pada urutan word yang telah dinormalisasi byte order-nya, lima word header pertama adalah magic number, version, generator, bound ID, dan schema yang dicadangkan. Magic number yang diharapkan adalah 0x07230203.

Setiap instruksi mulai dengan satu word. Setengah atas 16 bit berisi word count termasuk word pertama itu; setengah bawah berisi opcode.

~~~math
\mathrm{header}=(\mathrm{count}\ll16)\mathbin{|}\mathrm{opcode}.
~~~

Untuk count=3 dan opcode=17, nilai word awal adalah 0x00030011.

Parser harus memastikan count positif dan tidak melampaui sisa word sebelum membaca operand. Mengetahui count dan opcode belum membuktikan tipe operand, ID atau semantik benar.

### Tiga lapisan aturan

1. SPIR-V menetapkan layout, aturan instruksi, SSA, tipe, structured control flow, dan capability.
2. Vulkan environment menambahkan aturan yang berlaku untuk stage, memory model, API version, fitur dan extension.
3. Implementasi tertentu mempunyai kemampuan yang dilaporkan dan dapat diaktifkan sesuai kontrak Vulkan.

Capability menyatakan kemampuan bahasa yang diperlukan module; mendeklarasikan capability bukan mengaktifkan fitur perangkat.

Entry point mengaitkan execution model, fungsi dan nama. Dalam module yang memuat dua entry point berbeda, pemilihan stage dan nama menentukan fungsi yang akan diterjemahkan. Bukan hanya memilih fungsi bernama main secara bebas.

Interface entry point SPIR-V 1.4 dan setelahnya mencakup global variables yang digunakan menurut aturan versi itu; jangan menganggap versi terdahulu mengharuskan daftar yang identik.

## MDE04.02 — Front-end Mesa spirv_to_nir

NIR adalah representasi antara yang dipakai oleh sebagian besar compiler shader Mesa. Front-end SPIR-V menafsirkan module dan mengubahnya menjadi nir_shader beserta struktur internal lain.

Pada kode revisi ini, fungsi spirv_to_nir di src/compiler/spirv/spirv_to_nir.c menerima pointer word, jumlah word, specialization, stage, nama entry point dan opsi SPIR-V/NIR.

Alur utamanya:

1. vtn_create_builder membangun konteks penerjemahan dan memeriksa bagian header.
2. vtn_foreach_instruction menelusuri instruksi. Handler terpisah memproses preamble, tipe, konstanta dan variable.
3. Penerjemah memilih entry point berdasarkan stage dan nama, lalu merekam execution mode.
4. Specialization diterapkan dalam proses penanganan konstanta. Execution mode yang memakai ID konstanta diinterpretasi setelah konstanta tersedia.
5. vtn_build_cfg membangun informasi graf fungsi. Fungsi yang direferensikan diterbitkan ke NIR.
6. Front-end melakukan penyesuaian graf/lowering awal dan validasi NIR pada titik yang ditentukan sumber.

Sumber juga menyediakan mode create_library dan pengecualian/workaround masalah kompatibilitas tertentu. Alur di atas merangkum jalur module shader Vulkan biasa, bukan semua cabang.

Terdapat tabel implemented_capabilities yang menjelaskan implementasi penerjemah, dan supported_capabilities yang mencerminkan opsi dukungan. Pada preamble, capability yang tidak diimplementasikan dapat memicu kegagalan; capability yang tidak didukung oleh opsi dapat dicatat sebagai warning. Jangan menyamakan pemeriksaan internal ini dengan validator Vulkan lengkap.

Di runtime Vulkan Mesa, kode yang dibaca dalam vk_shader.c memanggil vk_spirv_to_nir dengan stage, pName dan pSpecializationInfo, serta opsi yang dipilih driver. Sesudahnya dapat terdapat preprocessing dan lowering tambahan.

Compiler tidak mengeksekusi shader pada GPU selama membuat IR ini. Hasil penerjemahan merupakan program yang masih perlu melewati tahap optimasi dan backend sesuai driver.

## MDE04.03 — Tipe, storage class dan representasi pointer

Storage class mengelompokkan penggunaan penyimpanan dalam arti shader semantik: Function, Private, Workgroup, Input, Output, Uniform, StorageBuffer, dan lain-lain.

Dalam SPIR-V, pointer memiliki tipe dan storage class. Storage class bukan sekadar label debug; ia menentukan aturan akses, domain berbagi data, dan batas validitas.

Pada src/compiler/spirv/vtn_variables.c, vtn_storage_class_to_mode memetakan class ke mode internal vtn dan NIR menurut konteks. Contoh jalur yang diperiksa:

| SPIR-V | Mode NIR pada kasus sederhana terkait |
|---|---|
| Function | nir_var_function_temp |
| Workgroup | nir_var_mem_shared |
| StorageBuffer | nir_var_mem_ssbo |
| PhysicalStorageBuffer | nir_var_mem_global |
| Uniform dengan Block | nir_var_mem_ubo |

Uniform dapat dipetakan berbeda berdasarkan interface type dan dekorasi (misalnya bentuk lama BufferBlock atau environment lain). Tabel bukan kontrak satu-ke-satu semua versi dan storage class.

Fungsi vtn_handle_type membentuk tipe internal dari deklarasi SPIR-V, termasuk jenis scalar dan ukuran bit. Struktur vtn_value mencatat tipe dan kategori, misalnya constant, pointer, function, block atau SSA.

Pointer logis shader tidak otomatis menjadi alamat mesin sederhana. Ia dapat direpresentasikan melalui dereference terstruktur atau resource handle/offset sesuai opsi alamat untuk mode terkait. Lowering berikutnya menentukan representasi eksplisit yang diperlukan driver.

Dalam vtn_variables.c, vtn_pointer_to_deref memastikan pointer mempunyai representasi deref yang dibutuhkan. OpAccessChain diolah pada handler variable. Proses ini harus menjaga aturan layout, stride dan offset; bukan sekadar menjumlahkan semua indeks sebagai byte.

## MDE04.04 — SSA, CFG dan pemetaan phi

SSA berarti *Static Single Assignment*. Setiap ID hasil mempunyai satu definisi statis, tetapi eksekusi dinamis instruksi dalam loop dapat terjadi berkali-kali.

Control-flow graph atau CFG merepresentasikan blok dan successor. OpLabel memberi identitas blok, instruksi branch menentukan perpindahan kendali, dan OpSelectionMerge serta OpLoopMerge menambahkan struktur kontrol untuk environment yang mensyaratkannya.

OpPhi menyatakan nilai berdasarkan predecessor yang digunakan untuk masuk ke blok.

~~~text
entry: branch p ? left : right
left:  a = 6; goto join
right: b = 9; goto join
join:  x = phi[(a,left),(b,right)]
~~~

Jika kendali tiba dari left, x=6. Jika tiba dari right, x=9. Phi bukan eksekusi kedua cabang sekaligus.

### Perilaku penerjemah yang aktual

Di revisi Mesa ini, jangan mengira OpPhi langsung diterjemahkan menjadi instruksi nir_phi_instr pada setiap kasus. src/compiler/spirv/vtn_cfg.c menggunakan pendekatan sementara berupa variable lokal.

vtn_handle_phis_first_pass menciptakan temporary phi dan memuatnya di titik phi. vtn_handle_phi_second_pass memasang store nilai dari predecessor yang bersangkutan setelah emisi blok; predecessor unreachable yang belum diterbitkan dilewati.

vtn_function_emit memanggil emitter terstruktur atau, pada kasus khusus yang disebut kode, emitter tidak terstruktur. Ia menjalankan pass kedua phi dan beberapa penyesuaian lain.

Komentar kode menjelaskan bahwa SSA construction dari variable dapat diserahkan pada lowering variable-to-SSA, daripada mengulang analisis dominasi selama parsing. Ini merupakan keputusan implementasi, bukan aturan SPIR-V.

Dalam contoh di atas, penyimpanan sementara 6 atau 9 sebelum join dan pembacaan sesudah join mempertahankan nilai yang sesuai jalur. Untuk loop dan beberapa phi sekaligus, penanganan edge serta nilai lama membutuhkan perhatian lebih. Jangan menyusun pass sendiri hanya dari contoh diamond.

## MDE04.05 — Descriptor, resource index dan lowering akses

Shader menjelaskan descriptor menggunakan identitas logis: DescriptorSet, Binding, dan posisi array jika descriptor merupakan array.

Identitas (set 1, binding 4, elemen 2) bukan otomatis alamat GPU numerik. Pipeline layout dan mekanisme descriptor aktual menentukan bagaimana resource diakses.

Pada vtn_variables.c, handler dekorasi mengambil nilai set dan binding. Fungsi vtn_variable_resource_index menciptakan intrinsic nir_intrinsic_vulkan_resource_index, membawa source index array dan indeks metadata desc_set, binding, desc_type serta resource_type. Fungsi terkait membuat intrinsic load_vulkan_descriptor dengan tipe descriptor dan bentuk hasil menurut format alamat.

Penerjemah dapat pula mempertahankan metadata descriptor pada nir_variable. Ini masih representasi compiler, bukan bukti GPU telah membaca descriptor.

### Lowering lebih lanjut

Pada ANV, src/intel/vulkan/anv_nir_apply_pipeline_layout.c mempunyai fungsi anv_nir_apply_pipeline_layout yang menerima shader, device, robustness flags dan set layout. Kode itu mengumpulkan binding yang digunakan dan memetakan akses menurut struktur layout driver.

Rumus contoh pedagogis untuk descriptor data offset (bukan ABI ANV):

~~~math
o=b_s+b_k+i\,q+d.
~~~

$b_s$ adalah dasar set, $b_k$ dasar binding dalam set, q stride per descriptor, i indeks array, d offset field dalam descriptor.

Jika $b_s=128$, $b_k=64$, $i=3$, q=32 dan d=4, hasilnya 292 byte dalam model. Angka ini tidak boleh dipakai sebagai offset nyata ANV tanpa membaca layout dan kontrak backend.

NIR explicit I/O lowering juga mengubah akses deref tertentu menjadi operasi alamat yang lebih eksplisit menurut mode dan format alamat. Tahapan tersebut tidak mengizinkan menghilangkan aturan alignment, nonuniform indexing, robustness atau efek akses.

## MDE04.06 — Barrier, scope dan memory semantics

*Barrier* adalah pembatas yang menetapkan hubungan eksekusi atau akses memori tertentu. Kontraknya tidak sama dengan menghentikan seluruh GPU.

Tiga bagian harus dibedakan:

- Execution scope: kelompok invocation yang terlibat dalam sinkronisasi eksekusi.
- Memory scope: lingkup yang digunakan pengaturan akses memori.
- Memory semantics dan kategori storage: ordering serta jenis memori yang dicakup.

OpMemoryBarrier membawa memory scope dan semantics. OpControlBarrier membawa execution scope, memory scope dan semantics.

Acquire dan Release berkaitan dengan ordering, visibility serta hubungan sinkronisasi sesuai memory model. Jangan mendefinisikannya semata-mata sebagai flush seluruh cache.

### Pembacaan source Mesa

Pada spirv_to_nir.c, fungsi vtn_handle_barrier mengambil nilai operand konstanta bagi scope dan semantics. vtn_translate_scope memetakan scope seperti Workgroup ke SCOPE_WORKGROUP.

vtn_mem_semantics_to_nir_mem_semantics mengubah ordering menjadi flag NIR_MEMORY_ACQUIRE, NIR_MEMORY_RELEASE, dan kombinasi terkait. vtn_mem_semantics_to_nir_var_modes memetakan kategori storage, misalnya WorkgroupMemory ke nir_var_mem_shared.

Akhir jalur yang relevan membentuk nir_barrier dengan parameter memory/execution scope, semantics dan mode memori. Source juga mempunyai penyederhanaan barrier dan workaround untuk kasus tertentu, termasuk sejarah generator shader. Hal itu bukan izin menghapus barrier secara umum.

Contoh abstrak: invocation A menulis nilai ke shared workgroup memory, kemudian semua anggota kelompok menjalankan barrier yang sah. Invocation B membaca setelah barrier. Jika scope dan semantics tepat untuk akses ini, kita mengharapkan hubungan sinkronisasi sesuai memory model.

Jika hanya A memasuki control barrier dan B tidak mencapai barrier yang dipersyaratkan, program dapat melanggar syarat uniformity. Jika memory mode yang relevan hilang, ordering yang dimaksud tidak otomatis berlaku.

Barrier shader juga berbeda dari barrier/synchronization API Vulkan antara command atau queue. Barrier workgroup tidak menyinkronkan dua dispatch terpisah secara otomatis.

## MDE04.07 — Specialization constants

Konstanta specialization memiliki nilai default dalam module dan dapat diberi nilai akhir ketika tahap shader disiapkan sesuai API. Ia bukan uniform yang boleh berubah bebas setiap draw tanpa perubahan state kompilasi.

SpecId adalah identitas eksternal yang menghubungkan konstanta specialization dengan value eksternal. Ia berbeda dari result ID SPIR-V.

Dalam Vulkan, VkSpecializationInfo memuat data bytes dan array map entry. Setiap entry memetakan constantID ke offset dan size di dalam buffer data. Perlu mematuhi syarat ukuran, batas dan keunikan ID; boolean memakai ukuran VkBool32.

Pada spirv_to_nir.c, spec_constant_decoration_cb membaca SpecId dan mencocokkan id entry specialization. Handler konstanta mengisi nilai sesuai tipe bit dan dekorasi terkait.

Misal konstanta shader default W=8 dengan SpecId 3. Specialization memberi 16 untuk ID itu, kemudian ekspresi konstanta yang memakai W ikut menggunakan nilai baru. Bila W mempengaruhi workgroup size melalui mekanisme execution mode yang sah, ukuran workgroup dapat berubah; ini tunduk pada limit perangkat.

Konstanta biasa OpConstant tidak boleh dianggap sebagai patch target bebas untuk mengganti nilai setelah transform yang sudah mengandalkannya.

Cache shader perlu menghormati specialization dan opsi kompilasi yang mempengaruhi hasil. Tidak cukup berasumsi hash module tanpa specialization selalu mengidentifikasi binary akhir.

## MDE04.08 — Stage-specific lowering

Shader stage mengubah kontrak operasi. Vertex shader, fragment shader, compute shader, dan stage lainnya memiliki execution model, built-ins, input/output serta keterbatasan berbeda.

NIR menyimpan informasi stage, sehingga pass dapat memilih transform yang sah untuk stage tersebut.

Dalam spirv_to_nir.c, vtn_handle_execution_mode memeriksa stage sebelum menerapkan mode fragment seperti EarlyFragmentTests atau OriginUpperLeft. Handler lain mengolah execution mode yang bergantung pada ID setelah konstanta tersedia. Pada jalur compute, workgroup size dan aturan subgroup menjadi aspek penting.

Descriptor dan I/O lowering dapat berlangsung pada tahap berbeda sesuai driver. Tidak setiap operasi lowering tersedia atau harus diterapkan bagi setiap shader. Misalnya mengubah sebuah akses input vertex menjadi interpolasi fragment tidak mempertahankan semantik stage.

Perhatikan juga OpKill, demote dan terminate. Operasi tersebut berbeda pada kontrak kelanjutan invocation dan helper. Sumber mempunyai workaround khusus generator dan opsi yang relevan; jangan menyalin kebijakan tersebut ke semua operasi tanpa prasyarat.

Untuk bug perbedaan stage, simpan entry point yang tepat, specialization, pipeline state yang mempengaruhi shader, serta revisi driver. Dump satu module tidak selalu cukup mereproduksi masalah.

## MDE04.09 — Diagnosis, validasi dan batas robustness

*Diagnostic* berarti keterangan yang membantu menemukan penyebab masalah. *Robustness* berarti kontrak perilaku untuk kondisi akses tertentu sesuai fitur yang digunakan, bukan janji bahwa setiap shader invalid akan bekerja.

Source spirv_to_nir.c memiliki offset instruksi SPIR-V dan informasi lokasi yang dapat dipakai dalam laporan. _vtn_fail mencatat kegagalan parse, dapat melakukan dump menurut opsi debug, dan melalui mekanisme fail_jump dapat mengembalikan NULL dari jalur penerjemahan tertentu.

Hal ini tidak membuktikan seluruh input invalid ditangani tanpa crash. SPIR-V dan Vulkan menetapkan tanggung jawab valid usage bagi aplikasi; front-end bukan security sandbox untuk arbitrary bytes.

Workflow diagnosis yang aman untuk shader lokal milik sendiri:

1. Catat revisi Mesa, driver, stage, entry point, API version, feature dan pipeline options.
2. Simpan module kecil yang diperbolehkan dibagikan; disassemble dengan SPIRV-Tools.
3. Jalankan spirv-val dengan target environment Vulkan yang tepat.
4. Jika valid, bandingkan NIR sebelum/sesudah pass yang dicurigai.
5. Uji hasil yang dapat diamati, bukan hanya jumlah instruksi atau ketiadaan crash.

Dokumentasi SPIR-V Debugging Mesa menyebut shader capture melalui MESA_SPIRV_DUMP_PATH dan pembatasan terkait cache. Gunakan hanya shader yang memang berhak diperiksa; hindari menyimpan atau membagikan proprietary shader tanpa izin. Contoh command lokal yang belum dijalankan:

~~~sh
spirv-dis owned_shader.spv -o owned_shader.spvasm
spirv-val --target-env vulkan1.3 owned_shader.spv
~~~

Pilih target environment menurut aplikasi, bukan selalu vulkan1.3. Validation sukses tidak membuktikan kecocokan pipeline layout aktual, semua perilaku runtime, atau kebenaran hasil visual.

### Fixture CPU pedagogis

Model ini hanya memeriksa framing word, representasi spec map sederhana, dan nilai phi abstrak. Ia bukan parser SPIR-V lengkap; opcode contoh dipakai hanya untuk frame, tidak untuk menjalankan shader.

<!-- python-test: mde04-spirv-frame-phi -->
~~~python
MAGIC = 0x07230203

def frame(op, count):
    assert 0 <= op < 65536 and 1 <= count < 65536
    return (count << 16) | op

def scan(words):
    if len(words) < 5 or words[0] != MAGIC or words[4] != 0:
        raise ValueError("invalid modeled header")
    at = 5
    out = []
    while at < len(words):
        n, op = words[at] >> 16, words[at] & 0xFFFF
        if not 1 <= n <= len(words)-at:
            raise ValueError("invalid frame")
        out.append((op, tuple(words[at+1:at+n])))
        at += n
    return out

header = [MAGIC, 0x00010300, 0, 12, 0]
assert frame(17, 3) == 0x00030011
assert scan(header + [frame(17, 2), 1]) == [(17, (1,))]
for bad in ([17], [frame(17, 4), 1]):
    try:
        scan(header + bad)
    except ValueError:
        pass
    else:
        raise AssertionError("accepted broken framing")

def choose_phi(pred, values):
    if pred not in values:
        raise ValueError("missing predecessor")
    return values[pred]

assert choose_phi("left", {"left": 6, "right": 9}) == 6
assert choose_phi("right", {"left": 6, "right": 9}) == 9

def spec(defaults, overrides):
    return {k: overrides.get(k, v) for k, v in defaults.items()}

assert spec({3: 8, 9: 4}, {3: 16, 7: 99}) == {3: 16, 9: 4}

def descriptor_offset(setbase, bindingbase, index, stride, field):
    return setbase + bindingbase + index*stride + field

assert descriptor_offset(128, 64, 3, 32, 4) == 292
~~~

Fixture ini sengaja tidak mengklaim bahwa header dan frame yang diterima merupakan shader legal. Ia menguji invariant yang lebih kecil: batas pembacaan word, pemilihan phi sesuai predecessor, penggantian konstanta yang dikenali, dan perhitungan offset model.

## Latihan bertahap

1. Berapa lebar word SPIR-V?
2. Berapa word header module?
3. Apa magic number SPIR-V dalam model ini?
4. Di bit mana word count?
5. Jika word count nol, apa respons parser framing?
6. Header instruksi count=2 opcode=5 dalam heksadesimal?
7. Jika word count 4 dan sisa 3, apa kesimpulan?
8. Apakah capability mengaktifkan feature device?
9. Mengapa validasi SPIR-V universal saja belum cukup untuk Vulkan?
10. Apa dua informasi yang memilih entry point?
11. Apa tugas vtn_create_builder?
12. Apa tugas vtn_foreach_instruction?
13. Apa bentuk keluaran spirv_to_nir?
14. Apakah kode itu langsung mengeksekusi invocation shader pada GPU?
15. Apa beda implemented_capabilities dan supported_capabilities pada source?
16. Function storage class dipetakan ke mode apa pada kasus sederhana?
17. Workgroup ke mode mana?
18. StorageBuffer ke mode mana?
19. Mengapa Uniform tidak selalu mempunyai mapping tunggal?
20. Apakah semua pointer SPIR-V adalah raw machine address?
21. Apa arti SSA?
22. Apa fungsi OpPhi?
23. Dalam contoh diamond, jika berasal dari right, berapa x?
24. Apakah source VTN revisi ini langsung membuat NIR phi untuk setiap OpPhi?
25. Apa tugas pass kedua phi?
26. Descriptor set=1, binding=4, array element=2 adalah apa: alamat fisik atau identitas logis?
27. Hitung offset model dengan setbase 16, bindingbase 32, i=2, stride=16, field=4.
28. Mengapa hasil offset soal 27 tidak boleh dianggap ABI ANV?
29. Apa beda execution scope dan memory scope?
30. Apakah OpMemoryBarrier selalu mempunyai execution scope operand terpisah?
31. WorkgroupMemory dipetakan ke mode NIR mana?
32. Apakah barrier Workgroup otomatis menyinkronkan dispatch berikutnya?
33. Apa risiko control barrier tidak dicapai invocation yang wajib berpartisipasi?
34. Apa beda SpecId dan result ID?
35. Jika tidak ada override, dari mana nilai specialization berasal?
36. Mengapa shader cache perlu mempertimbangkan specialization?
37. Apakah mode EarlyFragmentTests cocok untuk semua stage?
38. Apakah semua lowering berlaku untuk semua stage?
39. Apakah spirv-val yang berhasil membuktikan pipeline layout cocok?
40. Apakah robustness mengizinkan arbitrary invalid module?

## Pembahasan latihan

1. 32 bit.
2. Lima.
3. 0x07230203 pada word yang telah dinormalisasi.
4. 16 bit atas word instruksi.
5. Tolak frame; parser tidak boleh melangkah dengan count nol.
6. 0x00020005.
7. Frame terpotong dan harus ditolak.
8. Tidak.
9. Vulkan environment menambahkan syarat stage, version, capability, feature dan lain-lain.
10. Stage/execution model dan nama.
11. Membangun konteks front-end serta memeriksa header terkait.
12. Menelusuri word instruksi dan menjalankan handler.
13. nir_shader atau NULL pada jalur kegagalan terkait.
14. Tidak; ia membangun representasi compiler.
15. Yang pertama kemampuan parsing/lowering yang diimplementasi front-end, yang kedua dukungan berdasarkan opsi perangkat/environment.
16. nir_var_function_temp.
17. nir_var_mem_shared.
18. nir_var_mem_ssbo.
19. Interface type, dekorasi dan environment turut menentukan mapping.
20. Tidak; dapat berupa pointer logis, deref, resource handle/offset dan representasi lainnya.
21. Static Single Assignment.
22. Memilih nilai yang terkait dengan predecessor aktual.
23. 9.
24. Tidak. Source memakai variable temporer kemudian mekanisme lowering SSA.
25. Memasang store pada predecessor yang relevan.
26. Identitas logis.
27. $16+32+2(16)+4=84$ byte pada model.
28. ABI aktual bergantung pada pipeline layout, device dan representasi driver.
29. Execution scope mengatur partisipasi eksekusi; memory scope mengatur lingkup relevan semantik akses memori.
30. Tidak; ia memiliki memory scope dan semantics.
31. nir_var_mem_shared.
32. Tidak.
33. Pelanggaran syarat uniformity/sinkronisasi dan perilaku yang tidak dijamin.
34. SpecId dipakai untuk override eksternal; result ID menamai hasil/deklarasi dalam module.
35. Nilai default module.
36. Binary dan IR yang dihasilkan dapat berbeda.
37. Tidak, mode itu terkait fragment.
38. Tidak; setiap pass mempunyai syarat.
39. Tidak, kecocokan runtime memerlukan informasi lain.
40. Tidak.

## Evaluasi mandiri

1. Header instruksi 0x0005002A. Temukan count dan opcode. Jika sisa stream hanya 4 word, apa yang harus dilakukan?
2. Module memakai capability yang dikenali penerjemah tetapi fitur Vulkan terkait belum diaktifkan. Bedakan validasi format, kemampuan front-end, dan valid usage.
3. Jelaskan jalur spirv_to_nir dari header hingga fungsi diterbitkan dan validasi NIR, tanpa menyatakan bahwa backend GPU sudah selesai.
4. Bandingkan akses ke Workgroup dan StorageBuffer. Mengapa storage class perlu dipertahankan selama lowering pointer?
5. Pada diamond, left=13, right=21, join memiliki phi dua predecessor. Gambarkan mekanisme temporary pada VTN Mesa revisi ini; jelaskan mengapa membaca temporary tanpa store pada salah satu jalur salah.
6. Hitung offset contoh dengan setbase 80, bindingbase 48, index 4, stride 24, field 8. Apa metadata yang harus dipertahankan jika descriptor array di-lower?
7. Invocation A menulis Workgroup memory lalu menjalankan control barrier; invocation B tidak masuk barrier yang sama karena cabang berbeda. Apakah membaca hasil pada B aman berdasarkan barrier A saja? Jelaskan.
8. SpecId 5 default 12. Map entry id 5 memberi 24. Ada pula entry id 8 yang tidak digunakan. Apa nilai konstanta terkait dan alasan memperhitungkan specialization dalam cache?
9. Module memuat vertex dan fragment entry. Sebuah pass mengasumsikan EarlyFragmentTests berlaku untuk semua fungsi. Mengapa salah, dan informasi apa dibutuhkan untuk diagnosis?
10. Buat rencana isolasi bug hasil shader valid tetapi salah setelah lowering. Sebutkan tiga jenis bukti yang harus dibedakan.

## Pembahasan evaluasi

**1.** Count=5, opcode=0x002A=42. Sisa 4 tidak cukup memuat instruksi. Parser framing harus menolak sebelum membaca operand yang tidak tersedia.

**2.** Header dan framing dapat benar; aturan universal instruksi juga mungkin terpenuhi. Implemented capability hanya menunjukkan penerjemah mengenali kemampuan tertentu. Valid usage Vulkan tetap bergantung pada versi/extension/fitur yang benar-benar tersedia dan diaktifkan, serta aturan environment. Jangan mengganti validasi dengan warning internal.

**3.** Buat builder dan periksa header, baca preamble dan pemilihan entry point, execution mode awal, konstanta/tipe/variable dengan specialization, mode berdasarkan ID, bangun CFG, emisi fungsi yang dibutuhkan, penyesuaian awal dan validasi NIR yang ditetapkan. Hasilnya IR internal, bukan machine code atau bukti shader telah dirender.

**4.** Workgroup memetakan ke shared mode, digunakan anggota kelompok sesuai aturan sinkronisasi. StorageBuffer memetakan ke SSBO mode dengan layout dan akses descriptor terkait. Menyamakan bentuk alamat tanpa menjaga mode dapat mengubah aturan visibility, alignment, scope, dan akses yang relevan.

**5.** Buat temporary lokal untuk hasil phi. Left menyimpan 13 dan right menyimpan 21. Join memuat temporary. Jika right hilang store, pembacaan pada jalur itu tidak lagi mewakili OpPhi; nilai sebelumnya atau tak terdefinisi dapat muncul. Mekanisme real VTN menggunakan pass pertama/dua dan lowering SSA kemudian, bukan membangun temporary sembarang tanpa analisis edge.

**6.** $80+48+4(24)+8=232$ byte. Set, binding, index, descriptor type, format alamat serta syarat akses seperti nonuniform/robustness perlu dipertahankan menurut desain driver. Formula hanya model edukasi.

**7.** Tidak. Control barrier memerlukan partisipasi sesuai execution scope dan syarat uniformity. Memory ordering/visibility juga terkait memory scope dan semantics. Barrier yang hanya dijalankan A tidak memberikan jaminan sinkronisasi lengkap tersebut.

**8.** SpecId 5 menjadi 24. Map entry yang tidak digunakan tidak mempengaruhi konstanta yang dideklarasikan. Binary hasil dapat berubah karena konstanta mempengaruhi folding, ukuran atau alur. Identitas cache harus membedakan konfigurasi yang mempengaruhi hasil sesuai kontrak.

**9.** Execution mode melekat pada entry point dan stage terkait. EarlyFragmentTests bukan mode vertex. Catat pilihan nama/stage, module version, specialization, pipeline state, pass dan revisi Mesa. Periksa metadata stage pada shader yang benar.

**10.** Pertama verifikasi module legal dengan target environment. Kedua bandingkan IR yang valid secara struktural sebelum/sesudah pass dan periksa invariants seperti dominance, descriptor mapping serta efek. Ketiga uji hasil teramati dengan reproducible shader dan pipeline kecil. Legal SPIR-V, valid NIR, dan hasil runtime benar adalah bukti berbeda; lulus salah satunya tidak otomatis meluluskan yang lain.

## Jejak sumber aktual

**K57 Mesa 26.2.4**, commit 96cb43121031992b85767f9c1be8f3f48e22b1d2. Source bytes dibaca melalui mirror GitHub chaotic-cx/mesa-mirror untuk commit yang sama, dengan locator resmi upstream berikut; kesamaan archive resmi harus diperiksa tersendiri pada gate.

- [src/compiler/spirv/spirv_to_nir.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/spirv/spirv_to_nir.c), blob eea1dc99dd4ee58cd6b66a966ce4a6975ef3d689, spirv_to_nir, vtn_create_builder, vtn_foreach_instruction, vtn_handle_entry_point, vtn_handle_preamble_instruction, vtn_handle_type, spec_constant_decoration_cb, vtn_handle_barrier, vtn_translate_scope, vtn_mem_semantics_to_nir_mem_semantics, vtn_mem_semantics_to_nir_var_modes, vtn_handle_execution_mode, _vtn_fail.
- [src/compiler/spirv/vtn_variables.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/spirv/vtn_variables.c), blob 399a6e35aac9cf1f76f711d23471e5bc51b7327f, vtn_storage_class_to_mode, vtn_pointer_to_deref, vtn_handle_variables, vtn_variable_resource_index, descriptor decoration and load intrinsic.
- [src/compiler/spirv/vtn_cfg.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/spirv/vtn_cfg.c), blob 9a58eec01751c7b38d8223c3b46fabad10304b06, vtn_build_cfg, vtn_handle_phis_first_pass, vtn_handle_phi_second_pass, vtn_function_emit.
- [src/compiler/spirv/nir_spirv.h](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/spirv/nir_spirv.h), blob 8f604e5b169f1c5706fc4bbb991d508c39a42b19, nir_spirv_specialization, spirv_to_nir_options.
- [src/vulkan/runtime/vk_shader.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/vulkan/runtime/vk_shader.c), blob 6354e51d364cd2f92314ac4e55143dc3b5c73d79, jalur vk_spirv_to_nir dan preprocess_nir. [src/compiler/nir/nir_lower_explicit_io.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir_lower_explicit_io.c), blob 143a9c83af896d20e88eb700bafc13fb085d7806, nir_lower_explicit_io. [src/intel/vulkan/anv_nir_apply_pipeline_layout.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/intel/vulkan/anv_nir_apply_pipeline_layout.c), blob d77dce1c1c9b8beb8c591d0bbb664deb3daa9742, anv_nir_apply_pipeline_layout, pemeriksaan intrinsic resource_index/load_vulkan_descriptor. Rujukan ANV adalah contoh driver tertentu.
- Dokumentasi resmi Mesa [Vulkan Runtime](https://docs.mesa3d.org/vulkan/index.html), pembuka arsitektur; [SPIR-V Debugging](https://docs.mesa3d.org/spirv/index.html), bagian capture dan cache.

**K55** [SPIR-V 1.6 rev 9 Unified Specification](https://registry.khronos.org/SPIR-V/specs/unified1/SPIRV.html), §2.3–2.4 framing/logical layout, §2.12 Specialization, SpecId, dan bagian instruksi OpPhi/OpControlBarrier (struktur yang digunakan). 

**K54** Vulkan-Docs snapshot 52a587d618bb7be59f3ed023843ac813c65c2247: [appendices/spirvenv.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/appendices/spirvenv.adoc) blob 7ead09935c3b938771cb4f3ccbf859b684781399, Vulkan Environment for SPIR-V, capability dan valid usage; [chapters/pipelines.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/pipelines.adoc), blob 97c35f7acc3dc16091ff7d7525b83af320330af3, VkSpecializationInfo dan VkSpecializationMapEntry.

Naskah dan fixture ini tidak menyalin implementasi Mesa, tidak mengeksekusi penerjemah pada input invalid, dan tidak mengklaim telah menguji driver, GPU, atau seluruh SPIR-V validator. Yang dibuktikan adalah konsep dan model terbatas, sedangkan locator sumber menyatakan perilaku code path yang diperiksa.
