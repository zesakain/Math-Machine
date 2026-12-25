# Bab 4.1 B — Konversi, aliran kontrol, diagnostic dan test semantik

Semantic analysis tidak berhenti pada lookup nama. Kita perlu menjawab bagaimana tipe yang berbeda bertemu, apakah nilai sudah diinisialisasi pada semua jalur yang relevan, dan bagaimana compiler melaporkan kesalahan tanpa menghasilkan IR yang tidak sah.

## CTE04.05 — Implicit conversion, coercion dan overload boundary

Konversi mengubah representasi atau makna nilai dari satu tipe ke tipe lain sesuai spesifikasi. Coercion adalah konversi implisit yang disisipkan oleh aturan bahasa. Cast biasanya sintaks konversi eksplisit yang ditulis programmer. Ketiga istilah ini digunakan berbeda oleh bahasa tertentu; jangan menganggap setiap cast aman.

Perluas mini dengan tipe I16 dan I32 sebagai integer bertanda dengan rentang masing-masing 16 dan 32 bit, serta Bool. Tetapkan satu konversi implisit yang lossless: I16 ke I32. Setiap nilai I16 dapat direpresentasikan I32. Sebaliknya, konversi I32 ke I16 memerlukan aturan eksplisit (misalnya pemeriksaan rentang dan error), bukan coercion otomatis.

Widening berarti menuju domain tipe yang dianggap lebih luas oleh aturan. Namun "wider" tidak universal berarti setiap nilai tepat: integer 32 bit ke floating-point biner 32-bit (precision 24 bit) tidak dapat merepresentasikan semua integer secara eksak. Contohnya $2^{24}+1$ tidak terwakili persis oleh format tersebut. Maka contoh hierarki numerik dalam materi pengantar harus disertai spesifikasi loss, rounding, dan platform/tipe.

Overloading berarti satu nama operasi memiliki beberapa signature. Pada mini ini tentukan:
- add16(I16,I16) -> I16;
- add32(I32,I32) -> I32.

Untuk operand I16 dan I32, kandidat pertama invalid karena butuh penyempitan implisit yang dilarang. Kandidat kedua valid setelah konversi I16 ke I32. Type checker memilih add32 dan menyisipkan node Convert(I32,arg pertama).

Untuk dua I16, kedua kandidat secara umum dapat berlaku (kedua I16 bisa diperlebar ke I32). Tetapkan aturan ranking: biaya exact match 0, coercion yang sah 1, kandidat tidak sah ditolak. Kandidat total biaya terkecil dipilih; jika terjadi seri, diagnostic ambiguous overload. Ini aturan mini ilustratif, bukan ranking overload C++ yang lengkap.

Contoh ambigu: fungsi f punya signature (I16,I32) dan (I32,I16). Argumen (I16,I16) memberi biaya satu untuk keduanya. Jangan memilih kandidat pertama hanya karena urutan dictionary; itu membuat semantik bergantung detail implementasi. Bahasa dapat menetapkan tie-break khusus, tetapi harus eksplisit.

Sisipkan konversi sekali di AST bertipe. Lowering tidak perlu menebak kembali dari spelling operator. Evaluator reference harus memakai semantik overflow yang didefinisikan; di bab ini contoh numerik hanya membuktikan pemilihan tipe, bukan menetapkan overflow seluruh operasi.

## CTE04.06 — Definite assignment, control transfer dan semantic constraints

Definite assignment berarti sebelum sebuah nilai dibaca, checker membuktikan bahwa binding tersebut sudah diinisialisasi pada setiap jalur normal yang mungkin mencapai pembacaan, menurut model analisis. Ini lebih kuat daripada sekadar nama ada dan tipe cocok.

Tambahkan statement var tanpa initializer pada mini, yang hanya boleh dibaca setelah assignment. Binding memiliki ID unik dari bab sebelumnya. Lacak himpunan $D$ berisi ID yang pasti terinisialisasi.

Untuk statement assignment ke ID x, periksa ekspresi RHS memakai $D$ lama. Jika sah, hasil state normal $D'=D\cup\{x\}$. Urutan penting: x=x+1 tidak sah jika x belum terinisialisasi sebelumnya.

Pada if dengan dua cabang, periksa kondisi Bool. Kedua cabang berawal dari state pasti yang sama. Jika keduanya dapat mencapai gabungan, state keluar ialah irisan:

```math
D_{\rm out}=D_{\rm then}\cap D_{\rm else}.
```

Mengapa irisan? Anggota yang ada hanya pada then mungkin tidak diinisialisasi ketika else terjadi. Definite adalah klaim untuk semua jalur, bukan setidaknya satu.

Contoh:

```text
var x: Int;
if (b) { x = 1; } else { x = 2; }
return x;
```

X masuk kedua hasil cabang, jadi aman secara definite assignment. Jika else kosong, x tidak pasti pada gabungan.

Return adalah transfer kontrol yang tidak jatuh lanjut ke statement berikut pada fungsi. Cabang yang return tidak perlu dimasukkan ke irisan state normal: ia tidak mencapai lokasi gabungan. Contoh if (b) { return 0; } else { x = 1; } return x; dapat sah karena hanya cabang else mencapai return terakhir.

Model pisahkan state "tidak ada flow normal" dari himpunan kosong (flow ada tetapi tidak ada simbol pasti). Jika menyamakan keduanya, checker bisa salah menghapus fakta atau menerima penggunaan tak aman.

While umum dapat mengalami nol iterasi. Karena itu setelah while (b) { x=1; }, x belum pasti kecuali sudah pasti sebelum loop, atau analisis tambahan membuktikan jalur yang relevan. Break dan continue perlu ditangani sebagai transfer ke target loop yang sesuai, bukan selalu return fungsi. Untuk nested loop, binder dapat melacak stack target kontrol. Break di luar loop (dalam mini tanpa switch) merupakan error semantik. Return harus berada dalam fungsi dan tipe ekspresinya cocok dengan return signature.

Untuk nonvoid function yang mensyaratkan return pada semua jalan selesai normal, checker menolak body yang mungkin jatuh sampai akhir tanpa menghasilkan nilai. Ini tidak berarti membuktikan program pasti berhenti. Loop tak berhingga dapat tidak pernah mencapai akhir. Analisis sederhana biasanya konservatif, tidak mencoba menyelesaikan termination umum.

Jika loop umum dianalisis dengan CFG, state pasti di header bergantung pertemuan entry dan back edge. Fixed point dataflow dan perlakuan unreachable dipelajari lebih lanjut pada bab dataflow. Di sini kita menggunakan model terstruktur yang aman dan terbatas.

## CTE04.07 — Typed AST, diagnostic dan recovery

Typed AST adalah AST yang dilengkapi informasi tipe dan binding yang telah diperiksa. Contoh node Add yang semula hanya dua operand dapat diubah menjadi TypedAddI32(ConvertI32(Name#7:I16),Literal:I32). Simpul conversion eksplisit membuat semantik coercion terlihat.

Diagnostic (dari bahasa Yunani *diagnōsis*, mengenali/membedakan) perlu memberi:
- kode/kategori error yang stabil;
- pesan yang menjelaskan penyebab;
- span utama dan file;
- bila relevan, span deklarasi yang berkaitan atau harapan tipe;
- severity (error/warning/info) yang mengikuti kontrak.

Contoh original:

```text
E101: assignment to immutable binding 'count'
  use:  line 4, column 3
  declared immutable: line 1, column 5
```

Nomor line/column hanyalah contoh konvensi. Di dalam compiler, span byte dan identitas file dapat menjadi representasi utama; formatter kemudian mengubah ke baris/kolom.

Error recovery adalah melanjutkan analisis setelah error tertentu agar pengguna mendapat diagnostic lain yang independen dalam satu run. Jangan sekadar menebak tipe benar untuk nama tidak diketahui dan membiarkan artifact output seolah valid.

Gunakan tipe internal Error yang bukan tipe program biasa. Bila lookup gagal, catat undefined name dan beri node Error. Parent Add yang menerima Error dapat mengembalikan Error tanpa diagnostic operand tambahan yang hanya akibat error anak. Checker masih boleh memeriksa operand saudara dan statement berikut untuk error independen.

Contoh (unknown + true) + 3: undefined name merupakan error utama, type mismatch Boolean mungkin juga independen sesuai kebijakan, tetapi menambahkan dua diagnostic Add dari Error dapat menjadi noise. Definisikan policy untuk menghindari cascade sambil tetap menangkap kesalahan lainnya.

Jangan mengubah scope state secara sembarang ketika deklarasi invalid. Bisa memilih memasukkan placeholder Error binding supaya penggunaan berikut tidak memunculkan puluhan undefined name; tetap jangan mengganti binding lama jika duplicate. Scope harus kembali benar saat keluar blok. Gunakan finally atau context manager pada implementasi traversal sehingga exception/error handling tidak meninggalkan push tanpa pop.

Pemulihan hanya untuk meneruskan diagnostic. Jika ada error fatal semantik, jangan berikan modul IR executable sebagai hasil sukses. IDE dapat meminta hasil parsial bertanda tidak valid untuk analisis editor, tetapi pipeline codegen yang menghasilkan artifact harus memeriksa status dan invariant.

## CTE04.08 — Semantic checker tests dan contract

Kontrak antarmuka semantic checker: menerima AST yang sesuai struktur parser dan konteks modul, menghasilkan typed AST bila seluruh aturan statis yang diwajibkan lulus, atau daftar diagnostic dan status gagal. Jangan mengklaim semua input yang lolos bebas crash, UB bahasa rendah, error I/O atau nontermination.

Test positif: program penggunaan nama sah, shadowing sesuai lexical scope, kombinasi tipe valid, dan semua jalur normal menginisialisasi variabel.

Test negatif: duplicate, undefined name, wrong operand, immutable assignment, ambiguous overload, missing return, break di luar loop, baca sebelum assignment. Assert kategori error, span, dan kondisi output gagal, bukan hanya apakah compiler crash.

Boundary test: branch satu return, loop nol iterasi mungkin, overload dua kandidat biaya sama, deklarasi salah dalam scope bersarang, nama sama di dua blok saudara.

Metamorphic test memakai transformasi yang diketahui harus mempertahankan sifat tertentu, misalnya mengganti nama binding dan semua penggunaan yang benar secara konsisten tanpa collision. Program dengan shadowing membutuhkan rename berdasarkan binding ID, bukan search-replace teks global. Jika tipe berubah hanya karena nama diganti tanpa collision, checker mungkin memiliki bug.

Test tidak sama dengan proof. Daftar kasus mendeteksi regresi yang dipilih; aturan inferensi dan induksi struktur menunjukkan hubungan implementasi dengan spesifikasi pada subset yang dapat dipahami. Untuk compiler besar, differential test terhadap compiler/reference yang sesuai versi dapat menambah bukti, tetapi hasil berbeda harus dianalisis sesuai semantik, bukan voting.

### Contoh uji Python mandiri

Model berikut hanya definite assignment pada CFG terstruktur mini yang sudah di-resolve dan typed. Statement memiliki binding ID berupa string untuk ringkas. None menandai tidak ada flow normal. Fungsi memeriksa kedua cabang dari state independen. Flow loop konservatif mengasumsikan nol iterasi mungkin.

<!-- python-test: cte04-definite-assignment -->
```python
def expr_reads(names, definite, errors):
    for name in sorted(names):
        if name not in definite:
            errors.append(("unassigned", name))

def analyze(stmt, definite, errors):
    if definite is None:
        return None
    kind = stmt[0]
    if kind == "read":
        expr_reads(stmt[1], definite, errors)
        return definite
    if kind == "assign":
        _, name, rhs_reads = stmt
        expr_reads(rhs_reads, definite, errors)
        return definite | {name}
    if kind == "seq":
        state = definite
        for child in stmt[1]:
            state = analyze(child, state, errors)
        return state
    if kind == "if":
        _, guard_reads, then, other = stmt
        expr_reads(guard_reads, definite, errors)
        left = analyze(then, definite.copy(), errors)
        right = analyze(other, definite.copy(), errors)
        if left is None:
            return right
        if right is None:
            return left
        return left & right
    if kind == "while":
        _, guard_reads, body = stmt
        expr_reads(guard_reads, definite, errors)
        analyze(body, definite.copy(), errors)
        return definite  # zero iterations may happen
    if kind == "return":
        expr_reads(stmt[1], definite, errors)
        return None
    raise ValueError("unknown statement")

def check(body, initialized):
    errors = []
    state = analyze(body, set(initialized), errors)
    return state, errors

empty = ("seq", [])
put_x = ("assign", "x#1", [])
read_x = ("read", ["x#1"])
ret = ("return", [])
guard = ["b#0"]

both = ("seq", [
    ("if", guard, put_x, put_x),
    read_x
])
state, errors = check(both, {"b#0"})
assert errors == [] and "x#1" in state

partial = ("seq", [
    ("if", guard, put_x, empty),
    read_x
])
assert check(partial, {"b#0"})[1] == [("unassigned", "x#1")]

one_returns = ("seq", [
    ("if", guard, ret, put_x), read_x
])
assert check(one_returns, {"b#0"})[1] == []

zero_loop = ("seq", [
    ("while", guard, put_x), read_x
])
assert check(zero_loop, {"b#0"})[1] == [("unassigned", "x#1")]

self_read = ("assign", "x#1", ["x#1"])
assert check(self_read, set())[1] == [("unassigned", "x#1")]
assert check(ret, set())[0] is None
```

Kode ini mengasumsikan binding, tipe dan mutability sudah sah; tidak menganalisis break/continue maupun efek alias. State assignment tetap diperbarui setelah diagnostic RHS untuk mengurangi error cascade, tetapi seluruh program berstatus gagal bila errors tidak kosong. Tidak boleh memakai state hasil error untuk mengklaim artifact valid. Test positive dan negative memeriksa pertemuan cabang, cabang return, loop mungkin nol, dan RHS sebelum update.

## Latihan bertahap

1. Apa arti coercion?
2. Apa beda cast eksplisit dengan coercion?
3. Apakah semua widening ke float lossless?
4. Mengapa I16 ke I32 lossless dalam model?
5. Apakah I32 ke I16 otomatis sah dalam mini?
6. Operand I16,I32 memilih add16 atau add32?
7. Apa konversi yang disisipkan pada soal 6?
8. Dua operand I16: kandidat mana dipilih dengan biaya exact 0?
9. Kandidat f(I16,I32), f(I32,I16), argumen I16,I16. Apa hasil?
10. Mengapa urutan dictionary tidak boleh memutus ambiguity sembarang?
11. Apa definite assignment?
12. State D berisi apa?
13. Apakah nama ada dan tipe benar menjamin nilai terinisialisasi?
14. X belum terinisialisasi; x=x+1 sah?
15. Mengapa RHS diperiksa sebelum update D?
16. Pada if, state then {x,y}, else {y,z}. Gabungan?
17. Mengapa union bukan operasi yang tepat untuk definite assignment?
18. Jika then return, else menginisialisasi x, apakah x pasti pada gabungan normal?
19. Apa beda state None dan set kosong?
20. While umum menginisialisasi x dalam body, x belum pasti sebelum loop. Apakah pasti setelah loop?
21. Mengapa break tidak sama dengan return?
22. Break di luar loop mini: error apa?
23. Apa pemeriksaan dasar nonvoid function terhadap fall-through?
24. Apakah checker ini membuktikan semua program berhenti?
25. Apa typed AST?
26. Mengapa konversi dibuat eksplisit pada node?
27. Sebut tiga komponen diagnostic yang berguna.
28. Apa tujuan recovery?
29. Apakah Error merupakan tipe program yang sah untuk artifact sukses?
30. Mengapa cascading diagnostics bisa membingungkan?
31. Mengapa pop block harus tetap terjadi saat exception?
32. Apakah hasil parsial boleh dianggap executable sukses?
33. Apa target positive test?
34. Apa target negative test?
35. Mengapa assert kategori error, bukan hanya crash?
36. Beri boundary test pada if dengan return.
37. Apa arti metamorphic test?
38. Mengapa rename harus berdasarkan binding ID ketika shadowing?
39. Apakah satu test runtime cukup membuktikan semua aturan semantik?
40. Apa asumsi model Python definite assignment terkait tipe?

## Pembahasan latihan

**1.** Konversi implisit yang diizinkan aturan bahasa.

**2.** Cast ditulis eksplisit programmer; coercion disisipkan checker berdasarkan aturan.

**3.** Tidak. Float dengan precision terbatas tidak mewakili seluruh integer besar secara tepat.

**4.** Semua nilai integer signed 16 bit terdapat dalam domain signed 32 bit.

**5.** Tidak, butuh aturan/pemeriksaan eksplisit.

**6.** Add32.

**7.** Konversi operand pertama dari I16 ke I32.

**8.** Add16 biaya nol, lebih kecil dari add32 biaya dua.

**9.** Ambiguous, kedua biaya satu.

**10.** Semantik harus ditentukan spesifikasi, bukan kebetulan detail hash/order implementasi.

**11.** Bukti analisis bahwa nilai pasti terinisialisasi sebelum dibaca pada semua jalur normal relevan.

**12.** ID binding yang pasti terinisialisasi.

**13.** Tidak.

**14.** Tidak, RHS mencoba membaca nilai lama.

**15.** Assignment baru belum terjadi ketika RHS dievaluasi.

**16.** $\{y\}$.

**17.** Union hanya menyatakan ada pada salah satu jalur, tidak pada semua.

**18.** Ya pada jalur normal yang mencapai gabungan, karena then tidak mencapai.

**19.** None tidak ada flow normal; set kosong flow ada tapi tidak ada nilai pasti.

**20.** Tidak, loop dapat nol iterasi.

**21.** Break keluar dari target loop, return mengakhiri fungsi.

**22.** Semantic constraint violation tanpa target loop.

**23.** Tolak jalur yang mungkin selesai normal tanpa nilai return sesuai tipe.

**24.** Tidak, termination umum bukan hasil analisis sederhana.

**25.** AST dengan tipe, binding dan annotation semantik yang relevan.

**26.** Downstream mengetahui semantik yang dipilih tanpa menebak ulang.

**27.** Kode error, pesan, span utama; lokasi deklarasi terkait bila relevan.

**28.** Melanjutkan analisis untuk menemukan error independen tanpa berpura-pura program valid.

**29.** Tidak, placeholder internal.

**30.** Satu kesalahan akar dapat menghasilkan banyak pesan turunan tanpa informasi baru.

**31.** Agar lexical environment kembali ke ancestor dan nama scope invalid tidak bocor.

**32.** Tidak bila status semantic gagal.

**33.** Program legal memenuhi kontrak diterima.

**34.** Program ilegal ditolak dengan diagnostic sesuai.

**35.** Crash bisa menandai bug compiler, bukan penolakan yang benar.

**36.** Then return, else menginisialisasi x, pembacaan x setelah if harus diterima.

**37.** Uji sifat yang harus tetap benar setelah transformasi input yang ditentukan.

**38.** Spelling sama dapat mewakili beberapa binding berbeda.

**39.** Tidak.

**40.** Binding telah di-resolve, tipe/mutability telah diperiksa; model hanya state inisialisasi terstruktur.

## Evaluasi mandiri

Empat poin per soal, target 32 dari 40.

1. Dengan coercion I16->I32 biaya 1 dan exact biaya 0, hitung biaya kandidat add16 dan add32 untuk argumen I16,I16 serta I32,I16. Jelaskan hasil.
2. Beri contoh overload ambiguity dua signature berbeda, dan jelaskan mengapa memilih kandidat pertama salah tanpa aturan tie-break.
3. Buktikan bahwa definite assignment pada dua cabang normal memerlukan irisan.
4. Pada var x; if(b){x=1;} else{return 0;} return x;, jelaskan state normal dan mengapa pembacaan sah.
5. Pada var x; while(b){x=1;} return x;, mengapa checker konservatif menolak?
6. Jelaskan perbedaan missing return pada nonvoid dan pembuktian termination.
7. Untuk unknown + true + 2, jelaskan strategi Error placeholder serta diagnostic yang dilaporkan.
8. Rancang kontrak artifact ketika semantic checker memiliki error, termasuk hasil parsial IDE.
9. Rancang tiga negative/boundary tests untuk checker mini (nama, tipe, flow) dan kondisi assert yang diharapkan.
10. Jelaskan apa yang terjadi pada program uji self_read dan one_returns serta mengapa keduanya menguji bug berbeda.

## Pembahasan evaluasi

**1.** I16,I16: add16 biaya 0+0=0; add32 1+1=2; pilih add16. I32,I16: add16 invalid karena I32->I16 dilarang; add32 biaya 0+1=1, pilih add32 dengan coercion argumen kedua.

**2.** F(I16,I32) dan F(I32,I16), argumen I16,I16. Masing-masing membutuhkan satu coercion sehingga seri. Kontrak mini memberi diagnostic ambiguous. Memilih berdasarkan urutan insertion membuat keputusan bukan fungsi aturan bahasa; perubahan nonsemantik struktur tabel bisa mengubah hasil.

**3.** Untuk nilai x pasti setelah gabungan, setiap jalur normal dari masing-masing cabang harus menginisialisasi x. Berarti x pasti pada then dan pada else. Secara himpunan ini $x\in D_{\rm then}\cap D_{\rm else}$. Jika x hanya pada salah satu, cabang lain memberi kemungkinan belum diinisialisasi. Maka union tidak sound untuk klaim pasti.

**4.** Then mempunyai state normal dengan x. Else return menghasilkan None, tidak ada flow normal. Gabungan menggunakan state then saja, bukan irisan dengan set kosong. Maka setiap jalur yang mencapai pembacaan terakhir sudah menginisialisasi x.

**5.** Ada jalur kondisi b false sejak awal, sehingga body tidak pernah dijalankan. Pada jalur tersebut x belum terinisialisasi. Tanpa bukti bahwa loop harus dieksekusi dan mencapai exit tertentu, state setelah loop tidak boleh menambahkan x hanya karena assignment dalam body.

**6.** Missing return memeriksa kemungkinan body mencapai akhir normal tanpa nilai yang diwajibkan. Termination bertanya apakah eksekusi berakhir untuk input tertentu atau semua input. Loop tak berhingga tidak jatuh ke akhir, tetapi juga tidak berhenti. Checker konservatif ini tidak menyelesaikan termination umum.

**7.** Lookup unknown gagal: catat undefined name dengan span. Beri node Error. Checker dapat tetap memeriksa literal true dan menemukan mismatch independen sesuai policy, tetapi tidak melaporkan diagnostic berulang di parent hanya karena menerima Error child. Hasil semantic gagal.

**8.** Bila error fatal ada, codegen executable tidak dipanggil sebagai hasil sukses; return status gagal dan diagnostic. IDE boleh menerima AST parsial dengan Error node untuk fitur editor, ditandai tidak valid sebagai artifact program. Pemakai tidak boleh mencampur hasil parsial dan typed AST final.

**9.** Nama: Name(missing) pada env tanpa binding, assert code undefined dan span tepat. Tipe: Add(Bool,Int), assert wrong operand dan output gagal. Flow: if b then x=1 else kosong; read x, assert unassigned x. Tambahkan kasus cabang return agar checker tidak salah menolak jalur normal yang sah.

**10.** Self_read memeriksa RHS x sebelum x masuk state definite, jadi harus menghasilkan diagnostic unassigned. One_returns menggabungkan satu cabang tanpa flow normal dan cabang assignment x; pembacaan harus sah. Kasus pertama menguji urutan transfer state; kedua menguji merge dan state None berbeda dari empty set.

## Kredit dan batas cakupan sumber

K39: Saman Amarasinghe, MIT 6.035 Spring 2010, [Lecture 6 Semantic analysis](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/275980aad79ddb35c3872f07019d3278_MIT6_035S10_lec06.pdf), slide 14–19 (static checks), 35–43 (equivalence, coercion, cast, overload), 45–59 (descriptor, load/store, return dan conditional checking). Catatan: contoh widening integer ke float tidak menjamin ketepatan setiap nilai pada format finite precision; naskah menjelaskan batas tersebut.

K41: Cornell CS4120 Spring 2022, [Type Systems](https://www.cs.cornell.edu/courses/cs4120/2022sp/notes/typesystems/) (statement rules, top-level context, return/non-fall-through) dan [Semantic Analysis and Symbol Tables](https://www.cs.cornell.edu/courses/cs4120/2022sp/notes/semantic/). Algoritme definite assignment terstruktur, recovery policy, ranking overload mini dan test merupakan pengembangan original. Tidak mengklaim algoritme ini menangani seluruh aturan C/C++, inferensi kompleks, exception, ataupun CFG dataflow umum.
