# Bab 6.1 A — Membangun SSA dari graf kendali

Pada bab sebelumnya, kita mempelajari control-flow graph (CFG) dan dataflow. Sekarang kita memilih bentuk representasi yang membuat hubungan antara definisi dan penggunaannya lebih eksplisit.

## CTE06.01 — SSA, definition-use chain dan single assignment

Static Single Assignment (SSA) berarti setiap nama nilai mempunyai tepat satu definisi statis dalam IR. *Static* berasal dari Yunani *statikos*, berkaitan dengan keadaan tetap; *assign* melalui Latin *assignare* berarti menetapkan.

Program asal mungkin menulis variabel yang sama beberapa kali.

```text
x = 4
x = x + 3
y = x * 2
```

Bila tidak ada cabang, konversi SSA sederhana:

```text
x0 = 4
x1 = x0 + 3
y0 = x1 * 2
```

Ada dua definisi source x tetapi setiap nama SSA x0 dan x1 memiliki satu definisi.

*Definition-use chain* (DU-chain) menghubungkan sebuah definisi ke semua penggunaan nilai yang didefinisikannya. *Use-definition chain* berangkat dari penggunaan untuk mencari definisi yang dapat mencapai penggunaan itu.

Pada SSA, penggunaan nilai lokal yang didefinisikan mempunyai satu definisi statis. Definisi tersebut harus mendominasi penggunaan sesuai semantik IR, dengan aturan khusus untuk phi.

Dalam contoh di atas:
- x0 dipakai pada definisi x1.
- x1 dipakai pada definisi y0.
- y0 mungkin dipakai oleh return pada bagian berikutnya.

Jika x0 konstanta 4, propagasi mengganti x0 dengan 4. Compiler kemudian dapat menghitung 4+3. SSA mempermudah penelusuran perubahan ini; bukan berarti setiap transformasi legal hanya karena nama SSA unik.

Definisi SSA boleh dieksekusi berkali-kali dinamis pada loop. Satu definisi statis bukan larangan menghitung nilai baru pada iterasi berikutnya. SSA juga tidak berarti seluruh memori immutable. Pointer SSA dapat menunjuk lokasi yang ditulis store berkali-kali.

Epistemologi: bentuk IR merupakan model komputasi. Invariant nama unik dapat diperiksa secara struktural, tetapi kesetaraan dengan program asal memerlukan argumen semantik atau pengujian yang sesuai.

## CTE06.02 — Phi node dan edge semantics

Huruf Yunani phi ($\phi$) dipakai sebagai nama operasi penggabungan nilai pada pertemuan jalur. Phi bukan penjumlahan nilai dari semua predecessor. Ia memilih nilai dari edge yang benar-benar dilalui.

Misalkan CFG:

```text
E: if c then A else B
A: x = 7; goto J
B: x = 12; goto J
J: return x - 2
```

SSA:

```text
A: x1 = 7
B: x2 = 12
J: x3 = phi([x1,A], [x2,B])
   return x3 - 2
```

Jika E→A→J, x3=7 dan return 5. Jika E→B→J, x3=12 dan return 10.

Nilai incoming phi merupakan penggunaan pada edge predecessor→block, bukan penggunaan biasa setelah semua predecessor dijalankan. x1 tidak perlu mendominasi J secara keseluruhan. Definisinya harus tersedia pada edge A→J. x2 harus tersedia pada B→J.

Dalam LLVM, phi berada di awal block sebelum instruksi non-phi (debug record bukan instruksi). Incoming list harus cocok dengan predecessor CFG. Untuk kasus dengan beberapa edge dari predecessor yang sama, verifier LLVM memiliki aturan tambahan; kita memakai graf sederhana tanpa edge paralel untuk algoritme edukasional.

Loop membutuhkan phi karena definisi dari iterasi sebelumnya kembali melalui back edge:

```text
E: i0 = 0; goto H
H: i1 = phi([i0,E],[i2,L])
   if i1 < 3 then L else X
L: i2 = i1 + 1; goto H
X: return i1
```

Trace nilai phi berturut-turut 0,1,2,3, sehingga hasil 3. Pada iterasi pertama, operand i2 belum tersedia tetapi tidak dipilih. Itu sebabnya phi bukan fungsi eager yang membaca seluruh incoming operand sebagai nilai runtime sekaligus.

## CTE06.03 — Dominance frontier dan penempatan phi

*Dominate* berasal dari Latin *dominari*, menguasai. Dalam graf dengan entry E dan seluruh block terjangkau, X mendominasi Y bila setiap path dari E menuju Y melewati X. Dominasi bersifat refleksif: X mendominasi dirinya sendiri.

Strict dominance berarti X mendominasi Y dan X tidak sama dengan Y.

```math
D(E)=\{E\},\qquad
D(Y)=\{Y\}\cup\bigcap_{P\in\operatorname{Pred}(Y)}D(P).
```

Inisialisasi D(Y) untuk Y selain E sebagai semua block, kemudian iterasi sampai tidak berubah. Untuk graf terbatas yang terjangkau, setiap update menghapus kandidat yang tidak memenuhi kondisi sampai mencapai fixed point.

Immediate dominator idom(Y) adalah strict dominator terdekat Y. Edge idom membentuk dominator tree yang berakar E.

Dominance frontier (DF) adalah batas pengaruh dominasi. Definisi Cytron et al. menggunakan strict dominance pada kondisi kedua:

```math
DF(X)=\{Y\mid \exists P\in\operatorname{Pred}(Y):
X\in D(P)\land\neg(X\ne Y\land X\in D(Y))\}.
```

Jadi X boleh berada di DF(X). Ini penting untuk loop header yang mendominasi predecessor back edge. Menggunakan nondominance biasa sebagai kondisi kedua akan salah menghilangkan kasus tersebut. Cornell 2026 catatan reachdef menyederhanakan kata dominates dalam definisi frontier; naskah ini memakai kondisi strict dari paper asli.

### Contoh graf lebih besar

```text
E -> A, B
A -> J
B -> J
J -> H
H -> L, X
L -> H
X -> (return)
```

| Block | Dominator set | idom | DF |
| --- | --- | --- | --- |
| E | E | - | kosong |
| A | E,A | E | J |
| B | E,B | E | J |
| J | E,J | E | kosong |
| H | E,J,H | J | H |
| L | E,J,H,L | H | H |
| X | E,J,H,X | H | kosong |

Mengapa H berada pada DF(H)? Pred(H) mencakup L, H mendominasi L, tetapi H tidak secara strict mendominasi dirinya sendiri.

Mengapa J tidak berada pada DF(E)? E mendominasi A/B, tetapi juga secara strict mendominasi J. Tidak ada batas yang dilewati pada kondisi ini.

Untuk suatu variabel x, mulai dengan himpunan block yang mendefinisikan x. Tinjau DF setiap block. Tempatkan phi baru pada frontier yang belum mempunyai phi x. Karena phi juga sebuah definisi, tinjau DF block baru. Ulang sampai tidak ada block baru.

Itulah iterated dominance frontier (IDF). Terminasi terjamin: kita hanya menambahkan paling banyak satu phi untuk setiap variabel pada setiap block.

Pada graf contoh, definisi x di A,B,L → phi di J dan H. Karena DF(J) kosong dan DF(H)={H}, iterasi berhenti. Pruning berdasarkan live-in akan dibahas pada bagian berikutnya. IDF tanpa pruning dapat menempatkan phi yang tidak dipakai.

### Model Python yang dapat diuji

Program berikut menghitung dominator dan frontier pada graf kecil, lalu menempatkan phi. Ia mensyaratkan seluruh block terjangkau dan tidak memakai edge paralel. Bukan algoritme optimal produksi.

<!-- python-test: cte06-dominance-frontier -->
```python
def dominates_sets(succ, entry):
    nodes = set(succ)
    seen, work = {entry}, [entry]
    while work:
        for y in succ[work.pop()]:
            if y not in seen:
                seen.add(y)
                work.append(y)
    assert seen == nodes
    pred = {y: {x for x in nodes if y in succ[x]}
            for y in nodes}
    dom = {x: ({entry} if x == entry else set(nodes))
           for x in nodes}
    while True:
        updated = {entry: {entry}}
        for y in nodes - {entry}:
            updated[y] = {y} | set.intersection(
                *(dom[p] for p in pred[y]))
        if updated == dom:
            break
        dom = updated
    return dom, pred

def frontiers(dom, pred):
    return {x: {y for y in dom if
                any(x in dom[p] for p in pred[y])
                and not (x != y and x in dom[y])}
            for x in dom}

def phi_blocks(defs, df):
    work, phi = list(defs), set()
    while work:
        for y in df[work.pop()]:
            if y not in phi:
                phi.add(y)
                work.append(y)
    return phi

g = {"E": ["A", "B"], "A": ["J"], "B": ["J"],
     "J": ["H"], "H": ["L", "X"], "L": ["H"], "X": []}
d, p = dominates_sets(g, "E")
f = frontiers(d, p)
assert d["H"] == {"E", "J", "H"}
assert d["L"] == {"E", "J", "H", "L"}
assert f == {"E": set(), "A": {"J"}, "B": {"J"},
             "J": set(), "H": {"H"}, "L": {"H"}, "X": set()}
assert phi_blocks({"A", "B", "L"}, f) == {"J", "H"}
```

## CTE06.04 — Rename dengan dominator tree

Setelah menempatkan phi, kita belum mempunyai SSA bila semua definisi masih bernama x. Rename berarti memberi identitas baru kepada definisi dan mengarahkan penggunaan ke definisi yang benar.

Gunakan counter untuk setiap variabel, serta stack versi yang sedang berlaku pada traversal dominator tree.

1. Masuk block. Beri nama baru untuk setiap hasil phi lalu push.
2. Untuk instruksi biasa, ganti operand source dengan top stack variabel yang sesuai. Baru setelah membaca operand, beri nama baru untuk tujuan dan push.
3. Untuk setiap successor, isi incoming operand phi yang berasal dari block sekarang memakai versi top stack saat keluar block.
4. Kunjungi anak dominator tree secara rekursif.
5. Pop semua versi yang diciptakan di block tadi saat kembali, agar sibling tidak melihat versi dari path yang bukan miliknya.

Gunakan versi awal untuk argumen/definisi entry. Jika source membaca variabel belum diinisialisasi, frontend harus mengikuti aturan semantik bahasa asal. Jangan diam-diam menyisipkan konstanta nol untuk semua variabel tanpa alasan.

### Trace rename diamond

Pada E, x0=2. E bercabang A/B. Pada A, x=x+5 → x1=x0+5. Pada B, x=x*3 → x2=x0*3. Pada J, return x.

Traversal A mengisi incoming phi J dari A dengan x1 lalu pop x1. Ketika traversal B, stack x kembali memiliki x0; x2 menggunakan x0, bukan x1.

Pada J, phi mendefinisikan x3. Return memakai x3.

```text
E: x0 = 2; branch c A B
A: x1 = x0 + 5; goto J
B: x2 = x0 * 3; goto J
J: x3 = phi([x1,A],[x2,B])
   return x3
```

Hasil pada c true 7, false 6.

Kenapa mengunjungi dominator tree, bukan sembarang DFS CFG? Ancestor dominator menguasai seluruh jalur menuju block anak. Stack versi dari ancestor sesuai definisi yang tersedia. Phi mengatasi pertemuan jalur; incoming diisi oleh predecessor agar edge use tepat.

Invariant rename: pada pemrosesan penggunaan biasa, top stack ialah definisi terbaru yang tersedia pada jalur dominator/current block. Setelah keluar, pop mengembalikan lingkungan ancestor. Incoming phi merekam top stack pada predecessor, bukan top stack ketika memproses merge.

Proof sketch ini bergantung pada penempatan phi yang cukup, model reachable CFG dan semantik operand yang tepat. SSA biasa menjaga definisi sebelum penggunaan dalam block; pada loop phi, pemakaian incoming boleh merujuk definisi tekstual kemudian karena edge semantik berbeda.


## Latihan bertingkat

**L1.** Apa kepanjangan SSA?

**L2.** Apa yang dihitung oleh single assignment: static atau dynamic assignment?

**L3.** Apakah dua store ke pointer SSA dilarang?

**L4.** Ubah x=2; x=x+5 ke SSA.

**L5.** Pada x0=2; x1=x0+5, siapa definisi yang dipakai x1?

**L6.** Apa DU-chain?

**L7.** Apa UD-chain?

**L8.** Apakah SSA sendiri membuktikan optimisasi semantik sah?

**L9.** Mengapa phi dibutuhkan pada merge?

**L10.** A→J memberi x1=8, B→J memberi x2=11; phi di J dari B?

**L11.** Apakah phi menjumlahkan semua incoming?

**L12.** Di mana use incoming phi secara semantik?

**L13.** Apakah x1 dari A harus mendominasi J jika phi incoming A?

**L14.** Phi loop init 1, step +2, lima header visits. Nilai?

**L15.** Phi i1 dari E0 dan L i2, i2 belum dieksekusi saat awal; boleh?

**L16.** Apa dominasi X terhadap Y?

**L17.** Apakah setiap block mendominasi diri?

**L18.** Apa strict dominance?

**L19.** Apa idom?

**L20.** Entry D(E)?

**L21.** Dalam diamond E→A/B→J, apakah A mendominasi J?

**L22.** Dalam diamond, D(J)?

**L23.** Dalam diamond, idom(J)?

**L24.** Dalam diamond, DF(A)?

**L25.** Dalam diamond, DF(E)?

**L26.** Dalam graf contoh bab, D(L)?

**L27.** Dalam graf contoh, idom(X)?

**L28.** Dalam graf contoh, DF(H)?

**L29.** Dalam graf contoh, DF(L)?

**L30.** Mengapa strict pada definisi frontier penting?

**L31.** IDF defs A,B,L pada graf contoh?

**L32.** Apakah phi yang baru dibuat ikut menjadi def?

**L33.** Mengapa algoritme penempatan phi terminasi?

**L34.** Apa kelemahan penempatan tanpa liveness?

**L35.** Pada rename x=x+2, operand dibaca sebelum atau setelah push versi hasil?

**L36.** Apa guna counter per variabel?

**L37.** Apa guna stack versi?

**L38.** Kapan operand incoming successor phi diisi?

**L39.** Apa akibat tidak pop saat keluar sibling A?

**L40.** Apakah source variabel uninitialized boleh selalu diisi nol saat SSA construction?

## Evaluasi mandiri

4 poin per soal (2 metode, 2 hasil), target 32/40. Trace phi berdasarkan incoming edge, bukan urutan teks.

**E1.** Ubah a=1; b=a+5; a=b*2; return a ke SSA.

**E2.** Loop init 2, phi x; body x'=x+3, terus selama x<11. Trace hasil.

**E3.** CFG E→H;H→L,X;L→H. Hitung D(H),D(L),DF(H),DF(L).

**E4.** Tunjukkan kenapa memakai bukan-dominasi biasa menghilangkan DF(H) pada soal itu.

**E5.** CFG E→A,B; A→C; B→C; C→D,F; D→G; F→G. Defs A,B,D. IDF?

**E6.** Rename diamond E x0=3; A x=x−1; B x=x+4; J return x.

**E7.** Bila phi x3 dari A dan B, setelah menghapus edge B→J, apa perbaikan IR?

**E8.** Apakah definisi x1 dalam block A dapat dipakai langsung oleh instruksi biasa J dari diamond?

**E9.** Buktikan stack sibling tidak mengotori rename dengan satu invariant.

**E10.** Apa batas model Python?

## Kunci dan pembahasan

**L1.** Static Single Assignment.

**L2.** Definisi statis per nama; dapat dieksekusi berulang pada loop.

**L3.** Tidak, SSA nama pointer berbeda dari mutasi memori.

**L4.** x0=2; x1=x0+5.

**L5.** x0.

**L6.** Definisi menuju penggunaan yang terkait.

**L7.** Penggunaan menuju definisi yang menyediakan nilai.

**L8.** Tidak.

**L9.** Dua incoming path dapat menyediakan definisi berbeda.

**L10.** 11.

**L11.** Tidak.

**L12.** Pada edge predecessor menuju block phi.

**L13.** Tidak, harus tersedia pada edge A→J.

**L14.** 1,3,5,7,9.

**L15.** Ya, edge E memilih 0.

**L16.** Semua path entry→Y melewati X.

**L17.** Ya.

**L18.** Dominasi dengan node berbeda.

**L19.** Strict dominator terdekat suatu block.

**L20.** {E}.

**L21.** Tidak.

**L22.** {E,J}.

**L23.** E.

**L24.** {J}.

**L25.** Kosong.

**L26.** {E,J,H,L}.

**L27.** H.

**L28.** {H} karena back edge L→H.

**L29.** {H}.

**L30.** Memungkinkan self-frontier untuk loop header.

**L31.** J,H.

**L32.** Ya, tinjau frontier-nya.

**L33.** Setiap block menerima paling banyak satu phi per variabel.

**L34.** Phi yang tidak dipakai dapat muncul.

**L35.** Sebelum.

**L36.** Membuat nama definisi unik.

**L37.** Menjaga definisi yang berlaku pada traversal.

**L38.** Ketika memproses predecessor pada versi akhir block.

**L39.** B bisa menggunakan versi A yang tidak tersedia.

**L40.** Tidak, ikuti semantik bahasa sumber.

**E1.** a0=1; b0=a0+5; a1=b0*2; return a1=12.

**E2.** Header 2,5,8,11; return 11.

**E3.** D(H)={E,H}; D(L)={E,H,L}; DF(H)={H}; DF(L)={H}.

**E4.** H mendominasi dirinya, maka syarat nondominance false; strict tidak berlaku untuk node sama, sehingga H harus masuk DF(H).

**E5.** DF(A)=DF(B)={C}, DF(D)={G}; DF(C) kosong, DF(G) kosong; phi C,G.

**E6.** A x1=x0−1=2; B x2=x0+4=7; J x3=phi(x1,A;x2,B), return x3.

**E7.** Hapus incoming B dan pastikan predecessor sesuai; phi satu incoming dapat disederhanakan jika valid.

**E8.** Tidak karena A tidak mendominasi J; gunakan phi dengan incoming sesuai.

**E9.** Push definisi hanya saat memasuki/memproses block, pop seluruh definisi block saat kembali; stack ancestor kembali identik sebelum sibling.

**E10.** Graf reachable sederhana, menghitung dom/DF secara naif, bukan penempatan pruned atau compiler production; checks tidak membuktikan seluruh CFG.

## Kredit sumber

- K42 Cytron, Ferrante, Rosen, Wegman dan Zadeck (1991), [Efficiently Computing Static Single Assignment Form and the Control Dependence Graph](https://www.cs.utexas.edu/~pingali/CS380C/2010/papers/ssaCytron.pdf), actual pp452–455 pengantar, §4.2 pp465–466 frontier strict, §§5.1–5.2 pp470–473 worklist/rename; tidak diklaim audit seluruh paper di sini.
- K41 [Cornell CS4120 Spring 2026 Reaching definitions and SSA](https://courses.cs.cornell.edu/courses/cs4120/2026sp/notes/reachdef/index.html), actual bagian DU/UD, SSA, Dominators, converting; gunakan strict dominance dari paper untuk self-frontier.
- K39 [MIT6.035 Spring2010 Lec10](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/be85c47286095ba746869450318469a7_MIT6_035S10_lec10.pdf), actual slides 15–20 reaching definitions/GEN/KILL/fixed point sebagai eksplisit konteks dataflow, bukan sumber phi LLVM.
- K40 LLVM 21.1.8 pinned commit [LangRef Well-Formedness, phi instruction](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst); program graf edukasional ditulis sendiri, bukan kode internal LLVM.
