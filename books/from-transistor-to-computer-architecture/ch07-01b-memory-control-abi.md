# Bab 7.1 B — Memori, kendali program dan batas kontrak

Kita telah mengenal posisi bit kode instruksi RV32I. Sekarang kita mengikuti perilakunya terhadap memori dan alur program, serta membedakan aturan ISA dari aturan pemanggilan fungsi.

## TCA07.06 — Load/store, byte addressing dan alignment

*Load* berarti memuat, dan *store* berarti menyimpan. Pada RV32I, instruksi aritmetika tidak membaca operand langsung dari alamat data memori. Kita harus memuat operand ke register, menghitungnya, lalu menyimpan hasil bila perlu.

Alamat efektif menyatakan lokasi byte:

```math
a=(R[rs1]+\operatorname{sx}_{12}(i))\bmod 2^{32}.
```

Misalkan x8 = 1000. Instruksi LW x5,12(x8) membaca empat byte mulai alamat 1012. Angka 12 adalah byte displacement, bukan indeks word.

Misalkan memori mempunyai byte berikut, diurutkan dari alamat rendah:

| Alamat | Byte heksadesimal |
| --- | --- |
| 1012 | 80 |
| 1013 | 34 |
| 1014 | ab |
| 1015 | 12 |

Pada data little-endian, byte pertama menentukan delapan bit rendah hasil.

```math
v=128+52\cdot 2^8+171\cdot 2^{16}+18\cdot 2^{24}.
```

Hasil LW ialah 0x12ab3480.

LB x5,12(x8) hanya memuat byte 0x80 dan memperluas tanda sehingga x5 = 0xffffff80. LBU memuat byte identik tetapi mengisi bit atas dengan nol, menjadi 0x00000080. LH dan LHU bekerja serupa untuk 16 bit. LH pada alamat 1012 memuat halfword 0x3480, yang bertanda positif.

SW menyimpan empat byte rendah register; SH dua, SB satu. Dengan x9 = 0xabcd1234, SB x9,0(x8) menulis 0x34 pada 1000, tidak menulis alamat 1001.

*Alignment* berarti keselarasan alamat dengan batas ukuran akses. Untuk akses s byte, alignment alami memenuhi:

```math
a\bmod s=0.
```

Akses word ke 1012 memenuhi syarat karena 1012 habis dibagi empat. Ke 1013 tidak.

RV32I versi ini tidak mengharuskan semua lingkungan menangani misaligned load/store dengan cara identik. Execution Environment Interface (EEI) menentukan kebijakan yang tersedia: mungkin selesai, mungkin trap atau access fault. Bahkan akses selaras tetap dapat gagal karena izin atau pemetaan alamat.

Akses alami selaras memiliki jaminan atomisitas menurut kontrak akses dasar; akses misaligned tidak memperoleh jaminan yang sama. Atomisitas sebuah akses bukan jaminan rangkaian load-add-store bebas perlombaan antarthread.

Endianness data juga ditetapkan EEI. Bila data big-endian pada contoh ini, nilai word adalah 0x8034ab12. Byte mandiri tidak berubah. Encoding instruksi berupa parcel sendiri mengikuti aturan urutan instruksi spesifikasi, sehingga jangan menyimpulkan endianness instruksi dari data EEI.

## TCA07.07 — Branch, JAL/JALR dan control flow

*Branch* berarti cabang. Ada dua kemungkinan alamat berikutnya pada cabang bersyarat. *Jump* adalah perpindahan tanpa syarat berdasarkan target.

BEQ membandingkan kesamaan pola register. BNE memeriksa ketidaksamaan. BLT/BGE memakai signed; BLTU/BGEU memakai unsigned.

Bila cabang diambil, target relatif terhadap PC instruksi cabang, bukan PC+4:

```math
PC'=\begin{cases}
PC+i_B,&\text{syarat benar},\\
PC+4,&\text{syarat salah}.
\end{cases}
```

Aritmetika alamat menggunakan lebar 32 bit. Pada contoh PC = 120 dan offset -16, branch true menuju 104. Branch false menuju 124.

Apakah target yang tidak selaras selalu menyebabkan pengecualian cabang? Tidak. Pada ISA dasar, syarat harus benar agar misaligned target diperiksa dalam konteks cabang diambil.

JAL (*jump and link*) menyimpan alamat kembali sekaligus melompat.

```math
R'[rd]=PC+4,\qquad PC'=PC+i_J.
```

Jika rd = x0, penyimpanan link dibuang. JAL x1,28 dari PC 100 menyebabkan x1 = 104 dan PC = 128.

JALR memakai nilai register sumber sebagai basis. Setelah penjumlahan immediate, bit rendah dihapus:

```math
t=(R[rs1]+i_I)\bmod 2^{32},\qquad
PC'=2\left\lfloor\frac{t}{2}\right\rfloor.
```

Misal x6 = 121 dan immediate 4. Jumlah 125, penghapusan bit 0 menghasilkan 124. Pada RV32I dasar target tersebut selaras empat byte.

Jika rd sama dengan rs1, target tetap dihitung dari nilai sumber lama. Penulisan link terjadi sebagai hasil langkah. Jangan memakai nilai link sebagai basis target.

Instruksi jump tidak memiliki delay slot terlihat ISA. Jika target valid alignment tetapi fetch di sana mengalami access fault, kesalahan fetch dilaporkan pada instruksi target; jika target misaligned pada jump dasar, pengecualian terkait instruksi jump.

### Contoh loop

Program berikut dimulai pada PC = 100. Setiap instruksi empat byte. Nilai x5 awal 0, x6 awal 3.

```asm
add  x5,x5,x6      # 100
addi x6,x6,-1      # 104
bne  x6,x0,-8      # 108
addi x7,x5,0       # 112
```

Putaran pertama x5 = 3, x6 = 2. BNE true menuju 100.

Putaran kedua x5 = 5, x6 = 1. Putaran ketiga x5 = 6, x6 = 0. BNE false, menuju 112 lalu x7 = 6.

Perhatikan bahwa target cabang adalah 108−8 = 100. Jika seseorang menghitung relatif dari PC+4, ia salah menuju 104.

## TCA07.08 — Pseudoinstruction, assembler dan ABI boundary

Assembler menerjemahkan bahasa assembly ke representasi mesin. Kata *assemble* berasal dari bahasa Prancis lama *assembler*, mengumpulkan.

Pseudoinstruction adalah bentuk mnemonic praktis yang diterjemahkan oleh assembler menjadi satu atau beberapa instruksi nyata. Awalan *pseudo-* dari Yunani *pseudes* berarti semu.

Contoh dalam RV32I:

| Bentuk praktis | Salah satu ekspansi dasar |
| --- | --- |
| nop | addi x0,x0,0 |
| mv x5,x6 | addi x5,x6,0 |
| ret | jalr x0,0(x1) |
| j target | jal x0,target |
| not x5,x6 | xori x5,x6,-1 |

Ekspansi bisa berbeda dalam konteks ekstensi, assembler, atau relaxation linker. Mnemonic bukan jaminan jumlah kata biner tertentu.

### Menyusun konstanta 32 bit

Misalkan kita ingin memuat 0x12345abc dengan LUI dan ADDI.

Bagian rendah 0xabc memiliki bit tanda 1. Interpretasi sebagai signed immediate 12 bit ialah:

```math
2748-4096=-1348.
```

Agar hasil penjumlahan benar, bagian atas perlu ditambah satu.

```asm
lui  x5,0x12346
addi x5,x5,-1348
```

Hasil 0x12346000 - 0x544 = 0x12345abc. Ini salah satu alasan pseudo li tidak selalu satu instruksi.

### Kesepakatan pemanggilan fungsi

Gunakan RISC-V ELF psABI v1.0 (tag 74936a9). Pada konvensi integer standar:

- x1 (ra) menyimpan link pemanggilan.
- x2 (sp) adalah stack pointer.
- x10–x17 (a0–a7) membawa argumen integer; a0/a1 juga digunakan untuk hasil sesuai tipe.
- x5–x7 dan x28–x31 (t0–t6) adalah register sementara yang tidak wajib dipertahankan oleh callee.
- x8–x9 dan x18–x27 (s0–s11) harus dikembalikan ke nilai masuk oleh callee bila diubah.
- gp dan tp memiliki peran khusus; jangan digunakan sesuka hati.

Stack adalah tumpukan penyimpanan; pada ABI standar ini ia tumbuh ke alamat lebih kecil. sp harus tetap selaras 16 byte. ABI khusus seperti ILP32E memiliki ketentuan berbeda.

Contoh berikut adalah fungsi leaf (tidak memanggil fungsi lain), menerima dua integer sebesar satu register melalui a0/a1, mengembalikan penjumlahan modulo 32 bit melalui a0:

```asm
add  a0,a0,a1
ret
```

Dengan argumen 4,7, nilai kembali 11. Bila fungsi memanggil fungsi lain dan masih membutuhkan ra sebelumnya, ia harus menyimpan link tersebut dengan tepat.

Aturan ini bukan batas hardware: JAL x12,offset tetap valid. Tetapi memakai x12 sebagai link tidak otomatis mengikuti ABI standar.

System-call interface bukan otomatis sama dengan calling convention fungsi. Nomor layanan ECALL dan register argumen layanan ditetapkan lingkungan.

## TCA07.09 — RV64, M dan ekstensi opsional

RV64I memperlebar register ke 64 bit. Instruksi dasar masih memakai encoding 32 bit, bukan 64 bit hanya karena register lebih lebar.

Operasi sufiks W, seperti ADDW, mengambil 32 bit rendah operand, menghitung residu 32 bit, lalu memperluas tanda hasil menjadi 64 bit.

Contoh ADDW terhadap 0x000000007fffffff dan 1 menghasilkan:

```math
0x7fffffff+1=0x80000000.
```

Interpretasi bit tanda 32 bit menyebabkan hasil register 0xffffffff80000000.

Pada RV64I, LW memperluas tanda 32 bit ke 64, LWU memperluas nol. LD memuat 64 bit dan SD menyimpan 64 bit. Shift penuh RV64 memakai enam bit jumlah pergeseran; shift W memakai lima bit.

M adalah ekstensi perkalian dan pembagian integer. MUL memberikan XLEN bit rendah hasil. MULH, MULHU dan MULHSU memberikan XLEN bit tinggi dengan interpretasi signed-signed, unsigned-unsigned dan signed-unsigned.

Pada RV32M, perkalian $-3\cdot 5=-15$ menghasilkan produk 64 bit 0xfffffffffffffff1. MUL memberi 0xfffffff1, MULH memberi 0xffffffff.

DIV dan REM bertanda memakai pembulatan menuju nol. Misalnya:

```math
-17=(-3)\cdot5+(-2).
```

DIV -17,5 menghasilkan -3 dan REM -2.

Pembagian nol pada M tidak menghasilkan trap aritmetika: quotient seluruh bit satu; remainder sama dengan dividend. Pembagian nilai bertanda terkecil dengan -1 menghasilkan quotient nilai minimum dan remainder nol.

Zmmul hanya mencakup perkalian; M mencakup Zmmul. Tidak semua prosesor berlabel RV32I mendukung MUL atau DIV.

Ekstensi C menyediakan encoding terkompresi; A menyediakan operasi atomik; F/D operasi floating-point; V operasi vektor. Ini contoh ekstensi terpisah, masing-masing memiliki versi dan syarat. Penyebutan nama tidak mengklaim audit seluruh extension tersebut.

## TCA07.10 — Kontrak trap, FENCE dan batas execution environment

Trap ialah perpindahan kendali ke lingkungan penanganan peristiwa. *Exception* biasanya merupakan peristiwa terkait instruksi yang sedang berjalan; *interrupt* merupakan peristiwa asinkron dari sumber lain. Detail berbeda sesuai arsitektur dan privilege.

Dalam RV32I, ECALL meminta layanan EEI, EBREAK meminta penanganan debug/lingkungan. Keduanya tidak memberikan nomor layanan universal atau mekanisme UI. Pengaturan privilege dan trap handler berada di luar definisi inti bab ini.

Misaligned branch, ilegal instruksi yang benar-benar ditetapkan ilegal, dan gagal akses merupakan contoh pengecualian yang mungkin. Jangan menyamakan unsupported instruction pada emulator subset dengan klaim ilegal universal untuk semua ekstensi.

*Fence* secara harfiah berarti pagar. FENCE menyediakan kendala pengurutan observasi operasi memori atau I/O antara predecessor dan successor. Ia bukan berarti flush semua cache, menyelesaikan semua perangkat eksternal, atau memberi mutual exclusion.

Misalnya kita memilih FENCE w,r untuk mengurutkan penulisan sebelum pembacaan berikutnya menurut kontrak pengamatan memori. FENCE rw,rw memberi kendala lebih luas pada read/write memori. Ordering I/O menggunakan I dan O apabila EEI mengklasifikasikan akses tersebut demikian.

FENCE biasa tidak menggantikan mekanisme sinkronisasi fetch instruksi. FENCE.I adalah bagian ekstensi Zifencei, dengan cakupan yang berbeda. Koherensi antarahart dan memory ordering dibahas lebih lanjut pada domain ini.

HINT merupakan encoding yang dapat membawa saran optimasi. Implementasi boleh mengabaikan petunjuknya sesuai kontrak. ADD yang membuang hasil ke x0 dapat menjadi encoding hint, tetapi LW ke x0 tidak menjadi hint tanpa efek.

Epistemologi: untuk menyimpulkan program portabel, diperlukan ISA yang cocok, ABI yang cocok, dan EEI yang menyediakan akses serta layanan yang diperlukan. Mengetahui register 32 bit saja tidak cukup.


## Latihan bertingkat

**L1.** x8=200. Hitung alamat LW x5,-12(x8).

**L2.** Word little-endian byte 78,56,34,12. Berapa nilainya?

**L3.** Word big-endian byte yang sama?

**L4.** LB membaca 0xf2. Berapa pola RV32?

**L5.** LBU membaca 0xf2.

**L6.** LH little-endian membaca 00,80.

**L7.** LHU little-endian membaca 00,80.

**L8.** SH dari register 0x1234abcd. Tuliskan dua byte little-endian.

**L9.** Apakah alamat 18 selaras halfword?

**L10.** Apakah alamat 18 selaras word?

**L11.** Apakah word aligned pasti bebas access fault?

**L12.** Mengapa load ke x0 tetap dilaksanakan?

**L13.** PC=300, BEQ true offset +12.

**L14.** PC=300, BEQ false offset +12.

**L15.** PC=300, BNE false offset -14. Trap misalignment target?

**L16.** PC=300, BNE true offset -14.

**L17.** x10=0xffffffff, x11=2. BLT true?

**L18.** Untuk operand sama BLTU true?

**L19.** JAL x1,-8 dari PC 300.

**L20.** JAL x0,16 dari PC 300.

**L21.** JALR x1,1(x6), x6=302, PC=100.

**L22.** JALR x1,1(x6), x6=303, PC=100.

**L23.** JALR x6,4(x6), x6=100, PC=200.

**L24.** Terjemahkan mv x7,x8 ke instruksi dasar.

**L25.** Terjemahkan not x7,x8.

**L26.** Terjemahkan ret.

**L27.** Apakah li selalu sebuah instruksi native?

**L28.** Susun 0x00123800 melalui LUI dan ADDI.

**L29.** Register untuk argumen integer pertama ABI standar?

**L30.** Callee mengubah s3. Tanggung jawabnya?

**L31.** Caller ingin mempertahankan nilai t0 melintasi panggilan. Siapa menjaga?

**L32.** sp=0x1000, alokasi 24 byte langsung menghasilkan sp berapa? Selaras?

**L33.** RV64 ADDW 0xffffffff dan 1.

**L34.** RV64 LW membaca 0x87654321.

**L35.** RV64 LWU nilai sama.

**L36.** RV32M MUL -1 dan 2.

**L37.** RV32M MULHU 0xffffffff dan 2.

**L38.** RV32M DIV 13,0 dan REM 13,0.

**L39.** Zmmul mencakup DIV?

**L40.** Apakah FENCE w,r merupakan lock?

## Evaluasi mandiri

Setiap soal 4 poin: metode 2, hasil 2. Target minimal 32/40. Jangan lanjut ke implementasi jika masih mencampur alignment, target cabang dan link.

**E1.** Memori little-endian mulai 40 berisi 01,02,ff,80. LH x5,2(x8), x8=40; hasil dan alignment?

**E2.** Simpan SW dari 0xabcde123 ke alamat 100. Apa empat byte?

**E3.** Loop 100: ADDI x5,x5,-1;104: BNE x5,x0,-4;108: NOP. x5 awal3. Berapa instruksi sebelum PC108?

**E4.** JALR x1,0(x1) dengan x1 awal 0x200, PC 0x100. Hitung.

**E5.** Encode JALR x0,0(x1), kata 32 bit.

**E6.** Rakit konstanta 0x71234fed melalui LUI/ADDI.

**E7.** Fungsi non-leaf menggunakan s0 dan ra. Apa yang harus dipertahankan?

**E8.** Bandingkan ADD RV64 dan ADDW dari 0x000000007fffffff+1.

**E9.** RV32M DIV minimum −1 dan REM minimum −1. Jelaskan batas.

**E10.** Program meminta layanan ECALL dan menganggap nomor layanan universal, serta memakai FENCE untuk lock. Dua kesalahan?

## Kunci dan pembahasan

**L1.** 188, karena offset signed −12.

**L2.** 0x12345678.

**L3.** 0x78563412.

**L4.** 0xfffffff2, sign extension.

**L5.** 0x000000f2.

**L6.** 0xffff8000, karena 0x8000 bertanda negatif.

**L7.** 0x00008000.

**L8.** cd, ab; hanya 16 bit rendah.

**L9.** Ya, 18 habis dibagi dua.

**L10.** Tidak, residu dua.

**L11.** Tidak, belum tentu alamat dapat diakses.

**L12.** Efek akses, termasuk pengecualian, tetap harus terjadi.

**L13.** 312.

**L14.** 304.

**L15.** Tidak dari target cabang karena tidak diambil.

**L16.** Target 286 tidak selaras empat; exception RV32I dasar.

**L17.** Ya, −1<2.

**L18.** Tidak, 4294967295>2.

**L19.** x1=304, PC=292.

**L20.** x0 tetap 0, PC=316.

**L21.** Jumlah303, clear bit0 menjadi302; target tidak selaras 4 pada RV32I dasar, trap.

**L22.** Target304, link104.

**L23.** Target104 menurut nilai lama, x6=204 sesudahnya.

**L24.** addi x7,x8,0.

**L25.** xori x7,x8,-1.

**L26.** jalr x0,0(x1).

**L27.** Tidak, ekspansi bergantung konstanta dan konteks.

**L28.** lui x5,0x124 lalu addi x5,x5,-2048.

**L29.** a0 (x10).

**L30.** Mengembalikan nilai masuk s3 sebelum kembali.

**L31.** Caller; t0 tidak termasuk callee-saved.

**L32.** 0x0fe8, tidak selaras 16; untuk ABI standar perlu ukuran frame sesuai alignment.

**L33.** 0, hasil 32 bit wrap lalu sign extend.

**L34.** 0xffffffff87654321.

**L35.** 0x0000000087654321.

**L36.** 0xfffffffe.

**L37.** 1, upper 32 dari produk 0x00000001fffffffe.

**L38.** Quotient 0xffffffff, remainder 13.

**L39.** Tidak, hanya kelompok perkalian.

**L40.** Tidak; hanya mengatur observasi kelompok operasi, bukan eksklusi mutual.

**E1.** Alamat42 selaras dua; halfword 0x80ff, sign extension 0xffff80ff.

**E2.** 23,e1,cd,ab pada little-endian.

**E3.** Enam: tiga ADDI dan tiga BNE, dua BNE diambil.

**E4.** Target 0x200 dari nilai lama; link 0x104 menggantikan x1.

**E5.** 0x00008067.

**E6.** lui x5,0x71235; addi x5,x5,-19. 0xfed=4077→−19.

**E7.** Nilai masuk s0 wajib dikembalikan; link ra masuk perlu disimpan sebelum call kedua bila masih digunakan untuk kembali; sp tetap selaras.

**E8.** ADD: 0x0000000080000000; ADDW: 0xffffffff80000000.

**E9.** Dividend −2147483648, divisor −1: quotient tetap −2147483648 karena overflow kontrak M, remainder 0.

**E10.** Layanan ditentukan EEI, bukan opcode; FENCE menetapkan ordering, bukan atomisitas transaksi atau mutual exclusion.

## Kredit dan batas sumber

- K19, [RISC-V Unprivileged ISA 20240411, RV32I §§1.5–1.9](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), [RV64I §§3.1–3.3](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv64.html), [M v2.0 dan Zmmul v1.0 §§12.1–12.3](https://docs.riscv.org/reference/isa/v20240411/unpriv/m-st-ext.html). Rujukan dipakai untuk semantik dan batas ISA; contoh dibuat sendiri.
- K31, [RISC-V ELF psABI v1.0, tag 74936a9, register dan integer calling convention](https://github.com/riscv-non-isa/riscv-elf-psabi-doc/blob/v1.0/riscv-cc.adoc). Dipilih versi ratified yang dipin, bukan naskah prerelease yang bergerak; ABI khusus sistem tidak tercakup penuh.
- K30, [Nand2Tetris Project 4](https://www.nand2tetris.org/project04) sebagai pembanding proses assembly; sintaks Hack tidak digunakan sebagai sintaks RISC-V.

Audit contoh dan kasus representasi: 269.064 pemeriksaan nontrivial JavaScript, termasuk seluruh 65.536 halfword, seluruh 256 byte, konstruksi lima konstanta 32 bit dan kasus target/hasil. Ini bukan eksekusi RISC-V maupun pengujian ABI.
