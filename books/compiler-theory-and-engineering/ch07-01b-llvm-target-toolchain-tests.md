# Bab 7.1 B — Target, metadata, toolchain dan verifikasi IR

Setelah mengenal instruksi, kita mempelajari informasi yang diperlukan saat IR diproses dan diturunkan menuju kode mesin. Target dan metadata adalah bagian dari kontrak, bukan dekorasi yang boleh diabaikan.

## CTE07.06 — DataLayout, target triple dan address spaces

*Layout* berarti susunan. DataLayout menjelaskan bagaimana tipe dan pointer direpresentasikan dalam memori target. Target triple menggambarkan arsitektur, vendor, OS dan sering environment. Dua konsep saling terkait tetapi bukan informasi yang identik.

Contoh ilustratif string layout, bukan seluruh layout target nyata:

```llvm
target datalayout = "e-p:64:64:64:32-i32:32-S128"
```

Baca komponen:
- e: little-endian.
- p:64:64:64:32: pointer address space default mempunyai representation size 64 bit, ABI alignment 64 bit, preferred alignment 64 bit, index size 32 bit.
- i32:32: tipe integer i32 memiliki ABI alignment 32 bit.
- S128: stack natural alignment 128 bit.

Jangan menganggap semua pointer memiliki ukuran dan index size sama. Di sini ukuran representasi 64 tidak berarti arithmetic indeks 64. Tampilan DataLayout harus konsisten dengan target backend.

Target triple contoh x86_64-unknown-linux-gnu. x86_64 menyatakan arsitektur, unknown vendor, linux OS, gnu environment. Nama tidak dengan sendirinya memilih semua instruction extensions atau CPU model; compiler flags dan target machine menyediakan informasi tambahan.

### Menghitung layout sederhana

Anggap layout little-endian dengan i8 size/alignment 1 byte, i32 size/alignment 4 byte, dan struct menggunakan padding minimum. Struct tidak packed {i8,i32,i8}:

- field pertama offset 0.
- field kedua offset 4 setelah padding 3.
- field ketiga offset 8.
- ukuran minimum sampai byte 8 adalah 9; ukuran total dibulatkan kelipatan alignment 4, menjadi 12 byte.

```math
\operatorname{alignUp}(x,a)
=a\left\lceil\frac{x}{a}\right\rceil.
```

Packed struct LLVM <{i8,i32,i8}> pada model ini menyimpan field berturut-turut tanpa padding internal, total 6. Tetapi alignment akses aktual perlu disesuaikan. Jangan memakai load align4 tanpa bukti alamat memenuhi.

Address space memberi kategori lokasi yang dibedakan target. ptr addrspace(3) bukan ptr addrspace(0). GEP mempertahankan address space. Addrspacecast memiliki semantik dan dukungan target; bukan izin menulis cast arbitrary.

Non-integral pointer dapat mempunyai metadata eksternal atau representasi tidak stabil; ptrtoint/inttoptr tidak selalu bisa diperlakukan sebagai invers sempurna atau disisipkan sembarangan. Jangan mengimplementasikan seluruh pointer analysis dengan menganggap semua pointer adalah integer 64 bit.

Epistemologi: untuk mengklaim layout, baca DataLayout aktual module dan target ABI; perhitungan contoh ini hanya konsekuensi asumsi yang dinyatakan. Jangan memaksakan string layout ilustratif ke test host tanpa alasan.

## CTE07.07 — Intrinsic, metadata dan debug information

*Intrinsic* berasal dari Latin yang menunjuk sifat dari dalam. LLVM intrinsic merupakan operasi dengan nama dan semantik khusus yang dikenal compiler, memakai prefix llvm. Ia tidak sama dengan fungsi library biasa yang bebas kita definisikan.

Contoh llvm.ctpop menghitung jumlah bit 1. Overflow intrinsic mengembalikan hasil residu sekaligus indikator overflow. Berbeda dari flag nuw, overflow pada uadd.with.overflow tidak menyebabkan poison hanya karena overflow; indikator memberi informasi untuk menangani hasil.

Contoh uadd.with.overflow.i8 pada 250+10 memberi pasangan {4,true}. Ini berguna untuk implementasi checked arithmetic dari bahasa sumber.

Metadata adalah informasi tambahan, ditulis dengan !identifier. Ia dapat memberi debug location atau properti semantik yang digunakan optimizer. Tidak semua metadata bebas dihapus atau dimodifikasi; LangRef menentukan kategori dan aturan preservasi.

Contoh metadata range (potongan ilustratif):

```llvm
%v = load i8, ptr %p, align 1, !range !0
!0 = !{i8 3, i8 9}
```

Interval [3,9) berisi 3,4,5,6,7,8. Bila hasil load di luar interval tersebut, LangRef menetapkan poison. Metadata bukan validasi range otomatis yang akan membuang nilai salah dengan status error. Pemberian range yang salah dapat mengubah perilaku program.

Debug information mempertahankan pemetaan antara source language dan IR/native code. Metadata seperti DICompileUnit, DISubprogram dan DILocation membawa informasi unit, fungsi dan posisi source. Attachment !dbg menghubungkan instruksi dengan lokasi. Pinned LLVM 21.1.8 memakai debug records seperti #dbg_value untuk representasi informasi nilai, berdampingan dengan sejarah debug intrinsics. Debug record bukan instruksi komputasi; jangan menghitungnya sebagai pekerjaan CPU.

SourceLevelDebugging menjelaskan format ini dan konsumen backend DWARF/CodeView. Optimizer harus menjaga informasi semantik debug yang dapat dipertahankan saat mengganti atau menghapus instruksi. Debugger mungkin menampilkan optimized-out variable; jangan menyamakan hilangnya storage dengan bug aritmetika.

Contoh intrinsic lengkap tanpa metadata yang menyalahi kontrak:

<!-- llvm-ir-test: cte07-intrinsic-overflow -->
```llvm
declare i8 @llvm.ctpop.i8(i8)
declare {i8, i1} @llvm.uadd.with.overflow.i8(i8, i8)
define i32 @main() {
entry:
  %count = call i8 @llvm.ctpop.i8(i8 181)
  %cntok = icmp eq i8 %count, 5
  %pair = call {i8, i1} @llvm.uadd.with.overflow.i8(i8 250, i8 10)
  %s = extractvalue {i8, i1} %pair, 0
  %carry = extractvalue {i8, i1} %pair, 1
  %resok = icmp eq i8 %s, 4
  %part = and i1 %cntok, %resok
  %ok = and i1 %part, %carry
  %status = select i1 %ok, i32 0, i32 1
  ret i32 %status
}
```

181 adalah biner 10110101 dengan lima bit satu. Kedua intrinsic generic tidak membutuhkan target khusus pada contoh ini; gate Clang menguji outcome.

## CTE07.08 — Bitcode, textual IR, llvm-as/dis dan verifier

Bitcode ialah serialisasi representasi LLVM untuk penyimpanan/pertukaran. Textual IR dapat dibaca manusia dalam .ll. llvm-as menerjemahkan .ll menjadi .bc, sedangkan llvm-dis mengembalikannya menjadi bentuk textual. llvm-as bukan assembler native yang menghasilkan machine-code object.

Reproduksi ilustratif dengan tool LLVM 21.1.8:

```sh
llvm-as --version
llvm-as intrinsic.ll -o intrinsic.bc
llvm-dis intrinsic.bc -o regenerated.ll
opt -passes=verify -disable-output regenerated.ll
```

Simpan modul lengkap sebelumnya sebagai intrinsic.ll. Expected status sukses. Perbandingan byte-per-byte .ll tidak selalu relevan karena printer dapat mengubah whitespace, penamaan temporaries dan format. Bandingkan struktur/perilaku yang diperlukan.

Verifier menolak ill-formed IR, bukan seluruh program yang mengandung dynamic UB. Pada IR yang invalid, tujuan test adalah diagnostic/exit nonzero. Pada IR valid yang berkontrak input tertentu, tujuan test adalah behavior. Jangan mencampurkan keduanya.

Jika llvm-dis gagal pada bitcode dari versi lain, catat versi producer/consumer dan compatibility support. Jangan menganggap setiap versi bitcode dapat dibaca oleh semua tool tanpa syarat.

## CTE07.09 — Clang IR lowering dan correct use of opt/llc

*Lowering* berarti menurunkan representasi abstrak menjadi operasi yang lebih dekat target. Frontend Clang menerjemahkan C/C++/ObjC ke LLVM IR setelah parsing dan semantic analysis, lalu pipeline optimizer dan backend menyiapkan codegen.

Buat source increment.c:

```c
unsigned inc(unsigned x) { return x+1u; }
```

Perintah yang dapat diulang, belum dieksekusi pada lingkungan naskah:

```sh
clang --version
clang -std=c17 -O0 -S -emit-llvm increment.c -o inc-O0.ll
clang -std=c17 -O2 -S -emit-llvm increment.c -o inc-O2.ll
clang -std=c17 -O2 -c -emit-llvm increment.c -o inc.bc
```

O0 sering menghasilkan alloca/load/store dan naskah yang lebih dekat source, tetapi bukan jaminan zero transformation. O2 dapat menghapus penyimpanan dan memberi IR ringkas. Jangan menulis expected literal naming berdasarkan tebakan.

Jika ingin demonstrasi pass tunggal, gunakan modul manual from_memory pada bab 6 yang tidak memuat optnone. Output Clang -O0 dapat mempunyai attribute optnone; pass optimisasi mungkin dilewati. Jangan menyimpulkan mem2reg rusak hanya karena fungsi optnone tidak berubah.

```sh
opt -print-passes
opt -S -passes=mem2reg -verify-each memory.ll -o promoted.ll
opt -S -passes='default<O2>' memory.ll -o optimized.ll
llc -filetype=asm optimized.ll -o optimized.s
llc -filetype=obj optimized.ll -o optimized.o
```

opt menjalankan transformasi/analisis IR. llc menurunkan IR ke assembly atau object sesuai target (bila mode didukung). llc bukan linker; object membutuhkan linking dan runtime yang sesuai. Untuk module yang mempunyai main tanpa external reference tambahan, clang dapat menjadi driver link native.

```sh
clang -O0 memory.ll -o memory-O0
clang -O2 memory.ll -o memory-O2
./memory-O0
./memory-O2
```

Catat versi seluruh tools; jangan mencampurkan clang21 dengan opt versi lain tanpa alasan. Hindari menjalankan cross-target executable sebagai native. New pass manager mendukung pipeline -passes; urutan, nesting module/function dan available passes penting. Jangan mengklaim pass O2 identik dengan Clang O2 yang mempunyai konfigurasi frontend/target sendiri.

## CTE07.10 — IR semantics differential tests dan regression

Regression test menjaga agar perilaku bug yang pernah ditemukan tidak muncul kembali. Differential test membandingkan implementasi dengan oracle. Untuk compiler, kita juga ingin test bentuk transformasi dan validitas IR.

LLVM TestingGuide membedakan unit tests, regression tests di llvm/test yang dijalankan lit, dan whole-program test-suite. lit membaca instruksi RUN dan melaporkan kegagalan. FileCheck memeriksa pola output, bukan eksekusi semantik program.

Contoh mini regression test bentuk transformasi (belum dijalankan secara terpisah):

```llvm
; RUN: opt -S -passes=instcombine %s | FileCheck %s
define i32 @identity(i32 %x) {
entry:
  %v = add i32 %x, 0
  ret i32 %v
}
; CHECK-LABEL: define i32 @identity(
; CHECK-NOT: add
; CHECK: ret i32 %x
```

Prediksi test: instcombine menghapus add 0. CHECK-LABEL membatasi fungsi; CHECK-NOT berlaku pada daerah antara positive checks terkait. Cocokkan keluaran actual tool sebelum menyebut test lulus. Hindari pola terlalu rapuh seperti ID temporaries bila tidak penting.

Differential test berikut memeriksa seluruh pasangan i8 unsigned dengan overflow intrinsic versus aritmetika i16 yang cukup lebar. Input 0..255, jumlah terbesar 510; i16 tidak overflow. Sum modulo dihitung berbeda melalui trunc, flag melalui compare >255. Seluruh 65536 pasangan diuji dengan satu loop.

<!-- llvm-ir-test: cte07-uadd-differential -->
```llvm
declare {i8, i1} @llvm.uadd.with.overflow.i8(i8, i8)
define i32 @main() {
entry:
  br label %loop
loop:
  %index = phi i32 [0, %entry], [%next, %advance]
  %high = lshr i32 %index, 8
  %a = trunc i32 %high to i8
  %b = trunc i32 %index to i8
  %pair = call {i8, i1} @llvm.uadd.with.overflow.i8(i8 %a, i8 %b)
  %sum = extractvalue {i8, i1} %pair, 0
  %carry = extractvalue {i8, i1} %pair, 1
  %wa = zext i8 %a to i16
  %wb = zext i8 %b to i16
  %wide = add i16 %wa, %wb
  %expected = trunc i16 %wide to i8
  %expectedcarry = icmp ugt i16 %wide, 255
  %sumok = icmp eq i8 %sum, %expected
  %carryok = icmp eq i1 %carry, %expectedcarry
  %ok = and i1 %sumok, %carryok
  br i1 %ok, label %advance, label %failed
advance:
  %next = add i32 %index, 1
  %finished = icmp eq i32 %next, 65536
  br i1 %finished, label %passed, label %loop
passed:
  ret i32 0
failed:
  ret i32 1
}
```

Loop mulai index0, berakhir ketika next65536. Pada iterasi terakhir index65535 menghasilkan a=255,b=255. Setiap iterasi membandingkan dua field. Expected exit 0 untuk O0/O2. Gate menguji hasil program; optimizer boleh menyederhanakan perhitungan selama kontrak sama.

Pengujian ini jauh lebih kuat daripada satu contoh 250+10, tetapi bukan pembuktian semua operasi LLVM. Mencocokkan dua binary O0/O2 belum cukup jika oracle tidak independen atau source mempunyai UB. Gunakan oracle matematika untuk kasus defined, test verifier negatif untuk bentuk invalid, dan test transformasi untuk properti struktural.


## Latihan bertingkat

**L1.** Apa beda DataLayout dan target triple?

**L2.** Apa arti e pada layout?

**L3.** Apa arti E?

**L4.** p:64:64:64:32, apa size pointer representation dan index size?

**L5.** i32:32, alignment ABI?

**L6.** S128, natural stack alignment?

**L7.** alignUp(9,4)?

**L8.** Struct {i8,i32,i8} model, field kedua offset?

**L9.** Field ketiga offset?

**L10.** Ukuran total model struct?

**L11.** Packed <{i8,i32,i8}> model size?

**L12.** Apakah packed selalu mengizinkan load align4?

**L13.** Apakah address space3 sama dengan default?

**L14.** Apakah GEP mengubah address space?

**L15.** Apakah semua pointer integral 64 bit?

**L16.** Apa prefix intrinsic LLVM?

**L17.** Apakah intrinsic biasa didefinisikan body oleh user IR?

**L18.** ctpop i8 181?

**L19.** uadd.with.overflow i8 250+10?

**L20.** Apa bedanya overflow intrinsic vs add nuw?

**L21.** Metadata range [3,9), apakah 9 termasuk?

**L22.** Metadata range salah pada load, apa konsekuensi?

**L23.** Apakah debug record #dbg_value instruksi komputasi?

**L24.** Apa fungsi !dbg?

**L25.** Apakah optimized-out variable pasti bug compiler?

**L26.** Apa input dan output llvm-as?

**L27.** Apa input/output llvm-dis?

**L28.** Apakah llvm-as assembler native?

**L29.** Apa fungsi opt -passes=verify?

**L30.** Apa fungsi -verify-each?

**L31.** Perintah Clang untuk textual IR C?

**L32.** Perintah Clang untuk bitcode?

**L33.** Apa output llc -filetype=obj?

**L34.** Apakah llc melakukan link final?

**L35.** Apa fungsi opt -print-passes?

**L36.** Apa risiko optnone pada demonstrasi mem2reg?

**L37.** Apa beda lit dengan FileCheck?

**L38.** Apakah FileCheck membuktikan program hasil berjalan benar?

**L39.** Berapa pasangan unsigned i8?

**L40.** Berapa maksimum penjumlahan dua unsigned i8 dalam widened i16?

## Evaluasi mandiri

4 poin per soal, target 32/40. Nyatakan asumsi target/layout dan batas bukti tool. Jangan mengklaim benchmark atau codegen yang belum dijalankan.

**E1.** Layout asumsi {i8,i32,i8}; hitung padding dan offset packed.

**E2.** Target triple x86_64-unknown-linux-gnu, apakah AVX2 otomatis tersedia?

**E3.** Address space5 pointer size128 indexsize64. Mengapa tidak memakai ptrtoint i64 sebagai model universal?

**E4.** uadd.with.overflow.i8(255,255), oracle widened?

**E5.** ctpop i8 0xf0?

**E6.** Range [3,9) pada load 10. Mengapa branch berdasarkan hasil berisiko?

**E7.** Buat pipeline dari source C menuju native object dengan IR intermediate.

**E8.** Mengapa jangan membandingkan .ll sebelum/after bitcode roundtrip byte-identical sebagai correctness utama?

**E9.** Differential loop index65535, uraikan pasangan dan hasil.

**E10.** Rancang regression compiler untuk bug menghapus branch penjaga division.

## Kunci dan pembahasan

**L1.** DataLayout aturan susunan tipe/pointer; triple identitas target architecture/vendor/OS/environment.

**L2.** Little-endian.

**L3.** Big-endian.

**L4.** 64 dan32 bit.

**L5.** 32 bit (4 byte pada model contoh).

**L6.** 128 bit (16 byte).

**L7.** 12.

**L8.** 4.

**L9.** 8.

**L10.** 12.

**L11.** 6.

**L12.** Tidak, alamat aktual mungkin tidak selaras.

**L13.** Tidak, semantik spesifik target.

**L14.** Tidak.

**L15.** Tidak.

**L16.** llvm.

**L17.** Tidak, reserved dan semantiknya ditentukan LLVM.

**L18.** 5.

**L19.** {4,true}.

**L20.** Intrinsic mengembalikan flag+residu defined; add nuw overflow memberi poison.

**L21.** Tidak.

**L22.** Nilai di luar range menghasilkan poison; bukan runtime validation.

**L23.** Bukan.

**L24.** Attachment lokasi debug/source.

**L25.** Tidak.

**L26.** Textual IR ke bitcode.

**L27.** Bitcode ke textual IR.

**L28.** Tidak.

**L29.** Memeriksa well-formedness IR.

**L30.** Verifikasi setelah tiap pass yang dijadwalkan untuk menemukan IR invalid.

**L31.** clang -S -emit-llvm file.c -o file.ll (tambahkan mode/flags).

**L32.** clang -c -emit-llvm file.c -o file.bc.

**L33.** Native object bila target mode didukung.

**L34.** Tidak.

**L35.** Daftar pass/analyses yang tersedia.

**L36.** Pass optimisasi tertentu dapat dianggap skip.

**L37.** lit menjalankan suite/RUN; FileCheck mencocokkan pola output.

**L38.** Tidak, memeriksa bentuk teks yang diminta.

**L39.** 256×256=65536.

**L40.** 510.

**E1.** Unpacked offset0,4,8 dan size12 (padding internal3/akhir3). Packed offset0,1,5 size6.

**E2.** Tidak; CPU feature dan environment perlu dicek.

**E3.** Representasi lebih besar dari address/index, dapat membawa metadata; trunc dan nonintegral semantics dapat hilang.

**E4.** Wide510, trunc254, carrytrue.

**E5.** 4.

**E6.** Hasil poison, pemakaian pada condition br dapat immediate UB.

**E7.** clang -S -emit-llvm; opt pipeline jika diperlukan; llc -filetype=obj; link driver terpisah untuk executable sesuai target.

**E8.** Printer dapat menormalisasi nama/format; cek struktur dan semantik yang diperlukan.

**E9.** high=255, trunc a=255,b=255, widened510, expected254, carrytrue.

**E10.** Buat IR valid dengan divisor0 jalur nol tak melakukan division; oracle defined result; test transformasi/verifier dan jalankan defined cases O0/O2. Jangan menjalankan IR division-by-zero yang memang UB.

## Kredit sumber

- K40 LLVM21.1.8 pinned 2078da43e25a4623cab2d0d60decddf709aaea28 actual [LangRef](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst) Data Layout/Target Triple, Pointer Type/address spaces, Intrinsic Functions/uadd.with.overflow/ctpop, Metadata/range/!dbg, Debug Records; [SourceLevelDebugging.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/SourceLevelDebugging.rst) Introduction, debugging philosophy, consumers and optimizations.
- K40 actual pinned command guides [llvm-as](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/llvm-as.rst), [llvm-dis](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/llvm-dis.rst), [opt](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/opt.rst), [llc](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/llc.rst), [NewPassManager Invoking opt](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/NewPassManager.rst), [Clang -emit-llvm](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/clang/docs/CommandGuide/clang.rst).
- K40 actual [TestingGuide.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/TestingGuide.rst), tests organization/quick start, [FileCheck](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/FileCheck.rst), [lit](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/lit.rst). Contoh dan oracle mandiri, resep tool/diagnostic belum dieksekusi saat authoring. Gated IR hanya test runtime defined.

Audit independen model BigInt: seluruh 65.536 pasangan i8 dan 131.072 pembandingan hasil/flag, serta popcount181=5. Test LLVM terpisah memeriksa eksekusi actual O0/O2.
