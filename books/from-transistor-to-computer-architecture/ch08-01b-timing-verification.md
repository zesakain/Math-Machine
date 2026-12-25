# Bab 8.1 B — Waktu eksekusi dan verifikasi mesin kecil

Kita telah menghubungkan opcode dengan sinyal kendali. Sekarang kita menguji apakah jalur itu menjaga perubahan PC, register dan memori secara konsisten.

## TCA08.05 — Branch, next-PC dan invalid instruction

Untuk instruksi normal RV32I subset, PC bertambah empat. Untuk branch BEQ/BNE, pembanding memeriksa operand lama dan memilih target.

```math
T_B=(PC+i_B)\bmod 2^{32}.
```

```math
\mathrm{Take}=(\mathrm{BEQ}\land A=B)
\lor(\mathrm{BNE}\land A\ne B).
```

Tanda kurung membuat hubungan logis eksplisit: setiap jenis instruksi disertai kondisi yang benar. Pada model edukasional, satu adder membuat PC+4, adder lain membuat target relatif. Kita dapat memakai satu adder dalam beberapa siklus sebagai rancangan alternatif.

JAL memilih target relatif tanpa syarat. JALR mengambil operand register, menambahkan immediate, lalu menghapus bit rendah. Jalur PC memilih salah satu sumber berikut: sequential, branch target, jump target, atau hasil JALR.

Untuk JAL dan JALR, jalur writeback memilih PC+4. Jalur PC dan jalur register menerima nilai berbeda.

Contoh JALR x6,4(x6), x6 lama 100, PC lama 200. Target 104 dari nilai lama, link 204. Jika kita menulis x6 sebelum menghitung target, kita akan memilih 208 dan hasil salah.

### Menolak instruksi

Instruksi yang tidak didukung model tidak boleh diam-diam diperlakukan sebagai ADDI atau NOP. Decoder memeriksa opcode, funct3 dan funct7 sesuai subset.

Dalam model ini, kegagalan dilaporkan sebelum commit. Bila cabang tidak diambil, target cabang yang hipotetis tidak diperiksa alignment; PC sequential yang sebenarnya dipilih adalah sah.

Dalam CPU yang lengkap, trap dapat mengubah register kontrol dan PC handler sesuai arsitektur privilege dan lingkungan. Model kita menolak dengan pengecualian JavaScript, tanpa implementasi handler. Hal ini sengaja bukan representasi keseluruhan perilaku RISC-V.

## TCA08.06 — Single-cycle critical path dan clock

*Single-cycle* berarti dalam model ideal ini, satu instruksi selesai antara dua tepi clock. *Critical path* adalah jalur dependensi dengan waktu terlama yang membatasi clock. Istilah *critical* berasal dari Yunani *kritikos*, berkaitan dengan keputusan; jalur itu menentukan batas waktu.

Misalkan delay dalam nanodetik:

| Komponen | Delay ilustratif (ns) |
| --- | ---: |
| clock-to-Q PC | 0.4 |
| baca instruksi | 2.0 |
| baca register | 1.0 |
| immediate generator | 0.6 |
| MUX operand | 0.2 |
| ALU alamat | 1.3 |
| baca data | 2.5 |
| MUX writeback | 0.3 |
| setup register | 0.4 |

Angka ini bukan hasil pengukuran chip. Kita mengasumsikan decode kendali tiba tepat waktu, tidak lebih lambat dari jalur operand, dan tidak ada overhead lain.

Setelah instruksi tersedia, baca register dan pembentukan immediate dapat terjadi paralel. Maka waktu keduanya tidak dijumlahkan; ambil maksimum:

```math
\max(1.0,0.6)=1.0.
```

Untuk LW pada model jalur ini:

```math
T_{\mathrm{LW}}
=0.4+2.0+1.0+0.2+1.3+2.5+0.3+0.4
=8.1\ \mathrm{ns}.
```

ADD melewati jalur data memori, sehingga pada asumsi sama waktu jalurnya 5.6 ns. Namun periode clock global harus menutup semua jalur yang digunakan, bukan rata-rata waktu ADD dan LW.

Jika jalur lain tidak melebihi 8.1 ns dan margin belum diperhitungkan, batas frekuensi model:

```math
f_{\max}=\frac{1}{8.1\cdot10^{-9}}\approx123.46\ \mathrm{MHz}.
```

Rangkaian nyata memerlukan pertimbangan clock skew, jitter, setup/hold, corner tegangan/suhu/proses dan wiring. Pembuktian fmax industri memerlukan analisis timing aktual.

CPI adalah rata-rata jumlah siklus per instruksi. Pada single-cycle ideal tanpa stall, CPI = 1. Untuk N instruksi:

```math
T=N\cdot\mathrm{CPI}\cdot T_{\mathrm{clock}}.
```

100 instruksi memerlukan 810 ns pada periode 8.1 ns. Ini tidak berarti setiap prosesor dengan ISA sama memiliki waktu tersebut.

## TCA08.07 — Multi-cycle controller dan resource reuse

*Multi-cycle* berarti sebuah instruksi berjalan melalui beberapa keadaan kendali. *Reuse* berarti penggunaan ulang rangkaian yang sama untuk kebutuhan berbeda pada siklus yang berbeda.

Model single-cycle memerlukan beberapa jalur bekerja dalam satu siklus. Sebuah model multi-cycle dapat menggunakan satu ALU untuk PC+4, menghitung operand, dan menghitung alamat efektif, secara bergantian.

Kita memperkenalkan register internal IR (instruction register), A/B (operand tersimpan), ALUOut (hasil sementara) dan MDR (data memori sementara). Register ini tidak terlihat program pada ISA.

Contoh jadwal yang kita definisikan sendiri untuk subset:

| State | Tindakan | Kelanjutan |
| --- | --- | --- |
| F | baca instruksi, simpan PC lama | D |
| D | decode, baca sumber, siapkan PC+4 | X atau fault |
| X | hitung hasil, alamat, atau kondisi/target | M atau W |
| M | baca data atau siapkan data store | W |
| W | commit hasil, store dan PC | F |

Model ini menyimpan PC lama supaya cabang tetap relatif terhadap alamat instruksi asli. Untuk desain lain, PC dapat diperbarui lebih awal dan alamat asal disimpan di register internal khusus. Hasil arsitektural pada batas commit harus sama.

Jika ingin menggunakan memori single-port dan satu ALU, state F dan M tidak bersamaan. Rangkaian ALUOut menahan hasil alamat saat data memori dibaca.

Contoh jadwal: ADD 4 siklus F,D,X,W; LW dan SW 5 siklus F,D,X,M,W; branch/jump 4 siklus F,D,X,W. Kita mengasumsikan pembanding dan jalur target yang diperlukan tersedia pada X; jika hanya satu adder dan operasi X memiliki dependensi tambahan, perlu state X tambahan. Tidak ada klaim seluruh CPU multi-cycle memiliki jumlah siklus tersebut.

Bila 60% instruksi ADD/ADDI/SUB, 25% load/store, 15% branch/jump:

```math
\mathrm{CPI}=0.60(4)+0.25(5)+0.15(4)=4.25.
```

Misalkan periode multi-cycle yang sudah dibuktikan oleh model timing lain ialah 2.5 ns. Rata-rata waktu:

```math
4.25\cdot2.5=10.625\ \mathrm{ns/instruksi}.
```

Single-cycle contoh 8.1 ns lebih cepat untuk asumsi tersebut. Multi-cycle masih mungkin menghemat hardware; keputusan desain bergantung pada area, energi, timing dan workload. Tidak ada kesimpulan universal dari dua angka ilustratif.

## TCA08.08 — Trace program, invariant x0 dan differential test

*Trace* adalah catatan urutan keadaan. *Differential test* membandingkan hasil implementasi dengan model pembanding yang dibangun secara independen. Kata *differential* berhubungan dengan perbedaan.

Kita gunakan model executable kecil dalam JavaScript. Pembaca tidak harus sudah menguasai bahasa itu: baca pseudocode mental dari langkah validasi, pembacaan sumber, perhitungan lalu commit. Kode lengkap tersedia agar hasil dapat direproduksi.

Model memiliki program kata 32-bit, memori data byte little-endian terbatas, register Uint32Array, PC alamat byte dan sembilan mnemonic. Ia hanya memodelkan efek arsitektural subset; tidak memiliki clock hardware, pipeline, privilege, interrupt, perangkat I/O, instruksi C atau memory model multihart. Angka JS pada penjumlahan 32 bit masih eksak; operator >>> 0 menghasilkan pola unsigned 32 bit.

### Program dan implementasi yang dapat dijalankan

Salin kode di bawah ke satu berkas JavaScript. Jalankan dengan lingkungan JavaScript modern yang mendukung typed array, DataView dan BigInt. Bila tidak ada exception, pengujian trace dasar lulus. Untuk melihat state akhir, tambahkan cetak variabel s dan steps di lingkungan yang mendukung console.


```javascript
function makeState(words, bytes = 64) {
  return { words: Uint32Array.from(words),
    mem: new Uint8Array(bytes), r: new Uint32Array(32), pc: 0 };
}
function sx(v, n) { return (v << (32-n)) >> (32-n); }
function fail(reason) { throw new Error(reason); }

function step(s) {
  const pc = s.pc >>> 0;
  if ((pc % 4) !== 0 || pc / 4 >= s.words.length)
    fail("fetch");
  const w = s.words[pc / 4];
  const op = w & 127, rd = (w >>> 7) & 31;
  const f3 = (w >>> 12) & 7;
  const rs1 = (w >>> 15) & 31, rs2 = (w >>> 20) & 31;
  const f7 = w >>> 25;
  const a = s.r[rs1], b = s.r[rs2];
  const i = sx(w >>> 20, 12);
  const si = sx((f7 << 5) | rd, 12);
  const bi = sx(((w >>> 31) << 12) |
    (((w >>> 7) & 1) << 11) |
    (((w >>> 25) & 63) << 5) |
    (((w >>> 8) & 15) << 1), 13);
  const ji = sx(((w >>> 31) << 20) |
    (((w >>> 12) & 255) << 12) |
    (((w >>> 20) & 1) << 11) |
    (((w >>> 21) & 1023) << 1), 21);
  let next = (pc + 4) >>> 0;
  let write = false, value = 0, store = false, addr = 0;
  const data = new DataView(s.mem.buffer, s.mem.byteOffset, s.mem.byteLength);
  const checked = x => {
    if (x % 4 !== 0 || x + 4 > s.mem.length) fail("data");
    return x;
  };

  if (op === 0x33 && f3 === 0 && (f7 === 0 || f7 === 0x20)) {
    write = true;
    value = f7 === 0 ? a + b : a - b;
  } else if (op === 0x13 && f3 === 0) {
    write = true; value = a + i;
  } else if (op === 0x03 && f3 === 2) {
    addr = checked((a + i) >>> 0);
    value = data.getUint32(addr, true); write = true;
  } else if (op === 0x23 && f3 === 2) {
    addr = checked((a + si) >>> 0); store = true;
  } else if (op === 0x63 && (f3 === 0 || f3 === 1)) {
    if (f3 === 0 ? a === b : a !== b) next = (pc + bi) >>> 0;
  } else if (op === 0x6f) {
    write = true; value = next; next = (pc + ji) >>> 0;
  } else if (op === 0x67 && f3 === 0) {
    write = true; value = next;
    next = ((a + i) & ~1) >>> 0;
  } else fail("unsupported");

  if (next % 4 !== 0) fail("target");
  // Commit: all normal effects follow the checks.
  if (store) data.setUint32(addr, b, true);
  if (write && rd !== 0) s.r[rd] = value >>> 0;
  s.pc = next;
  s.r[0] = 0;
}
const program = [
  0x00300093, // addi x1,x0,3
  0x00000113, // addi x2,x0,0
  0x00110133, // add x2,x2,x1
  0xfff08093, // addi x1,x1,-1
  0xfe009ce3, // bne x1,x0,-8
  0x00202023, // sw x2,0(x0)
  0x00002183, // lw x3,0(x0)
  0x0080026f, // jal x4,8
  0x00100193, // skipped: addi x3,x0,1
  0x06300013  // addi x0,x0,99
];
const s = makeState(program);
let steps = 0;
while (s.pc !== 40 && steps < 30) {
  step(s); steps++;
}
if (s.pc !== 40 || steps !== 15 ||
    s.r[0] !== 0 || s.r[1] !== 0 ||
    s.r[2] !== 6 || s.r[3] !== 6 || s.r[4] !== 32 ||
    s.mem[0] !== 6 || s.mem[1] !== 0) fail("trace");

```

Program memulai x1=3, x2=0. Tiga putaran menambahkan 3,2,1 ke x2. Cabang pada alamat 16 memakai offset -8 menuju 8. Instruksi JAL pada 28 melompati alamat 32.

| Titik | PC setelah langkah | x1 | x2 |
| --- | ---: | ---: | ---: |
| dua inisialisasi | 8 | 3 | 0 |
| putaran 1 lengkap | 8 | 2 | 3 |
| putaran 2 lengkap | 8 | 1 | 5 |
| putaran 3 lengkap | 20 | 0 | 6 |
| store + load | 28 | 0 | 6 |
| JAL | 36 | 0 | 6 |
| ADDI x0 | 40 | 0 | 6 |

Hasil akhir x3=6, x4=32, x0=0, memori byte 0..3 = 06,00,00,00. Jumlah instruksi yang diselesaikan 15. PC 40 dipilih oleh driver sebagai titik berhenti; tidak ada instruksi halt khusus yang dibuktikan.

### Pengujian diferensial

Lanjutkan berkas yang sama dengan kode berikut. Kita membentuk instruksi dari deskriptor mnemonic dan operand; oracle menghitung hasil berdasarkan deskriptor, tidak melakukan decoding bit. Ini mengurangi risiko decoder dan oracle mengulangi kesalahan susunan bit yang sama.

Pembanding memakai BigInt untuk hasil residu, aritmetika byte eksplisit untuk memori, dan operasi matematis untuk target JALR. PRNG deterministik memberi input yang sama pada eksekusi ulang. Ini tidak berarti seluruh ruang keadaan diuji.


```javascript
// Continue in the same JavaScript file, after the model above.
let seed = 19;
const rnd = () => {
  seed = (Math.imul(seed,1664525)+1013904223) >>> 0;
  return seed;
};
const U = x => Number(BigInt.asUintN(32, BigInt(x)));
function encI(off,a,f,d,op) {
  return (((off & 4095)<<20)|(a<<15)|(f<<12)|(d<<7)|op)>>>0;
}
function encR(f7,b,a,d) {
  return ((f7<<25)|(b<<20)|(a<<15)|(d<<7)|0x33)>>>0;
}
function encS(off,b,a) {
  return ((((off>>>5)&127)<<25)|(b<<20)|(a<<15)|
    (2<<12)|((off&31)<<7)|0x23)>>>0;
}
function encB(off,b,a,f) {
  return ((((off>>>12)&1)<<31)|(((off>>>5)&63)<<25)|
    (b<<20)|(a<<15)|(f<<12)|(((off>>>1)&15)<<8)|
    (((off>>>11)&1)<<7)|0x63)>>>0;
}
function encJ(off,d) {
  return ((((off>>>20)&1)<<31)|(((off>>>1)&1023)<<21)|
    (((off>>>11)&1)<<20)|(((off>>>12)&255)<<12)|
    (d<<7)|0x6f)>>>0;
}
function equal(a,b,msg) {
  if (a !== b) fail(msg);
}
let cases = 0;
for (const op of ["add","sub","addi","lw","sw","beq","bne","jal","jalr"]) {
  for (let k=0;k<256;k++) {
    const t=makeState([0,0,0,0]);
    t.pc=4;
    for(let j=1;j<32;j++) t.r[j]=rnd();
    for(let j=0;j<64;j++) t.mem[j]=rnd() & 255;
    let a=1+(rnd()%31), b=1+(rnd()%31);
    const d=rnd()%32;
    let off=(rnd()%4096)-2048;
    if(op==="lw" || op==="sw") {
      t.r[a]=32; off=4*((rnd()%16)-8);
    }
    if(op==="beq" || op==="bne") {
      if(k%2===0) b=a;
      else { a=1; b=2; t.r[a]=123; t.r[b]=456; }
      off=k%3===0?-4:8;
    }
    if(op==="jal") off=k%2===0?-4:8;
    if(op==="jalr") { t.r[a]=4; off=k%2===0?1:5; }
    // Independent oracle: use mnemonic semantics and the
    // original operand numbers, never decoded bit fields.
    const r=t.r.slice(), m=t.mem.slice();
    let target=8, value=null, word=0;
    const A=BigInt(r[a]), B=BigInt(r[b]);
    if(op==="add" || op==="sub") {
      value=U(op==="add"?A+B:A-B);
      word=encR(op==="add"?0:32,b,a,d);
    } else if(op==="addi") {
      value=U(A+BigInt(off)); word=encI(off,a,0,d,0x13);
    } else if(op==="lw" || op==="sw") {
      const address=Number(A)+off;
      if(op==="lw") {
        value=m[address]+m[address+1]*256+
          m[address+2]*65536+m[address+3]*16777216;
        word=encI(off,a,2,d,3);
      } else {
        let v=B;
        for(let j=0;j<4;j++) {
          m[address+j]=Number(v%256n); v/=256n;
        }
        word=encS(off,b,a);
      }
    } else if(op==="beq" || op==="bne") {
      if(op==="beq"?A===B:A!==B) target=4+off;
      word=encB(off,b,a,op==="beq"?0:1);
    } else if(op==="jal") {
      value=8; target=4+off; word=encJ(off,d);
    } else {
      value=8; target=2*Math.floor((Number(A)+off)/2);
      word=encI(off,a,0,d,0x67);
    }
    if(value!==null && d!==0) r[d]=value;
    t.words[1]=word;
    step(t);
    equal(t.pc,target,"pc");
    for(let j=0;j<32;j++) equal(t.r[j],r[j],"register");
    for(let j=0;j<64;j++) equal(t.mem[j],m[j],"memory");
    cases++;
  }
}
// Negative tests. All checked state must remain unchanged.
for(const word of [0xffffffff, 0x020000b3,
                   encI(2,0,2,0,3), encS(62,1,0),
                   encJ(2,1), encB(2,0,0,0)]) {
  const t=makeState([word]); t.r[1]=9;
  const before=JSON.stringify([t.pc,[...t.r],[...t.mem]]);
  let rejected=false;
  try { step(t); } catch { rejected=true; }
  equal(rejected,true,"expected rejection");
  equal(JSON.stringify([t.pc,[...t.r],[...t.mem]]),before,"partial commit");
}
// A non-taken branch may encode a misaligned target.
const untaken=makeState([encB(2,1,0,0),0]);
untaken.r[1]=1;
step(untaken);
equal(untaken.pc,4,"untaken target");
// JALR reads the old source even if rd equals rs1.
const alias=makeState([encI(1,1,0,1,0x67),0,0]);
alias.r[1]=7;
step(alias);
equal(alias.pc,8,"old source target");
equal(alias.r[1],4,"link");
// A legal load to x0 still checks data addresses.
const discard=makeState([encI(0,1,2,0,3)]);
discard.r[1]=0xffffffff;
let rejected=false;
try { step(discard); } catch { rejected=true; }
equal(rejected,true,"load x0 fault");

```

Eksekusi teks kode tersebut pada runtime V8 JavaScript di lingkungan pembuat naskah menghasilkan 2.304 kasus perbandingan keadaan (256 per mnemonic). Dalam setiap kasus dibandingkan PC, semua 32 register, seluruh 64 byte memori, yakni 223.488 pembandingan. Enam tes penolakan menambah 12 pemeriksaan, dan kasus tambahan menambah empat pemeriksaan. Trace contoh juga lulus.

Hasil itu merupakan bukti yang terbatas namun dapat diulang. Tidak ada pengujian eksekusi pada hardware RISC-V atau emulator eksternal dalam penyusunan contoh ini. Model sengaja menolak unsupported opcode; hasil tersebut tidak membuktikan bahwa semua instruksi RV32I diimplementasikan.

Mengapa memeriksa seluruh state? Sebuah bug bisa membuat nilai tujuan benar, tetapi mengubah register yang seharusnya tidak ditulis. Hanya memeriksa x3=6 tidak akan menemukan bug itu. Memeriksa memori penuh menemukan penulisan lokasi tidak diminta.

Mengapa memerlukan tes negatif? Decoder dapat menghitung sebuah hasil, lalu menyadari target tidak sah. Tes snapshot sebelum/sesudah memastikan model tidak melakukan penulisan parsial sebelum penolakan.

Bukti invariant x0 untuk subset dapat dibuat secara induksi:

1. Keadaan awal makeState mempunyai seluruh register nol.
2. Jika x0 nol sebelum langkah sah, writeback hanya dilakukan ketika rd bukan 0. Model juga menetapkan x0 nol.
3. Bila langkah gagal, pemeriksaan terjadi sebelum commit, sehingga x0 tetap.
4. Oleh karena langkah apa pun mempertahankan invariant, x0 tetap nol untuk seluruh urutan langkah model yang dimulai dari keadaan sah.

Bukti ini berlaku dalam batas model dan asumsi input state. Ia tidak menggantikan verifikasi rangkaian fisik.


## Latihan bertingkat

**L1.** Jika PC=100 dan BEQ true offset12, PC berikut?

**L2.** Jika BEQ false dengan offset2, pada PC=100?

**L3.** BNE true offset2 pada PC=100?

**L4.** JAL dari PC=80 dengan offset -4. Link dan target?

**L5.** JALR x1,1(x5) dengan x5=100, PC=20. Link dan target?

**L6.** JALR x5,0(x5), x5=40, PC=12.

**L7.** Mengapa mesin model tidak boleh memakai hasil writeback saat menghitung target JALR?

**L8.** Apa respons model jika opcode 0xffffffff?

**L9.** Apakah unsupported model sama dengan ilegal universal?

**L10.** Apakah model mengimplementasikan register trap privilege?

**L11.** Apa arti clock-to-Q?

**L12.** Apa arti setup?

**L13.** Baca register 1.5 ns dan immediate 0.7 ns paralel. Durasi gabungan?

**L14.** Jika dua komponen 1.2 dan 0.8 ns seri?

**L15.** Tclock=10 ns. Frekuensi ideal?

**L16.** Tclock=4 ns. Frekuensi ideal?

**L17.** CPI=1, periode 8 ns, 200 instruksi. Waktu?

**L18.** Dalam mesin clock tunggal, apakah jalur ADD 5 ns membuat clock otomatis 5 ns?

**L19.** Sebutkan dua alasan hasil fmax ilustratif tidak dapat digunakan sebagai spesifikasi chip.

**L20.** Apa fungsi register IR pada multi-cycle?

**L21.** Apa fungsi ALUOut?

**L22.** Apa fungsi MDR pada load?

**L23.** Apa fungsi PC lama ketika PC sudah dihitung lebih awal?

**L24.** F,D,X,W memerlukan berapa siklus?

**L25.** F,D,X,M,W memerlukan berapa siklus?

**L26.** 40% instruksi 4 siklus, 60% 5. CPI?

**L27.** CPI4.6, periode 2 ns. Waktu rata-rata?

**L28.** Satu ALU dan dua operasi yang saling bergantung. Dapat dikerjakan serentak?

**L29.** Mengapa memori single-port dapat dipakai pada F dan M multi-cycle?

**L30.** Apakah register internal IR harus terlihat ISA?

**L31.** Apa nilai awal x1 dalam program model setelah instruksi pertama?

**L32.** Apa nilai x2 setelah putaran kedua?

**L33.** Berapa kali BNE diambil dalam trace?

**L34.** PC branch BNE program berada di mana?

**L35.** Nilai link x4 setelah JAL di alamat28?

**L36.** Apa hasil instruksi pada alamat36?

**L37.** Berapa instruksi sebelum driver berhenti?

**L38.** Mengapa driver membatasi langkah maksimum?

**L39.** Apa beda oracle dengan decoder yang diuji?

**L40.** Mengapa seluruh memori diperiksa?

## Evaluasi mandiri

Masing-masing 4 poin; target 32/40. Jelaskan alasan untuk kesalahan target, model waktu, dan tes negatif. Jangan menganggap satu trace membuktikan kesesuaian ISA penuh.

**E1.** BNE x3,x4 offset2, PC=12, x3=x4=8. Putuskan langkah dan hasil.

**E2.** JALR x5,1(x5), awal x5=103, PC=8. Tentukan target/link.

**E3.** Hitung jalur load tabel contoh bila baca memori data meningkat dari 2.5 ke 4.0 ns.

**E4.** 300 instruksi, CPI 1, periode 9.6 ns. Waktu?

**E5.** Multi-cycle 60% 4,40% 5 siklus, periode1.8 ns. Bandingkan single-cycle 9.6 ns.

**E6.** Mengapa model F,D,X,M,W tidak otomatis membuktikan hardware punya satu adder?

**E7.** Berapa pembandingan state untuk 2304 kasus × (1PC+32 register+64 byte)?

**E8.** Rancang tes negatif store yang menjaga memori penuh.

**E9.** Rancang tes JALR rd=rs1 yang membedakan nilai lama vs link baru.

**E10.** Buktikan x0 selalu nol pada state sah dengan induksi singkat.

## Kunci dan pembahasan

**L1.** 112.

**L2.** 104; alignment target hipotetis tidak memicu trap.

**L3.** Target102 tidak selaras; penolakan model.

**L4.** Link84, target76.

**L5.** Jumlah101, target100, link24.

**L6.** Target40, x5=16.

**L7.** Sumber harus berasal dari keadaan lama.

**L8.** Unsupported, exception JS, tidak commit.

**L9.** Tidak; subset model belum mencakup semua ekstensi/instruksi.

**L10.** Tidak, hanya menolak langkah dengan exception JS.

**L11.** Waktu dari tepi clock hingga output register tersedia.

**L12.** Waktu input harus stabil sebelum tepi penulisan.

**L13.** Maksimum 1.5 ns.

**L14.** Jumlah 2 ns.

**L15.** 100 MHz.

**L16.** 250 MHz.

**L17.** 1600 ns.

**L18.** Tidak; periode ditentukan jalur terpanjang yang relevan.

**L19.** Belum ada timing fisik/wiring dan margin skew/jitter/corner/hold.

**L20.** Menahan kata instruksi lintas siklus.

**L21.** Menahan hasil ALU, misalnya alamat efektif.

**L22.** Menahan data memori sebelum writeback.

**L23.** Basis target relatif branch/jump dan link yang tepat.

**L24.** 4.

**L25.** 5.

**L26.** 0.4×4+0.6×5=4.6.

**L27.** 9.2 ns/instruksi.

**L28.** Tidak oleh satu ALU tanpa rancangan tambahan; jadwalkan siklus berbeda.

**L29.** Kedua state berbeda siklus.

**L30.** Tidak.

**L31.** 3.

**L32.** 5.

**L33.** 2 kali; ketiga tidak diambil.

**L34.** 16, dan target saat true adalah 8.

**L35.** 32.

**L36.** ADDI x0,x0,99 membuang hasil, x0 tetap 0.

**L37.** 15.

**L38.** Menghindari loop tak berakhir pada kasus kegagalan; 40 bukan opcode halt.

**L39.** Oracle memakai mnemonic/operand asli, bukan membongkar kata biner.

**L40.** Menangkap penulisan tak sengaja ke byte yang tidak seharusnya berubah.

**E1.** False, sequential PC16, tidak ada perubahan register/memori; target14 tidak dipakai.

**E2.** 103+1=104, bit rendah 0, target104; link12.

**E3.** LW 8.1+1.5=9.6 ns, batas frekuensi ideal 104.17 MHz jika jalur lain lebih cepat.

**E4.** 2880 ns.

**E5.** CPI4.4, waktu rata-rata7.92 ns; lebih cepat dalam asumsi ini.

**E6.** State hanya jadwal abstrak; perlu menetapkan dependensi operasi tiap state dan jalur data yang tersedia.

**E7.** 2304×97=223488.

**E8.** Gunakan alamat 62 pada M panjang64, word store berukuran empat dan misaligned/out-of-bounds; snapshot semua state sebelum, penolakan lalu snapshot harus sama.

**E9.** x1 awal7, PC0, immediate1: target8 dan x1=4; jika memakai link baru akan target4, salah.

**E10.** Awal nol; commit writeback tidak menulis rd0 dan menegakkan nol; kegagalan terjadi sebelum commit; karenanya nol setelah setiap langkah.

## Kredit dan batas sumber

- K29, MIT 6.004 Spring 2017 [13.1 Building the Beta](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c13/c13s1/), slides 1–4, 6–8, 17–30 tentang kinerja, jalur fetch/decode, branch, trap dan control. Beta menghitung branch dari PC+4 dengan offset word dan menyimpan exception pointer sendiri; RISC-V tidak disamakan dengannya. Multi-cycle jadwal dan angka timing bab ini adalah model turunan sendiri, bukan hasil ukur atau salinan desain Beta.
- K19, [RV32I v2.1 §§1.1–1.6 dan §1.8, edisi 20240411](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html). Model partial memakai kontrak instruksi yang dicantumkan dan penolakan lokal eksplisit.
- K30, [Nand2Tetris Project 5](https://www.nand2tetris.org/project05), metodologi unit test dan program integration test Hack; program dan model JS di sini dibuat sendiri untuk RV32I subset.
