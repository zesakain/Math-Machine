# Bab 6.1 B — Semantik shader, specialization dan pipeline cache

## MDE06.06 — Subgroup, floating-point dan semantik memori

Subgroup adalah kelompok invocation yang dapat melakukan operasi kolektif sesuai kemampuan yang dilaporkan perangkat dan konfigurasi pipeline. Subgroup bukan selalu workgroup penuh, dan ukurannya tidak harus 32. Wave adalah istilah eksekusi tertentu pada arsitektur AMD; kernel/driver lain menggunakan istilah berbeda.

Ballot mengodekan predicate per lane menjadi bitmask. Shuffle memungkinkan pengambilan nilai dari invocation lain sesuai kontrak operasi. Bila hanya tiga lane aktif dari empat, mask hasil ballot untuk kondisi benar di lane 0 dan 2 adalah bit 0 dan 2 saja, jika dua lane itu aktif. Jangan membaca hasil shuffle dari lane yang tidak terdefinisi menurut aturan operasi.

Pada source RADV radv_shader.c, NIR pass nir_lower_subgroups diberi parameter subgroup_size dari nir->info.api_subgroup_size dan beberapa pilihan lowering tergantung target dan LLVM/ACO. Ini bukti configurable behavior, bukan jaminan ukuran subgroup tertentu pada semua GPU.

Floating point memiliki mode rounding, denormals, NaN, infinity dan signed zero. Kontrak SPIR-V serta Vulkan float controls menentukan kebebasan yang tersedia. Contoh aritmetika finite: (10^20 + (-10^20)) + 3 menghasilkan 3 pada model floating presisi biasa, sedangkan 10^20 + ((-10^20) + 3) dapat menghasilkan nol karena 3 hilang dalam pembulatan. Transformasi reassociation tidak otomatis sah untuk semua mode.

FMA dapat menghasilkan hasil berbeda dari mul lalu add karena membulatkan sekali, bukan dua kali. Compiler harus menghormati batas contraction, decoration dan float controls yang relevan, bukan menerapkan fast-math sepihak. ACO postprocess pinned memanggil insert_fp_mode jika program membutuhkan insertion, serta insert_waitcnt untuk kebutuhan target; tidak berarti setiap shader memerlukan semua langkah identik.

Memory semantics mencakup ordering, scope, availability/visibility dan atomic. Penjadwalan ulang store dan load yang berhubungan dapat mengubah hasil yang diizinkan. Barrier workgroup, subgroup collective, atomic dan pipeline barrier bukan substitusi otomatis. Barrier shader harus mengikuti aturan control-flow dan scope; jangan menambahkan atau menghapus secara spekulatif.

IR verifier dan validation layer membantu memeriksa bentuk/kontrak, tetapi tidak membuktikan semua pengurutan GPU benar. Uji race pada shader dengan program valid dan oracle, bukan mengharapkan hasil pasti dari data race.

## MDE06.07 — Specialization, linking dan pipeline key

Specialization constant memungkinkan konfigurasi tertentu dibaca saat pembuatan pipeline tanpa mengubah kode sumber shader. Contoh constant_id=7 memilih jumlah langkah tetap 4 atau 8. Nilai specialization berbeda dapat menghasilkan program berbeda. Jika backend menghilangkan cabang bergantung konstanta, cache tanpa nilai tersebut berpotensi mengembalikan kode salah.

Linking menyatukan informasi antar stage dan interface. Misalnya vertex output location 2 yang dibaca fragment harus sesuai aturan interface yang berlaku. Optimisasi antar-stage mungkin menghapus output yang tidak dipakai atau memilih layout internal. Library pipeline dan link-time optimization mempunyai syarat tersendiri; kode shader sama belum tentu cukup untuk kompatibilitas pipeline.

Pipeline key merupakan representasi input relevan untuk hasil kompilasi atau objek pipeline. Key berbeda berdasarkan lapisan: stage cache, IR cache, shader binary cache, dan pipeline cache dapat memakai field berbeda.

Pada pin, vk_pipeline_shader_stage_to_nir dalam vk_pipeline.c mengirim SPIR-V, stage, pName dan pSpecializationInfo ke vk_spirv_to_nir. Fungsi vk_pipeline_hash_shader_stage_blake3 menggabungkan flags tertentu, stage, hash module atau module identifier, robustness state jika ada, entry point, map entry specialization dan data, descriptor heap mapping bila ada, serta required subgroup size. Ini bukan daftar lengkap semua key backend.

RADV radv_hash_graphics_spirv_to_nir juga menggabungkan stage key, options, shader hash serta informasi layout set yang tersedia. radv_pipeline_graphics.c menggunakan cache NIR untuk tahap tertentu dan membedakan fast-linking serta retained shaders. Jadi key stage NIR, key backend dan pipeline hash merupakan tingkat yang berbeda.

**Prinsip desain:** data yang memengaruhi hasil harus berada dalam domain identitas key atau dijamin sama oleh konteks cache. Jangan hash pointer alamat proses, padding tanpa nilai pasti atau seluruh struct dari pengguna secara buta. Key canonical perlu encoding field yang konsisten. Jika keadaan dinamis tidak memengaruhi kompilasi, memasukkannya ke key compiled shader mungkin hanya mengurangi hit; jika berpengaruh, wajib dibedakan.

## MDE06.08 — Pipeline cache key, versi dan serialisasi

Cache menyimpan hasil kerja yang dapat digunakan ulang. *Serialization* berarti mengubah objek menjadi byte yang dapat disimpan atau dipindahkan, lalu direkonstruksi sesuai skema. Vulkan pipeline cache dapat membantu biaya pembuatan pipeline, tetapi data cache tidak dianggap binary portabel umum.

Mesa runtime vk_pipeline_cache.c mengisi header dengan header size/version, vendor id, device id dan UUID. Fungsi vk_pipeline_cache_load membaca header dan count, menolak overrun atau header yang tidak sama, lalu membaca tipe objek, panjang key dan data dengan alignment. Operasi per tipe melakukan deserialisasi; header yang benar saja tidak membuktikan isi objek valid.

Periksa batas panjang sebelum alokasi/deserialisasi. Data yang terpotong, versi tidak cocok atau key tidak sama harus menghasilkan cache miss/rejection yang aman, bukan eksekusi binary sembarang. Jangan mengimpor cache dari sumber tidak tepercaya.

Cache hit berkontrak equivalence terhadap kompilasi tanpa cache untuk input yang dicakup. Periksa golden output shader, cold/warm run dan invalidation. Perbedaan compiler revision, target feature, driver version atau UUID dapat membuat cache lama tidak cocok; jangan mengedit header untuk memaksa kompatibilitas.

Cache internal driver/disk dan VkPipelineCache milik aplikasi berbeda. Source vk_pipeline_cache.h mencatat weak-reference mode untuk deduplikasi internal serta batasnya. RADV serialisasi pipeline menyimpan referensi hash shader dan data; deserialisasi menolak jika referenced shader gagal diperoleh. Kode runtime cache lock menjaga tabel pada jalur yang relevan, tidak menetapkan semua aturan eksternal sinkronisasi aplikasi.

### Praktikum: model cache kecil

Ini format teaching orisinal, bukan format VkPipelineCache atau Mesa. Key JSON canonical mencakup target, stage, entrypoint, spec, layout, rounding, compiler. SHA-256 label digunakan sebagai hash deterministik; bukan klaim Mesa memakai SHA-256 pada lokasi tersebut. Byte record mempunyai magic, versi payload, key digest dan panjang payload. Parser menolak trailing data dan ketidaksesuaian key. Digest payload digunakan untuk mendeteksi perubahan tidak disengaja, bukan otentikasi keamanan.

<!-- python-test: mde06-cache-key-model -->
```python
import hashlib,json,struct
def digest(b):return hashlib.sha256(b).digest()
def key(cfg):
    return digest(json.dumps(cfg,sort_keys=True,separators=(",",":"),
                             allow_nan=False).encode("utf-8"))
base={"target":"toy-32","compiler":"toy-v1","stage":"compute",
      "entry":"main","spec":{"7":4},"layout":[[0,0,"storage"]],
      "rounding":"RTE"}
# Representation of one 32-bit specialization value.
def compile_model(cfg):
    n=cfg["spec"]["7"]
    return struct.pack("<I",n)
header=struct.Struct("<4sH32sI32s")
def save(cfg,body):
    return header.pack(b"DEMO",1,key(cfg),len(body),digest(body))+body
def load(cfg,record):
    if len(record)<header.size:return None
    magic,version,k,n,h=header.unpack_from(record)
    if magic!=b"DEMO" or version!=1 or k!=key(cfg):return None
    if n!=len(record)-header.size:return None
    body=record[header.size:]
    if digest(body)!=h:return None
    return body
body=compile_model(base)
record=save(base,body)
assert load(base,record)==body==b"\x04\x00\x00\x00"
assert key(dict(reversed(list(base.items()))))==key(base)
for field,value in [("target","toy-64"),("compiler","toy-v2"),
                    ("stage","vertex"),("entry","other"),
                    ("spec",{"7":8}),("layout",[[0,1,"storage"]]),
                    ("rounding","RTZ")]:
    cfg={**base,field:value}
    assert key(cfg)!=key(base)
    assert load(cfg,record) is None
assert compile_model({**base,"spec":{"7":8}})!=body
for i in range(len(record)):
    assert load(base,record[:i]) is None
assert load(base,record+b"x") is None
assert load(base,record[:-1]+bytes([1])) is None
bad_version=bytearray(record)
bad_version[4]=2
assert load(base,bad_version) is None
```

Fixture memeriksa satu format kecil, determinisme field order, perubahan key, truncation setiap prefix, panjang, payload checksum, dan versi. Tidak membuktikan cryptographic security atau parser Mesa. Producer malicious yang dapat menghitung ulang digest tidak dicegah dengan checksum ini.

## MDE06.09 — Debug, disassembly dan reproduktibilitas

Disassembly berarti menyajikan byte instruksi mesin sebagai mnemonic target. NIR dump memperlihatkan IR yang masih lebih abstrak; ACO dump menunjukkan backend IR; disassembly GPU menampilkan instruksi target. Ketiganya tidak dapat saling menggantikan.

Untuk investigasi shader salah:

1. Simpan shader sumber atau SPIR-V, specialization, pipeline layout/state, GPU/device features serta versi driver dan compiler.
2. Reproduksi outcome minimal dengan shader valid dan nilai expected. Catat apakah cold/warm cache.
3. Kumpulkan IR sebelum dan sesudah pass relevan dan disassembly jika driver menyediakan opsi.
4. Identifikasi transformasi pertama yang tidak sesuai oracle.
5. Buat regression dengan outcome, bukan hanya string opcode yang mungkin berubah secara sah.

Dokumentasi envvars.rst pinned mencatat RADV_DEBUG flags spirv, nir, ir, asm, shaderstats, preoptir, psocachestats serta stage flags seperti cs/ps. ACO interface source menyediakan dump_preoptir, record_ir, record_asm dan validasi RA tertentu. Opsi dapat bergantung pada build dan rilis.

Contoh diagnostik ilustratif, belum dieksekusi pada mesin ini:

```bash
RADV_DEBUG=cs,nir,ir,asm,shaderstats ./repro
```

Berlaku pada RADV dan konfigurasi yang mendukung flag. Jangan menjalankannya pada ICD Lavapipe lalu menyimpulkan tidak ada shader. Dump shader dapat mengandung kode aplikasi sensitif; arsipkan hanya yang diizinkan. Jangan menggunakan skip pass atau fullsync sebagai bukti bug telah diperbaiki; itu alat isolasi, dapat mengubah behavior/performance.

Reproducibility tidak berarti binary dari dua host pasti sama. Pastikan exact source pin, konfigurasi debug/release, cache, target ISA, LLVM version jika digunakan, driver/device properties dan commands. Hasil fungsional yang sama dapat dihasilkan oleh machine code berbeda.

### Locator K57

Official upstream base https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/ :

- src/amd/vulkan/radv_shader.c blob a60972a110a4fee8bf6c6fc07d00f2aa81e7c974, nir_lower_subgroups.
- src/amd/compiler/aco_interface.cpp blob 84a56cad109cf54cbf6bd91d37f43616c8cf60fe, insert_fp_mode/waitcnt/dump paths.
- src/vulkan/runtime/vk_pipeline.c blob 4c06e7db9067394192dd44f554a95f1c161e0855, vk_pipeline_shader_stage_to_nir dan vk_pipeline_hash_shader_stage_blake3.
- src/amd/vulkan/radv_pipeline_cache.c blob b7b72e4e8841f9ccd6ef56d29efa9247c1a215bb, radv_hash_graphics_spirv_to_nir, radv_pipeline_cache_object_deserialize dan cache stats.
- src/amd/vulkan/radv_pipeline_graphics.c blob 87f35f86835a00d03538bfad49b10e7a1a27abd6, NIR cache, fast linking, retained shader.
- src/vulkan/runtime/vk_pipeline_cache.c blob 97f184c1bc700b7900dc6a3f1a4610e2f33dc35a, vk_pipeline_cache_load, lookup, header.
- src/vulkan/runtime/vk_pipeline_cache.h blob 05f778b1a43d4ae891f50efffca5261238e682b0, struct cache dan weak_ref.
- docs/envvars.rst blob 068bd192bb268636afe2a2d53a36cba5da1e8a8b, RADV_DEBUG.


## Latihan bertahap

**L1.** Apa subgroup?

**L2.** Subgroup size selalu 32?

**L3.** Ballot lane0,2 true aktif?

**L4.** Apakah shuffle lane tidak aktif selalu valid?

**L5.** Apa float control?

**L6.** Apakah reassociation selalu aman?

**L7.** FMA membulatkan berapa kali pada model fused?

**L8.** Atomic menggantikan semua barrier?

**L9.** Shader barrier scope apa yang perlu dicek?

**L10.** Apa specialization constant?

**L11.** Konstanta 4 vs8 harus dipertimbangkan dalam key?

**L12.** Apa linking stage?

**L13.** Apakah shader code sama menjamin binary pipeline sama?

**L14.** Cache stage dan cache pipeline key identik?

**L15.** Apa entry point?

**L16.** Robustness configuration dapat memengaruhi codegen?

**L17.** Required subgroup size perlu identitas key bila berbeda?

**L18.** Mengapa jangan hash pointer proses?

**L19.** Apakah dynamic state wajib selalu masuk compiled shader key?

**L20.** Apa serialization?

**L21.** Apa fungsi version header?

**L22.** Vulkan pipelineCacheUUID bermakna apa?

**L23.** Header sama menjamin payload valid?

**L24.** Cache byte terpotong?

**L25.** Digest tanpa secret memastikan autentikasi?

**L26.** Cold run vs warm?

**L27.** Hash canonical reorder field JSON?

**L28.** Apakah fixture SHA-256 adalah format Mesa?

**L29.** Apakah driver disk cache sama dengan VkPipelineCache app?

**L30.** Weak-ref cache cocok menggantikan semua app cache?

**L31.** Apa disassembly?

**L32.** Apakah NIR dump machine code?

**L33.** Apa manfaat IR sebelum/ sesudah pass?

**L34.** RADV_DEBUG cocok untuk ICD apa?

**L35.** Skip pass membuat bug hilang berarti fix?

**L36.** Apa manfaat cold/warm comparison?

**L37.** Dua binary berbeda dapat sama secara fungsi?

**L38.** Apa reproduksi minimal?

**L39.** Mengapa jangan blind compare assembly string dalam regression?

**L40.** Apakah source audit sama dengan runtime test?

## Evaluasi mandiri

**E1.** Jelaskan kasus floating reassociation yang menghasilkan beda.

**E2.** Mengapa menghapus barrier shader karena output tampak sama berbahaya?

**E3.** Dua pipeline memiliki SPIR-V sama, local size specialization beda. Mengapa key hanya module hash salah?

**E4.** Key hanya pointer layout. Apa perbaikannya?

**E5.** Sebutkan perbedaan stage key dan pipeline key.

**E6.** Mengapa menaikkan versi format membuat cache miss aman?

**E7.** Berikan test truncation dan tampering untuk format model.

**E8.** Apa perbedaan checksum dan tanda tangan?

**E9.** Rancang investigasi shader output salah hanya warm cache.

**E10.** Mengapa membatasi klaim disassembly ke target dan revisi?

## Solusi latihan

**L1.** Kelompok invocation untuk operasi kolektif sesuai kemampuan.

**L2.** Tidak.

**L3.** Bit mask 0101 (5).

**L4.** Tidak; periksa semantik operasi.

**L5.** Mode dan aturan evaluasi floating-point yang relevan.

**L6.** Tidak, rounding dapat mengubah hasil.

**L7.** Sekali.

**L8.** Tidak.

**L9.** Execution dan memory scope serta semantics.

**L10.** Nilai yang ditentukan untuk spesialisasi pipeline.

**L11.** Ya jika memengaruhi hasil.

**L12.** Menyelaraskan interface/menggabungkan informasi yang relevan antar stage.

**L13.** Tidak.

**L14.** Tidak, layer berbeda.

**L15.** Fungsi shader yang dipilih saat pipeline creation.

**L16.** Ya.

**L17.** Ya bila memengaruhi hasil.

**L18.** Alamat dapat berubah tanpa perubahan isi semantik.

**L19.** Hanya bila memengaruhi hasil/identitas lapisan cache.

**L20.** Encoding objek ke byte.

**L21.** Menolak format cache yang tidak kompatibel.

**L22.** Identitas kompatibilitas cache menurut device/driver.

**L23.** Tidak.

**L24.** Tolak atau miss aman.

**L25.** Tidak.

**L26.** Cold tanpa hasil cache relevan; warm setelah priming.

**L27.** Pada fixture sama.

**L28.** Tidak.

**L29.** Tidak.

**L30.** Tidak, punya batas internal.

**L31.** Representasi mnemonic machine code.

**L32.** Tidak.

**L33.** Melacak transformasi pertama yang menyimpang.

**L34.** RADV; bukan Lavapipe.

**L35.** Tidak; hanya evidence isolasi.

**L36.** Memisahkan potensi cache dan jalur compile.

**L37.** Ya.

**L38.** Input dan langkah sesingkat mungkin yang memunculkan gejala.

**L39.** Instruction choice dapat berubah sah tanpa perubahan outcome.

**L40.** Tidak.

## Solusi evaluasi

**E1.** (1e20−1e20)+3 menghasilkan3; 1e20+(−1e20+3) dapat menghasilkan0 dalam presisi biasa.

**E2.** Satu run tidak membuktikan semua ordering valid; memory scope, control flow dan race perlu kontrak.

**E3.** Codegen dan dispatch requirements dapat berubah; cached binary dari konfigurasi lain tidak identik.

**E4.** Representasi canonical layout atau semantic identity yang stabil dan kompatibel.

**E5.** Stage key mencakup input kompilasi stage; pipeline key mencakup kombinasi serta state/linking yang relevan.

**E6.** Reader lama menolak record versi berbeda daripada menginterpretasikan skema yang salah.

**E7.** Potong setiap prefix; tambahkan trailing byte; ubah payload tanpa update digest; semua ditolak.

**E8.** Checksum mendeteksi perubahan tertentu; autentikasi membutuhkan key/trusted signature atau mekanisme sejenis.

**E9.** Bandingkan fresh/warm, exact stage inputs, key/UUID, dumps, invalidation; buat test outcome cold dan warm yang benar.

**E10.** Encoding, instruction selection, features dan debug flags bervariasi; hasil satu target tidak universal.

