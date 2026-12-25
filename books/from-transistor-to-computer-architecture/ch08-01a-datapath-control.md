# Bab 8.1 A — Dari kontrak instruksi menuju datapath

Sebuah instruksi bukan rangkaian fisik. Ia merupakan permintaan yang harus diterjemahkan menjadi pemilihan register, operasi ALU, akses memori, dan perubahan keadaan.

Dalam bab ini kita merancang model RV32I sebagian, dengan ADD, SUB, ADDI, LW, SW, BEQ, BNE, JAL dan JALR. Model tidak mengimplementasikan seluruh RV32I. Kita memilih subset kecil agar setiap jalur dapat diperiksa.

## TCA08.01 — Siklus fetch-decode-execute dan state arsitektural

*Fetch* berarti mengambil; *decode* membaca kembali kode; *execute* melaksanakan. Ketiganya membantu menjelaskan tahapan logis sebuah instruksi.

Keadaan arsitektural model kita terdiri dari PC, register integer R dan memori data M. PC adalah alamat byte. Program instruksi disediakan melalui memori instruksi terpisah yang tetap dalam latihan ini.

Secara matematis, satu instruksi menentukan fungsi transisi sebagian:

```math
S=(PC,R,M),\qquad S'=F(S,w).
```

w adalah kata instruksi pada alamat PC. Fungsi sebagian berarti tidak semua pasangan keadaan dan instruksi mempunyai hasil normal; misalnya alamat data yang tidak valid memerlukan penanganan kegagalan.

Urutan logis langkahnya:

1. **Fetch:** baca kata instruksi dari alamat PC yang lama.
2. **Decode:** ambil opcode dan bidang lain; tentukan jenis operasi dan immediate.
3. **Read:** baca register sumber dari keadaan lama.
4. **Execute:** hitung hasil ALU, alamat efektif atau target PC.
5. **Memory:** baca data atau siapkan penulisan data jika instruksi memerlukannya.
6. **Writeback dan commit:** tulis hasil yang sah, perbarui PC, dan jaga x0 nol.

Urutan ini tidak menyatakan bahwa enam tahapan harus berarti enam siklus. Model single-cycle melaksanakan jalur logis antara dua tepi clock. Model multi-cycle menggunakan beberapa tepi clock. Pipeline dapat membuat beberapa instruksi berada di tahapan berbeda secara bersamaan.

Contoh ADD x5,x5,x6, dengan x5 awal 10, x6 awal 7 dan PC awal 100:

```math
R'[5]=(10+7)\bmod 2^{32}=17,\qquad PC'=104.
```

Register x5 dipakai sebagai sumber dan tujuan. Pembacaan menggunakan nilai lama 10. Tidak boleh muncul ketergantungan melingkar dengan nilai hasil yang belum disimpan.

*State* adalah keadaan yang cukup untuk menentukan perkembangan model berikutnya bila input diketahui. Ini bukan klaim bahwa cache, antrian internal dan register mikroarsitektur tidak ada. Yang dibedakan ialah keadaan terlihat ISA versus keadaan internal implementasi.

Epistemologi: kita dapat membuktikan kesesuaian model dengan instruksi subset berdasarkan fungsi transisi dan aturan tiap instruksi. Namun gambar blok yang tampak masuk akal bukan bukti rangkaian fisik memenuhi setup, hold, atau perilaku setiap instruksi.

## TCA08.02 — Datapath register file, immediate dan ALU

*Datapath* menggabungkan data dan path, yaitu jalur yang membawa serta mengolah data. *Register file* adalah kumpulan register dengan port pembacaan dan penulisan. *Port* melalui bahasa Latin *porta* berarti gerbang.

Model kita memiliki dua port baca register dan satu port tulis. Dua instruksi berbeda belum dapat menulis dua register sekaligus hanya karena ada dua port baca.

Masing-masing port baca mempunyai pemilih lima bit. Port tulis memiliki pemilih lima bit, data 32 bit, dan sinyal enable.

Contoh register awal:

| Register | Nilai |
| --- | --- |
| x0 | 0 |
| x3 | 70 |
| x4 | 21 |
| x7 | 9 |

ADD x7,x3,x4 menghasilkan 91. rs1 = 3, rs2 = 4 dan rd = 7.

Untuk ADDI x7,x3,-12, operand pertama tetap 70. Operand kedua harus datang dari immediate, bukan port register kedua. Multiplexer memilih sumber.

```math
A=R[rs1],\qquad
B=\begin{cases}
R[rs2],&\mathrm{ImmSel}=0,\\
i,&\mathrm{ImmSel}=1.
\end{cases}
```

ALU (*Arithmetic Logic Unit*) menerima A, B dan kode operasi. Untuk ADD:

```math
Y=(A+B)\bmod 2^{32}.
```

Untuk SUB, ganti penjumlahan menjadi pengurangan. Hasil 70−12=58 untuk ADDI di atas.

### Immediate generator

Decoder memerlukan rangkaian pembentukan immediate dari posisi bit yang sudah dibahas. Format I membaca bit 31:20; S menggabungkan 31:25 dan 11:7. B mengambil empat bagian, menambahkan bit 0 nol; J menyusun bagian berbeda.

Perluasan tanda dapat dibangun dengan menyambungkan bit tanda ke bit-bit baru. MUX memilih jenis immediate sesuai instruksi. Ini tidak berarti semua proses decoding bebas delay; fanout, wiring dan pemilihan tetap mempunyai waktu fisik.

```text
PC -> memori instruksi -> bidang register -> register file -> A
                     \-> immediate generator -> MUX ---------> B
                     \-> decoder ----------------------------> ALU op
A,B,ALU op -> ALU -> pilihan writeback -> register file
```

Diagram ini bukan netlist dan tidak menggambarkan semua sinyal. Ia menunjukkan hubungan dependensi data.

### Invariant x0

Kata *invariant* melalui Latin *invarians* berarti tidak berubah. Dalam model, x0 harus selalu nol. Rangkaian dapat mengembalikan nol bila indeks baca 0 dan menolak penulisan bila tujuan 0.

```math
WE_{\mathrm{efektif}}=WE\land(rd\ne0)\land\mathrm{Commit}.
```

Syarat Commit di sini berarti operasi telah divalidasi dalam model. Kita tidak menghalangi akses memori hanya karena rd=0; syarat khusus register tidak menggantikan sinyal akses data.

## TCA08.03 — Control unit dan truth table sinyal

*Control unit* ialah bagian yang memilih tindakan datapath. Istilah *control* berhubungan secara historis dengan pemeriksaan atau pengaturan, bukan kemampuan menghitung semua nilai data.

Control unit menerima bidang opcode, funct3 dan funct7 yang relevan, beserta status yang dibutuhkan, misalnya hasil pembandingan. Ia menghasilkan sinyal kendali.

Tabel berikut berlaku hanya untuk subset edukasional. A dan B adalah operand ALU. WB menunjukkan sumber nilai tulis register. PCSel normal memilih PC+4. Pada BEQ/BNE kita gunakan pembanding terpisah, sehingga ALU tidak diperlukan untuk memilih cabang.

| Instruksi | RegWrite | ImmSel | ALU | MemRead | MemWrite | WB | PCSel |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ADD | 1 | 0 | ADD | 0 | 0 | ALU | next |
| SUB | 1 | 0 | SUB | 0 | 0 | ALU | next |
| ADDI | 1 | 1 | ADD | 0 | 0 | ALU | next |
| LW | 1 | 1 | ADD | 1 | 0 | MEM | next |
| SW | 0 | 1 | ADD | 0 | 1 | - | next |
| BEQ | 0 | - | - | 0 | 0 | - | cond |
| BNE | 0 | - | - | 0 | 0 | - | cond |
| JAL | 1 | - | - | 0 | 0 | PC+4 | direct |
| JALR | 1 | 1 | ADD | 0 | 0 | PC+4 | indirect |
| unsupported | 0 | - | - | 0 | 0 | - | fault |

Tanda minus hanya berarti jalur hasil tidak digunakan dan boleh memilih nilai aman. Sinyal yang menyebabkan perubahan keadaan tidak boleh ditinggalkan tidak terdefinisi.

Definisikan indikator L untuk LW, S untuk SW, A untuk ADD/ADDI/SUB, J untuk JAL/JALR. Indikator dihasilkan setelah bidang encoding diperiksa.

```math
\mathrm{RegWrite}=A\lor L\lor J.
```

```math
\mathrm{MemRead}=L,\qquad\mathrm{MemWrite}=S.
```

Dalam subset, indikator jenis instruksi tidak dapat lebih dari satu sekaligus. Bila dekoder gagal mengenali pola, ketiganya nol dan fault harus aktif.

Untuk ADD, opcode 0x33, funct3 0, funct7 0. SUB menggunakan opcode dan funct3 sama, funct7 0x20. Jadi kontrol ALU yang hanya memeriksa opcode tidak cukup.

Kita dapat merancang logika dengan gerbang kombinasi, atau tabel yang diindeks encoding ringkas, selama tabel menjalankan aturan yang sama. Menyalin tabel Beta langsung ke RV32I salah: nomor register konstanta Beta ialah 31; RV32I ialah x0. Bidang instruksi Beta juga berbeda.

## TCA08.04 — Load/store dan multiplexing writeback

*Writeback* berarti pengembalian hasil ke tempat penyimpanan register. Hasil tidak selalu datang dari ALU.

Untuk LW, ALU menghitung alamat efektif. Port data memori membaca word. Multiplexer writeback memilih nilai memori. Untuk SW, ALU menghitung alamat, tetapi register rs2 memasok data yang ditulis ke memori, bukan immediate.

```math
a=(R[rs1]+i)\bmod 2^{32}.
```

Contoh: x8 = 200, x9 = 0x01020304. SW x9,8(x8) membuat alamat 208. Pada memori data little-endian, byte 208–211 menjadi 04,03,02,01.

LW x5,8(x8) berikutnya membaca kembali 0x01020304. Jalur writeback harus memilih nilai memori, bukan alamat 208.

| Operasi | ALU menghasilkan | Jalur nilai register tujuan |
| --- | --- | --- |
| ADDI | hasil aritmetika | ALU |
| LW | alamat | data memori |
| SW | alamat | tidak menulis rd |
| JAL | tidak dipakai untuk model ini | PC+4 |

Untuk subset LW/SW, kita gunakan memori byte dengan alignment alami. Periksa alamat sebelum perubahan apa pun. Jika sebuah store membutuhkan empat byte, pastikan empat byte tersedia. Jangan menulis dua byte pertama lalu mengetahui dua byte akhir tidak valid.

Definisi model lokal: akses misaligned atau keluar batas ditolak tanpa perubahan register, memori maupun PC. Ini aturan pengujian model, bukan spesifikasi trap handler lengkap RISC-V, terutama untuk I/O yang memiliki efek samping.

### Mengapa model single-cycle perlu cukup banyak jalur port?

Dalam satu siklus load, instruksi harus dibaca dan data memori dimuat. Jika memori fisik yang sama hanya memiliki satu akses per siklus, keduanya tidak dapat dipenuhi sekaligus tanpa teknik tambahan.

Desain edukasional menggunakan memori instruksi dan data terpisah; alternatif adalah memori multi-port. Kita tidak mengklaim seluruh komputer harus menggunakan Harvard architecture. Kata Harvard merujuk pada tradisi rancangan dengan ruang/jalur instruksi dan data yang dibedakan; memori terpisah pada model latihan merupakan penyederhanaan.

Sebuah memori instruksi immutable pada model tidak cukup untuk mendukung semua program yang mungkin memodifikasi kode. Kontrak instruksi dasar jauh lebih luas daripada model.


## Latihan bertingkat

**L1.** Apa tiga komponen state dalam model ini?

**L2.** Mengapa memori instruksi tidak termasuk state yang berubah?

**L3.** Apa beda fetch dan decode?

**L4.** Apakah enam langkah logis selalu enam siklus?

**L5.** ADD x3,x3,x4, x3=10,x4=2. Nilai sumber lama dan hasil?

**L6.** PC=16, ADD normal. PC baru?

**L7.** Apa arti fungsi transisi sebagian?

**L8.** Berapa port tulis model register file?

**L9.** Berapa bit indeks masing-masing port?

**L10.** Untuk ADDI, apa pilihan operand B?

**L11.** Untuk SUB, apa pilihan operand B?

**L12.** ADDI x7,x3,-13, x3=70. Hasil?

**L13.** Bit tanda I=1, berapa isi bit tambahan sign-extend?

**L14.** Bit tanda I=0, isi tambahan?

**L15.** Apakah immediate generator dan MUX selalu tanpa delay?

**L16.** Apa invariant x0?

**L17.** WE=1, rd=0, Commit=1. WE efektif?

**L18.** WE=1, rd=3, Commit=0. WE efektif?

**L19.** WE=1, rd=3, Commit=1. WE efektif?

**L20.** Apakah rd=0 boleh mematikan MemRead?

**L21.** Apa yang mengganti kode operasi ADD menjadi SUB?

**L22.** Bolehkah MemWrite SW menjadi don't care?

**L23.** Bolehkah WB SW tidak digunakan?

**L24.** Sebutkan ALU, RegWrite, MemWrite pada LW normal.

**L25.** Sinyal yang aktif pada SW untuk data memori?

**L26.** BEQ memakai pembanding terpisah. Apakah ALU wajib menghitung selisih?

**L27.** JAL menyimpan nilai dari jalur mana?

**L28.** Mengapa opcode saja tidak dapat membedakan ADD/SUB?

**L29.** Jika decoder tidak mendukung instruksi, sebutkan sinyal efek samping.

**L30.** Apa beda register konstanta Beta dan RV32I?

**L31.** x8=80, LW offset12. ALU menghasilkan?

**L32.** Jika memori di 92 berisi word 77, WB LW?

**L33.** x8=80, x9=0x11223344, SW offset4. Alamat?

**L34.** Byte pertama store tersebut little-endian?

**L35.** WB store tersebut seharusnya?

**L36.** Misalkan memori panjang 10 byte, word store di alamat 8. Valid?

**L37.** Word store gagal setelah dua byte ditulis. Pelanggaran mana?

**L38.** Apakah satu port memori dapat memenuhi fetch dan load simultan tanpa teknik tambahan?

**L39.** Mengapa memori immutable tidak menguji program self-modifying?

**L40.** Apa bukti yang diperlukan selain diagram untuk menunjukkan CPU fisik bekerja?

## Evaluasi mandiri

Skor 4 per soal, target 32/40. Dua poin metode, dua hasil; khusus trace, tulis nilai register sebelum dan sesudah commit.

**E1.** Trace ADD x3,x3,x4, x3=0xffffffff, x4=1, PC=12. Tentukan A,B,Y,rd,WE,PC'.

**E2.** Trace ADDI x0,x6,-1, x6=10. Sinyal dan hasil?

**E3.** LW x7,4(x8) dengan x8=100, M[104..107]=01,02,03,04. Hitung jalur.

**E4.** SW x7,-4(x8), x8=100,x7=0xaabbccdd. Hitung alamat, bytes dan WE.

**E5.** SW x7,-4(x0) dengan M panjang64. Mengapa tidak dapat menulis?

**E6.** Jika sinyal WB LW salah memilih ALU, tes seperti apa menemukan bug?

**E7.** Jika SW membuat x5 berubah, apa diagnosis pemula?

**E8.** Decoder menerima funct7=1 sebagai ADD. Mengapa salah?

**E9.** Tuliskan persamaan WE efektif dengan syarat keselamatan.

**E10.** Bandingkan kesesuaian model dengan kepatuhan RV32I penuh.

## Kunci dan pembahasan

**L1.** PC, register integer R, memori data M; program instruksi tetap.

**L2.** Karena latihan menetapkan program immutable, bukan karena ISA melarang modifikasi kode.

**L3.** Fetch mengambil kata dari alamat PC; decode menafsirkan bidang kata.

**L4.** Tidak. Organisasi clock ialah keputusan mikroarsitektur.

**L5.** 10+2=12; nilai sumber x3 adalah 10.

**L6.** 20.

**L7.** Tidak setiap keadaan/input memiliki hasil normal, misalnya alamat akses tidak valid.

**L8.** Satu; dua port lainnya baca.

**L9.** Lima.

**L10.** Immediate sign-extended, ImmSel=1.

**L11.** Register rs2, ImmSel=0.

**L12.** 57.

**L13.** Semua satu.

**L14.** Semua nol.

**L15.** Tidak; ada delay fisik pemilih, jalur dan fanout.

**L16.** Selalu nol bagi pembacaan dan setelah setiap commit.

**L17.** 0.

**L18.** 0.

**L19.** 1.

**L20.** Tidak; load ke x0 masih perlu melakukan akses/efek.

**L21.** Decoder funct7 membedakan kedua bentuk ketika opcode/funct3 sama.

**L22.** Tidak, harus 1 untuk SW yang valid; 0 untuk instruksi lain.

**L23.** Ya, RegWrite=0; pilih nilai aman.

**L24.** ADD, 1, 0; juga MemRead=1.

**L25.** MemWrite=1, RegWrite=0; ALU hitung alamat.

**L26.** Tidak untuk model ini.

**L27.** PC+4.

**L28.** Keduanya opcode 0x33, funct3 sama, funct7 berbeda.

**L29.** RegWrite=0, MemRead=0, MemWrite=0, fault aktif.

**L30.** Beta memakai r31, RV32I x0.

**L31.** 92, alamat, bukan data yang dibaca.

**L32.** 77.

**L33.** 84.

**L34.** 0x44.

**L35.** Tidak ada penulisan register.

**L36.** Tidak; 8–11, di luar memori.

**L37.** Kontrak model no-partial-commit.

**L38.** Tidak; kedua permintaan perlu dijadwalkan atau port tambahan.

**L39.** Model menolak perubahan instruksi, sehingga perilaku tersebut tidak tercakup.

**L40.** Implementasi dan verifikasi logika/temporal dengan aturan ISA, pengujian kondisi serta timing.

**E1.** A=0xffffffff, B=1, Y=0 modulo 2^32, rd=3, WE efektif1, PC'=16.

**E2.** ImmSel1, ALU ADD, Y9, RegWrite1 namun WE efektif0, x0 tetap0.

**E3.** ALU104, MemRead1, WB MEM 0x04030201, x7 menjadi nilai tersebut.

**E4.** Alamat96; dd,cc,bb,aa; MemWrite1, RegWrite0.

**E5.** Alamat wrap 0xfffffffc, di luar memori model; check sebelum commit.

**E6.** Alamat dan data harus berbeda; misal alamat20 berisi100, hasil benar100 bukan20.

**E7.** Periksa RegWrite dan jalur rd; store tidak menulis register tujuan.

**E8.** Encoding tersebut adalah MUL dengan ekstensi M, bukan ADD; decoder subset harus menolak.

**E9.** WE efektif = RegWrite AND rd≠0 AND Commit. Periksa juga MemWrite dan MemRead terpisah.

**E10.** Model hanya membuktikan subset dan asumsi memori/penolakan lokal. RV32I penuh memerlukan instruksi lain, EEI, trap, dan perilaku yang belum dimodelkan.

## Kredit dan batas sumber

- K29, MIT 6.004 Spring 2017 [13.1 Building the Beta](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c13/c13s1/), slides 4–16, 29–30, bagian actual register ports, timing, incremental ALU datapath, load/store mux, control logic. Tabel dan diagram di sini model asli RV32I subset; Beta memiliki nomor register dan encoding berbeda.
- K19, [RV32I v2.1 §§1.1–1.6 edisi 20240411](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html). Kontrak register, immediate dan operasi memori.
- K30, [Nand2Tetris Project 5](https://www.nand2tetris.org/project05) (Memory, CPU, Computer unit and integration testing), pembanding pembangunan Hack, bukan implementasi RV32I.

Audit model: 4.356 pemeriksaan logika write-enable, invariant x0, dan alamat efektif dengan pembanding BigInt. Pengujian model yang lebih lengkap ada di Bab 8.1 B.
