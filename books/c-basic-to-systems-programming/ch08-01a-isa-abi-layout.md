# Bab 8.1 A — Hubungan kode C, instruksi dan ABI

Kita telah mengetahui bagaimana beberapa unit C digabung. Sekarang kita menelusuri bagaimana fungsi C dipanggil dan nilai C direpresentasikan pada target mesin.

## CSP08.01 — Mapping C ke ISA dan as-if rule

C mempunyai mesin abstrak; aturan bahasa menetapkan perilaku selama syarat operasi dipenuhi. Mesin konkret menggunakan ISA dan organisasi hardware tertentu.

*As-if rule* merujuk kebebasan implementasi menjalankan bentuk lain selama memenuhi perilaku yang diwajibkan oleh mesin abstrak C. Tidak semua perhitungan internal perlu dilakukan secara literal. Nilai lokal yang tidak dipakai dan tidak menghasilkan efek yang diperlukan dapat dihapus.

Misalnya:

```c
unsigned twice(unsigned x) {
    return x + x;
}
```

Compiler dapat memilih add, shift atau instruksi lain yang memberikan hasil yang diwajibkan. Unsigned addition bersifat modulo menurut lebar tipe C. Jika target mempunyai unsigned int 32 bit, hasil x+x adalah:

```math
y=(2x)\bmod 2^{32}.
```

Instruksi mesin yang dipilih masih harus konsisten dengan tipe dan semantik sumber. Jika kode melakukan signed overflow, wrap 32 bit pada mesin bukan janji bahwa bahasa C mengizinkan program tersebut.

Observable behavior mencakup efek yang dipersyaratkan terhadap file, interaksi I/O dan akses volatile. Optimizer tidak boleh menghapus efek yang diperlukan semata-mata karena nilai hasil tidak dipakai.

Volatile bukan alat sinkronisasi antarthread. Ia juga bukan janji bahwa setiap ekspresi menjadi tepat satu instruksi mesin. Standar atomics dan platform menentukan aturan konkurensi.

Epistemologi: sebuah listing assembly menunjukkan pilihan translator versi/target tertentu. Tidak menyatakan semua C harus diterjemahkan demikian. Untuk memahami kinerja, kita memerlukan bukti assembly dan pengukuran nyata, bukan hanya jumlah baris C.

## CSP08.02 — Calling convention, register dan stack frame

Calling convention adalah aturan siapa meletakkan argumen, siapa menyimpan register dan bagaimana fungsi kembali. Caller ialah pemanggil, callee yang dipanggil. *Convention* berasal dari Latin *convenire*, bersepakat.

Kita bandingkan dua ABI yang dipin: RISC-V ELF psABI v1.0 dan System V x86-64 psABI low-level-sys-info.tex commit 730c89b4. Windows x64 memakai aturan berbeda, walaupun ISA sama. Tidak semua jenis parameter mengikuti aturan integer sederhana.

| Fungsi | RISC-V ABI integer standar | x86-64 SysV integer sederhana |
| --- | --- | --- |
| argumen integer awal | a0–a7 | rdi,rsi,rdx,rcx,r8,r9 |
| hasil integer sederhana | a0 | rax |
| alamat kembali | ra (x1), sesuai konvensi | didorong call ke stack |
| register preserved contoh | s0–s11 | rbx,rbp,r12–r15 |
| stack pointer | sp (x2) | rsp |

Floating-point, aggregate, argumen variadic dan hasil besar memakai aturan klasifikasi tambahan. Pada x86-64 SysV, argumen scalar float/double biasa menggunakan register xmm yang tersedia; pada RISC-V hardware floating-point convention, fa0–fa7 dipakai bila aturan ABI mengizinkan.

Callee-saved berarti nilai masuk harus dipulihkan sebelum kembali jika register diubah. Caller-saved berarti caller jangan menganggap nilai lama bertahan melintasi call. Tidak semua register harus disimpan setiap saat; simpan yang diperlukan untuk memenuhi kontrak.

### Contoh stack frame

Stack frame ialah daerah penyimpanan runtime yang berhubungan dengan pemanggilan. Ukurannya bergantung kebutuhan menyimpan register, temporaries, argumen stack dan alignment. Compiler dapat menghilangkan frame fisik pada fungsi leaf tertentu.

RISC-V standard ABI memakai sp selaras 16 byte pada entry dan selama eksekusi. Misalkan sp awal 0x2000 dan fungsi memerlukan 24 byte. Alokasikan 32 byte agar alignment terjaga:

```math
0x2000-0x20=0x1fe0.
```

Jika fungsi harus memanggil fungsi lain sambil mempertahankan ra, simpan link lama di frame yang sesuai. Pada fungsi kembali, sp dipulihkan.

Pada x86-64 SysV biasa, rsp sebelum call selaras 16. Instruksi call menyimpan return address delapan byte; pada entry, rsp+8 selaras 16. Jika rsp sebelum call 0x2000, entry menjadi 0x1ff8. Ini berbeda dari aturan RISC-V. Syarat alignment dapat lebih ketat untuk beberapa argumen stack lebar.

x86-64 SysV menyediakan red zone 128 byte di bawah rsp pada konteks yang ditentukan, dapat dipakai leaf untuk data sementara yang tidak dibutuhkan melintasi call. Jangan memakai asumsi itu untuk semua ABI atau kernel.

Frame pointer bukan kewajiban bahwa setiap fungsi harus memiliki rbp khusus. Unwind metadata dapat membantu debugger mengetahui frame tanpa frame pointer eksplisit.

Pada psABI x86-64 commit tersebut, excess bits untuk nilai kelas INTEGER yang tidak terdapat dalam representasi tipe tidak ditentukan. Jangan bergantung pada upper register bits untuk argumen kecil. RISC-V ABI memiliki aturan perluasan tersendiri.

## CSP08.03 — ABI, padding, alignment dan interoperability

ABI adalah kontrak antarbinary, termasuk tipe, layout, cara passing, symbol conventions dan interaksi runtime. *Interoperability* berarti bagian yang dibuat terpisah dapat bekerja bersama dengan kontrak yang cocok.

Padding adalah ruang tambahan yang mungkin ada untuk alignment member atau ukuran total struct. C menentukan urutan member struct non-bit-field meningkat sesuai deklarasi dan mengizinkan padding di antara atau di akhir (bukan sebelumnya).

Asumsikan target byte 8 bit dengan uint32_t size/alignment 4 dan uint16_t size/alignment 2; struct alignment 4, compiler memakai minimal padding sesuai alignment. Contoh:

```c
struct Record {
    unsigned char tag;
    uint32_t value;
    uint16_t code;
};
```

tag mulai offset 0, satu byte. value perlu kelipatan 4 sehingga offset 4. code mulai offset 8. Ukuran minimum field+padding sampai 10; array struct membutuhkan elemen berikut selaras 4, sehingga ukuran struct 12 pada ABI/asumsi ini.

| Offset | Isi |
| --- | --- |
| 0 | tag |
| 1–3 | padding |
| 4–7 | value |
| 8–9 | code |
| 10–11 | padding akhir |

Jangan mengklaim sizeof selalu 12 pada seluruh C. Ukur offsetof, sizeof dan _Alignof. Jika protokol memerlukan layout tertentu, gunakan serialisasi eksplisit; jangan mengirim raw struct berisi padding dan endianness host.

Data model LP64 lazim pada x86-64 SysV Linux: int 32, long dan pointer 64. LLP64 pada Windows x64 mempunyai long 32 dan pointer 64. ILP32 menggunakan int, long dan pointer 32. Tipe C tidak memiliki lebar identik pada seluruh target.

C17 mencakup tipe exact-width seperti uint32_t hanya bila tersedia. uintptr_t juga opsional. Gunakan size_t untuk ukuran objek, ptrdiff_t untuk selisih pointer yang diizinkan, dan format printf yang cocok.

Contoh standalone yang memeriksa properti portable layout struct tanpa memaksakan offset ABI tertentu, serta membaca representasi melalui unsigned char:

<!-- c17-test: csp08-layout -->
```c
#include <assert.h>
#include <stddef.h>
#include <string.h>
struct Record {
    unsigned char tag;
    unsigned int value;
    unsigned short code;
};
int main(void) {
    struct Record r = {1, 17, 4};
    assert(offsetof(struct Record, tag) == 0);
    assert(offsetof(struct Record,value) >= sizeof r.tag);
    assert(offsetof(struct Record,code) >=
           offsetof(struct Record,value) + sizeof r.value);
    assert(sizeof r >= offsetof(struct Record,code)+sizeof r.code);
    assert(sizeof r % _Alignof(struct Record) == 0);
    unsigned char bytes[sizeof r];
    memcpy(bytes, &r, sizeof r);
    assert(bytes[0] == 1);
    return 0;
}
```

Membaca object representation melalui unsigned char sah; jangan membandingkan seluruh raw struct dengan memcmp untuk kesamaan nilai, karena padding dapat berbeda.

Library ABI harus konsisten dalam calling convention, tipe/packing/alignment dan compiler flags yang memengaruhi layout. Fungsi dari bahasa lain memerlukan bridge kompatibel C, konvensi pemilikan memori, status kesalahan dan lifetime yang disepakati. Linker sukses saja tidak membuktikan kesepakatan itu.

## CSP08.04 — Assembly inspection dan signed/unsigned ops

Mari menulis fungsi terpisah:

```c
int less_signed(int a, int b) { return a < b; }
int less_unsigned(unsigned a, unsigned b) { return a < b; }
```

Dengan target RV32I dan int/unsigned 32 bit, representasi a0,a1 membawa argumen. Implementasi ilustratif, bukan disassembly aktual:

```asm
less_signed:
    slt a0,a0,a1
    ret
less_unsigned:
    sltu a0,a0,a1
    ret
```

Keduanya membandingkan bit register yang sama, tetapi kontrak interpretasinya berbeda. Untuk pola 0xffffffff dan 1, SLT benar, SLTU salah. Ini sesuai C bila tipe sumber masing-masing benar dan target mengikuti asumsi.

Periksa mixed signed/unsigned: pada int dan unsigned int dengan rank sama, usual arithmetic conversions mengubah int ke unsigned int. Ekspresi -1 < 1u menjadi false secara matematis, karena -1 dikonversi menjadi UINT_MAX.

C17 unsigned conversion menggunakan residu modulo. Signed right shift nilai negatif bersifat implementation-defined; jangan menyamakan SRA RV32I dengan perilaku universal C. Pembagian signed -7/2 membulat menuju nol (-3), sedangkan arithmetic right shift -7 satu bit pada RV32I memberi -4.

Pengujian C17 portable:

<!-- c17-test: csp08-isa-semantics -->
```c
#include <assert.h>
#include <limits.h>
static int signed_less(int a, int b) { return a < b; }
static int unsigned_less(unsigned a, unsigned b) { return a < b; }
int main(void) {
    assert(signed_less(-1, 1));
    assert(!unsigned_less((unsigned)-1, 1u));
    assert((unsigned)-1 == UINT_MAX);
    assert(UINT_MAX + 1u == 0u);
    assert(-7 / 2 == -3);
    return 0;
}
```

Untuk menginspeksi assembly secara nyata, simpan fungsi less_signed dan less_unsigned sebagai ops.c. Jalankan GCC versi/target host yang tersedia:

```sh
gcc -std=c17 -O2 -S ops.c -o ops.s
gcc -std=c17 -O2 -c ops.c -o ops.o
objdump -dr ops.o
```

Untuk RISC-V gunakan cross-compiler dengan target serta ABI sesuai, bukan opsi -march target yang tidak didukung oleh host compiler. Contoh perintah clang jika instalasi mendukung backend RISC-V:

```sh
clang --target=riscv32-unknown-elf -march=rv32i -mabi=ilp32 \
  -std=c17 -O2 -S ops.c -o ops-rv32.s
```

Prediksi perbedaan instruksi signed/unsigned perlu diperiksa dari assembly yang benar-benar dihasilkan. Jangan melaporkan instruksi di atas sebagai output compiler sampai reproduksi berhasil. Objdump host mungkin tidak mendukung disassembly semua target.


## Latihan bertingkat

**L1.** Apa perbedaan mesin abstrak C dan ISA?

**L2.** Apa arti as-if rule?

**L3.** Apakah x+x harus diterjemahkan ADD?

**L4.** Unsigned 32-bit x=0x80000000, twice(x)?

**L5.** Apakah wrap signed hardware membuktikan signed overflow C legal?

**L6.** Apakah komputasi lokal tak terpakai harus dipertahankan?

**L7.** Apakah volatile sama dengan atomic?

**L8.** Apakah melihat satu listing assembly membuktikan output semua compiler?

**L9.** Apa caller?

**L10.** Apa callee?

**L11.** Register argumen pertama pada RISC-V integer standar?

**L12.** Register argumen kedua pada x86-64 SysV integer?

**L13.** Register hasil integer sederhana pada x86-64 SysV?

**L14.** Register hasil sederhana RISC-V?

**L15.** Apakah Windows x64 pasti memakai register argumen x86-64 SysV?

**L16.** Apa arti callee-saved?

**L17.** Apakah semua register caller-saved perlu disimpan setiap call?

**L18.** RISC-V s3 diubah. Siapa harus memulihkannya?

**L19.** x86-64 SysV rbx diubah. Siapa harus memulihkannya?

**L20.** RISC-V sp=0x1000, butuh frame 20 byte. Alokasi minimal kelipatan16?

**L21.** x86-64 SysV rsp sebelum call 0x1000, sesudah push return?

**L22.** Apakah frame pointer selalu wajib?

**L23.** Apa batas red zone SysV?

**L24.** Apa arti padding?

**L25.** Apa fungsi offsetof?

**L26.** Apa fungsi _Alignof?

**L27.** Apakah C mengizinkan padding sebelum member pertama non-bit-field?

**L28.** Model tag byte, uint32 align4: offset value?

**L29.** Tambahkan code uint16 align2. Offset code?

**L30.** Ukuran model struct tersebut?

**L31.** Apakah sizeof(struct Record) universal 12?

**L32.** Apa beda LP64 dan LLP64?

**L33.** Mengapa tidak kirim raw struct sebagai format wire portabel?

**L34.** Apakah uint32_t wajib pada semua implementasi?

**L35.** Apa tipe C lazim untuk sizeof?

**L36.** RV32I SLT 0xffffffff dan 1 menghasilkan?

**L37.** SLTU operand sama menghasilkan?

**L38.** C -1 < 1u pada rank yang sama?

**L39.** C signed -7/2?

**L40.** RV32I SRA -7 satu bit?

## Evaluasi mandiri

Skor 4 per soal, target 32/40. Nyatakan asumsi ABI/type width sebelum menghitung layout atau register hasil.

**E1.** Beri contoh optimisasi as-if yang tidak legal.

**E2.** RISC-V callee memanggil fungsi lain, masih perlu ra; jelaskan frame.

**E3.** SysV sebelum call rsp0x3000. Entry dan alignment?

**E4.** Susun layout asumsi align4 pada struct {char c; unsigned short s; unsigned int i;}, sizes1,2,4.

**E5.** Susun layout asumsi sama {unsigned int i; char c; unsigned short s;}.

**E6.** Bagaimana menguji portable layout tanpa hardcode ukuran?

**E7.** Jika dua nilai struct sama tetapi memcmp tidak sama, diagnosis?

**E8.** Apakah argumen float/double SysV mengikuti rdi/rsi?

**E9.** Mengapa kode asm harus membedakan operasi signed/unsigned walaupun pola bit sama?

**E10.** Tulis rencana memverifikasi C-to-ISA untuk less_signed/less_unsigned.

## Kunci dan pembahasan

**L1.** C menentukan semantik bahasa; ISA menentukan operasi mesin konkret.

**L2.** Implementasi boleh memilih cara berbeda asalkan memenuhi perilaku yang dipersyaratkan.

**L3.** Tidak, shift atau cara lain dapat setara.

**L4.** 0 modulo 2^32.

**L5.** Tidak, C17 signed overflow UB.

**L6.** Tidak bila efek yang diperlukan tidak hilang.

**L7.** Tidak.

**L8.** Tidak, hanya toolchain/flags/target itu.

**L9.** Fungsi pemanggil.

**L10.** Fungsi yang dipanggil.

**L11.** a0.

**L12.** rsi.

**L13.** rax.

**L14.** a0.

**L15.** Tidak, ABI berbeda.

**L16.** Nilai masuk harus tetap ketika callee kembali.

**L17.** Hanya nilai yang dibutuhkan melintasi call, jika akan ter-clobber.

**L18.** Callee.

**L19.** Callee.

**L20.** 32 byte, sp=0x0fe0.

**L21.** 0x0ff8.

**L22.** Tidak.

**L23.** 128 byte dalam konteks ABI user-space terkait; bukan jaminan lintas call/platform.

**L24.** Ruang tambahan di antara anggota atau akhir struct untuk layout/alignment.

**L25.** Offset dalam byte C dari awal struct ke member yang valid.

**L26.** Alignment requirement tipe.

**L27.** Tidak.

**L28.** 4.

**L29.** 8.

**L30.** 12 karena pembulatan ukuran sampai kelipatan4.

**L31.** Tidak, tergantung ABI/implementasi.

**L32.** LP64 long dan pointer 64; LLP64 long 32, pointer64; int biasa32 pada dua model.

**L33.** Padding, endianness dan layout ABI berbeda.

**L34.** Tidak, exact-width tersedia jika representasi yang memenuhi ada.

**L35.** size_t.

**L36.** 1, interpretasi signed -1<1.

**L37.** 0.

**L38.** False, -1 dikonversi ke UINT_MAX.

**L39.** -3, truncation toward zero.

**L40.** -4; C negative signed shift bukan kontrak universal.

**E1.** Menghapus akses volatile atau output yang wajib terjadi hanya karena nilai hasil tidak dipakai.

**E2.** Simpan ra lama sebelum call, jaga sp 16-byte alignment, pulihkan ra/sp ketika kembali.

**E3.** 0x2ff8, rsp+8=0x3000 selaras16.

**E4.** c0, padding1, s2–3, i4–7, total8.

**E5.** i0–3,c4,padding5,s6–7,total8.

**E6.** Gunakan offsetof untuk urutan/ukuran minimum, sizeof untuk batas akhir, _Alignof untuk alignment; jangan hardcode12.

**E7.** Padding bisa berbeda; bandingkan member yang relevan atau serialisasi eksplisit.

**E8.** Biasanya xmm sesuai klasifikasi; aturan integer sederhana tidak universal.

**E9.** Urutan matematis berbeda, seperti pola semua satu dianggap -1 vs UINT_MAX.

**E10.** Compile ops.c dengan target dan ABI dipin, inspeksi assembly/object actual, cocokkan tipe/semantik signed/unsigned, jalankan test outcome tanpa mengklaim listing prediksi sebagai output.

## Kredit sumber

- K23 [WG14 N3096 §5.1.2.3, §6.2.6–8, §6.3.1.1–8, §6.5.5/.7, §6.7.2.1](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), draft C23 pp12–14,41–43,44–48,83,85,102–106. Untuk latihan C17, jangan menggunakan perubahan C23 seperti asumsi representasi signed universal.
- K31 [RISC-V ELF psABI v1.0, 74936a9, Integer Register/Calling Conventions](https://github.com/riscv-non-isa/riscv-elf-psabi-doc/blob/v1.0/riscv-cc.adoc), aturan entry, passing, preservation. K19 [RV32I v2.1 20240411 §1.4.2](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), SLT/SLTU/SRA.
- K36 [x86-64 System V psABI source resmi commit 730c89b4, Low Level System Information](https://gitlab.com/x86-psABIs/x86-64-ABI/-/raw/730c89b4/x86-64-ABI/low-level-sys-info.tex), Scalar Types, Register Usage, Stack Frame, Parameter Passing/Returning; revisi dipin, source actual, bukan klaim audit PDF penuh. [GCC14.2 Overall Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/Overall-Options.html) dan [GNU binutils 2.44 objdump](https://sourceware.org/binutils/docs-2.44/binutils.html).
- K35 [CS:APP3e Ch7 main-relo.d](https://csapp.cs.cmu.edu/3e/ics3/code/link/main-relo.d), actual disassembly resmi sebagai contoh bukti konkret, bukan kode program yang diklaim dihasilkan oleh contoh naskah.
