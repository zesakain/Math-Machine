# Bab 12.1 A — Merancang dan menguji Teras Mini

Kita menyelesaikan bahasa ekspresi dengan spesifikasi kecil. Tujuannya bukan menandingi Python, tetapi memastikan arti program sama antara evaluator pohon dan VM.

Proyek ini sengaja tidak membawa parser, GC, efek I/O, atau tipe polimorfik. Semua itu mempunyai desain sendiri. Ia menutup hubungan antara spesifikasi, scope, subekspresi, control flow, dan implementasi. Jangan mengubah fitur selama pengujian tanpa mengubah versi kontrak.

## PLD12.01 — Spesifikasi bahasa mini yang dapat dilaksanakan

Suatu spesifikasi (*specification*, dari Latin *specificare*) menyatakan batas secara rinci.

Teras Mini mempunyai empat bentuk AST: literal integer, variabel, penjumlahan, dan let. Bentuk kelima yaitu ifzero memilih satu dari dua cabang. Semua nilai integer matematis; boolean dari host tidak sah.

Aturan let: evaluasi initializer pada lingkungan lama; perpanjang lingkungan dengan nama baru; evaluasi body dalam lingkungan baru. Nama lama tetap dapat dipakai di luar body.

Aturan ifzero: hitung kondisi; bila nilainya nol, pilih cabang pertama, jika tidak pilih cabang kedua. Cabang yang tidak dipilih tidak dievaluasi.

Uji penting: ifzero dengan cabang lain memakai variabel tak dikenal tidak error bila cabang lain tidak diambil. Ini berarti kita menggunakan pemeriksaan nama runtime pada model ini, berbeda dari bahasa dengan resolver statis Bab 3. Jangan menduga model campuran mempunyai aturan implisit.

## PLD12.02 — Evaluator referensi sebagai oracle

*Oracle* (Latin *oraculum*) dalam testing berarti sumber jawaban yang diharapkan. Ia bukan otoritas mutlak; spesifikasi tetap sumber kebenaran.

Evaluator referensi menginterpretasi pohon secara rekursif.

Untuk let x=7 in x+2, langkahnya:

1. Evaluasi initializer 7.
2. Buat lingkungan baru dengan x=7.
3. Cari x pada lingkungan baru sehingga didapat 7.
4. Evaluasi 2, lalu jumlahkan hasil menjadi 9.

Simpan contoh perhitungan tangan sebagai oracle independen. Dua implementasi dapat mempunyai bug sama jika hanya dibandingkan satu sama lain.

## PLD12.03 — VM dan kompilasi sebagai realisasi semantik

VM adalah mesin abstrak. Pada desain ini nilai ekspresi dikembalikan tepat satu slot di stack. Lingkungan berupa daftar kamus scope yang dicari dari dalam ke luar.

Compiler menurunkan literal menjadi PUSH, nama menjadi LOAD, penjumlahan menjadi ADD. Let menurunkan initializer, lalu ENTER untuk membuat scope dan mengonsumsi initializer. Body menghasilkan nilai, LEAVE membuang scope tanpa membuang nilai body.

Ifzero mempunyai JNZ yang mengonsumsi kondisi. Jika kondisi tidak nol, program counter menuju cabang else. Cabang pertama diakhiri JMP ke titik gabung. Kedua cabang harus meninggalkan satu nilai.

Invariant untuk setiap ekspresi berhasil: tinggi stack akhir bertambah satu, jumlah scope aktif tidak berubah dari awal, dan nilai di atas stack sesuai evaluator referensi.

## PLD12.04 — Pengujian diferensial, negatif dan batas sumber daya

*Differential testing* berarti menguji dua realisasi terhadap masukan sama dan membandingkan observasi. Kita juga memerlukan contoh dengan jawaban tangan dan uji error.

Program lengkap berikut adalah proyek orisinal dengan bahasa host Python. Jalankan dengan Python 3.10 atau lebih baru. Test marker mengaitkan naskah ini dengan hasil CI sesungguhnya.

<!-- python-test: teras-mini-capstone -->
```python
from itertools import product

class LangError(Exception):
    pass

def integer(n):
    if type(n) is not int:
        raise LangError("literal")
    return n

def lookup(env, name):
    for scope in reversed(env):
        if name in scope:
            return scope[name]
    raise LangError("unbound")

def ref(node, env=()):
    match node:
        case ("int", n):
            return integer(n)
        case ("var", n):
            return lookup(env, n)
        case ("add", a, b):
            return ref(a, env) + ref(b, env)
        case ("let", name, init, body):
            v = ref(init, env)
            return ref(body, (*env, {name: v}))
        case ("ifzero", cond, yes, no):
            return ref(yes if ref(cond, env) == 0 else no, env)
        case _:
            raise LangError("form")

def compile_program(node):
    code = []
    def emit(op, arg=None):
        code.append((op, arg))
        return len(code) - 1
    def patch(index, target):
        code[index] = (code[index][0], target)
    def go(n):
        match n:
            case ("int", v):
                # Delay literal checking to the selected runtime branch.
                emit("PUSH", v)
            case ("var", name):
                emit("LOAD", name)
            case ("add", a, b):
                go(a)
                go(b)
                emit("ADD")
            case ("let", name, init, body):
                go(init)
                emit("ENTER", name)
                go(body)
                emit("LEAVE")
            case ("ifzero", cond, yes, no):
                go(cond)
                jnz = emit("JNZ")
                go(yes)
                jmp = emit("JMP")
                patch(jnz, len(code))
                go(no)
                patch(jmp, len(code))
            case _:
                emit("FAIL")
    go(node)
    emit("HALT")
    return code

def vm(code, fuel=10000):
    st, env, pc = [], [], 0
    for _ in range(fuel):
        if not 0 <= pc < len(code):
            raise LangError("invalid-pc")
        op, arg = code[pc]
        pc += 1
        match op:
            case "PUSH":
                st.append(integer(arg))
            case "LOAD":
                st.append(lookup(env, arg))
            case "ADD":
                if len(st) < 2:
                    raise LangError("underflow")
                b, a = st.pop(), st.pop()
                st.append(a + b)
            case "ENTER":
                if not st:
                    raise LangError("underflow")
                env.append({arg: st.pop()})
            case "LEAVE":
                if not env:
                    raise LangError("scope")
                env.pop()
            case "JNZ":
                if not st:
                    raise LangError("underflow")
                if st.pop() != 0:
                    pc = arg
            case "JMP":
                pc = arg
            case "FAIL":
                raise LangError("form")
            case "HALT":
                if len(st) != 1 or env:
                    raise LangError("invariant")
                return st[0]
            case _:
                raise LangError("opcode")
    raise LangError("fuel")

def obs(fn):
    try:
        v = fn()
        return ("ok", v)
    except LangError as e:
        return ("error", str(e))

def compare(tree, expected):
    a, b = obs(lambda: ref(tree)), obs(lambda: vm(compile_program(tree)))
    assert a == b == expected, (tree, a, b, expected)

for a, b, c in product(range(-3, 4), repeat=3):
    t = ("let", "x", ("int", a),
         ("add", ("var", "x"),
          ("let", "x", ("int", b),
           ("ifzero", ("int", c), ("var", "x"), ("int", 9)))))
    compare(t, ("ok", a + (b if c == 0 else 9)))
compare(("ifzero", ("int", 0), ("int", 5), ("var", "missing")), ("ok",5))
compare(("ifzero", ("int", 1), ("int", True), ("int", 8)), ("ok",8))
compare(("ifzero", ("int", 1), ("int", 5), ("var", "missing")), ("error","unbound"))
compare(("let", "x", ("var", "x"), ("int", 1)), ("error","unbound"))
compare(("int", True), ("error","literal"))
compare(("add", ("int", 1), ("bad",)), ("error","form"))
assert obs(lambda: vm([("JMP",0)], fuel=10)) == ("error","fuel")
assert obs(lambda: vm([("ADD",None)])) == ("error","underflow")
assert obs(lambda: vm([("JMP",99)])) == ("error","invalid-pc")
print("343 nested cases, 6 boundary cases, 3 malformed VM cases")
```

**Mengapa hasilnya relevan?** Oracle independen menggunakan rumus $a+(b\text{ jika }c=0\text{, selain itu }9)$. Dalam setiap kasus, checker membandingkan dua jalur dengan hasil harapan.

Batas uji: generator menghasilkan AST berbentuk benar dan cukup kecil. Interpreter referensi masih rekursif dan bukan sandbox. VM bukan penerima bytecode dari pihak tidak dipercaya: kode rusak tertentu masih dapat menghasilkan exception host. Tidak ada klaim verifikasi program arbitrer atau keamanan production.

## PLD12.05 — Ekstensi bahasa dan kompatibilitas

*Compatibility* mengacu pada kemampuan bekerja bersama tanpa melanggar kontrak yang sudah berlaku. Sebelum menambah operator, tulis aturan dan kategori error, kemudian jalankan ulang seluruh tes lama.

Usulan: tambahkan `mul` untuk integer. Untuk evaluator, tambahkan aturan yang mengevaluasi operand kiri kemudian kanan. Untuk compiler, hasilkan kedua operand dan MUL. Untuk VM, MUL mengonsumsi dua slot dan menghasilkan satu.

Tetapi perubahan yang mengubah `ifzero` menjadi kondisi boolean ketat bukan sekadar fitur baru. Itu mengubah program lama yang memakai integer sebagai kondisi. Memerlukan versi atau migrasi.

Untuk menambah fungsi, kita harus memutuskan scope, arity, nilai fungsi, frame, return, dan kapan closure ditangkap. GC akan memerlukan representasi graph serta root set. Jangan menambahkan fitur hanya pada salah satu backend.

### Praktik

1. Prediksi hasil let x=4 in let x=8 in x+1.
2. Prediksi let x=4 in (let x=8 in x)+x.
3. Prediksi ifzero(0, 7, unknown).
4. Prediksi let x=x in 8 pada lingkungan kosong.
5. Prediksi PUSH 1, ADD.
6. Tulis urutan instruksi untuk 2+4.
7. Bagaimana jika LEAVE menghapus nilai body?
8. Apa akibat patch alamat JNZ keliru?
9. Tambah kasus nested ifzero dengan cabang error tak dipilih.
10. Mengapa compiler menurunkan node malformed menjadi FAIL daripada menolak langsung?
11. Tambahkan aturan MUL dan tiga kasus positif/negatif.
12. Apa risiko lingkungan yang dipakai ulang lintas run?
13. Mengapa fuel VM saja tidak membatasi semua sumber daya?
14. Sebutkan satu kesalahan yang tidak ditangkap oleh evaluasi diferensial bila kedua backend sama-sama salah.
15. Rancang test terpisah terhadap jawaban tangan untuk kasus itu.

### Jawaban praktik

1. 9; binding dalam menutupi luar.
2. 12; scope luar dipulihkan.
3. 7; cabang lain tidak dievaluasi.
4. unbound.
5. underflow.
6. PUSH 2, PUSH 4, ADD, HALT.
7. invariant stack gagal; scope dan operand stack berbeda.
8. cabang salah atau PC invalid, terdeteksi dengan kondisi nol dan nonnol.
9. ifzero(0, ifzero(1, unknown, 9), unknown) menghasilkan 9.
10. mengikuti semantik model yang hanya mengevaluasi cabang dipilih; ini keputusan eksplisit.
11. stack effect -1; 4×3=12; -2×8=-16; bool sebagai literal error.
12. kebocoran binding; lingkungan awal harus baru atau immutable.
13. integer besar, alokasi, dan biaya tiap instruksi tidak seragam.
14. keduanya memilih cabang else saat nol.
15. ifzero(0, 21, 99) → 21, bukan hanya membandingkan backend.

### Pemeriksaan proyek

Simpan naskah, kontrak, fixture, versi Python, dan hasil CI. Ubah satu aturan, lakukan tes negatif yang benar-benar gagal dengan mutasi, kembalikan perubahan, lalu lakukan tes positif.

Nilai proyek berdasarkan kebenaran hasil, identifikasi jenis error, tidak adanya state bocor, dan kemampuan menjelaskan batas implementasi.

**Kredit.** K44 Nystrom, *Crafting Interpreters*, bab 2, 3, 7–11 dan bab VM sebagai model sumber pembelajaran. Teras Mini, AST, instruksi, fixture, dan evaluasi adalah karya orisinal. Bab ini tidak menyatakan kompatibilitas Lox.
