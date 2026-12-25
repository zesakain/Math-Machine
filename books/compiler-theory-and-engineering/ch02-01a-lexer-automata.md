# Bab 2.1 A — Dari spesifikasi token ke automaton scanner

Prasyarat PCO04: bahasa reguler dan automata. Di sana kita membuktikan ekuivalensi kelas bahasa. Di sini kita membangun lexer yang menghasilkan jenis token, lokasi dan aksi, bukan sekadar menerima atau menolak kata.

## CTE02.01 — Token, lexeme, source span dan scanner

Lexical berasal dari lexicon, perbendaharaan kata. Lexer, scanner, atau tokenizer memecah teks sumber menjadi unit yang dikenali tata bahasa. **Lexeme** adalah teks aktual; **token** adalah rekaman yang diberi jenis, lokasi dan secara opsional nilai.

Contoh bahasa mini untuk latihan, Luma:

```text
let total = 31 + count;
```

Token LET, ID total, EQ, INT 31, PLUS, ID count, SEMI, EOF. Identifier dikenali secara lexical, tetapi lexer tidak membuktikan nama itu telah dideklarasikan. Parsing dan semantic analysis merupakan tahap berbeda.

**Source span** adalah rentang lokasi sumber. Kita memilih half-open [start,end), indeks mulai 0. Panjang=end−start. Rentang kosong [i,i) dapat menandai EOF atau posisi penyisipan.

| kind | lexeme | span |
|---|---|---|
| LET | let | [0,3) |
| ID | total | [4,9) |
| EQ | = | [10,11) |
| INT | 31 | [12,14) |
| PLUS | + | [15,16) |
| ID | count | [17,22) |
| SEMI | ; | [22,23) |
| EOF | kosong | [23,23) |

Spasi tidak muncul sebagai token biasa, tetapi rentang token tetap merujuk teks asli. EOF bukan karakter yang dibaca dengan pola regex kosong, melainkan token sentinel di akhir input.

Model Python kita memakai indeks code point pada str. Compiler nyata bisa memakai offset byte UTF-8. Karakter "é" biasanya dua oktet UTF-8 dan satu code point, sehingga offset byte dan kolom tampilan berbeda. Tab, newline CRLF, grapheme, dan karakter lebar juga memengaruhi diagnostic. Simpan identitas file, rentang, dan source manager yang memetakan offset ke tampilan; macro expansion dapat membutuhkan origin serta expansion location.

Kontrak scanner:

- Setiap token non-EOF mengonsumsi sedikitnya satu unit input.
- Rentang maju monoton dan tidak overlap.
- Trivia (spasi, comment) dapat dilewatkan atau dipertahankan untuk formatter.
- Input ilegal menghasilkan diagnostic/error token dan tetap maju.
- EOF tepat sekali di akhir keluaran.

## CTE02.02 — Pola regular sebagai spesifikasi token

Regex di sini adalah regular expression matematis (union, concatenation, repetisi), bukan seluruh fitur pustaka regex yang mungkin mempunyai backreference atau teknik pencarian lain.

| kind | pola |
|---|---|
| LET | literal let |
| ID | [A-Za-z_][A-Za-z_0-9]* |
| INT | [0-9]+ |
| EQ | literal = |
| EQEQ | literal == |
| PLUS | literal + |
| SEMI | literal ; |
| WS | satu atau lebih spasi/tab/newline |

Plus literal perlu di-escape bila plus dipakai sebagai operator repetisi. Class [0-9] adalah digit ASCII dalam grammar ini, berbeda dari shorthand digit Unicode beberapa engine. ID tidak boleh mulai digit. Untuk -42, bahasa dapat memilih MINUS lalu INT42 dan membiarkan grammar ekspresi menangani unary minus.

Token biasa wajib non-nullable: tidak menerima string kosong. [0-9]* buruk untuk rule INT mandiri karena dapat mengeluarkan token tanpa kemajuan. Gunakan + (satu atau lebih) untuk INT.

Contoh spesifikasi decimal:

```text
D = [0-9]
FRAC = D+ "." D* | "." D+
EXP = [eE] [+-]? D+
FLOAT = FRAC EXP? | D+ EXP
INT = D+
DOT = "."
```

Tanda titik diapit kutip untuk literal. FLOAT menerima 1.2, .3, 4., 5e6 dan 3.7e-2. Ia tidak menerima "." atau "1e" sebagai satu token FLOAT lengkap. Akan tetapi scanner lengkap dapat memecah "1e" menjadi INT1 dan ID e; kontrak malformed literal tersendiri dapat menolaknya sebagai satu error. Pengenalan pola dan konversi nilai/range adalah dua tugas berbeda.

MIT L2 memberi pola pecahan sederhana dengan digit nol-atau-lebih pada kedua sisi titik; jika titik literal, pola itu menerima ".". Di sini kita mensyaratkan minimal satu digit supaya DOT terpisah. LLVM Kaleidoscope tutorial juga mencatat sendiri bahwa scanner angka tutorial menerima susunan titik berulang secara keliru; jangan anggap contoh tutorial sebagai lexer produksi.

Untuk n rule, alternasi seluruh bahasa rule cukup untuk mengenali apakah string adalah token legal. Scanner butuh informasi tambahan: pertahankan exit state masing-masing rule dengan kind, prioritas dan action emit/skip. Jika "let" diterima dua rule, pilihan deterministik pada panjang sama adalah rule prioritas; jika "letter", ID lebih panjang daripada LET. Kita akan menerapkan maximal munch di B.

## CTE02.03 — Thompson NFA dan epsilon closure untuk lexer

Thompson construction mengubah struktur regex menjadi fragmen NFA. Fragmen memiliki entry dan exit. Edge epsilon berarti tidak mengonsumsi input; bukan byte nol atau EOF.

- literal a: s →[a] t.
- epsilon: s →[ε] t.
- concatenation A B: edge epsilon dari exit A ke entry B.
- alternation A atau B: entry baru bercabang via epsilon ke kedua entry, kedua exit menuju exit baru.
- star A*: entry baru langsung menuju exit baru (nol repetisi) atau entry A; exit A dapat kembali ke entry A atau menuju exit baru.

Tiap subekspresi dibangun sebagai fragmen terpisah. Bukti induksi struktur: literal memerlukan satu edge a, epsilon nol karakter, concatenation mengikuti A lalu B, alternation memilih cabang, star memilih nol atau sejumlah lintasan A. Maka bahasa fragmen sama dengan pola. Jika ukuran AST regex m, jumlah state/edge konstruksi O(m) pada label karakter tunggal; representasi class harus diperhitungkan tersendiri.

Contoh pola (xy|z)*w menerima xyzxyw: jalur xy, z, xy, keluar star, w. Tidak menerima xzw karena x harus disusul y.

**Epsilon closure** dari himpunan state S berisi semua state reachable melalui nol atau lebih edge epsilon. Sertakan S sendiri.

```math
E(S)=\{q:\exists p\in S,\ p\xrightarrow{\varepsilon *}q\}.
```

Algoritma: mulai seen=S, taruh S dalam worklist. Ambil satu state, ikuti edge epsilon ke state baru, masukkan state baru ke seen dan worklist. Cycle epsilon tidak membuat loop tak terbatas karena tiap state diproses sekali. Closure idempotent: E(E(S))=E(S), karena menggabungkan dua lintasan epsilon tetap menghasilkan lintasan epsilon.

Untuk membaca satu karakter c dari S yang telah ditutup epsilon:

```math
\delta(S,c)=E\left(\bigcup_{q\in S}\operatorname{move}(q,c)\right).
```

S harus ditutup sebelum membaca karakter pertama. Closure setelah move wajib, sebab setelah konsumsi terakhir mungkin perlu edge epsilon menuju exit. Ini membuat konstruksi NFA-to-DFA MIT L2 menjadi algoritma eksplisit.

Gabungkan semua fragmen token melalui root ber-edge epsilon ke entry masing-masing. Hanya exit rule lengkap menjadi accept token; pertahankan label rule berbeda. Jika root closure memuat accept, tolak rule nullable (untuk token normal).

## CTE02.04 — Subset construction dan DFA scanner

DFA hanya memiliki satu state aktif pada satu waktu, tetapi state hasil subset construction mewakili himpunan state NFA. Mulai $D_0=E(\{s_0\})$. Untuk setiap subset reachable D, hitung δ(D,c) untuk semua simbol alphabet. Jika hasil baru, masukkan worklist. Subset kosong adalah dead state (semua transisi tetap kosong) atau dapat diwakili failed transition pada tabel partial.

Invariant: setelah prefix w diproses, subset aktif berisi seluruh dan hanya state NFA reachable dengan label w. Awalnya closure root memberikan basis. Untuk satu simbol lanjutan c, ambil semua edge c dari semua state kandidat, kemudian seluruh edge epsilon. Hasil tepat state reachable oleh wc. Induksi membuktikan ekuivalensi. Label accept dipilih berdasarkan prioritas rule dalam subset, bukan berdasarkan urutan set Python.

Paling banyak $2^m$ subset dari m state; sering lebih sedikit reachable. Minimisasi lexer tidak cukup membedakan accepting dan nonaccepting: dua accept berbeda kind/action tidak boleh digabung hanya karena keduanya menerima. Observasi label final dan perilaku seluruh suffix harus sama. Pengelompokan alphabet dapat memakai kelas karakter yang memiliki transisi identik dari setiap state, sehingga tabel tidak harus punya kolom setiap code point Unicode.

### Model Python orisinal

Fixture berikut menerima regex AST kecil; tidak memakai library regex untuk matcher. Alphabet dibatasi a,b,c. Rule KEY dan WORD tumpang tindih.

<!-- python-test: thompson-subset-tagged -->
```python
from collections import defaultdict, deque
from itertools import product

class Builder:
    def __init__(self):
        self.next_state = 0
        self.edges = defaultdict(set)

    def state(self):
        q = self.next_state
        self.next_state += 1
        return q

    def edge(self, a, label, b):
        self.edges[a, label].add(b)

    def fragment(self, tree):
        tag = tree[0]
        if tag in ("lit", "eps"):
            s, t = self.state(), self.state()
            label = tree[1] if tag == "lit" else None
            self.edge(s, label, t)
            return s, t
        if tag == "cat":
            s, t = self.fragment(tree[1])
            u, v = self.fragment(tree[2])
            self.edge(t, None, u)
            return s, v
        if tag == "alt":
            s, t = self.state(), self.state()
            for child in tree[1:]:
                u, v = self.fragment(child)
                self.edge(s, None, u)
                self.edge(v, None, t)
            return s, t
        if tag == "star":
            s, t = self.state(), self.state()
            u, v = self.fragment(tree[1])
            self.edge(s, None, t)
            self.edge(s, None, u)
            self.edge(v, None, t)
            self.edge(v, None, u)
            return s, t
        raise ValueError(tag)

def closure(edges, states):
    reached = set(states)
    todo = list(reached)
    while todo:
        q = todo.pop()
        for dest in edges.get((q, None), ()):
            if dest not in reached:
                reached.add(dest)
                todo.append(dest)
    return frozenset(reached)

def advance(edges, states, char):
    direct = set()
    for q in states:
        direct.update(edges.get((q, char), ()))
    return closure(edges, direct)

def chosen(states, finals):
    hits = [finals[q] for q in states if q in finals]
    return min(hits)[1] if hits else None

def compile_rules(rules, alphabet):
    nfa = Builder()
    root = nfa.state()
    finals = {}
    for priority, (kind, tree) in enumerate(rules):
        s, t = nfa.fragment(tree)
        nfa.edge(root, None, s)
        finals[t] = (priority, kind)
    initial = closure(nfa.edges, (root,))
    if chosen(initial, finals) is not None:
        raise ValueError("nullable token")
    transitions = {}
    labels = {}
    queue = deque([initial])
    seen = {initial}
    while queue:
        states = queue.popleft()
        labels[states] = chosen(states, finals)
        for c in alphabet:
            dest = advance(nfa.edges, states, c)
            transitions[states, c] = dest
            if dest not in seen:
                seen.add(dest)
                queue.append(dest)
    return nfa.edges, initial, finals, transitions, labels

rules = [
    ("KEY", ("cat", ("lit", "a"), ("lit", "b"))),
    ("WORD", ("cat", ("lit", "a"),
               ("star", ("alt", ("lit", "a"), ("lit", "b"))))),
    ("C", ("lit", "c")),
]
alphabet = "abc"
edges, initial, finals, transitions, labels = compile_rules(rules, alphabet)

def nfa_kind(word):
    states = initial
    for c in word:
        states = advance(edges, states, c)
    return chosen(states, finals)

def dfa_kind(word):
    states = initial
    for c in word:
        states = transitions[states, c]
    return labels[states]

def independent(word):
    if word == "ab":
        return "KEY"
    if word and word[0] == "a" and all(c in "ab" for c in word):
        return "WORD"
    if word == "c":
        return "C"
    return None

checked = 0
for length in range(6):
    for chars in product(alphabet, repeat=length):
        word = "".join(chars)
        assert nfa_kind(word) == dfa_kind(word) == independent(word)
        checked += 1
assert checked == 364
assert frozenset() in labels
assert labels[frozenset()] is None
assert closure(edges, initial) == initial
try:
    compile_rules([("BAD", ("star", ("lit", "a")))], alphabet)
except ValueError:
    pass
else:
    raise AssertionError("nullable rule accepted")
```

DFA membayar biaya closure ketika membangun tabel, bukan ketika membaca simbol. NFA dan DFA berbagi fragmen, sehingga oracle independent memeriksa keduanya terhadap deskripsi bahasa yang berbeda. 364 string dari length 0..5 adalah 1+3+9+27+81+243. Fixture juga menguji rule nullable. Eksekusi aktual akan dilaporkan CI. Ini masih recognizer kata tunggal, bukan scanner beberapa token; bagian B menambahkan last accepting span.

### Kredit sumber

K39 Martin Rinard, MIT 6.035 S10 [Lecture 2](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/c6ce16f57edc535c1d0e425095be68e9_MIT6_035S10_lec02.pdf), halaman PDF 2–39 actual. K40 LLVM 21.1.8 commit 2078da43e25a4623cab2d0d60decddf709aaea28, [LangImpl01.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/tutorial/MyFirstLanguageFrontend/LangImpl01.rst), The Lexer (blob 71ba9322817e090268da20e60c2aa35f99248a6a). K41 Cornell CS4120 S23 [Automating Lexical Analysis](https://www.cs.cornell.edu/courses/cs4120/2023sp/notes/leximpl/), DFA, NFA, RE to NFA, NFA to DFA dan efficient lexer; pseudocode length n dengan indeks sampai n harus diperbaiki ke kondisi i kurang dari n untuk indeks 0-based tanpa sentinel. Tidak mengklaim full Dragon/Cooper/Appel. Proof, grammar, example dan kode baru.

## Latihan bertahap

1. Bedakan token ID dan lexeme count.
2. INT lexeme 0042 dan 42 punya nilai sama, apakah lexeme sama?
3. Untuk `x=12;` span INT?
4. Untuk `x=12;` span EOF?
5. Berapa panjang span [8,12)?
6. Apakah span EOF harus nonempty?
7. Apakah lexer memutuskan nama x sudah dideklarasikan?
8. Apakah trivia harus selalu dibuang?
9. UTF-8 é satu code point; berapa oktet lazim?
10. Mengapa token error harus maju?
11. Pola ID Luma menerima `_a9`?
12. Pola ID menerima `9a` sebagai kata penuh?
13. Pola INT `[0-9]+` menerima kosong?
14. Apa beda star dan plus?
15. Rule INT `[0-9]*` bermasalah?
16. Pola FLOAT menerima `.8`?
17. Pola FLOAT menerima `8.`?
18. Pola FLOAT menerima `.`?
19. Pola FLOAT menerima `1e+2`?
20. Pola FLOAT menerima `2e`?
21. Apa simbol epsilon dalam NFA?
22. Closure dari {s} jika s epsilon→t dan t epsilon→u?
23. Jika u epsilon→s tambahan, closure berubah?
24. State 0 epsilon→1, 1 a→2, 2 epsilon→3 accept. Mengapa post-closure wajib?
25. Fragmen literal dengan satu entry dan exit perlu berapa state?
26. Alternation dua literal menambah berapa state baru selain dua fragmen?
27. Star A mengapa ada edge entry→exit?
28. Concatenation A B mengapa sambungkan exit A ke entry B?
29. `(ab|c)*d` menerima `abcabd`?
30. `(ab|c)*d` menerima `acd`?
31. DFA subset awal?
32. NFA 5 state, batas banyak subset?
33. Dead subset kosong membaca karakter legal. Hasil?
34. Jika subset mengandung accept rule prioritas0 dan3, pilih?
35. Apakah prioritas harus mengandalkan iteration order set?
36. Dua state accept jenis ID dan INT, boleh gabung pada minimisasi hanya karena accept?
37. Subset yang tak reachable harus disimpan?
38. Model NFA dan DFA berbagi Builder; kenapa oracle terpisah?
39. Berapa string alphabet 3, panjang 0..3?
40. Rule KEY ab prioritas0, WORD a(a|b)*. Kind untuk abb sebagai whole-word recognizer?

## Evaluasi mandiri

1. Tulis token dan span `let x=9;` menurut subset Luma.
2. Apa metadata tambahan jika lexer mendukung source yang dimacro-expand?
3. Tulis pola untuk identifier lower-case ASCII diikuti digit opsional, minimal satu huruf awal.
4. Rule DOT dan FLOAT; tentukan penerimaan kata `.`, `..`, `.7e2`, dan `7e-` sebagai FLOAT utuh.
5. Buktikan bahwa star construction benar untuk kata kosong dan kata yang terdiri dari k bagian dalam bahasa A.
6. NFA q0 epsilon→q1,q2; q1 a→q3; q2 a→q4; q4 epsilon→q5 accept. Hitung subset awal dan setelah a.
7. Jika dua token menerima `ab` dengan prioritas 2 dan 5, lalu hanya token 5 menerima `aba`, kind untuk whole words?
8. Buktikan subset construction dengan induksi prefix, termasuk epsilon akhir.
9. Hitung jumlah string alphabet 3 panjang0..5 dan makna assertion fixture.
10. Usulkan satu mutasi implementasi yang tes harus tangkap.

## Pembahasan latihan

1. ID adalah kind; count teks aktual.

2. Tidak; string berbeda tetapi nilai matematis dapat sama.

3. [2,4).

4. [5,5).

5. 4 unit indeks.

6. Tidak, EOF sentinel di akhir.

7. Tidak, semantic analysis.

8. Tidak; formatter/documentation mungkin memerlukannya.

9. 2; offset byte dan code point berbeda.

10. Mencegah loop pada lokasi sama.

11. Ya.

12. Tidak; digit pertama dilarang.

13. Tidak.

14. Star nol-atau-lebih; plus satu-atau-lebih.

15. Nullable, token nol panjang.

16. Ya, FRAC kedua.

17. Ya, FRAC pertama.

18. Tidak; DOT terpisah.

19. Ya, digit+ EXP.

20. Tidak sebagai FLOAT lengkap; scanner mungkin tokenize INT dan ID.

21. Edge tanpa konsumsi input.

22. {s,t,u}.

23. Tidak; cycle tidak menambah state baru.

24. Sesudah a, move memberi {2}; closure menambah 3 agar accept dikenali.

25. Dua pada konstruksi ini.

26. Dua: entry dan exit.

27. Menerima epsilon, nol pengulangan.

28. Memastikan lintasan terlebih dahulu mengonsumsi kata A lalu B.

29. Ya: ab, c, ab, d.

30. Tidak, a harus disusul b.

31. Closure root NFA.

32. 32.

33. Tetap kosong.

34. Rule 0 bila angka kecil berarti prioritas tinggi.

35. Tidak; pilih metadata eksplisit.

36. Tidak; keluaran kind berbeda.

37. Tidak, worklist reachable cukup.

38. Mengurangi kemungkinan bug fragmen yang sama lolos dua model.

39. 1+3+9+27=40.

40. WORD; KEY tidak menerima seluruh abb.

## Pembahasan evaluasi

1. LET[0,3), ID[4,5), EQ[5,6), INT[6,7), SEMI[7,8), EOF[8,8).

2. Identitas file, spelling/source span asal, expansion span/trace sesuai kebutuhan diagnostic.

3. `[a-z][a-z0-9]*`; sesuai kontrak, aksara non-ASCII tidak diterima.

4. Tidak, tidak, ya, tidak. DOT menerima . saja; pemisahan multi-token perlu aturan B.

5. Entry→exit untuk k=0; untuk k positif, masuk A, ulang exit→entry k−1 kali, keluar. Sebaliknya setiap lintasan menerima melalui sejumlah putaran A; concatenation berada dalam A*.

6. {q0,q1,q2}; move={q3,q4}, closure={q3,q4,q5}, accept.

7. ab→2; aba→5. Scanner maximal munch depan aba harus memilih 5 walau prioritas lebih rendah.

8. Basis root closure; langkah w→wc mengikuti semua edge c dari seluruh state reachable w lalu seluruh epsilon; path reachable sama persis; accept iff exit rule terjangkau.

9. 364; exhaustively membandingkan NFA, DFA dan oracle independent pada domain terbatas, bukan bukti semua bahasa tanpa induksi.

10. Hilangkan closure sesudah move; kata ab/word yang perlu edge epsilon ke exit dapat gagal. Atau pilih prioritas maksimum sehingga KEY ab menjadi WORD dan assertion gagal.
