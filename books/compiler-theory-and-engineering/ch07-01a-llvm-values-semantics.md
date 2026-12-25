# Bab 7.1 A — Membaca LLVM IR dengan kontrak semantik

LLVM IR merupakan intermediate representation bertipe dan berbasis SSA. Kita memakai LLVM 21.1.8, source commit 2078da43e25a4623cab2d0d60decddf709aaea28. Contoh lengkap ditandai untuk compile/run CI pada O0 dan O2. Listing ilustrasi bukan hasil tool yang sudah dijalankan.

## CTE07.01 — LLVM module, function, basic block dan types

IR (*Intermediate Representation*) berarti bentuk perantara. Ia bukan bahasa source C dan bukan encoding ISA tertentu.

LLVM menyediakan representasi dalam memori compiler, textual IR dan bitcode. Ketiganya merepresentasikan konsep IR yang sama, tetapi file binary bitcode bukan file object executable.

Module adalah unit berisi fungsi, global dan informasi tingkat modul. Kata *module* dari Latin *modulus*, ukuran kecil atau bagian. Fungsi memiliki signature (tipe hasil, daftar parameter), attributes dan body dari basic blocks bila didefinisikan.

```llvm
define i32 @increment(i32 %x) {
entry:
  %y = add i32 %x, 1
  ret i32 %y
}
```

@increment ialah nama global fungsi. %x adalah parameter local SSA; %y ialah nilai hasil add. Label entry menamai basic block. ret adalah terminator.

Declaration tidak memiliki body. Misal declare i32 @external_fn(i32) menjanjikan signature; untuk eksekusi, definisi harus tersedia jika fungsi dipanggil. Jangan menyimpulkan declaration berarti library sudah dilink.

Tipe integer iN menyatakan bit width, bukan tanda signed. i1 satu bit, i8 delapan, i32 32. Floating-point LLVM mempunyai tipe tersendiri seperti float/double. ptr adalah pointer; [4 x i32] array; {i8,i32} struct; <4 x i32> vector. Ukuran layout agregat bergantung DataLayout.

Basic block adalah urutan instruksi dengan control transfer pada terminator. Satu fungsi dapat memiliki banyak block. Entry tidak mempunyai predecessor. Phi di awal block menggabungkan nilai dari edge yang masuk.

Epistemologi: parser dan verifier memastikan banyak syarat bentuk IR. Target code generation dan validitas input runtime adalah pertanyaan berikutnya.

## CTE07.02 — LLVM integer, poison, undef, freeze dan flags

Integer iN memuat pola bit, dipakai menurut instruksi. Add biasa menghitung residu:

```math
y=(a+b)\bmod 2^N.
```

Misal add i8 255,2 memberi pola 0x01, yakni 1. Jika interpretasi signed, 0xff berarti -1.

Flags nuw (*no unsigned wrap*) dan nsw (*no signed wrap*) adalah janji yang memengaruhi semantik. Add nsw i8 127,1 menghasilkan poison, karena 128 tidak masuk rentang signed i8. Add nuw i8 255,1 menghasilkan poison karena unsigned overflow. Tanpa flag, kedua operasi menghasilkan bit pattern sesuai modulo.

Poison adalah deferred invalid value: banyak instruksi yang menerima poison menghasilkan poison lagi. Ia bukan bilangan spesifik, exception object atau trap yang selalu terjadi langsung ketika nilai dibuat. Penggunaan poison pada kondisi branch, pointer dereference atau posisi noundef, misalnya, dapat memicu immediate UB.

Undef menyatakan nilai tipe tersebut yang tidak ditentukan; setiap penggunaan transitive dapat melihat nilai berbeda. Jangan memakai undef sebagai pengganti angka nol atau random generator. Manual UB LLVM merekomendasikan membatasi undef pada kebutuhan seperti load memori uninitialized.

Freeze menghentikan propagation undef/poison. Ia menghasilkan suatu nilai arbitrer tetapi tetap untuk seluruh use dari eksekusi dinamis freeze yang sama. Freeze input yang sudah konkret menghasilkan input itu. Dua freeze terpisah dapat menghasilkan nilai berbeda. Freeze pointer poison/undef tidak mengubahnya menjadi pointer yang sah untuk dereference.

Contoh thought experiment: x=freeze i8 poison. Kita tidak tahu x. Tetapi x+x modulo 256 selalu genap karena dua operand adalah nilai tetap yang sama. Ini berbeda dari dua use undef, yang bisa berbeda.

### Immediate UB berbeda dari poison

sdiv i32 dengan divisor nol adalah immediate UB. Overflow pembagian signed terkecil oleh -1 juga UB. sdiv exact menghasilkan poison jika quotient perlu pembulatan pada operasi pembagian yang valid.

Shift i8 dengan count 8 menghasilkan poison. Jumlah shift tidak otomatis di-mask seperti pada beberapa ISA. LLVM frontend yang mengimplementasikan bahasa dengan masked shift harus menyesuaikan operand.

Branch dengan condition poison atau undef adalah UB; freeze pada condition deferred dapat membuat pilihan cabang nondeterministik tetapi konsisten dengan nilai freeze. Jangan menguji program UB untuk mengetahui hasil angka universal.

Poison tidak selalu merambat melalui select pada arm yang tak dipilih. Contoh test berikut sengaja menggunakan poison hanya pada arm yang tidak dipilih dan freeze yang aman. Tidak ada immediate UB yang dieksekusi.

<!-- llvm-ir-test: cte07-defined-integers-poison -->
```llvm
define i32 @main() {
entry:
  %wrap = add i8 255, 2
  %w = icmp eq i8 %wrap, 1
  %p = add nsw i8 127, 1
  %v = select i1 false, i8 %p, i8 42
  %s = icmp eq i8 %v, 42
  %f = freeze i8 poison
  %same = icmp eq i8 %f, %f
  %double = add i8 %f, %f
  %low = and i8 %double, 1
  %even = icmp eq i8 %low, 0
  %div = sdiv i8 -7, 2
  %d = icmp eq i8 %div, -3
  %a = and i1 %w, %s
  %b = and i1 %same, %even
  %c = and i1 %a, %b
  %ok = and i1 %c, %d
  %status = select i1 %ok, i32 0, i32 1
  ret i32 %status
}
```

Oracle tidak menebak nilai konkret freeze. Ia hanya memeriksa properti yang berlaku untuk setiap pilihannya. Expected exit 0, baik O0 maupun O2; gate compiler menjalankan test.

## CTE07.03 — Opaque pointer, alloca, load/store dan GEP

*Opaque* dari Latin *opacus*, tidak tembus pandang. Opaque pointer ptr tidak menyimpan tipe pointee di dalam tipe pointer. Ia masih memiliki address space. Instruksi load/store/GEP menyatakan tipe operasinya sendiri.

LLVM 17 dan setelahnya hanya mendukung opaque pointers. Dokumen OpaquePointers.rst 21.1.8 masih menyimpan bagian sejarah transisi LLVM15/16; jangan menerapkan flag typed-pointer lama pada LLVM21.

Alloca membuat object penyimpanan lokal pada frame fungsi dan mengembalikan pointer. Isinya uninitialized sampai ditulis. Store menulis nilai; load membaca nilai dari lokasi yang sah sesuai tipe akses, ukuran, lifetime dan alignment.

```llvm
%p = alloca i32, align 4
store i32 37, ptr %p, align 4
%x = load i32, ptr %p, align 4
```

Hasil x=37. p hanya punya satu definisi SSA, tetapi objek yang ditunjuk dapat ditulis ulang.

Alignment adalah syarat mengenai batas alamat. Menjanjikan align 8 ketika alamat hanya memiliki alignment 4 dapat menghasilkan UB. Alignment 1 tidak mengizinkan pointer invalid atau out-of-bounds; ia hanya tidak menambah syarat alignment yang lebih ketat.

GEP (*getelementptr*) menghitung alamat, tidak membaca atau menulis memori. Ia membutuhkan source element type. Indeks pertama melangkah dalam object bertipe tersebut; indeks berikut memilih bagian dari aggregate. Indeks struct harus konstanta i32, sedangkan array/pointer indexing memakai integer yang diizinkan.

Asumsikan array [3 x i32] dan target i32 allocation size 4 byte. GEP indeks 0,2 memberi offset:

```math
0\cdot 12+2\cdot4=8\ \text{byte}.
```

Indeks pertama 0 berarti object array yang sekarang. Indeks kedua 2 berarti elemennya yang ketiga. Indeks pertama 1 akan melangkah satu keseluruhan array ukuran 12.

Inbounds merupakan janji tentang perhitungan pointer/objek dan no-wrap yang terikat aturan LangRef, bukan pemeriksaan batas runtime. Bila syarat nonzero-index inbounds dilanggar, GEP menghasilkan poison. Pointer one-past dapat dihitung dalam kondisi sah tetapi tidak boleh di-load sebagai objek biasa. GEP tanpa inbounds pun tidak menjadikan arbitrary address sah untuk dereference.

Untuk struct yang menyimpan pointer sebagai field, satu GEP menghitung alamat field; load ptr memperoleh pointer isi field; GEP berikutnya menghitung alamat subelement. GEP tidak otomatis melakukan load pointer internal.

Contoh:

<!-- llvm-ir-test: cte07-gep-memory -->
```llvm
define i32 @main() {
entry:
  %arr = alloca [3 x i32], align 4
  %p0 = getelementptr inbounds [3 x i32], ptr %arr, i32 0, i32 0
  %p1 = getelementptr inbounds [3 x i32], ptr %arr, i32 0, i32 1
  %p2 = getelementptr inbounds [3 x i32], ptr %arr, i32 0, i32 2
  store i32 11, ptr %p0, align 4
  store i32 17, ptr %p1, align 4
  store i32 23, ptr %p2, align 4
  %a = load i32, ptr %p0, align 4
  %b = load i32, ptr %p1, align 4
  %c = load i32, ptr %p2, align 4
  %s1 = add i32 %a, %b
  %s2 = add i32 %s1, %c
  %ok = icmp eq i32 %s2, 51
  %status = select i1 %ok, i32 0, i32 1
  ret i32 %status
}
```

Semua element diinisialisasi sebelum dibaca. Test menghitung hasil, bukan membandingkan alamat pointer secara integer.

## CTE07.04 — Arithmetic, comparison, branch, select dan PHI

Add/sub/mul integer tanpa flags mempertahankan residu bit width. udiv dan sdiv memilih interpretasi quotient berbeda. Logical right shift lshr mengisi nol, arithmetic right shift ashr mempertahankan tanda.

Icmp membandingkan integer atau pointer menurut predicate. Untuk integer i8 0xff dan 3, icmp slt benar, icmp ult salah, icmp eq salah. Hasil scalar icmp adalah i1.

Branch br i1 condition,label true,label false memindahkan kontrol. Select mengambil nilai tanpa membuat CFG branch. Phi memilih incoming berdasarkan edge.

Perbedaan penting: select bukan lazy evaluator bagi instruksi yang sudah didefinisikan sebelum select. Contoh berikut aman hanya jika d bukan nol pada semua input yang mencapai udiv, bukan hanya ketika c true:

```llvm
%q = udiv i32 20, %d
%r = select i1 %c, i32 %q, i32 1
```

Ini potongan ilustratif, bukan test. Jika d=0 dan c=false, udiv telah melakukan immediate UB sebelum select. Agar semantik source short-circuit terjaga, buat branch yang menjalankan division hanya pada jalur yang membutuhkan dan membuktikan divisor tidak nol.

Contoh CFG aman: compare d dengan nol, branch zero→return 1, nonzero→division. Jika ingin merge, gunakan phi 1 dari zero serta quotient dari nonzero.

Untuk poison pada arm select yang tidak dipilih, situasinya berbeda karena poison ialah deferred value. Jangan menyamakan dua jenis UB.

## CTE07.05 — Call, calling convention, attributes dan linkage

Call menggunakan signature fungsi dan argumen. Calling convention LLVM harus cocok antara caller dan callee yang benar-benar terpilih; default ccc mengikuti C ABI target. fastcc menggunakan kesepakatan LLVM/target sendiri, bukan ABI stabil untuk external C interface.

Linkage memengaruhi identitas dan visibility symbol saat linking. Internal memberi lingkup module (dapat muncul sebagai local object symbol), private lebih terbatas pada module dan tidak muncul sebagai simbol object biasa. External declaration/definition dapat di-resolve lintas modul sesuai kontrak. Weak/linkonce/ODR semantics lebih kompleks; jangan menganggap semua definisi duplikat boleh digabung tanpa syarat.

Attribute adalah janji yang dapat berpengaruh pada ABI atau optimisasi. Misal signext/zeroext memberi kebutuhan extension sesuai ABI, byval/sret memberi aturan passing terkait memori. Atribut ABI harus cocok pada deklarasi/definisi dan call-site ketika diperlukan.

noundef menjanjikan representasi nilai tidak mengandung undef atau poison pada posisi yang ditandai. nonnull terkait pointer tidak null, bukan otomatis dereferenceable. memory(none) meniadakan efek memory yang teramati dari luar fungsi; alokasi lokal dan pembacaan konstanta global dapat tetap sah sesuai LangRef. nounwind tidak memberi jaminan fungsi kembali normal atau tidak trap; kontraknya tentang unwinding.

Atribut noalias argumen adalah jaminan akses untuk lokasi yang dimodifikasi, mirip konsep restrict, bukan pernyataan semua pointer berbeda. Atribut yang lebih kuat daripada kenyataan membuat transformasi optimizer sah berdasarkan janji yang salah, sehingga program dapat rusak.

Contoh fungsi internal murni penjumlahan:

```llvm
define internal i32 @sum(i32 %a, i32 %b) memory(none) {
entry:
  %v = add i32 %a, %b
  ret i32 %v
}
```

Call i32 @sum(i32 4,i32 9) menghasilkan 13. Tidak ada klaim optimizer harus inline. Jenis linkage internal membatasi akses simbol, bukan larangan memakai fungsi dalam module.


## Latihan bertingkat

**L1.** Apa tiga representasi LLVM IR?

**L2.** Apakah bitcode sama dengan executable?

**L3.** Apa prefix nama fungsi global?

**L4.** Apa prefix nilai SSA local?

**L5.** Apa beda declaration dan definition?

**L6.** Apa tipe hasil icmp scalar?

**L7.** Apakah i32 menyatakan signed secara otomatis?

**L8.** Apa tipe [4 x i32]?

**L9.** Apa tipe <4 x i32>?

**L10.** Apa peran terminator?

**L11.** add i8 250,10 tanpa flags?

**L12.** add i8 127,1 tanpa flags, interpretasi signed?

**L13.** add nsw i8 127,1?

**L14.** add nuw i8 255,1?

**L15.** Apakah poison berarti trap langsung saat dibuat?

**L16.** Apa dua penggunaan yang dapat memicu UB dari poison?

**L17.** Apakah dua use undef selalu sama?

**L18.** Apakah dua use dari satu freeze yang sama selalu sama secara dinamis?

**L19.** Apakah dua freeze berbeda pasti sama?

**L20.** Freeze poison pointer membuat pointer dereferenceable?

**L21.** sdiv i8 -7,2?

**L22.** sdiv i8 -128,-1?

**L23.** shl i8 1,8?

**L24.** select false, poison, 9?

**L25.** Apakah br i1 undef legal execution?

**L26.** Apa arti ptr tanpa pointee type?

**L27.** Apakah LLVM21 mendukung -opaque-pointers=0 sebagai mode typed pointer?

**L28.** Apakah alloca selalu mengisi nol?

**L29.** Apa beda load dan store?

**L30.** Apakah GEP sendiri akses memori?

**L31.** GEP [3 x i32], index0,2 pada layout size4. Offset?

**L32.** GEP [3 x i32], index1 pada size4. Offset?

**L33.** Apakah inbounds memeriksa batas runtime secara otomatis?

**L34.** Apakah one-past pointer boleh dibaca sebagai element?

**L35.** icmp slt i8 255,3?

**L36.** icmp ult i8 255,3?

**L37.** Apakah select menghilangkan immediate UB instruksi sebelum select?

**L38.** Apa beda phi dan select?

**L39.** Default LLVM calling convention?

**L40.** Apakah nonnull berarti memory dereferenceable?

## Evaluasi mandiri

4 poin per soal, target 32/40 (metode 2, hasil 2). Jangan membuat nilai konkret untuk poison/undef. Jelaskan deferred dan immediate UB terpisah.

**E1.** Tentukan 3 kasus add i8 255,1: plain, nuw, nsw.

**E2.** Tentukan add i8 120,10 plain/nsw/nuw.

**E3.** Mengapa freeze lalu add x,x selalu genap i8?

**E4.** Mengapa mengganti select false,poison,7 dengan and/or arbitrary bisa tidak sah?

**E5.** Safe division function mengembalikan 1 saat d=0. Mengapa hoist udiv sebelum branch salah?

**E6.** Perbaiki GEP struct {i32,ptr} untuk membaca int dari array pointer field.

**E7.** Apakah load i64 dari ptr yang baru disimpan i32 selalu sah?

**E8.** Beri contoh kontrak call yang tidak cocok di dua unit.

**E9.** Apa maksud memory(none) secara presisi?

**E10.** Mengapa verifier lulus bukan bukti atribut benar?

## Kunci dan pembahasan

**L1.** In-memory IR, textual IR, bitcode.

**L2.** Tidak, perlu toolchain codegen/link untuk native executable.

**L3.** @.

**L4.** %.

**L5.** Declaration signature tanpa body; definition memuat body.

**L6.** i1.

**L7.** Tidak, interpretasi dari opcode/predicate.

**L8.** Array empat elemen i32.

**L9.** Vector empat lane i32.

**L10.** Menentukan control flow atau terminasi block.

**L11.** 4 modulo256.

**L12.** Pola0x80, -128.

**L13.** Poison.

**L14.** Poison.

**L15.** Tidak, deferred invalid value; penggunaan tertentu menyebabkan immediate UB.

**L16.** Kondisi br dan pointer dereference; juga noundef posisi.

**L17.** Tidak.

**L18.** Ya, dalam satu eksekusi freeze.

**L19.** Tidak.

**L20.** Tidak.

**L21.** -3.

**L22.** Immediate UB, signed quotient overflow.

**L23.** Poison, count >= width.

**L24.** 9 (selama tipe dan condition valid).

**L25.** Tidak, UB.

**L26.** Tipe pointer opaque, tipe akses ada pada instruksi.

**L27.** Tidak, sejarah flags LLVM15/16 tidak berlaku.

**L28.** Tidak.

**L29.** Load membaca nilai, store menulis memori.

**L30.** Tidak, perhitungan alamat.

**L31.** 8 byte.

**L32.** 12 byte.

**L33.** Tidak, janji semantik; pelanggaran menghasilkan poison.

**L34.** Tidak, hanya perhitungan pointer dalam batas yang sah.

**L35.** True (-1<3).

**L36.** False.

**L37.** Tidak.

**L38.** Phi berdasarkan predecessor edge; select berdasarkan nilai condition tanpa branching.

**L39.** ccc sesuai target C ABI.

**L40.** Tidak.

**E1.** Plain0; nuw poison; nsw 0 karena -1+1=0 signed tanpa overflow.

**E2.** Plain130 (signed -126), nsw poison, nuw 130 karena unsigned masih muat.

**E3.** Nilai sama dua use, 2x mod256 genap; tidak berlaku untuk dua use undef.

**E4.** Select memblokir poison arm tidak dipilih, operasi biasa mungkin menyebarkannya.

**E5.** Pada d=0 program source defined returns1, hoisting melakukan immediate UB bahkan bila select memilih1.

**E6.** GEP struct index0,1; load ptr dari alamat field; GEP i32 dari pointer hasil load dengan indeks; load i32 bila valid.

**E7.** Tidak. Pointer sama tidak menyatakan ukuran/provenance/init valid untuk 8 byte.

**E8.** Caller ccc dan callee fastcc tanpa kesesuaian, atau ABI attributes yang diperlukan berbeda; dapat UB.

**E9.** Tidak ada efek memory eksternal yang teramati; internal alloca dan baca global constant yang diizinkan tidak melanggar.

**E10.** Verifier memeriksa bentuk dan tipe; janji dinamis seperti noundef/noalias serta validitas pointer memerlukan semantik dan input.

## Kredit sumber

- K40 LLVM 21.1.8 commit 2078da43e25a4623cab2d0d60decddf709aaea28 actual [LangRef](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst): High Level Structure/Functions, Integer/Pointer Types, Undefined/Poison Values, add/shl/sdiv/freeze/load/store/alloca/getelementptr/icmp/br/select/phi/call, Linkage Types, Calling Conventions, Parameter and Function Attributes.
- K40 actual [UndefinedBehavior.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/UndefinedBehavior.rst), immediate/deferred, undef, poison select, freeze, [OpaquePointers.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/OpaquePointers.rst), type and Version Support, [GetElementPtr.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/GetElementPtr.rst), first index and dereference. Contoh adalah original; test tidak menjalankan immediate UB dan tidak mengasumsikan nilai freeze.

Audit matematika bit i8 melalui JavaScript/BigInt: 196.608 pemeriksaan terhadap semua pasangan operand, modulo dan kondisi overflow signed/unsigned. Semantik poison/freeze diuji oleh gate LLVM, bukan disimpulkan dari JS.
