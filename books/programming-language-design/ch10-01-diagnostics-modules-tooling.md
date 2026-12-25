# Bab 10.1 A — Diagnosis, modul dan pengalaman memakai bahasa

Sebuah bahasa tidak cukup hanya dapat menjalankan program yang benar. Ketika pengguna salah mengetik, memecah program ke beberapa file, atau menjalankannya secara interaktif, bahasa harus memberikan aturan yang bisa dipahami dan diuji.

Di sini kita merancang perilaku yang terlihat oleh programmer. Detail algoritme lexer dan parser telah dibahas dalam teori compiler; fokus kita sekarang adalah kontrak bahasa, kegagalan, organisasi program, dan pengalaman penggunaan.

## PLD10.01 — Diagnosis leksikal, sintaksis, semantik dan runtime

*Diagnosis* berasal dari gagasan membedakan atau mengenali keadaan melalui pemeriksaan. Dalam bahasa pemrograman, diagnostic membantu pengguna mengetahui aturan mana yang tidak terpenuhi, di mana, dan apa yang dapat dilakukan.

Misalkan bahasa belajar Nusa menetapkan identifier huruf ASCII kecil diikuti huruf/digit, pernyataan let dan emit, nilai integer dan boolean, serta operasi tambah khusus integer. Ini bukan Lox, Python, atau JavaScript; aturannya ditulis sendiri.

| Kategori | Input contoh Nusa | Penyebab |
| --- | --- | --- |
| Leksikal | let @ = 3; | @ bukan token sah menurut aturan ini |
| Sintaksis | let x = ; | Setelah "=" harus ada ekspresi |
| Semantik statis | emit y; tanpa deklarasi y | Nama belum tersedia menurut kontrak scope |
| Runtime | emit 8 / 0; | Pembagian nol pada input aktual ditolak |

*Leksikal* berkaitan dengan kata atau token. *Sintaksis* berkaitan dengan susunan yang diizinkan. *Semantik* berkaitan dengan makna. *Runtime* adalah saat eksekusi. Satu bahasa dapat memilih mendeteksi kasus tertentu lebih awal atau lebih akhir; kategori bergantung aturan bahasa, bukan hanya bentuk pesan.

Misalkan tipe x diketahui integer secara statis. Pada x+"hi", checker dapat menolak sebelum eksekusi jika operasi tambah tidak menerima string. Pada bahasa dinamis, tipe aktual baru diperiksa ketika operasi dijalankan. Keduanya sah sebagai desain berbeda; pengguna harus mengetahui kontraknya.

Diagnostic ideal memiliki minimal kode stabil, tahap, tingkat keparahan, lokasi utama, dan pesan pendek. Misal:

```text
E_NAME_UNBOUND [static]
file.nusa:2:6
Nama "y" belum terikat.
Bila yang dimaksud nama "x", periksa deklarasi pada baris 1.
```

Jangan menyatakan tebakan perbaikan sebagai kepastian. Pesan utama harus membedakan kesalahan user, keterbatasan implementasi, dan bug internal. Stack trace internal dapat berguna untuk pengembang interpreter, tetapi bukan pengganti lokasi/konteks source bagi pengguna bahasa.

Warning bukan error yang selalu membuat program ditolak. Desain juga perlu menyatakan status exit, apakah warning-as-error merupakan opsi, dan apakah satu error menghentikan seluruh program. Pemisahan pelaporan dari deteksi memudahkan CLI, editor, dan test mengakses diagnosis yang sama.

**Landasan pengetahuan.** Diagnosis yang benar menautkan pesan pada aturan semantik yang dilanggar, bukan tebakan berdasarkan satu implementasi. Perbedaan kapan error diperiksa adalah bagian dari spesifikasi.

## PLD10.02 — Source span dan provenance diagnostic

*Span* berarti rentang. Source span menunjuk potongan source, biasanya dengan file/identitas dokumen serta offset awal dan akhir. Kita pilih interval setengah terbuka [start,end): start termasuk, end tidak.

Misal source:

```text
let x = 12;
```

Dengan offset berbasis nol untuk karakter ASCII, "x" membentang [4,5), "12" membentang [8,10). Panjang token terakhir dua. Source span yang menyertakan akhir eksklusif memudahkan slicing dan representasi posisi kosong, misalnya token yang diharapkan hilang.

Satuan offset harus dinyatakan. UTF-8 offset byte tidak sama dengan indeks skalar Unicode atau unit UTF-16. Pada source a-é, skalar é pada indeks 2, tetapi memerlukan dua byte UTF-8, sehingga span byte [2,4). Jika sebelum é ada karakter tambahan yang multibyte, offset byte semakin berbeda. Kolom yang dilihat pengguna juga dapat dipengaruhi tab, combining marks dan lebar font.

Jangan memakai jumlah byte sebagai kolom tampilan tanpa konversi. Editor yang memakai posisi UTF-16, misalnya, membutuhkan adaptasi eksplisit. Desain model berikut memakai offset byte UTF-8, lalu mengembalikan posisi baris/kolom skalar satu-based untuk boundary yang sah. Ia tidak mengukur piksel atau grapheme.

<!-- python-test: pld10-source-span -->
```python
def position(text, offset):
    raw = text.encode("utf-8")
    if not 0 <= offset <= len(raw):
        raise ValueError("offset out of range")
    prefix = raw[:offset].decode("utf-8")  # strict, rejects middle bytes
    line = prefix.count("\n") + 1
    column = len(prefix.rsplit("\n",1)[-1]) + 1
    return line, column

sample = "a\u00e9\nx"
assert position(sample,0)==(1,1)
assert position(sample,1)==(1,2)
assert position(sample,3)==(1,3)
assert position(sample,4)==(2,1)
assert position(sample,5)==(2,2)
for bad in (-1,2,6):
    try:
        position(sample,bad)
    except (ValueError,UnicodeDecodeError):
        pass
    else:
        raise AssertionError("invalid boundary accepted")
```

Spans harus mengikuti node AST, termasuk node yang dihasilkan dari desugaring. *Provenance* berarti asal-usul. Jika expresi surface diubah menjadi core yang lebih panjang, error pada node core harus tetap dapat ditautkan ke source asal. Satu node hasil sintesis mungkin memiliki lokasi virtual dan jejak macro expansion, bukan lokasi literal yang pernah ditulis.

Primary span menandai lokasi gejala utama; secondary span dapat menandai deklarasi atau alasan lain. Misalnya kesalahan re-deklarasi dapat menunjuk deklarasi kedua dan menyertakan span deklarasi pertama. Catat source revision ketika file dapat berubah setelah diagnostic dibuat.

**Landasan pengetahuan.** Lokasi yang ditampilkan adalah hasil pemetaan melalui unit posisi tertentu. Test posisi Unicode, EOF dan source berubah; jangan menyimpulkan byte offset sama dengan kolom visual.

## PLD10.03 — Recovery dan pengendalian diagnostic cascade

*Recovery* berarti memulihkan kemampuan menganalisis setelah kesalahan. Dalam bahasa, recovery dapat memungkinkan pengguna melihat lebih dari satu diagnostic pada satu run. Ini berbeda dari mengizinkan program salah dieksekusi.

Misal Nusa terdiri dari pernyataan yang ditutup semicolon. Input:

```text
let x = ;
emit 4;
let y = ;
emit 6;
```

Jika parser melaporkan error pada pernyataan pertama dan melanjutkan dari batas pernyataan, ia dapat mengenali emit 4 dan menemukan kesalahan let y. Tetapi interpreter tidak boleh menjalankan program lengkap yang dinyatakan tidak sah hanya karena recovery menemukan beberapa statement valid.

Salah satu pendekatan ialah panic-mode recovery: hentikan pemrosesan konstruksi yang rusak dan cari titik sinkronisasi seperti semicolon atau keyword awal pernyataan. Ini teknik terbatas; jika ada semicolon di dalam string atau struktur bersarang, jangan memakai pencarian karakter mentah sembarang. Gunakan token dan konteks grammar.

Cascading diagnostic adalah rantai error palsu atau sekunder akibat satu error awal. Jika deklarasi x gagal dibuat, banyak penggunaan x berikut dapat ikut memicu nama tak dikenal. Desainer perlu membedakan diagnostic root-cause dan efek follow-up, membatasi jumlah spam, serta menjaga invariant progress: recovery tidak boleh berputar terus tanpa mengonsumsi token atau berpindah state.

*Error node* dapat disimpan di AST parsial untuk IDE (integrated development environment). Ia memungkinkan highlighting dan navigasi bagian yang sehat, tetapi evaluator/compiler final harus mengetahui bahwa node tersebut tidak sah untuk eksekusi.

Contoh fixture sederhana memproses urutan token model dengan synchronization pada semicolon. Ia sengaja bukan lexer/parser produksi, tidak memiliki nested/string, dan hanya mendemonstrasikan progress.

<!-- python-test: pld10-recovery-model -->
```python
def recover_statements(tokens):
    pos = 0
    accepted, errors = [], []
    while pos < len(tokens):
        start = pos
        while pos < len(tokens) and tokens[pos] != ";":
            pos += 1
        statement = tokens[start:pos]
        if pos == len(tokens):
            errors.append((start,"missing-semicolon"))
            break
        pos += 1
        if (len(statement)==2 and statement[0]=="emit"
                and statement[1].isascii() and statement[1].isdigit()):
            accepted.append(int(statement[1]))
        else:
            errors.append((start,"bad-statement"))
        assert pos > start
    return accepted, errors

xs = ["emit",";","emit","4",";","let",";","emit","6",";"]
assert recover_statements(xs)==([4,6],[(0,"bad-statement"),(5,"bad-statement")])
assert recover_statements(["emit","9"]) == ([],[(0,"missing-semicolon")])
assert recover_statements([";",";"]) == ([],[(0,"bad-statement"),(1,"bad-statement")])
assert recover_statements([])==([],[])
```

Daftar accepted hanya node yang dapat dikenali. Jika errors tidak kosong, hasil analisis parsial tidak diberi izin eksekusi. Pemisahan recovery dari run policy adalah keputusan penting.

**Landasan pengetahuan.** Kualitas recovery dievaluasi dengan lokasi dan jumlah kesalahan yang relevan serta progress, bukan dengan memaksakan parse sukses pada semua input.

## PLD10.04 — Module, namespace, export dan import

*Module* adalah satuan organisasi program yang memiliki batas nama dan kontrak. *Namespace* adalah ruang pemetaan nama ke entity. *Export* berarti mengumumkan nama yang boleh digunakan dari luar; *import* berarti memperoleh akses atau binding dari modul lain sesuai aturan.

Module tidak harus sama dengan file. Satu modul dapat disusun dari beberapa file, atau disediakan secara built-in. Desain harus menentukan identitas modul, resolusi nama, versi, dan hubungan package/modul.

Contoh Nusa:

```text
module math;
export twice;
fn twice(x) = x + x;
fn helper(x) = x + 1;
```

```text
module app;
import math as m;
emit m.twice(4);
```

Aturan hipotetis: import m memberi akses ke export math. Jadi m.twice legal, m.helper tidak legal dari app. helper tetap boleh dipakai dalam math. Jika app juga memiliki fungsi twice, qualified name m.twice mencegah benturan.

Import tidak mesti menyalin nilai. Pilihan desain: binding live ke export yang dapat berubah, snapshot nilai saat import, module object, atau simbol yang diselesaikan saat compile/link. Kesetaraan observasi berbeda. Misal modul counter mengubah export count dari 1 ke 2. Import live melihat 2, snapshot tetap 1. Ini pilihan semantik yang harus dinyatakan.

Module design juga perlu menentukan shadowing dan import wildcard. Jika A dan B sama-sama mengekspor reset, import keduanya tanpa kualifikasi dapat menghasilkan ambiguity, error, atau aturan prioritas. Untuk model Nusa, konflik nama eksplisit ditolak kecuali programmer memberi alias berbeda.

Lox dalam Crafting Interpreters memberikan lexical scope dan global/local name rules, tetapi bukan contoh modul Nusa. Sebagai desain pembanding yang konkret, Python 3.14 memisahkan pencarian module, loading, dan name binding; package dapat memiliki submodule dan namespace. Jangan mengasumsikan aturan export/private Python identik dengan model Nusa.

**Landasan pengetahuan.** Module boundary ditentukan spesifikasi akses, bukan hanya folder. Test nama sama dari modul berbeda, export tak dikenal, import tidak ditemukan, dan perubahan state sesuai kebijakan live/snapshot.

## PLD10.05 — Inisialisasi modul, dependence graph dan siklus

*Initialization* berarti membentuk state awal yang memenuhi kontrak. Import dapat memerlukan module siap, bukan sekadar nama ditemukan. Jika modul menjalankan kode pada initialization, urutan efek menjadi bagian semantik.

Misal Dashboard mengimpor Format dan Format mengimpor Locale. Dengan aturan inisialisasi dependency dahulu, urutan legal ialah Locale, Format, Dashboard. Jika Logger independen dari semuanya, beberapa urutan mungkin sama-sama legal; bila efek observable bergantung urutan, spesifikasi harus menetapkan prioritas deterministik atau membolehkan variasi.

Siklus terjadi bila A memerlukan B dan B memerlukan A. Tidak semua siklus graph impor harus dilarang universal. Beberapa desain mengizinkan deklarasi fungsi mutual recursion dengan memisahkan fase deklarasi dan eksekusi initializer. Akses nilai yang belum terinisialisasi perlu aturan tersendiri.

Model kecil ini memilih aturan ketat: tolak semua siklus eager-dependency dan referensi modul tidak dikenal; hitung rencana topologis sebelum melakukan efek. Tidak ada aktivitas eksternal, hanya list nama modul.

<!-- python-test: pld10-module-order -->
```python
def init_plan(deps, roots):
    state, out = {}, []
    def visit(m):
        if m not in deps:
            raise ValueError("unknown-module:"+m)
        if state.get(m)=="active":
            raise ValueError("cycle:"+m)
        if state.get(m)=="done":
            return
        state[m]="active"
        for d in deps[m]:
            visit(d)
        state[m]="done"
        out.append(m)
    for r in roots:
        visit(r)
    return out

graph = {"locale": [], "format":["locale"],
         "app":["format","locale"], "logger":[]}
assert init_plan(graph,["app","logger"]) == ["locale","format","app","logger"]
assert init_plan(graph,["app","format"]) == ["locale","format","app"]
for g, expected in [
    ({"a":["b"],"b":["a"]},"cycle:a"),
    ({"a":["missing"]},"unknown-module:missing"),
    ({"a":["a"]},"cycle:a")
]:
    try:
        init_plan(g,["a"])
    except ValueError as exc:
        assert str(exc)==expected
    else:
        raise AssertionError("invalid graph accepted")
```

Model memakai state active ketika node sedang dikunjungi, done ketika dependensi selesai. Edge menuju active berarti cycle pada DFS model. Hasil rencana bebas duplikasi. Ia tidak memodelkan actual runtime initializer atau rollback efek; setelah rencana disahkan, eksekutor terpisah harus menangani gagal sebagian.

Python 3.14 mengambil pilihan berbeda: module object dipasang pada sys.modules sebelum kode module dieksekusi, sehingga impor rekursif tidak mesti mengakibatkan pemuatan tak berbatas. Namun module object yang ada belum berarti semua export atau atribut telah tersedia. Jika loading gagal, aturan cache Python menghapus modul yang gagal, sementara modul lain yang telah berhasil dimuat dapat tetap ada. Inilah contoh mengapa kontrak initialization dan error penting.

Untuk model Nusa, tentukan state unloaded, initializing, ready, failed. Apakah import berikut mencoba ulang failed? Apakah failure disimpan? Bolehkah pengguna melihat partial state? Kita pilih hanya ready boleh dipublikasikan ke pengguna; saat initializer gagal, laporkan failure. Jika initializer sebelumnya sudah melakukan efek eksternal, menyembunyikan modul tidak berarti efek berhasil dirollback.

**Landasan pengetahuan.** Graph order membuktikan urutan dependency pada model eager-DAG. Perilaku module nyata juga bergantung side effect, binding, concurrency, caching dan kontrak initialization.

## PLD10.06 — Interface contract dan batas abstraksi

Interface adalah bentuk interaksi yang dijanjikan suatu komponen. Contract adalah aturan pemanggil dan penyedia: tipe arity argumen, nilai hasil, kondisi awal (precondition), kondisi akhir (postcondition), error dan efek.

Misal modul Pool menyediakan:

```text
new(capacity) -> Pool
put(pool, item) -> Result
take(pool) -> Result
size(pool) -> Int
```

Kontrak: kapasitas bilangan positif; put pada pool penuh mengembalikan error Full tanpa mutasi; take pada pool kosong mengembalikan Empty tanpa mutasi; size antara 0 dan capacity. Programmer tidak perlu tahu penyimpanan memakai array, linked list atau ring.

Invariant adalah kondisi yang harus benar pada batas operasi; untuk Pool:

```math
0\le \operatorname{size}(p)\le \operatorname{capacity}(p)
```

Dua implementasi yang mengembalikan tipe sama belum tentu kompatibel. Jika versi pertama take mempertahankan FIFO sementara versi kedua LIFO, perubahan hasil melanggar contract walaupun signatures identik.

Abstract type memisahkan jenis/operasi yang terlihat dari representasi konkret yang disembunyikan. Jika programmer luar boleh menciptakan keadaan internal sembarang, invariant tidak terjamin. Pengekangan akses module mendukung representational independence (independensi representasi), tetapi tidak otomatis membuktikan semua efek observable identik.

Interface juga dapat menyatakan efek: pure function tidak mengubah state yang dapat diamati; fungsi allocation dapat gagal; fungsi yang meminjam resource memiliki batas lifetime. Contract dinamis dapat diperiksa saat runtime, contract statis melalui type/proof tertentu, dan sebagian aturan hanya teruji/didokumentasikan.

**Landasan pengetahuan.** Signature bukan seluruh semantik. Perubahan implementasi sah terhadap client hanya apabila operasi dan observasi yang dijanjikan tetap berlaku pada domain precondition.

## PLD10.07 — REPL, batch execution dan parity

REPL berarti read-eval-print loop: baca program kecil dari pengguna, evaluasi, tampilkan hasil, ulangi. *Batch* adalah memproses unit program sebagai satu pekerjaan. Parity berarti kesesuaian perilaku yang memang diharapkan di antara mode.

REPL sering mempertahankan environment antarsubmission, misalnya let x=3 pada input pertama, emit x pada berikutnya. Batch memulai dengan state awal sesuai kontrak file/program. Maka mode berbeda dapat memiliki lifetime context berbeda, tanpa berarti evaluator memiliki aturan aritmetika berbeda.

Contoh kontrak Nusa: mode batch melakukan analisis statis seluruh program sebelum eksekusi. REPL melakukan analisis per submission, dan menyimpan deklarasi dari submission sukses sebelumnya. Jika ada error statis, submission itu tidak berjalan. Jika runtime error setelah sebagian efek yang diizinkan, kebijakan error harus jelas: rollback state internal atau mempertahankan efek yang sudah terjadi. Tidak boleh menjanjikan atomicity bila ada I/O yang tidak dapat dibatalkan.

REPL juga butuh membedakan input tidak lengkap dari input invalid. Ekspresi dengan tanda kurung belum ditutup mungkin memerlukan baris lanjutan, bukan error segera. Jika EOF nyata tercapai, input tidak lengkap dapat dilaporkan. Prompt/result rendering bukan bagian semantik nilai, kecuali bahasa menjanjikan output tertentu.

Mode interaktif dapat mengizinkan redeclaration untuk kenyamanan, sementara batch menolaknya, atau keduanya mengikuti aturan sama. Pilihan harus terdokumentasi; parity berarti perilaku sama pada input yang seharusnya setara menurut kontrak, bukan semua output terminal identik.

Fixture berbasis AST model berikut membandingkan satu batch valid terhadap tiga submission REPL dengan environment yang sama. Tidak ada parsing, I/O, atau module sungguhan. Satu statement let memasukkan nilai integer; emit mengeluarkan nilai nama. Error tidak mengubah state statement.

<!-- python-test: pld10-repl-parity -->
```python
class Session:
    def __init__(self):
        self.env, self.output = {}, []
    def submit(self, stmt):
        op = stmt[0]
        if op=="let":
            _,name,value = stmt
            if name in self.env or type(value) is not int:
                raise ValueError("bad-binding")
            self.env[name] = value
        elif op=="emit":
            _,name = stmt
            if name not in self.env:
                raise ValueError("unbound")
            self.output.append(self.env[name])
        else:
            raise ValueError("bad-statement")

program = [("let","x",5),("let","y",8),("emit","x"),("emit","y")]
batch = Session()
for stmt in program:
    batch.submit(stmt)
repl = Session()
for part in (program[:1],program[1:3],program[3:]):
    for stmt in part:
        repl.submit(stmt)
assert repl.env==batch.env=={"x":5,"y":8}
assert repl.output==batch.output==[5,8]
before = (dict(repl.env),list(repl.output))
try:
    repl.submit(("emit","absent"))
except ValueError as exc:
    assert str(exc)=="unbound"
else:
    raise AssertionError("error not reported")
assert (repl.env,repl.output)==before
```

Fixture hanya menyamakan urutan statement sukses; tidak mengimplementasikan analisis statis seluruh batch atau atomicity satu submission multi-statement. Pada interpreter produksi, test terpisah perlu menguji difference yang disengaja tersebut.

Crafting Interpreters mendemonstrasikan pemisahan run-file dan run-prompt; interpreter dapat mempertahankan state interaktif, dan penanda kesalahan perlu ditangani untuk input berikut. Kita tidak mengadopsi kode atau status exit Lox secara langsung.

**Landasan pengetahuan.** Parity adalah properti pada scope, state awal dan input yang dinyatakan. Jangan membandingkan REPL yang telah berisi binding dengan batch baru tanpa menyebut perbedaan environment.

## PLD10.08 — Strategi pengujian semantik dan tooling

Testing semantik menguji arti program, bukan hanya struktur token atau AST. Tooling adalah alat bantu programmer: formatter, editor diagnostic, debugger, REPL, documentation generator atau test runner. Semua perlu konsisten dengan kontrak bahasa.

Mulai dengan conformance cases kecil: satu kasus per aturan, satu kasus batas, dan satu kontra contoh. Jika kondisi if wajib boolean, test true, false, dan integer sebagai kondisi yang salah. Jika evaluasi short-circuit, test cabang yang tidak boleh dijalankan dengan efek yang dapat diamati pada model.

Beberapa tipe test:

- Golden semantic test: input dengan nilai, urutan efek atau error yang diharapkan secara independen.
- Negative test: program invalid ditolak dengan tahap/kode diagnostic yang tepat.
- Differential test: evaluator referensi dan implementasi lain dibandingkan pada program yang mengikuti aturan. Hati-hati: kedua implementasi dapat memiliki bug sama.
- Metamorphic test: transformasi program yang terbukti mempertahankan semantik harus memberi hasil sesuai, misal alpha-renaming variabel lokal dengan nama fresh.
- Stateful test: rangkaian import, redeclaration atau REPL untuk memeriksa perubahan state.
- Resource-bound test: memastikan batas yang dijanjikan dilaporkan secara terstruktur, bukan hang atau error host yang bocor.

Formatter sebaiknya memenuhi roundtrip parse pada program valid: parse(render(AST)) menghasilkan representasi ekuivalen yang sesuai aturan. Komentar, macro, literal formatting atau layout-sensitive grammar membutuhkan kontrak tambahan; jangan membuang perbedaan yang bermakna.

Debugger memerlukan mapping source span ke keadaan eksekusi. IDE dapat tetap bekerja pada AST parsial, tetapi hasil semantic analysis harus menandai bagian yang tidak diketahui atau stale. Jika versi source berubah, diagnostic lama tidak boleh disajikan sebagai fakta versi baru.

Untuk reporting, simpan nama tes, versi spesifikasi/implementasi, mode, source, expected result dan actual. Regression test yang gagal sebelumnya dan lulus setelah fix memberi bukti terarah. Test finite tidak membuktikan seluruh bahasa benar; proof terhadap subset formal dan audit specification diperlukan bila tuntutan keandalan lebih tinggi.

**Landasan pengetahuan.** Test adalah pertanyaan yang dapat diulang tentang kontrak tertentu. Jangan menyamakan "tool berjalan" dengan "semantik benar". Evaluasi pengguna juga penting: pesan error tepat secara formal tetapi terlalu kabur bagi pemula masih dapat memerlukan perbaikan desain.


## Latihan bertahap (40 soal)

Lima soal per unit. Nyatakan desain yang berlaku pada contoh, bukan aturan universal semua bahasa.

1. Karakter @ dilarang lexer Nusa. Tahap error?
2. let x=; melanggar aturan apa?
3. Nama y tidak terikat pada model statis. Tahap?
4. Pembagian nol diketahui saat menjalankan input. Tahap?
5. Apa beda warning dan error?
6. Source 'let x = 12;' span x berbasis nol?
7. Span 12 pada source yang sama?
8. Apa arti [3,3)?
9. Pada 'aé', offset byte é?
10. Apakah byte offset selalu kolom tampilan?
11. Apa tujuan recovery?
12. Apakah recovery berarti program invalid boleh otomatis dijalankan?
13. Apa risiko mencari semicolon sebagai karakter mentah?
14. Apa invariant progress?
15. Apa cascade diagnostic?
16. Apa namespace?
17. Apakah module harus satu file?
18. Nusa math export twice tetapi tidak helper. app boleh m.helper?
19. Dua modul export reset. Bagaimana menghindari konflik?
20. Counter berubah 1→2. Live binding melihat apa, snapshot apa?
21. app depends format, format depends locale. Urutan?
22. A depends B, B depends A. Model eager ketat?
23. Bagaimana DFS membedakan active dan done?
24. Apa tujuan cache module sebelum init dalam Python?
25. Apakah module gagal dapat merollback semua efek dengan hapus cache?
26. Apa precondition?
27. Apa postcondition?
28. Pool FIFO diganti LIFO tanpa perubahan signature. Kompatibel?
29. Pool capacity4 size3. Put sah menambah jadi?
30. Apa abstract type?
31. Kepanjangan REPL?
32. Mengapa REPL dapat emit nama yang didefinisikan input sebelumnya?
33. Apakah batch fresh sama state REPL yang lama?
34. Input '(' belum ditutup. REPL dapat melakukan apa?
35. Apa parity yang benar?
36. Apa golden semantic test?
37. Apa negative test?
38. Apa metamorphic test?
39. Dua evaluator salah dengan cara sama. Differential test pasti deteksi?
40. Apakah parse/render roundtrip selalu menjaga komentar/whitespace bermakna?

## Evaluasi (10 soal)

Target 32/40; 1 konsep, 2 penjelasan/metode, 1 batas/hasil setiap soal.

1. Desain diagnostic re-deklarasi x dengan dua deklarasi. Field penting?
2. Hitung posisi skalar dan byte untuk é pada 'aé\nx'.
3. Input model emit ; emit 4; let ; emit 6;. Apa recovery hasil dan boleh eksekusi?
4. Nusa math private helper, app import math as m. Jelaskan m.twice vs m.helper.
5. Graph a→b,c; b→d; c→d; d kosong. Dengan daftar dep [b,c], urutan DFS?
6. Modul A dan B saling merujuk fungsi tapi tidak membaca initializer nilai. Apakah harus dilarang universal?
7. Interface pool mengembalikan Error Full saat penuh tanpa mutasi. Uji negative?
8. REPL error pada submission setelah efek I/O. Bolehkah menjanjikan rollback?
9. Strategi semantic test short-circuit if/and?
10. Formatter mengubah nama lokal tanpa memperhitungkan binding dan menyebabkan capture. Apa bukti kesalahan?

## Solusi latihan

1. Leksikal.
2. Sintaks, ekspresi hilang.
3. Semantik statis.
4. Runtime.
5. Warning tidak otomatis menolak program; error mengikuti kebijakan penolakan.
6. [4,5).
7. [8,10).
8. Rentang kosong pada posisi 3.
9. [1,3).
10. Tidak, Unicode/tab/font dan unit posisi berbeda.
11. Menganalisis bagian lain setelah error.
12. Tidak.
13. Dapat berada di string atau konstruksi bersarang.
14. Recovery harus mengonsumsi input atau berpindah state, tidak loop tanpa perubahan.
15. Error sekunder/beruntun akibat root-cause sebelumnya.
16. Pemetaan nama dalam lingkup.
17. Tidak selalu.
18. Tidak menurut kontrak.
19. Qualified name/alias berbeda.
20. 2 dan 1 menurut model.
21. locale, format, app.
22. Tolak cycle.
23. Active ada di jalur saat ini; done sudah selesai semua dependency.
24. Menghindari recursion loading tak berbatas/reload duplikat; object dapat belum siap.
25. Tidak.
26. Syarat sebelum operasi.
27. Syarat sesudah operasi sesuai kontrak.
28. Tidak jika FIFO dijanjikan.
29. 4.
30. Tipe/operasi publik dengan representasi tersembunyi.
31. Read-eval-print loop.
32. Environment dapat dipertahankan antarsubmission.
33. Tidak.
34. Meminta input lanjutan sesuai grammar.
35. Sama semantik untuk program/state awal yang dipersamakan menurut kontrak.
36. Bandingkan hasil/efek/error dengan acuan independen.
37. Input salah ditolak sesuai kontrak.
38. Transformasi semantik-preserving dibandingkan hasilnya.
39. Tidak.
40. Tidak tanpa kontrak yang juga menjaga unsur tersebut.

## Solusi evaluasi

1. Kode/tahap static, primary span deklarasi kedua, secondary span pertama, pesan dan severity; jangan tebakan solusi dianggap benar.
2. é skalar index1, byte span [1,3); baris1 kolom2. Byte2 tengah UTF-8 bukan boundary.
3. Node emit4,emit6; dua diagnostic bad-statement. Tidak menjalankan program invalid.
4. twice publik dan helper tidak diekspor; hanya yang pertama diizinkan dari app.
5. d,b,c,a; d sekali.
6. Tidak; desain dapat memisahkan deklarasi dan init. Model ketat menolak siklus eager, bahasa lain dapat mengizinkan dengan kontrak.
7. Buat pool cap1, isi satu, put kedua -> Full; size dan item tetap.
8. Tidak tanpa mekanisme rollback nyata; dokumentasikan efek yang sudah terjadi dan state.
9. Cabang yang tidak dipilih berisi operasi yang akan error/efek teramati; pastikan tidak terjadi, serta branch terpilih memberi hasil benar.
10. Test equivalence AST/binding atau evaluasi sebelum-sesudah; alpha-renaming hanya sah apabila nama fresh dan menghindari capture.

## Kredit dan batas sumber

- K44 Robert Nystrom, Crafting Interpreters, author source [Scanning](https://github.com/munificent/craftinginterpreters/blob/master/book/scanning.md), [Parsing Expressions](https://github.com/munificent/craftinginterpreters/blob/master/book/parsing-expressions.md), [Evaluating Expressions](https://github.com/munificent/craftinginterpreters/blob/master/book/evaluating-expressions.md), [Resolving and Binding](https://github.com/munificent/craftinginterpreters/blob/master/book/resolving-and-binding.md). Actual blobs masing-masing 8fb9418ca82e32d19f7b13bd6dab5c95ecd45b71, e895372cacc88d0158d6f5f254c579d20b394c0b, 5970150c08d94f8be9ee4bcd9ad96df44d8ea05a, a663c38aad0796d0daa9841eb175d3d014c6dd4c. Materi diagnostic, panic recovery, semantic binding, REPL; tidak mengatribusikan module system Nusa pada Lox.
- K45 Shriram Krishnamurthi, [PLAI v3.2.5 (2025-07-14)](https://www.plai.org/3/5/plai-v325.pdf), pp.26–29 (source metadata dan evaluator testing), pp.117–118 (failed judgments/diagnostic semantik). Sumber CC BY-NC-SA; tidak mereproduksi prosa/kode sumber, contoh dan soal original.
- K46 Robert Harper, [PFPL Supplement: Types for Program Modules](https://www.cs.cmu.edu/~rwh/pfpl/supplements/modules.pdf), pp.1–3 fragments tersedia pada indeks publik penulis: pemisahan interface/implementation, abstract types dan hierarchy. PDF lengkap tidak dapat dibuka melalui pembacaan ini; jangan menafsirkan sebagai cakupan seluruh PFPL.
- K47 [Python 3.14 Language Reference §§5.3–5.4](https://docs.python.org/3.14/reference/import.html), pembanding import search, module initialization, cache/cycle failure; tidak menyamakan Python dengan Nusa.

Kode model Python dan seluruh latihan original; gate CI menjalankan fixture yang ditandai. Tidak mengklaim implementasi lengkap lexer/parser, module runtime, editor/IDE, atau seluruh perilaku bahasa nyata.
