# Bab 2.1 B — Manajemen prefiks, literal dan diagnostic lexer

Recognizer pada bagian A menjawab jenis suatu kata. Scanner produksi perlu memecah seluruh file menjadi token tanpa kehilangan data, memakai aturan konflik, memberi lokasi error, dan bertahan terhadap input yang buruk.

## CTE02.05 — Maximal munch, prioritas dan error recovery

**Maximal munch** berarti mengonsumsi prefiks legal terpanjang mulai dari posisi sekarang. Jika dua rule menerima panjang yang sama, gunakan prioritas lexical yang ditetapkan. Prioritas tidak boleh mengalahkan panjang yang lebih besar.

Contoh lexer memiliki token EQ "=" dan EQEQ "==". Input "===" menghasilkan EQEQ "==" lalu EQ "=", bukan tiga EQ. Untuk rule LET "let" dan ID [A-Za-z_][A-Za-z_0-9]*, "let" dapat menjadi LET karena prioritas; "letdown" adalah ID karena panjang 7 melebihi panjang keyword 3.

Jangan berhenti ketika menemukan accepting state pertama, sebab state menerima masih mungkin diperpanjang. Jangan juga mengonsumsi semua karakter yang dilihat saat mencari token. Simpan last_accept berupa (end,kind/action). Saat transisi gagal atau EOF, kembalikan posisi commit ke end itu.

Contoh pola A="a", LONG="abc". Input "abx". Setelah a, state menerima A; b memperpanjang kandidat LONG tetapi belum menerima; x gagal. Commit A span [0,1), bukan "ab". Mulai scan lagi dari b. Karena b tidak bisa memulai token menurut dua rule ini, error b lalu x. Tidak ada karakter yang hilang.

Algoritma scanner tabel partial, posisi begin:

1. q = start, j = begin, last = absent.
2. Pada j kurang dari panjang sumber, cari transisi untuk karakter j. Jika tidak ada/dead, berhenti; jika ada, maju j dan q.
3. Jika q memiliki label accept, catat last=(j,label).
4. Jika last ada, emit/skip sesuai label, set begin=end(last). Jika tidak ada, emit ERROR satu unit input dan begin naik satu.
5. Saat begin mencapai panjang input, emit satu EOF.

Invariant inner scan: q mewakili state DFA untuk prefix sumber [begin,j); last menyimpan accepting prefix terpanjang yang telah terlihat. Ketika dead tercapai, tidak ada extension yang dapat menjadi accept (semua suffix masih dead). Jika EOF tercapai, tidak ada karakter lagi. Maka last secara kontrak adalah prefiks legal terpanjang; jika tidak ada, recover. Invariant outer: seluruh prefix sebelum begin telah diklasifikasikan sebagai token, trivia, atau error; begin selalu naik. EOF berhenti.

Lexer dapat memilih coalescing error span daripada satu karakter. Misalnya unterminated string sampai newline menjadi satu error, lalu newline sebagai sync. Namun aturan recovery tidak boleh membuang awal token sah tanpa keputusan dan diagnostic. Recovery bukan menganggap program pasti valid; hasil yang berisi error digunakan untuk laporan lanjutan.

### Batas biaya

DFA mengenali kata panjang n dengan n transisi, tetapi lexer maximal munch yang memindai mundur bisa kuadratik. Contoh orisinal rule X="xy", BIG=(xy)*"z", input "xy" berulang k tanpa z. Dari posisi pertama, scanner menyusuri seluruh suffix, lalu kembali ke accept X panjang2. Hal sama di suffix berikutnya. Total kerja sekitar 2k+2(k−1)+...+2 = O(k²).

Solusi praktis: rancang rule yang tidak menimbulkan rewind panjang untuk workload, gunakan buffering yang benar, atau memoize pasangan state dan posisi yang terbukti hopeless (tidak ada accepting suffix lagi dari pasangan itu). Cornell mencatat teknik Reps ini. Dengan DFA tetap dan sumber finite, paling banyak |Q|·n pasangan; penanganan worklist/cache dan implementasi rewind harus benar sebelum mengklaim linear. Jangan mengganti dengan first-match yang mengubah kontrak.

Alternatif NFA simulation mempertahankan set state per karakter; menghindari exponential backtracking internal pada regex regular, tetapi tetap perlu longest-prefix dan biaya rescan. Bedakan biaya satu matching dari membagi seluruh teks.

## CTE02.06 — Literal, keyword, identifier dan preprocessing boundary

Literal adalah representasi nilai langsung dalam sumber. Identifier adalah nama yang digunakan grammar; keyword adalah lexeme yang dipesan bahasa. **Keyword boundary** harus diperiksa pada akhir kandidat identifier. Karena itu lookup keyword setelah matching ID penuh sering lebih mudah daripada percabangan karakter keyword satu per satu.

Pada bahasa contoh, huruf ASCII/underscore sebagai awal dan digit boleh sesudahnya. Jangan diam-diam memakai metode isalpha() Python karena menerima lebih banyak Unicode daripada grammar. Jika bahasa mengizinkan Unicode identifier, tentukan normalisasi, property Unicode versi tertentu, dan kebijakan confusable; jangan menganggap semua huruf Unicode setara dengan ASCII.

Literal integer bisa memiliki tanda, radix, suffix, separator menurut bahasa. Dalam desain Luma, minus merupakan token terpisah dan INT hanya digit ASCII. Lexeme panjang masih legal secara pola, tetapi konversi angka punya range. Contoh batas signed 16 bit, literal 40000 tidak muat; keputusan memberi error saat lexing atau memakai integer exact hingga semantic checking adalah kontrak berbeda.

Untuk string literal, delimiter quote bukan bagian data hasil decode. Escape sequence berarti karakter berikut mempunyai interpretasi khusus. Tentukan list escape; jangan menghapus backslash sebelum mengetahui aturan.

Contoh bentuk teks string:

```text
"ab\n"
```

Lexeme berisi quote, a,b, backslash,n, quote (enam code point); decode menjadi tiga unit a,b,newline pada model kita. Invalid escape seperti \q harus ditolak jika grammar tidak mengizinkannya. EOF sebelum quote penutup menghasilkan diagnostic pada span sejak pembuka. Newline yang tidak diizinkan dapat menjadi titik recovery.

Comment satu baris dapat dilompati sampai tetapi tidak termasuk newline; comment nested tanpa batas bukan regular language sederhana karena butuh kedalaman. Untuk quote/comment, **lexer mode** atau start condition mengubah rule aktif: slash di string bukan pembuka comment, misalnya. Mode stack dapat mengelola interpolasi/nesting menurut bahasa, tetapi kapasitas/depth harus dipikirkan.

### Preprocessing boundary

C bukan sekadar menjalankan lexer biasa pada file mentah dan langsung mengirim parser. WG14 N3096 menjelaskan translation phases: line splicing, preprocessing tokenization/whitespace/comment, directive dan macro expansion, kemudian token bahasa dan syntax/semantics. Preprocessing number (pp-number) lebih permisif daripada token numeric akhir. Contoh 1e+ dapat menjadi pp-number tetapi gagal sebagai konstanta C jika tidak memenuhi grammar token setelah preprocessing. Jangan menyimpulkan lexical grammar C final dari preprocessor lexer saja.

Macro menghasilkan token dan dapat memiliki lokasi spelling dan lokasi ekspansi berbeda. ## melakukan token concatenation sesuai constraint; bukan sekadar menggabungkan string arbitrer yang selalu valid. String literal adjacent dapat dikombinasikan pada fase yang ditetapkan standar. Full C preprocessor dibahas sebagai subsistem compiler tersendiri, tidak diimplementasikan dalam fixture.

Kontrak Luma berikut sengaja tidak mengimplementasikan preprocessing, comments, Unicode identifiers, atau string literals. Kita menguji subset kecil secara menyeluruh terlebih dahulu. Penambahan mode string atau comment perlu tes baru, tidak boleh disebut supported hanya dari exposition.

## CTE02.07 — Implementasi lexer deterministik dan tests

Kita tulis DFA kecil secara eksplisit. State START, WORD, NUMBER, ONE_EQ, TWO_EQ, PLUS, SEMI, SPACE. WORD loop untuk huruf/underscore/digit; NUMBER loop digit; ONE_EQ menerima EQ dan dapat memperpanjang menjadi TWO_EQ. SPACE menerima kelompok whitespace; action skip.

Metadata Token menggunakan dataclass frozen; immutable record mengurangi perubahan implisit setelah emit. kind, lexeme, start,end. ERROR satu karakter; EOF span kosong.

<!-- python-test: maximal-munch-spans -->
```python
from dataclasses import dataclass
from itertools import product

@dataclass(frozen=True)
class Token:
    kind: str
    text: str
    start: int
    end: int

def is_letter(c):
    return "a" <= c <= "z" or "A" <= c <= "Z" or c == "_"

def is_digit(c):
    return "0" <= c <= "9"

def step(q, c):
    if q == "START":
        if is_letter(c):
            return "WORD"
        if is_digit(c):
            return "NUMBER"
        if c in " \t\n":
            return "SPACE"
        return {"=": "ONE_EQ", "+": "PLUS",
                ";": "SEMI"}.get(c)
    if q == "WORD" and (is_letter(c) or is_digit(c)):
        return q
    if q == "NUMBER" and is_digit(c):
        return q
    if q == "SPACE" and c in " \t\n":
        return q
    if q == "ONE_EQ" and c == "=":
        return "TWO_EQ"
    return None

ACCEPT = {
    "WORD": "ID", "NUMBER": "INT", "SPACE": "WS",
    "ONE_EQ": "EQ", "TWO_EQ": "EQEQ",
    "PLUS": "PLUS", "SEMI": "SEMI",
}

def scan(text, transition=step, accept=ACCEPT, keywords=True):
    out = []
    begin = 0
    while begin < len(text):
        q, j, last = "START", begin, None
        while j < len(text):
            dest = transition(q, text[j])
            if dest is None:
                break
            q = dest
            j += 1
            if q in accept:
                last = (j, accept[q])
        if last is None:
            end, kind = begin + 1, "ERROR"
        else:
            end, kind = last
        assert begin < end <= len(text)
        lexeme = text[begin:end]
        if keywords and kind == "ID" and lexeme == "let":
            kind = "LET"
        if kind != "WS":
            out.append(Token(kind, lexeme, begin, end))
        begin = end
    out.append(Token("EOF", "", begin, begin))
    return out

def kinds(text):
    return [(t.kind, t.text) for t in scan(text)]

assert kinds("let total = 31 + count;") == [
    ("LET", "let"), ("ID", "total"), ("EQ", "="),
    ("INT", "31"), ("PLUS", "+"), ("ID", "count"),
    ("SEMI", ";"), ("EOF", ""),
]
assert kinds("letdown===_p2") == [
    ("ID", "letdown"), ("EQEQ", "=="), ("EQ", "="),
    ("ID", "_p2"), ("EOF", ""),
]
assert kinds("é 1@") == [
    ("ERROR", "é"), ("INT", "1"), ("ERROR", "@"),
    ("EOF", ""),
]
assert scan("") == [Token("EOF", "", 0, 0)]
assert scan("a \t==")[1] == Token("EQEQ", "==", 3, 5)

# Independent rule oracle: enumerate every prefix, check
# the lexical shape directly, then choose maximum length.
def oracle_kind(word):
    if word == "let":
        return "LET"
    if word and is_letter(word[0]) and all(
            is_letter(c) or is_digit(c) for c in word):
        return "ID"
    if word and all(is_digit(c) for c in word):
        return "INT"
    if word and all(c in " \t\n" for c in word):
        return "WS"
    return {"=":"EQ", "==":"EQEQ", "+":"PLUS",
            ";":"SEMI"}.get(word)

def oracle(text):
    tokens = []
    i = 0
    while i < len(text):
        matches = [(j, oracle_kind(text[i:j]))
                   for j in range(i+1, len(text)+1)]
        legal = [(j,k) for j,k in matches if k is not None]
        end, kind = max(legal) if legal else (i+1,"ERROR")
        if kind != "WS":
            tokens.append(Token(kind,text[i:end],i,end))
        i = end
    return tokens+[Token("EOF","",i,i)]

for n in range(5):
    for letters in product("a1= @", repeat=n):
        text = "".join(letters)
        assert scan(text) == oracle(text)

# A="a", LONG="abc": after consuming b the DFA is not
# accepting. When x fails, rewind to position after a.
edges = {("START","a"):"A", ("A","b"):"AB",
         ("AB","c"):"ABC"}
special = scan("abx", lambda q,c: edges.get((q,c)),
               {"A":"SHORT", "ABC":"LONG"}, False)
assert special == [
    Token("SHORT","a",0,1), Token("ERROR","b",1,2),
    Token("ERROR","x",2,3), Token("EOF","",3,3),
]
```

Oracle memakai enumerasi semua prefix (lambat tetapi sederhana untuk input kecil), tidak menyalin transition table. Alphabet uji "a1= @" memiliki 5 karakter dan length 0..4, total 1+5+25+125+625=781 string. Kasus keyword, span, empty, invalid Unicode dan rewind diuji terpisah. Ini rancangan fixture CI Python, bukan klaim sudah dieksekusi.

### Rencana pengujian produksi

Golden test membandingkan jenis, lexeme, span, dan diagnostic, bukan hanya jumlah token. Tambahkan:

- Keyword tepat dan keyword-prefix identifier.
- Operator prefix berkompetisi; EOF tepat setelah setiap state.
- Empty source, whitespace panjang, comment ends-at-EOF.
- Invalid character dan recovery tetap maju.
- Decimal malformed, batas angka, invalid escape, unterminated literal.
- CRLF/tab/Unicode sesuai unit offset bahasa.
- Input besar dan rule rewind panjang untuk profil; ukur waktu dengan sumber tetap, bukan menjanjikan setiap regex linear.

Property test: token span valid dan monoton; merge token/trivia/error menurut kebijakan dapat merekonstruksi source. Jangan menyebut reconstruction jika trivia dibuang dan tidak ada mekanisme menyimpan gap. Model scanner di sini tidak menyimpan trivia, tetapi source asli tetap ada dan gap dapat diperiksa.

K40 Kaleidoscope memakai token lookahead global agar tutorial singkat. Pada lexer nyata, state sebaiknya milik instance (atau konteks eksplisit), sehingga dua sumber dapat diproses tanpa saling menimpa metadata. Lexer dan parser dapat dihubungkan melalui token buffer/pull iterator; pilih kontrak EOF yang jelas. Jangan menggunakan recursion per comment-line untuk file besar tanpa memikirkan stack.

### Kredit sumber

K41 Cornell CS4120 S23 [Automating Lexical Analysis](https://www.cs.cornell.edu/courses/cs4120/2023sp/notes/leximpl/), Building an efficient lexer, backtracking dan Reps memoization actual. K39 MIT6.035 S10 [Lecture 2](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/c6ce16f57edc535c1d0e425095be68e9_MIT6_035S10_lec02.pdf), PDF pp37–39 lexical categories; K40 LLVM21.1.8 pinned [LangImpl01.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/tutorial/MyFirstLanguageFrontend/LangImpl01.rst) actual bagian The Lexer, keterbatasan number checking/global state. K23 [WG14 N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), 5.1.1.2 translation phases, 6.4.8 preprocessing numbers, 6.10.4 macro replacement. Fixture, grammar dan contoh asli; full preprocessor/Dragon/Cooper/Appel bukan cakupan klaim.

## Latihan bertahap

1. EQ dan EQEQ, input `==`?
2. Input `===`?
3. LET dan ID menerima sama panjang let. Apa penentu?
4. Input `let2`?
5. Input A='a', LONG='abc', `abx`, commit pertama?
6. Kapan last_accept diperbarui?
7. Apa dilakukan jika tidak ada last_accept?
8. EOF saat state nonaccept tetapi last_accept ada?
9. Mengapa kembali ke terakhir accepting bukan posisi dead?
10. Apakah maximal munch menjamin scanner seluruh file linear?
11. Pada rule xy dan (xy)*z, input xy berulang tanpa z, apa lexing yang benar?
12. Apa pasangan memoization hopeless?
13. Lexer ASCII memakai Python isalpha, apa masalah?
14. Token ID `_q3` valid?
15. Apakah nilai -42 harus satu token literal?
16. Mengapa lexer boleh menunda konversi integer literal?
17. String teks `"ab\n"` memiliki berapa unit decoded pada grammar contoh?
18. Invalid escape \q jika tidak dikenal?
19. Comment slash di dalam string harus dipahami sebagai comment?
20. Nested comment tak terbatas cukup regex regular sederhana?
21. Apa beda pp-number dan numeric token C akhir?
22. Output macro perlu source metadata apa?
23. Apakah token concatenation ## selalu menghasilkan token legal?
24. Apakah fixture mengimplementasikan string literal dan preprocessor?
25. DFA WORD menerima setelah karakter awal. Digit berikutnya?
26. DFA NUMBER membaca huruf. Apa tindakan?
27. Fixture input `a1=9` kind?
28. Fixture input `123abc` kind?
29. Fixture input `a @ b`?
30. Fixture input kosong?
31. Fixture input whitespace saja '  '?
32. Fixture span EQEQ pada `a ==b`?
33. Fixture span ERROR pada `a@`?
34. Apakah Token frozen membuat seluruh compiler thread-safe?
35. Golden test perlu bandingkan apa?
36. Mengapa oracle enumerasi prefix berguna?
37. Berapa string alphabet 5 length0..4?
38. Jika lexer discard whitespace, apakah output token sendiri merekonstruksi seluruh source?
39. Mengapa last_accept disimpan sebagai end index?
40. Global state lexer tutorial kelemahannya?

## Evaluasi mandiri

1. Trace scanner `let===a`, sertakan span.
2. Dengan rule A='a', LONG='abc', input `ab` berakhir EOF. Apa token?
3. Buktikan maximal munch dari invariant last_accept dan dead transition.
4. Jelaskan kuadratik pada xy berulang k tanpa z dan strategi menghindarinya.
5. Spesifikasi string literal mengizinkan \n, \t, \\, \"; input quote terbuka tanpa penutup saat EOF. Diagnostic?
6. Pola identifier ASCII: bandingkan `let`, `letx`, `_1`, `é`.
7. Jelaskan mengapa 1e+ sebagai pp-number belum pasti numeric literal C.
8. Rancang tes untuk bug lexer berhenti di accepting pertama.
9. Sumber `x\t@` dalam Python code-point offsets. Token dan diagnostic range?
10. Beri tiga klaim yang tidak sah hanya karena fixture 781 kombinasi lulus.

## Pembahasan latihan

1. EQEQ, panjang dua.

2. EQEQ lalu EQ.

3. Prioritas atau klasifikasi keyword setelah ID.

4. ID utuh, panjang lebih besar.

5. SHORT 'a', bukan ab.

6. Setiap mencapai state berlabel accept setelah konsumsi simbol.

7. Laporkan error dan konsumsi setidaknya satu unit.

8. Commit sampai last_accept, rescan sisa.

9. Hanya accepting prefix terbukti legal, suffix lookahead harus diproses.

10. Tidak; rewind bisa mengulang suffix kuadratik.

11. Serangkaian token XY; naive scan membaca jauh lalu rewind.

12. State DFA dan posisi sumber yang tidak memiliki accepting extension.

13. Mengizinkan huruf Unicode di luar grammar jika tidak dibatasi.

14. Ya.

15. Tergantung grammar; di Luma MINUS terpisah (subset fixture belum mengimplementasikan).

16. Pola benar tidak menjamin representable; semantic type/range mungkin ditentukan kemudian.

17. 3: a,b,newline.

18. Diagnostic dan recovery sesuai kontrak.

19. Tidak; mode string menentukan rule aktif.

20. Tidak; butuh mekanisme kedalaman.

21. Preprocessing number lebih permisif; belum menjamin konstanta legal.

22. Spelling span dan expansion location/trace.

23. Tidak; constraint preprocessing harus dipenuhi.

24. Tidak, secara eksplisit di luar subset.

25. Loop WORD.

26. Tidak ada transisi; commit NUMBER terakhir, mulai token berikut.

27. ID, EQ, INT, EOF.

28. INT 123, ID abc, EOF; grammar dapat memilih kebijakan lain.

29. ID a, ERROR @, ID b, EOF.

30. EOF span [0,0).

31. EOF span [2,2), whitespace di-skip.

32. [2,4).

33. [1,2).

34. Tidak; hanya record token immutable, konteks lain mungkin shared.

35. Kind, lexeme, lokasi dan diagnostic sesuai kontrak.

36. Sederhana secara logika dan independen dari transition table untuk input kecil.

37. 781.

38. Tidak; butuh trivia/source dan gap.

39. Memungkinkan commit tepat tanpa kehilangan lookahead.

40. Sumber/instance bersamaan dapat saling menimpa state dan metadata; context eksplisit lebih jelas.

## Pembahasan evaluasi

1. LET[0,3), EQEQ[3,5), EQ[5,6), ID[6,7), EOF[7,7).

2. A a span[0,1), ERROR b span[1,2), EOF[2,2), karena state AB belum accept.

3. last menyimpan accepting prefix terpanjang selama scan; jika dead, semua kelanjutan gagal, jika EOF tak ada kelanjutan. Maka pilihan terakhir maksimal; tie diputus metadata.

4. Panjang suffix yang dicoba 2k,2(k−1),...,2; total k(k+1). Memoize hopeless state-position atau rancang rule yang membatasi rewind; jangan mengubah maximal munch secara diam-diam.

5. Unterminated string dari opening quote sampai EOF, jangan commit STRING valid, hasil error dan berhenti/recover sesuai kontrak.

6. LET, ID, ID, error Unicode pada subset ini. Keyword lookup setelah identifier lengkap.

7. Pp-number adalah unit token preprocessing yang grammar lebih luas; setelah fase ekspansi dan konversi token, bentuk final harus memenuhi constant grammar atau mendapat diagnostic.

8. Pakai `===` expected EQEQ+EQ dan `letdown` expected ID utuh. Bug first-accept akan memecah menjadi EQ/EQ/EQ atau ID pendek.

9. ID x [0,1), tab dilewati, ERROR @ [2,3), EOF [3,3). Kolom visual tab bisa berbeda.

10. Tidak membuktikan support full C preprocessing, semua Unicode/string literals, atau jaminan linear/performance semua workload. Ia hanya menguji subset dan input domain tertentu.
