# Bab 8.1 A — Mesin virtual bytecode

Dalam bab sebelumnya, program dibaca sebagai struktur bahasa. Sekarang kita menentukan sebuah mesin yang menafsirkan instruksi yang sudah dikompilasi. Kita tidak sedang membuat CPU fisik.

## PLD08.01 — Encoding instruksi bytecode

*Bytecode* berasal dari byte dan code: urutan instruksi yang disimpan, lazimnya dalam satuan byte. Opcode menyatakan operasi; operand instruksi menyatakan parameter yang diperlukan operasi tersebut.

Kita tentukan protokol sendiri, bukan format Lox atau JVM:

- 1, i: CONST, mendorong konstanta indeks i.
- 2: ADD, menjumlahkan dua integer.
- 3: SUB, mengurangkan dua integer.
- 4, t: JUMP, melompat ke offset byte absolut t.
- 5, t: JZ, mengeluarkan satu integer dan melompat bila nol.
- 6: HALT, menyelesaikan fungsi utama dengan satu nilai.

Konstanta disimpan terpisah. Jika pool adalah [6, 11], bytecode [1,1,1,0,3,6] berarti memuat 11, memuat 6, mengurangi, lalu selesai. Byte pada offset 1 adalah operand, bukan opcode berikutnya.

Disassembler memecahkan urutan menjadi instruksi. Panjang instruksi ditentukan opcode; jika operand terpotong, format harus ditolak. Indeks satu byte hanya memuat 0–255. Encoding dua lebar atau format variabel memungkinkan tabel lebih besar, dengan kompleksitas decoding tambahan. Untuk format multibyte, tentukan byte order secara eksplisit.

Pemetaan offset instruksi ke baris sumber membantu diagnosis. Metadata dapat disimpan terpisah dari jalur decoding dan dikompresi sebagai rentang offset dengan baris sama.

## PLD08.02 — Stack effect dan disiplin operand

Stack merupakan tumpukan LIFO (*last in, first out*). Kita tulis bagian bawah di kiri, pucuk di kanan.

```math
S=[\,],\quad [11],\quad [11,6],\quad [5].
```

SUB mengeluarkan kanan dahulu, lalu kiri. Jika urutannya terbalik, hasil menjadi −5, bukan 5.

Stack effect adalah perubahan jumlah elemen. CONST memiliki efek +1; ADD dan SUB membutuhkan minimal dua nilai dan berefek −1; JZ membutuhkan satu nilai dan berefek −1. Perubahan bersih saja belum mencukupi: operasi dengan efek −1 mungkin memerlukan dua nilai.

Pada setiap titik yang dicapai, kedalaman harus nonnegatif. Untuk model kita, HALT membutuhkan tepat satu nilai. Mesin lain mungkin mempunyai kontrak berbeda.

## PLD08.03 — Dispatch loop dan keadaan mesin

*Dispatch* berarti mengarahkan pekerjaan sesuai opcode. VM menyimpan instruction pointer (IP), stack nilai, konstanta, kode dan status eksekusi.

Satu langkah:

1. Baca opcode pada IP.
2. Decode operand yang diperlukan.
3. Tentukan IP penerus normal.
4. Jalankan efek operasi. Cabang dapat mengganti IP penerus.
5. Berhenti atau ulangi.

Tracing merekam offset dan stack untuk diagnosis. Logging bisa memengaruhi biaya runtime. Angka waktu dari suatu interpreter tidak membuktikan kinerja semua VM.

## PLD08.04 — Mesin stack dan mesin register

VM register menyebut slot virtual eksplisit, misalnya SUB r2,r0,r1, sedangkan VM stack menggunakan dua nilai di puncak.

Misalkan r0=11, r1=6. Bentuk register menyimpan 5 di r2. Bentuk stack mendorong 11,6 lalu SUB. Register virtual bukan register CPU sungguhan.

VM stack bisa memakai encoding pendek tetapi membutuhkan lebih banyak instruksi pemindahan nilai. Mesin register sering memakai operand lebih lebar dan mengurangi dispatch. Keduanya tetap membutuhkan kebijakan penyimpanan nilai dan compiler yang benar. Tidak ada jaminan pemenang universal.

## PLD08.05 — Jump dan verifikasi bytecode

Cabang tak bersyarat memilih target langsung. Cabang bersyarat memilih target berdasarkan nilai. Dalam mesin kita, JZ mengonsumsi kondisi; mesin lain seperti clox dapat mempertahankan kondisi sampai instruksi POP eksplisit.

Jump target harus merupakan awal instruksi, bukan byte operand. Untuk offset relatif, tetapkan apakah basisnya awal atau akhir instruksi. Jika basis akhir instruksi offset 10 dan displacement −6, targetnya 4.

Verifier menjalankan analisis tinggi stack pada graf kendali. Mulai tinggi nol. Propagasi tinggi melalui setiap instruksi. Pada join, tinggi datang harus sama menurut kontrak VM kita. Loop yang menaikkan stack setiap iterasi harus ditolak karena tinggi header tidak konsisten.

Verifier berikut memeriksa seluruh encoding, target dan fallthrough, lalu tinggi stack node reachable. Mesin membatasi langkah agar tes program tak berhingga tidak menggantung. Ini VM integer kecil, bukan sandbox produksi, bukan Lox.

<!-- python-test: pld08-bytecode-vm -->
```python
from collections import deque
WIDTH = {1:2, 2:1, 3:1, 4:2, 5:2, 6:1}
def verify(code, constants):
    if not code or any(type(b) is not int or not 0 <= b <= 255 for b in code):
        raise ValueError("byte format")
    if any(type(v) is not int for v in constants):
        raise ValueError("integer constants")
    ins, p = {}, 0
    while p < len(code):
        op = code[p]
        if op not in WIDTH or p+WIDTH[op] > len(code):
            raise ValueError("decode")
        n = p+WIDTH[op]
        arg = code[p+1] if WIDTH[op] == 2 else None
        if op == 1 and arg >= len(constants):
            raise ValueError("constant")
        ins[p] = (op,arg,n)
        p = n
    def targets(op,a,n):
        return [] if op == 6 else [a] if op == 4 else [a,n] if op == 5 else [n]
    for op,a,n in ins.values():
        if any(t not in ins for t in targets(op,a,n)):
            raise ValueError("target")
    heights, q = {0:0}, deque([0])
    while q:
        p=q.popleft()
        h=heights[p]
        op,a,n=ins[p]
        need={1:0,2:2,3:2,4:0,5:1,6:1}[op]
        delta={1:1,2:-1,3:-1,4:0,5:-1,6:0}[op]
        if h < need or (op == 6 and h != 1):
            raise ValueError("stack")
        for t in targets(op,a,n):
            nxt=h+delta
            if t in heights:
                if heights[t] != nxt:
                    raise ValueError("join")
            else:
                heights[t]=nxt
                q.append(t)
    return ins
def run(code, constants, fuel=100):
    ins=verify(code,constants)
    p,s=0,[]
    for _ in range(fuel):
        op,a,n=ins[p]
        p=n
        if op == 1:
            s.append(constants[a])
        elif op in (2,3):
            b,x=s.pop(),s.pop()
            s.append(x+b if op==2 else x-b)
        elif op == 4:
            p=a
        elif op == 5:
            if s.pop()==0:
                p=a
        elif op == 6:
            return s[0]
    raise RuntimeError("step limit")
assert run([1,1,1,0,3,6],[6,11]) == 5
# if zero choose 99, otherwise choose 17
code=[1,0,5,8,1,1,4,10,1,2,6]
assert run(code,[0,17,99])==99
assert run(code,[1,17,99])==17
for bad in ([1], [255], [2,6], [4,1], [1,8,6], [1,0,4,0],
            [1,0,5,6,1,0,6]):
    try:
        run(bad,[0])
    except ValueError:
        pass
    else:
        raise AssertionError(bad)
try:
    run([4,0],[])
except RuntimeError:
    pass
else:
    raise AssertionError("fuel")
```

## PLD08.06 — Call frame dan pengembalian fungsi

Satu fungsi memiliki kode dan konstanta; satu pemanggilan memiliki keadaan tersendiri. *Frame* adalah rekaman aktivasi: fungsi yang dipanggil, IP penerus, dasar slot lokal, argument, dan informasi lain sesuai implementasi.

Misalkan f(3) memanggil g(8). Frame f masih perlu disimpan saat g bekerja. Ketika g mengembalikan 20, mesin memulihkan frame f dan menempatkan hasil sesuai konvensi. Pemanggilan rekursif membuat frame tambahan sekalipun fungsi sama.

Arity adalah banyak argumen yang diterima. VM memeriksanya sebelum membentuk frame. Stack trace menampilkan urutan pemanggilan; kode sumber dan offset harus dipetakan untuk diagnosis. Batas stack/frame mencegah pertumbuhan tak terkendali, tetapi batas itu tidak sama dengan bukti terminasi.

## PLD08.07 — Upvalue dan penangkapan leksikal

Leksikal berarti nama diselesaikan berdasarkan susunan teks lingkup, bukan fungsi mana yang kebetulan memanggil. Closure menggabungkan kode dan lingkungan yang dibutuhkan.

Upvalue merupakan representasi variabel dari lingkup luar yang ditangkap. Misalkan dua closure membaca dan menulis sel x yang sama. Jika x mula-mula 2 lalu closure penulis mengubah 9, closure pembaca harus melihat 9 pada bahasa yang menangkap variabel.

Open upvalue dapat menunjuk slot frame yang masih hidup. Ketika slot akan dibuang, closed upvalue menyimpan nilai dalam sel heap yang tetap hidup. Semua closure yang menangkap variabel sama harus berbagi sel. Menyalin nilai ke masing-masing closure akan mengubah kontrak mutasi.

Untuk penangkapan lintas lebih dari satu lingkup, compiler dapat menghubungkan deskriptor upvalue melalui lingkungan antara. Binding berbeda dari nilai; penangkapan variabel loop bergantung pada kapan binding baru dibuat menurut bahasa, bukan sekadar nama yang sama.

## PLD08.08 — Dynamic values dan tag

Tag adalah penanda jenis yang menyertai payload. Misalnya tag INT membawa bilangan, BOOL membawa Boolean, OBJ membawa referensi. Operasi ADD memeriksa jenis sebelum membaca payload; salah tipe menghasilkan kesalahan runtime sesuai kontrak.

Tagged union C memungkinkan payload berbagi ruang penyimpanan. Tag tidak membuktikan nilai valid bila rusak atau belum diinisialisasi. NaN boxing menggunakan representasi bit tertentu dengan asumsi platform; implementasi harus menjaga NaN, pointer, alignment dan aturan aliasing, tidak menganggap setiap NaN dapat dipakai sembarang.

Truthiness dan equality adalah aturan bahasa, bukan aturan host otomatis. Di Lox, nol tidak falsey; di Python nol falsey. Interpreter host harus menerapkan bahasa target, bukan tanpa sengaja mewarisi Python.

### Referensi dan pengujian

Robert Nystrom, *Crafting Interpreters*, [Chunks of Bytecode](https://craftinginterpreters.com/chunks-of-bytecode.html), Chunks, Disassembling, Constants, Line Information; [A Virtual Machine](https://craftinginterpreters.com/a-virtual-machine.html), Instruction Execution, Value Stack, Arithmetic, Register-Based Bytecode; [Types of Values](https://craftinginterpreters.com/types-of-values.html), Tagged Unions, runtime errors, equality; [Jumping Back and Forth](https://craftinginterpreters.com/jumping-back-and-forth.html), if/else, short circuit, while/for; [Calls and Functions](https://craftinginterpreters.com/calls-and-functions.html), Call Frames, Binding arguments, Returning; [Closures](https://craftinginterpreters.com/closures.html), Flattening, Open/Closed Upvalues; [Optimization](https://craftinginterpreters.com/optimization.html), NaN Boxing. Actual manuscript repository [book](https://github.com/munificent/craftinginterpreters/tree/main/book). Semua format dan tes bab ini contoh baru.

## Latihan

1. Apa beda opcode dan operand?
2. Dalam [1,0,6], offset operand?
3. Berapa indeks yang dapat disimpan satu byte unsigned?
4. Pool berisi [12,8], [1,0,1,1,3,6] menghasilkan?
5. Disassembler mendapat [1] saja. Apa diagnosis?
6. Apa manfaat metadata baris terpisah?
7. Stack [5,3,2], ADD menghasilkan?
8. Stack [5,3,2], SUB menghasilkan?
9. Efek CONST dua kali kemudian ADD?
10. ADD dari stack satu elemen?
11. IP 2 membaca instruksi lebar dua, successor biasa?
12. JZ nilai 0 menuju 12; IP berikutnya?
13. JZ nilai 7 dan successor biasa 4; IP?
14. Termasuk apakah IP dalam keadaan VM?
15. Mengapa tracing bukan benchmark murni?
16. VM register SUB r2,r0,r1, r0=15 r1=4. Hasil?
17. Apakah register virtual harus berjumlah sama dengan register hardware?
18. Sebutkan tradeoff stack encoding.
19. JUMP target offset operand. Boleh?
20. Offset basis 14, displacement −3. Target?
21. Join incoming tinggi 3 dan 2. Valid bagi model?
22. Loop tinggi header 1 lalu backedge 2. Valid?
23. Apakah verifikasi tinggi stack membuktikan terminasi?
24. Apa arti fuel dalam test?
25. Satu fungsi dipanggil rekursif tiga kali. Apakah satu frame cukup?
26. Arity fungsi 2, diberi 1 argumen. Tindakan?
27. Apa manfaat frame menyimpan return address?
28. Apa beda kode fungsi dan frame?
29. Apakah lexical scope tergantung fungsi pemanggil aktual?
30. Dua closure menangkap x yang sama, satu menulis 13. Yang lain membaca?
31. Open upvalue menunjuk apa?
32. Closed upvalue diperlukan kapan?
33. Dua binding x berbeda harus berbagi sel?
34. Apa risiko menangkap salinan jika bahasa menangkap variabel?
35. Apa fungsi tag?
36. ADD integer menerima BOOL. Lanjut membaca payload integer?
37. Apakah payload NaN selalu tersedia buat pointer?
38. Apakah truthiness Python sama dengan Lox?
39. Verifikasi seluruh decoding meski blok unreachable?
40. Jika pengujian model sukses, apakah clox terverifikasi?

## Evaluasi

1. Decode [1,1,1,0,3,6] pool [4,10], sertakan offset.
2. Tunjukkan underflow dari [1,0,2,6].
3. Rancang representasi indeks konstanta 16-bit dan batasnya.
4. Mengapa join tinggi berbeda berbahaya?
5. Bandingkan stack dan register untuk a−b.
6. Call f→g→h selesai h. Apa dipulihkan?
7. Buktikan penangkapan satu sel diperlukan untuk mutasi bersama.
8. Mengapa tag dan payload harus konsisten?
9. Apa test negatif utama untuk jump?
10. Apa batas klaim laboratorium?

## Kunci latihan

1. Opcode memilih operasi; operand memparameterkannya.
2. 1.
3. 256 indeks, 0–255.
4. 4.
5. Operand CONST terpotong.
6. Diagnosis sumber tanpa memasukkan metadata ke stream opcode.
7. [5,5].
8. [5,1].
9. +1 keseluruhan; membutuhkan dua nilai sebelum ADD.
10. Underflow.
11. 4.
12. 12.
13. 4.
14. Ya.
15. Logging menambah overhead.
16. r2=11.
17. Tidak.
18. Operand implisit memperpendek instruksi tetapi mungkin menambah dispatch.
19. Tidak.
20. 11.
21. Tidak.
22. Tidak.
23. Tidak.
24. Batas langkah eksekusi.
25. Tidak, tiap aktivasi memiliki keadaan tersendiri.
26. Tolak sesuai kontrak sebelum frame baru.
27. Memulihkan posisi pemanggil setelah return.
28. Kode dibagi; keadaan setiap panggilan terpisah.
29. Tidak, berdasarkan posisi deklarasi teks.
30. 13 dalam semantik penangkapan variabel.
31. Slot stack yang masih hidup.
32. Ketika slot asal dibuang tetapi closure masih dapat mengakses.
33. Tidak.
34. Perubahan satu closure tidak tampak pada closure lain.
35. Membedakan cara menafsirkan payload.
36. Tidak; tangani sesuai kontrak jenis.
37. Tidak, bergantung representasi dan kontrak.
38. Tidak; nol berbeda.
39. Ya dalam model format ini, agar semua bytecode struktural valid.
40. Tidak.

## Kunci evaluasi

1. 0 CONST1, 2 CONST0, 4 SUB, 5 HALT; hasil 6.
2. CONST meninggalkan satu nilai, ADD membutuhkan dua.
3. Dua byte dengan urutan eksplisit; 0–65535.
4. Instruksi berikutnya tidak memiliki invarian posisi dan jumlah operand yang tunggal.
5. Stack push a,b lalu SUB; register menyebut dest dan dua sumber.
6. Frame g, IP penerus dan hasil h sesuai konvensi.
7. Jika sel disalin, penulisan oleh satu closure tidak memengaruhi salinan lainnya; kontrak pembacaan terbaru dilanggar.
8. Tag menentukan interpretasi payload; mismatch menyebabkan operasi salah.
9. Target ke byte operand/out of range serta join tinggi berbeda.
10. Hanya protokol VM kecil dan kasus diuji, bukan bukti keselamatan interpreter umum.

Ketuntasan: 8/10, tanpa salah pada underflow, target jump, dan masa hidup upvalue.
