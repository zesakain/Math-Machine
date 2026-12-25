# Bab 12.1 A — Proyek akhir: compiler ekspresi modular ke LLVM IR

Kita menyatukan tahap compiler dalam lingkup kecil yang dapat diuji: menerima ekspresi integer dengan satu parameter, memeriksa syntax/nama, membentuk AST, menyederhanakan ekspresi murni, lalu menghasilkan LLVM IR yang benar-benar dapat diterjemahkan Clang.

Ini bukan bahasa produksi. Tidak mempunyai heap, exception, concurrency atau deklarasi fungsi pengguna. Keberhasilan proyek berarti kontrak kecil dipenuhi, bukan semua bahasa dapat dikompilasi.

## CTE12.01 — Kontrak bahasa dan oracle semantik

MiniExpr memakai program yang terdiri atas kata return, ekspresi dan titik koma. Ekspresi mengizinkan literal unsigned desimal, parameter x, tanda kurung, tambah, kurang dan kali. Operator biner bersifat left-associative; kali lebih kuat daripada tambah/kurang.

```text
program := "return" expression ";"
expression := product { ("+" | "-") product }
product := primary { "*" primary }
primary := NUMBER | "x" | "(" expression ")"
```

Semua nilai adalah residue modulo $2^{32}$. Literal dibatasi 0 sampai $2^{32}-1$; parameter x diterima sebagai pola i32. Nilai -1 tidak mempunyai unary literal, tetapi ekspresi 0-1 valid.

```math
\operatorname{add}(a,b)=[a+b]_{2^{32}},
\quad
\operatorname{sub}(a,b)=[a-b]_{2^{32}},
\quad
\operatorname{mul}(a,b)=[ab]_{2^{32}}.
```

Semantik rekursif: literal menghasilkan nilai, variabel menghasilkan input, operator mengevaluasi dua operand dan melakukan aritmetika modulo. Compiler menghasilkan fungsi i32 @compiled(i32 %arg), menggunakan add/sub/mul tanpa flag nsw/nuw yang memaksakan janji overflow berbeda.

Contoh: return x+2*3; untuk x=1 menghasilkan 7; return (x+2)*3; menghasilkan 9. return 0-1; menghasilkan 4294967295 sebagai interpretasi unsigned pola.

**Epistemologi.** Oracle terpisah menghitung semantik sumber menggunakan Python modulo, bukan hasil codegen sebagai nilai expected. Test native membandingkan target dengan oracle pada input yang ditetapkan.

## CTE12.02 — Lexer, parser, AST, folding dan code emission

Lexer regex memindai dari posisi saat ini dan menolak karakter yang tidak cocok. Parser recursive descent mengikuti grammar. Semantic check menolak nama selain x dan literal terlalu besar. Optimizer hanya constant folding dan identitas add 0/mul 1, sah sebab semua ekspresi murni.

Codegen memberi nama temporer unik untuk setiap operator. Tidak ada phi karena ekspresi lurus tanpa control branch.

Program berikut menghasilkan dan menjalankan LLVM IR dari compiler Python. Subprocess hanya memanggil Clang lokal dengan argumen array tetap, tanpa shell, tanpa jaringan. Berkas berada di area sementara sendiri. Ini berbeda dari hanya menguji AST.

<!-- python-test: cte-miniexpr-end-to-end -->
```python
import re
import subprocess
import tempfile
from pathlib import Path

M = 2**32
MASK = M - 1
TOKEN = re.compile(
    r"(?P<ws>[ \t\r\n]+)|"
    r"(?P<num>[0-9]+)|"
    r"(?P<name>[A-Za-z_][A-Za-z0-9_]*)|"
    r"(?P<sym>[+*();-])", flags=re.ASCII
)

def scan(source):
    tokens = []
    pos = 0
    while pos < len(source):
        match = TOKEN.match(source, pos)
        if not match:
            raise ValueError("lex")
        if match.lastgroup != "ws":
            tokens.append((match.lastgroup, match.group(), pos))
        pos = match.end()
    tokens.append(("end", "", pos))
    return tokens

class Parser:
    def __init__(self, source):
        self.tokens = scan(source)
        self.pos = 0
    def peek(self):
        return self.tokens[self.pos]
    def eat(self, value):
        if self.peek()[1] != value:
            raise ValueError("syntax")
        self.pos += 1
    def program(self):
        self.eat("return")
        tree = self.expression()
        self.eat(";")
        if self.peek()[0] != "end":
            raise ValueError("syntax")
        return tree
    def expression(self):
        left = self.product()
        while self.peek()[1] in ("+", "-"):
            op = self.peek()[1]
            self.pos += 1
            left = (op, left, self.product())
        return left
    def product(self):
        left = self.primary()
        while self.peek()[1] == "*":
            self.pos += 1
            left = ("*", left, self.primary())
        return left
    def primary(self):
        kind, value, _ = self.peek()
        if kind == "num":
            self.pos += 1
            significant = value.lstrip("0") or "0"
            if len(significant) > 10:
                raise ValueError("range")
            number = int(significant)
            if number >= M:
                raise ValueError("range")
            return ("num", number)
        if kind == "name":
            self.pos += 1
            if value != "x":
                raise ValueError("name")
            return ("var",)
        if value == "(":
            self.pos += 1
            tree = self.expression()
            self.eat(")")
            return tree
        raise ValueError("syntax")

def combine(op, a, b):
    if op == "+":
        return (a + b) & MASK
    if op == "-":
        return (a - b) & MASK
    if op == "*":
        return (a * b) & MASK
    raise AssertionError("operator")

def eval_tree(tree, x):
    if tree[0] == "num":
        return tree[1]
    if tree[0] == "var":
        return x & MASK
    return combine(tree[0],
                   eval_tree(tree[1], x),
                   eval_tree(tree[2], x))

def fold(tree):
    op = tree[0]
    if op in ("num", "var"):
        return tree
    a, b = fold(tree[1]), fold(tree[2])
    if a[0] == b[0] == "num":
        return ("num", combine(op, a[1], b[1]))
    if op == "+" and b == ("num", 0):
        return a
    if op == "*" and b == ("num", 1):
        return a
    return (op, a, b)

def emit_function(tree, name):
    code = []
    def expression(node):
        op = node[0]
        if op == "num":
            return str(node[1])
        if op == "var":
            return "%arg"
        a = expression(node[1])
        b = expression(node[2])
        reg = f"%t{len(code)}"
        opcode = {"+": "add", "-": "sub", "*": "mul"}[op]
        code.append(f"  {reg} = {opcode} i32 {a}, {b}")
        return reg
    result = expression(tree)
    lines = [f"define i32 @{name}(i32 %arg) {{",
             "entry:", *code, f"  ret i32 {result}", "}"]
    return "\n".join(lines)

programs = [
    ("return x + 2 * 3;", lambda x: (x + 6) & MASK),
    ("return (x + 2) * 3;", lambda x: ((x + 2)*3) & MASK),
    ("return x - 5 - 2;", lambda x: (x - 7) & MASK),
    ("return 0 - 1;", lambda x: MASK),
    ("return (x + 0) * 1;", lambda x: x & MASK),
    ("return 4294967295 + x;", lambda x: (MASK + x) & MASK),
]
values = [0, 1, 2, 7, 127, 255, 65535, 2**31, MASK]
functions, checks = [], []
for i, (source, oracle) in enumerate(programs):
    parsed = Parser(source).program()
    optimized = fold(parsed)
    for value in values:
        want = oracle(value)
        assert eval_tree(parsed, value) == want
        assert eval_tree(optimized, value) == want
        checks.append((f"f{i}", value, want))
    functions.append(emit_function(optimized, f"f{i}"))

for source, category in [
    ("return x # 2;", "lex"),
    ("return (x + 2;", "syntax"),
    ("return y;", "name"),
    ("return 4294967296;", "range"),
    ("return x", "syntax"),
    ("return 1; 2", "syntax"),
]:
    try:
        Parser(source).program()
    except ValueError as e:
        assert str(e) == category
    else:
        raise AssertionError("expected rejection")

body = ["define i32 @main() {", "entry:"]
ok = "true"
for i, (name, value, want) in enumerate(checks):
    body.append(f"  %r{i} = call i32 @{name}(i32 {value})")
    body.append(f"  %ok{i} = icmp eq i32 %r{i}, {want}")
    body.append(f"  %all{i} = and i1 {ok}, %ok{i}")
    ok = f"%all{i}"
body += [f"  %status = select i1 {ok}, i32 0, i32 1",
         "  ret i32 %status", "}"]
ir = "\n\n".join(functions + ["\n".join(body)]) + "\n"
with tempfile.TemporaryDirectory(prefix="miniexpr-") as temp:
    folder = Path(temp)
    source_file = folder / "case.ll"
    source_file.write_text(ir, encoding="utf-8")
    for mode in ("-O0", "-O2"):
        binary = folder / ("out" + mode[-1])
        subprocess.run(
            ["clang", "-x", "ir", "-Wno-override-module",
             mode, str(source_file), "-o", str(binary)],
            check=True, timeout=30,
        )
        subprocess.run([str(binary)], check=True, timeout=10)
print(f"MiniExpr: {len(checks)} target checks per optimization mode")
```

Enam program ×sembilan input memberikan 54 perbandingan target per mode native dan enam kasus reject. Setiap input memiliki oracle lambda independen; tree asli dan hasil folding juga dibandingkan. CI akan melaporkan hasil nyata.

Batas: source span belum dipakai pada pesan diagnosis lengkap, parser dapat menghabiskan recursion stack untuk sumber ekstrem, dan belum ada batas panjang input keseluruhan. Jangan memakai parser model ini sebagai layanan publik tanpa kebijakan sumber daya. Lexer tidak memanggil eval; IR hanya dibangun dari operator, literal tervalidasi, simbol internal, dan nama register internal.

## CTE12.03 — Validasi transformation dan negative regression

Test compiler harus memilih input yang membedakan perilaku. Misalnya compiler salah menerjemahkan pengurangan sebagai tambah; x-0 tetap sama dengan x+0, sehingga test tersebut tidak membuktikan operasi benar.

Tes contoh:
- precedence: x+2*3 vs (x+2)*3;
- associativity: x-5-2 harus (x-5)-2;
- folding: 0-1 harus membungkus;
- identity: (x+0)*1 harus menghasilkan x;
- rejection: nama salah, literal terlalu besar, syntax kurang, trailing tokens;
- IR: definisi nama temporer unik dan sebelum penggunaan.

Jika parser salah precedence, perbaiki expression/product dan buat regression yang sebelumnya gagal, kemudian lulus. Jangan menghapus test hanya agar build hijau.

Tidak ada flag nsw/nuw pada operasi. Menambahkan flag tanpa bukti range mengubah kontrak. Bahasa sumber membolehkan wrap. Penambahan nsw pada batas signed yang overflow dapat menghasilkan poison di LLVM. Jangan menjalankan poison sebagai oracle hasil tertentu.

## CTE12.04 — Membawa metode ini menuju LLVM upstream

Langkah engineering:
1. Pin revision tool.
2. Reproduksi masalah dengan input kecil.
3. Nyatakan kontrak bahasa sumber/IR.
4. Pisahkan syntax/verifier dari makna program, serta dari codegen target.
5. Buat regression yang benar-benar membedakan bug dari expected behavior.
6. Terapkan perbaikan fokus lalu jalankan test relevan.
7. Simpan perintah, versi, source SHA dan hasil sebelum/sesudah.

Kita belum membangun seluruh LLVM atau mengirim patch upstream. Keberhasilan MiniExpr bukan kontribusi LLVM. Panduan upstream Bab 11 harus diikuti; pemilik PR bertanggung jawab atas tinjauan, pemahaman, informasi bantuan AI, dan keputusan submit.

Domain berikutnya Programming Language Design memperluas semantics, environment, variables, types, closures, VM dan runtime. MiniExpr sengaja membatasi ruang itu untuk memusatkan perhatian pada pipeline compiler.

## Latihan berjenjang

1. Hitung return x + 2 * 3; untuk x=0.
2. Hitung return x + 2 * 3; untuk x=1.
3. Hitung return x + 2 * 3; untuk x=2.
4. Hitung return x + 2 * 3; untuk x=5.
5. Hitung return x + 2 * 3; untuk x=9.
6. Hitung return x + 2 * 3; untuk x=127.
7. Hitung return x + 2 * 3; untuk x=255.
8. Hitung return x + 2 * 3; untuk x=65535.
9. Hitung return x + 2 * 3; untuk x=2147483648.
10. Hitung return x + 2 * 3; untuk x=4294967295.
11. Hitung return (x+2)*3; untuk x=0.
12. Hitung return (x+2)*3; untuk x=1.
13. Hitung return (x+2)*3; untuk x=2.
14. Hitung return (x+2)*3; untuk x=3.
15. Hitung return (x+2)*3; untuk x=4.
16. Hitung return (x+2)*3; untuk x=5.
17. Hitung return (x+2)*3; untuk x=10.
18. Hitung return (x+2)*3; untuk x=127.
19. Hitung return (x+2)*3; untuk x=255.
20. Hitung return (x+2)*3; untuk x=4294967295.
21. Apa precedence * terhadap + pada MiniExpr?
22. Apakah pengurangan left associative?
23. Apa hasil return 0-1;?
24. Apa hasil return 4294967296;?
25. Apa kategori error x # 2?
26. Apa kategori return y;?
27. Apa kategori return (x+1;?
28. Mengapa codegen memakai i32?
29. Mengapa tidak diberi nsw?
30. Mengapa tidak ada phi node?
31. Apakah eval_tree memakai signed C overflow?
32. Berapa program sukses?
33. Berapa native perbandingan per mode?
34. Berapa kasus reject?
35. Mengapa tidak memakai Python eval untuk source?
36. Apa arti %t0?
37. Mengapa folding x+0 aman?
38. Apakah input panjang sudah dibatasi penuh?
39. Apakah native run membuktikan semua LLVM targets?
40. Apakah MiniExpr menjadi PR LLVM?

## Pembahasan latihan

1. 6, modulo 2^32.
2. 7, modulo 2^32.
3. 8, modulo 2^32.
4. 11, modulo 2^32.
5. 15, modulo 2^32.
6. 133, modulo 2^32.
7. 261, modulo 2^32.
8. 65541, modulo 2^32.
9. 2147483654, modulo 2^32.
10. 5, modulo 2^32.
11. 6, modulo 2^32.
12. 9, modulo 2^32.
13. 12, modulo 2^32.
14. 15, modulo 2^32.
15. 18, modulo 2^32.
16. 21, modulo 2^32.
17. 36, modulo 2^32.
18. 387, modulo 2^32.
19. 771, modulo 2^32.
20. 3, modulo 2^32.
21. * lebih tinggi.
22. Ya, x-5-2 dibaca (x-5)-2.
23. 4294967295 sebagai residue unsigned.
24. Ditolak range.
25. Lex karena # tidak dikenali.
26. Name, hanya x tersedia.
27. Syntax, kurung tutup hilang.
28. Model bahasa residue 32 bit.
29. Wrap diizinkan, flag menjanjikan tidak overflow signed.
30. Ekspresi lurus tanpa CFG branch.
31. Tidak, Python dengan mask residue.
32. Enam.
33. 54, enam × sembilan.
34. Enam.
35. Grammar dibatasi eksplisit, tidak menginterpretasi source sebagai Python bebas.
36. Hasil instruksi unik dalam satu fungsi.
37. Operasi murni dan identitas aditif modulo.
38. Belum; proyek pengajaran.
39. Tidak, target runner teruji saja.
40. Tidak, latihan compiler independen.

## Evaluasi proyek

1. Gambar struktur return x+2*3; secara deskriptif.
2. Gambar struktur return x-5-2;.
3. Fold return (x+0)*1;.
4. Untuk x=0, apa hasil return x-5-2;?
5. Buat test pembeda associativity x-(5-2).
6. Mengapa nuw tidak otomatis legal?
7. Beri pseudocode register untuk (x+2)*3.
8. Diagnosis return x; extra?
9. Apa batas test native dua mode?
10. Rancang bug report minimal.

## Pembahasan evaluasi

1. Add(Var(x),Mul(Num(2),Num(3))).
2. Sub(Sub(Var(x),Num(5)),Num(2)).
3. Fold x+0 menjadi x, lalu mul 1 menjadi x.
4. -7 residue 4294967289.
5. Untuk x=0, benar 4294967289, salah 4294967293.
6. Wrap unsigned dibolehkan, nuw menjanjikan tidak ada unsigned wrap.
7. %t0 = add i32 %arg, 2; %t1 = mul i32 %t0, 3; ret i32 %t1.
8. Parser menolak trailing tokens.
9. Program/input/mode/target/versi teruji saja.
10. Pin revision, command, input minimal, expected/actual, source/reference relevan, test gagal lalu lulus.

Target 24/30. Ulangi proyek bila belum dapat menjelaskan source → AST → IR, oracle dan batas.

## Kredit sumber

- K39 MIT6.035 S10 actual L1–L8 sesuai locator per bab, K29 L11 actual template ekspresi/branch, K40 LLVM [LangRef pinned 21.1.8](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst), Introduction dan bagian instruksi add/sub/mul/ret/call/icmp/select yang diaudit pada Bab 7. MiniExpr ditulis original bukan salinan Kaleidoscope; oracle independen. CI menguji codegen asli dengan Clang lokal. Tidak mengklaim full LLVM build, upstream patch, hardware benchmark atau bahasa produksi.
