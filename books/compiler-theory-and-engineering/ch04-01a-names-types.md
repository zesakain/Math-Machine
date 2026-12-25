# Bab 4.1 A — Dari bentuk program menuju identitas dan tipe

Parser berhasil membaca struktur program, tetapi struktur yang dikenal bukan jaminan makna program valid. Ekspresi penjumlahan mungkin sesuai grammar meski salah satu operand adalah Boolean. Sebuah nama mungkin memenuhi aturan identifier tetapi tidak pernah dideklarasikan.

Semantic analysis memeriksa aturan bahasa yang membutuhkan konteks. Dalam bab ini kita memakai bahasa mini yang didefinisikan sendiri: tipe dasar Int dan Bool, blok bersarang, deklarasi let dengan initializer, assignment legal hanya ke var yang mutable, serta penjumlahan Int dengan Int. Aturan pilihan ini bukan klaim tentang seluruh bahasa C, Python, atau LLVM.

## CTE04.01 — AST, concrete syntax tree dan source span

CST (*concrete syntax tree*) merepresentasikan struktur derivasi grammar, termasuk simbol yang penting bagi tata bahasa, misalnya tanda kurung dan separator. AST (*abstract syntax tree*) merangkum struktur semantik yang diperlukan tahap berikutnya. Abstrak dari Latin *abstrahere*, menarik keluar informasi penting.

Contoh masukan bahasa mini:

```text
let score: Int = (2 + 3) * 4;
```

CST dapat memiliki nonterminal Expr, Term, Factor, token "(" dan ")" serta ";". AST dapat meringkasnya menjadi Let("score",Int,Mul(Add(Int(2),Int(3)),Int(4))). Kurung tidak lagi perlu sebagai simpul tersendiri karena pohon menyatakan pengelompokan yang sebenarnya.

Namun jangan menghapus informasi lokasi. Source span adalah interval lokasi teks yang berkaitan dengan token atau simpul. Konvensi yang baik ialah indeks awal inklusif dan akhir eksklusif, [start,end). Teks pada rentang itu memiliki panjang end-start.

Untuk sumber ASCII "x + true" (tanpa kutip), indeks 0 adalah x, indeks 2 adalah +, dan indeks 4–7 membentuk true. Span x [0,1), true [4,8), ekspresi penuh [0,8). Ketika type checker mendeteksi operand Boolean tidak cocok, ia dapat menunjuk rentang true, bukan seluruh file secara tidak spesifik.

Unit offset harus jelas. Byte offset UTF-8 berbeda dari indeks code point Unicode; editor terkadang memakai unit UTF-16. Jangan menukar representasi tanpa konversi. Simpan juga identitas file. Untuk diagnostic kolom tampilan, tab dan lebar karakter dapat memerlukan kebijakan lain.

AST menyimpan data yang diperlukan lowering. Node deklarasi memiliki identifier, tipe yang dinyatakan, initializer dan span. Node nama yang ditulis pengguna kemudian dapat diberi binding id. Node operasi mempunyai operator dan operand; setelah pemeriksaan, hasil tipe dan konversi semantik direkam.

Ada pilihan menggunakan AST immutable plus side table yang berindeks node ID, atau node dengan field annotation. Keduanya sah jika informasi konsisten. Mutable field memudahkan satu pass mengisi data, tetapi jika AST dibagi atau diperbarui incremental, annotation lama dapat kedaluwarsa. Side table memerlukan identitas node yang stabil untuk revisi yang sesuai. Tidak ada satu desain universal.

**Epistemologi.** CST dan AST adalah representasi, bukan eksekusi. AST yang valid secara grammar belum membuktikan validitas tipe, maksud pengguna, atau termination program.

## CTE04.02 — Symbol table, scope, binding dan shadowing

Symbol table adalah struktur data yang memetakan nama ke deskriptor deklarasi. Deskriptor berisi informasi yang compiler perlukan, misalnya tipe, mutability, lokasi deklarasi, ID unik, level scope, dan nantinya lokasi penyimpanan bila relevan.

*Scope* adalah wilayah program tempat nama tertentu dapat dirujuk. *Binding* adalah hubungan dari identifier occurrence ke deklarasi/entitas. Nama yang sama dapat menjadi binding berbeda pada scope berbeda.

Bahasa mini kita memiliki lexical scope (ditentukan struktur teks, bukan urutan pemanggilan runtime). Aturan:
- deklarasi di suatu blok tidak boleh memakai nama yang sudah dideklarasikan dalam scope blok sama;
- deklarasi di blok dalam boleh menutupi nama luar, disebut shadowing;
- initializer diperiksa dalam scope sebelumnya, sebelum nama baru dideklarasikan;
- keluar dari blok mengakhiri visibilitas binding lokal.

Contoh:

```text
let x: Int = 5;       // x#1
{
    let x: Bool = true; // x#2
    use(x);             // binds x#2
}
use(x);                 // binds x#1
```

Komentar ID bersifat penjelasan, bukan sintaks wajib. Nama x pertama dan kedua berbeda identitas, meski spelling sama. Setelah keluar blok, lookup x kembali ke x#1.

Tabel simbol dengan stack map: push map kosong ketika masuk blok; insert ke map teratas jika nama belum ada pada map itu; lookup mulai dari teratas menuju luar; pop saat keluar. Karena lookup mencari scope terdalam, shadowing bekerja dengan sendirinya.

Jika kedalaman scope d dan setiap lookup hash map memiliki biaya rata-rata konstan dalam kondisi biasa, pencarian naïf mengunjungi paling banyak d map. Worst-case hashing dan desain string interning dapat mengubah biaya. Jangan menjamin O(1) seluruh lookup hanya karena masing-masing map hash table.

Pilihan persistent environment membuat setiap perpanjangan menghasilkan representasi lingkungan baru yang berbagi bagian lama. Ini bermanfaat jika compiler butuh snapshot dan traversal bercabang, tetapi memiliki biaya implementasi. Untuk compiler pertama, stack map sederhana sudah mencukupi.

Scope berbeda dari lifetime. Semantic pass menentukan deklarasi simbolik; storage runtime dan lifetime ditentukan semantik bahasa dan lowering, bukan oleh umur entri dictionary compiler.

## CTE04.03 — Name resolution dan lexical environment

Name resolution (resolusi nama) menemukan deklarasi yang sebenarnya dirujuk oleh penggunaan identifier. Lexical environment adalah kumpulan binding yang tersedia pada posisi program menurut aturan lexical scope.

Untuk bahasa mini, lingkungan $\Gamma$ dapat berupa urutan map. Definisikan lookup dari scope terakhir ke pertama. Jika nama ditemukan, hasil adalah deskriptor pertama. Jika tidak ditemukan, diagnostic undefined name.

Pertimbangkan program:

```text
let count: Int = 2;
{
    let count: Int = count + 1;
    let ready: Bool = true;
}
```

Initializer count dalam scope sebelumnya merujuk binding luar, sesuai aturan yang kita pilih. Setelah initializer benar, buat binding count dalam blok. Bahasa lain dapat memberi aturan berbeda (contoh deklarasi di scope mulai sebelum initializer). Maka tahap resolve harus mengikuti spesifikasi bahasa yang sedang diimplementasikan, bukan kebiasaan dari satu bahasa.

Nama fungsi, tipe dan nilai dapat memiliki name space berbeda atau bersama. Desain bahasa mini menetapkan satu namespace untuk nilai lokal. Jika diperluas dengan function declaration dan tipe nominal, tetapkan aturan visibility, overload, forward declaration dan import secara eksplisit. Untuk fungsi yang mengizinkan mutual recursion, satu pass dapat mengumpulkan semua signature sebelum memeriksa body. Ini berbeda dengan local variable sequential yang dideklarasikan hanya pada posisinya.

Jangan membuat binding global otomatis untuk setiap nama yang tidak ditemukan. Ini menyembunyikan typo dan dapat merusak tipe. Buat diagnostic dengan span penggunaan; jika tersedia, beri saran nama yang mirip, tetapi jangan mengubah program secara diam-diam.

Setelah resolve, node Name dapat menyimpan symbol ID. Downstream tidak perlu mengulangi pencarian berdasarkan teks ketika menggunakan variabel; ia mendapat identitas deklarasi yang unik. Hal ini penting saat ada shadowing. ID internal compiler tidak harus sama dengan alamat runtime atau register target.

Secara induksi pada traversal blok, invarian stack berikut berlaku: stack berisi tepat scope ancestor aktif dan map tertinggi ialah scope sekarang. Push sebelum isi blok, pop setelah selesai bahkan jika diagnostic dibuat. Invarian ini memastikan lookup sesuai struktur scope dan tidak bocor dari blok saudara.

## CTE04.04 — Type checking, typing judgment dan error

Type checking adalah pemeriksaan apakah operasi dan penggunaan nilai memenuhi aturan tipe bahasa. Kita dapat menuliskan aturan matematika sebelum kode.

Typing judgment:

```math
\Gamma\vdash e:T
```

dibaca "dalam lingkungan tipe $\Gamma$, ekspresi e mempunyai tipe T". Tanda $\vdash$ memisahkan asumsi dari kesimpulan, bukan operator runtime.

Literal integer memiliki tipe Int; literal Boolean tipe Bool. Nama x memiliki tipe yang terdapat pada binding hasil resolusi. Aturan tambah bahasa mini:

```math
\frac{\Gamma\vdash e_1:\mathrm{Int}\qquad
      \Gamma\vdash e_2:\mathrm{Int}}
     {\Gamma\vdash \mathrm{Add}(e_1,e_2):\mathrm{Int}}.
```

Bagian atas adalah premis; bagian bawah kesimpulan. Jika salah satu premis tidak dapat diturunkan, aturan ini tidak bisa digunakan. Ini bukan larangan universal terhadap operator + untuk tipe lain; itu pilihan bahasa mini.

Jika $\Gamma=\{n:\mathrm{Int}\}$, ekspresi n+2 dapat diturunkan: lookup n memberi Int, literal 2 memberi Int, aturan Add memberi Int.

Jika $\Gamma=\{ready:\mathrm{Bool}\}$, ready+2 gagal karena tidak ada aturan Add(Bool,Int) dalam bahasa ini. Parser mungkin menerima keduanya.

Statement assignment juga memiliki constraint lain: target harus binding mutable, tipe ekspresi harus cocok atau ada konversi yang sah. Tipe benar saja tidak membolehkan assignment ke let immutable. Untuk call, periksa signature, jumlah argumen, tipe tiap argumen dan return type yang diharapkan. Jika bahasa mempunyai array, periksa indeks tipe integer dan bahwa base adalah array; batas index runtime tidak otomatis terbukti oleh tipe.

Type equivalence dapat nominal atau structural. Nominal berarti identitas deklarasi tipe menentukan kesamaan; structural berarti konstruksi dan bagian tipe yang bersesuaian menentukan kesamaan. Dua record dengan field sama dapat berbeda pada bahasa nominal. Pilih aturan dan representasikan tipe dengan tepat; tidak cukup hanya membandingkan string yang kebetulan mirip.

Checker rekursif mengikuti bentuk AST. Pada Add, periksa kedua anak dengan environment sama; bila keduanya Int, hasil Int. Ini fungsi yang dapat dihubungkan ke aturan inferensi melalui induksi struktur ekspresi:
- basis literal dan nama memakai aturan langsung;
- untuk Add, hipotesis induksi memberikan kebenaran tipe kedua anak; aturan Add menentukan hasil.
Untuk grammar mini tanpa overloading atau inferensi kompleks, langkah ini menunjukkan soundness dan completeness terhadap aturan yang didefinisikan. Tidak membuktikan safety runtime secara universal untuk bahasa besar.

### Contoh uji Python mandiri

Kode berikut hanya checker resolusi nama dan tipe ekspresi mini yang didefinisikan, bukan parser lengkap atau compiler production. Span berupa indeks source ASCII, symbol id numerik berbeda untuk tiap declaration. Test tidak bergantung input luar.

<!-- python-test: cte04-binding-type-check -->
```python
from dataclasses import dataclass

INT, BOOL = "Int", "Bool"

@dataclass(frozen=True)
class Span:
    start: int
    end: int

@dataclass(frozen=True)
class Symbol:
    ident: int
    name: str
    typ: str
    mutable: bool
    span: Span

class SemanticError(Exception):
    pass

class Env:
    def __init__(self):
        self.scopes = [{}]
        self.next_id = 0

    def push(self):
        self.scopes.append({})

    def pop(self):
        if len(self.scopes) == 1:
            raise ValueError("cannot pop root")
        self.scopes.pop()

    def declare(self, name, typ, mutable, span):
        scope = self.scopes[-1]
        if name in scope:
            raise SemanticError(("duplicate", span))
        sym = Symbol(self.next_id, name, typ, mutable, span)
        self.next_id += 1
        scope[name] = sym
        return sym

    def resolve(self, name, span):
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        raise SemanticError(("undefined", span))

@dataclass(frozen=True)
class Lit:
    value: object
    span: Span

@dataclass(frozen=True)
class Name:
    name: str
    span: Span

@dataclass(frozen=True)
class Add:
    left: object
    right: object
    span: Span

def check(expr, env):
    if isinstance(expr, Lit):
        # Python bool subclasses int: use exact type.
        if type(expr.value) is bool:
            return BOOL, None
        if type(expr.value) is int:
            return INT, None
        raise SemanticError(("literal", expr.span))
    if isinstance(expr, Name):
        sym = env.resolve(expr.name, expr.span)
        return sym.typ, sym.ident
    if isinstance(expr, Add):
        lt, _ = check(expr.left, env)
        rt, _ = check(expr.right, env)
        if lt != INT or rt != INT:
            raise SemanticError(("add requires Int", expr.span))
        return INT, None
    raise TypeError("unsupported AST node")

env = Env()
s = Span(0, 1)
outer = env.declare("x", INT, False, s)
assert check(Name("x", s), env) == (INT, outer.ident)
env.push()
inner = env.declare("x", BOOL, False, s)
assert inner.ident != outer.ident
assert check(Name("x", s), env) == (BOOL, inner.ident)
try:
    check(Add(Name("x", s), Lit(2, s), Span(0, 5)), env)
except SemanticError as exc:
    assert exc.args[0][0] == "add requires Int"
else:
    raise AssertionError("Bool + Int was accepted")
env.pop()
assert check(Add(Name("x", s), Lit(2, s), Span(0, 5)), env)[0] == INT
try:
    env.resolve("missing", s)
except SemanticError as exc:
    assert exc.args[0] == ("undefined", s)
else:
    raise AssertionError("unknown name was accepted")
```

Kita tidak menggunakan Python isinstance(value,int) untuk literal karena bool merupakan subclass int pada Python. Bahasa mini menetapkan Int dan Bool berbeda, sehingga implementasi memakai exact type. Diagnostic memakai span ekspresi. Checker ini menguji beberapa kontrak, tetapi belum melakukan recovery multi-error, statement flow, atau lowering.

## Latihan bertahap

1. Apa kepanjangan CST?
2. Apa kepanjangan AST?
3. Mengapa separator grammar bisa dihilangkan dari AST?
4. AST penjumlahan 2 dan perkalian 3*4 berbentuk apa?
5. Pada teks ASCII "a+12", span angka 12 apa?
6. Berapa panjang span [2,5)?
7. Mengapa byte offset UTF-8 berbeda dari indeks karakter?
8. Apa kegunaan source span saat diagnostic?
9. Apakah AST sah secara grammar pasti valid tipe?
10. Mengapa annotation incremental perlu memerhatikan revisi AST?
11. Apa symbol table?
12. Apa binding?
13. Apa shadowing?
14. Apakah lexical scope dipilih berdasarkan caller runtime?
15. Jika x dideklarasikan dua kali dalam scope sama pada mini, apa terjadi?
16. Jika x luar Int dan x dalam Bool, di dalam x bertipe apa?
17. Setelah scope dalam keluar, x kembali bertipe apa?
18. Apa tindakan push saat masuk blok?
19. Apa tindakan pop saat keluar?
20. Lookup harus mulai map mana?
21. Jika nama tidak ditemukan, apakah membuat global baru?
22. Apa bedanya ID binding dengan alamat runtime?
23. Depth scope 4, maksimal berapa map dikunjungi lookup naïf?
24. Mengapa lookup hash map tidak menjamin seluruh pencarian O(1)?
25. Apa maksud initializer diperiksa sebelum deklarasi baru?
26. Pada mini, let x=2 lalu blok let x=x+1; initializer memakai binding mana?
27. Jika bahasa mendukung mutual recursion, pass awal dapat mengumpulkan apa?
28. Apa fungsi name space terpisah?
29. Bacalah $\Gamma\vdash e:T$.
30. Apa premis aturan Add mini?
31. Tipe 3+4?
32. Tipe true+4?
33. Apakah parser pasti menolak true+4?
34. Apa arti structural type equality?
35. Apa arti nominal type equality?
36. Apakah tipe Int pada target dan ekspresi cukup untuk assignment ke let immutable?
37. Sebut tiga hal diperiksa saat call.
38. Apakah indeks bertipe Int membuktikan indeks dalam batas runtime?
39. Mengapa type checker mini memakai exact type untuk bool dan int dalam Python?
40. Apakah checker test sudah merupakan compiler lengkap?

## Pembahasan latihan

**1.** Concrete syntax tree.

**2.** Abstract syntax tree.

**3.** Struktur AST sendiri menyatakan grouping dan operator, sehingga separator yang hanya mengarahkan parser bisa dibuang, dengan informasi span tetap dipertahankan.

**4.** Add(Int(2),Mul(Int(3),Int(4))).

**5.** [2,4), dua karakter.

**6.** $5-2=3$.

**7.** Satu code point dapat dienkode oleh lebih dari satu byte UTF-8.

**8.** Menunjuk bagian teks yang berkaitan dengan error.

**9.** Tidak. Grammar dan aturan semantik berbeda.

**10.** Annotation lama bisa merujuk node atau lingkungan revisi yang berbeda.

**11.** Pemetaan nama ke deskriptor deklarasi/binding.

**12.** Hubungan penggunaan identifier dengan deklarasi/entitas yang dirujuk.

**13.** Nama pada scope lebih dalam menutupi nama yang sama pada scope luar.

**14.** Tidak. Ditentukan struktur lexical program menurut bahasa.

**15.** Diagnostic duplicate.

**16.** Bool, karena lookup terdalam.

**17.** Int.

**18.** Menambah map kosong untuk scope baru.

**19.** Menghapus map scope paling dalam.

**20.** Map teratas/terdalam.

**21.** Tidak. Diagnostic undefined name.

**22.** Symbol ID adalah identitas compiler; alamat runtime dipilih oleh representasi/lowering dan eksekusi.

**23.** Paling banyak empat map jika dihitung dari map aktif termasuk root.

**24.** Bisa mencari beberapa map; biaya hashing juga tidak selalu konstan di worst case.

**25.** Nama baru belum tersedia saat initializer di-resolve menurut kontrak mini.

**26.** Binding luar x.

**27.** Signature fungsi agar body dapat merujuk fungsi lain yang diumumkan.

**28.** Memisahkan kategori nama, misalnya nama tipe dan nama nilai, bila bahasa mengaturnya.

**29.** Dalam lingkungan $\Gamma$, e mempunyai tipe T.

**30.** Kedua operand bertipe Int.

**31.** Int.

**32.** Error, Bool + Int tidak punya aturan Add.

**33.** Tidak. Grammar dapat menerima dua ekspresi sebagai operand.

**34.** Kesamaan ditentukan konstruksi dan bagian tipe yang sesuai.

**35.** Kesamaan bergantung identitas deklarasi tipe.

**36.** Tidak. Target harus mutable.

**37.** Signature/fungsi tersedia, jumlah argumen, tipe tiap argumen (serta return sesuai konteks).

**38.** Tidak.

**39.** Python bool adalah subclass int, tetapi bahasa mini membedakan keduanya; exact type mengikuti aturan mini.

**40.** Tidak, hanya subset checker resolusi dan tipe ekspresi.

## Evaluasi mandiri

Empat poin per soal, target 32 dari 40.

1. Pada teks ASCII "let n=3+4;", tentukan span n, 3, 4 dan ekspresi 3+4. Jelaskan kegunaan span terpisah.
2. Bandingkan AST dan CST untuk "(a+b)*c", serta alasan precedence tercermin pada AST.
3. Trace symbol table untuk let x:Int=1; {let x:Bool=true; {let y:Int=2;} use(x);} use(x);. Tunjukkan binding setiap use.
4. Buktikan invarian stack lexical environment yang mengikuti ancestor blok aktif.
5. Dalam mini, let x:Int=1; {let x:Int=x+2;}. Mengapa initializer tidak merujuk binding baru?
6. Tunjukkan derivasi tipe untuk Add(Add(Name(n),Lit(3)),Lit(4)) jika n:Int.
7. Jelaskan mengapa Add(Name(b),Lit(1)) dengan b:Bool gagal meskipun grammar benar.
8. Beri contoh perbedaan tipe nominal dan structural serta konsekuensi checker.
9. Mengapa menerima assignment ke let immutable karena tipe sama merupakan bug semantic checker?
10. Apa tiga batas test Python ini sebagai bukti compiler benar? Beri usulan test tambahan.

## Pembahasan evaluasi

**1.** Indeks teks: l=0,e=1,t=2,spasi=3,n=4,equals=5,3=6,plus=7,4=8,semicolon=9. Span n [4,5), 3 [6,7), 4 [8,9), ekspresi [6,9). Span terpisah memungkinkan diagnostic menunjuk operand tertentu atau seluruh ekspresi.

**2.** CST dapat memuat token kurung dan nonterminal grammar. AST adalah Mul(Add(Name(a),Name(b)),Name(c)), bukan Add(a,Mul(b,c)). Relasi anak menyatakan evaluasi ekspresi menurut grouping. Span dapat menyimpan lokasi kurung jika diperlukan untuk diagnostic.

**3.** Root memiliki x#1:Int. Push scope pertama; deklarasi x#2:Bool menutupi x#1. Push kedua; y#3:Int lokal. Pop kedua menghapus y. Use(x) di scope pertama merujuk x#2. Pop pertama menghapus x#2. Use terakhir merujuk x#1. ID unik mempertahankan perbedaan.

**4.** Basis awal root tersedia. Ketika masuk blok, push satu map untuk scope baru, ancestor lama tetap. Saat deklarasi, hanya map aktif diperbarui. Saat masuk/keluar blok bersarang, induksi menjaga map ancestor. Pop menghapus tepat map paling dalam, mengembalikan environment ke parent. Maka lookup dari map teratas ke root mengikuti aturan shadowing.

**5.** Kontrak bahasa mini memeriksa initializer sebelum menambahkan deklarasi. Pada saat check, map scope dalam belum memiliki x baru. Lookup menemukan x:Int luar. Setelah initializer sah, simbol baru ditambahkan. Bahasa lain dapat memiliki aturan berbeda.

**6.** Dari lookup, $\Gamma\vdash n:\mathrm{Int}$. Literal 3 dan 4 masing-masing Int. Aturan Add pertama menggabungkan n dan 3 menjadi Int; Add luar menggabungkan hasil itu dengan 4 menjadi Int. Derivasi mengikuti postorder AST.

**7.** Lookup b memberi Bool. Literal 1 memberi Int. Aturan Add hanya menerima dua Int, sehingga premis pertama gagal. Kesalahan semantik, bukan parser.

**8.** Dua record A{x:Int} dan B{x:Int} dapat memiliki struktur field sama tetapi deklarasi tipe berbeda. Bahasa nominal menyatakan A dan B berbeda; structural dapat menganggap ekuivalen jika semua konstruksi cocok. Checker perlu menggunakan aturan yang ditetapkan, bukan sekadar string.

**9.** Typing compatibility hanya salah satu constraint. Let immutable melarang penulisan assignment setelah inisialisasi. Checker harus memeriksa mutability descriptor dan target lvalue selain tipe.

**10.** Test hanya mencakup beberapa ekspresi (tidak parser, statement flow, runtime/lowering). Tidak menguji semua environment dan error paths. Tambahkan test duplicate declaration, nested block sibling agar binding tidak bocor, serta assignment ke immutable dan wrong type pada checker statement. Bukti umum membutuhkan spesifikasi aturan dan argumen correctness, bukan hasil satu test.

## Kredit dan batas cakupan sumber

K39: Martin Rinard dan Saman Amarasinghe, MIT 6.035 Computer Language Engineering, Spring 2010, [Lecture 5 Intermediate formats](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/9cf8420476f3f673410b3b11e2bf029b_MIT6_035S10_lec05.pdf), halaman PDF 34–62 untuk symbol table, descriptor dan AST; [Lecture 6 Semantic analysis](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/275980aad79ddb35c3872f07019d3278_MIT6_035S10_lec06.pdf), slide 10–23,29–36,45–59 untuk pemeriksaan semantik dan tipe.

K41: Cornell CS4120 Spring 2022, [Semantic Analysis and Symbol Tables](https://www.cs.cornell.edu/courses/cs4120/2022sp/notes/semantic/) dan [Type Systems](https://www.cs.cornell.edu/courses/cs4120/2022sp/notes/typesystems/), bagian typing contexts, inference rules, recursive checking. Span, bahasa mini, ID binding, implementasi Python dan latihan disusun orisinal. Tidak mengklaim semua program lolos tipe pasti bebas error runtime, atau bahwa kode contoh merupakan frontend LLVM lengkap. Pengujian program diserahkan ke gate CI.
