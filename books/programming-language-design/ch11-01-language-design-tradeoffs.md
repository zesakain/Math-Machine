# Bab 11.1 A — Mengevaluasi keputusan desain bahasa

Sebelumnya kita mengembangkan komponen semantik: nilai, binding, fungsi, tipe, efek, kontrol, runtime, diagnostic dan modul. Sekarang kita melihat bagaimana seorang perancang memilih di antara alternatif tersebut. Bahasa yang baik bukan daftar fitur sebanyak mungkin; ia adalah seperangkat kontrak yang cocok untuk kebutuhan tertentu.

Kita akan memakai Nusa-Rules, sebuah DSL (domain-specific language, bahasa khusus domain) orisinal untuk aturan klasifikasi angka dan event lokal. Contoh ini bukan produk yang sudah dibuat, bukan bahasa keamanan dunia nyata, dan bukan compiler lengkap. Ia membantu mengevaluasi keputusan sebelum menulis banyak implementasi.

## PLD11.01 — Use case, sasaran dan kriteria desain bahasa

*Use case* berarti bentuk kebutuhan atau cara penggunaan. Kriteria desain adalah ukuran yang dipakai untuk menilai pilihan. Kita mulai dari pekerjaan yang ingin dilakukan pengguna, bukan dari daftar keyword.

Bayangkan pengguna ingin menulis aturan sederhana: jika skor risiko melebihi batas, keluarkan tag warning; jika tidak, tag normal. Mereka ingin menjalankan ribuan aturan yang dapat dijelaskan, direproduksi, dan dibatasi waktu/akses. Mereka tidak membutuhkan akses filesystem, jaringan, pointer atau plugin native.

Nusa-Rules menetapkan tujuan:

- Semantik deterministik untuk input dan capability model yang sama.
- Syntax kecil, aturan tipe jelas, diagnostic yang menunjuk lokasi.
- Operasi angka integer dalam rentang −32768..32767; overflow menjadi error, bukan wrap.
- Boolean hanya true/false; if hanya mengevaluasi cabang terpilih.
- Tidak memiliki akses I/O ambient; efek melalui capability yang diberikan.
- Model eksekusi memiliki kuota langkah dan batas output.

Non-goal (hal yang sengaja tidak dikejar): bahasa serbaguna, optimisasi native CPU maksimum, akses arbitrary host, penggunaan sebagai sandbox produksi tanpa audit, dan kompatibilitas langsung dengan sintaks bahasa lain.

Bandingkan tiga pengguna hipotetis:

| Kebutuhan | Pilihan desain yang mungkin |
| --- | --- |
| Aturan keputusan terkontrol | DSL kecil, efek terbatas, unit test semantik |
| Script aplikasi umum | Library luas, module system, ergonomi dinamis |
| Sistem low-level | Kontrol layout/lifetime, interop ABI, biaya runtime yang dapat diukur |

Tidak ada satu tabel ranking yang membuktikan semua pilihan universal. Fitur yang membantu aplikasi umum, misalnya runtime reflection penuh, bisa menyulitkan audit DSL terbatas. Sebaliknya bahasa terlalu sempit menambah biaya jika pengguna perlu ekspresi di luar domain.

Untuk memilih, tulis contoh alur kerja dan kriteria yang dapat diuji: ketepatan diagnosis, jumlah konsep yang harus dipahami, reproducibility, keamanan, interop, biaya runtime/memori, dan biaya implementasi. Pisahkan sasaran kualitas seperti "mudah dipahami" dari metrik yang harus diukur, misalnya waktu pengguna menemukan error.

**Landasan pengetahuan.** Desain dibenarkan melalui kebutuhan, aturan semantik, prototipe dan bukti penggunaan. Bahasa tidak menjadi lebih baik hanya karena memiliki fitur lebih banyak.

## PLD11.02 — Pilihan semantik dan spesifikasi yang dapat diuji

*Specification* adalah dokumen atau sistem aturan yang menyatakan perilaku yang wajib dipenuhi. Semantik dapat dinyatakan melalui aturan operasional, denotasional atau aksiomatis, bergantung pertanyaan. Untuk model kecil, kita tulis perilaku evaluator secara langsung.

Tipe Nusa-Rules: Int16, Bool, Tag. Int16 adalah bilangan bulat dalam rentang yang disebut. Operasi tambah menerima dua Int16 dan menghasilkan Int16 bila jumlah dalam rentang; jika tidak, error Overflow. Bool tidak dianggap integer. Tag adalah simbol keluaran dari himpunan yang disepakati.

Contoh:

```math
32767+1=32768
```

Karena 32768 di luar rentang, hasil Nusa-Rules adalah error Overflow. Bahasa lain mungkin memakai integer arbitrary precision atau wrap. Tidak ada pilihan yang otomatis benar untuk semua bahasa.

Untuk if, spesifikasi: evaluasi condition; bila bukan Bool, error; bila true evaluasi hanya then; bila false evaluasi hanya else. Dengan demikian:

```text
if true then 4 else (32767 + 1)
```

berhasil menghasilkan 4: cabang overflow tidak dievaluasi. Bila language type checker tetap menganalisis kedua cabang secara statis, itu berbeda dari menjalankan kedua cabang; keduanya harus well-typed tetapi efek runtime hanya cabang terpilih.

Evaluasi operator juga membutuhkan urutan. Misal kedua operand menghasilkan event, bahasa harus menyatakan apakah kiri dahulu, kanan dahulu, atau urutan tidak ditetapkan. Jika memilih kiri dahulu, efek dapat diuji melalui trace.

Tiga versi semantics yang berbeda dapat berbagi syntax if. Desain bukan "pakai if seperti bahasa X" melainkan keputusan: tipe test, jumlah cabang, langkah evaluasi, nilai hasil dan error.

Fixture evaluator Python berikut mengimplementasikan subset Int16/Bool/add/if. Kita sengaja tidak meneruskan perilaku bool Python sebagai subclass int; pengecekan type(v) is int penting untuk menjaga desain.

<!-- python-test: pld11-semantic-choices -->
```python
LO, HI = -32768, 32767

def checked_int(x):
    if type(x) is not int:
        raise ValueError("Type")
    if not LO <= x <= HI:
        raise ValueError("Overflow")
    return x

def eval_expr(e):
    op = e[0]
    if op=="int":
        return checked_int(e[1])
    if op=="bool":
        if type(e[1]) is not bool:
            raise ValueError("Type")
        return e[1]
    if op=="add":
        a=checked_int(eval_expr(e[1]))
        b=checked_int(eval_expr(e[2]))
        return checked_int(a+b)
    if op=="if":
        c=eval_expr(e[1])
        if type(c) is not bool:
            raise ValueError("Type")
        return eval_expr(e[2] if c else e[3])
    raise ValueError("BadAST")

overflow = ("add",("int",32767),("int",1))
assert eval_expr(("if",("bool",True),("int",4),overflow))==4
assert eval_expr(("add",("int",-10),("int",6)))==-4
for expr, message in [
    (overflow,"Overflow"),
    (("add",("bool",True),("int",1)),"Type"),
    (("if",("int",0),("int",1),("int",2)),"Type"),
    (("int",-32769),"Overflow")
]:
    try:
        eval_expr(expr)
    except ValueError as err:
        assert str(err)==message
    else:
        raise AssertionError("invalid program accepted")
```

Fixture mengevaluasi AST yang dipersiapkan; ia tidak memvalidasi syntax/jenis node malformed arbitrer atau melakukan type checking statis. Program di atas mendemonstrasikan beberapa pilihan semantik yang berbeda dari host Python.

**Landasan pengetahuan.** Sumber kebenaran adalah spesifikasi yang dinyatakan. Jika implementasi host membantu aritmetika atau boolean, pastikan aturan host tidak menyelinap tanpa sadar ke bahasa yang dirancang.

## PLD11.03 — Surface syntax, core language dan desugaring

*Surface syntax* adalah bentuk yang ditulis programmer. *Core language* adalah himpunan konstruk inti yang memberi dasar semantik. Desugaring mengubah kemudahan syntax menjadi bentuk core yang lebih sederhana.

Misalkan surface memiliki unless c then a else b. Kita definisikan desugaring:

```text
unless c then a else b
    -> if c then b else a
```

Dengan guard bool dan evaluasi satu cabang, transformasi ini mempertahankan efek dan hasil. Jika c=true, kedua bentuk memilih b; jika c=false, memilih a; jika c error, kedua bentuk propagasi error yang sama.

Counterexample: syntax twice(e) dimaksudkan mengevaluasi e sekali lalu menggandakan hasil. Transformasi e+e mengeksekusi e dua kali. Jika e menghasilkan event, jumlah event berubah; jika e mengonsumsi input, nilainya mungkin berbeda. Desugaring yang lebih tepat membentuk let fresh = e in fresh+fresh, dengan nama fresh yang tak menangkap nama program.

*Hygiene* berarti menjaga binding dan scope dalam ekspansi macro sehingga identifier baru tidak secara tak sengaja merujuk atau menutupi binding lain. Nama "__temp" tidak otomatis fresh jika pengguna boleh memakai nama itu. Implementasi dapat memakai identitas simbol unik atau mekanisme macro hygienic.

Tidak semua fitur harus sugar. Jika fitur membutuhkan semantik baru, misalnya concurrency yang tidak bisa direduksi ke operasi core tanpa memperluas state/scheduling, tambahkan konstruk dan aturan yang sesuai. Menyebut fitur "hanya syntax sugar" membutuhkan bukti transformasi preserving semantics.

Kode model berikut membandingkan meaning surface twice dengan desugaring let yang memakai binder fresh. Event direpresentasikan daftar lokal, bukan I/O nyata.

<!-- python-test: pld11-desugar-effects -->
```python
def run(e, env, trace):
    op=e[0]
    if op=="num":
        return e[1]
    if op=="var":
        return env[e[1]]
    if op=="event":
        trace.append(e[1])
        return e[2]
    if op=="add":
        return run(e[1],env,trace)+run(e[2],env,trace)
    if op=="let":
        _,name,expr,body=e
        value=run(expr,env,trace)
        return run(body,{**env,name:value},trace)
    if op=="twice":
        v=run(e[1],env,trace)
        return v+v
    raise ValueError("unknown AST")

def lower_twice(expr):
    fresh = object()  # unique binder identity, not a user spelling
    return ("let",fresh,expr,("add",("var",fresh),("var",fresh)))

surface=("twice",("event","read-model",3))
a,b,c=[],[],[]
assert run(surface,{},a)==6 and a==["read-model"]
assert run(lower_twice(surface[1]),{},b)==6 and b==a
naive=("add",surface[1],surface[1])
assert run(naive,{},c)==6 and c==["read-model","read-model"]
assert run(lower_twice(("var","tmp")),{"tmp":9},[])==18
```

Model menggunakan integer Python pada bab ini hanya untuk demonstrasi event kecil (bukan model overflow Int16 sebelumnya). Binder object fresh dipakai sebagai key environment model; ia tidak menjadi nama literal dalam program pengguna.

**Landasan pengetahuan.** Kesetaraan desugaring harus mencakup nilai, error, efek, scope dan urutan evaluasi yang dimiliki fitur. Test hasil angka saja dapat melewatkan perbedaan efek.

## PLD11.04 — Extensibility, abstraction dan reification

*Extensibility* berarti kemampuan memperluas sistem tanpa perubahan yang tidak terkontrol. Abstraction menyembunyikan detail tertentu di balik interface. *Reification* berasal dari gagasan menjadikan sesuatu sebagai objek: aspek yang sebelumnya implisit menjadi nilai yang dapat diproses program.

Misal Nusa-Rules awalnya memiliki operasi add dan compare. Kita ingin menambah tag rule buatan pengguna. Pilihan:

1. Tambah syntax dan constructor AST baru beserta aturan evaluator/type checker.
2. Gunakan fungsi/library jika core sudah cukup.
3. Gunakan macro/desugaring jika perilaku dapat dipetakan secara sah.
4. Gunakan extension mechanism yang menerima AST atau metadata, dengan batasan validasi.

Pilihan library mengurangi perubahan core dan parser. Macro membantu mengurangi repetisi tapi memperkenalkan persoalan hygiene, diagnostics dan ekspansi. Reflection (introspeksi struktur saat runtime) dapat meningkatkan kemampuan plugin tetapi mengurangi kepastian static analysis dan kompatibilitas representasi internal.

Sebagai reification, aturan internal "apakah evaluasi sukses" dapat diwujudkan sebagai Result(value,error). Programmer dapat meneruskan Result ke fungsi, memeriksa dan menggabungkannya. Jika error awalnya exception yang mengubah control flow, mengubahnya menjadi Result mengubah interface dan cara propagasi; tidak boleh disamakan tanpa aturan.

Contoh reification lain: AST menjadi data yang dapat dianalisis tool. Ini mendukung formatter atau analyzer. Tetapi memberi hak menjalankan sembarang AST dari input luar merupakan keputusan authority; representasi syntax tidak sama dengan izin eksekusi.

Pikirkan dua dimensi extensibility: menambah bentuk data (variasi baru AST) dan menambah operasi atas data (evaluator, printer, type checker). Model fungsi dengan pattern matching mudah menambah operasi baru jika semua constructor stabil, namun menambah constructor dapat memerlukan memperbarui tiap operasi. Model object dengan dispatch dapat membantu menambah variasi baru tetapi operasi baru atas semua variasi bisa lebih sulit. Ini dikenal sebagai trade-off yang berkaitan dengan expression problem.

**Landasan pengetahuan.** Pilihan extension mechanism dinilai dengan contoh perubahan yang nyata: berapa bagian yang harus diubah, aturan mana tetap sah, apakah error lama masih jelas, dan apakah interface internal bocor menjadi kontrak publik yang sulit diubah.

## PLD11.05 — Efek, lifetime dan interoperability trade-off

*Effect* adalah konsekuensi komputasi selain menghasilkan nilai biasa, misalnya mutation, exception, I/O atau control transfer. *Lifetime* adalah rentang ketika suatu nilai/resource sah dipakai. *Interoperability* berarti dua sistem bisa bertukar data atau melakukan panggilan dengan kontrak yang dipahami bersama.

Nusa-Rules memilih fungsi matematika murni sebagai default. Tag emit adalah efek yang dibatasi dan dapat ditelusuri. Kita tidak memilih pure semata karena dianggap "selalu cepat"; alasannya ialah lebih mudah menjelaskan, mengulang dan menguji aturan domain.

Bahasa lain dapat memakai exception, Result, state monad, effect handler atau akses mutasi biasa. Effect handler memungkinkan program menyerahkan efek ke handler yang sesuai, dengan semantik tertentu tentang continuation. Contoh OCaml 5.3 mendokumentasikan effect handlers; bahasa tersebut tidak menjamin secara statis seluruh efek yang dilakukan pasti ditangani. Desain effect safety berbeda dari sekadar memiliki mekanisme handler.

Pengelolaan memori juga pilihan desain:

| Pilihan | Manfaat | Biaya / batas |
| --- | --- | --- |
| Garbage collection | Lifetime banyak objek otomatis | Overhead memory/collector dan kemungkinan pause |
| Manual ownership | Kontrol eksplisit atas alokasi/release | Risiko leak/use-after-free jika kontrak salah |
| Ownership/borrow terverifikasi | Banyak kesalahan lifetime ditolak sebelum runtime | Pembatasan dan kompleksitas model ownership |
| Region/arena | Pelepasan kelompok resource sederhana | Objek tidak boleh melampaui lifetime region tanpa aturan |

Garbage collection menangani keterjangkauan memori menurut model, bukan otomatis menutup file/socket tepat saat diperlukan. Resource eksternal memerlukan kontrak close/RAII/using atau mekanisme yang sesuai.

Rust menjadi contoh bahasa yang memeriksa ownership/borrow dan lifetime reference sejak compile time dalam bagian bahasa aman; penggunaan unsafe dan FFI mempunyai kewajiban tambahan. Lifetime annotation tidak memperpanjang objek yang sudah mati, melainkan menyatakan hubungan validitas reference.

FFI (foreign function interface) memungkinkan memanggil kode dari bahasa lain. Tentukan layout data, calling convention, ownership buffer, siapa mengalokasi/melepas, aturan panic/exception lintas boundary, encoding teks dan concurrency. FFI cepat tidak berarti aman jika pointer atau lifetime dilanggar.

Untuk Nusa-Rules yang sengaja terbatas, kita memilih adapter host menerima nilai Int16/Bool/Tag yang sudah divalidasi dan mengembalikan Result dengan error yang jelas, bukan pointer host raw. Ini membatasi fleksibilitas tetapi memudahkan audit domain.

**Landasan pengetahuan.** Trade-off harus terikat pada workload dan kemampuan yang dibutuhkan. Pembahasan teori lifetime tidak membuktikan implementasi produksi aman; test batas, proof/protocol dan audit FFI tetap diperlukan.

## PLD11.06 — Compatibility, versioning dan evolution

*Compatibility* berarti kemampuan perubahan mempertahankan kontrak yang relevan bagi pengguna lama. *Versioning* memberi identitas versi. *Evolution* adalah perubahan bahasa dari waktu ke waktu.

Pisahkan beberapa jenis kompatibilitas:

- Source compatibility: source lama tetap diterima.
- Semantic compatibility: arti/perilaku yang dijanjikan pada program lama tetap berlaku.
- Binary compatibility: artefak/ABI lama dapat dipakai pada lingkungan baru yang relevan.
- Tooling compatibility: editor, debug info dan format tooling tetap dapat bekerja menurut versi.

Misal Nusa-Rules v1 memakai checked Int16. V2 menambah operator saturating_add yang hanya berlaku saat eksplisit digunakan. Program lama yang memakai add masih mendapat Overflow pada 32767+1. Perubahan ini dapat kompatibel secara semantik bagi program lama, bila keyword/operator baru tidak berbenturan dengan identifier lama dan aturan parser/type checker tetap konsisten.

Sebaliknya v2 diam-diam mengubah add menjadi saturasi (32767+1 menghasilkan 32767) akan mengubah semantik. Source lama tetap parse, tetapi hasil/error berubah. Maka source-compatible tidak otomatis semantic-compatible.

Untuk evolusi terencana, tulis versi bahasa (misalnya file header), migration guide, feature flag/edition bila cocok, deprecation warning yang jelas dan test corpus program lama. Jangan memakai flag tersembunyi yang membuat behavior tanpa versi tidak dapat ditentukan.

Contoh jika fitur baru merupakan keyword "rule". Dalam v1, rule mungkin identifier sah. Jika v2 menjadikannya keyword global, source lama let rule=... gagal parse. Pilihan mitigasi: contextual keyword, versi/edition baru atau migrasi eksplisit. Setiap pilihan punya biaya grammar dan tooling.

Metamorphic compatibility test dapat menjalankan corpus v1 melalui v2 dengan mode v1 dan membandingkan observasi yang dijanjikan. Program baru menggunakan fitur v2 punya test sendiri. Jangan menganggap hasil kompatibel hanya karena corpus tidak error; periksa nilai, efek dan diagnostic yang merupakan bagian kontrak.

**Landasan pengetahuan.** Kompatibilitas adalah relasi terhadap versi, domain program dan observasi tertentu. Tidak ada label universal "backward compatible" tanpa menyebut apa yang dipertahankan.

## PLD11.07 — Determinism, observability dan semantic trace

*Determinism* berarti hasil/langkah yang relevan ditentukan oleh input dan keadaan awal menurut model, tanpa pilihan tak ditetapkan. *Observability* berarti apa yang dapat dikenali pengguna dari luar, misalnya nilai akhir, event, error, urutan efek, atau waktu jika kontrak menyatakannya.

Dua interpreter dapat menghasilkan nilai yang sama tetapi event berbeda. Jika event merupakan bagian kontrak, dua hasil tidak ekuivalen. Pada model Nusa-Rules, observasi adalah nilai akhir atau error terstruktur, serta urutan tag yang dipublikasikan; bukan waktu dinding atau alamat memori host.

Misal add(e1,e2) mengevaluasi dua operand dalam urutan kiri-ke-kanan. e1 menghasilkan tag A dan nilai 1, e2 tag B dan nilai 2. Hasil nilai 3, trace [A,B]. Evaluator kanan-ke-kiri menghasilkan 3, trace [B,A]; berbeda menurut definisi observasi.

Jika bahasa hanya mengizinkan efek tag ketika emit berjalan, dan expression arithmetic pure, reorder beberapa expression pure mungkin tidak berbeda secara observable, dengan syarat error/termination dan numeric rounding juga dipertahankan.

Pseudo-random dapat deterministik jika algoritme, seed, state, dan urutan pemanggilan ditetapkan. Waktu aktual atau input perangkat berasal dari lingkungan; agar reproducible, berikan input tersebut secara eksplisit atau rekam trace. Jangan mencampur determinisme model dengan determinisme hardware/OS universal.

Concurrency menambah pilihan scheduling. Sebuah bahasa dapat menetapkan deterministic scheduler pada subset atau mengizinkan beberapa trace sesuai memory model. Jangan menjanjikan bahwa all concurrent program deterministik hanya karena interpreter satu thread.

Untuk Nusa-Rules kita mulai dengan execution step deterministik. State terdiri dari environment, nilai sementara, event log dan budget. Test membandingkan trace serta nilai akhir, bukan hanya exit code. Jika dua state memiliki hasil sama namun jumlah langkah berbeda, apakah dianggap ekuivalen? Itu tergantung kontrak resource; karena model menjanjikan budget, jumlah langkah dapat relevan ketika satu program mencapai batas lebih cepat.

**Landasan pengetahuan.** Kesetaraan semantik harus menyatakan observasi yang dibandingkan. Klaim deterministik perlu mencakup semua input/efek yang diizinkan, bukan hanya ulang satu run.

## PLD11.08 — Security capability dan pembatasan resource

*Capability* berarti kemampuan/hak yang diberikan melalui suatu handle atau mekanisme eksplisit, bukan otoritas yang otomatis dimiliki program. *Sandbox* adalah lingkungan yang membatasi akses program. *Resource bound* adalah batas konsumsi sumber daya seperti langkah, heap, recursion depth, ukuran output atau waktu.

Nusa-Rules tidak memberikan API filesystem atau jaringan secara default. Program hanya dapat menggunakan capability yang host berikan untuk tugas. Contoh capability emit_tag menerima Tag dari himpunan yang dibolehkan dan menambah event pada daftar lokal dengan kuota. Tidak ada API eval host, pointer bebas, dynamic library loading atau ambient path.

Prinsip least privilege berarti berikan hanya kemampuan yang diperlukan. Jika suatu script hanya butuh menilai input angka, jangan memberinya kemampuan menulis file. Jika suatu capability mempunyai batas resource, ini harus ditegakkan oleh host, bukan sekadar janji dokumentasi.

Sebagai pembanding, spesifikasi WebAssembly Core menjelaskan bahwa interaksi lingkungan dilakukan melalui fungsi yang disediakan embedder dan diimpor module; embedder menentukan kebijakan akses. Memory safety core tidak sama dengan jaminan semua embedding/policy aman. Host function yang memperluas authority dapat mengubah risiko. WebAssembly juga tidak memberi klaim bahwa side channel hardware atau bug implementasi mustahil.

Fuel adalah budget langkah abstrak. Jika program mulai dengan budget B, setiap langkah sah menggunakan satu unit, langkah berikut ditolak saat nol. Untuk B=3, tiga instruksi selesai; instruksi keempat tidak dieksekusi. Ini bukan jaminan latency dunia nyata: satu langkah dapat punya biaya berbeda, host function dapat memerlukan batas waktu sendiri, alokasi/resource terpisah juga harus dibatasi.

Kode Python berikut model VM sekuensial kecil dengan authority allowlist dan kuota fuel/output. Hanya mempunyai opcode dummy tick dan emit. Input adalah list tuple yang sudah disediakan oleh test, efeknya list lokal. Ia bukan sandbox Python: jangan menjalankan kode tidak dikenal dengan interpreter host ini atau memberi objek callable dari pihak bebas.

<!-- python-test: pld11-capability-budget -->
```python
def run(program, fuel, allow_emit, max_output):
    if type(fuel) is not int or fuel<0:
        raise ValueError("bad fuel")
    if type(max_output) is not int or max_output<0:
        raise ValueError("bad output limit")
    if type(allow_emit) is not bool:
        raise ValueError("bad capability")
    events = []
    for ins in program:
        if fuel==0:
            return "Fuel",events,fuel
        fuel-=1
        if ins==("tick",):
            continue
        if (len(ins)==2 and ins[0]=="emit"
                and ins[1] in ("normal","warning")):
            if not allow_emit:
                return "Denied",events,fuel
            if len(events)>=max_output:
                return "OutputLimit",events,fuel
            events.append(ins[1])
        else:
            return "BadInstruction",events,fuel
    return "OK",events,fuel

assert run([("tick",),("emit","normal")],2,True,1)==("OK",["normal"],0)
assert run([("tick",),("emit","normal")],1,True,1)==("Fuel",[],0)
assert run([("emit","warning")],1,False,1)==("Denied",[],0)
assert run([("emit","normal"),("emit","warning")],2,True,1)==("OutputLimit",["normal"],0)
assert run([("read-file",)],1,True,1)==("BadInstruction",[],0)
assert run([],0,False,0)==("OK",[],0)
```

Kebijakan model mempertahankan event yang sudah dipublikasikan ketika terjadi error berikut. Ini membuat trace failure eksplisit, bukan menjanjikan rollback. Budget didecrement untuk setiap instruction yang dicoba sebelum validasi opcode; instruksi tidak sah mengonsumsi fuel satu pada model ini. Pilihan lain mungkin menolak program sebelum eksekusi; tetapkan dengan jelas.

Resource safety nyata mencakup stack/depth, memory, decoding input, output accumulation, biaya host callback dan concurrency. Test fuel untuk list finite tidak membuktikan untrusted code aman atau termination universal. Threat model harus menyatakan aset, pihak penyerang, kemampuan dan trust boundary. Sandbox produksi memerlukan validasi vertikal, isolasi sistem, audit implementasi, batas memori/CPU, dan kebijakan host yang ditegakkan.

**Landasan pengetahuan.** Klaim keamanan adalah klaim tentang model ancaman yang jelas dan bukti bahwa kontrak akses benar-benar ditegakkan. Fitur bahasa, type checker, atau satu pengujian saja bukan sertifikat keamanan.


## Latihan bertahap (40 soal)

Lima soal per unit. Tulis alasan desain dan kontrak yang dipakai.

1. Apa use case?
2. Mengapa Nusa-Rules tidak memberi API file default?
3. Apa non-goal?
4. Apa metrik praktis usability diagnostic?
5. Apakah fitur lebih banyak otomatis lebih baik?
6. Nusa-Rules add 32766+1. Hasil?
7. 32767+1?
8. Bool true ditambah Int16 1?
9. If false then overflow else 8. Hasil runtime?
10. Apa beda check tipe dua cabang dan eval dua cabang?
11. Desugar unless c then a else b?
12. Unless false then 5 else 8. Hasil?
13. twice(event 3) yang didefinisikan satu evaluasi menghasilkan nilai/trace?
14. Mengapa e+e salah sebagai twice jika e berefek?
15. Apa hygiene?
16. Kapan library lebih cocok daripada tambah syntax?
17. Apa reification?
18. Apa risiko reflection penuh pada DSL terbatas?
19. Apa expression problem trade-off?
20. Apakah AST sebagai data otomatis izin menjalankannya?
21. Apa effect?
22. Garbage collector selalu menutup socket tepat waktu?
23. Apa lifetime reference?
24. Lifetime annotation memperpanjang resource mati?
25. Sebutkan tiga kontrak FFI.
26. Apa source compatibility?
27. Apa semantic compatibility?
28. Int16 add checked diubah saturating. Source kompatibel, semantik?
29. Keyword baru rule menabrak identifier lama. Risiko?
30. Apa fungsi version pin pada corpus lama?
31. Apa determinism?
32. Nilai sama, trace [A,B] vs [B,A]. Setara jika event observable?
33. Apakah seed tanpa algoritme dan state cukup untuk reproducibility random?
34. Waktu dinding berasal dari mana?
35. Apakah interpreter single-thread membuktikan seluruh concurrency deterministik?
36. Apa capability?
37. Apa least privilege?
38. Fuel=3, empat instruksi sah. Berapa dapat selesai?
39. Apakah fuel steps sama dengan batas wall clock?
40. Apakah sandbox model Python merupakan sandbox produksi?

## Evaluasi (10 soal)

Target 32/40. 1 konsep, 2 analisis/kontrak, 1 jawaban dan batas bukti.

1. Buat tiga kriteria dan dua non-goal DSL aturan yang terbatas.
2. Bandingkan Int16 checked, wrapping dan arbitrary precision untuk 32767+1.
3. Buktikan desugar unless dengan dua nilai Bool dan kondisi error.
4. twice(e) dengan e menghasilkan satu event E dan nilai7. Bandingkan let fresh vs e+e.
5. Kapan extension harus menambah core, bukan sugar?
6. Desain FFI yang menerima buffer pinjaman dan mengembalikan error.
7. V2 menambah saturating_add tanpa mengubah add. Apa yang harus diuji untuk compatibility?
8. Nilai hasil sama, evaluator menghabiskan 3 vs 5 step, budget 4. Apakah keduanya setara?
9. Nusa model fuel2, emit normal lalu emit warning, max output1. Hasil?
10. Mengapa memory-safe core/VM tidak membuktikan embedding aman?

## Solusi latihan

1. Kebutuhan/cara penggunaan yang ingin dipenuhi.
2. Domain aturan tidak membutuhkannya; mengurangi authority.
3. Hal yang sengaja di luar ruang lingkup.
4. Contoh waktu pengguna menemukan dan memperbaiki error; perlu ukur.
5. Tidak, trade-off terhadap kebutuhan.
6. 32767.
7. Overflow.
8. Type error.
9. 8, cabang then tidak dievaluasi; diasumsikan statically valid.
10. Checker menganalisis potensi tipe; evaluator menjalankan cabang terpilih.
11. if c then b else a.
12. 5.
13. 6, satu event.
14. Evaluasi dua kali mengubah trace.
15. Menjaga binding agar ekspansi tidak mengalami capture tak sengaja.
16. Jika core sudah dapat menyatakan perilaku dan fitur bisa dikemas sebagai fungsi.
17. Aspek implisit dijadikan objek/nilai yang dapat diproses.
18. Meningkatkan authority/ketidakpastian analisis dan kebocoran representasi.
19. Mempermudah tambah variasi data vs tambah operasi tanpa mengubah banyak kode.
20. Tidak.
21. Konsekuensi seperti mutasi, I/O, exception, control transfer selain nilai.
22. Tidak, resource eksternal perlu kontrak pelepasan.
23. Rentang ketika reference sah digunakan.
24. Tidak, menyatakan hubungan validitas.
25. ABI/layout, ownership/lifetime, encoding/error/threading.
26. Source lama tetap diterima.
27. Perilaku program lama yang dijanjikan tetap sama.
28. Tidak pada overflow.
29. Source break, mitigasi contextual keyword/edition/migrasi.
30. Mengikat aturan dan observasi yang diharapkan.
31. Perilaku relevan ditentukan oleh input/state/model yang sama.
32. Tidak.
33. Tidak.
34. Lingkungan; masukkan eksplisit bila perlu reproducible.
35. Tidak.
36. Hak/kemampuan yang diberikan eksplisit.
37. Hanya memberikan authority yang dibutuhkan.
38. Tiga, keempat ditolak.
39. Tidak; biaya langkah/host bisa berbeda.
40. Tidak, hanya fixture dengan state lokal.

## Solusi evaluasi

1. Contoh deterministic trace, diagnostics jelas, fuel/capability enforced; non-goal native arbitrary pointers dan full filesystem/network. Sesuaikan domain.
2. Checked Overflow; wrap signed 16-bit menjadi −32768; arbitrary precision 32768. Ini tiga kontrak berbeda.
3. true memilih b, false memilih a, error condition propagasi sebelum branch; sama dengan if c then b else a.
4. Keduanya nilai14 pada model, let fresh trace [E], e+e [E,E]. Hanya bentuk let mempertahankan evaluasi sekali.
5. Jika perilaku baru tidak dapat diekspresikan preserving nilai/efek/error dengan konstruk core yang tersedia, misal perlu scheduler/model state baru.
6. Nyatakan encoding/length/bounds, lifetime hingga panggilan selesai, ownership/free oleh siapa, tidak retain tanpa kontrak, error/exception crossing, ABI.
7. Corpus v1 hasil/error/effects tetap; keyword/operator baru tidak merusak source lama; test fitur v2 dan version resolution.
8. Tidak menurut observasi resource model, satu sukses dan satu kehabisan fuel.
9. OutputLimit, trace [normal], fuel0; hasil mengikuti kebijakan attempt mengonsumsi fuel.
10. Capability/host function, resource bounds, implementation bug dan side channel perlu threat model, enforcement serta audit sendiri.

## Kredit dan batas sumber

- K44 Robert Nystrom, Crafting Interpreters author source [A Map of the Territory](https://github.com/munificent/craftinginterpreters/blob/master/book/a-map-of-the-territory.md), blob 038145ad98ff63036cd3c613e73bc76c4715b3ca, bahasa vs implementasi; [Evaluating Expressions](https://github.com/munificent/craftinginterpreters/blob/master/book/evaluating-expressions.md), blob 5970150c08d94f8be9ee4bcd9ad96df44d8ea05a untuk keputusan representasi nilai/evaluasi.
- K45 Shriram Krishnamurthi [PLAI v3.2.5 (2025-07-14)](https://www.plai.org/3/5/plai-v325.pdf), pp.38–45 (design space conditionals, host-language choices); pp.70–82 (desugaring/macro hygiene); pp.96–97 (extensibility/member name); pp.141–142 (runtime checks, safety, cost). Konsep dipakai dengan contoh dan test asli, tanpa reproduksi narasi/kode sumber.
- K46 [OCaml 5.3 manual: Effect handlers](https://ocaml.org/manual/5.3/effects.html), sumber primer contoh efek dan batas effect safety; tidak mengklaim implementasi handler OCaml.
- Tambahan primer resmi [Rust Book §4.1 Ownership](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html), [§10.3 Lifetimes](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html), pembanding pilihan lifetime. [WebAssembly Core specification introduction](https://webassembly.github.io/spec/core/intro/introduction.html) (host imports, embedding policy dan batas keamanan), pembanding capability; tidak mengklaim audit seluruh standar, runtime/policy atau keamanan Wasm.

Nusa-Rules adalah rancangan pedagogis original. Fixture Python menguji subset sempit, tidak membuktikan bahasa lengkap, runtime sandbox, compatibility seluruh ekosistem, performance atau keamanan produksi. Tidak mengakses resource eksternal.
