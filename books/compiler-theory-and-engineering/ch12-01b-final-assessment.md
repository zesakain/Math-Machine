# Bab 12.1 B — Evaluasi akhir Compiler Theory & Engineering

## CTE12.05 — Evaluasi akhir Compiler Theory & Engineering

Gunakan 60 soal pendek: lima soal per bab. Kemudian empat studi kasus, masing-masing lima subsoal. Jawab sebelum membuka solusi. Bukti penalaran lebih penting dari menghafal istilah.

## Bagian A: Soal per bab

### Bab 1

1. Apa kontrak compiler murni?
2. Apa beda AOT dan JIT?
3. Apakah verifier membuktikan equivalence?
4. Dalam model C=80,I=10,R=2 ms, kapan AOT unggul?
5. Apa contoh analisis sound tetapi tidak complete?

### Bab 2

1. Apa beda token dan lexeme?
2. Apa epsilon closure?
3. Apa subset construction?
4. Aturan maximal munch?
5. Mengapa token kosong berbahaya untuk scanner?

### Bab 3

1. Apa beda parse tree dan AST?
2. Apa arti grammar ambiguous?
3. Apa peran FOLLOW A?
4. Mengapa left recursion bermasalah recursive descent biasa?
5. Apa beda shift dan reduce?

### Bab 4

1. Apa shadowing?
2. Apa typing judgment?
3. Bagaimana membedakan syntax error dan tipe salah?
4. Mengapa definite assignment dapat memakai must analysis?
5. Apa tujuan source span di AST?

### Bab 5

1. Apa basic block?
2. Apa CFG?
3. Apa definisi dominator?
4. Kapan edge u→v adalah back edge natural loop?
5. Mengapa load/store diperlakukan berbeda dari arithmetic murni?

### Bab 6

1. Apa invariant SSA?
2. Apa maksud phi?
3. Apa peran dominance frontier?
4. Mengapa pruned SSA memakai liveness?
5. Mengapa out-of-SSA memakai parallel copy?

### Bab 7

1. Apa i32?
2. Apa beda undef, poison dan freeze?
3. Apakah GEP membaca memory?
4. Mengapa DataLayout perlu dipin?
5. Apakah menambah nsw selalu safe?

### Bab 8

1. Apa transfer function?
2. Arah liveness?
3. May reaching definitions memakai join apa untuk set fakta?
4. Must available expressions biasanya gabung bagaimana?
5. Mengapa worklist termina pada finite-height monotone framework?

### Bab 9

1. Kapan DCE tidak boleh menghapus instruksi yang return-nya tak dipakai?
2. Apa CSE?
3. Apa syarat LICM untuk load?
4. Mengapa loop unroll tidak selalu optimal?
5. Apa masalah phase order?

### Bab 10

1. Apa legalization backend?
2. Apa interference graph pada regalloc?
3. Apa spill?
4. Apa scheduling dependence?
5. Apa MC layer?

### Bab 11

1. Apa peran preserved analyses?
2. Apa FileCheck?
3. Apa langkah setelah menemukan bug LLVM?
4. Mengapa build LLVM settings direkam?
5. Apakah pengguna dapat mengirim PR hasil AI tanpa review?

### Bab 12

1. Apa semantik MiniExpr?
2. Hasil x=1, return x+2*3;?
3. Hasil x=0, return x-5-2;?
4. Mengapa `return y;` ditolak?
5. Apa batas test MiniExpr?

## Bagian B: Empat studi kasus

### Kasus 1: Lexer–parser–semantics

1. Tokenize input bahasa kecil: return x + 12 * 3; (abaikan whitespace).
2. Berikan AST menurut precedence MiniExpr.
3. Jika x=2, evaluasi.
4. Input return y+1; harus gagal pada tahap apa?
5. Apa test pembeda bila parser salah precedence?

### Kasus 2: CFG, SSA, dataflow

1. CFG entry bercabang ke B/C, keduanya ke J, J return a. B memberi a=4, C a=7. Siapa predecessor J?
2. Siapa immediate dominator J?
3. Tulis phi SSA di J.
4. Apakah konstanta pasti di J?
5. Jika satu cabang terbukti infeasible dan hanya B, apa fakta?

### Kasus 3: Optimization correctness dan backend

1. IR model menambah x+0, kemudian return. Kapan boleh menghapus instruksi add?
2. Pindahkan load dari dalam loop keluar. Apa bukti yang dibutuhkan?
3. Tiga temporer hidup bersamaan, hanya dua register. Apa akibat model?
4. Mengapa compare P99 runtime bukan bukti correctness?
5. Berikan contoh pass ordering.

### Kasus 4: LLVM test dan PR

1. Untuk mini compiler, beri nilai oracle x=4294967295, return x+2;
2. Apakah add i32 nsw untuk ekspresi modular itu legal tanpa bukti tambahan?
3. Verifier menerima IR salah semantic; test apa yang ditambahkan?
4. Tuliskan ledger minimum saat issue ditemukan pada LLVM 21.1.8.
5. Sebelum mengirim patch upstream, apa kriteria personal?

## Solusi bagian A

### Bab 1

1. Hasil target dan sumber sama untuk input yang memenuhi syarat.
2. AOT menerjemahkan sebelum eksekusi; JIT ketika runtime membutuhkan.
3. Tidak, ia memeriksa struktur/constraint IR.
4. N>10; mulai 11 eksekusi.
5. Analisis selalu unknown untuk fakta konstanta.

### Bab 2

1. Token kategori serta atribut, lexeme teks input konkret.
2. Himpunan state yang dapat dicapai tanpa konsumsi karakter dari set awal.
3. State DFA mewakili himpunan state NFA dengan transisi dan epsilon closure.
4. Ambil prefix accepted terpanjang, pecahkan panjang sama dengan prioritas.
5. Tidak ada progress input, dapat mengulang tanpa akhir.

### Bab 3

1. Parse tree memuat struktur derivasi grammar; AST menyimpan struktur semantik yang relevan.
2. Satu string memiliki lebih dari satu parse tree/leftmost derivation.
3. Terminal yang dapat mengikuti nonterminal A, termasuk EOF bila relevan.
4. Memanggil ulang nonterminal tanpa mengonsumsi input.
5. Shift mengonsumsi token ke stack; reduce mengganti handle dengan nonterminal.

### Bab 4

1. Binding inner scope menutupi nama outer scope pada lokasi tertentu.
2. Pernyataan tipe ekspresi berdasarkan environment dan aturan.
3. Parser menerima bentuk yang sah; semantic checker menolak aturan makna.
4. Variabel harus telah ditetapkan pada semua path yang mungkin menuju use.
5. Menunjukkan lokasi sumber untuk diagnostics dan debugging.

### Bab 5

1. Sekuen instruksi dengan batas entry dan terminator/control flow sesuai IR.
2. Graf blok dan edge kemungkinan transfer kontrol.
3. d mendominasi b jika setiap path dari entry ke b melewati d.
4. v mendominasi u pada CFG reachable.
5. Dapat mengakses memory/alias dan memiliki efek yang harus dipertahankan.

### Bab 6

1. Setiap nama SSA didefinisikan satu kali dan use mematuhi dominance/edge semantics.
2. Memilih nilai dari edge predecessor yang benar, bukan sekadar evaluasi if expression umum.
3. Menentukan titik join tempat definisi memerlukan penggabungan phi.
4. Menghindari phi pada join ketika variabel tidak hidup di entry.
5. Phi incoming terjadi bersamaan; sequential copy sembarang dapat menimpa nilai yang diperlukan.

### Bab 7

1. Tipe integer 32 bit LLVM IR, signedness ditentukan operasi/flags.
2. Undef dapat memilih nilai tak ditentukan sesuai aturan use; poison menyebar/menimbulkan UB pada penggunaan tertentu; freeze memilih nilai nonpoison konsisten untuk hasil itu.
3. Tidak, menghitung address; load/store melakukan akses.
4. Ukuran/alignment/address space dan layout target dapat bergantung padanya.
5. Tidak, harus membuktikan no signed overflow pada semua eksekusi yang relevan.

### Bab 8

1. Fungsi yang memetakan fakta masuk blok ke fakta keluar.
2. Backward.
3. Union pada konvensi inclusion-order.
4. Intersection fakta yang ada pada semua predecessor.
5. Setiap update bergerak monoton dalam urutan dengan panjang rantai terbatas, menuju fixed point.

### Bab 9

1. Bila punya efek yang harus diamati, seperti I/O/store yang masih observable.
2. Menggunakan hasil ekspresi ekuivalen alih-alih menghitung ulang, jika operands/effects/dominance sah.
3. Invariance alamat/nilai dan memory alias/effect serta speculation safety.
4. Code size, pressure register, cache, tail, profil dan biaya berubah.
5. Urutan pass dapat membuka atau menutup kesempatan transformasi.

### Bab 10

1. Mengubah operasi/tipe ke bentuk yang didukung target.
2. Node virtual register, edge konflik ketika keduanya harus hidup bersamaan menurut model.
3. Menyimpan nilai yang tidak mendapat register ke lokasi stack/memory.
4. Batas urutan dari data/control/memory/resource effects yang relevan.
5. Representasi/alat target assembly/object encoding, symbols dan relocations dalam LLVM.

### Bab 11

1. Menyatakan hasil analisis yang tetap valid setelah pass; lainnya invalidated.
2. Alat pola terarah untuk memeriksa output teks dalam regression tests, bukan oracle semantik universal.
3. Pin versi, reproduksi minimal, expected/actual, regression test, patch fokus, run tests.
4. Target, assertions, compiler, configuration dan revision memengaruhi hasil.
5. Tidak semestinya; ikuti policy upstream aktual, pemilik bertanggung jawab memahami dan mengungkap bantuan sesuai kebijakan.

### Bab 12

1. Residue modulo 2^32, satu parameter x, +,-,*, grammar terdefinisi.
2. 7.
3. 4294967289.
4. Name resolution: hanya x yang diizinkan.
5. Enam program, sembilan input per program, dua mode native dan enam rejection; bukan bahasa produksi atau bukti LLVM universal.

## Solusi bagian B

### Kasus 1

1. RETURN, ID(x), PLUS, NUMBER(12), STAR, NUMBER(3), SEMI.
2. Add(Var(x),Mul(Num(12),Num(3))).
3. 38.
4. Name resolution ketika y bukan binding yang diizinkan; syntax valid.
5. x=2: benar 38, salah (2+12)*3=42; assert hasil38.

### Kasus 2

1. B dan C.
2. Entry karena path lewat B atau C; tidak B/C individually.
3. Phi aJ dari aB=4 pada B dan aC=7 pada C.
4. Tidak, jika kedua edge feasible, nilainya bisa 4 atau 7.
5. A=4; dapat transform setelah bukti edge dan update CFG/phi benar.

### Kasus 3

1. Jika operand dan flags/semantics memastikan observasi sama, nilai x sudah tersedia/dominates uses; rewrite uses.
2. Alamat/value invariant, tidak ada alias write/effect yang mengubah, speculative execution aman atau loop guaranteed.
3. Setidaknya satu tidak bisa ditempatkan serentak; spill atau recomputation/transform jika legal.
4. Performance tidak menentukan hasil/efek; perlukan semantic oracle/test tambahan.
5. Constant propagation memungkinkan branch menjadi literal, CFG simplification lalu DCE menghapus blok unreachable; urutan lain mungkin melewatkan kesempatan sampai iterasi berikut.

### Kasus 4

1. 1 modulo 2^32.
2. Tidak untuk seluruh domain, signed overflow dapat poison misalnya x=2147483647.
3. Differential test original/source oracle terhadap target, dengan input yang membedakan bug.
4. Exact SHA/tag, version, input .ll/source, command/flags/target, expected/actual, regression, before/after outcomes.
5. Pahami perubahan, review sendiri, ikuti contribution/AI policy, bukti test dan draft yang tepat; MiniExpr bukan kontribusi upstream.

## Rubrik dan penguasaan

Bagian A: 60×2=120 poin; satu untuk konsep/kondisi, satu untuk hasil/alasan. Bagian B: 20×6=120 poin; dua untuk kontrak, dua untuk langkah, dua untuk interpretasi. Total 240. Target 192/240; minimal 6/10 setiap kelompok bab, minimal 18/30 setiap kasus. Untuk kesalahan poison/undefined, dominance, efek memori, pemeriksaan input atau claim PR, ulangi materi walaupun nilai cukup. Jangan menganggap lulus rubrik sebagai jaminan bisa mengubah LLVM tanpa review.

## Kredit dan batas

Evaluasi merupakan soal orisinal berdasarkan naskah CTE01–12 dan locator K39 MIT6.035 actual, K40 LLVM release pinned 21.1.8 LangRef/CodeGenerator/Passes/TestingGuide sesuai bagian yang dibaca, K41 Cornell CS4120 notes actual, K42 SSA research sesuai bab, K43 official contribution policy. Tidak ada klaim membaca penuh Dragon Book, Cooper/Torczon, Appel atau semua sumber LLVM. Ini soal/pembahasan dan contoh konseptual; program executable MiniExpr dan fixture lain menjalani gate terpisah.
