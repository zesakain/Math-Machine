# Bab 6.1 A — Backend shader, register dan scheduling

Kita sudah mengenal SPIR-V dan NIR. Kini kita mengikuti perubahan sebuah shader dari representasi compiler menuju instruksi target. Bab ini tidak mengasumsikan semua driver Mesa memakai backend yang sama.

Sumber K57 dikunci pada rilis mesa-26.2.4: tag object 3c479d6ab629eb9f6e2219fc77173058798e9795, commit 96cb43121031992b85767f9c1be8f3f48e22b1d2. Source diperiksa pada commit tersebut melalui mirror transport; upstream resmi https://gitlab.freedesktop.org/mesa/mesa . Blob Git di akhir mencatat identitas file yang diperiksa.

## MDE06.01 — Shader stage dan pipeline backend

Shader stage adalah tahapan program dalam pipeline. Vertex stage menghasilkan informasi per vertex, fragment stage menangani fragment sesuai aturan rasterisasi; compute shader memproses invocations dalam workgroup. Backend harus mematuhi input-output, builtin, descriptor, dan semantik stage tersebut.

Backend berarti bagian akhir compiler yang membawa IR menuju target. Secara umum, frontend menerjemahkan bahasa sumber atau SPIR-V; NIR menjalani transformasi dan analisis; backend memilih instruksi target, menetapkan register, menjadwalkan operasi dan mengeluarkan kode. Urutan ini bukan satu standar baku bagi semua backend.

Contoh nyata: driver RADV pada konfigurasi ACO dapat memanggil aco_compile_shader dari radv_shader.c. Di aco_interface.cpp, fungsi itu menjalankan select_program, postprocess, emit_program dan pembuatan binary melalui callback. Di postprocess aktual, proses meliputi dominator/SSA repair, lowering phi, optimisasi, exec mask, liveness, spill, scheduling, register allocation, lowering ke instruksi hardware, scheduling tertentu lagi, dan insertion waitcnt/NOP. Urutan terperinci penting saat mencari pass yang merusak semantics.

Jangan menganggap ACO menghasilkan LLVM IR hanya karena variabel lokal di aco_interface.cpp bernama llvm_ir: jalur record_ir mengisi string dengan aco_print_program. LLVM backend merupakan jalur lain pada konfigurasi tertentu. LLVMpipe CPU juga berbeda dari ACO untuk GPU AMD.

Epistemologi: urutan tadi merupakan fakta source pada revisi terkunci, bukan kontrak Vulkan atau jaminan urutan di rilis lain. Kode aktual mungkin mengambil cabang yang berbeda tergantung stage dan opsi.

## MDE06.02 — NIR lowering ke backend IR

Lowering (menurunkan) memperjelas operasi pada tingkat representasi lebih dekat ke target. Misalnya builtin tingkat tinggi, address calculation, subgroup operation atau IO stage dapat diterjemahkan ke bentuk yang didukung target.

NIR memakai nilai SSA dan tipe/ukuran komponen, termasuk ALU, intrinsic, phi dan control flow. Backend IR dapat memiliki temporary dengan register class, pseudo-instruction, mask eksekusi dan operasi target. Lowering tidak boleh sembarang mengubah rounding, side effect atau ordering.

Contoh model: operasi clamp integer x ke [0,7] dapat diterjemahkan menjadi max(x,0) kemudian min(hasil,7). Ini ekuivalen untuk integer dalam domain dengan ordering biasa. Jika operasi floating dapat menjumpai NaN atau signed zero, pilih instruksi yang benar-benar sesuai kontrak clamp tersebut.

Dalam ACO source instruction_selection/aco_select_nir.cpp, visit_block memproses phi dan mendispatch berdasarkan jenis instruksi NIR, termasuk ALU. Phi diterjemahkan ke pseudo-instruction yang mempertahankan relasi predecessor; backend kemudian menangani phi lowering. Bentuk pseudo belum instruksi yang langsung dijalankan.

Lowering bit-width juga perlu hati-hati. Menghitung penjumlahan u8 menggunakan u32 lalu mask 0xff ekuivalen modulo 256, tetapi penggeseran atau pembandingan signed butuh konversi yang sesuai. Tidak semua operasi yang diturunkan dari SPIR-V memiliki semantik yang sama dengan operator C signed.

## MDE06.03 — Instruction selection

Instruction selection memilih urutan instruksi target atau pseudo yang merealisasikan operasi IR. Satu operasi IR dapat menjadi satu atau beberapa instruksi bergantung generasi GPU, lebar data, sifat uniform/divergent, register class dan operand constraints.

Contoh source pin: case nir_op_iadd di aco_select_nir_alu.cpp berisi pemilihan berbeda untuk destination register scalar s1 serta varian vector berdasarkan lebar dan gfx_level (misalnya s_add_u32, v_add_u16 pada kondisi tertentu). Ini ilustrasi konkret bahwa kata iadd tidak menentukan satu opcode universal.

Uniform value adalah nilai yang sama pada seluruh lane yang relevan, bukan sekadar konstanta compile time. Backend dapat menempatkan beberapa nilai uniform pada scalar register. Divergent value dapat berbeda per lane, sehingga representasi vector atau mekanisme lain diperlukan. Pemilihan register kelas juga terkait operasi dan aturan hardware, bukan hanya hasil analisis divergence.

Pseudo model u8: target ADD8 dapat melakukan (a+b) modulo 256. Bila target hanya ADD32, lakukan operasi lebih lebar lalu mask. Jika a=250,b=10, hasil 4. Kedua cara harus dibandingkan pada seluruh input u8. Penggunaan opcode lebih sedikit bukan bukti hasil lebih cepat; throughput, latency, dependency dan eksekusi lane juga berpengaruh.

## MDE06.04 — Register, liveness dan spilling

Register adalah tempat penyimpanan kecil yang dapat diakses instruksi target. Register virtual menyatakan temporary di IR sebelum pemilihan register fisik. Liveness (kehidupan nilai) menyatakan apakah nilai masih akan digunakan sebelum didefinisikan ulang menurut alur kontrol.

Pada satu basic block, telusuri instruksi ke belakang. Jika instruksi mendefinisikan d dan menggunakan U:

```math
\operatorname{LiveBefore}=
(\operatorname{LiveAfter}\setminus\{d\})\cup U
```

Untuk CFG diperlukan analisis aliran data fixed point dengan treatment phi pada edge pendahulu. Nilai live di jalur A tidak otomatis live di seluruh jalur; perhitungan harus mempertimbangkan alur yang benar.

Contoh SSA:

```text
p = load A
q = load B
r = add p,q
s = mul r,3
store s
```

Sebelum add, p dan q live. Sesudah add, r live. Register yang menyimpan p bisa dipakai ulang setelah penggunaan terakhir, jika aturan operand fisik mengizinkan. Jumlah live temporary sederhana adalah indikator tekanan, bukan jumlah register pasti: tipe lebar, fixed register, alignment dan register class memengaruhi kebutuhan.

Spilling menyimpan nilai yang tak bisa terus berada di register ke lokasi storage lain dan memuatnya kembali sebelum digunakan. Rematerialization kadang lebih murah daripada store+load bila nilai mudah dihitung ulang. GPU scratch access dapat mahal; backend juga dapat memakai strategi berbeda tergantung register class/hardware.

Pada source ACO live_var_analysis, implementasi memproses live temp per block ke belakang dan memperhitungkan register demand serta precolored operand. aco_spill.cpp memakai limit berdasarkan min_waves, mencatat spilled registers dan scratch bytes; aco_register_allocation.cpp mengatur register file, phi, bounds SGPR/VGPR dan constraints. Ini jauh lebih kompleks daripada interval coloring linear.

## MDE06.05 — Scheduling dan tradeoff occupancy

Instruction scheduling menyusun urutan instruksi sambil menjaga data dependence dan side effect. DAG dependency menyatakan instruksi mana harus mendahului instruksi lain. Hazard memori, barrier, kontrol, dan target constraints perlu ikut.

Contoh load A latency 4 cycle (asumsi model), load B independen juga 4. Jika instruksi tunggal issue per cycle, issue A di cycle 0 dan B di cycle 1, hasil tersedia cycle 4 dan 5, add pertama boleh cycle 5. Menunggu load A selesai sebelum issue B menunda B ke cycle 4, add baru cycle 8. Ini model ideal, bukan pengukuran GPU.

Occupancy adalah jumlah wave/subgroup aktif relatif terhadap kapasitas eksekusi yang relevan. Jika sebuah model register file memberi budget 512 slot dan setiap resident wave membutuhkan 80 slot, batas register saja floor(512/80)=6 wave. Jika hardware limit 8, batas model min(8,6)=6. Shared memory, jumlah workgroup, granularitas allocation, SGPR, dan batas target lain dapat menurunkannya.

Meningkatkan instruction-level parallelism dapat memperpanjang live range; lebih banyak register per wave bisa menurunkan occupancy. ACO schedule_program pada pin menghitung demand, fixed register demand, wave minimum dan tradeoff untuk memperbaiki scheduling dengan sebagian tambahan VGPR. Tidak ada aturan bahwa occupancy tertinggi selalu tercepat.

### Praktikum: model backend CPU

Fixture ini orisinal, bukan compiler Mesa. Ia merealisasikan operasi add modulo 256 dengan target lebih lebar dan menghitung live set untuk straight-line SSA serta schedule dependency kecil. Operand register reuse di dalam satu instruksi tidak dimodelkan.

<!-- python-test: mde06-backend-model -->
```python
from itertools import product
def narrow_add(a,b): return (a+b)&255
def oracle(a,b):
    total=a+b
    return total-256 if total>=256 else total
for a,b in product(range(256),repeat=2):
    assert narrow_add(a,b)==oracle(a,b)

prog=[("p",()),("q",()),("r",("p","q")),
      ("s",("r",)),(None,("s",))]
def liveness(program):
    live=set()
    result=[]
    for d,uses in reversed(program):
        after=frozenset(live)
        if d is not None:live.discard(d)
        live.update(uses)
        result.append((frozenset(live),after))
    return list(reversed(result))
assert liveness(prog)==[
    (frozenset(),frozenset({"p"})),
    (frozenset({"p"}),frozenset({"p","q"})),
    (frozenset({"p","q"}),frozenset({"r"})),
    (frozenset({"r"}),frozenset({"s"})),
    (frozenset({"s"}),frozenset())]
assert max(len(s) for pair in liveness(prog) for s in pair)==2

# Units: integer issue cycles, one issue per cycle; dependencies
# must complete before the consumer issues.
def schedule(order, deps, latency):
    ready={}; issue={}
    current=0
    for op in order:
        earliest=max([current]+[ready[d] for d in deps[op]])
        issue[op]=earliest
        ready[op]=earliest+latency[op]
        current=earliest+1
    return issue,ready
d={"loadA":[],"loadB":[],"add":["loadA","loadB"]}
lat={"loadA":4,"loadB":4,"add":1}
i,r=schedule(["loadA","loadB","add"],d,lat)
assert i=={"loadA":0,"loadB":1,"add":5} and r["add"]==6
# Explicit extra dependency serializes loads in this alternative model.
d2={**d,"loadB":["loadA"]}
i2,r2=schedule(["loadA","loadB","add"],d2,lat)
assert i2["loadB"]==4 and i2["add"]==8
assert min(8,512//80)==6
assert min(8,512//64)==8
```

Uji 65.536 pasangan u8 terhadap pengurangan modular independen, live set persis, dan jadwal ideal. Model belum CFG/phi edge, belum register allocator nyata, belum GPU instruction scheduling, belum pengukuran.

### Locator source K57

Semua di official URL pattern https://gitlab.freedesktop.org/mesa/mesa/-/blob/96cb43121031992b85767f9c1be8f3f48e22b1d2/ diikuti path:

- src/amd/vulkan/radv_shader.c (blob a60972a110a4fee8bf6c6fc07d00f2aa81e7c974), aco_compile_shader call, subgroup lowering.
- src/amd/compiler/aco_interface.cpp (84a56cad109cf54cbf6bd91d37f43616c8cf60fe), aco_compile_shader, aco_postprocess_shader.
- src/amd/compiler/instruction_selection/aco_select_nir.cpp (a12f44c9c1403d8f5f44ec30683b808c6f284e21), visit_block, visit_phi.
- src/amd/compiler/instruction_selection/aco_select_nir_alu.cpp (d509130f4d8ce69362ceabf5fcc9539a1a5a3c04), visit_alu_instr case nir_op_iadd.
- src/amd/compiler/aco_live_var_analysis.cpp (3d89f0db35c8bdbb5f78cfbba33f22ed3f75f811), process_live_temps_per_block/live_var_analysis.
- src/amd/compiler/aco_spill.cpp (3e238f1d97b97849afd68d6ccbc7e1ae49996c22), spill and register limits.
- src/amd/compiler/aco_register_allocation.cpp (50bf1bc1550737e7e865f690c7ca5941235af71b), register_allocation and get_reg_bounds.
- src/amd/compiler/aco_scheduler.cpp (a27c904b6589fcfd28276cbb8008f4d4a98ea219), schedule_program.


## Latihan bertahap

**L1.** Apa shader stage?

**L2.** Apa backend?

**L3.** Apakah seluruh Mesa memakai ACO?

**L4.** RADV konfigurasi ACO memanggil apa?

**L5.** Apakah variabel llvm_ir ACO membuktikan LLVM IR?

**L6.** Apa lowering?

**L7.** Pseudo instruction langsung executable?

**L8.** Clamp integer [0,7] untuk x=9?

**L9.** Clamp untuk x=-3?

**L10.** Apakah lowering floating boleh mengubah NaN/signed zero?

**L11.** Instruction selection memilih apa?

**L12.** Apa uniform value?

**L13.** Divergent berarti apa?

**L14.** 250+10 modulo 256?

**L15.** 255+1 modulo 256?

**L16.** Apakah opcode iadd selalu satu instruksi target?

**L17.** SGPR/VGPR berkaitan dengan apa?

**L18.** Apa virtual register?

**L19.** Apa liveness?

**L20.** LiveAfter={r}, d=r, U={p,q}; LiveBefore?

**L21.** LiveAfter={s}, d=s, U={r}; LiveBefore?

**L22.** Mengapa CFG memerlukan fixed point?

**L23.** Phi uses dikaitkan dengan apa?

**L24.** Apa spilling?

**L25.** Apa rematerialization?

**L26.** Apakah semua live temporary sama dengan satu register?

**L27.** Apa precolored operand?

**L28.** Apa scheduling?

**L29.** Load A issue0 latency4; ready?

**L30.** Load B issue1 latency4; ready?

**L31.** Add memakai keduanya paling awal?

**L32.** Jika B baru issue4?

**L33.** Apa occupancy?

**L34.** Budget512, cost80/wave, max8?

**L35.** Budget512, cost64/wave, max8?

**L36.** Apa batas occupancy selain register?

**L37.** Apakah scheduling dapat meningkatkan pressure?

**L38.** Apakah occupancy tertinggi selalu optimal?

**L39.** Apakah fixture mengeluarkan ISA GPU?

**L40.** Apa yang diuji exhaustive?

## Evaluasi mandiri

**E1.** Uraikan pipeline ACO pinned dari selection sampai binary.

**E2.** Mengapa nama lokal llvm_ir tidak cukup untuk mengidentifikasi IR?

**E3.** Buktikan low8 dari add32 pada input u8 sama modulo256.

**E4.** LiveAfter={a,c}, d=c, U={b}. LiveBefore?

**E5.** Trace x=load; y=load; z=add x,y; store z. Peak live set?

**E6.** Mengapa peak live 2 bukan jaminan RA hanya dua register?

**E7.** Load A issue0 latency3, B issue1 latency6, consumer latency2. Earliest issue/ready?

**E8.** Budget1024 slots, wave cost150, capacity8. Bound?

**E9.** Perbandingan schedule X peak64 slot/wave dan Y peak80 pada budget512, limit8. Kesimpulan?

**E10.** Bagaimana menilai optimisasi backend nyata?

## Solusi latihan

**L1.** Tahapan shader dengan kontrak input-output tertentu.

**L2.** Bagian compiler yang menghasilkan representasi target.

**L3.** Tidak.

**L4.** aco_compile_shader.

**L5.** Tidak; inspect record_ir yang memakai aco_print_program.

**L6.** Transformasi operasi menuju bentuk lebih eksplisit/dekat target.

**L7.** Tidak selalu; perlu lowering/encoding.

**L8.** 7.

**L9.** 0.

**L10.** Tidak jika semantik menuntut preservasi.

**L11.** Instruksi atau urutan target yang merealisasikan operasi IR.

**L12.** Nilai sama di lane relevan.

**L13.** Nilai dapat berbeda per lane.

**L14.** 4.

**L15.** 0.

**L16.** Tidak; width, target, class dan operand memengaruhi.

**L17.** Kelas register scalar/vector target AMD.

**L18.** Temporary compiler sebelum penetapan lokasi fisik.

**L19.** Nilai mungkin masih diperlukan sebelum redefinisi.

**L20.** {p,q}.

**L21.** {r}.

**L22.** Info hidup bergantung successor dan loop.

**L23.** Edge predecessor yang memasok operand.

**L24.** Menyimpan nilai di luar register lalu reload.

**L25.** Menghitung ulang nilai yang murah daripada menyimpan/memuat.

**L26.** Tidak.

**L27.** Operand yang memiliki register fisik tertentu.

**L28.** Mengurutkan instruksi dengan constraints dependensi.

**L29.** Cycle4.

**L30.** Cycle5.

**L31.** Cycle5.

**L32.** Ready8; add issue8.

**L33.** Kapasitas eksekusi yang ditempati wave/workgroup menurut metrik target.

**L34.** 6 wave.

**L35.** 8 wave.

**L36.** Shared memory, hardware, workgroup, granularitas dan lainnya.

**L37.** Ya.

**L38.** Tidak; ILP, latency dan spill juga penting.

**L39.** Tidak.

**L40.** 65.536 pasangan penjumlahan u8 modulo.

## Solusi evaluasi

**E1.** Select_program; postprocess dominator/SSA/phi/opt/exec mask/liveness/spill/scheduling/RA/hardware lowering/wait; emit_program dan callback binary. Cabang opsi bervariasi.

**E2.** Harus periksa producer; record_ir menggunakan aco_print_program sehingga nama string tidak mendefinisikan format.

**E3.** a+b∈[0,510], mask low8 memberi residu modulo256; jika ≥256, kurangi256.

**E4.** {a,b}.

**E5.** Sesudah y/sebelum add {x,y}, peak2.

**E6.** Fixed operands, width, alignment, alias, constraints dan reuse instruction dapat mengubah kebutuhan.

**E7.** A ready3, B ready7, consumer issue7, ready9.

**E8.** floor(1024/150)=6; min(8,6)=6.

**E9.** Bound X8, Y6; performa akhir belum diketahui karena ILP, memory dan spill.

**E10.** Bandingkan output benar, ISA/register/spill stats, build/driver/target flags dan pengukuran workload identik.

