# Bab 6.1 B — SSA yang hemat dan keluar kembali dari SSA

SSA yang benar belum tentu ringkas. Kita dapat menghindari phi yang tidak dibutuhkan, mengangkat local allocation ke SSA value, dan nanti menerjemahkan phi menjadi pemindahan nilai.

## CTE06.05 — Pruned SSA, liveness dan critical edge

*Prune* berarti memangkas. Pruned SSA menghindari phi untuk variabel yang tidak live-in pada block frontier.

Variabel live pada suatu titik jika terdapat path menuju penggunaan nilainya sebelum ia didefinisikan ulang. Ini analisis may, bukan prediksi pasti path runtime.

Untuk basic block B, USE(B) berisi variabel yang dibaca sebelum definisi pertama di B; DEF(B) berisi variabel yang didefinisikan B.

```math
OUT(B)=\bigcup_{S\in\operatorname{Succ}(B)}IN(S).
```

```math
IN(B)=USE(B)\cup(OUT(B)\setminus DEF(B)).
```

Mulai kosong, ulangi hingga fixed point. Ini persamaan liveness atas IR sebelum SSA. Setelah SSA, incoming phi use perlu diperlakukan di edge.

Contoh:
```text
E -> A,B
A: x=11; goto J
B: x=22; goto J
J: x=9; return x
```

DF(A) dan DF(B) berisi J. Namun J mendefinisikan x sebelum menggunakannya, sehingga nilai x masuk tidak live. Pruned SSA tidak membutuhkan phi x di J.

Ubah J menjadi return x+9. Sekarang x live-in di J, phi diperlukan. Outcome A memberi 20 dan B memberi 31.

Pruned penempatan IDF untuk suatu variabel memasukkan phi pada frontier yang live-in dan mengiterasikan frontier phi baru. Liveness harus dihitung dengan tepat; jangan menghapus phi hanya karena satu trace tidak menggunakan nilai.

### Critical edge

Edge P→J disebut critical ketika P memiliki lebih dari satu successor dan J mempunyai lebih dari satu predecessor. Kata *critical* berarti titik yang menentukan keputusan.

Misalkan P bercabang ke J atau X, Q juga mengalir ke J. Phi J memerlukan nilai dari P yang dipilih hanya jika P→J. Menempatkan copy di ujung P tanpa membedakan successor dapat mengubah jalur P→X. Menempatkannya di awal J tanpa membedakan predecessor juga salah.

Solusinya pecah edge P→J dengan block baru K:

```text
P -> K -> J
P -> X
Q -> J
```

Pindahkan tindakan khusus edge P→J ke K dan ubah label incoming J dari P ke K. Transformasi CFG harus menjaga predecessor, successor, dominance, metadata relevan dan semantik cabang.

Critical edge bukan kesalahan bentuk SSA. Ia menjadi perhatian saat menyisipkan tindakan yang harus terjadi khusus pada satu edge.

## CTE06.06 — Mem2reg, promotable alloca dan batas

*Promote Memory to Register* (mem2reg) adalah pass LLVM yang mengganti penyimpanan lokal tertentu dengan SSA values. Nama register di sini adalah virtual SSA value, bukan janji register fisik.

LLVM 21.1.8 source dipin pada commit 2078da43e25a4623cab2d0d60decddf709aaea28. Mem2Reg.cpp memeriksa alloca pada entry block dan memanggil isAllocaPromotable. PromoteMemoryToRegister.cpp berisi predicate dan mekanisme rename.

Kasus mudah: alloca i32 di entry, semua akses load/store langsung dengan tipe yang cocok, tidak volatile, pointer tidak disimpan atau diberikan ke fungsi lain. Nilai setiap load dapat diganti dengan definisi SSA yang mencapai load tersebut.

Contoh asli lengkap:

<!-- llvm-ir-test: cte06-mem2reg-branch -->
```llvm
define i32 @from_memory(i1 %c) {
entry:
  %slot = alloca i32, align 4
  br i1 %c, label %left, label %right
left:
  store i32 19, ptr %slot, align 4
  br label %join
right:
  store i32 31, ptr %slot, align 4
  br label %join
join:
  %v = load i32, ptr %slot, align 4
  ret i32 %v
}
define i32 @from_ssa(i1 %c) {
entry:
  br i1 %c, label %left, label %right
left:
  br label %join
right:
  br label %join
join:
  %v = phi i32 [19, %left], [31, %right]
  ret i32 %v
}
define i32 @main() {
entry:
  %a = call i32 @from_memory(i1 true)
  %b = call i32 @from_ssa(i1 true)
  %c = call i32 @from_memory(i1 false)
  %d = call i32 @from_ssa(i1 false)
  %p = icmp eq i32 %a, 19
  %q = icmp eq i32 %b, 19
  %r = icmp eq i32 %c, 31
  %s = icmp eq i32 %d, 31
  %pq = and i1 %p, %q
  %rs = and i1 %r, %s
  %ok = and i1 %pq, %rs
  %result = select i1 %ok, i32 0, i32 1
  ret i32 %result
}
```

Ekspektasi clang 21.1.8 O0/O2 exit 0. Untuk melihat perubahan pass, simpan modul sebagai memory.ll; resep berikut belum dijalankan di lingkungan naskah:

```sh
opt -S -passes=mem2reg memory.ll -o promoted.ll
opt -passes=verify -disable-output promoted.ll
```

Periksa from_memory setelah pass, bukan hanya fungsi from_ssa yang sudah berisi phi sejak awal. Prediksi promotable slot hilang dan join memuat phi yang setara; penamaan dapat berbeda.

### Batas predicate pada revisi yang dipin

Baca source isAllocaPromotable, bukan hanya tutorial lama. Ia menerima direct load/store non-volatile dengan tipe nilai yang cocok. Store dari pointer alloca itu sendiri (escape) tidak diterima. Beberapa intrinsic lifetime/droppable dan fake_use diizinkan; bitcast dan zero-index GEP tertentu yang dipakai hanya untuk lifetime/droppable juga ditangani. Atomic local access tidak otomatis ditolak oleh predicate tersebut karena objek lokal yang tidak escape mempunyai konteks khusus.

Pass wrapper mencari entry-block allocas; heap dan global bukan target pass itu. Untuk field aggregate dengan GEP penggunaan data, pola sering membutuhkan SROA (Scalar Replacement of Aggregates) lebih dulu.

Tutorial Kaleidoscope memberi aturan sederhana untuk frontend dan sebagian contoh masih memakai typed pointer lama. Jangan mengubah aturan tutorial menjadi klaim blanket bahwa setiap aggregate atau setiap atomic local alloca mustahil dipromosikan. Source 21.1.8 predicate menjadi batas lebih presisi: kesesuaian tipe dan penggunaan aktual menentukan.

Source ComputeLiveInBlocks menelusuri penggunaan dan predecessor, membedakan store-before-load dari load-before-store. Himpunan defining blocks dan live-in blocks diberikan pada IDF calculator. Versi runtime pass memakai worklist/undo state untuk rename, bukan salinan persis pseudocode dominator-tree buku.

Jangan menggunakan load uninitialized untuk membuktikan kesetaraan nilai tertentu. Source promotion memiliki initial undef pada kasus tertentu serta penanganan poison/unreachable/metadata; hasil tidak dipilih menjadi nol secara universal. Bab 7 membahas semantiknya.

## CTE06.07 — Out-of-SSA, parallel copy dan cycle breaking

Out-of-SSA mengubah SSA menjadi bentuk yang dapat diimplementasikan dengan assignment atau pemindahan lokasi konkret. Phi memberi daftar copy khusus setiap incoming edge.

Jika satu edge mengandung dua phi:

```text
(a',b') = (b,a)
```

Makna ini adalah parallel copy. Semua source memakai nilai lama. Bila a=2,b=9, hasil a'=9,b'=2.

Setelah register allocation atau pemetaan nama, copy dapat perlu menukar lokasi a/b. Implementasi salah:

```text
a = b
b = a
```

Hasil a=9,b=9, kehilangan nilai lama 2. Perbaikan menggunakan temporary t:

```text
t = a
a = b
b = t
```

Cycle breaking berarti memutus siklus dependensi copy. Untuk himpunan assignment tujuan unik, buang identity copy dulu. Jika terdapat destination yang tidak muncul sebagai source pending, kita boleh menulis destination itu tanpa merusak nilai yang masih diperlukan. Jika tidak, simpan suatu destination lama ke temp baru, ganti seluruh pemakaian nilai lama dalam pending sources menjadi temp, kemudian lanjut.

Critical edge dapat dipecah agar copy hanya dilaksanakan pada edge yang sesuai.

### Model Python scheduler

Model ini bekerja pada lokasi bernama, tujuan unik dan source yang tersedia. Temporary punya namespace unik. Tes membandingkan hasil serial dengan snapshot parallel pada semua permutasi hingga lima lokasi dan chain yang memakai source berulang.

<!-- python-test: cte06-parallel-copy -->
```python
from itertools import permutations

def schedule(copies):
    pending = {d: s for d, s in copies.items() if d != s}
    reserved = set(copies) | set(copies.values())
    result = []
    counter = 0
    while pending:
        sources = set(pending.values())
        done = next((d for d in pending if d not in sources), None)
        if done is not None:
            result.append((done, pending.pop(done)))
            continue
        saved = next(iter(pending))
        temp = f"temporary{counter}"
        while temp in reserved:
            counter += 1
            temp = f"temporary{counter}"
        counter += 1
        reserved.add(temp)
        result.append((temp, saved))
        pending = {d: (temp if s == saved else s)
                   for d, s in pending.items()}
    return result

def verify(copies, initial):
    expected = {d: initial[s] for d, s in copies.items()}
    state = dict(initial)
    for d, s in schedule(copies):
        state[d] = state[s]
    assert all(state[d] == v for d, v in expected.items())

for size in range(1, 6):
    names = [f"v{i}" for i in range(size)]
    initial = {x: i for i, x in enumerate(names)}
    for order in permutations(names):
        verify(dict(zip(names, order)), initial)
verify({"a":"b","b":"c","c":"b","d":"a"},
       {"a":2,"b":5,"c":9,"d":10})
```

Argumen terminasi: copy yang aman mengurangi jumlah pending. Saat tidak ada tujuan aman, semua tujuan pending muncul dalam source pending. Menyelamatkan sebuah tujuan dan mengganti source yang memakai nilai lamanya menghilangkan ketergantungan pada nilai lama tujuan itu; setidaknya satu tujuan kini aman. Jadi setelah sejumlah langkah terbatas, semua copy selesai.

Ini bukan register allocator LLVM dan tidak mengklaim meminimalkan copy. Coalescing dapat mengurangi copy yang tidak perlu bila liveness/interference memungkinkan.

## CTE06.08 — SSA invariants dan verifier examples

Verifier memeriksa kontrak struktural IR. Ia tidak membuktikan bahwa fungsi memenuhi spesifikasi pengguna atau bebas dari UB pada input arbitrary.

Beberapa invariant LLVM:

- Nama local SSA didefinisikan unik; operand mempunyai tipe yang sesuai.
- Definisi mendominasi use biasa; jika satu block, definisi sebelum penggunaan.
- Phi muncul sebelum instruksi non-phi dan incoming list sesuai predecessor.
- Setiap block dalam definisi fungsi mempunyai terminator di akhir.
- Tipe operand ret sesuai return type fungsi.
- Branch bersyarat memakai i1.

Source Verifier.cpp pinned memperiksa jumlah incoming phi terhadap predecessor edge, termasuk bila beberapa edge dari block sama: repeated incoming label harus membawa nilai identik. Tutorial graf sederhana bab ini tidak memerlukan kasus paralel itu.

Contoh INVALID, sengaja tidak menjadi test eksekusi:

```llvm
define i32 @bad_dominance(i1 %c) {
entry:
  br i1 %c, label %a, label %b
a:
  %v = add i32 2, 3
  br label %j
b:
  br label %j
j:
  ret i32 %v
}
```

Path entry→b→j tidak melalui definisi v. Verifier harus menolak IR walaupun nilai v selalu 5 bila jalur a dilalui.

Perbaiki dengan phi incoming 5 dari a dan nilai yang didefinisikan program asal dari b, misalnya 8 bila kontrak memang demikian. Jangan memilih 8 sembarang pada compiler nyata.

Contoh phi dengan hanya satu incoming sementara block mempunyai dua predecessor juga invalid. Menghapus predecessor edge dari CFG mewajibkan memperbarui phi.

Reproduksi negatif (simpan contoh invalid sebagai bad.ll):

```sh
llvm-as bad.ll -o bad.bc
```

Ekspektasi nonzero dan diagnostic verifier, bukan log yang sudah dijalankan. Jangan menjalankan modul invalid sebagai eksperimen hasil nilai.

Sebaliknya, IR yang structurally valid dapat memuat division by zero atau flag yang dilanggar saat runtime. Verifier tidak membuktikan semua input memenuhi precondition itu. Test correctness menjalankan contoh defined dengan oracle, dan test transformasi memeriksa bentuk/semantic preservation sesuai kebutuhan.


## Latihan bertingkat

**L1.** Apa arti pruned SSA?

**L2.** Apa arti liveness may?

**L3.** Block x=2; y=x. Apakah x live-in berdasarkan block ini?

**L4.** Block y=x; x=2. Apakah x live-in?

**L5.** Persamaan OUT liveness memakai predecessor atau successor?

**L6.** Mengapa mulai liveness dengan himpunan kosong?

**L7.** Diamond A/B mendefinisikan x, J x=4; return x. Phi needed?

**L8.** Diamond A/B mendefinisikan x, J return x. Phi needed?

**L9.** Apa critical edge?

**L10.** P→J, P hanya satu successor, J dua predecessor. Critical?

**L11.** P dua successor, J satu predecessor. Critical?

**L12.** Kenapa copy di akhir P pada critical edge berisiko?

**L13.** Bagaimana split edge P→J?

**L14.** Apakah critical edge membuat SSA invalid?

**L15.** Apa mem2reg?

**L16.** Apakah SSA virtual register adalah register fisik?

**L17.** Entry alloca i32 dengan direct nonvolatile load/store sesuai tipe: kandidat?

**L18.** Alloca pointer dikirim ke fungsi biasa: kandidat mem2reg?

**L19.** Volatile load dari alloca: kandidat?

**L20.** Apakah semua atomic local load selalu ditolak?

**L21.** Apakah pass wrapper memilih global variable?

**L22.** Apa kegunaan SROA?

**L23.** from_memory(true) contoh IR?

**L24.** from_memory(false)?

**L25.** Apakah load tanpa store pasti bernilai nol?

**L26.** Apa parallel copy?

**L27.** a=2,b=9, parallel a←b,b←a. Hasil?

**L28.** Serial a=b;b=a. Hasil?

**L29.** Apa temporary untuk cycle?

**L30.** Identity copy a←a perlu dilaksanakan?

**L31.** Pending a←b,c←a. Mana destination aman dahulu?

**L32.** Mengapa temporary harus nama unik?

**L33.** Apa register coalescing?

**L34.** Apakah verifier mengecek tipe ret?

**L35.** Apakah phi boleh setelah instruksi add biasa?

**L36.** Phi dua predecessor, satu incoming. Valid?

**L37.** Apakah branch condition i32 valid LLVM?

**L38.** Definisi hanya di blok A, penggunaan biasa J juga dapat dicapai B. Valid?

**L39.** Apakah verifier membuktikan division by zero tak mungkin?

**L40.** Mengapa invalid IR diuji dengan verifier, bukan dijalankan?

## Evaluasi mandiri

4 poin per soal, target 32/40. Gunakan semantics edge dan snapshot source untuk parallel copy.

**E1.** Hitung IN/OUT x untuk A:x=11;B:x=22; keduanya ke J:return x+9.

**E2.** Ubah J menjadi x=9;return x; hitung live-in J dan phi.

**E3.** CFG P→J,X; Q→J. P incoming x1, Q x2. Tempatkan copy khusus P.

**E4.** Jelaskan hasil mem2reg untuk diamond store 19/31 lalu load.

**E5.** Mengapa pointer escape mencegah promosi umum?

**E6.** Parallel a←b,b←c,c←a, awal 1,2,3. Jadwal benar.

**E7.** Parallel a←b,b←c,d←a; awal a=1,b=2,c=3,d=4. Jadwal.

**E8.** Apa yang salah pada LLVM phi yang punya dua incoming dari predecessor sama dengan nilai berbeda?

**E9.** Berikan dua jenis pengujian pass selain verifier.

**E10.** Bukti ringkas termination copy scheduler.

## Kunci dan pembahasan

**L1.** SSA yang menghindari phi untuk variabel yang tidak live-in.

**L2.** Ada path penggunaan sebelum definisi ulang, bukan semua path.

**L3.** Tidak karena x didefinisikan sebelum use.

**L4.** Ya.

**L5.** Successor.

**L6.** Untuk least fixed point may analysis yang tumbuh monoton.

**L7.** Tidak untuk x di J, incoming x tidak live.

**L8.** Ya bila definisi berbeda dan x live-in.

**L9.** Source punya >1 successor dan destination >1 predecessor.

**L10.** Tidak.

**L11.** Tidak.

**L12.** Copy terjadi pula ketika P memilih successor lain.

**L13.** Ganti P→J dengan P→K→J, update phi incoming label P menjadi K.

**L14.** Tidak.

**L15.** Promosi local memory allocation yang memenuhi syarat menjadi SSA values.

**L16.** Tidak.

**L17.** Ya, jika semua penggunaan memenuhi predicate.

**L18.** Tidak menurut direct-use predicate umum.

**L19.** Ditolak predicate.

**L20.** Tidak, pinned predicate mengizinkan direct local atomic load/store sesuai syarat.

**L21.** Tidak, entry-block alloca.

**L22.** Memecah/menangani aggregate storage sehingga scalar promotion mungkin.

**L23.** 19.

**L24.** 31.

**L25.** Tidak; bukan kontrak mem2reg atau LLVM.

**L26.** Assignment yang seluruh source dibaca dari state lama.

**L27.** a=9,b=2.

**L28.** a=9,b=9, salah.

**L29.** Lokasi baru untuk menyimpan nilai lama yang akan ditimpa.

**L30.** Tidak pada model copy.

**L31.** c karena tidak muncul sebagai source pending.

**L32.** Agar tidak menimpa lokasi source/destination yang sudah ada.

**L33.** Menggabungkan lokasi nilai jika aman terhadap interference untuk mengurangi move.

**L34.** Ya.

**L35.** Tidak.

**L36.** Tidak.

**L37.** Tidak, conditional branch memerlukan i1.

**L38.** Tidak, definisi tidak mendominasi use.

**L39.** Tidak.

**L40.** Tidak memenuhi kontrak struktural; hasil eksekusi bukan oracle sah.

**E1.** IN(J)={x}, OUT(A)=OUT(B)={x}, IN(A)=IN(B)=kosong karena x dibunuh/defined, phi x diperlukan.

**E2.** USE(J) kosong, IN(J) kosong bila exit; phi x tidak dibutuhkan.

**E3.** Split P→K→J; copy x←x1 di K, update phi label K, Q incoming tetap.

**E4.** Phi di join memilih 19 dari left atau31 dari right, alloca/load/store lokal yang memenuhi syarat dihapus.

**E5.** Akses dari luar jalur direct dapat membaca/mengubah lokasi; predicate tidak memiliki dasar menghapus memory state.

**E6.** t=a; a=b; b=c; c=t; hasil2,3,1.

**E7.** d=a terlebih dahulu; a=b; b=c; hasil a2,b3,d1.

**E8.** Pinned verifier menolak duplicate incoming block dengan operand berbeda; edge count dan label harus cocok.

**E9.** FileCheck bentuk transformasi sesuai maksud dan differential execution defined inputs terhadap oracle.

**E10.** Setiap langkah aman menghapus satu pending; bila siklus, simpan tujuan dan ganti source ke temp sehingga tujuan itu tidak lagi source pending, memungkinkan penghapusan. Pending finite.

## Kredit sumber

- K40 LLVM 21.1.8 pinned commit 2078da43e25a4623cab2d0d60decddf709aaea28 actual [Mem2Reg.cpp](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/lib/Transforms/Utils/Mem2Reg.cpp), [PromoteMemoryToRegister.cpp](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/lib/Transforms/Utils/PromoteMemoryToRegister.cpp), fungsi isAllocaPromotable, ComputeLiveInBlocks, RenamePass dan IDF usage; [Verifier.cpp](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/lib/IR/Verifier.cpp) visitBasicBlock/visitBranchInst/visitReturnInst, [Kaleidoscope Ch7](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/tutorial/MyFirstLanguageFrontend/LangImpl07.rst) mutable variables and mem2reg (historical typed-pointer exposition contrasted with pinned actual code), LangRef phi/wellformedness. Semua contoh dibuat sendiri.
- K41 [Cornell CS4120 Spring2026 Reaching definitions and SSA](https://courses.cs.cornell.edu/courses/cs4120/2026sp/notes/reachdef/index.html), actual converting to/from SSA, live-in criterion dan coalescing. K42 [Cytron et al. 1991](https://www.cs.utexas.edu/~pingali/CS380C/2010/papers/ssaCytron.pdf), §4–5 pp465–473, penempatan/rename; model copy scheduler mandiri.
- K39 MIT6.035 [Lec10 dataflow](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/be85c47286095ba746869450318469a7_MIT6_035S10_lec10.pdf), analisis fixed point dan tradeoff informasi pada merge. Program Python/LLVM ditandai untuk CI; resep opt/as dan diagnostic adalah prediksi, bukan log yang telah dijalankan.

Audit independen model parallel-copy melalui JavaScript: 723 perbandingan nilai pada seluruh permutasi lokasi 1–5 dan contoh chain/cycle. Python dan IR CI tetap terpisah.
