# Bab 7.1 A — Kontrak mesin dan format instruksi RV32I

Pada bab sebelumnya, kita telah membangun pengertian tentang rangkaian yang menghitung dan menyimpan keadaan. Sekarang kita memerlukan kesepakatan yang memungkinkan suatu program mengendalikan rangkaian itu.

Kita menggunakan RISC-V RV32I sebagai contoh utama. Angka dalam bab ini adalah contoh yang dibuat untuk pembelajaran. Kita tidak menganggap semua prosesor menggunakan encoding atau aturan RISC-V.

## TCA07.01 — ISA, arsitektur dan mikroarsitektur

Bayangkan dua prosesor menerima bilangan biner yang sama sebagai instruksi. Jika keduanya menjanjikan perilaku mesin yang sama, program tidak harus mengetahui berapa banyak adder yang dimiliki masing-masing prosesor.

**Instruction Set Architecture (ISA)** adalah kontrak tentang instruksi yang dapat diminta program, cara menyatakan operand, dan perubahan keadaan mesin yang dijanjikan. *Instruction* berasal dari bahasa Latin *instruere*, mengatur atau mengajarkan. *Architecture* melalui bahasa Latin berasal dari bahasa Yunani *arkhitekton*, pembangun utama.

Istilah arsitektur komputer kadang mencakup rancangan sistem secara lebih luas. Dalam pembahasan lokal ini, kita membedakan kontrak ISA dan implementasinya secara tegas.

**Mikroarsitektur** ialah organisasi internal yang mewujudkan kontrak tersebut. Awalan *micro-* berasal dari bahasa Yunani *mikros*, kecil. Kata ini merujuk pada tingkat detail implementasi, bukan ukuran fisik chip secara harfiah.

Contoh: prosesor A menyelesaikan ADD dengan satu siklus. Prosesor B mengambil tiga siklus. Jika nilai arsitektural yang dihasilkan sama dan semua ketentuan ISA dipenuhi, keduanya dapat mengimplementasikan ISA yang sama.

Tiga lapis pertanyaan perlu dibedakan:

- ISA: apa yang harus terjadi?
- Mikroarsitektur: bagaimana rangkaian melakukan itu?
- ABI (*Application Binary Interface*): bagaimana bagian program biner bekerja sama, misalnya register argumen dan penempatan nilai kembali?

Kita tidak dapat menyimpulkan jumlah siklus, jumlah transistor, atau penggunaan cache hanya dari opcode ADD. Sebaliknya, gambar datapath tidak cukup untuk membuktikan bahwa semua instruksi ISA dipenuhi.

Dari sudut epistemologi, spesifikasi merupakan sumber aturan normatif. Pengamatan pada mesin tertentu merupakan bukti tentang implementasi tersebut, bukan bukti bahwa semua implementasi wajib bertindak sama.

RISC dalam RISC-V berarti *Reduced Instruction Set Computer*. Penyebutan RISC bukan jaminan bahwa setiap instruksi memiliki latensi sama, atau bahwa semua implementasi selalu lebih cepat.

MIT 6.004 menggunakan mesin Beta sebagai sarana belajar. Nand2Tetris menggunakan Hack. Keduanya memberi contoh cara menghubungkan instruksi dengan rangkaian. Encoding Beta dan Hack tidak identik dengan RISC-V.

## TCA07.02 — Stored program, PC dan register RV32I

*Stored program* berarti representasi program disimpan di suatu memori yang dapat dibaca untuk memperoleh instruksi. Sebuah implementasi dapat memiliki jalur terpisah untuk instruksi dan data. Model program tersimpan tidak mewajibkan satu port fisik yang digunakan bergantian.

Register adalah penyimpanan kecil yang dapat diberi nama oleh instruksi; kata ini melalui bahasa Latin *registrum* berhubungan dengan catatan. *Program counter* (PC) menyimpan alamat instruksi yang sedang dikerjakan pada model arsitektural.

RV32I memiliki 32 register integer, masing-masing 32 bit. Register x0 selalu dibaca sebagai nol. Penulisan x0 tidak mengubah nilainya. Register x1 sampai x31 menyimpan pola bit yang dapat diinterpretasikan sesuai instruksi.

Jumlah register yang diberi nama memerlukan lima bit pemilih:

```math
2^5=32.
```

Lebar register disebut XLEN. Pada RV32I, XLEN = 32. Pola register yang semuanya satu dapat diartikan sebagai $-1$ atau $2^{32}-1$. Instruksi menentukan interpretasinya.

Kita menggunakan model arsitektural yang tidak sedang mengalami trap dan hanya menjalankan instruksi dasar 32 bit. Bila alamat instruksi kini 100 dan instruksi tidak mengalihkan eksekusi, alamat berikutnya ialah:

```math
100+4=104.
```

PC menyatakan alamat byte, bukan nomor instruksi. Empat byte pada instruksi 32 bit memberikan perpindahan empat.

Jangan menyimpulkan semua RISC-V selalu memakai kenaikan empat. Ekstensi C mengizinkan instruksi terkompresi 16 bit, dan IALIGN dapat berubah. Pembahasan RV32I dasar menggunakan IALIGN = 32 bit.

Contoh keadaan sebelum ADD:

| Register | Nilai desimal |
| --- | --- |
| x0 | 0 |
| x6 | 18 |
| x7 | 25 |
| x5 | 99 |

Instruksi ADD x5,x6,x7 membaca nilai lama x6 dan x7. Hasilnya:

```math
18+25=43.
```

Pada akhir langkah, x5 menjadi 43. Bila tujuan instruksi x0, hasil tidak disimpan. Namun ini bukan izin untuk melewatkan semua efek instruksi yang bertujuan x0: load ke x0 masih dapat memunculkan pengecualian atau efek I/O.

## TCA07.03 — Format R, I, S, B, U dan J

*Encoding* adalah pemetaan bentuk instruksi ke pola bit; *decoding* adalah pembacaan balik informasi dari pola itu. Kata *code* melalui bahasa Latin *codex* berhubungan dengan kumpulan catatan atau aturan.

Format menjelaskan posisi bidang. Opcode menentukan kelompok operasi, funct3 dan kadang funct7 membedakan operasi dalam kelompok. Untuk register, rd adalah tujuan, rs1 dan rs2 adalah sumber.

Notasi w[31:25] berarti tujuh bit pada posisi 31 hingga 25 dari kata instruksi w. Bit 0 memiliki bobot terkecil. Menulis suatu kata heksadesimal bukan menetapkan urutan byte memori.

| Format | 31:25 | 24:20 | 19:15 | 14:12 | 11:7 | 6:0 |
| --- | --- | --- | --- | --- | --- | --- |
| R | funct7 | rs2 | rs1 | funct3 | rd | opcode |
| I | imm[11:5] | imm[4:0] | rs1 | funct3 | rd | opcode |
| S | imm[11:5] | rs2 | rs1 | funct3 | imm[4:0] | opcode |
| B | imm[12,10:5] | rs2 | rs1 | funct3 | imm[4:1,11] | opcode |
| U | imm[31:25] | imm[24:20] | imm[19:15] | imm[14:12] | rd | opcode |
| J | imm[20,10:5] | imm[4:1,11] | imm[19:15] | imm[14:12] | rd | opcode |

Pada B dan J, susunan dalam satu sel berlangsung dari bit tinggi kata ke bit rendah. Misalnya B menyimpan imm[12] di bit 31, bukan di bit 12 kata instruksi.

Format U meletakkan bidang 20 bit pada posisi 31:12. Bagian 12 bit rendah immediate hasil adalah nol. Format J memiliki bit immediate 0 yang implisit nol, begitu pula format B.

Ingat: nama format bukan jenis operasi lengkap. Format I dipakai oleh ADDI, load, JALR dan beberapa instruksi lain; instruksi shift immediate mempunyai ketentuan tambahan untuk bit atas.

### Contoh encode R, langkah demi langkah

Encode ADD x5,x6,x7. Gunakan opcode 0x33, funct3 = 0, funct7 = 0.

1. Tujuan x5 menjadi angka 5 yang ditempatkan mulai bit 7.
2. Sumber x6 ditempatkan mulai bit 15.
3. Sumber x7 ditempatkan mulai bit 20.
4. Tambahkan kontribusi ketiga bidang dan opcode; bidang tidak tumpang tindih.

```math
w=7\cdot2^{20}+6\cdot2^{15}+5\cdot2^7+51.
```

Hasil kata instruksi adalah 0x007302b3.

Bila memori instruksi little-endian, empat byte dari alamat kecil menuju besar ialah b3, 02, 73, 00. Isi bit logis kata instruksi tetap sama.

### Mengapa bidang register tetap pada posisi serupa?

Positioning tetap memudahkan rangkaian membaca pemilih register tanpa terlebih dahulu memindahkan bidang. Harganya adalah immediate B/J tersebar.

Ini merupakan alasan rancangan yang dijelaskan spesifikasi, bukan teorema bahwa encoding tersebut selalu menghasilkan rangkaian tercepat.

## TCA07.04 — Encode/decode immediate dan instruksi ilegal

*Immediate* secara harfiah menunjuk nilai yang langsung tersedia; di sini nilainya disandikan dalam instruksi. Tidak semua konstanta dapat disimpan dalam satu immediate.

Untuk pola b bit dengan nilai tak bertanda u, perluasan tanda ke bilangan matematis didefinisikan:

```math
\operatorname{sx}_b(u)=
\begin{cases}
u,&0\le u<2^{b-1},\\
u-2^b,&2^{b-1}\le u<2^b.
\end{cases}
```

Untuk I dan S, lebar immediate bertanda 12. Rentang diperoleh dari definisi:

```math
-2^{11}\le i\le 2^{11}-1.
```

Untuk B, immediate hasil 13 bit dengan bit 0 nol. Rentang byte dari -4096 hingga 4094, dengan langkah dua.

Untuk J, immediate hasil 21 bit, bit 0 nol. Rentang byte dari -1048576 hingga 1048574, dengan langkah dua.

Keterwakilan encoding tidak menjamin alamat tujuan legal. Dalam RV32I dasar, target instruksi harus selaras empat byte.

### Contoh immediate negatif I

Encode ADDI x5,x6,-12.

1. Ambil residu modulo 4096:

```math
-12+4096=4084.
```

2. 4084 adalah 0xff4. Letakkan di bit 31:20.

3. Gunakan rs1 = 6, rd = 5, funct3 = 0, opcode 0x13.

```math
w=4084\cdot2^{20}+6\cdot2^{15}+5\cdot2^7+19.
```

Hasil 0xff430293. Decoder membaca kembali 4084; perluasan tanda memberi -12, bukan +4084.

### Contoh pemisahan S dan B

SW x9,-20(x8) menggunakan format S. Nilai immediate terenkode 4076 = 0xfec. Tujuh bit atas bernilai 127, lima bit bawah 12.

```math
w=127\cdot2^{25}+9\cdot2^{20}+8\cdot2^{15}
+2\cdot2^{12}+12\cdot2^7+35.
```

Kata hasil 0xfe942623. Pada decoding, gabungkan dua bagian immediate lalu perluas tanda.

BEQ x6,x7,-16 mempunyai kata 0xfe7308e3. Decoder B membangun immediate secara berbeda:

```math
u= w[31]2^{12}+w[7]2^{11}
+w[30:25]2^5+w[11:8]2.
```

```math
i=\operatorname{sx}_{13}(u).
```

Untuk kata di atas, $u=8176$. Hasil $8176-8192=-16$.

### Contoh J dan U

JAL x1,28 dikodekan sebagai 0x01c000ef. Untuk J, rumus menyusun immediate:

```math
u=w[31]2^{20}+w[19:12]2^{12}
+w[20]2^{11}+w[30:21]2.
```

Hasilnya $i=\operatorname{sx}_{21}(u)=28$.

Pada LUI, misalnya bidang atas 0x12345, hasil register RV32I ialah 0x12345000. Bit rendah bukan immediate bebas.

### Legal tidak sama dengan dikenali formatnya

Opcode dan funct3 bisa membuat pola terlihat seperti ADD, tetapi funct7 yang berbeda menentukan instruksi lain atau pola yang tidak legal untuk subset kita.

Contoh: opcode 0x33, funct3 = 0, funct7 = 0 berarti ADD; funct7 = 0x20 berarti SUB; funct7 = 1 berarti MUL jika ekstensi M tersedia.

Decoder harus memeriksa semua bidang yang relevan. Untuk encoding reserved, spesifikasi versi ini membiarkan perilaku bergantung platform dalam batas yang ditentukan. Model pembelajaran dapat menolak pola tak didukung, tetapi jangan menyatakan setiap pola reserved pada seluruh implementasi pasti menghasilkan trap yang sama.

## TCA07.05 — Arithmetic, logical dan compare instructions

Operasi aritmetika dan logika register RV32I bekerja pada 32 bit. ADD dan SUB memberikan residu modulo $2^{32}$. Tidak ada trap overflow aritmetika untuk ADD/SUB.

Contoh: x6 berisi 0xffffffff dan x7 berisi 1. ADD menghasilkan 0.

```math
(2^{32}-1+1)\bmod 2^{32}=0.
```

AND, OR dan XOR membuat operasi per bit. Misalnya 0x3c dan 0x0f menghasilkan AND 0x0c, OR 0x3f, XOR 0x33.

Shift register SLL, SRL, SRA menggunakan lima bit rendah register jumlah pergeseran. Shift immediate RV32I menggunakan shamt lima bit. SRL mengisi bit atas dengan nol; SRA memperbanyak bit tanda. SLL membuang bit yang keluar dari lebar.

Jika 0xfffffff8 digeser kanan dua, SRL menghasilkan 0x3ffffffe; SRA menghasilkan 0xfffffffe.

Compare (*comparare*, dibandingkan) SLT menghasilkan 1 atau 0 berdasarkan interpretasi bertanda. SLTU memakai interpretasi tak bertanda.

Misalnya x6 = 0xffffffff, x7 = 1:

```math
-1<1,\qquad 2^{32}-1>1.
```

SLT menghasilkan 1, SLTU menghasilkan 0. SLTIU tetap memperluas tanda immediate sebelum membandingkan sebagai unsigned.

ADDI, ANDI, ORI, XORI, SLTI, SLTIU menggunakan immediate sign-extended. XORI dengan -1 melakukan komplemen seluruh pola. LUI meletakkan immediate U; AUIPC menambahkan immediate U ke PC instruksi sekarang. Keduanya berguna ketika konstanta atau alamat melebihi rentang 12 bit.

Jangan memindahkan aturan ini langsung ke bahasa C. Bahasa mempunyai aturan promosi dan representabilitas yang berbeda.


## Latihan bertingkat

**L1.** Apakah perbedaan ISA dan mikroarsitektur?

**L2.** Dua CPU menyelesaikan ADD dalam 1 dan 4 siklus. Apakah ini membuktikan ISA berbeda?

**L3.** Apakah konvensi register argumen merupakan opcode?

**L4.** Mengapa satu pengukuran latensi tidak membuktikan aturan ISA?

**L5.** Bisakah program tersimpan menggunakan jalur baca instruksi dan data terpisah?

**L6.** Apakah RISC memastikan CPI tepat 1?

**L7.** Berapa bit pemilih untuk 32 register?

**L8.** Berapa banyak bit penyimpanan register integer yang dapat ditulis RV32I secara abstrak?

**L9.** PC 240, ADD selesai tanpa trap. Berapa PC?

**L10.** Apakah 0xffffffff mesti berarti bilangan negatif?

**L11.** ADD x0,x3,x4 dengan 8 dan 9. Berapa x0?

**L12.** Apakah LW x0 dapat dihilangkan secara umum?

**L13.** Sebutkan posisi opcode, rd dan rs1 pada R.

**L14.** Mengapa store tidak punya rd pada format S?

**L15.** Apa yang disimpan pada bidang 11:7 untuk format S?

**L16.** Apakah nilai immediate bit 0 dari B berasal dari bit 7 instruksi?

**L17.** Apa yang terjadi pada 12 bit rendah immediate U?

**L18.** Mengapa decode ADDI berbeda dari SLLI?

**L19.** Encode ADD x3,x4,x5.

**L20.** Decode rd dari 0x007302b3.

**L21.** Decode dua sumber dari 0x007302b3.

**L22.** Tulis byte little-endian kata 0x005201b3.

**L23.** Encode ADDI x1,x0,17.

**L24.** Interpretasi signed immediate I 0x800.

**L25.** Interpretasi signed immediate I 0x7ff.

**L26.** Apakah +2048 bisa direct ADDI?

**L27.** Apakah displacement B -4096 terwakili?

**L28.** Apakah displacement B 4095 terwakili?

**L29.** Apakah displacement J +1048576 terwakili?

**L30.** Decode immediate S pada 0xfe942623.

**L31.** Decode immediate B pada 0xfe7308e3.

**L32.** Decode immediate J pada 0x01c000ef.

**L33.** Hitung LUI x8,0xabcde.

**L34.** Apa arti funct7=1, funct3=0, opcode=0x33?

**L35.** ADD 0xfffffffe dan 3.

**L36.** SUB 0 dan 1.

**L37.** XOR 0x55 dan 0x0f.

**L38.** AND 0x55 dan 0x0f.

**L39.** SRA 0xfffffff8 dengan jumlah 1.

**L40.** SLTU 0xffffffff,0x00000002.

## Evaluasi mandiri

Kerjakan tanpa membaca kunci. Setiap jawaban bernilai 4: dua poin untuk metode dan dua untuk hasil. Target minimal 32/40. Ulangi topik encoding jika ada kesalahan posisi bit.

**E1.** Jelaskan batas tiga lapis ISA, mikroarsitektur, ABI untuk fungsi.

**E2.** Jika x0 tiba-tiba menjadi 9 setelah ADD x0,x1,x2, apa statusnya?

**E3.** Encode SUB x5,x6,x7 dan bandingkan ADD.

**E4.** Encode ADDI x5,x6,-1.

**E5.** Decode 0xff430293.

**E6.** B offset +2 dari PC 100. Legal encoding? Legal target bila diambil RV32I dasar?

**E7.** Berapa hasil AUIPC x4,1 ketika PC 0x100?

**E8.** SLTIU x5,x0,-1, hitung hasil.

**E9.** Register shift count=35, SLL 1. Berapa hasil?

**E10.** Apakah menerima format R saja cukup untuk validasi instruksi?

## Kunci dan pembahasan

**L1.** ISA menetapkan perilaku terlihat program; mikroarsitektur merealisasikannya.

**L2.** Tidak; latensi bukan bagian dari kontrak ADD RV32I.

**L3.** Bukan. Itu ABI yang menggunakan register yang disediakan ISA.

**L4.** Pengukuran mengamati satu implementasi; spesifikasi mendefinisikan kontrak.

**L5.** Ya. Lokasi logis program dan organisasi port fisik berbeda.

**L6.** Tidak; CPI merupakan properti implementasi dan beban.

**L7.** 5, sebab 2 pangkat 5 adalah 32.

**L8.** 31 × 32 = 992; x0 adalah konstanta.

**L9.** 244, karena instruksi dasar empat byte.

**L10.** Tidak; interpretasi unsigned adalah 4294967295.

**L11.** Tetap nol. Hasil 17 dibuang.

**L12.** Tidak. Access fault dan efek perangkat masih mungkin.

**L13.** 6:0, 11:7 dan 19:15.

**L14.** Store menulis memori, bukan register tujuan.

**L15.** Lima bit rendah immediate, bukan rd.

**L16.** Tidak. imm[0] nol; bit 7 adalah imm[11].

**L17.** Semua nol.

**L18.** SLLI memerlukan validasi encoding shift dan shamt, bukan signed immediate aritmetika biasa.

**L19.** 0x005201b3: rs2=5, rs1=4, rd=3, funct3/7=0, opcode 0x33.

**L20.** 5, ekstraksi bit 11:7.

**L21.** rs1=6 dan rs2=7.

**L22.** b3, 01, 52, 00.

**L23.** 0x01100093: imm=17, rs1=0, rd=1.

**L24.** -2048, sebab 2048-4096.

**L25.** 2047, bit tanda nol.

**L26.** Tidak; maksimum 2047.

**L27.** Ya, immediate bertanda 13 bit dengan bit nol tetap.

**L28.** Tidak, jumlah itu ganjil.

**L29.** Tidak; maksimum genap 1048574.

**L30.** Bit atas 127, bawah 12; 4076−4096 = −20.

**L31.** 8176−8192=−16.

**L32.** 28; bit 0, bit 11, bit tanda dan bagian atas nol.

**L33.** x8=0xabcde000, bit 31 tetap satu.

**L34.** MUL dengan M; tanpa M bukan instruksi ADD.

**L35.** 1, modulo 2^32.

**L36.** 0xffffffff, residu -1.

**L37.** 0x5a.

**L38.** 0x05.

**L39.** 0xfffffffc, interpretasi -4.

**L40.** 0 karena tak bertanda lhs lebih besar.

**E1.** ISA menyediakan instruksi transfer dan register; mikroarsitektur mengeksekusi; ABI menetapkan register argumen dan alamat kembali.

**E2.** Pelanggaran kontrak ISA; tidak terkait ABI.

**E3.** 0x407302b3, berbeda funct7 0x20 yang memberi bit 30 satu.

**E4.** 0xfff30293, immediate 0xfff.

**E5.** ADDI x5,x6,-12; 0xff4=4084, dikurangi 4096.

**E6.** Encoding legal; target 102 tidak selaras 4, pengecualian jika diambil.

**E7.** 0x1100, yaitu 0x100+0x1000.

**E8.** 1. Immediate -1 menjadi 0xffffffff sebelum dibandingkan tak bertanda.

**E9.** 8; lima bit rendah 35 sama dengan 3.

**E10.** Tidak. Harus memeriksa opcode, funct3, funct7 dan ekstensi yang didukung; setiap operasi mempunyai syarat.

## Kredit dan batas sumber

- K19, [RISC-V Unprivileged ISA, edisi 20240411, RV32I v2.1](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), §§1.1–1.4, §1.5 untuk alignment; bidang/semantik adalah kontrak sumber, contoh dan soal dikembangkan secara mandiri.
- K29, [MIT 6.004 Spring 2017, 9.1 Designing an Instruction Set](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c9/c9s1/) dan [13.1 Building the Beta](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c13/c13s1/), model instruksi, file register dan pemisahan datapath/control. Beta bukan encoding RV32I.
- K30, [Nand2Tetris Project 4](https://www.nand2tetris.org/project04) dan [Project 5](https://www.nand2tetris.org/project05), perbedaan representasi dan implementasi Hack.

Audit numerik bab ini dilakukan pada model JavaScript BigInt/operasi bit 32-bit: semua immediate I/S bertanda 12 bit, semua offset B genap, semua offset J genap melalui encode/decode balik, total 1.060.864 pemeriksaan. Bukan pengujian prosesor atau assembler RISC-V.
