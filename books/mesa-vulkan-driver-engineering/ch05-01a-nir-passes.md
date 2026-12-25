# Bab 5.1 A — Struktur NIR, optimasi dan regression test

NIR bukan sekadar teks assembly. Ia mempunyai struktur data, keterkaitan definisi-penggunaan, control-flow graph, dan metadata hasil analisis. Mengubah satu instruksi dapat memerlukan pembaruan beberapa struktur.

Kita memakai Mesa 26.2.4 commit 96cb43121031992b85767f9c1be8f3f48e22b1d2 untuk simbol internal. Kode latihan CPU merupakan model terbatas, bukan implementasi Mesa.

## MDE05.01 — nir_shader, function dan block

NIR adalah intermediate representation yang dipakai banyak driver Mesa untuk optimasi serta lowering shader.

Pada nir.h revisi ini, nir_shader memuat daftar variable, daftar fungsi dan shader_info, bersama opsi compiler yang berhubungan dengan driver.

nir_function mendeskripsikan fungsi, termasuk parameter dan penanda entry point. Implementasinya disimpan dalam nir_function_impl; nilainya dapat null untuk fungsi yang hanya dideklarasikan.

nir_function_impl memiliki body control-flow nodes, daftar locals, end block, indeks alokasi definisi SSA dan valid_metadata.

nir_block menyimpan daftar nir_instr, predecessor/successor, dan beberapa informasi analisis seperti immediate dominator. Blok bukan objek memori GPU, dan indeks blok bukan alamat mesin.

```text
nir_shader
  function main
    implementation
      block entry
      if (...)
        then block
        else block
      block join
```

NIR mempunyai bentuk control flow terstruktur dan, pada keadaan tertentu, bentuk tidak terstruktur dengan aturan validasi berbeda. Jangan menganggap setiap block NIR berisi terminator eksplisit yang sama dengan LLVM.

Gunakan helper control-flow/builder yang sesuai, bukan menghubungkan linked list secara sembarang.

## MDE05.02 — SSA definition, use dan ALU

nir_def adalah definisi SSA. Di revisi yang diperiksa, ia mencatat jumlah komponen, ukuran bit, indeks dan daftar use, bersama informasi analisis divergence.

nir_src menunjuk nilai yang digunakan oleh instruksi atau kondisi if. Ketika mengganti suatu use, daftar penggunaan definisi lama dan baru perlu ikut diperbarui.

```text
v0 = constant 3
v1 = constant 7
v2 = iadd v0, v1
output v2
```

Jika v2 diganti dengan definisi konstanta 10, penggunaan yang relevan harus diarahkan ke definisi pengganti. Mengubah raw pointer saja dapat merusak use-list.

nir.h menyediakan helper seperti nir_src_rewrite dan nir_def_rewrite_uses yang menangani hubungan use. Definisi pengganti tetap harus memenuhi dominance dan bentuk nilai yang dipersyaratkan oleh pengguna.

### ALU dan tipe

ALU (*arithmetic logic unit*) adalah keluarga operasi aritmetika dan logika. Dalam NIR, operasi ALU bersifat murni terhadap operand dan kontrak operasi.

Nilai SSA NIR terutama mempunyai jumlah komponen dan bit size, bukan tipe semantik lengkap seperti float atau int yang melekat pada setiap definisi. Opcode dan metadata nir_op_info menentukan interpretasi bit.

Pola bit 0x3f800000 dapat dibaca sebagai integer atau float sesuai opcode. Ia tidak otomatis bernilai 1 dalam setiap konteks; dalam IEEE-754 float32 pola itu mewakili 1.0.

Swizzle memilih komponen sumber. Misalkan vector (4,9) digunakan dengan swizzle (1,0). Operand efektif adalah (9,4). Mengganti sumber tanpa mempertahankan pemilihan komponen dapat salah walaupun indeks definisinya masih valid.

ALU juga mempunyai flag precision/float-control dan integer wrapping tertentu. Jangan melakukan simplifikasi FP dengan hukum aljabar real tanpa memeriksa NaN, infinity, signed zero, rounding atau kontrol lainnya yang relevan.

## MDE05.03 — Control flow, dominance dan phi

nir_if membawa kondisi dan daftar then/else control-flow. nir_loop menyatakan struktur loop. Blok memiliki hubungan predecessor yang dipelihara oleh helper IR.

Dalam graf diamond, definisi yang hanya muncul pada jalur kiri tidak otomatis mendominasi join karena jalur kanan dapat sampai tanpa definisi itu.

nir_phi_instr menyimpan definisi hasil dan daftar nir_phi_src. Setiap source mempunyai kaitan dengan predecessor. Pembaca phi memilih nilai berdasarkan edge masuk.

```text
left:  t = 4
right: f = 11
join:  u = phi[left: t, right: f]
```

Menghapus predecessor right dari CFG tetapi membiarkan incoming f menghasilkan struktur yang tidak konsisten. Sebaliknya mengganti phi dengan t membutuhkan bukti bahwa setiap eksekusi relevan memperoleh t atau predecessor lain tidak lagi mungkin dijangkau.

Pada nir_validate.c, validate_phi_instr mengecek jumlah sumber phi terhadap jumlah predecessor. Pemeriksaan source dilakukan terkait predecessor agar tidak keliru memeriksa penggunaan phi sebagai penggunaan biasa di join.

Def-use dominance ordinary mengharuskan definisi tersedia sebelum use; untuk phi, posisi sumber berkaitan dengan edge, bukan sekadar nomor baris phi. Gunakan helper yang tepat ketika memindahkan atau menyisipkan blok.

Validasi struktur hanya salah satu syarat; phi yang structurally valid masih bisa memilih nilai salah bila source dipasangkan ke predecessor yang salah.

## MDE05.04 — Intrinsic instruction dan texture instruction

Intrinsic adalah instruksi dengan makna khusus dalam suatu IR. Nama ini tidak berarti otomatis satu instruksi hardware.

NIR intrinsic merepresentasikan operasi seperti load/store, akses variable, system value, dan barrier. Sumber dan konstanta indeks mempunyai makna tertentu menurut intrinsic opcode.

Sebagian intrinsic dapat dieliminasi ketika hasil tidak digunakan, sebagian memiliki efek yang harus dipertahankan. Metadata intrinsic memberi informasi seperti apakah instruksi dapat dieliminasi atau direorder dalam syarat yang berlaku.

Perhatikan dua load dari lokasi sama dengan store di antaranya. Walaupun alamat sama, penggabungan load tidak sah jika nilai memori dapat berubah. Tidak boleh memperlakukan semua intrinsic sebagai ALU murni.

### Texture instruction

NIR menyediakan nir_tex_instr tersendiri karena kombinasi operasi tekstur banyak. Selain kumpulan source, setiap source mempunyai jenis, seperti coordinate, lod, derivative, texture index/deref/handle atau sampler index/deref/handle.

Texture dan sampler direpresentasikan terpisah. Ini diperlukan pada Vulkan: image dan sampler dapat dikombinasikan dengan cara berbeda.

Informasi dimensi sampler, tipe hasil dan parameter operasi turut memberi makna. Jika resource sudah menjadi index atau handle tanpa tipe variabel awal, informasi tersebut masih diperlukan.

Mengubah texture op implicit LOD menjadi explicit LOD tidak sah sembarangan. Derivative, stage, helper invocation, koordinat dan filter yang diharapkan harus sesuai. Dokumentasi Mesa mencatat nir_lower_tex sebagai lowering berbagai operasi kompleks menjadi bentuk yang didukung hardware, dengan opsi.

## MDE05.05 — Metadata, preservation dan invalidasi

Metadata analisis adalah fakta turunan tentang IR. Misalnya block index, dominance, liveness, instr index, divergence dan loop analysis.

nir_metadata_require(impl, required, ...) menghitung metadata yang diminta jika belum valid. Untuk loop analysis ada opsi tambahan yang memengaruhi hasil.

Pada nir_metadata.c revisi ini, nir_progress(progress, impl, preserved) menyatakan kemajuan dan metadata yang tetap sah. Jika progress false, semua metadata aktual dipertahankan; jika true, informasi yang tidak dinyatakan preserved dibuang dari valid_metadata.

Secara himpunan, untuk V valid dan P dipertahankan:

```math
V_{\mathrm{baru}}=V_{\mathrm{lama}}\cap P.
```

P tidak membuat analisis yang belum dihitung menjadi benar. Ia hanya mempertahankan analisis yang sebelumnya valid.

nir_metadata_control_flow pada nir.h mencakup block index, dominance serta dominance LCA. Ia tidak mencakup liveness.

Pass yang hanya mengganti operasi ALU dalam satu block dapat mempertahankan metadata CFG bila struktur graf memang tidak berubah. Namun perubahan definisi/use dapat menginvalidasi liveness atau divergence. Perubahan instruksi dapat menginvalidasi instr index.

Jika pass menghapus edge, menambah block atau mengubah bentuk loop, metadata control-flow harus ditinjau ulang. Menggunakan dominance basi setelah perubahan CFG dapat menyebabkan keputusan optimasi salah.

Source juga memakai flag validasi debug untuk mendeteksi pass yang membuat perubahan tanpa mengatur metadata dengan tepat. Flag itu membantu pemeriksaan, bukan bukti seluruh preserved-set benar.

## MDE05.06 — Constant folding dan dead code elimination

Constant folding menghitung operasi yang operand relevannya telah diketahui saat kompilasi, sesuai semantik opcode.

Dalam model integer 8-bit modular, $250+9$ menghasilkan $259\bmod256=3$. Jika opcode mempunyai kontrak overflow berbeda, simplifikasi harus mempertimbangkannya. Untuk FP, jangan menyalin hasil Python float sebagai oracle semua bit-size dan float controls.

Pada nir_opt_constant_folding.c, const_value_for_alu menyiapkan operand, memanggil nir_eval_const_opcode dengan bentuk nilai dan float controls, lalu membentuk immediate result. Pass nir_opt_constant_folding memakai generic lower-instructions dan menangani kasus lain di luar ALU sederhana.

Dead code elimination (DCE) membuang instruksi yang tidak diperlukan. Tentukan root yang harus dipertahankan, misalnya operasi non-removable dan sumber kontrol relevan.

```text
a = add 2, 3
b = mul a, 4
c = add 9, 1
store_output b
```

c tidak digunakan. Jika tidak memiliki efek, c dapat dibuang. a tetap diperlukan secara transitif untuk b, dan b untuk store.

Pada nir_opt_dce.c, algoritma berjalan mundur, menandai source dari instruksi yang tidak boleh dibuang, kemudian mengikuti dependensi. Untuk loop, sumber phi dapat memerlukan kunjungan tambahan. nir_intrinsic_infos memuat flag NIR_INTRINSIC_CAN_ELIMINATE yang dipertimbangkan.

Memeriksa hanya apakah semua definisi mempunyai use tidak cukup: sebuah siklus def-use dapat saling menggunakan tanpa mencapai operasi yang harus dipertahankan. Root-based liveness lebih kuat.

DCE tidak otomatis menyelesaikan penghapusan jalur CFG yang tak terjangkau; terdapat pass lain seperti nir_opt_dead_cf. Jangan menghilangkan store, barrier atau efek lain hanya karena hasil SSA tidak digunakan.

## MDE05.07 — Copy propagation dan CSE

Copy propagation berarti menggunakan sumber sebenarnya daripada copy redundant, dengan mempertahankan semantik sumber.

```text
a = input
b = mov a
c = add b, a
```

Jika mov adalah salinan identitas dengan bentuk/bit-size cocok, pengguna c dapat memakai a langsung. b kemudian dapat menjadi dead.

Pada nir_opt_copy_propagate.c, copy propagation juga memperhatikan swizzle serta vector construction. Ia bukan sekadar mengganti semua indeks source dengan satu definisi.

Misalkan copy b memilih komponen (1,0) dari a. Pengguna memilih komponen 0 dari b. Sesudah copy propagation, pengguna harus memilih komponen 1 dari a.

### Common subexpression elimination

CSE mencari komputasi setara yang dapat dipakai kembali.

```text
a = add x, y
b = add x, y
store a+b
```

Bila bentuk operasi, sumber, flag dan kondisi lain setara, a dapat menggantikan b jika definisi a mendominasi penggunaan yang relevan.

Pada nir_opt_cse.c, nir_opt_cse_impl meminta metadata dominance dan memakai nir_instr_set_add_or_rewrite. Source nir_instr_set.c mempunyai logika kelayakan, hashing, equality/rewrite, dan penggabungan flag tertentu yang ditentukan semantik NIR. Kesamaan bukan hanya teks opcode sama.

Kontra: dua branch masing-masing mempunyai add x,y, lalu join memilih hasil phi. Definisi di kiri tidak mendominasi kanan. CSE yang memakai hasil kiri untuk semua jalan merusak dominance. Hoisting ke dominator bersama merupakan transformasi lain yang memerlukan bukti legalitas pemindahan.

Derivatives dan texture operations mempunyai keadaan eksekusi yang relevan. Source actual mempunyai pengecualian khusus derivative CSE; itu bukan izin reorder lintas terminates yang mengubah helper invocation.

## MDE05.08 — Lowering dan optimasi

*Lowering* mengubah representasi operasi menuju bentuk yang dapat dikonsumsi tahap berikutnya. Tujuannya dapat berupa legalisasi target, penyederhanaan representasi atau pemetaan resource.

Contoh: akses dengan dereference variable dapat diturunkan menuju alamat/offset eksplisit, atau operasi vector lebar tertentu dipecah menjadi operasi yang tersedia pada hardware.

*Optimization* berusaha mendapatkan representasi yang lebih baik menurut metrik yang dipilih sambil mempertahankan semantik yang dijanjikan.

Lowering dapat meningkatkan jumlah instruksi. Itu bukan otomatis kegagalan: hardware mungkin tidak mempunyai operasi kompleks aslinya. Optimasi berikutnya dapat mengurangi redundant work.

nir_lower_explicit_io adalah lowering berparameter mode/format alamat; nir_opt_constant_folding merupakan optimasi. Beberapa pass melakukan keduanya, sehingga prefix nama bukan satu-satunya bukti peran.

Kontrak compiler harus menentukan kapan suatu bentuk diizinkan, kapan harus diturunkan, dan capability apa yang dimiliki target. Menggunakan ALU width yang tidak didukung demi jumlah instruksi lebih sedikit tidak menghasilkan backend valid.

## MDE05.09 — Pass ordering, progress dan fixed point

Urutan pass berpengaruh. Constant folding dapat menyingkap konstanta bagi branch. Dead CFG dapat menghapus jalur. Copy propagation dapat membuat instruksi mati yang kemudian dihapus DCE.

*Fixed point* adalah keadaan yang tidak berubah di bawah transformasi yang diterapkan. Jika F adalah satu putaran pass:

```math
F(S^\star)=S^\star.
```

Bukan berarti S* optimal secara global. Ini hanya menyatakan stabil terhadap putaran yang dipilih.

Progress flag harus mencerminkan perubahan yang benar-benar dilakukan. Jika pass mengubah IR tetapi melaporkan false, scheduler bisa berhenti terlalu dini dan metadata mungkin salah dipertahankan. Jika pass melaporkan true tanpa perubahan, iterasi dapat tidak selesai.

Tidak semua rangkaian transform otomatis konvergen. Dua pass yang terus menukar bentuk A dan B dapat berosilasi. Pembuktian terminasi memerlukan ukuran yang menurun, canonicalization atau strategi pembatasan lain.

NIR_PASS pada nir.h menjalankan pass dan mengelola pelaporan progress serta hook validasi/debug yang relevan. Jangan mengira semua validator aktif dalam setiap release build.

Contoh actual driver: radv_optimize_nir di src/amd/vulkan/radv_shader.c mempunyai putaran copy propagation, remove phis, DCE, dead control flow, CSE, constant folding dan pass lain. Loop memakai progress dan kebijakan optimize_conservatively; ada wrapper NIR_LOOP_PASS yang menggunakan skip-set. Ini konfigurasi RADV revisi tersebut, bukan urutan universal yang wajib ditiru semua driver.

## MDE05.10 — NIR unit test dan invariant sebelum/sesudah IR

Unit test memeriksa perilaku kecil dengan masukan terkontrol. Test optimasi sebaiknya memiliki kejadian yang ingin diubah dan efek teramati yang wajib tetap ada.

Dokumentasi docs/nir/unit-testing.rst dan src/compiler/nir/tests/nir_test.h menunjukkan pola gtest, nir_builder, nir_validate_shader dan perbandingan teks expected. Meson build NIR mencantumkan target nir_tests.

Contoh actual yang perlu dibaca ketika mengembangkan DCE ialah tests/dce_tests.cpp, test return_before_loop. Ia menciptakan control flow kasus batas, memakai phi dan store, memeriksa hasil progress pass, lalu memvalidasi shader. Tujuannya menangkap bug penghapusan definisi yang masih dibutuhkan pada CFG yang tidak biasa.

### Sketsa test baru, belum dikompilasi

Contoh berikut dirancang berdasarkan API revisi yang diperiksa. Ia bukan kode yang sudah dibangun atau dijalankan. Gunakan fixture fragment agar shader output sesuai konteks.

```cpp
// Proposed gtest in the Mesa NIR test suite.
#include "nir_test.h"

class custom_fold_test : public nir_test {
protected:
   custom_fold_test() : nir_test("custom_fold_test", MESA_SHADER_FRAGMENT) {}
};

TEST_F(custom_fold_test, constant_add_reaches_store)
{
   nir_variable *out = nir_variable_create(b->shader,
       nir_var_shader_out, glsl_int_type(), "out");
   out->data.location = FRAG_RESULT_DATA0;
   nir_def *sum = nir_iadd(b, nir_imm_int(b, 14), nir_imm_int(b, 23));
   nir_store_var(b, out, sum, 0x1);

   nir_validate_shader(b->shader, "before fold");
   bool progress = nir_opt_constant_folding(b->shader);
   ASSERT_TRUE(progress);
   nir_validate_shader(b->shader, "after fold");

   unsigned stores = 0;
   nir_foreach_block(block, b->impl) {
      nir_foreach_instr(instr, block) {
         if (instr->type != nir_instr_type_intrinsic)
            continue;
         nir_intrinsic_instr *intr = nir_instr_as_intrinsic(instr);
         if (intr->intrinsic != nir_intrinsic_store_deref)
            continue;
         ++stores;
         ASSERT_TRUE(nir_src_is_const(intr->src[1]));
         EXPECT_EQ(nir_src_as_int(intr->src[1]), 37);
      }
   }
   EXPECT_EQ(stores, 1u);
}
```

Sketsa mengajarkan assertion terhadap nilai yang benar-benar mencapai store, bukan hanya jumlah instruksi. Detail integrasi harus diverifikasi dengan build dan validator aktual. Jangan menonaktifkan validator jika fixture perlu diperbaiki.

Setelah fixture dan source siap, contoh command di build directory Mesa yang telah dikonfigurasi dengan tests:

```sh
meson test -C build nir_tests --print-errorlogs
python bin/nir-test-runner.py -Bbuild
```

Command belum dieksekusi. Runner dapat menawarkan perubahan reference shader; teliti setiap diff sebelum menerima. Memperbarui expected agar test hijau tanpa memeriksa semantik dapat menyembunyikan bug.

### Model optimizer yang dapat dijalankan di CPU

Kita latihan membuat oracle untuk IR linear scalar 8-bit. Model memiliki const, add, copy, load, store. Load membaca satu variabel memori; store menulisnya dan dicatat pada trace.

CSE hanya diterapkan pada add murni. DCE menghapus const/add/copy yang mati, tetapi model mempertahankan load/store agar trace akses yang dipilih tetap lengkap.

<!-- python-test: mde05-model-nir-passes -->
```python
# tuple: (destination or None, operation, arguments)
def execute(code, initial):
    env, mem, trace = {}, initial, []
    for dst, op, args in code:
        if op == "const":
            env[dst] = args[0]
        elif op == "add":
            env[dst] = (env[args[0]] + env[args[1]]) % 256
        elif op == "copy":
            env[dst] = env[args[0]]
        elif op == "load":
            env[dst] = mem
            trace.append(("load", mem))
        elif op == "store":
            mem = env[args[0]]
            trace.append(("store", mem))
        else:
            raise ValueError(op)
    return mem, tuple(trace)

def simplify(code):
    known, copies, sums, out = {}, {}, {}, []
    def root(x):
        while x in copies:
            x = copies[x]
        return x

    for dst, op, args in code:
        if op != "const":
            args = tuple(root(x) for x in args)
        if op == "add" and all(x in known for x in args):
            op, args = "const", ((known[args[0]] + known[args[1]]) % 256,)
        if op == "add":
            key = tuple(sorted(args))
            if key in sums:
                op, args = "copy", (sums[key],)
            else:
                sums[key] = dst
        if op == "copy":
            copies[dst] = args[0]
            continue
        if op == "const":
            known[dst] = args[0]
        out.append((dst, op, args))

    live, kept = set(), []
    for dst, op, args in reversed(out):
        if op in ("load", "store") or dst in live:
            kept.append((dst, op, args))
            if op != "const":
                live.update(args)
    return list(reversed(kept))

p = [("a","const",(250,)), ("b","const",(9,)),
     ("k","add",("a","b")), ("x","load",()),
     ("u","add",("x","k")), ("v","add",("k","x")),
     ("z","copy",("v",)), ("junk","const",(77,)),
     (None,"store",("z",)), ("after","load",()),
     (None,"store",("after",))]
q = simplify(p)
assert len(q) < len(p)
assert sum(op == "add" for _, op, _ in q) == 1
assert sum(op == "load" for _, op, _ in q) == 2
assert q == simplify(q)
for initial in range(256):
    assert execute(p, initial) == execute(q, initial)
```

Fixture menguji seluruh 256 nilai input pada model finite ini, mencocokkan memori akhir dan urutan load/store. Ia tidak menguji CFG, texture, derivative, vector swizzle, overflow flag NIR nyata atau GPU. Pengujian terbatas ini tidak menggantikan test Mesa upstream.

## Latihan bertahap

1. Apa struktur yang memuat daftar fungsi NIR?
2. Apa beda nir_function dan nir_function_impl?
3. Apakah nir_function boleh tidak mempunyai implementation?
4. Apa hubungan nir_block dengan instruksi?
5. Apakah block index adalah alamat hardware?
6. Apa informasi yang dimiliki nir_def?
7. Apa fungsi nir_src?
8. Mengapa raw pointer rewrite dapat merusak use-list?
9. Sebutkan helper penggantian penggunaan definisi.
10. Apa beda jumlah komponen dan bit-size?
11. Vector (8,3,5) diswizzle (2,0); apa hasil operand?
12. Apakah float32 bit pattern 0x3f800000 selalu bermakna integer 1?
13. Apa fungsi phi pada join?
14. Apakah definisi yang hanya berada di left branch mendominasi right branch?
15. Apa yang harus disesuaikan saat predecessor phi dihapus?
16. Apakah phi valid struktural pasti semantik benar?
17. Apa contoh intrinsic dengan efek?
18. Apakah intrinsic selalu instruksi hardware tunggal?
19. Apa masalah menyatukan dua load dengan store di antaranya?
20. Apakah NIR texture dan sampler wajib berupa resource yang sama?
21. Apa beda implicit dan explicit LOD?
22. Apa fungsi nir_metadata_require?
23. Apa fungsi nir_progress?
24. Jika valid set awal {block,dom,live} dan preserved {block,dom}, apa set akhir?
25. Apakah nir_metadata_control_flow memuat liveness?
26. Jika pass mengubah def-use, mengapa liveness perlu dinilai ulang?
27. Jika pass menghapus edge, bolehkah langsung memakai dominance lama?
28. Hitung constant folding add modular 8-bit dari 252 dan 9.
29. Apakah floating-point folding boleh dianggap identik aritmetika real?
30. Apa inti DCE?
31. Apakah store tanpa hasil SSA pasti dead?
32. Mengapa siklus def-use dapat menyulitkan DCE berbasis jumlah use?
33. Apa copy propagation identitas?
34. Jika a=(4,6), b=mov a.yx, c mengambil b.x, komponen mana yang diperlukan sesudah rewrite?
35. Apa tujuan CSE?
36. Apakah dua instruksi dengan opcode sama pasti ekuivalen?
37. Apa beda lowering dan optimasi?
38. Apakah fixed point berarti optimum seluruh program?
39. Apa bahaya progress flag false padahal terjadi perubahan?
40. Apa tiga lapisan pemeriksaan utama bagi test pass NIR?

## Pembahasan latihan

1. nir_shader.
2. Yang pertama deklarasi/identitas fungsi; yang kedua body dan data implementasi.
3. Ya, misalnya deklarasi saja.
4. Blok menyimpan daftar instruksi.
5. Tidak.
6. Jumlah komponen, bit-size, indeks, daftar use, dan informasi analisis tambahan dalam revisi terkait.
7. Menunjuk definisi SSA yang digunakan oleh instruksi atau kondisi.
8. Hubungan use pada definisi lama dan baru tidak ikut diperbarui.
9. nir_def_rewrite_uses atau nir_src_rewrite sesuai kasus.
10. Jumlah komponen adalah banyak channel; bit-size adalah lebar setiap channel.
11. (5,8).
12. Tidak; float32 menginterpretasikan sebagai 1.0, integer membaca pola lain.
13. Memilih nilai dari predecessor aktual.
14. Tidak dalam diamond biasa.
15. Daftar sumber phi dan semua struktur control flow/metadata terkait.
16. Tidak; pasangan predecessor dan nilai bisa keliru.
17. store atau barrier.
18. Tidak.
19. Store dapat mengubah nilai yang dibaca.
20. Tidak.
21. Implicit menggunakan derivative/aturan sampling yang relevan; explicit membawa nilai atau informasi LOD/gradient eksplisit sesuai operasi.
22. Memastikan analisis yang diperlukan tersedia dan menghitung ulang apabila stale.
23. Melaporkan progress sambil mempertahankan hanya metadata yang sah bila terjadi perubahan.
24. {block,dom}.
25. Tidak.
26. Dependensi dan titik hidup nilai dapat berubah.
27. Tidak, kecuali telah dibuktikan metadata tetap benar dan struktur terkait dipertahankan.
28. $(252+9)\bmod256=5$.
29. Tidak; bit-size dan float controls dapat mengubah hasil.
30. Menemukan dan membuang instruksi yang tidak diperlukan bagi operasi yang harus dipertahankan.
31. Tidak.
32. Setiap definisi mungkin mempunyai use dari siklus itu sendiri walaupun tidak terhubung dengan root penting.
33. Mengganti penggunaan copy dengan definisi sumber yang ekuivalen.
34. Komponen y dari a, yaitu 6.
35. Menggunakan kembali komputasi ekuivalen yang sah.
36. Tidak; operand, bentuk, flag, efek dan dominance perlu diperhatikan.
37. Lowering mengubah bentuk agar sesuai tahap/target; optimasi memperbaiki metrik dengan menjaga kontrak.
38. Tidak, hanya stabil terhadap transformasi yang digunakan.
39. Scheduler dapat berhenti terlalu dini dan analisis basi dianggap valid.
40. Validasi before/after, invariant hasil transformasi, dan kesesuaian efek/semantik yang ditargetkan.

## Evaluasi mandiri

1. Jelaskan mengapa nir_def dan nir_src tidak boleh diperlakukan sekadar integer ID. Apa yang harus dilakukan saat mengganti seluruh penggunaan definisi v dengan w?
2. Pada vector a=(2,5,8), mov b memilih komponen (2,0). Pengguna c membaca b dengan swizzle (1,0). Tentukan pemilihan langsung dari a sesudah copy propagation.
3. Graf memiliki s→p,q, p→j, q→j. Definisi t hanya di p dan phi di j memilih t atau u dari q. Bolehkah mengganti phi dengan t? Bagaimana perubahan jika q benar-benar tak lagi predecessor?
4. Pass mengubah bentuk ALU dan use-list, tetapi tidak mengubah CFG. Sebelumnya valid metadata adalah dominance, block index, live defs dan instr index. Mana yang perlu ditinjau dan apa alasan?
5. Model linear memiliki a=const 250, b=const 13, c=add a,b modular 8-bit, d=copy c, e=const 99, store d. Susun hasil folding, copy propagation dan DCE. Apa keadaan memori akhir?
6. Ada load x, store 9, load y pada alamat yang sama. Sebuah CSE tanpa analisis memori menyamakan x dan y. Berikan keadaan awal yang membuktikan transform salah.
7. Dua add x,y sama berada pada branch terpisah. Jelaskan mengapa mengganti salah satunya dengan definisi dari cabang lain bisa invalid. Sebutkan transform alternatif dan prasyarat yang belum terbukti.
8. Suatu lowering menambah tiga instruksi menggantikan satu operasi yang tidak didukung target. Apakah diterima? Apa yang harus diuji?
9. Pass A mengubah X menjadi Y, pass B mengubah Y menjadi X; keduanya melaporkan progress true. Jelaskan masalah pengulangan dan rancangan pencegahan.
10. Buat rencana test unit untuk constant folding yang hasilnya dipakai store. Pisahkan assertion terhadap progress, semantik output, dan validitas struktur. Mengapa expected-string update harus diperiksa?

## Pembahasan evaluasi

**1.** nir_def mempunyai daftar use dan bentuk nilai, nir_src terkait pemakai serta source aktual. Mengganti v dengan w membutuhkan bentuk nilai dan dominance yang sah, lalu helper rewrite yang memperbarui semua use terkait. Validasi sesudahnya penting. Jangan menulis pointer langsung tanpa membereskan hubungan data.

**2.** b=(8,2), sehingga c memakai (2,8). Pemilihan langsung dari a ialah (0,2). Swizzle gabungan harus dihitung, bukan dibuang.

**3.** Tidak, karena jalur q tidak memperoleh definisi t. Phi harus tetap memilih berdasarkan predecessor. Jika q benar-benar dihapus dari CFG dan j hanya dapat dicapai melalui p, sumber phi yang berkaitan dengan q perlu dibuang dengan helper yang sesuai. Phi satu sumber kemudian bisa disederhanakan bila syarat dominance/IR terpenuhi.

**4.** Dominance dan block index bisa dipertahankan bila CFG dan indeks blok tetap benar. Live defs harus dinilai ulang karena definisi/use berubah. Instr index perlu ditinjau bila posisi atau jumlah instruksi berubah. Jangan memakai nir_metadata_control_flow sebagai klaim bahwa liveness juga valid.

**5.** c menghasilkan $(250+13)\bmod256=7$. Semua penggunaan d dapat diarahkan ke konstanta 7. a,b,d,e yang tidak lagi diperlukan dapat dibuang, menyisakan definisi 7 dan store. Memori akhir 7.

**6.** Misal isi awal 4. Load x menghasilkan 4, store mengganti isi menjadi 9, load y harus menghasilkan 9. Jika y diganti x, hasilnya 4. Kesamaan alamat tidak cukup untuk menjamin kesamaan nilai sepanjang efek intervening.

**7.** Definisi dari kiri tidak selalu tersedia pada jalur kanan; dominasi gagal. Hoisting komputasi ke dominator bersama mungkin memungkinkan kedua jalur memakai satu definisi. Itu memerlukan operand tersedia di titik baru, operasi boleh dijalankan pada jalur tambahan, dan efek, kontrol, precision serta syarat lain dipertahankan.

**8.** Bisa diterima bila menjadikan operasi legal menurut target dan menjaga semantik, walaupun jumlah bertambah. Uji legalitas bentuk output, bit-size, efek, dan hasil teramati. Ukur biaya jika kinerja menjadi tujuan; jumlah instruksi bukan satu-satunya metrik.

**9.** Putaran penuh kembali ke X tetapi kedua pass selalu melaporkan perubahan. Scheduler yang hanya mengandalkan progress dapat berulang. Tentukan bentuk kanonik, urutan pass yang mencegah pembalikan terus-menerus, atau ukuran terminasi dan batas iterasi yang sah. Jangan menekan progress menjadi false apabila perubahan sungguh terjadi.

**10.** Buat dua konstanta dan operasi add yang nilai hasilnya disimpan ke output sah. Validasi shader sebelum pass. Assert pass melaporkan progress ketika folding memang dilakukan. Sesudah pass pastikan sumber store adalah konstanta yang benar dan jumlah efek store tetap. Jalankan validator lagi. Jika expected string berubah, tinjau mengapa; perubahan baseline dapat menyembunyikan hasil salah walaupun test baru hijau.

## Jejak sumber aktual dan batas

**K57 Mesa 26.2.4**, signed tag object 3c479d6ab629eb9f6e2219fc77173058798e9795 menuju commit 96cb43121031992b85767f9c1be8f3f48e22b1d2. Source bytes aktual diperoleh melalui chaotic-cx/mesa-mirror pada commit yang sama. Verifikasi silang archive upstream merupakan gate terpisah.

- [src/compiler/nir/nir.h](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir.h), blob 584cf3e7abca5f3df3ebb6b6fc5f26522b218e95, nir_shader, nir_function, nir_function_impl, nir_block, nir_def, nir_src, nir_alu_instr, nir_phi_instr, nir_intrinsic_instr, nir_tex_instr, nir_src_rewrite, nir_def_rewrite_uses, metadata flags dan NIR_PASS.
- [src/compiler/nir/nir_metadata.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir_metadata.c), blob 3ba7337e44b017e80d835e8ef8f957c0469adf4a, nir_metadata_require, nir_progress dan debug validation flag. [nir_validate.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir_validate.c), blob de6b6a5ad23f3eb27917eaed959cf281c4964be9, validate_phi_instr dan validate_src_dominance.
- [nir_opt_constant_folding.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir_opt_constant_folding.c), blob 07d8b5f80d7e1f2252782158675b8fe7092884c3, const_value_for_alu, nir_opt_constant_folding; [nir_opt_dce.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir_opt_dce.c), blob b83133afd1dc46d5da500451e458a86d078539fa, algoritma liveness, intrinsic flags, nir_opt_dce_impl, nir_opt_dce.
- [nir_opt_copy_propagate.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir_opt_copy_propagate.c), blob b5eb0e7121c26e9a8391377e340d02de72b53e98, copy_propagate_alu, nir_opt_copy_prop_impl; [nir_opt_cse.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir_opt_cse.c), blob a209ef27c8ca9582f7e2fce763f8a1aefeb9df27, nir_opt_cse_impl; [nir_instr_set.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/nir_instr_set.c), blob c14b9bc38252a8afdc933798fb79ab55dddbf8a0, instr_can_rewrite, nir_instr_set_add_or_rewrite.
- [src/amd/vulkan/radv_shader.c](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/amd/vulkan/radv_shader.c), blob a60972a110a4fee8bf6c6fc07d00f2aa81e7c974, radv_optimize_nir dan radv_optimize_nir_algebraic_early sebagai contoh scheduler yang spesifik.
- [src/compiler/nir/tests/nir_test.h](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/tests/nir_test.h), blob b7f8ecb08afdb808e79cde747690bd74093bdb93, nir_test, check_nir_string; [tests/dce_tests.cpp](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/tests/dce_tests.cpp), blob f54d6735938e3f752fcea5a7eec7e1a725282a95, return_before_loop; [src/compiler/nir/meson.build](https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/src/compiler/nir/meson.build), blob 1218a50144d969e4603632a2cdacd128d61445df, nir_tests.
- Dokumentasi official NIR yang diperiksa: [ALU](https://docs.mesa3d.org/nir/alu.html), pinned docs/nir/alu.rst blob 19e63280e13dbae84b55da96d3988c73d8bae8a9; [Texture Instructions](https://docs.mesa3d.org/nir/tex.html), docs/nir/tex.rst blob a21330fd68292eea11cb5628d811f3428c203ef4; [Unit testing](https://docs.mesa3d.org/nir/unit-testing.html), docs/nir/unit-testing.rst blob 6df529a07b201c281a9fee76ceb545cfa240076b. Bagian source dan docs dikutip berdasarkan pembacaan aktual simbol yang disebut, bukan seluruh repo.

K55 SPIR-V dan K54 Vulkan adalah konteks semantik shader yang dibahas pada bab sebelumnya. Optimasi NIR harus mempertahankan kontrak environment yang dipakai, bukan hanya menyederhanakan bentuk teks IR.

Semua contoh dan soal adalah orisinal. Program Python adalah model pembelajaran yang dapat diuji tanpa Mesa. Sketsa gtest merupakan contoh untuk pengembangan lokal yang belum dibangun/dijalankan. Tidak mengklaim Mesa test suite, shader compiler atau GPU sudah diverifikasi oleh fixture tersebut.
