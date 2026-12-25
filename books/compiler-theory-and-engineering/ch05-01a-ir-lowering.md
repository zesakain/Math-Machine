# Bab 5.1 A — IR dan penurunan aliran kontrol

Frontend telah menghasilkan typed AST. Sekarang compiler perlu representasi yang lebih mudah dianalisis dan diterjemahkan. Kita mulai dari bahasa intermediate sederhana, kemudian memberi contoh LLVM IR yang ditautkan ke revisi tertentu.

Lowering bukan optimisasi bebas: ia harus mempertahankan makna program menurut kontrak bahasa, termasuk urutan efek dan bentuk error yang teramati.

## CTE05.01 — Intermediate representation, tree IR dan three-address code

IR (*intermediate representation*) ialah representasi program di antara sumber dan keluaran target. Intermediate berarti perantara. Compiler dapat memakai lebih dari satu tingkat:
- HIR dekat dengan struktur bahasa, misalnya blok, loop, record dan tipe sumber.
- MIR menyederhanakan operasi untuk analisis, misalnya graph aliran kontrol.
- LIR mendekati operasi target, register dan akses memori.

Nama HIR/MIR/LIR bukan standar universal. Masing-masing compiler memilih abstraksi, invariants dan tahap yang berbeda.

Tree IR menyatakan operasi sebagai pohon. Ekspresi m*(n+2) dapat berupa Mul(Temp(m),Add(Temp(n),Const(2))). Hubungan antara hasil anak dan input parent implisit di sisi pohon.

Three-address code (TAC) memecah ekspresi menjadi instruksi yang biasanya mempunyai maksimal dua sumber dan satu tujuan. Contoh:

```text
t0 = add n, 2
t1 = mul m, t0
```

Temp disebut temporary, nilai sementara internal compiler. TAC mempermudah melihat definisi dan penggunaan. Satu TAC instruksi tidak harus menjadi satu mesin instruksi target. Tree IR dapat lebih mudah dibangun rekursif; TAC bisa mempermudah analisis dan transformasi, tetapi harus membuat nilai antara eksplisit.

Representasi stack-machine alternatif menggunakan push operand, operasi terhadap top of stack, lalu push hasil. Cocok untuk interpreter sederhana. Namun pemindahan operasi perlu menjaga stack state dan dependency.

LLVM IR adalah typed SSA-based IR dengan representasi tekstual, bitcode dan in-memory yang berkorespondensi. SSA (*static single assignment*) berarti setiap nilai bernama hasil instruksi mempunyai satu definisi statis; satu instruksi dalam loop dapat dieksekusi berkali-kali secara dinamis. SSA detail dan konstruksi menjadi materi berikutnya. IR berikut hanya contoh arithmetic kecil:

```llvm
define i32 @calc(i32 %m, i32 %n) {
entry:
  %t0 = add i32 %n, 2
  %t1 = mul i32 %m, %t0
  ret i32 %t1
}
```

Global/function identifier diawali @, local value identifier diawali %. i32 ialah integer bit-vector 32 bit, bukan secara intrinsik tipe signed C; interpretasi signed/unsigned bergantung operasi dan flags. Add dan mul i32 biasa menghitung hasil modulo $2^{32}$. Jika bahasa sumber membutuhkan integer tak terbatas atau checked overflow, lowering semacam ini tanpa check belum cukup. Prototype dan contoh harus cocok semantik sumber.

**Epistemologi.** IR menyimpan informasi yang dibutuhkan tahap berikutnya. Makin rendah abstraksi bukan berarti makin benar. Setiap pass harus memiliki kontrak representasi yang sah.

## CTE05.02 — Basic block, leader dan terminator

Basic block adalah urutan instruksi dengan satu titik masuk di awal, tanpa transfer kontrol di tengah, yang diakhiri transfer atau aturan successor. Dalam CFG kanonik suatu block biasanya maksimal terhadap urutan linier yang memenuhi sifat ini. Pemecahan block lebih kecil masih bisa valid IR, walau bukan partisi maksimal.

Untuk TAC linear dengan label dan jump eksplisit/implisit, algoritme leader:
1. Instruksi pertama adalah leader.
2. Instruksi target jump adalah leader.
3. Instruksi setelah jump atau return juga leader jika ada, meskipun mungkin unreachable.
4. Setiap leader memulai block hingga sebelum leader berikutnya.

Contoh:

```text
1: t = cmp_lt x, 0
2: if t goto Lneg
3: a = 4
4: goto Ljoin
5: Lneg: a = 7
6: Ljoin: ret a
```

Leader 1 (awal), 3 (setelah conditional), 5 (target dan setelah goto), 6 (target). Block B1=[1,2], B2=[3,4], B3=[5], B4=[6]. Instruksi 5 jatuh lanjut ke block berikut menurut model TAC linear ini.

Terminator adalah instruksi yang menentukan bagaimana block selesai. Contoh branch, return dan switch. LLVM mensyaratkan setiap basic block berakhir dengan terminator eksplisit; tidak ada fall-through tekstual hanya karena label berikutnya ditulis setelah block. Maka contoh TAC B3 harus diberi jump eksplisit jika diterjemahkan ke LLVM.

LLVM entry block adalah block pertama yang dieksekusi pada masuk fungsi, dan tidak boleh memiliki predecessor; tidak boleh ada branch ke entry, juga tidak dapat mempunyai phi node. Loop menggunakan block header terpisah.

Aturan fundamental perlu divalidasi: label unik dalam domain, target successor ada, terminator terakhir, tidak ada instruksi setelah terminator dalam block. Untuk LLVM, tipe branch condition i1, return type cocok signature, definisi SSA mendominasi penggunaan, phi sesuai predecessor dan aturan tambahan lainnya. Memeriksa sekadar label/terminator belum menjadi verifier LLVM lengkap.

## CTE05.03 — Control-flow graph dan reachability

CFG (*control-flow graph*) adalah graf berarah dengan node basic block dan edge kemungkinan transfer kontrol. Untuk hasil contoh sebelumnya:
- B1 -> B3 jika t benar; B1 -> B2 jika salah.
- B2 -> B4.
- B3 -> B4.
- B4 return, tidak memiliki successor intraprocedural normal.

Predecessor adalah node dengan sisi masuk menuju block. Successor adalah target sisi keluar. Join point adalah block dengan beberapa aliran masuk; misalnya B4 memiliki dua predecessor.

Reachability dari entry berarti ada lintasan dalam CFG menuju block. Untuk representasi yang memuat seluruh kemungkinan edge yang sesuai semantik, block yang tidak reachable dari entry tidak dapat dieksekusi oleh jalur normal fungsi pada model tersebut. Namun reachable secara graf belum membuktikan lintasan feasible pada nilai runtime. Sebuah cabang yang selalu false masih memiliki edge di CFG sebelum analisis konstanta.

Traversal stack/queue mengunjungi block yang dapat dicapai. Konstruksi predecessor dari successor berguna bagi analisis dataflow. Dalam graf berhingga, jika setiap node diproses sekali dan setiap edge dicek sekali, biaya O(V+E) untuk adjacency list, dengan asumsi akses struktur data yang sesuai.

Selain edge normal, IR dapat memiliki exceptional edge, indirect branch, atau bentuk transfer lain. Jangan membuang block hanya karena algoritme tidak mengenali jenis terminator. Implementasi mini harus menolak jenis yang belum didukung atau membangun edge konservatif. LLVM invoke memiliki aliran normal dan unwind, berbeda dari call biasa yang bukan terminator.

Untuk call intraprocedural sederhana, graph satu fungsi tidak selalu memuat edge ke tubuh callee; kembali melanjutkan instruksi setelah call biasa bila call kembali. Analisis interprocedural memerlukan model call graph, exception, recursion dan side effects.

## CTE05.04 — Lowering expression, branch, loop dan short-circuit

Lowering berarti menurunkan abstraksi. Prosedur recursive lowering ekspresi membangun operasi operand dahulu sesuai urutan evaluasi bahasa sumber, kemudian operasi node induk. Bila ekspresi memiliki efek, urutan evaluasi tidak boleh diubah arbitrer.

Untuk bahasa mini, tetapkan evaluasi kiri-ke-kanan dan operator && serta || short-circuit. Untuk if, lower condition menjadi branch ke block then atau else. Kedua branch yang selesai normal menuju join; branch return tidak perlu diberi jump tambahan.

Konsep lower_cond(e,T,F) menghasilkan aliran kontrol yang ketika e benar menuju T, jika salah menuju F. Aturan:
- Atom boolean: evaluasi atom sekali, conditional branch ke T atau F.
- And(a,b): buat block R untuk b; lower b dengan target T,F; lower a dengan target R,F.
- Or(a,b): lower b ke T,F; lower a ke T,R.
- Not(a): lower a dengan target F,T.

Contoh source A && (B || C). A false langsung F; A true mengevaluasi B. B true langsung T; B false mengevaluasi C. Ini mempertahankan short-circuit dan urutan efek.

Jika mengganti semua dengan satu bitwise and setelah menghitung kedua operand, B atau C dapat dievaluasi lebih awal meski tidak seharusnya. Ini berbahaya bila operand menghasilkan efek, exception, akses di luar batas, atau nontermination. LLVM select memilih nilai yang sudah tersedia tanpa IR-level branch; ia tidak membatalkan instruksi pembuat operand yang sudah dieksekusi. Gunakan select hanya jika semantic preservation telah dibuktikan untuk operasi terkait.

Lowering while:
- entry/preheader menuju header.
- header mengevaluasi kondisi. Jika true ke body, jika false ke exit.
- body yang selesai normal melompat kembali ke header.
- break menuju exit, continue menuju header dalam while ini.
- return mengakhiri fungsi langsung.

Kondisi dijalankan sebelum tiap iterasi; loop dapat tidak menjalankan body sekalipun. Untuk do-while, body didahulukan, sehingga minimal satu eksekusi normal jika masuk loop. Jangan menyalin skeleton while begitu saja.

Contoh LLVM function original yang menerima bool dan menghasilkan nilai branch:

```llvm
define i32 @choose(i1 %flag) {
entry:
  br i1 %flag, label %yes, label %no
yes:
  ret i32 9
no:
  ret i32 4
}
```

Tidak diperlukan phi karena kedua block langsung return. Jika hasil digunakan di join, phi dapat memilih berdasarkan predecessor yang sebenarnya; lihat bab SSA. Jika lowering branch bersarang membuat block tambahan, predecessor phi harus memakai block akhir yang benar-benar menuju join, bukan sekadar nama awal then.

## CTE05.05 — Calling convention boundary dan explicit effects

Calling convention ialah kesepakatan bagaimana caller dan callee bertukar argumen, hasil, kontrol serta state yang perlu dipertahankan. ABI (*application binary interface*) dapat menetapkan register argumen, stack alignment, register caller-saved/callee-saved, layout tipe dan mekanisme return.

Di IR, function signature menyatakan tipe argumen dan return. Backend memetakan ke mesin target sesuai calling convention dan atribut relevan. Jangan menetapkan register fisik berdasarkan dugaan saat masih di frontend. Target berbeda dapat mempunyai aturan berbeda.

Contoh LLVM original:

```llvm
define i32 @twice(i32 %x) {
entry:
  %y = add i32 %x, %x
  ret i32 %y
}
define i32 @caller() {
entry:
  %r = call i32 @twice(i32 5)
  ret i32 %r
}
```

Default calling convention ccc mengikuti target C convention pada LLVM. Jangan mencampur caller dan callee conventions yang tidak cocok: LangRef pada revisi yang dirujuk menyatakan mismatch dynamic caller/callee undefined behavior. Signature sama belum menjamin semua atribut, calling convention, ABI eksternal cocok.

Activation record adalah state penyimpanan satu call runtime, dapat berisi parameter yang disimpan, lokal, return metadata dan saved registers. Tidak berarti stack frame fisik selalu persis berisi semua variabel lokal; optimisasi dapat menjaga nilai di register, eliminate frame, inline fungsi atau menggunakan struktur lain sesuai ABI.

Explicit effects berarti IR memperlihatkan operasi memori, call, branch dan efek lain agar compiler dapat menganalisisnya. Jangan berasumsi call murni hanya karena mengembalikan nilai. Ia mungkin menulis global, membaca memori, melakukan I/O, trap, atau tidak kembali. Atribut seperti memory effects dan kondisi no-return memberikan semantik khusus apabila terbukti; atribut yang tidak benar bisa membuat optimisasi menghapus atau mengatur ulang operasi yang semestinya dipertahankan.

Contoh f()+g() pada bahasa evaluasi kiri-ke-kanan: lower call f dahulu, lalu g, lalu add hasil. Mengganti urutan call tanpa bukti purity/independence dapat mengubah efek. Jika semantics sumber membolehkan beberapa urutan, lowering boleh memilih yang sah sesuai kontrak, tetapi tidak membuat perilaku sembarang.

### Contoh uji Python mandiri

Compiler mini berikut menerjemahkan tree boolean berisi atom, and, or, not menjadi CFG dengan terminator branch atom atau return. Interpreter mencatat urutan evaluasi atom. Test membandingkan hasil dan trace dengan evaluator sumber untuk semua delapan assignment tiga atom.

<!-- python-test: cte05-short-circuit-cfg -->
```python
from itertools import product

def source(expr, values, trace):
    kind = expr[0]
    if kind == "atom":
        name = expr[1]
        trace.append(name)
        return values[name]
    if kind == "and":
        return source(expr[1], values, trace) and source(expr[2], values, trace)
    if kind == "or":
        return source(expr[1], values, trace) or source(expr[2], values, trace)
    if kind == "not":
        return not source(expr[1], values, trace)
    raise ValueError(kind)

def lower(expr):
    blocks = {"T": ("ret", True), "F": ("ret", False)}
    counter = 0
    def emit(node, yes, no):
        nonlocal counter
        kind = node[0]
        if kind == "atom":
            label = f"B{counter}"
            counter += 1
            blocks[label] = ("br", node[1], yes, no)
            return label
        if kind == "and":
            rhs = emit(node[2], yes, no)
            return emit(node[1], rhs, no)
        if kind == "or":
            rhs = emit(node[2], yes, no)
            return emit(node[1], yes, rhs)
        if kind == "not":
            return emit(node[1], no, yes)
        raise ValueError(kind)
    entry = emit(expr, "T", "F")
    return entry, blocks

def run(entry, blocks, values):
    trace = []
    block = entry
    while True:
        inst = blocks[block]
        if inst[0] == "ret":
            return inst[1], trace
        _, name, yes, no = inst
        trace.append(name)
        block = yes if values[name] else no

tree = ("and", ("atom", "a"),
        ("or", ("atom", "b"), ("not", ("atom", "c"))))
entry, blocks = lower(tree)
for bits in product((False, True), repeat=3):
    values = dict(zip(("a", "b", "c"), bits))
    trace = []
    answer = source(tree, values, trace)
    assert run(entry, blocks, values) == (answer, trace)
assert run(entry, blocks, {"a": False, "b": True, "c": True}) == (False, ["a"])
```

Meskipun compiler membangun RHS lebih dahulu untuk mendapatkan label, ini adalah urutan konstruksi IR pada compile time. Urutan runtime ditentukan oleh edge dari entry. Test trace menangkap bug yang tidak terdeteksi bila hanya membandingkan nilai Boolean akhir. Model sengaja tidak mempunyai exception, loop atau call ABI; ia menguji semantics short-circuit pada subset yang jelas.

## Latihan bertahap

1. Apa kepanjangan IR?
2. Apa perbedaan HIR dan LIR secara umum?
3. Apakah nama tingkat IR sama pada semua compiler?
4. Apa bentuk tree IR dari (a+b)*c?
5. Beri TAC untuk (a+b)*c.
6. Apakah satu TAC selalu satu instruksi mesin?
7. Apa beda stack IR dengan TAC?
8. Apa arti SSA satu definisi statis?
9. Apakah instruksi SSA dalam loop boleh dieksekusi berkali-kali?
10. Apakah i32 LLVM selalu signed int C?
11. Apa arti prefix @ dan %?
12. Apakah add i32 biasa menangkap overflow aritmetika sebagai error?
13. Apa basic block?
14. Apa leader pertama dalam daftar instruksi?
15. Mengapa target jump menjadi leader?
16. Mengapa instruksi setelah jump dapat menjadi leader walau unreachable?
17. Apa terminator?
18. Apakah LLVM block boleh berakhir tanpa terminator eksplisit?
19. Bolehkah branch menuju entry block LLVM?
20. Apa arti predecessor?
21. Apa arti successor?
22. Apa join point?
23. Apakah reachable secara graf berarti pasti dieksekusi?
24. Jika CFG benar dan node unreachable dari entry, apakah normal execution mencapainya?
25. Apa biaya graph traversal adjacency list pada V node dan E edge?
26. Mengapa invoke berbeda dari call biasa dalam CFG LLVM?
27. Apa arti lowering?
28. Lowering left-to-right harus mempertahankan apa?
29. Pada A&&B, kapan B dievaluasi?
30. Pada A||B, kapan B dievaluasi?
31. Lower_cond Not(a,T,F) menukar apa?
32. Apakah select LLVM mencegah instruksi pembuat operand yang sudah dieksekusi?
33. Pada while umum, apakah body pasti eksekusi minimal sekali?
34. Apa beda do-while?
35. Continue pada while mini menuju mana?
36. Apa calling convention?
37. Apa ABI?
38. Apakah signature yang sama menjamin calling convention sama?
39. Apakah semua call murni tanpa efek?
40. Mengapa test short-circuit memeriksa trace selain nilai akhir?

## Pembahasan latihan

**1.** Intermediate representation.

**2.** HIR mempertahankan konsep tinggi bahasa; LIR mendekati operasi target.

**3.** Tidak.

**4.** Mul(Add(Temp(a),Temp(b)),Temp(c)).

**5.** t0=add a,b; t1=mul t0,c.

**6.** Tidak; target dan instruction selection menentukan instruksi aktual.

**7.** Stack IR memakai stack operand implisit; TAC menamai nilai antara dan operand.

**8.** Setiap nilai SSA bernama hasil instruksi memiliki satu definisi statis.

**9.** Ya, instances runtime dari instruksi yang sama.

**10.** Tidak, i32 bit-vector; interpretasi signedness bergantung operasi dan konteks.

**11.** @ global/function, % local identifier.

**12.** Tidak, hasil modulo lebar bit (flags dapat menambah semantik berbeda).

**13.** Urutan instruksi linear dengan entry di awal dan transfer kontrol hanya di akhir.

**14.** Instruksi pertama.

**15.** Transfer kontrol dapat masuk di sana, sehingga harus menjadi awal block.

**16.** Memisahkan instruksi pascatransfer dari block yang sudah terminated, terlepas dari apakah reachable.

**17.** Instruksi akhir block yang menentukan transfer/penyelesaian kontrol.

**18.** Tidak.

**19.** Tidak; entry tidak punya predecessor.

**20.** Node yang memiliki edge menuju node itu.

**21.** Target edge keluar.

**22.** Titik beberapa aliran masuk bertemu.

**23.** Tidak, edge bisa tidak feasible pada nilai tertentu.

**24.** Tidak dalam model CFG yang lengkap.

**25.** O(V+E) pada asumsi struktur data yang disebut.

**26.** Invoke terminator dengan normal dan unwind destinations; call biasa lanjut setelah instruksi jika kembali.

**27.** Menurunkan representasi ke abstraksi lebih rendah dengan semantik dijaga.

**28.** Urutan evaluasi dan efek yang diwajibkan bahasa sumber.

**29.** Hanya jika A benar.

**30.** Hanya jika A salah.

**31.** Target true dan false.

**32.** Tidak, select memilih nilai yang tersedia.

**33.** Tidak, kondisi awal false dapat langsung exit.

**34.** Body didahulukan sebelum pemeriksaan kondisi lanjut.

**35.** Header pengecekan kondisi.

**36.** Kesepakatan pertukaran argumen, hasil, kontrol dan penyimpanan antar caller/callee.

**37.** Application binary interface, kontrak antar komponen biner termasuk layout dan convention.

**38.** Tidak.

**39.** Tidak; call mungkin membaca/menulis memori, I/O, trap atau nontermination.

**40.** Nilai akhir bisa sama meski ranah efek berbeda, misalnya B dievaluasi ketika harus dilewati.

## Evaluasi mandiri

Empat poin per soal, target 32 dari 40.

1. Buat tree IR dan TAC untuk (x-2)*(y+3). Jelaskan mengapa temporary harus fresh.
2. Daftar linear: 1 t=cmp; 2 if t goto L5; 3 x=8; 4 goto L6; 5 L5:x=9; 6 L6:ret x;. Tentukan leader dan block.
3. Dari soal 2, tentukan successor/predecessor dan join.
4. Jelaskan mengapa penambahan instruksi tidak reachable setelah ret masih memerlukan block/terminator sah di LLVM jika tetap ada di fungsi.
5. Lower A||(B&&C) menjadi keputusan edge. Tunjukkan urutan evaluasi untuk A true dan untuk A false,B false.
6. Jelaskan mengapa lowering A&&call() ke eval A, eval call, bitwise and tidak sah jika call berefek.
7. Buat skeleton CFG while dengan break dan continue untuk mini. Tunjukkan jalur nol iterasi.
8. Jelaskan kapan dua branches tidak memerlukan phi di join, menggunakan choose contoh.
9. Jelaskan perbedaan signature IR, calling convention dan register fisik; mengapa mismatch tidak dapat diselesaikan dengan cast?
10. Jelaskan correctness test Python dan batas test tersebut sebagai bukti lowering compiler lengkap.

## Pembahasan evaluasi

**1.** Tree Mul(Sub(Temp(x),Const(2)),Add(Temp(y),Const(3))). TAC t0=sub x,2; t1=add y,3; t2=mul t0,t1. Temporary fresh mencegah collision dengan definisi lain atau penimpaan nilai yang masih diperlukan.

**2.** Leader 1,3,5,6. B1=[1,2], B2=[3,4], B3=[5], B4=[6]. Instruksi 5 memiliki fall-through pada model TAC linear; LLVM akan membutuhkan branch eksplisit.

**3.** Successor B1={B3,B2}, B2={B4}, B3={B4}, B4 kosong. Predecessor B1 kosong, B2={B1}, B3={B1}, B4={B2,B3}. B4 join dari dua cabang.

**4.** Reachability bukan pengganti well-formedness. Jika block tak terjangkau tetap berada dalam function IR, ia harus memenuhi aturan struktur, terminator, tipe dan definisi yang berlaku. Hapus lewat transformasi yang menjaga references atau representasikan sah; jangan tinggalkan instruksi setelah terminator.

**5.** Lower A dengan true target T, false target block B. Lower B dengan true target C, false target F. Lower C dengan target T,F. Jika A true, trace hanya A. Jika A false dan B false, trace A,B dan hasil false; C dilewati.

**6.** Short-circuit sumber tidak mengevaluasi call ketika A false. Eager lowering selalu menjalankannya, berpotensi I/O, mutasi, trap atau nontermination. Nilai Boolean akhir saja tidak menjaga observable behavior.

**7.** Entry menuju header; header true ke body dan false ke exit. Body normal dan continue ke header. Break ke exit. Return (jika ada) mengakhiri fungsi. Jika kondisi pertama false, jalur entry->header->exit, tidak ada body.

**8.** Pada choose, yes dan no masing-masing ret, tidak ada join normal yang memerlukan hasil gabungan. Phi dibutuhkan untuk nilai SSA dari predecessor yang berbeda ketika mereka mengalir ke block gabungan yang menggunakan nilai pilihan. Phi bukan aturan wajib pada setiap if.

**9.** Signature memberi tipe parameter/hasil. Calling convention memberi aturan bagaimana call/runtime bertukar state; backend mengalokasikan register/stack sesuai target ABI. Cast hanya mengubah tipe ekspresi, tidak memperbaiki convention/definisi fungsi aktual. Mismatch dynamic caller-callee dapat merupakan UB.

**10.** Untuk semua assignment Boolean tiga atom, evaluator source dan interpreter CFG mengembalikan nilai serta trace atom yang sama pada tree uji. Trace memastikan efek atom terlihat dalam urutan benar. Namun model tidak menguji semua tree, arithmetic, loop, exception, lowering LLVM, call ABI atau semantics runtime lain. Bukti subset perlu induksi aturan lower_cond dan tambahan regression tests.

## Kredit dan batas cakupan sumber

K39: MIT 6.035 Spring 2010, [Lecture 5 Intermediate formats](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/9cf8420476f3f673410b3b11e2bf029b_MIT6_035S10_lec05.pdf), PDF pp.2–3 dan 64–92; [Lecture 6](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/275980aad79ddb35c3872f07019d3278_MIT6_035S10_lec06.pdf) slide 5–9; [Lecture 7](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/7abb873e5a7174b94cb6370864d0b698_MIT6_035S10_lec07.pdf) PDF pp.21–29,48–60 (calls/layout dan lowering discipline); [Lecture 8](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/d721fd455e62d93610141e7c3f22186a_MIT6_035S10_lec08.pdf), slide 34–39,58–67 (CFG dan short-circuit).

K40: LLVM 21.1.8, commit 2078da43e25a4623cab2d0d60decddf709aaea28, [LangRef.rst #L315-L375](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst#L315-L375) calling conventions, [#L865-L938](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst#L865-L938) functions/basic blocks, [#L9252-L9370](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst#L9252-L9370) terminators, [#L12942-L12999](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst#L12942-L12999) select, tutorial [LangImpl03.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/tutorial/MyFirstLanguageFrontend/LangImpl03.rst) dan [LangImpl05.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/tutorial/MyFirstLanguageFrontend/LangImpl05.rst) bagian expression codegen dan if/then/else. Revisi pinned dipakai, bukan dokumen rolling latest.

K41: Cornell CS4120 Spring 2022, [Intermediate Representations](https://www.cs.cornell.edu/courses/cs4120/2022sp/notes/ir/), IR desiderata, tree IR dan syntax-directed translation. Contoh IR, tree boolean, interpreter dan latihan orisinal; tidak menyalin implementasi source. Contoh LLVM tekstual ilustratif belum dinyatakan hasil runtime. Test Python akan diperiksa melalui CI.
