# Bab 3.1 B — Pratt, parser LR dan diagnostic

## CTE03.06 — Recursive descent dan Pratt parser

Recursive descent adalah parser top-down dengan fungsi untuk kategori grammar. parse_atom membaca INT/kurung, parse_term menangani faktor, parse_expr menangani operator. Kontrak setiap fungsi: konsumsi token milik kategori, return AST atau error, tinggalkan token setelah kategori untuk pemanggil. Entry program memastikan EOF.

Setelah eliminasi left recursion, pakai loop untuk deret operator kiri: mula-mula left=parse_term(), lalu selama lookahead +/−, konsumsi operator dan right=parse_term(), bentuk node Binary(op,left,right), simpan sebagai left. Ini fold-left, bukan grouping kanan.

Pratt parser (dinamai Vaughan Pratt) variasi top-down dengan binding power. Prefix handler menangani awal ekspresi, infix handler menangani operator setelah ekspresi kiri. Model:

| op | left binding power | right binding power |
|---|---:|---:|
| +,- | 10 | 11 |
| * | 20 | 21 |
| ^ | 40 | 40 |

parse_expr(minimum) membaca prefix, lalu mengambil operator selama left binding power sekurang-kurangnya minimum. Panggil parse_expr dengan right binding power untuk RHS. Jika rbp=lbp+1, operator setingkat tidak masuk RHS; hasil left-associative. Jika rbp=lbp, operator sama kuat masuk RHS; hasil right-associative. Tidak mencampur ^ bahasa contoh (pangkat) dengan ^ C (XOR).

Unary minus binding 35, jadi -2^2 berarti -(2^2). Parenthesis membuka parse_expr(0) dan wajib delimiter penutup. Trace 2+3*4: prefix2, + meminta RHS minimum11, * level20 diterima ketika memproses 3; hasil 2+(3*4). 8−3−1: RHS minimum11 pada minus pertama tidak memakan minus level10 berikut, lalu root loop membentuk (8−3)−1. 2^3^2: RHS minimum40 menerima ^ berikut, sehingga 2^(3^2).

LLVM Kaleidoscope tutorial memakai recursive descent dan precedence parsing untuk binary expressions; bukan implementasi Pratt general. Berikut model baru dengan AST/span dan unary sendiri.

<!-- python-test: pratt-spans-recovery -->
```python
from dataclasses import dataclass, replace
import re

@dataclass(frozen=True)
class Token:
    kind: str
    text: str
    start: int
    end: int

@dataclass(frozen=True)
class Node:
    kind: str
    value: object
    children: tuple
    start: int
    end: int

class ParseError(Exception):
    def __init__(self, token, expected):
        self.token = token
        self.expected = expected
        super().__init__(f"expected {expected} at {token.start}:{token.end}")

def lex(text):
    out = []
    for m in re.finditer(r"[0-9]+|[+*^();-]|[ \t\n]+|.", text,
                        flags=re.DOTALL):
        s = m.group()
        if s[0] in " \t\n":
            continue
        kind = "INT" if "0" <= s[0] <= "9" else (
            s if s in "+*^();-" else "BAD")
        out.append(Token(kind,s,m.start(),m.end()))
    out.append(Token("EOF","",len(text),len(text)))
    return out

class Parser:
    infix = {"+":(10,11), "-":(10,11), "*":(20,21), "^":(40,40)}
    def __init__(self, text):
        self.tokens = lex(text)
        self.i = 0

    def peek(self):
        return self.tokens[self.i]

    def take(self):
        t = self.peek()
        if t.kind != "EOF":
            self.i += 1
        return t

    def expect(self, kind):
        if self.peek().kind != kind:
            raise ParseError(self.peek(),kind)
        return self.take()

    def expr(self, minimum=0):
        t = self.take()
        if t.kind == "INT":
            lhs = Node("int",int(t.text),(),t.start,t.end)
        elif t.kind == "-":
            child = self.expr(35)
            lhs = Node("neg",None,(child,),t.start,child.end)
        elif t.kind == "(":
            lhs = self.expr()
            close = self.expect(")")
            lhs = replace(lhs,start=t.start,end=close.end)
        else:
            raise ParseError(t,"expression")

        while self.peek().kind in self.infix:
            op = self.peek()
            left_bp,right_bp = self.infix[op.kind]
            if left_bp < minimum:
                break
            self.take()
            right = self.expr(right_bp)
            lhs = Node("bin",op.kind,(lhs,right),lhs.start,right.end)
        return lhs

    def full(self):
        result = self.expr()
        self.expect("EOF")
        return result

    def program(self):
        nodes, errors = [], []
        while self.peek().kind != "EOF":
            before = self.i
            try:
                n = self.expr()
                self.expect(";")
                nodes.append(n)
            except ParseError as err:
                errors.append(err)
                while self.peek().kind not in (";","EOF"):
                    self.take()
                if self.peek().kind == ";":
                    self.take()
            assert self.i > before or self.peek().kind == "EOF"
        return nodes, errors

def shape(n):
    if n.kind == "int":
        return n.value
    if n.kind == "neg":
        return ("neg",shape(n.children[0]))
    return (n.value,*map(shape,n.children))

assert shape(Parser("2+3*4").full()) == ("+",2,("*",3,4))
assert shape(Parser("8-3-1").full()) == ("-",("-",8,3),1)
assert shape(Parser("2^3^2").full()) == ("^",2,("^",3,2))
assert shape(Parser("-2^2").full()) == ("neg",("^",2,2))
assert shape(Parser("(-2)^2").full()) == ("^",("neg",2),2)
group = Parser(" (4+1) ").full()
assert (group.start,group.end) == (1,6)
for bad in ("", "1 2", "3+", "(5", "2@+4"):
    try:
        Parser(bad).full()
    except ParseError:
        pass
    else:
        raise AssertionError(bad)
nodes, errors = Parser("1+2; 5+@; 7*8;").program()
assert list(map(shape,nodes)) == [("+",1,2),("*",7,8)]
assert len(errors) == 1 and errors[0].token.text == "@"
```

Kode tidak mengevaluasi source menggunakan eval, hanya membuat tree. Node immutable, span half-open, parentheses memperluas span tanpa membuat node terpisah. Ini subset kecil; tidak menjanjikan tahan nesting ekstrem, literal tak terbatas atau semua syntax bahasa. Pemeriksaan resource dan error conversion perlu ditambahkan pada produk. Hasil CI Python dilaporkan terpisah.

## CTE03.07 — Shift/reduce, LR(0) item dan closure/goto

LR membaca token left-to-right dan membangun reverse rightmost derivation. Shift menumpuk token dan memajukan input. Reduce mengganti handle RHS di puncak stack dengan LHS; tidak mengurangi input. Handle bukan sembarang substring yang cocok RHS, melainkan bagian dari reverse rightmost derivation sah.

Item LR(0) adalah produksi bertitik. A→x·B y berarti x telah dibaca dalam prefix RHS, menunggu B y. Dot akhir berarti produksi lengkap. LR(0) item tidak mempunyai lookahead khusus.

Augment grammar dengan simbol awal baru S'→S. Initial item S'→·S. Closure(I) menambahkan semua B→·γ jika ada A→α·Bβ, B nonterminal, sampai fixed point. Goto(I,X) memajukan dot melewati X pada semua item yang menunggu X, kemudian closure. Subset kosong tidak mempunyai transition. Worklist membangun semua state reachable.

Contoh:

```text
S' -> S
S -> a S | b
```

| state | item set |
|---|---|
| I0 | S'→·S; S→·a S; S→·b |
| I1 | S'→S· |
| I2 | S→a·S; S→·a S; S→·b |
| I3 | S→b· |
| I4 | S→a S· |

Transition I0 S→I1,a→I2,b→I3; I2 S→I4,a→I2,b→I3. State lainnya tidak punya transition. Nomor state bersifat label, yang penting item set.

ACTION terminal: transition terminal memberi shift; item produksi lengkap selain augmented memberi reduce untuk semua lookahead pada LR(0); S'→S· menerima EOF. GOTO nonterminal: state sesudah reduction. Parser buatan nyata juga menumpuk semantic values dan locations.

Trace input a a b EOF:

```text
[0]       shift a -> 2
[0,2]     shift a -> 2
[0,2,2]   shift b -> 3
[0,2,2,3] reduce S->b, pop1, goto(2,S)=4
[0,2,2,4] reduce S->a S, pop2, goto(2,S)=4
[0,2,4]   reduce S->a S, pop2, goto(0,S)=1
[0,1]     accept EOF
```

Stack state satu lebih panjang daripada stack simbol. Reduce RHS panjang k mem-pop k state/simbol, bukan k+1; goto dari state bawah. Epsilon k=0: jangan menghapus stack dengan slice Python dari indeks negatif nol, karena itu berarti seluruh list.

Invariant stack: stack simbol adalah viable prefix dari bentuk kanan suatu derivasi, state stack melacak automaton item. Shift memperpanjang; reduce handle sah lalu goto memulihkan state. Accept hanya setelah augmented production selesai dan EOF. Viable-prefix theorem lengkap tidak dibuktikan di fixture, tetapi algoritma mengikuti konstruksi tabel standar.

## CTE03.08 — SLR/LR(1), LALR dan konflik

LR(0) mengusulkan reduce semua terminal, sering terlalu luas. SLR(1) memakai LR(0) states tetapi reduce A→α hanya pada FOLLOW(A). Contoh S→a S|ε: initial state mempunyai shift a dan complete epsilon. LR0 konflik pada a, SLR mengurangi epsilon hanya ketika EOF karena FOLLOW(S)={EOF}. Grammar menerima a*.

Canonical LR(1) item [A→α·β,t] mempunyai lookahead t: token yang sah sesudah **seluruh A** selesai, bukan tepat sesudah dot. Closure dari [A→α·Bβ,t] menambah [B→·γ,b] untuk setiap B→γ dan b∈FIRST(βt). Jika β nullable maka t ikut. Goto memajukan dot dan mempertahankan lookahead; complete item mengusulkan reduce hanya pada lookahead tersebut. Initial [S'→·S,EOF], accept complete augmented pada EOF. MIT 3b juga membahas konvensi EOF dalam RHS augmented; jangan mencampur konvensi.

LALR(1) menggabungkan canonical LR1 states dengan LR0 core identik dan union lookahead tiap item. Menghemat state, tetapi dapat menciptakan reduce/reduce conflict. Contoh:

```text
S -> a A d | b A e | a B e | b B d
A -> c
B -> c
```

Sesudah ac: [A→c·,d], [B→c·,e]. Sesudah bc: [A→c·,e], [B→c·,d]. Canonical memisahkan kedua konteks. LALR merge membuat A dan B masing-masing complete dengan look d,e, sehingga dua reduce pada d atau e. Grammar canonical LR(1) tapi bukan LALR(1) dengan konstruksi tersebut.

Shift/reduce conflict berarti cell berisi shift dan reduce; reduce/reduce berarti dua reduction. Bisa berasal ambiguity atau keterbatasan metode walau grammar unambiguous. Precedence pada generator dapat memilih shift untuk token lebih kuat, reduce untuk produksi lebih kuat; sama level left assoc → reduce, right assoc → shift, nonassoc → error (kontrak generator). Jangan menutupi semua konflik tanpa witness/tes AST. RR tidak otomatis selesai dengan precedence. CFG ambiguity umum undecidable; bukan satu prosedur sederhana untuk setiap grammar.

### Fixture konstruksi LR

Model berikut membangun LR0, SLR, LR1 dan LALR dengan FIRST/FOLLOW least fixed-point. Menyimpan set aksi supaya conflict tidak terhapus.

<!-- python-test: lr-closures-and-lalr-conflicts -->
```python
from collections import defaultdict, deque

def build(g, start, mode):
    prod = [("@",(start,))]
    prod += [(a,tuple(rhs)) for a,rows in g.items() for rhs in rows]
    nt = set(g)|{"@"}
    terminal = {x for a,r in prod for x in r if x not in nt}|{"$"}
    by_lhs = defaultdict(list)
    for p,(a,r) in enumerate(prod):
        by_lhs[a].append(p)

    nullable = set()
    while True:
        old = len(nullable)
        for a,r in prod:
            if all(x in nullable for x in r):
                nullable.add(a)
        if len(nullable)==old:
            break

    first = {a:set() for a in nt}
    def first_seq(seq):
        ans = set()
        for x in seq:
            if x not in nt:
                ans.add(x)
                break
            ans.update(first[x])
            if x not in nullable:
                break
        return ans
    while True:
        old = sum(map(len,first.values()))
        for a,r in prod:
            first[a].update(first_seq(r))
        if sum(map(len,first.values()))==old:
            break

    follow = {a:set() for a in nt}
    follow["@"].add("$")
    while True:
        old = sum(map(len,follow.values()))
        for a,r in prod:
            for i,x in enumerate(r):
                if x in nt:
                    suffix = r[i+1:]
                    follow[x].update(first_seq(suffix))
                    if all(y in nullable for y in suffix):
                        follow[x].update(follow[a])
        if sum(map(len,follow.values()))==old:
            break

    lr1 = mode in ("LR1","LALR")
    def close(items):
        reached = set(items)
        queue = deque(reached)
        while queue:
            p,d,look = queue.popleft()
            a,r = prod[p]
            if d == len(r) or r[d] not in nt:
                continue
            looks = first_seq(r[d+1:]+(look,)) if lr1 else {None}
            for newp in by_lhs[r[d]]:
                for token in looks:
                    item = newp,0,token
                    if item not in reached:
                        reached.add(item)
                        queue.append(item)
        return frozenset(reached)

    initial = close([(0,0,"$" if lr1 else None)])
    states = [initial]
    ids = {initial:0}
    steps = {}
    i = 0
    while i < len(states):
        state = states[i]
        symbols = sorted({prod[p][1][d] for p,d,l in state
                          if d < len(prod[p][1])})
        for x in symbols:
            dest = close((p,d+1,l) for p,d,l in state
                         if d < len(prod[p][1]) and prod[p][1][d]==x)
            if dest not in ids:
                ids[dest]=len(states)
                states.append(dest)
            steps[i,x]=ids[dest]
        i += 1

    if mode == "LALR":
        core_id, group, old_to_new = {},[],[]
        for state in states:
            core = frozenset((p,d) for p,d,l in state)
            if core not in core_id:
                core_id[core]=len(group)
                group.append(set())
            idx = core_id[core]
            group[idx].update(state)
            old_to_new.append(idx)
        newsteps = {}
        for (i,x),j in steps.items():
            key = old_to_new[i],x
            dest = old_to_new[j]
            assert key not in newsteps or newsteps[key]==dest
            newsteps[key]=dest
        states = list(map(frozenset,group))
        steps = newsteps

    action = defaultdict(set)
    goto = {}
    for (i,x),j in steps.items():
        if x in nt:
            goto[i,x] = j
        else:
            action[i,x].add(("shift",j))
    for i,state in enumerate(states):
        for p,d,l in state:
            a,r = prod[p]
            if d != len(r):
                continue
            if p==0:
                action[i,"$"].add(("accept",0))
            else:
                looks = {l} if lr1 else (
                    follow[a] if mode=="SLR" else terminal)
                for token in looks:
                    action[i,token].add(("reduce",p))
    return prod,states,action,goto

def conflicts(model):
    return {key:acts for key,acts in model[2].items()
            if len(acts)>1}

def recognize(model, tokens):
    prod,states,actions,go = model
    stream = list(tokens)+["$"]
    stack,i = [0],0
    for _ in range(10000):
        acts = actions.get((stack[-1],stream[i]),set())
        if len(acts)!=1:
            return False
        kind,v = next(iter(acts))
        if kind=="accept":
            return i == len(stream)-1
        if kind=="shift":
            stack.append(v)
            i+=1
        else:
            a,r=prod[v]
            k=len(r)
            if k:
                del stack[-k:]
            stack.append(go[stack[-1],a])
    raise AssertionError("parser did not progress")

g1={"S":[("a","S"),("b",)]}
lr0=build(g1,"S","LR0")
assert len(lr0[1])==5 and not conflicts(lr0)
assert recognize(lr0,["a","a","b"])
assert not recognize(lr0,["a","a"])
g2={"S":[("a","S"),()]}
assert conflicts(build(g2,"S","LR0"))
slr=build(g2,"S","SLR")
assert not conflicts(slr)
assert recognize(slr,[])
assert recognize(slr,["a","a","a"])
assert not recognize(slr,["b"])
g3={"S":[("a","A","d"),("b","A","e"),
         ("a","B","e"),("b","B","d")],
    "A":[("c",)],"B":[("c",)]}
canonical=build(g3,"S","LR1")
merged=build(g3,"S","LALR")
assert not conflicts(canonical)
assert conflicts(merged)
assert len(merged[1]) < len(canonical[1])
for word in ("acd","bce","ace","bcd"):
    assert recognize(canonical,list(word))
for word in ("ac","accd","ccd","bad"):
    assert not recognize(canonical,list(word))
```

Fixture menguji empat mode, konflik LR0 dan LALR yang memang muncul, epsilon reduction dan acceptance/rejection. Grammar disyaratkan memakai simbol augmented dan EOF yang belum digunakan. Recognizer tidak membangun AST, menolak cell ambigu; guard langkah finite bukan jaminan semua grammar produksi. CI akan mengeksekusi kode.

## CTE03.09 — Parser recovery, diagnostics dan source span

Diagnostic mencatat actual token, expected token/kategori, dan span. Error di EOF dapat menunjukkan delimiter tak ditutup; span [n,n) adalah insertion point, dan note dapat menunjuk opening delimiter. Jangan otomatis menyalahkan token terakhir karena penyebab mungkin lebih awal.

AST binary span dari start anak kiri sampai end anak kanan. Prefix node minus mulai token operator. Parenthesis dapat memperluas span atau menyimpan metadata grouping belakangan. Diagnostic BAD mempunyai lokasi lexer. Source manager menjaga file identity, line/column dan unit offset (byte/code point).

Panic-mode: buang token sampai synchronization point yang masuk akal, seperti semicolon/brace, lalu lanjut. Setiap loop harus mengonsumsi token, menurunkan stack atau mengurangi budget; EOF harus menghentikan recovery. Jangan menaruh AST legal palsu pada error atau meneruskan codegen seolah valid. Simpan error node/status dan cegah build jika fatal errors.

Fixture Pratt commit node hanya setelah semicolon. Untuk "1+2; 5+@; 7*8;" ia melaporkan expected expression pada @ dan mempertahankan dua statement legal. Namun "1+;2;" bisa memakan delimiter sebagai prefix invalid dan ikut membuang statement kedua saat sync; ini keterbatasan nyata recovery naif. Perbaikan: peek prefix dahulu, consume hanya saat legal, atau recovery mempertimbangkan delimiter yang sudah dikonsumsi. Uji kasus khusus itu saat membuat parser produksi.

Synchronization di grammar nested perlu memperhatikan depth/scope; semicolon di lokasi berbeda tidak selalu batas aman. FOLLOW sets dan expected terminals membantu diagnosis. Insertion/deletion heuristics dapat mengurangi cascade, tetapi wajib diagnostic dan progress. Jangan membuat parser looping ketika input malformed.

## CTE03.10 — Parser generator vs hand-written dan test

Parser generator menghasilkan code/table dari grammar dan directive. Kelebihan: grammar eksplisit, conflict reports, mudah membandingkan perubahan. Kekurangan: AST actions dan recovery harus diurus, table state dapat besar, contextual syntax memerlukan desain tambahan. Hand-written recursive descent/Pratt memberi kontrol langsung terhadap diagnostics dan contextual disambiguation, tetapi mudah menyimpang dari grammar, precedence atau progress invariants.

MIT L4 menyatakan preferensi hand-coded dalam beberapa situasi; bukan bukti bahwa generator tidak dapat menangani grammar rumit. Pilih berdasarkan kebutuhan grammar, maintenance, diagnostics, ukuran, kinerja yang terukur; dua metode dapat dipakai di compiler sama.

Rencana tests:

- Golden AST precedence/associativity/unary/parenthesis, dangling else.
- Positive dan negative acceptance, trailing token dan EOF.
- Source spans dan diagnostic recovery; actual/expected.
- Conflict report dengan witness, bukan suppression.
- Differential test dua implementasi dengan bahasa/semantik sama.
- Property test grammar-generated inputs dan mutasi; input yang dimutasi tidak otomatis invalid.
- Stress nesting, panjang token, state count, recovery limits dengan workload yang jelas.

Pin versi generator/grammar/options, simpan expected conflicts yang disengaja dan kebijakan disambiguasi; rerun regression saat grammar berubah. Uji scanner terpisah: salah split EQEQ menjadi EQ/EQ bukan kesalahan grammar parser.

### Kredit sumber

K39 MIT6.035 S10 [Lecture 3](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/5e52815ef894b1842e678e6eb5c0a7b9_MIT6_035S10_lec03.pdf), PDF pp37–59 actual conflict/shift-reduce; [Lecture 3b](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/c86c6ebce6973a6f8441f200a3b34fbd_MIT6_035S10_lec03b.pdf), PDF pp13–14 closure, pp43–51 LR(1)/closure/goto/table/LALR; [Lecture 4](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/94e807f043d66b1429301fa20e1ba234_MIT6_035S10_lec04.pdf), PDF pp59–63 parse tree dan hand-coded tradeoff. K41 Cornell CS4120 S23 [LR(1) and LALR Parsing](https://www.cs.cornell.edu/courses/cs4120/2023sp/notes/lr/) actual. K40 LLVM 21.1.8 pinned commit 2078da43e25a4623cab2d0d60decddf709aaea28 [LangImpl02.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/tutorial/MyFirstLanguageFrontend/LangImpl02.rst) blob 6aec05f29329ae788f70333654fd2f3526654032 actual AST, Parser Basics, Basic/Binary Expression Parsing, Parsing the Rest/Driver; tutorial sendiri menyatakan recovery sederhana. Kode, grammar, proof sub-model, examples dan soal asli. Tidak mengklaim isi penuh Dragon/Cooper/Appel.

## Latihan bertahap

1. Recursive descent satu fungsi per apa?
2. Parse subroutine boleh berhenti sebelum token berikut?
3. Pratt lbp dan rbp artinya?
4. Tabel + lbp10 rbp11, associativity?
5. Tabel ^ lbp40 rbp40, associativity?
6. AST 3+4*5?
7. AST 9-4-1?
8. AST 2^3^4?
9. Unary minus bp35 dan ^ bp40: AST -3^2?
10. Mengapa Parser.full memeriksa EOF?
11. LR membaca dari arah mana dan membentuk derivasi apa?
12. Arti shift?
13. Arti reduce?
14. Item A→x·B y berarti apa?
15. Jika closure memuat A→·B z, B→q, item tambahan?
16. Goto pada symbol B dari A→x·B y?
17. Complete item ditandai dot di mana?
18. Saat reduce RHS panjang3, pop berapa state?
19. Saat reduce epsilon, pop berapa state?
20. Augmented item S'→S· dengan EOF?
21. LR0 reduce complete item usul pada terminal mana?
22. SLR membatasi reduce menurut apa?
23. S→a S|ε: LR0 konflik di state awal dengan a?
24. SLR grammar tersebut menghapus konflik bagaimana?
25. LR1 item [A→α·β,t] arti t?
26. Closure LR1 dari A→α·Bβ,t memilih lookahead B dari mana?
27. LALR merge state berdasarkan apa?
28. Merge dapat menghasilkan konflik apa?
29. Shift/reduce conflict membuktikan grammar ambiguous selalu?
30. Nonassoc precedence pada level sama umumnya pilih apa?
31. Diagnostic syntax minimal memuat apa?
32. EOF source span berbentuk?
33. Node binary span normal?
34. Panic-mode sync ke semicolon; mengapa consume semicolon?
35. Apakah recovery membuat program valid untuk codegen otomatis?
36. Parser generator selalu lebih cepat dari hand-written?
37. Golden parser test mesti membandingkan AST atau hanya accept?
38. Mutasi satu token pada input valid selalu invalid?
39. Kapan differential test LL vs Pratt bermakna?
40. Kenapa pin versi generator?

## Evaluasi mandiri

1. Trace Pratt `2*3+4` menurut table; bentuk AST.
2. Trace `2^3^2` dan jelaskan beda rbp41.
3. Untuk source `(2+5)*8`, hitung span AST grouping dan root.
4. Hitung state LR0 awal dan goto I0 pada a untuk S'→S,S→aS|b.
5. Trace input a b EOF dengan tabel state contoh dan reduction counts.
6. Jelaskan SLR tepat untuk S→aS|ε dengan FOLLOW.
7. Canonical grammar S→aAd|bAe|aBe|bBd,A/B→c. Jelaskan conflict setelah merge.
8. Untuk parser fixture `1+2; 5+@; 7*8;`, output node dan diagnostic.
9. Kasus `1+;2;` bisa menghilangkan pernyataan kedua pada recovery naif. Usul perbaikan.
10. Rancang quality gate sebelum memakai parser compiler produksi.

## Pembahasan latihan

1. Kategori grammar atau kelompok sintaks yang jelas.

2. Ya, meninggalkan lookahead di batas produksi.

3. Left/right binding power; lbp menentukan boleh mengambil op, rbp batas parsing RHS.

4. Kiri.

5. Kanan.

6. +(3,*(4,5)).

7. -(-(9,4),1).

8. ^(2,^(3,4)).

9. neg(^(3,2)).

10. Menolak trailing tokens, misalnya 1 2.

11. Kiri ke kanan; reverse rightmost derivation.

12. Push token dan state, konsumsi token.

13. Ganti RHS handle di stack dengan LHS dan goto state baru.

14. Prefix x sudah dikenali; masih mengharapkan B y.

15. B→·q.

16. A→x B·y kemudian closure.

17. Di akhir RHS.

18. 3, lalu push goto.

19. 0.

20. Accept.

21. Semua terminal termasuk EOF kecuali augmented khusus.

22. FOLLOW global dari LHS.

23. Ya, shift a versus reduce epsilon.

24. FOLLOW(S)={EOF}; reduce epsilon hanya EOF.

25. Token setelah seluruh A selesai, bukan tepat setelah dot.

26. FIRST(βt).

27. LR0 core sama, union lookaheads.

28. Reduce/reduce baru akibat kehilangan konteks.

29. Tidak, bisa batas metode parser.

30. Error, sesuai konfigurasi generator.

31. Jenis/expected vs actual dan span.

32. [n,n), zero-length insertion point.

33. start child kiri sampai end child kanan.

34. Agar loop berikut maju dan tidak melaporkan error sama.

35. Tidak; error node/diagnostic tetap ada, codegen harus cek fatal errors.

36. Tidak, tergantung algorithm/layout/workload.

37. AST structure, span dan diagnostic selain accept.

38. Tidak, bisa menghasilkan program valid berbeda.

39. Keduanya merealisasikan subset grammar dan semantik yang sama.

40. Reproducible table, defaults dan conflict behavior; verifikasi perubahan.

## Pembahasan evaluasi

1. Prefix2, * RHS min21 baca3 lalu +10 terlalu lemah, gabung *(2,3); + RHS 11 baca4, AST +(*(2,3),4).

2. rbp40 menerima operator level40 di RHS, sehingga ^(2,^(3,2)); rbp41 menolak ^ berikut di RHS, lalu root loop mengaitkannya ke kiri: ^(^(2,3),2).

3. Grouping [0,5), meliputi (2+5). Root [0,7), meliputi seluruh source.

4. I0={S'→·S,S→·aS,S→·b}. Goto(I0,a)={S→a·S,S→·aS,S→·b}; closure menunggu S.

5. [0] shift a→[0,2], shift b→[0,2,3], reduce S→b pop1 goto(2,S)=4 →[0,2,4], reduce S→aS pop2 goto(0,S)=1 →[0,1], accept EOF.

6. Initial complete epsilon usul reduce hanya EOF; a shift. Dari state setelah a sama pola. EOF memicu epsilon lalu reduction setiap aS; hasil a*.

7. State ac: A complete look d,B complete look e; bc sebaliknya. Core sama; merge A dan B punya d,e, dua reduce per cell d/e. Canonical tidak konflik.

8. AST + 1 2 dan * 7 8; diagnostic expected expression pada @, recover hingga semicolon; tidak commit statement 5+@.

9. Prefix handler peek dan hanya consume token sah, sehingga semicolon yang salah tetap menjadi sync; atau ingat delimiter sudah terbaca dan berhenti recovery di sana. Uji statement kedua tetap ditemukan dan loop maju.

10. Pin grammar/generator version, report konflik dengan witness/kebijakan, golden AST precedence/dangling else, negative/trailing/EOF span, differential/property, bounded resource/depth/recovery, rerun regression dan cek codegen dihentikan pada fatal errors.
