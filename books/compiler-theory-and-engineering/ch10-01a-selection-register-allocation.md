# Bab 10.1 A — Instruction selection dan alokasi register

Frontend menyusun representasi program, optimizer berusaha memperbaikinya dengan mempertahankan semantik, lalu backend harus menghasilkan instruksi yang benar pada target. Backend adalah bagian compiler yang mengubah representasi menengah menjadi bentuk untuk mesin tujuan.

Kita memakai model mesin kecil yang sengaja dibuat untuk belajar. Instruksinya bukan encoding RISC-V atau X86. Penjelasan LLVM merujuk dokumentasi pada llvmorg-21.1.8, commit 2078da43e25a4623cab2d0d60decddf709aaea28. Dokumentasi code generator merupakan panduan dengan sejumlah bagian historis, bukan kontrak bahwa setiap backend memakai urutan internal identik.

## CTE10.01 — Instruction selection, pattern matching dan legalization

*Instruction selection* berarti memilih instruksi mesin yang mewujudkan operasi IR. *Pattern matching* berarti mencocokkan bentuk data dengan pola yang ditentukan. *Legalization* berarti membuat tipe/operasi yang akan dipilih memenuhi kemampuan target.

Misalkan IR menghitung nilai unsigned i32 berikut (modulo 2 pangkat 32): t=x+7, lalu r=t+y. Mesin hipotetis punya ADD rd,ra,rb dan ADDI rd,ra,k untuk k pada rentang −16 sampai 15. Pemilihan instruksi pertama ADDI t,x,7; kedua ADD r,t,y. Tidak perlu memuat konstanta 7 melalui register tambahan.

Jika konstanta 100 tidak muat pada ADDI, selector tidak boleh diam-diam mengambil lima bit bawah. Ia harus memilih bentuk lain, misalnya materialisasi konstanta lalu ADD. Jika ISA hanya mempunyai operasi tertentu, legalizer menyusun operasi yang sah.

Contoh operasi i64 pada target yang hanya punya penjumlahan word i32. Representasikan masing-masing nilai dengan bagian tinggi dan rendah.

```math
x=2^{32}x_H+x_L
```

Hitung jumlah rendah modulo 2 pangkat 32 dan carry, lalu tambahkan carry pada jumlah tinggi. Untuk penjumlahan unsigned:

```math
s_L=(x_L+y_L)\bmod 2^{32}
```

```math
c=\left\lfloor\frac{x_L+y_L}{2^{32}}\right\rfloor
```

```math
s_H=(x_H+y_H+c)\bmod2^{32}
```

Dengan x_L=0xFFFFFFFF dan y_L=1, hasil rendah nol dan carry 1. Jika target tidak memperbolehkan operasi i64, bentuk dua word tetap mempertahankan hasil modular.

Tipe kecil bisa dipromosikan (dinaikkan lebar) dan kemudian dipotong jika diperlukan; perhatikan sign extension dan zero extension. Operasi float tidak boleh diganti hanya berdasarkan identitas aljabar bila perbedaan rounding, NaN atau signed zero melanggar semantik. Memory operation dengan atomicity, volatile atau alignment tertentu memiliki kontrak tambahan.

Pada LLVM, SelectionDAG menggunakan DAG dari SDNode dan hasil/output SDValue; node dapat mempunyai beberapa hasil. Dependensi efek samping seperti memory dapat direpresentasikan dengan chain, tidak boleh diabaikan. LegalizeTypes menangani tipe yang tidak didukung, legalization operasi menangani operasi yang tidak sah. GlobalISel merupakan framework lain: IRTranslator menghasilkan Generic MIR, kemudian legalizer, register-bank selection dan instruction selection. Dukungan/pipeline ditentukan target dan konfigurasi.

**Landasan pengetahuan.** Pemilihan yang sah dinilai terhadap semantik IR, batas operand dan instruksimu. Instruksi paling pendek belum tentu sah, atau paling cepat. Ketahui juga kondisi UB/poison IR sebelum menyederhanakan operasi.

## CTE10.02 — DAG/tree covering dan dynamic programming

*Covering* (penutupan) berarti menutupi node IR dengan tile pola instruksi, tanpa meninggalkan operasi yang wajib diwujudkan. Tree memodelkan satu induk per node selain akar; DAG dapat berbagi subekspresi. DAG adalah *directed acyclic graph*, graph berarah yang tidak memiliki siklus.

Kita mulai tree tanpa efek samping. Leaf adalah register yang sudah tersedia (biaya 0). Instruksi ADD dan MUL masing-masing biaya 2 dan 3 unit. Instruksi gabungan MADD menghitung hasil perkalian lalu tambah (modular) dengan biaya 4. Target juga memiliki ADDI(k) biaya 1 jika konstanta kecil tersedia langsung; materialisasi konstanta biaya 1.

Tree r=(a*b)+c:

```text
      ADD
     /   \
   MUL    c
  /   \
 a     b
```

Penutupan dengan MUL terpisah dan ADD berbiaya 3+2=5. MADD menutupi ADD dengan anak MUL sekaligus, biaya 4. Jika biaya benar, MADD lebih murah pada model ini.

Dynamic programming (pemrograman dinamis) menyimpan optimum untuk submasalah. Definisikan C(t) sebagai biaya minimum menutup subtree t untuk menghasilkan register. Jika tile p dapat mencocokkan akar dan menyisakan frontier F(p,t), rumus:

```math
C(t)=\min_p\left(w(p)+\sum_{u\in F(p,t)}C(u)\right)
```

Untuk leaf register, C=0. Untuk tile ADD biasa, frontier kedua anak. Untuk MADD, frontier a,b,c. Karena subtree lebih kecil dan tidak tumpang tindih, hitung dari daun ke akar.

Bukti induksi: untuk tree ukuran satu, pilih tile leaf yang sah dengan biaya minimum. Untuk tree lebih besar, setiap penutupan sah memiliki satu tile pada akar dan penutupan sah untuk frontier. Berdasarkan hipotesis induksi, biaya frontier minimal diketahui. Memilih biaya terkecil dari seluruh tile akar memberi optimum pada asumsi biaya aditif dan subtree independen.

Greedy memilih pola terbesar tanpa melihat biaya. Jika MADD berbiaya 6 alih-alih 4, tile terbesar justru kalah dari MUL+ADD yang biaya 5. DP membandingkan kedua pilihan.

Pada DAG, subekspresi seperti a*b bisa dipakai dua kali. Menutup tree yang diperoleh dengan menggandakan DAG dapat menduplikasi pekerjaan, mengubah register pressure, atau tidak sah untuk efek samping. DP tree sederhana tidak lagi otomatis optimal untuk DAG umum; diperlukan aturan berbagi, penggunaan, dan model biaya yang lebih kaya. SelectionDAG aktual bukan sekadar tree covering ini.

Kode Python berikut model DP dengan biaya eksplisit. Leaf register/konstanta berformat tuple. Fungsi oracle membangkitkan seluruh penutupan pada tree kecil, lalu membandingkan dengan hasil DP.

<!-- python-test: cte10-tree-cover -->
```python
from functools import lru_cache
from itertools import product

REG = ("reg", "x")
K = ("imm", 7)

def tiles(t, fused_cost):
    op = t[0]
    if op == "reg":
        return [(0, ())]
    if op == "imm":
        return [(1, ())]
    a, b = t[1:]
    if op == "mul":
        return [(3, (a,b))]
    assert op == "add"
    result = [(2, (a,b))]
    if b[0] == "imm" and -16 <= b[1] <= 15:
        result.append((1, (a,)))
    if a[0] == "mul":
        result.append((fused_cost, (a[1],a[2],b)))
    return result

def solve(t, fused_cost):
    @lru_cache(None)
    def best(node):
        return min(w + sum(best(u) for u in children)
                   for w, children in tiles(node, fused_cost))
    return best(t)

def exhaustive(t, fused_cost):
    costs = []
    for w, children in tiles(t, fused_cost):
        for xs in product(*(exhaustive(u, fused_cost) for u in children)):
            costs.append(w + sum(xs))
    return costs

fused = ("add", ("mul", REG, REG), REG)
assert solve(fused, 4) == 4
assert solve(fused, 6) == 5
assert solve(("add", REG, K), 4) == 1
assert solve(("add", REG, ("imm", 20)), 4) == 3
trees = [REG, K]
for _ in range(2):
    trees = trees + [(op,a,b) for op in ("add","mul")
                     for a in trees for b in trees]
for t in trees:
    for fused_cost in (4,6):
        assert solve(t, fused_cost) == min(exhaustive(t, fused_cost))
```

Algoritme menyimpan hasil berdasarkan struktur tuple. Walau struktur identik dapat berbagi hasil komputasi analisis, biaya setiap frontier tetap dihitung untuk setiap kemunculan tree, bukan menganggap runtime subexpression otomatis berbagi.

**Landasan pengetahuan.** Kita membuktikan optimum terhadap model biaya yang dipilih. Biaya nyata dapat mencakup throughput, dependency latency, ukuran encoding, register pressure, cache atau microarchitecture. Jangan menyebut hasil optimum model sebagai assembly tercepat universal.

## CTE10.03 — Machine IR, register class dan target description

Machine IR (MIR) adalah representasi yang lebih dekat ke instruksi target daripada LLVM IR tingkat menengah. LLVM mempunyai MachineFunction, MachineBasicBlock, MachineInstr dan MachineOperand sebagai abstraksi code generation. MIR tekstual adalah format yang dapat dipakai untuk pengujian/debug, bukan sama dengan assembly final.

Register virtual adalah pengenal nilai sementara yang belum diberi lokasi register fisik. Register fisik adalah lokasi/mekanisme register yang didefinisikan target. Register class mendeskripsikan himpunan register yang cocok dengan jenis operand dan batasan instruksi.

Misalkan target hipotetis punya r0,r1 untuk integer, v0,v1 untuk vektor. Instruksi integer ADD tidak bisa memakai v1 hanya karena belum dipakai. Sebaliknya, operand tertentu mungkin menuntut register fisik tetap atau pasangan tertentu.

Register alias berarti dua nama register merujuk bagian storage yang tumpang tindih. Pada suatu ISA, register kecil dapat merupakan bagian register besar. Mengalokasikan dua nilai hidup pada alias yang sama dapat merusak nilai. Allocator harus memodelkan unit/alias, reserved register dan call-clobber.

Target description menyatakan kemampuan instruksi, format, register, subtarget dan batasan. TableGen adalah alat LLVM yang mengolah deskripsi deklaratif dalam file .td menjadi bagian kode/data yang dipakai compiler. Ia bukan compiler C biasa: pola dan struktur deskripsi bergantung domain TableGen. CodeGen juga memakai implementasi C++ target-specific seperti TargetInstrInfo, TargetRegisterInfo, TargetLowering, TargetFrameLowering dan TargetMachine.

Jalur backend konseptual:

1. LLVM IR dengan tipe dan operasi tingkat menengah.
2. Pemilihan/legality menuju machine instruction dengan register virtual/fisik tertentu.
3. Optimisasi machine instruction dan alokasi register.
4. Pembentukan frame, penggantian frame index, prologue/epilogue.
5. Emisi assembly atau object.

GlobalISel dapat mempunyai generic virtual register dan informasi register bank sebelum selected instruction final. Register bank bukan sama dengan register class konkret. Pipeline tiap target/tingkat optimisasi dapat berbeda.

**Landasan pengetahuan.** Ketika memberi klaim mengenai LLVM, periksa source pada revisi yang dipakai, bukan hanya nama kelas di tutorial lama. Diagram ini menjelaskan pembagian tanggung jawab, bukan urutan semua pass yang pasti.

## CTE10.04 — Register allocation, interference graph dan coloring

*Register allocation* berarti memilih register fisik atau storage untuk nilai temporer. Register fisik terbatas. Jika dua nilai perlu hidup bersamaan dan berbeda, keduanya umumnya tidak dapat memakai lokasi yang sama pada saat itu.

Liveness analysis menentukan nilai yang mungkin dibutuhkan di masa depan sebelum didefinisikan ulang. Untuk setiap instruction atau basic block dengan successor, liveness backward dapat dihitung melalui:

```math
\operatorname{Out}(b)=\bigcup_{s\in\operatorname{Succ}(b)}\operatorname{In}(s)
```

```math
\operatorname{In}(b)=\operatorname{Use}(b)\cup
(\operatorname{Out}(b)\setminus\operatorname{Def}(b))
```

Untuk phi dan edge-specific use, model harus menangani penggunaan pada edge yang sesuai. Di sini kita memakai program lurus tanpa phi.

Misal t1 dan t2 hidup bersama pada titik P, t2 dan t3 hidup bersama pada Q, tetapi t1 dan t3 tidak pernah hidup bersama. Interference graph memiliki simpul t1,t2,t3 dan sisi (t1,t2),(t2,t3). Sisi berarti tidak boleh memberi register sama (dengan asumsi class sama, tidak ada alias tambahan).

Graph coloring memberi warna pada simpul sehingga sisi menghubungkan warna berbeda. Warna mewakili register fisik. Dua register cukup: t1 dan t3 warna R0, t2 R1. Jika semua tiga pasang bertetangga, triangle membutuhkan tiga warna; dua register tidak cukup tanpa spill atau transformasi lain.

Algoritme heuristik sederhana untuk K warna:

1. Cari simpul degree kurang dari K, hapus sementara dan tumpuk.
2. Bila tidak ada, pilih kandidat spill (biaya/perkiraan liveness).
3. Pulihkan simpul dari stack dan pilih warna yang tidak dipakai tetangga.
4. Jika gagal, masukkan spill dan ulangi analisis.

Simpul degree tinggi tidak otomatis mustahil diwarnai; keputusan spill heuristik. Graph coloring umum untuk K>=3 adalah masalah sulit secara komputasi. Allocator nyata harus mempertimbangkan register class, precolored register, alias, constraint instruksi, loop frequency dan call.

Liveness juga membantu memahami bahwa jumlah variabel di source bukan register pressure. Dua puluh variabel yang dipakai satu demi satu mungkin memakai sedikit register, sementara tiga nilai hidup bersama dapat memaksa spill pada target dua register.

## CTE10.05 — Linear scan, spill/reload dan coalescing

Linear scan menyusun live interval menurut awal interval, lalu memilih register ketika nilai menjadi aktif. *Spill* berarti memindahkan nilai yang perlu disimpan ke memori (misalnya slot stack); *reload* berarti membacanya kembali. *Coalescing* berarti menggabungkan penempatan dua temporary (misalnya sumber dan tujuan copy) menjadi register yang sama bila sah.

Gunakan interval setengah terbuka [start,end). Dua interval bertemu pada batas tetapi tidak beririsan bila yang satu berakhir tepat saat yang lain mulai.

Misal:

| Nilai | Awal | Akhir |
| --- | --- | --- |
| a | 0 | 4 |
| b | 1 | 3 |
| c | 3 | 6 |

Target memiliki dua register. a memakai R0, b R1. Saat c mulai 3, b berakhir sehingga R1 bebas. Tidak perlu spill. Jika c mulai 2, ketiganya aktif, perlu spill atau split interval, kecuali target memiliki lokasi lain yang sah.

Linear scan biasanya memproses expired interval dan mengembalikan register ke pool. Jika tidak ada register, heuristik dapat memilih interval dengan akhir paling jauh untuk spill jika menguntungkan, atau spill interval baru. Alokasi nyata bisa melakukan split interval (menempatkan segmen live range berbeda), menambahkan store/reload, serta rematerialization (menghitung kembali nilai murah) alih-alih reload.

Kode berikut model sederhana tanpa split. Interval yang sudah diberi register dilepas bila end<=start; jika semua penuh, spill interval baru. Ini deterministik dan aman untuk model, tetapi bukan optimizer spill-cost terbaik.

<!-- python-test: cte10-linear-scan -->
```python
def allocate(intervals, nregs):
    slots = {}
    active = []
    for name, start, end in sorted(intervals, key=lambda x:(x[1],x[0])):
        assert start < end
        active = [(e,r) for e,r in active if e > start]
        used = {r for _,r in active}
        free = [r for r in range(nregs) if r not in used]
        if free:
            r = free[0]
            slots[name] = r
            active.append((end,r))
        else:
            slots[name] = None
    return slots

def verify(intervals, slots, nregs):
    for a, sa, ea in intervals:
        assert slots[a] is None or 0 <= slots[a] < nregs
        for b, sb, eb in intervals:
            if a != b and max(sa,sb) < min(ea,eb):
                assert slots[a] is None or slots[b] is None or slots[a] != slots[b]

base = [("a",0,4),("b",1,3),("c",3,6)]
assert allocate(base,2) == {"a":0,"b":1,"c":1}
hard = [("a",0,4),("b",1,3),("c",2,6)]
assert allocate(hard,2)["c"] is None
for mask in range(1,64):
    allints = [("a",0,3),("b",1,4),("c",2,5),
               ("d",3,6),("e",4,7),("f",1,7)]
    xs = [t for i,t in enumerate(allints) if mask & (1 << i)]
    for k in range(1,4):
        verify(xs, allocate(xs,k), k)
```

Model memberi None sebagai keputusan spill, tetapi tidak menyisipkan store/reload sehingga tidak menjadi compiler eksekutabel. Penyisipan nyata harus mempertahankan semantik, frame alignment dan liveness dari temporary reload.

Copy x=y dapat dihapus bila x dan y boleh diberi register sama dan live range/constraint memungkinkan; jika y masih hidup dengan nilai berbeda ketika x diubah, menggabungkan secara buta merusak nilai. Coalescing dapat meningkatkan degree graph sehingga trade-off diperlukan.

**Landasan pengetahuan.** Validasi alokasi dengan memeriksa semua overlap terhadap register fisik, bukan hanya jumlah register. Test model interval sederhana belum membuktikan allocator LLVM sebenarnya, terutama terhadap control flow, class/alias, call dan efek spill.


## Latihan (40 soal)

1. ADDI legal −16..15; apakah +15 sah?
2. Apakah +16 sah sebagai immediate model?
3. i64 split xL=FFFFFFFF, yL=2, carry?
4. xH=4,yH=2,carry=1. High?
5. Apa beda legalize type dan operation?
6. Apakah f32 selalu boleh dihitung sebagai f64 lalu dipotong?
7. Mengapa memory chain perlu?
8. Apa beda SelectionDAG dan GlobalISel?
9. Biaya MUL 3, ADD 2, tanpa MADD. Total tree a*b+c?
10. MADD biaya 4. Pilihan optimum?
11. MADD biaya 6. Pilihan?
12. ADD r,7 dengan ADDI biaya 1. Biaya minimum?
13. ADD r,20, konstanta biaya 1, ADD 2. Total?
14. Apa frontier tile MADD yang menutup ADD(MUL(a,b),c)?
15. Mengapa DP tree optimal dalam model?
16. Apakah DP tree membuktikan DAG optimum?
17. Apa MachineFunction?
18. Apa perbedaan virtual dan physical register?
19. r0,r1 integer, v0 vektor, ADD integer. v0 legal?
20. Apa register alias?
21. Reserved SP boleh dialokasikan sembarang?
22. Apa fungsi TableGen .td?
23. Apa perbedaan MIR dan assembly akhir?
24. Apakah semua backend memakai pipeline yang sama?
25. Use={a}, Def={b}, Out={b,c}. Hitung In.
26. Out block dengan successor In={q} dan {r,s}.
27. Graph path a-b-c, 2 warna. Beri warna.
28. Triangle tiga simpul, 2 warna. Bisa?
29. Degree simpul=1, K=2. Bisa simplify?
30. Degree≥K berarti pasti spill?
31. Mengapa phi butuh penangan edge use?
32. Apakah 20 variabel source berarti 20 register?
33. Interval a[0,3), b[3,5) overlap?
34. a[0,4), b[3,5) overlap?
35. a[0,4), b[1,3), c[3,6), K=2. Spill?
36. Jika c mulai 2, K=2. Apa keputusan allocator model?
37. Apa reload?
38. Apa rematerialization?
39. Kapan copy dapat di-coalesce?
40. Apakah allocator contoh menghasilkan store/reload?

## Evaluasi (10 soal)

Nilai 4/soal; target 32/40. Jelaskan aturan, langkah dan batas klaim.

1. Legalize penjumlahan unsigned i64 xH=2,xL=FFFFFFFF; yH=3,yL=1.
2. Jelaskan mengapa penggantian operasi IR menjadi satu instruksi perlu memeriksa overflow/flag.
3. Model ADD cost2, MUL cost3, MADD cost6. Hitung minimum dan mengapa greedy terbesar gagal.
4. Tree shared DAG a*b dipakai dua kali. Apa batas DP tree?
5. r0,r1 alias penyimpanan sama. Dua nilai hidup class integer. Apa konflik?
6. Graph cycle a-b-c-d-a. Beri 2-coloring.
7. Use={x}, Def={y}, Out={y,z}. Hitung In.
8. Interval a[0,2), b[1,4), c[2,5), K=2. Trace.
9. Tiga interval semua overlap dan dua register. Mengapa None bukan program final?
10. Rancang tiga validasi sebuah alokasi nyata.

## Solusi latihan

1. Ya.
2. Tidak; materialisasi atau bentuk lain.
3. Low=1, carry=1.
4. 7.
5. Tipe vs operasi pada tipe/target yang didukung.
6. Tidak, rounding/semantik dapat berbeda.
7. Efek samping dan dependensi memori tidak boleh hilang.
8. Representasi/framework seleksi berbeda; GlobalISel memakai Generic MIR dan pipeline target.
9. 5.
10. MADD.
11. MUL+ADD biaya 5.
12. 1.
13. 3.
14. a,b,c.
15. Setiap tile akar menyisakan subtree independen, biaya aditif.
16. Tidak, shared node dan efek samping mengubah masalah.
17. Representasi fungsi pada tingkat machine code LLVM.
18. Nama sementara vs lokasi target nyata.
19. Tidak pada model.
20. Nama register dengan storage yang tumpang tindih.
21. Tidak, constraint target.
22. Mendeskripsikan pola/format/register untuk menghasilkan data/kode target.
23. MIR masih dapat memuat abstraksi/virtual register; assembly sudah target textual.
24. Tidak.
25. {a,c}.
26. {q,r,s}.
27. a,c R0; b R1.
28. Tidak.
29. Ya, `degree<K`.
30. Tidak, graph mungkin tetap K-colorable.
31. Operand phi berlaku pada edge predecessor tertentu.
32. Tidak, ditentukan liveness.
33. Tidak.
34. Ya.
35. Tidak, b expire saat c mulai.
36. Spill c.
37. Membaca nilai yang sebelumnya disimpan ke slot.
38. Hitung kembali nilai murah alih-alih load dari stack.
39. Jika register class/constraint cocok dan nilai hidup tidak konflik.
40. Tidak, hanya peta dan keputusan spill.

## Solusi evaluasi

1. sL=0, carry=1, sH=6.
2. Semantik modular/poison/flag/tipe harus sesuai, bukan algebra angka bebas.
3. 5 dengan MUL+ADD, bukan tile terbesar biaya6.
4. Tree unfolding menghitung kemunculan terpisah; DAG perlu model reuse/register pressure; efek samping tak boleh diduplikasi.
5. Tidak boleh menempatkan keduanya pada alias sama saat overlap.
6. a,c R0; b,d R1.
7. {x,z}, karena y dibunuh oleh definisi.
8. a R0,b R1; saat c start2 a expired, c R0.
9. Butuh store/reload atau rematerialization yang mempertahankan data, frame dan liveness.
10. No overlap pada register/alias, operand class/ABI sah, spill/reload preserve nilai dan stack alignment, test jalur CFG.

## Kredit dan batas sumber

- K40 LLVM commit 2078da43e25a4623cab2d0d60decddf709aaea28, [CodeGenerator.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CodeGenerator.rst) (Instruction Selection, LegalizeTypes/Ops, Machine Representation, Register Allocation), [GlobalISel/index.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/GlobalISel/index.rst), [WritingAnLLVMBackend.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/WritingAnLLVMBackend.rst) (target description/TableGen). Ketiganya diakses pada commit tersebut; sebagian dokumentasi historis, jangan gunakan nomor register lama sebagai fakta LLVM terkini.
- K41 Cornell CS4120, [Tiling notes](https://www.cs.cornell.edu/courses/cs4120/2022sp/notes.html?id=tiles), [Calling Conventions and simple allocation](https://www.cs.cornell.edu/courses/cs4120/2021sp/notes/callconv/), [Live variable analysis](https://courses.cs.cornell.edu/cs4120/2021sp/notes/livevar/index.html), [Register Allocation notes](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes.html?id=regalloc).
- K39 MIT6.035 S10 [Project 5 Optimizer](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/7939f2626dbb3cbc8ff688c51e5b6cb1_MIT6_035S10_proj05.pdf): instruction selection, list scheduling, register allocation sebagai optimasi yang mempertahankan semantik.

Model mesin, kode Python dan soal original. Python test memeriksa model sempit, bukan membangun atau menguji backend LLVM yang sebenarnya.
