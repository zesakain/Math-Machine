# Bab 3.1 A — Grammar, ambiguity dan parser prediktif

Prasyarat PCO05: grammar bebas konteks, derivasi, pohon parse. Sekarang tujuannya membangun keputusan parser dari token lookahead, menulis tabel dan membuktikan pilihan grammar sah.

## CTE03.01 — Context-free grammar dan parse tree

Grammar bebas konteks (CFG) adalah spesifikasi bentuk: nonterminal, terminal, produksi, simbol awal. Terminal parser biasanya jenis token, bukan karakter mentah. Nonterminal menyatakan kategori sintaks. Produksi A→α mengatakan A dapat diperluas menjadi urutan simbol α tanpa syarat tetangga kiri/kanan.

Contoh grammar pernyataan sederhana:

```text
Stmt -> LET ID EQ Expr SEMI
Expr -> INT | ID
```

Token stream LET ID("size") EQ INT("12") SEMI sesuai bentuk. Derivasi kiri:

```text
Stmt
=> LET ID EQ Expr SEMI
=> LET ID EQ INT SEMI
```

Concrete parse tree (CST) mempertahankan unsur grammar seperti simbol Expr, tanda baca, dan keyword. AST (abstract syntax tree) dapat menyimpan node declaration(name="size", value=int(12)) dan span. AST tidak harus mencatat setiap semicolon sebagai node terpisah, tetapi source span tetap penting. AST belum membuktikan nama size sah (misalnya redeclaration dilarang); semantic analysis menyelesaikan aturan itu.

Parse tree berbeda dari urutan derivasi: leftmost derivation memperluas nonterminal paling kiri; rightmost paling kanan. Pohon yang sama dapat memiliki kedua urutan derivasi. Ambiguitas berarti dua pohon berbeda untuk string yang sama, bukan sekadar dua cara traversal pohon yang sama.

Untuk grammar dengan nesting, parser harus menuntaskan struktur pasangan delimiter. Misalnya:

```text
Box -> "[" Box "]" | ID
```

Derivasi Box⇒[Box]⇒[[Box]]⇒[[ID]]. Tidak mungkin mengenali nesting arbitrer dengan DFA finite biasa (dibuktikan PCO). Parser dapat memakai stack atau recursion.

Kontrak parser lengkap harus memastikan seluruh token dipakai. Fungsi parse_expr yang hanya mengonsumsi satu prefix (dan meninggalkan lookahead) bisa benar sebagai subroutine. Namun entry parse_program harus memeriksa EOF; jika tidak, token trailing yang ilegal diam-diam diabaikan.

## CTE03.02 — Ambiguity, precedence dan associativity

**Ambiguity** berarti satu kalimat memiliki dua parse tree berbeda. Misalkan grammar E→E "+" E | E "*" E | INT. Input 1+2*3 menghasilkan dua grouping: (1+2)*3 =9 dan 1+(2*3)=7. Parser tidak boleh memilih sekehendak karena bahasa harus menjelaskan makna.

**Precedence** (prioritas ikatan) menentukan operator yang mengikat kuat. **Associativity** menentukan grouping pada tingkat sama. Subtraction kiri: 9-3-2 = (9-3)-2=4, bukan 9-(3-2)=8. Exponentiation sering kanan: 2^3^2=2^(3^2)=512. Simbol ^ dalam bahasa C bermakna XOR, tetapi di bahasa contoh boleh didefinisikan exponent; jangan campur bahasa.

Grammar berikut menyatakan +,- lebih lemah daripada * dan left-associative:

```text
E -> E "+" T | E "-" T | T
T -> T "*" F | F
F -> INT | "(" E ")"
```

Setiap E top-level memuat deretan term; setiap T memuat deretan factor. Operator * tidak dapat muncul di root E kecuali struktur melalui T. Untuk input tanpa kurung, pisahkan pada operator +/− paling kanan tingkat luar, sehingga subtree kiri E menampung deret sebelumnya dan subtree kanan T tidak punya +/− luar. Ini membentuk left-associative tree. Parenthesis menjadi F dan memulai E baru, mengizinkan override grouping.

Bukti unambiguity untuk grammar kecil: token stream legal dapat dibagi secara unik pada operator +/− di kedalaman kurung nol. Pemisahan paling kanan menentukan produksi E. Jika tidak ada, E→T; pemisahan * terdalam nol menentukan T secara serupa. F hanya INT atau satu pasangan kurung mengelilingi E. Induksi pada panjang input memberi parse tree unik. Bukti bergantung grammar ini, bukan semua grammar bertingkat.

Dangling else adalah ambiguity terkenal. Grammar:

```text
S -> IF E THEN S | IF E THEN S ELSE S | OTHER
```

Pada IF a THEN IF b THEN OTHER ELSE OTHER, ELSE dapat menempel pada if dalam atau luar. Banyak bahasa memilih if terdekat yang belum mendapat else. Grammar disambiguasi melalui matched/unmatched statements:

```text
S -> M | U
M -> OTHER | IF E THEN M ELSE M
U -> IF E THEN S | IF E THEN M ELSE U
```

M semua if yang perlu else sudah dipasangkan; U memiliki if belum dipasangkan. Di U alternatif kedua, cabang then wajib M, sehingga else tidak dapat "melompati" if tak berpasangan. Alternatif grammar lain memakai delimiter eksplisit ENDIF atau braces dan aturan wajib block. Precedence directive generator dapat menyelesaikan konflik parser, tetapi sebut kebijakan bahasa dan uji AST; jangan sekadar menonaktifkan warning.

## CTE03.03 — Nullable, FIRST dan FOLLOW

Parser prediktif melihat token mendatang (lookahead) dan memilih produksi tanpa backtracking. Untuk membangun keputusan, hitung tiga fakta grammar.

Nullable(A) benar jika A⇒*ε. ε tidak mengonsumsi token dan bukan EOF. Terminal biasa non-nullable. Untuk rangkaian simbol, nullable jika seluruh simbol nullable, termasuk sequence kosong.

FIRST(α) adalah himpunan terminal yang dapat menjadi awal derivasi α. Kita memakai konvensi Cornell: ε tidak dimasukkan ke FIRST, nullable disimpan terpisah. FIRST(ε)=∅. Untuk rangkaian X1...Xk, masukkan FIRST(X1); jika X1 nullable, lanjut FIRST(X2), dst hingga simbol non-nullable. Terminal a mempunyai FIRST={a}.

FOLLOW(A) berisi terminal yang dapat muncul tepat setelah derivasi A dalam sentential form yang reachable dari simbol awal, ditambah marker EOF jika A dapat berada pada akhir. Untuk grammar sehat yang seluruh nonterminal reachable, aturan propagasi:

- EOF masuk FOLLOW(start).
- Pada B→α A β, masukkan FIRST(β) ke FOLLOW(A).
- Jika β nullable, masukkan FOLLOW(B) ke FOLLOW(A).

Untuk grammar dengan nonterminal tak reachable atau tidak produktif, aturan produksi mentah dapat menghasilkan overapprox relative ke derivasi terminal sukses. Buang unreachable/unproductive sebelum menafsirkan FOLLOW sebagai persis konteks program sukses; grammar contoh semuanya reachable/productive.

Hitung fixed point (titik tetap), bukan satu pass:

1. Nullable awal kosong; tambah A jika ada RHS seluruhnya nullable.
2. FIRST awal semua himpunan kosong; tambah terminal yang dapat berasal dari RHS dengan nullable yang sudah fixed.
3. FOLLOW awal EOF pada start; propagasikan dua aturan sampai tidak ada tambahan.

Operasi monotone (hanya menambah). Himpunan state terbatas; terminasi pasti. Soundness: setiap tambahan punya bukti produksi/nullable yang memadai. Completeness: setiap derivasi terhingga menuju ε atau token pertama memiliki pohon terhingga; induksi tinggi pohon menghasilkan fakta nullable/FIRST. Follow diturunkan sepanjang jalur ancestor yang suffix-nya nullable atau dari FIRST sibling; propagasi berulang mencapai setiap jalur finite. Karena mulai himpunan kosong, yang dihasilkan least fixed point; cycle A→B→A tanpa basis tidak menciptakan fakta sendiri.

Contoh grammar setelah menghilangkan left recursion:

```text
E -> T R
R -> "+" T R | "-" T R | ε
T -> F U
U -> "*" F U | ε
F -> INT | "(" E ")"
```

| Nonterminal | nullable | FIRST | FOLLOW |
|---|---|---|---|
| E | no | INT, ( | ), EOF |
| R | yes | +, - | ), EOF |
| T | no | INT, ( | +, -, ), EOF |
| U | yes | * | +, -, ), EOF |
| F | no | INT, ( | *, +, -, ), EOF |

Penjelasan FOLLOW T: pada E→TR, FIRST(R)={+,-}; R nullable, maka FOLLOW(E)={),EOF} ikut masuk. Pada R→+TR aturan sama. FOLLOW F: FIRST(U)={*}, U nullable membawa FOLLOW(T). R dan U berada di akhir produksi masing-masing, menerima FOLLOW induknya.

## CTE03.04 — LL(1) table dan predictive parsing

LL(1): membaca token Left-to-right, membangun Leftmost derivation, memakai satu token lookahead. Bukan berarti parser hanya melihat satu karakter atau satu token total.

Untuk tiap A→α, bentuk SELECT:

```math
\operatorname{Select}(A\to\alpha)=
\operatorname{FIRST}(\alpha)\cup
\begin{cases}
\operatorname{FOLLOW}(A),&\alpha\text{ nullable},\\
\varnothing,&\text{lainnya}.
\end{cases}
```

Masukkan produksi di setiap cell (A,t) untuk t di SELECT. Jika dua produksi berbeda masuk cell sama, parser LL(1) grammar ini tidak dapat memilih keduanya dari satu lookahead. Simpan konflik dan laporkan, jangan overwrite diam-diam. Empty cell = syntax error.

| Stack nonterminal | INT | ( | + | - | * | ) | EOF |
|---|---|---|---|---|---|---|---|
| E | T R | T R | error | error | error | error | error |
| R | error | error | + T R | - T R | error | ε | ε |
| T | F U | F U | error | error | error | error | error |
| U | error | error | ε | ε | * F U | ε | ε |
| F | INT | ( E ) | error | error | error | error | error |

Parser stack mulai [EOF,E] (top paling kanan). Jika top terminal cocok lookahead, pop dan konsumsi. Jika top nonterminal, cari table entry dan push RHS terbalik. Jika ε, push tidak ada. Kesalahan jika entry kosong atau terminal mismatch. Ketika stack kosong dan input tepat habis setelah sentinel, accept.

Trace singkat INT + INT * INT EOF: E→TR, T→FU, F→INT lalu match; U→ε pada +; R→+TR, match+; T→FU, match INT; U→*FU, match*, match INT; U→ε EOF, R→ε EOF, match EOF. Tidak ada backtracking.

Invariant: token yang sudah dikonsumsi adalah prefix derivasi kiri, dan stack memuat urutan simbol yang tersisa untuk dipenuhi dari derivasi tersebut. Setiap expand merupakan produksi sah, setiap match mengonsumsi terminal sama. Accept membuktikan derivasi untuk seluruh input. Untuk grammar LL(1) yang telah dianalisis dan tanpa cycle non-consuming, table deterministik memastikan tidak membuang pilihan derivasi benar. Implementasi defensif juga perlu batas resource untuk grammar/input ekstrem.

### Fixture Python: nullable, FIRST, FOLLOW dan table

Kode menggunakan tuple kosong untuk ε dan marker EOF bernama `# Bab 3.1 A — Grammar, ambiguity dan parser prediktif

Prasyarat PCO05: grammar bebas konteks, derivasi, pohon parse. Sekarang tujuannya membangun keputusan parser dari token lookahead, menulis tabel dan membuktikan pilihan grammar sah.

## CTE03.01 — Context-free grammar dan parse tree

Grammar bebas konteks (CFG) adalah spesifikasi bentuk: nonterminal, terminal, produksi, simbol awal. Terminal parser biasanya jenis token, bukan karakter mentah. Nonterminal menyatakan kategori sintaks. Produksi A→α mengatakan A dapat diperluas menjadi urutan simbol α tanpa syarat tetangga kiri/kanan.

Contoh grammar pernyataan sederhana:

```text
Stmt -> LET ID EQ Expr SEMI
Expr -> INT | ID
```

Token stream LET ID("size") EQ INT("12") SEMI sesuai bentuk. Derivasi kiri:

```text
Stmt
=> LET ID EQ Expr SEMI
=> LET ID EQ INT SEMI
```

Concrete parse tree (CST) mempertahankan unsur grammar seperti simbol Expr, tanda baca, dan keyword. AST (abstract syntax tree) dapat menyimpan node declaration(name="size", value=int(12)) dan span. AST tidak harus mencatat setiap semicolon sebagai node terpisah, tetapi source span tetap penting. AST belum membuktikan nama size sah (misalnya redeclaration dilarang); semantic analysis menyelesaikan aturan itu.

Parse tree berbeda dari urutan derivasi: leftmost derivation memperluas nonterminal paling kiri; rightmost paling kanan. Pohon yang sama dapat memiliki kedua urutan derivasi. Ambiguitas berarti dua pohon berbeda untuk string yang sama, bukan sekadar dua cara traversal pohon yang sama.

Untuk grammar dengan nesting, parser harus menuntaskan struktur pasangan delimiter. Misalnya:

```text
Box -> "[" Box "]" | ID
```

Derivasi Box⇒[Box]⇒[[Box]]⇒[[ID]]. Tidak mungkin mengenali nesting arbitrer dengan DFA finite biasa (dibuktikan PCO). Parser dapat memakai stack atau recursion.

Kontrak parser lengkap harus memastikan seluruh token dipakai. Fungsi parse_expr yang hanya mengonsumsi satu prefix (dan meninggalkan lookahead) bisa benar sebagai subroutine. Namun entry parse_program harus memeriksa EOF; jika tidak, token trailing yang ilegal diam-diam diabaikan.

## CTE03.02 — Ambiguity, precedence dan associativity

**Ambiguity** berarti satu kalimat memiliki dua parse tree berbeda. Misalkan grammar E→E "+" E | E "*" E | INT. Input 1+2*3 menghasilkan dua grouping: (1+2)*3 =9 dan 1+(2*3)=7. Parser tidak boleh memilih sekehendak karena bahasa harus menjelaskan makna.

**Precedence** (prioritas ikatan) menentukan operator yang mengikat kuat. **Associativity** menentukan grouping pada tingkat sama. Subtraction kiri: 9-3-2 = (9-3)-2=4, bukan 9-(3-2)=8. Exponentiation sering kanan: 2^3^2=2^(3^2)=512. Simbol ^ dalam bahasa C bermakna XOR, tetapi di bahasa contoh boleh didefinisikan exponent; jangan campur bahasa.

Grammar berikut menyatakan +,- lebih lemah daripada * dan left-associative:

```text
E -> E "+" T | E "-" T | T
T -> T "*" F | F
F -> INT | "(" E ")"
```

Setiap E top-level memuat deretan term; setiap T memuat deretan factor. Operator * tidak dapat muncul di root E kecuali struktur melalui T. Untuk input tanpa kurung, pisahkan pada operator +/− paling kanan tingkat luar, sehingga subtree kiri E menampung deret sebelumnya dan subtree kanan T tidak punya +/− luar. Ini membentuk left-associative tree. Parenthesis menjadi F dan memulai E baru, mengizinkan override grouping.

Bukti unambiguity untuk grammar kecil: token stream legal dapat dibagi secara unik pada operator +/− di kedalaman kurung nol. Pemisahan paling kanan menentukan produksi E. Jika tidak ada, E→T; pemisahan * terdalam nol menentukan T secara serupa. F hanya INT atau satu pasangan kurung mengelilingi E. Induksi pada panjang input memberi parse tree unik. Bukti bergantung grammar ini, bukan semua grammar bertingkat.

Dangling else adalah ambiguity terkenal. Grammar:

```text
S -> IF E THEN S | IF E THEN S ELSE S | OTHER
```

Pada IF a THEN IF b THEN OTHER ELSE OTHER, ELSE dapat menempel pada if dalam atau luar. Banyak bahasa memilih if terdekat yang belum mendapat else. Grammar disambiguasi melalui matched/unmatched statements:

```text
S -> M | U
M -> OTHER | IF E THEN M ELSE M
U -> IF E THEN S | IF E THEN M ELSE U
```

M semua if yang perlu else sudah dipasangkan; U memiliki if belum dipasangkan. Di U alternatif kedua, cabang then wajib M, sehingga else tidak dapat "melompati" if tak berpasangan. Alternatif grammar lain memakai delimiter eksplisit ENDIF atau braces dan aturan wajib block. Precedence directive generator dapat menyelesaikan konflik parser, tetapi sebut kebijakan bahasa dan uji AST; jangan sekadar menonaktifkan warning.

## CTE03.03 — Nullable, FIRST dan FOLLOW

Parser prediktif melihat token mendatang (lookahead) dan memilih produksi tanpa backtracking. Untuk membangun keputusan, hitung tiga fakta grammar.

Nullable(A) benar jika A⇒*ε. ε tidak mengonsumsi token dan bukan EOF. Terminal biasa non-nullable. Untuk rangkaian simbol, nullable jika seluruh simbol nullable, termasuk sequence kosong.

FIRST(α) adalah himpunan terminal yang dapat menjadi awal derivasi α. Kita memakai konvensi Cornell: ε tidak dimasukkan ke FIRST, nullable disimpan terpisah. FIRST(ε)=∅. Untuk rangkaian X1...Xk, masukkan FIRST(X1); jika X1 nullable, lanjut FIRST(X2), dst hingga simbol non-nullable. Terminal a mempunyai FIRST={a}.

FOLLOW(A) berisi terminal yang dapat muncul tepat setelah derivasi A dalam sentential form yang reachable dari simbol awal, ditambah marker EOF jika A dapat berada pada akhir. Untuk grammar sehat yang seluruh nonterminal reachable, aturan propagasi:

- EOF masuk FOLLOW(start).
- Pada B→α A β, masukkan FIRST(β) ke FOLLOW(A).
- Jika β nullable, masukkan FOLLOW(B) ke FOLLOW(A).

Untuk grammar dengan nonterminal tak reachable atau tidak produktif, aturan produksi mentah dapat menghasilkan overapprox relative ke derivasi terminal sukses. Buang unreachable/unproductive sebelum menafsirkan FOLLOW sebagai persis konteks program sukses; grammar contoh semuanya reachable/productive.

Hitung fixed point (titik tetap), bukan satu pass:

1. Nullable awal kosong; tambah A jika ada RHS seluruhnya nullable.
2. FIRST awal semua himpunan kosong; tambah terminal yang dapat berasal dari RHS dengan nullable yang sudah fixed.
3. FOLLOW awal EOF pada start; propagasikan dua aturan sampai tidak ada tambahan.

Operasi monotone (hanya menambah). Himpunan state terbatas; terminasi pasti. Soundness: setiap tambahan punya bukti produksi/nullable yang memadai. Completeness: setiap derivasi terhingga menuju ε atau token pertama memiliki pohon terhingga; induksi tinggi pohon menghasilkan fakta nullable/FIRST. Follow diturunkan sepanjang jalur ancestor yang suffix-nya nullable atau dari FIRST sibling; propagasi berulang mencapai setiap jalur finite. Karena mulai himpunan kosong, yang dihasilkan least fixed point; cycle A→B→A tanpa basis tidak menciptakan fakta sendiri.

Contoh grammar setelah menghilangkan left recursion:

```text
E -> T R
R -> "+" T R | "-" T R | ε
T -> F U
U -> "*" F U | ε
F -> INT | "(" E ")"
```

| Nonterminal | nullable | FIRST | FOLLOW |
|---|---|---|---|
| E | no | INT, ( | ), EOF |
| R | yes | +, - | ), EOF |
| T | no | INT, ( | +, -, ), EOF |
| U | yes | * | +, -, ), EOF |
| F | no | INT, ( | *, +, -, ), EOF |

Penjelasan FOLLOW T: pada E→TR, FIRST(R)={+,-}; R nullable, maka FOLLOW(E)={),EOF} ikut masuk. Pada R→+TR aturan sama. FOLLOW F: FIRST(U)={*}, U nullable membawa FOLLOW(T). R dan U berada di akhir produksi masing-masing, menerima FOLLOW induknya.

## CTE03.04 — LL(1) table dan predictive parsing

LL(1): membaca token Left-to-right, membangun Leftmost derivation, memakai satu token lookahead. Bukan berarti parser hanya melihat satu karakter atau satu token total.

Untuk tiap A→α, bentuk SELECT:

```math
\operatorname{Select}(A\to\alpha)=
\operatorname{FIRST}(\alpha)\cup
\begin{cases}
\operatorname{FOLLOW}(A),&\alpha\text{ nullable},\\
\varnothing,&\text{lainnya}.
\end{cases}
```

Masukkan produksi di setiap cell (A,t) untuk t di SELECT. Jika dua produksi berbeda masuk cell sama, parser LL(1) grammar ini tidak dapat memilih keduanya dari satu lookahead. Simpan konflik dan laporkan, jangan overwrite diam-diam. Empty cell = syntax error.

| Stack nonterminal | INT | ( | + | - | * | ) | EOF |
|---|---|---|---|---|---|---|---|
| E | T R | T R | error | error | error | error | error |
| R | error | error | + T R | - T R | error | ε | ε |
| T | F U | F U | error | error | error | error | error |
| U | error | error | ε | ε | * F U | ε | ε |
| F | INT | ( E ) | error | error | error | error | error |

Parser stack mulai [EOF,E] (top paling kanan). Jika top terminal cocok lookahead, pop dan konsumsi. Jika top nonterminal, cari table entry dan push RHS terbalik. Jika ε, push tidak ada. Kesalahan jika entry kosong atau terminal mismatch. Ketika stack kosong dan input tepat habis setelah sentinel, accept.

Trace singkat INT + INT * INT EOF: E→TR, T→FU, F→INT lalu match; U→ε pada +; R→+TR, match+; T→FU, match INT; U→*FU, match*, match INT; U→ε EOF, R→ε EOF, match EOF. Tidak ada backtracking.

Invariant: token yang sudah dikonsumsi adalah prefix derivasi kiri, dan stack memuat urutan simbol yang tersisa untuk dipenuhi dari derivasi tersebut. Setiap expand merupakan produksi sah, setiap match mengonsumsi terminal sama. Accept membuktikan derivasi untuk seluruh input. Untuk grammar LL(1) yang telah dianalisis dan tanpa cycle non-consuming, table deterministik memastikan tidak membuang pilihan derivasi benar. Implementasi defensif juga perlu batas resource untuk grammar/input ekstrem.

### Fixture Python: nullable, FIRST, FOLLOW dan table

Kode menggunakan tuple kosong untuk ε dan . Terminal berbeda dari nama nonterminal.

<!-- python-test: predictive-table-fixed-point -->
```python
grammar = {
    "E": [("T", "R")],
    "R": [("+", "T", "R"), ("-", "T", "R"), ()],
    "T": [("F", "U")],
    "U": [("*", "F", "U"), ()],
    "F": [("INT",), ("(", "E", ")")],
}

def analyze(g, start):
    nt = set(g)
    nullable = set()
    changed = True
    while changed:
        changed = False
        for a, bodies in g.items():
            if a not in nullable and any(
                    all(x in nullable for x in rhs)
                    for rhs in bodies):
                nullable.add(a)
                changed = True
    first = {a:set() for a in nt}

    def first_seq(seq):
        ans = set()
        for x in seq:
            if x not in nt:
                ans.add(x)
                return ans
            ans.update(first[x])
            if x not in nullable:
                return ans
        return ans

    changed = True
    while changed:
        changed = False
        for a,bodies in g.items():
            for rhs in bodies:
                old = len(first[a])
                first[a].update(first_seq(rhs))
                changed |= len(first[a]) != old

    follow = {a:set() for a in nt}
    follow[start].add("$")
    changed = True
    while changed:
        changed = False
        for a,bodies in g.items():
            for rhs in bodies:
                for i,x in enumerate(rhs):
                    if x not in nt:
                        continue
                    suffix = rhs[i+1:]
                    old = len(follow[x])
                    follow[x].update(first_seq(suffix))
                    if all(s in nullable for s in suffix):
                        follow[x].update(follow[a])
                    changed |= len(follow[x]) != old

    table = {}
    conflicts = []
    for a,bodies in g.items():
        for rhs in bodies:
            select = first_seq(rhs)
            if all(x in nullable for x in rhs):
                select.update(follow[a])
            for look in select:
                key = a, look
                if key in table and table[key] != rhs:
                    conflicts.append((key, table[key], rhs))
                else:
                    table[key] = rhs
    return nullable,first,follow,table,conflicts

nullable,first,follow,table,conflicts = analyze(grammar,"E")
assert nullable == {"R","U"}
assert first["E"] == {"INT","("}
assert first["R"] == {"+","-"}
assert follow["T"] == {"+","-",")","$"}
assert follow["F"] == {"*","+","-",")","$"}
assert not conflicts

def parse(tokens):
    stream = list(tokens)+["$"]
    stack = ["$","E"]
    i = 0
    while stack:
        if i == len(stream):
            return False
        sym = stack.pop()
        if sym not in grammar:
            if sym != stream[i]:
                return False
            i += 1
        else:
            rhs = table.get((sym,stream[i]))
            if rhs is None:
                return False
            stack.extend(reversed(rhs))
    return i == len(stream)

for good in [
    ["INT"], ["INT","+","INT","*","INT"],
    ["(","INT","-","INT",")","*","INT"],
    ["(","(","INT",")",")"],
]:
    assert parse(good)
for bad in [
    [], ["INT","INT"], ["INT","+"], ["(","INT"],
    ["INT",")"], ["*","INT"], ["(","INT",")","("],
]:
    assert not parse(bad)
# An explicit first-set conflict in a factored-prefix case.
bad_grammar = {"S":[("ID",),("ID","(","first",")")]}
assert analyze(bad_grammar,"S")[4]
# Nullable cycle alone has no witness for epsilon.
cycle = {"S":[("A",)], "A":[("S",)]}
assert analyze(cycle,"S")[0] == set()
```

Parser ini hanya recognizer token kinds; belum membangun AST. Token EOF internal ditambahkan oleh parser; caller tidak menyisipkan marker tersebut di tengah input. Fixture menguji fixed-point, konflik dan beberapa acceptance/rejection. Tidak mengklaim CI lulus sebelum hasil aktual.

## CTE03.05 — Left recursion, left factoring dan batas

Left recursion terjadi saat A⇒+Aα tanpa memakan input sebelum A muncul kembali. Recursive descent naif untuk E→E+T memanggil parse_E dari posisi sama tanpa kemajuan; recursion tak berakhir.

Eliminasi direct left recursion untuk bentuk:

```text
A -> A alpha1 | ... | A alpham | beta1 | ... | betak
```

dengan alpha_i nonempty dan beta_j tidak dimulai A, minimal satu beta produktif. Transformasi:

```text
A -> beta1 R | ... | betak R
R -> alpha1 R | ... | alpham R | ε
```

Bukti: setiap finite derivation A yang akhirnya memilih beta meninggalkan deret alpha yang dihasilkan oleh pengembangan recursive sebelumnya. Karena seluruh urutan alpha diizinkan, bentuk bahasa beta concatenated dengan (alpha1|...|alpham)* sama. Namun parse tree berubah; untuk operator kiri, kumpulkan operand dalam loop dan fold-left pada AST. Jangan langsung memakai subtree kanan sebagai makna operasi.

Jika alpha nullable, transformasi dapat tetap menghasilkan cycle non-consuming, sehingga perlu menangani nullable dan indirect recursion tambahan. Jika seluruh produksi A mulai A dan tak ada basis lain, A mungkin unproductive; jangan menambah epsilon sembarang karena mengubah bahasa.

Indirect recursion, misal A→B x, B→A y | z. Substitusi B alternatives memberi A→A y x | z x; baru hilangkan left recursion menjadi A→z x R, R→y x R|ε. Untuk grammar banyak nonterminal, urutkan dan substitusi produksi awal dari nonterminal terdahulu kemudian hapus direct recursion; langkah ini membutuhkan analisis nullable dan cyclic grammar yang lebih teliti, tidak selalu menghasilkan LL(1).

Left factoring menyisihkan prefix sama:

```text
Atom -> ID | ID "(" Args ")"
```

menjadi:

```text
Atom -> ID Tail
Tail -> "(" Args ")" | ε
```

Kini parser consume ID kemudian menentukan tail dari lookahead berikut. Bahasa sama, tetapi tidak otomatis bebas konflik: jika "(" bisa berada dalam FOLLOW(Tail) sekaligus FIRST cabang call, konflik nullable masih ada. Hitung tabel ulang. Jangan menyatakan semua grammar dapat difaktorkan menjadi LL(1); beberapa bahasa memiliki struktur yang memerlukan parser lebih kuat atau aturan disambiguasi.

Contoh grammar unambiguous tetapi bukan LL(1): S→a b | a c karena FIRST dua alternatif keduanya a. Left factoring S→a T, T→b|c memperbaikinya. Contoh yang tetap konflik pada nullable: S→A a, A→a|ε; cell A,a memuat kedua produksi, karena FIRST cabang pertama a dan FOLLOW(A) a untuk epsilon. String a dan aa berbeda dan grammar unambiguous, tetapi satu lookahead pada A tidak cukup untuk menentukan produksi. Bisa redesign grammar berbeda untuk bahasa sama. Konsep kelas grammar dan kelas bahasa jangan dicampur.

### Kredit sumber

K39 MIT6.035 S10 [Lecture 2](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/c6ce16f57edc535c1d0e425095be68e9_MIT6_035S10_lec02.pdf), PDF pp40–53 grammar/ambiguity/precedence; [Lecture 4](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/94e807f043d66b1429301fa20e1ba234_MIT6_035S10_lec04.pdf), PDF pp35–62 left recursion, fixed-point FIRST dan parse/AST. K41 Cornell CS4120 S23 [Context-Free Grammars](https://www.cs.cornell.edu/courses/cs4120/2023sp/notes/grammars/) dan [Top-down (LL) parsing](https://www.cs.cornell.edu/courses/cs4120/2023sp/notes/topdown/), actual derivasi/ambiguity, nullable/FIRST/FOLLOW/table/left factoring. Pembuktian least fixed-point, contoh grammar/token dan fixture baru. K40 LLVM21.1.8 pinned LangImpl02 bagian AST/Parser Basics, digunakan untuk membedakan parse prefix dan driver. Tidak mengklaim penuh isi buku yang tidak tersedia.

## Latihan bertahap

1. Terminal parser biasanya apa?
2. Nonterminal Expr mewakili apa?
3. Apa simbol awal grammar?
4. CST dan AST beda?
5. Apakah parsing LET ID EQ INT SEMI membuktikan ID unik?
6. Leftmost dan rightmost derivation dari pohon sama membuktikan ambiguous?
7. Parser subroutine boleh berhenti sebelum EOF?
8. Grammar Box→[Box]|ID menerima [ [ ID ] ]?
9. Grammar E→E+E|E*E|INT menerima 1+2*3 ambigu?
10. Operator * precedence lebih tinggi +, grouping?
11. Subtraction left associative: 10−4−1?
12. Exponent right associative: 2^2^3 dalam bahasa contoh?
13. Apa peran matched/nonmatched grammar dangling else?
14. Apakah precedence menentukan waktu evaluasi operand dalam C?
15. Grammar bertingkat E/T/F membantu apa?
16. Jika parser generator warning conflict diabaikan tanpa aturan bahasa, risikonya?
17. Nullable terminal INT?
18. Nullable epsilon?
19. A→B C, B,C nullable. A nullable?
20. A→A saja, nullable?
21. Konvensi FIRST epsilon dipakai di sini?
22. Jika B nullable, FIRST(B C)?
23. FOLLOW simbol start mengandung?
24. B→A '+' C, apa pasti masuk FOLLOW(A)?
25. B→x A C, C nullable, FOLLOW(B) masuk FOLLOW(A)?
26. Mengapa fixed-point perlu beberapa pass?
27. Nullable grammar ETRU?
28. FIRST(F)?
29. FOLLOW(F)?
30. FOLLOW(R)?
31. LL(1) singkatan?
32. SELECT produksi nonnullable?
33. SELECT epsilon produksi A?
34. R dengan lookahead +, produksi?
35. U dengan lookahead -, produksi?
36. F dengan lookahead EOF?
37. Push RHS ke stack top kanan bagaimana?
38. S→a b|a c, konflik lookahead?
39. Transformasi E→E '+' T|T?
40. Eliminasi left recursion otomatis mempertahankan CST dan associativity?

## Evaluasi mandiri

1. Tulis derivasi kiri LET ID EQ INT SEMI dengan grammar Stmt/Expr dan bentuk AST yang wajar.
2. Tunjukkan dua pohon berbeda untuk 8−3−1 pada grammar E→E−E|INT dan hasil masing-masing.
3. S→A B, A→x|ε, B→y|ε. Nullable,FIRST,FOLLOW A,B dan S.
4. Buat SELECT untuk A→x|ε pada grammar E3.
5. Trace parser untuk INT '*' '(' INT '+' INT ')' memakai ETRU.
6. Buktikan bahwa FIRST monotone dan least fixed point terhingga.
7. Transformasi A→A x|A y|z. Bahasa sebelum/sesudah?
8. Transformasi indirect recursion A→B x, B→A y|z, lalu jelaskan batas.
9. Left factor S→ID ':' INT | ID '(' INT ')' ; berikan produksi.
10. S→A a, A→a|ε. Mengapa unambiguous namun Konflik LL(1)?

## Pembahasan latihan

1. Token kind, bukan karakter mentah.

2. Kategori sintaks/derivasi ekspresi.

3. Nonterminal tempat derivasi seluruh input dimulai.

4. CST menyimpan struktur grammar/tanda baca; AST struktur yang relevan secara semantik.

5. Tidak; semantic analysis memeriksa nama.

6. Tidak; ambiguity butuh dua pohon berbeda.

7. Ya jika kontraknya parse prefix; entry program harus memastikan EOF.

8. Ya, dua expansion nesting.

9. Ya, grouping 1+(2*3) dan (1+2)*3.

10. Subtree * dibentuk dahulu dalam grammar.

11. (10−4)−1=5.

12. 2^(2^3)=256.

13. Memastikan ELSE tidak menempel melewati IF tak berpasangan di then.

14. Tidak, grouping syntax berbeda dari sequencing.

15. Memisahkan precedence dan dapat mengatur associativity.

16. AST salah atau keputusan parser implisit; perlu diagnosis/tes.

17. Tidak.

18. Ya, sequence kosong.

19. Ya.

20. Tidak, tidak ada witness finite.

21. Himpunan kosong; nullable terpisah.

22. FIRST(B) union FIRST(C); untuk sequence lanjutan lanjut jika C juga nullable.

23. EOF.

24. Token +, karena suffix dimulai terminal +.

25. Ya.

26. Fakta bergantung fakta lain/transitif/cycle; satu urutan traversal bisa belum lengkap.

27. R dan U saja.

28. INT dan (.

29. *, +, -, ), EOF.

30. ) dan EOF.

31. Left-to-right, Leftmost derivation, 1 token lookahead.

32. FIRST(rhs).

33. FOLLOW(A).

34. + T R.

35. epsilon.

36. Error.

37. Urutan dibalik agar simbol paling kiri diproses dahulu.

38. Pada (S,a); dua produksi.

39. E→T R; R→'+' T R|ε.

40. Bahasa dipertahankan dalam kondisi metode, CST berubah; AST perlu fold-left jika kontrak demikian.

## Pembahasan evaluasi

1. Stmt⇒LET ID EQ Expr SEMI⇒LET ID EQ INT SEMI. AST Declaration(ID lexeme, Int value) plus span.

2. Node −(−(8,3),1)=4; node −(8,−(3,1))=6. Grammar ambiguous; pilih left-assoc secara eksplisit.

3. Nullable {A,B,S}. FIRST(A)={x}, FIRST(B)={y}, FIRST(S)={x,y}. FOLLOW(S)={EOF}; FOLLOW(A)={y,EOF}; FOLLOW(B)={EOF}.

4. x production SELECT{x}; ε SELECT{y,EOF}; tidak konflik.

5. E→TR,T→FU,F→INT match; U→*FU match*; F→(E) match(; inner E→TR,T→FU,F→INT, U→ε pada+, R→+TR match+,T→FU,F→INT,U→ε pada),R→ε match); outer U→ε EOF,R→ε, EOF.

6. Tambah fakta dari RHS yang telah diketahui; tidak menghapus. Ada |N|×|T| kandidat terminal. Setiap fakta punya witness; induction finite derivation menambahkan semua fakta yang mungkin. Mulai kosong menjamin least solution.

7. A→z R, R→x R|y R|ε. Setiap kata z diikuti deretan x/y; derivasi lama membangun pengulangan sampai basis z.

8. Substitusi A→A y x|z x; transform A→z x R, R→y x R|ε. A menerima z x diikuti deretan y x. Grammar lain perlu nullable/reachability analysis.

9. S→ID T; T→':' INT| '(' INT ')'. FIRST alternatif suffix berbeda.

10. Bahasa {a,aa}; masing-masing satu bentuk A. FIRST(A→a)={a}, FOLLOW(A)={a}; epsilon SELECT{a}; cell (A,a) konflik. Butuh lookahead lebih atau redesign grammar.
