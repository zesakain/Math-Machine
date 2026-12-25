# Bab 8.1 A — Kerangka dataflow, lattice dan analisis fakta

## CTE08.01 — Dataflow facts, transfer function dan meet/join

Compiler perlu menjawab pertanyaan tanpa menjalankan seluruh program untuk semua input. Contohnya: definisi mana yang mungkin menghasilkan nilai pada suatu penggunaan? Apakah hasil perhitungan akan digunakan lagi? Apakah ekspresi sudah dihitung pada setiap jalur menuju titik ini?

**Dataflow analysis** adalah analisis aliran informasi abstrak melalui control-flow graph (CFG). Ia tidak mengalirkan nilai runtime yang sebenarnya. Ia mengalirkan **fact** (fakta abstrak) yang menyatakan pengetahuan yang cukup untuk pembuktian transformasi.

Misalkan CFG sederhana:

```text
E: x = 1
   /    \
A: x=2   B: y=x+3
   \    /
J: z=x+3
R: return z
```

Sisi E→A,E→B,A→J,B→J,J→R. Kondisi cabang tidak ditunjukkan; anggap kedua sisi mungkin. Jika jalur A dipilih, nilai x di J adalah 2. Jika B dipilih, nilai x adalah 1. Informasi di J harus mempertimbangkan keduanya.

Untuk setiap node n, definisikan IN[n] sebagai fakta tepat sebelum node dan OUT[n] sesudahnya. **Transfer function** (fungsi transfer) memetakan fakta saat memasuki node ke fakta setelah efek node, atau arah terbalik tergantung analisis.

Forward:

```math
IN[n]=\mathop{\bigvee}_{p\in pred(n)} OUT[p],\qquad
OUT[n]=F_n(IN[n]).
```

Backward:

```math
OUT[n]=\mathop{\bigvee}_{s\in succ(n)}IN[s],\qquad
IN[n]=F_n(OUT[n]).
```

Simbol join di sini mengikuti urutan informasi yang kita definisikan nanti. Sebagian buku memakai meet dengan urutan terbalik; jangan menilai rumus salah hanya karena nama simbol berbeda. Yang menentukan hasil adalah domain fakta, makna order, operasi merge dan boundary.

Boundary harus dinyatakan terpisah. Reaching definitions biasanya memulai entry tanpa definisi lokal terdahulu, ditambah pseudo-definition parameter bila dimodelkan. Liveness memulai exit dengan himpunan kosong bila return sudah dimasukkan dalam USE node terakhir. Fakta tidak boleh diinisialisasi seragam tanpa mengetahui makna analisis.

## CTE08.02 — Lattice, partial order dan finite-height convergence

Kata **lattice** berasal dari gambaran kisi. Dalam matematika, lattice adalah poset dengan least upper bound (join) dan greatest lower bound (meet) bagi setiap pasangan elemen.

Partial order $\preceq$ memenuhi refleksivitas, antisimetri dan transitivitas. Tidak semua pasangan harus dapat dibandingkan. Untuk himpunan bagian dari D, pilih order inklusi.

```math
A\preceq B \iff A\subseteq B.
```

Join adalah union; meet adalah intersection. Bukti join: A dan B subset dari gabungannya, serta setiap upper bound yang memuat keduanya harus memuat gabungan. Meet dibuktikan simetris.

Top $\top$ pada lattice inklusi adalah D, bottom $\bot$ adalah himpunan kosong. Pada D={a,b,c}, rantai ketat terpanjang dapat berupa

```math
\varnothing\subset\{a\}\subset\{a,b\}\subset D.
```

Ada empat elemen dalam rantai, tiga kenaikan ketat. **Finite height** berarti ada batas berhingga terhadap panjang rantai ketat, meskipun sebuah domain secara keseluruhan bisa memiliki tak hingga banyak elemen.

Fungsi monoton memenuhi

```math
x\preceq y\implies F(x)\preceq F(y).
```

Transfer gen/kill $F(S)=GEN\cup(S\setminus KILL)$ monoton terhadap inklusi: jika S subset T, mengurangi KILL tetap mempertahankan inklusi, lalu menambah GEN juga demikian.

Jika sistem persamaan global monoton pada produk lattice dengan bottom dan finite height, mulai seluruh komponen dari bottom (dengan boundary terpasang) dan iterasikan. Setiap perubahan mengikuti rantai naik; karena tidak dapat naik tak hingga, akhirnya konvergen. Untuk analisis yang memakai top dan rantai turun, argumen dual berlaku. Monotonicity tanpa finite height tidak cukup: pada integer nonnegatif, F(x)=x+1 monoton tetapi iterasi dari nol tidak konvergen.

Untuk lattice himpunan n fakta, setiap komponen dapat menambah paling banyak n fakta sepanjang iterasi naik. Jumlah perubahan ketat terbatas jumlah node dikalikan n (tergantung komponen yang disimpan). Jumlah evaluasi transfer dan biaya operasi bitset merupakan metrik terpisah, bukan semata jumlah perubahan.

## CTE08.03 — Forward reaching definitions dan gen/kill

Satu definisi adalah peristiwa assignment tertentu, bukan nama variabel saja. Beri identitas d1 pada x=1 di E, d2 pada x=2 di A, d3 pada y=x+3 di B, d4 pada z=x+3 di J.

Definisi d **reaches** titik bila ada jalur dari d ke titik tersebut tanpa assignment lain terhadap variabel sama di antaranya. Ini fakta may: keberadaan jalur sudah cukup.

Definisikan GEN[n] sebagai definisi dari node yang bertahan sampai keluaran node; KILL[n] adalah definisi lain terhadap variabel yang ditimpa. Untuk satu assignment x, GEN berisi ID assignment itu, KILL berisi semua definisi x lain. Di basic block dengan beberapa assignment ke x, hanya assignment x terakhir dapat mencapai OUT melalui block itu; hitung transfer dengan urutan instruksi atau rangkum secara tepat.

```math
IN[n]=\bigcup_{p\in pred(n)}OUT[p],\quad
OUT[n]=GEN[n]\cup(IN[n]\setminus KILL[n]).
```

Entry IN kosong pada model ini. Hitung:

- OUT E={d1}.
- IN A={d1}; OUT A={d2}, sebab d2 membunuh d1.
- IN B={d1}; OUT B={d1,d3}.
- IN J={d1,d2,d3}; OUT J ditambah d4.
- IN R={d1,d2,d3,d4}.

d1 dan d2 sama-sama mungkin menghasilkan x pada J. Tidak boleh mengganti x di J dengan 1 atau 2 tanpa informasi tambahan. Jika kedua definisi ternyata menetapkan konstanta sama, informasi RD bisa membantu membuktikan konstanta.

Satu jalur CFG secara sintaktis belum tentu dapat dieksekusi karena kondisi yang saling bertentangan. Analisis RD path-insensitive boleh mencakup definisi dari jalur tidak mungkin. Ia harus menghindari false negative yang membuat transformasi tidak aman.

## CTE08.04 — Backward liveness dan use/def

**Liveness** menyatakan apakah nilai yang sekarang berada pada variabel mungkin akan dibaca sebelum ditimpa pada jalur menuju masa depan. Ini may analysis backward. Kata "live" berarti nilai saat ini masih diperlukan, bukan bahwa storage objek C masih berada dalam lifetime bahasa.

Untuk node n, USE mencakup variabel yang dibaca sebelum definisi lokal relevan, DEF mencakup variabel yang nilainya ditulis. Pada assignment x=x+1, x masuk USE sekaligus DEF: nilai lama dibaca sebelum diganti.

```math
OUT[n]=\bigcup_{s\in succ(n)}IN[s],\quad
IN[n]=USE[n]\cup(OUT[n]\setminus DEF[n]).
```

Hitung contoh CFG sebelumnya dengan return z sebagai R dan cabang E dianggap memiliki kondisi eksternal yang tidak dimodelkan sebagai variabel. Exit OUT R kosong. IN R={z}. J memakai x dan mendefinisikan z; OUT J={z}, IN J={x}. A mendefinisikan x tanpa USE, sehingga IN A kosong. B memakai x dan mendefinisikan y; OUT B={x}, IN B={x}. OUT E={x}; IN E kosong karena E mendefinisikan x. Jika kondisi cabang memakai c, tambahkan c pada USE E sesuai struktur statement/CFG.

y tidak live-out B; assignment y=x+3 menghasilkan nilai yang tidak digunakan setelah B dalam model ini. Namun menghapus assignment membutuhkan syarat bahwa evaluasi RHS bebas efek yang relevan dan tidak menghilangkan perilaku yang diwajibkan. Nilai mati tidak sama dengan seluruh instruksi aman dihapus.

Liveness pada SSA memiliki detail edge untuk phi: operand incoming phi dipakai pada edge pendahulu masing-masing, bukan semua operand dianggap digunakan bersama di awal block. Analisis instruction/CFG SSA harus menjaga semantik phi. Model mutable-variable di sini bukan implementasi LLVM live interval.

## CTE08.05 — Available expressions dan anticipability

Dua ekspresi sintaktik sama belum tentu memberikan nilai sama jika operand berubah. **Available expression** (ekspresi tersedia) pada titik berarti ekspresi telah dievaluasi pada setiap jalur menuju titik, dan sejak evaluasi relevan operandnya tidak berubah.

Ambil domain finite seluruh ekspresi yang kita lacak, misalnya a+b dan x+3. Untuk node dengan assignment x=e, KILL mencakup ekspresi yang membaca x. GEN memuat ekspresi yang dihitung dan nilai operandnya masih sesuai sesudah assignment. Pada x=x+1, ekspresi x+1 yang baru dihitung menggunakan nilai x lama; sesudah assignment tidak menjadi available untuk arti x baru, maka jangan memasukkannya ke GEN dalam analisis ekspresi mutable tanpa versi nilai.

Rumus forward must:

```math
IN[n]=\bigcap_{p\in pred(n)}OUT[p],\quad
OUT[n]=GEN[n]\cup(IN[n]\setminus KILL[n]).
```

Entry IN kosong karena belum ada ekspresi yang dihitung. Untuk block lain, mulai dari universe lalu turunkan fakta melalui intersection. Pada contoh CFG, x+3 dihasilkan di B, tetapi A tidak menghasilkannya dan mengubah x. Di J, IN tidak mencakup x+3 karena tidak tersedia pada setiap jalur. Sesudah J, ekspresi available (z tidak menjadi operandnya).

**Anticipability** atau very busy expressions membalik arah: ekspresi anticipable di titik jika pada setiap jalur relevan menuju exit ia akan dievaluasi sebelum salah satu operand ditimpa. Model standard mempertimbangkan jalur hingga menuju exit, dengan asumsi boundary/terminasi yang dinyatakan; loop tak berujung memerlukan kehati-hatian bila definisi menuntut evaluasi akhirnya terjadi.

```math
OUT[n]=\bigcap_{s\in succ(n)}IN[s],\quad
IN[n]=GEN_{\rm ant}[n]\cup(OUT[n]\setminus KILL[n]).
```

Exit OUT kosong. GEN ant adalah ekspresi yang dievaluasi di node sebelum perubahan operand; pada x=x+1, ekspresi x+1 anticipable sebelum assignment karena langsung dihitung, berbeda dari GEN available sesudah node.

Anticipability dapat mendukung partial redundancy elimination atau code motion, tetapi fakta bahwa ekspresi akan dievaluasi pada semua jalur hingga exit tidak otomatis membenarkan hoisting: ekspresi bisa trap, mengakses memory berubah, atau punya efek. Analisis dan legality transform merupakan dua tahap.

### Uji Python mandiri

Program berikut memeriksa persamaan RD, live, available dan anticipable pada CFG contoh lima node. Universe expression terbatas pada x+3. Semua node reachable dan mencapai exit dalam CFG acyclic ini. Kode ini bukan pass LLVM; ia memverifikasi contoh aljabar.

<!-- python-test: cte08-dataflow-sets -->
```python
nodes = ("E", "A", "B", "J", "R")
succ = {"E": ("A","B"), "A": ("J",), "B": ("J",),
        "J": ("R",), "R": ()}
pred = {n: tuple(p for p in nodes if n in succ[p]) for n in nodes}
rd_gen = dict(zip(nodes, map(set, [("d1",),("d2",),("d3",),("d4",),()])))
rd_kill = {n:set() for n in nodes}
rd_kill["E"]={"d2"}; rd_kill["A"]={"d1"}
use = {"E":set(),"A":set(),"B":{"x"},"J":{"x"},"R":{"z"}}
defs={"E":{"x"},"A":{"x"},"B":{"y"},"J":{"z"},"R":set()}
expr={"x+3"}
gen={"E":set(),"A":set(),"B":expr.copy(),"J":expr.copy(),"R":set()}
kill={"E":expr.copy(),"A":expr.copy(),"B":set(),"J":set(),"R":set()}
def solve(forward, must, universe, generated, killed):
    boundary = "E" if forward else "R"
    neighbors = pred if forward else succ
    values={n:set(universe) if must else set() for n in nodes}
    while True:
        changed=False
        for n in nodes:
            if n==boundary:
                incoming=set()
            else:
                groups=[values[p] for p in neighbors[n]]
                incoming=(set.intersection(*groups) if must
                          else set.union(set(), *groups))
            out=generated[n] | (incoming-killed[n])
            if out!=values[n]:
                values[n]=out;changed=True
        if not changed:
            break
    incoming={}
    for n in nodes:
        groups=[values[p] for p in neighbors[n]]
        incoming[n]=(set() if n==boundary else
          (set.intersection(*groups) if must else set.union(set(), *groups)))
        assert values[n]==generated[n] | (incoming[n]-killed[n])
    return (incoming,values) if forward else (values,incoming)
rin,rout=solve(True,False,set(),rd_gen,rd_kill)
assert rin["J"]=={"d1","d2","d3"}
lin,lout=solve(False,False,set(),use,defs)
assert lin["J"]=={"x"} and lout["B"]=={"x"}
assert lin["A"]==set() and lin["E"]==set()
ain,aout=solve(True,True,expr,gen,kill)
assert ain["J"]==set() and aout["J"]==expr
bin_,bout=solve(False,True,expr,gen,kill)
assert bin_["J"]==expr and bin_["B"]==expr
assert bin_["E"]==set() and bin_["A"]==set()
```

Fungsi solve menggunakan round-robin sampai stabil; tanda changed berhenti hanya setelah seluruh sweep tidak berubah. Pada contoh ini tidak ada node unreachable, sehingga operasi intersection dari predecessor nonempty terdefinisi selain boundary yang ditangani khusus. Kasus graf umum/unreachable dan worklist dibahas bagian berikutnya.

## Latihan berjenjang

**1.** Apakah dataflow menjalankan program untuk semua nilai input?

**2.** Apa perbedaan IN dan OUT?

**3.** Untuk analisis forward, merge mengambil fakta dari node mana?

**4.** Untuk backward, merge mengambil fakta dari node mana?

**5.** Mengapa boundary perlu aturan eksplisit?

**6.** Apakah meet harus selalu intersection?

**7.** Pada lattice subset D={p,q}, cari bottom dan top.

**8.** Cari join {p} dan {q} dalam order inklusi.

**9.** Cari meet {p} dan {p,q}.

**10.** Apakah {p} dan {q} sebanding dalam order inklusi?

**11.** Pada universe 5 fakta, maksimal berapa kenaikan ketat dari kosong ke universe?

**12.** Apakah monoton berarti setiap aplikasi F selalu menaikkan nilainya?

**13.** Beri contoh fungsi monoton yang tidak konvergen dari nol pada domain tak terbatas.

**14.** GEN={d2}, KILL={d1}, IN={d1,d3}. OUT?

**15.** Apakah transfer gen/kill monoton terhadap inklusi?

**16.** Dua definisi berbeda x=1 dengan ID d1,d2. Apakah ID sama karena nilainya sama?

**17.** RD adalah may atau must?

**18.** Mengapa merge RD memakai union?

**19.** A→J OUT {d1}, B→J OUT {d2}. IN J?

**20.** Node d3:x=9 menimpa x dari d1,d2. OUT J jika IN {d1,d2}?

**21.** Block x=1; x=2; x=3. Definisi x mana mencapai OUT dari block?

**22.** Jika RD menemukan dua definisi x=5 pada jalur berbeda, apakah mungkin membantu constant propagation?

**23.** Apakah semua jalur CFG sintaktis executable?

**24.** Liveness menentukan apakah nilai saat ini mungkin akan digunakan atau apakah variabel pernah dideklarasikan?

**25.** Pada x=x+1, USE dan DEF?

**26.** OUT={x,y}, USE={z}, DEF={x}. IN?

**27.** Dua successor IN={a},{b}. OUT liveness?

**28.** return z. USE, DEF dan OUT exit sederhana?

**29.** x=1; return 0. Apakah x live-out assignment?

**30.** Apakah x mati membuat RHS call dengan efek otomatis aman dihapus?

**31.** Mengapa phi incoming operands perlu penanganan edge?

**32.** Available expressions memakai forward atau backward?

**33.** Available expressions menggunakan union atau intersection pada merge must biasa?

**34.** Pred A OUT={x+3}, Pred B OUT kosong. IN available J?

**35.** Mengapa x=x+1 tidak menghasilkan expression x+1 available untuk arti x baru?

**36.** Boundary entry available expressions?

**37.** Anticipability forward atau backward?

**38.** Pada x=x+1, apakah x+1 anticipable sebelum assignment?

**39.** Apakah anticipability menjamin hoisting pembagian aman pada semua program?

**40.** Sebutkan syarat ekstra yang dibutuhkan sebelum mengganti dua load memory menjadi satu.

## Kunci latihan

**1.** Tidak, fakta abstrak dievaluasi pada CFG.

**2.** IN sebelum node, OUT sesudah node.

**3.** OUT predecessor.

**4.** IN successor.

**5.** Entry/exit memiliki kondisi semantik yang tidak boleh ditentukan dari merge kosong sembarang.

**6.** Tidak, tergantung order; di reverse inclusion, union dapat menjadi meet.

**7.** Kosong dan {p,q}.

**8.** {p,q}.

**9.** {p}.

**10.** Tidak.

**11.** Lima kenaikan.

**12.** Tidak. Monotonicity membandingkan F(x) dan F(y) ketika x≤y, bukan x≤F(x) untuk setiap x.

**13.** F(x)=x+1 pada integer nonnegatif.

**14.** {d2,d3}.

**15.** Ya, subtraction terhadap set tetap dan union set tetap mempertahankan inklusi.

**16.** Tidak, ID mengidentifikasi lokasi assignment, bukan nilainya.

**17.** May.

**18.** Sebuah definisi mungkin mencapai titik jika mencapai dari setidaknya satu predecessor.

**19.** {d1,d2}.

**20.** {d3}.

**21.** Assignment terakhir (x=3).

**22.** Ya, jika semua definisi yang mungkin menetapkan konstanta sama beserta kondisi semantik yang sesuai.

**23.** Tidak, kondisi jalur dapat saling bertentangan.

**24.** Nilai saat ini mungkin akan dibaca sebelum ditimpa.

**25.** USE={x}, DEF={x}.

**26.** {y,z}.

**27.** {a,b}.

**28.** USE={z}, DEF kosong, OUT kosong.

**29.** Tidak.

**30.** Tidak; side effect atau exception tetap berpengaruh.

**31.** Phi memilih nilai berdasarkan predecessor yang sebenarnya; setiap operand incoming hanya digunakan pada edge terkait.

**32.** Forward.

**33.** Intersection.

**34.** Kosong.

**35.** Ekspresi yang dihitung menggunakan x lama, tetapi fakta sesudah assignment mengacu x baru.

**36.** Kosong (belum ada perhitungan), kecuali boundary menyediakan fakta yang dibuktikan.

**37.** Backward.

**38.** Ya, RHS langsung dievaluasi memakai x lama.

**39.** Tidak, evaluasi baru mungkin terjadi lebih dini/pada jalur yang tidak membutuhkannya; pembagian memiliki syarat definedness.

**40.** Pastikan alamat/object identity sesuai, tidak ada clobber melalui alias, memory effect, volatile/atomic atau ordering yang melarang, dan data valid pada titik reuse.

## Evaluasi mandiri

**E1.** Jelaskan dataflow sebagai empat komponen (arah, domain, transfer, merge), plus boundary. Beri contoh untuk RD.

**E2.** Universe {a,b,c,d}. Order inklusi. Hitung join/meet {a,b} dengan {b,c}, tinggi maksimal dalam jumlah kenaikan, dan buktikan sifat join.

**E3.** Buktikan F(S)=G union (S minus K) monoton terhadap inklusi.

**E4.** CFG E:d1 x=0→A/B; A:d2 x=4; B:d3 y=7; keduanya→J:d4 x=x+y. Hitung IN/OUT RD di setiap block (abaikan definisi external y yang tidak ditunjukkan; catat apakah program mungkin membaca y yang belum didefinisikan).

**E5.** Straight line a=2; b=a+1; c=b+3; return c. Hitung liveness IN/OUT per statement.

**E6.** CFG E→A,B→J dengan A mengevaluasi a+b, B juga a+b, tidak ada operand diubah; J membaca a+b. Apakah available? Apa berubah bila B menulis a sesudah evaluasi?

**E7.** x=x+1; y=x+1. Bandingkan ketersediaan x+1 tepat setelah assignment pertama dengan anticipability sebelum assignment itu.

**E8.** Node dengan successor L dan R; L akan menghitung p+q sebelum perubahan operand, R mencapai exit tanpa menghitung p+q. Apakah p+q anticipable di exit node?

**E9.** Jelaskan mengapa mulai top pada available expression nonentry membantu analisis loop, sedangkan boundary entry tetap kosong.

**E10.** Analisis liveness mengatakan hasil suatu load tidak dipakai. Beri dua alasan mengapa penghapusan load masih harus diperiksa. Bedakan proof transfer dan test pass.

## Pembahasan evaluasi

**E1.** RD forward, domain himpunan ID definisi, transfer GEN union (IN minus KILL), merge union predecessor, entry IN diisi definisi awal/pseudo-definition jika didefinisikan atau kosong untuk contoh lokal. Boundary menentukan fakta pada titik masuk.

**E2.** Join {a,b,c}; meet {b}. Kenaikan maksimal empat. Join memuat kedua set, dan setiap upper bound menurut inklusi wajib memuat semua anggota kedua set, maka memuat union; ia least upper bound.

**E3.** Misalkan S⊆T. Setiap elemen S minus K juga berada T minus K. Menambah G yang sama mempertahankan inklusi, sehingga F(S)⊆F(T).

**E4.** IN E kosong, OUT E {d1}; IN A {d1}, OUT A {d2}; IN B {d1}, OUT B {d1,d3}; IN J {d1,d2,d3}; OUT J {d3,d4}, karena d4 membunuh d1,d2. Jalur A tidak menulis y sehingga mungkin membaca nilai yang tidak didefinisikan dalam contoh. RD kosong untuk y pada jalur itu bukan bukti nilai runtime nol; butuh analisis definite assignment/semantik bahasa sebagai fakta terpisah.

**E5.** Return c: IN{c}, OUT kosong. c=b+3: IN{b}, OUT{c}. b=a+1: IN{a}, OUT{b}. a=2: IN kosong, OUT{a}. Ini mengikuti USE union (OUT minus DEF).

**E6.** Available di J karena setiap predecessor menghasilkan ekspresi dan tidak mengubah operand. Jika B menulis a berikutnya, fakta a+b pada B dibunuh; intersection di J kosong.

**E7.** Sebelum x=x+1, x+1 anticipable karena langsung dihitung. Sesudahnya, nilai x telah diganti; hasil lama tidak menjamin ekspresi x+1 pada nilai baru tersedia.

**E8.** Tidak. Anticipability must memerlukan fakta pada semua successor; jalur R tidak menghitung ekspresi.

**E9.** Must analysis mulai dari fakta maksimal sebagai kandidat hipotesis, lalu menghapus yang tidak didukung setiap jalur. Entry memaksa fakta awal nyata; loop akan kehilangan kandidat yang tidak dapat dipertahankan melalui jalur dari entry. Memakai kosong di seluruh node menghasilkan solusi yang bisa terlalu lemah, walaupun suatu persamaan tampak stabil.

**E10.** Load volatile atau atomic dapat memiliki efek/ordering yang harus dipertahankan; load juga dapat memiliki syarat legality/exception atau dependensi memory lain dalam model bahasa. Transfer membuktikan sifat live value pada CFG; test pass memeriksa apakah implementasi mempertahankan kontrak semantik dan IR valid. Proof dan test saling melengkapi.

## Sumber

K39 MIT 6.035 Spring 2010, [L10 Introduction to Dataflow Analysis](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/be85c47286095ba746869450318469a7_MIT6_035S10_lec10.pdf), bagian reaching definitions, available expressions dan liveness; [L11–12 Foundations](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/33e32fb76d8c4189826ae843a4602ca3_MIT6_035S10_lec11_12.pdf), bagian partial order, lattice, transfer, monotonicity dan fixed point. K41 Cornell CS4120 [Dataflow analysis](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes/dataflow/), persamaan dan worklist; [Live Variable Analysis](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes/livevar/). Pada pembahasan Cornell terdapat konvensi order dengan top lebih informatif (kosong untuk may liveness); di sini order inklusi dinyatakan eksplisit, union sebagai join. Liveness tetap may, bukan semua variabel pasti dibaca. K40 LLVM [LangRef pinned 21.1.8](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst), bagian phi untuk operand berdasarkan predecessor; model set klasik bukan pass LLVM. Seluruh CFG, proof langkah, latihan dan tes Python orisinal.
