# Bab 12.1 — Membangun komputer kecil dan evaluasi akhir

Kamu sudah belajar bagaimana keadaan listrik dapat diabstraksikan menjadi bit, bagaimana gerbang mengolahnya, dan bagaimana register mempertahankan hasil. Sekarang kita gabungkan semuanya menjadi satu mesin yang memiliki kontrak yang dapat kita periksa.

Mesin ini dinamakan **MM8**, model pedagogis orisinal dengan datapath 8-bit. MM8 bukan Hack dari Nand2Tetris dan bukan RISC-V RV32I. Tidak ada klaim bahwa MM8 telah dibuat menjadi chip atau dieksekusi pada FPGA. Kita menguji model fungsionalnya melalui JavaScript.

## TCA12.01 — Komputer kecil: kontrak ISA dan state diagram

ISA adalah *instruction set architecture*: aturan perilaku instruksi yang menjadi kontrak antara program dengan mesin. Dalam MM8, akumulator A adalah register 8-bit tempat operasi aritmetika memberikan hasil. Program counter (PC) adalah alamat byte 8-bit pada ROM instruksi.

*Accumulator* berarti pengumpul, tempat hasil antara dikumpulkan. ROM adalah read-only memory untuk program; RAM menyimpan data berubah. Kita sengaja memisahkan ruang program dan ruang data.

Keadaan arsitektural yang dapat diamati:

- PC bernilai 0–255, tetapi selalu genap saat fetch.
- A bernilai 0–255.
- RAM data memiliki 254 byte pada alamat 00 sampai FD.
- Port input FE memberikan satu byte konstan selama satu pengujian.
- Port output FF adalah tulis-saja; setiap store mencatat satu byte ke log output.
- Bit halted menandai bahwa mesin sudah berhenti. Setiap instruksi berhasil dihitung satu langkah.

ROM memiliki 256 byte. Instruksi terdiri dari dua byte: opcode dan operand. Byte opcode adalah angka penuh, bukan empat bit tertentu. Operand memiliki makna sesuai instruksi.

| Opcode hex | Mnemonik | Operand | Hasil |
| --- | --- | --- | --- |
| 00 | LDI | konstanta | A menjadi operand |
| 01 | LDA | alamat data/input | A menjadi isi alamat |
| 02 | STA | alamat data/output | Tulis A ke alamat |
| 03 | ADD | alamat data/input | A ditambah isi alamat, modulo 256 |
| 04 | SUB | alamat data/input | A dikurangi isi alamat, modulo 256 |
| 05 | JZ | alamat ROM genap | Lompat jika A nol |
| 06 | JMP | alamat ROM genap | Lompat tanpa syarat |
| 07 | HALT | wajib 00 | Set halted dan tahan PC |

Semua opcode lain tidak sah. Membaca port FF atau menulis FE juga tidak sah. Target lompat ganjil ditolak bahkan jika JZ tidak diambil, karena encoding instruksinya tidak sah dalam MM8.

Reset menetapkan PC=0, A=0, RAM nol, halted=false, log output kosong. ROM diisi oleh image (citra byte) program, bukan oleh instruksi CPU. Byte ROM yang belum diisi bernilai FF (opcode tidak sah jika dieksekusi sebagai opcode). Input eksternal dipilih sebelum run.

Update PC normal adalah:

```math
PC'=(PC+2)\bmod256
```

Jika JMP atau JZ yang diambil, update menjadi operand. HALT mempertahankan PC pada instruksi berhenti. Apabila terjadi fault (instruksi atau akses yang tidak sah), model melaporkan error dan tidak melakukan commit perubahan arsitektural dari instruksi tersebut.

ALU MM8 memakai aritmetika modulo 256. Jadi nilai 250 ditambah 9 menghasilkan:

```math
(250+9)\bmod256=3
```

Untuk pengurangan, 2−5 memberi 253, karena hasil direpresentasikan modulo 256. MM8 tidak memiliki flag carry/overflow dan tidak boleh digunakan untuk mendeteksi overflow signed melalui flag yang tidak ada.

### Diagram keadaan dan datapath

Dalam diagram tekstual ini, panah menunjukkan transisi konseptual dan tidak menyatakan satu tahap per clock hardware.

```text
RESET -> FETCH -> DECODE -> CHECK -> EXECUTE -> COMMIT
                     ^                           |
                     |                           +-> HALTED (HALT)
                     +--------- next FETCH <-----+
                               
       CHECK -> FAULT apabila kontrak tidak sah
```

Dalam komponen fisik hipotetis, register PC memberi alamat ROM. Hasil dua byte masuk decoder. Decoder memilih operand, hasil ALU atau memori melalui multiplexer (pemilih sinyal), mengaktifkan sinyal write jika diperlukan, dan memilih PC berikutnya. Register diupdate pada batas clock sesuai rancangan.

Model fungsional kita merepresentasikan satu commit instruksi, bukan timing rangkaian. Implementasi RTL (register-transfer level) membutuhkan tambahan: port ROM yang dapat memberi instruksi, decoder sinyal, register, memori dengan timing, multiplexing, aturan reset sama, dan kontrol terhadap write enable. Kita tidak menyimpulkan frekuensi maksimal dari model ini.

Bila suatu instruksi mengubah A dan PC, keduanya harus dihitung dari keadaan sebelum instruksi menurut kontrak, bukan dari urutan penulisan internal sembarang.

**Landasan pengetahuan.** Untuk memutuskan hasil sebuah program, pertama-tama tetapkan ISA, keadaan awal, input, serta semantik fault. Implementasi yang berbeda dapat mempunyai timing berbeda tetapi wajib memenuhi hasil arsitektural yang sama.

## TCA12.02 — Program dalam ROM, input output dan trace

Tujuannya: membaca nilai n dari port FE, lalu menghasilkan jumlah bilangan 1 sampai n pada port FF, secara modulo 256. Gunakan tiga alamat RAM: 00 menyimpan counter tersisa, 01 menyimpan jumlah, 02 menyimpan konstanta satu.

Semua alamat dan byte pada tabel di bawah ditulis hex. Nilai n dibaca sebagai bilangan unsigned.

| PC | Byte | Instruksi | Makna |
| --- | --- | --- | --- |
| 00 | 00 01 | LDI 01 | A=1 |
| 02 | 02 02 | STA 02 | Simpan konstanta |
| 04 | 01 FE | LDA FE | Baca n |
| 06 | 02 00 | STA 00 | Counter=n |
| 08 | 00 00 | LDI 00 | A=0 |
| 0A | 02 01 | STA 01 | Jumlah=0 |
| 0C | 01 00 | LDA 00 | Ambil counter |
| 0E | 05 1C | JZ 1C | Jika nol, keluar |
| 10 | 03 01 | ADD 01 | A=counter+jumlah |
| 12 | 02 01 | STA 01 | Simpan jumlah |
| 14 | 01 00 | LDA 00 | Counter semula |
| 16 | 04 02 | SUB 02 | Kurangi satu |
| 18 | 02 00 | STA 00 | Simpan counter baru |
| 1A | 06 0C | JMP 0C | Ulangi |
| 1C | 01 01 | LDA 01 | Ambil total |
| 1E | 02 FF | STA FF | Output |
| 20 | 07 00 | HALT 00 | Berhenti |

Mari buktikan hasil. Setelah inisialisasi, counter n dan jumlah 0. Pada awal pengulangan, misalkan counter c dan jumlah j. Invariannya:

```math
j\equiv\sum_{k=c+1}^{n}k\pmod{256}
```

Untuk c yang masih positif, badan loop menambahkan c ke j, lalu menurunkan c menjadi c−1. Invarian tetap berlaku karena jumlah baru mencakup tepat satu elemen tambahan.

Counter tidak underflow karena JZ memeriksa nol sebelum pengurangan. Ketika counter nol, jumlah yang tersimpan sesuai dengan:

```math
j\equiv\frac{n(n+1)}2\pmod{256}
```

Setiap iterasi mengurangi counter satu. Untuk input unsigned 0–255, mesin pasti mencapai jalur keluar dalam batas langkah.

Ada enam instruksi awal, delapan instruksi per iterasi sukses, dan lima instruksi pemeriksaan terakhir sampai HALT. Jadi:

```math
N_{\mathrm{step}}=11+8n
```

Untuk n=3, jumlah 6 dan langkah 35. Untuk n=255, secara matematis jumlah 32640; modulo 256 hasil 128, dan langkah 2051. Kita memperoleh hasil yang ditentukan ISA, bukan jumlah tanpa batas.

*Trace* adalah catatan urutan keadaan. Berikut keadaan setelah beberapa instruksi untuk input n=3 (kolom PC dalam hex, nilai data desimal):

| Langkah | PC lama | PC baru | A | RAM[00] | RAM[01] | Log output |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 00 | 02 | 1 | 0 | 0 | kosong |
| 2 | 02 | 04 | 1 | 0 | 0 | kosong |
| 3 | 04 | 06 | 3 | 0 | 0 | kosong |
| 4 | 06 | 08 | 3 | 3 | 0 | kosong |
| 5 | 08 | 0A | 0 | 3 | 0 | kosong |
| 6 | 0A | 0C | 0 | 3 | 0 | kosong |
| 7 | 0C | 0E | 3 | 3 | 0 | kosong |
| 8 | 0E | 10 | 3 | 3 | 0 | kosong |
| 9 | 10 | 12 | 3 | 3 | 0 | kosong |
| 10 | 12 | 14 | 3 | 3 | 3 | kosong |
| 11 | 14 | 16 | 3 | 3 | 3 | kosong |
| 12 | 16 | 18 | 2 | 3 | 3 | kosong |
| 13 | 18 | 1A | 2 | 2 | 3 | kosong |
| 14 | 1A | 0C | 2 | 2 | 3 | kosong |
| 15 | 0C | 0E | 2 | 2 | 3 | kosong |
| 16 | 0E | 10 | 2 | 2 | 3 | kosong |
| 17 | 10 | 12 | 5 | 2 | 3 | kosong |
| 18 | 12 | 14 | 5 | 2 | 5 | kosong |
| 19 | 14 | 16 | 2 | 2 | 5 | kosong |
| 20 | 16 | 18 | 1 | 2 | 5 | kosong |
| 21 | 18 | 1A | 1 | 1 | 5 | kosong |
| 22 | 1A | 0C | 1 | 1 | 5 | kosong |
| 23 | 0C | 0E | 1 | 1 | 5 | kosong |
| 24 | 0E | 10 | 1 | 1 | 5 | kosong |
| 25 | 10 | 12 | 6 | 1 | 5 | kosong |
| 26 | 12 | 14 | 6 | 1 | 6 | kosong |
| 27 | 14 | 16 | 1 | 1 | 6 | kosong |
| 28 | 16 | 18 | 0 | 1 | 6 | kosong |
| 29 | 18 | 1A | 0 | 0 | 6 | kosong |
| 30 | 1A | 0C | 0 | 0 | 6 | kosong |
| 31 | 0C | 0E | 0 | 0 | 6 | kosong |
| 32 | 0E | 1C | 0 | 0 | 6 | kosong |
| 33 | 1C | 1E | 6 | 0 | 6 | kosong |
| 34 | 1E | 20 | 6 | 0 | 6 | 6 |
| 35 | 20 | 20 | 6 | 0 | 6 | 6 |

Perhatikan bahwa output baru muncul pada langkah 34. Tidak ada store tambahan setelah HALT. PC terakhir tepat 20 hex, karena kontrak HALT mempertahankan PC.

## TCA12.03 — Verifikasi end-to-end dan diagnosis kegagalan

*End-to-end* berarti dari awal sampai akhir kontrak. Kita akan menguji image ROM, decode, perubahan RAM, akses I/O dan kondisi berhenti menggunakan satu model utuh. Kita juga menguji perilaku kesalahan.

Salin seluruh blok berikut ke berkas toy8.js. Jalankan dengan JavaScript yang mendukung Uint8Array, misalnya dengan Node.js menggunakan perintah di bawah. Ini kode model original, tanpa pustaka pihak ketiga. Bahasa JavaScript dan operasi yang dipakai diuji pada runtime V8 yang tersedia untuk penulisan bab; tidak ada klaim telah menguji Node versi tertentu.

```text
node toy8.js
```

```javascript
function makeCPU(program, input=0) {
  if(!Array.isArray(program)||program.length>256||
     program.some(x=>!Number.isInteger(x)||x<0||x>255)||
     !Number.isInteger(input)||input<0||input>255) throw Error("bad image/input");
  const rom = new Uint8Array(256).fill(255);
  rom.set(program);
  return {rom,ram:new Uint8Array(254),input,output:[],pc:0,a:0,halted:false,steps:0};
}

function step(s) {
  if (s.halted) return;
  const {pc,a}=s;
  if(pc%2!==0) throw Error("unaligned PC");
  const op=s.rom[pc], x=s.rom[pc+1];
  const rd=(at)=>{
    if(at===255) throw Error("write-only port");
    return at===254?s.input:s.ram[at];
  };
  let next=(pc+2)%256, acc=a, write=null, halt=false;
  switch(op){
    case 0: acc=x; break;                          // LDI
    case 1: acc=rd(x); break;                      // LDA
    case 2: if(x===254) throw Error("read-only port");
            write=x; break;                       // STA
    case 3: acc=(a+rd(x))%256; break;              // ADD
    case 4: acc=(a-rd(x)+256)%256; break;          // SUB
    case 5: if(x%2!==0) throw Error("unaligned jump");
            if(a===0) next=x; break;              // JZ
    case 6: if(x%2!==0) throw Error("unaligned jump");
            next=x; break;                        // JMP
    case 7: if(x!==0) throw Error("reserved operand");
            halt=true; next=pc; break;             // HALT
    default: throw Error("invalid opcode");
  }
  if(write!==null){
    if(write===255) s.output.push(a);
    else s.ram[write]=a;
  }
  s.a=acc; s.pc=next; s.halted=halt; s.steps++;
}

function run(s, limit=3000) {
  for(let i=0;i<limit&&!s.halted;i++) step(s);
  if(!s.halted) throw Error("step budget exceeded");
  return s;
}

function check(cond,msg) { if(!cond) throw Error(msg); }

function expectFault(s) {
  const before=JSON.stringify([s.pc,s.a,s.steps,s.halted,s.output,[...s.ram]]);
  let failed=false;
  try { step(s); } catch { failed=true; }
  check(failed,"expected fault");
  check(JSON.stringify([s.pc,s.a,s.steps,s.halted,s.output,[...s.ram]])===before,"fault mutated state");
}

const program = [0,1,2,2,1,254,2,0,0,0,2,1,1,0,5,28,3,1,2,1,1,0,4,2,2,0,6,12,1,1,2,255,7,0];

let tested=0;
for(let n=0;n<=255;n++){
  const s=run(makeCPU(program,n));
  check(s.output.length===1 && s.output[0]===(n*(n+1)/2)%256,"sum");
  check(s.ram[0]===0 && s.ram[1]===s.output[0] && s.ram[2]===1,"RAM");
  check(s.steps===11+8*n && s.pc===32,"trace");
  tested++;
}
for(const img of [[255,0],[6,1],[5,1],[1,255],[2,254],[7,1]]) expectFault(makeCPU(img));
const w=makeCPU([0,7,6,254]);
w.rom[254]=0; w.rom[255]=9;
step(w); step(w); step(w);
check(w.a===9&&w.pc===0,"wrap");
const h=run(makeCPU([7,0]));
step(h); check(h.steps===1&&h.pc===0,"halt stable");
const t=makeCPU(program,3);
const rows=[];
while(!t.halted){
  const old=t.pc;
  step(t);
  rows.push([t.steps,old,t.pc,t.a,t.ram[0],t.ram[1],t.output.join(",")]);
}
console.log("PASS",tested,"inputs, 6 fault cases, wrap, halt");
console.table(rows);

```

Model sengaja menunda mutasi ke akhir instruksi. Lihat bahwa fungsi membaca data tidak mengubah keadaan, port input model tidak mengonsumsi antrian. Ini memungkinkan kesalahan alamat atau opcode ditolak sebelum store, update A, atau update PC. Pada perangkat nyata, baca I/O dapat memiliki efek samping; model sederhana ini tidak memodelkan rollback transaksi perangkat semacam itu.

Tes input menyapu 0 sampai 255. Oracle (acuan hasil uji) menggunakan rumus jumlah deret, bukan loop program ROM yang sama. Selain nilai akhir, pengujian memeriksa counter nol, jumlah RAM konsisten, konstanta satu tidak berubah, output tepat satu kali, langkah dan PC berhenti sesuai kontrak.

Enam kasus negatif berikut diuji: opcode ilegal, target JMP ganjil, operand JZ ganjil, baca port output, tulis port input, dan operand HALT yang dicadangkan. Setiap fault harus meninggalkan keadaan arsitektural sama seperti sebelumnya. Tes wrap PC dan keadaan HALT stabil juga dijalankan.

Hasil aktual model: 256 input berhasil, enam fault ditolak tanpa perubahan state, wrap PC dan HALT stabil. Trace n=3 di atas diambil dari eksekusi model. Ini bukan pengujian periferal fisik, transistor, timing FPGA, Nand2Tetris Hack atau RISC-V.

### Diagnosis melalui transisi pertama yang berbeda

Bayangkan JZ target salah ke 1E, sehingga mengirim A=0 tanpa memuat jumlah di 1C. Untuk n=3, semua iterasi awal benar; langkah terakhir di cabang adalah penyimpangan pertama dari oracle. Jangan langsung menyalahkan ADD karena nilai output salah.

Bayangkan ada fault decoder yang khusus membuat STA ke RAM[02] menulis operand 2, bukan A. Selama setup, store konstanta 1 ke RAM[02] justru menyimpan 2. Counter kemudian berkurang dua, sehingga input ganjil dapat menghasilkan loop yang tidak berhenti pada nol dalam aritmetika modulo 256. Kita perlu memeriksa state awal, tidak hanya menunggu output.

Program dengan JMP 00 tanpa HALT bukan kesalahan opcode. Ia adalah program yang dapat terus berulang. Budget langkah pada model run adalah perlindungan alokasi waktu pengujian; ia tidak membuktikan bahwa semua program MM8 dapat diputuskan kapan berhentinya melalui algoritme itu. Untuk ruang keadaan dan input MM8 yang benar-benar tertutup dan hingga, siklus state dapat dianalisis; ini berbeda dari permasalahan penghentian pada komputasi umum dengan sumber daya tak berbatas.

### Perbandingan yang sah

Nand2Tetris Project 4 melatih mesin Hack melalui program tingkat mesin dan emulator. Project 5 membangun Memory, CPU, dan Computer, kemudian menguji program pada simulator hardware. MM8 mengikuti prinsip integrasi dan tes bertahap yang sejenis, tetapi opcode, data width, ruang alamat, register, dan port I/O berbeda. Jadi program Hack tidak berjalan pada MM8.

RV32I memiliki register integer 32-bit pada model ISA, format instruksi, load/store dan branch yang berbeda. MM8 tidak punya 32 register integer, register x0 atau konvensi encoding RISC-V; jangan memakai assembler RISC-V untuk image MM8.

Bukti fungsi model adalah awal, bukan akhir pembangunan hardware. Jika suatu saat mengimplementasikan RTL, jalankan image dan input yang sama, bandingkan state setiap commit instruksi dan event I/O, kemudian lakukan analisis timing, reset, dan pengujian fisik yang terpisah.


## TCA12.04 — Evaluasi akhir From Transistor to Computer Architecture

Evaluasi mandiri terdiri dari 60 soal dasar (lima per bab) dan empat kasus bertahap. Jangan melihat kunci sebelum menjawab. Tuliskan alasan, model dan satuan: angka yang kebetulan benar tanpa aturan belum cukup.

### Bagian I — Dasar per bab

#### Bab 1 — Sinyal dan abstraksi digital

1. Apa beda tegangan fisik dan bit logis?
2. Input 0–0,6 V dianggap low, 1,4–2 V dianggap high. Apa arti 1,0 V?
3. Sumber mengeluarkan high minimal 1,7 V, receiver mengenali high mulai 1,4 V. Hitung noise margin high.
4. Sinyal perlu 4 ns untuk mencapai keadaan stabil setelah perubahan. Apakah baca setelah 2 ns pasti benar?
5. Mengapa informasi logis yang sama dapat memakai teknologi listrik berbeda?

#### Bab 2 — CMOS dan transistor

6. Apa peran transistor MOS pada abstraksi switch?
7. Pada inverter CMOS ideal, input high membuat jalur nMOS/pMOS bagaimana?
8. NAND CMOS dua input dengan a=b=1 menghasilkan apa?
9. Apa kaitan C dan V dengan energi ideal pengisian kapasitor?
10. Mengapa menambah beban output dapat meningkatkan delay?

#### Bab 3 — Logika kombinasi

11. Hitung NOT(1 AND 0).
12. Tuliskan keluaran mux 2:1 dengan s=0, input 0=1, input 1=0.
13. Decoder 3-bit dengan satu keluaran per kombinasi punya berapa keluaran?
14. Buktikan NOT(a AND b)=NOT a OR NOT b untuk a=1,b=0.
15. Mengapa rangkaian kombinasi harus tidak mempunyai ketergantungan state lampau pada model?

#### Bab 4 — ALU dan aritmetika

16. 4-bit unsigned: 13+6, hasil dan carry?
17. 4-bit two's complement: 0111+0001. Hasil bit dan signed overflow?
18. 4-bit: 0011−0101 modulo 16.
19. Shift kiri 8-bit 10000001 satu posisi, modulo 256.
20. Apakah carry unsigned sama dengan signed overflow?

#### Bab 5 — Logika sekuensial dan FSM

21. D flip-flop edge-triggered, D=1 pada edge yang memenuhi timing. Q berikutnya?
22. Counter modulo 8 dari state 7 naik satu. State berikutnya?
23. FSM tiga state memerlukan minimal berapa bit encoding biner?
24. Mengapa setup dan hold time tidak boleh diabaikan?
25. Apa beda Moore dan Mealy pada model FSM?

#### Bab 6 — Memori

26. Memori 256 byte byte-addressable butuh berapa bit alamat?
27. RAM 64 kata × 16 bit memiliki kapasitas berapa byte?
28. Apa beda SRAM dan DRAM pada penyimpanan sel?
29. Apa beda ROM dan RAM dalam MM8?
30. Mengapa data persistent storage tidak identik dengan isi RAM ketika daya mati?

#### Bab 7 — ISA dan representasi instruksi

31. Apa perbedaan ISA dan mikroarsitektur?
32. MM8 06 1C dimulai PC 08. PC berikutnya?
33. MM8 00 7F memberi hasil apa pada A?
34. Apakah ABI selalu sama untuk semua mesin dengan ISA sama?
35. Apakah byte program MM8 bisa diasumsikan RV32I?

#### Bab 8 — Datapath dan kontrol CPU

36. Apa tugas decoder instruksi?
37. Mengapa mux ditempatkan sebelum input PC?
38. Saat ADD, mengapa signal MemWrite harus tidak aktif?
39. Jika A=8, RAM[2]=4, jalankan MM8 SUB 02. Apa state A?
40. Apa yang perlu diukur sebelum menentukan frekuensi maksimum CPU RTL?

#### Bab 9 — Pipeline

41. Pipeline 5 tahap, 10 instruksi, ideal satu instruksi baru tiap siklus. Berapa siklus total dari kosong?
42. Apa data hazard RAW?
43. Apa fungsi forwarding?
44. Jika prediksi cabang salah, mengapa instruksi spekulatif muda tidak boleh commit?
45. Pipeline tetap 5 tahap, 10 instruksi, 3 stall siklus tanpa overlap. Total?

#### Bab 10 — Hierarki memori dan cache

46. Cache 256 byte, line 16 byte. Berapa line?
47. Direct-mapped 16 line, line 16 byte. Alamat 0x123 memberi offset, index?
48. Hit time 2 ns, miss rate 0,1, penalty tambahan 40 ns. AMAT?
49. Apa locality temporal dan spatial?
50. Apa bahaya menganggap write-through selalu lebih cepat daripada write-back?

#### Bab 11 — Sistem dan komunikasi

51. MMIO read-to-clear dibaca dua kali. Apakah sama dengan RAM?
52. Interrupt 1000/s, biaya 8 µs/event. Utilisasi ideal?
53. VA 0x17AB, halaman 256 byte, PPN 0x4. PA?
54. Mengapa RMW atomik diperlukan untuk counter bersama yang dibaca/ditulis banyak hart?
55. Apa yang harus diselesaikan sebelum CPU memakai buffer device-owned hasil DMA?

#### Bab 12 — Integrasi MM8

56. MM8 input 4, hitung output.
57. MM8 input 4, hitung langkah.
58. MM8 instruksi JMP ke alamat ganjil. Apa akibatnya?
59. Apa beda HALT dan berakhir karena step budget?
60. Apa yang diuji oleh 256 input MM8 dan apa yang tidak?

### Bagian II — Empat kasus integrasi

#### Kasus A — Sinyal menuju penghitung

1. Rangkaian menerima low maksimal 0,4 V, high minimal 1,6 V; receiver VIL max 0,7 V dan VIH min 1,3 V. Hitung noise margin low dan high.
2. Desain counter 4-bit dengan mode enable E: rumus update Q jika E=0 dan E=1.
3. Mulai Q=14, input E pada empat edge: 1,1,0,1. Buat trace.
4. Jelaskan perbedaan bukti trace, analisis timing dan pengujian hardware.

#### Kasus B — CPU, pipeline dan memori

1. Program hipotetis 40 instruksi, pipeline 5 tahap, ideal 1 instruksi/siklus. Siklus total?
2. Terdapat lima stall RAW 1 siklus dan dua flush cabang masing-masing 3 siklus, tanpa overlap. Hitung siklus dan CPI.
3. Clock 2 ns. Hitung waktu eksekusi model.
4. Cache miss berbeda dari hazard RAW. Jika 12 akses memori memiliki miss rate 1/4, penalty tambahan 10 siklus per miss dan tidak overlap, berapa siklus total yang diharapkan?

#### Kasus C — I/O dan translasi

1. DMA mengisi 8192 byte pada laju 256 MB/s, setup 6 µs dan completion 3 µs. Hitung latency seri.
2. Beri diagram kepemilikan buffer dari CPU ke device lalu kembali.
3. Halaman 4 KiB, VA 0x2AE1 dan PPN 0x8. Hitung PA; apakah boleh mengirim VA sebagai alamat DMA tanpa mapping?
4. Saat buffer akan segera digunakan ulang, tetapi completion belum tiba, apa keputusan dan pengujian minimum?

#### Kasus D — MM8 dan validasi menyeluruh

1. Input n=6. Hitung output, jumlah langkah, dan RAM[00]/RAM[01] ketika HALT.
2. Ubah JZ di PC 0E menuju 1E. Output untuk n=6 dan penyebab?
3. Tuliskan satu program MM8 yang membaca FE lalu mengeluarkan byte yang sama tepat sekali dan HALT; sertakan byte ROM.
4. Rancang dua uji negatif yang memastikan fault tidak menghasilkan output palsu.

## Solusi evaluasi dasar

### Bab 1 — Sinyal dan abstraksi digital

1. Tegangan kondisi fisik; bit adalah kategori logis berdasarkan rentang yang ditentukan.
2. Tidak dijamin low/high; wilayah tak tentu.
3. 1,7−1,4=0,3 V.
4. Tidak; belum melewati waktu stabilisasi yang diasumsikan.
5. Kontrak abstraksi menentukan nilai dan timing, bukan implementasi fisik tunggal.

### Bab 2 — CMOS dan transistor

6. Mengendalikan jalur konduksi menggunakan tegangan gate; ini pendekatan, bukan switch ideal fisik.
7. nMOS konduktif, pMOS tidak; output low pada model ideal.
8. 0; pull-down seri aktif, pull-up tidak aktif pada model ideal.
9. Energi tersimpan E=CV²/2; sumber, disipasi, frekuensi dan switching menentukan konsumsi nyata.
10. Kapasitansi lebih besar membutuhkan perpindahan muatan lebih besar; model timing perlu memperhitungkan beban.

### Bab 3 — Logika kombinasi

11. 1, karena AND menghasilkan 0.
12. 1; s memilih input 0.
13. 2³=8.
14. Kiri NOT(1 AND 0)=1, kanan 0 OR 1=1. Ini satu baris, bukti umum membutuhkan semua empat baris atau aljabar Boolean.
15. Output stabil didefinisikan sebagai fungsi input saat ini. Delay transien tidak mengubah kontrak steady-state.

### Bab 4 — ALU dan aritmetika

16. 19=16+3, hasil 0011, carry 1.
17. 1000, pola −8; overflow karena 8 di luar −8..7.
18. 1110 =14 unsigned atau −2 signed.
19. 00000010; bit tertinggi keluar.
20. Tidak. Carry melaporkan luapan unsigned; overflow signed memeriksa rentang signed.

### Bab 5 — Logika sekuensial dan FSM

21. 1 sesuai kontrak.
22. 0.
23. 2 bit, satu pola tidak terpakai.
24. Data perlu stabil pada jendela sekitar edge; pelanggaran dapat menimbulkan perilaku tidak terjamin.
25. Moore output fungsi state; Mealy output fungsi state dan input.

### Bab 6 — Memori

26. 8.
27. 64×16/8=128 byte.
28. Predikat SRAM mempertahankan state selama daya ada tanpa refresh periodik seperti DRAM; DRAM menyimpan muatan dan memerlukan refresh. Implementasi sel detail berbeda.
29. ROM berisi instruksi tidak dapat ditulis oleh CPU; RAM menyimpan data berubah.
30. RAM volatil umumnya kehilangan keadaan; penyimpanan nonvolatil dirancang mempertahankan data tanpa daya, menurut media dan kondisinya.

### Bab 7 — ISA dan representasi instruksi

31. ISA kontrak yang terlihat program; mikroarsitektur cara mengimplementasikannya.
32. 1C, JMP tanpa syarat.
33. A=0x7F=127.
34. Tidak. ABI bergantung target, sistem dan konvensi; ISA tidak menetapkan semua kontrak perangkat lunak.
35. Tidak, format dan semantik instruksi berbeda.

### Bab 8 — Datapath dan kontrol CPU

36. Mengidentifikasi operasi dan memilih sinyal kontrol sesuai opcode/format.
37. Memilih antara jalur sekuensial dan target control flow.
38. ADD mengubah hasil register saja; write memori adalah efek samping tak sah.
39. 4, RAM tidak berubah.
40. Critical path, delay register dan logika, setup clock serta asumsi teknologi/timing yang berlaku.

### Bab 9 — Pipeline

41. 5+10−1=14.
42. Read after write: pembaca memerlukan hasil penulis sebelumnya yang belum tersedia.
43. Meneruskan hasil dari tahap lebih awal tanpa menunggu writeback jika memenuhi timing.
44. Instruksi itu berada pada jalur salah; efek arsitektural harus dibatalkan atau dicegah.
45. 14+3=17 siklus.

### Bab 10 — Hierarki memori dan cache

46. 16.
47. Offset 3, index 2 (empat bit berikutnya).
48. 2+0,1×40=6 ns.
49. Temporal: akses lokasi baru-baru ini cenderung diulang. Spatial: lokasi berdekatan cenderung diakses.
50. Beban bandwidth, buffering dan pola store menentukan hasil; kebijakan saja tidak menentukan performa.

### Bab 11 — Sistem dan komunikasi

51. Tidak, baca pertama dapat menghapus status.
52. 1000×8×10^-6=0,008=0,8%.
53. VPN 0x17, offset 0xAB, PA 0x4AB setelah izin sah.
54. Baca/tulis terpisah dapat lost update; RMW membuat perubahan indivisibel sesuai kontrak.
55. Completion sah, transfer kepemilikan dan sinkronisasi/mapping sesuai platform.

### Bab 12 — Integrasi MM8

56. 4×5/2=10.
57. 11+8×4=43.
58. Fault sebelum perubahan arsitektural.
59. HALT adalah instruksi sah; budget habis adalah batas pengujian, bukan HALT arsitektur.
60. Seluruh input byte untuk program tertentu pada model; tidak seluruh program, hardware timing atau semua implementasi.

## Solusi kasus integrasi

### Kasus A — Sinyal menuju penghitung

1. Margin low=0,7−0,4=0,3 V; high=1,6−1,3=0,3 V.
2. E=0: Q'=Q. E=1: Q'=(Q+1) mod 16, dapat memakai adder dan mux.
3. 15,0,0,1. Pada edge ketiga Q tetap.
4. Trace membuktikan contoh logis; timing memeriksa jendela setup/hold dan critical path; hardware menguji realisasi dalam kondisi tertentu.

### Kasus B — CPU, pipeline dan memori

1. 5+40−1=44 siklus.
2. 44+5+2×3=55; CPI=55/40=1,375.
3. 55×2=110 ns.
4. Miss harapan 12/4=3; tambahan 30; total 85 siklus atau 170 ns pada clock yang sama. Ini nilai harapan, bukan setiap trace.

### Kasus C — I/O dan translasi

1. 8192/(256×10^6) detik=32 µs; total 41 µs.
2. CPU siapkan/mapping → device-owned setelah publish dengan ordering → completion + sync → CPU-owned → unmap/reuse sesuai kontrak.
3. VPN 2, offset AE1, PA 0x8AE1. VA belum tentu DMA address, gunakan mapping sesuai platform.
4. Jangan reuse sampai transfer kepemilikan sah. Uji completion tertunda, data buffer asli tidak berubah oleh CPU, dan tidak ada dua completion/ownership simultan.

### Kasus D — MM8 dan validasi menyeluruh

1. Output 6×7/2=21; 11+8×6=59 langkah; RAM00=0, RAM01=21.
2. Output 0; pada branch terakhir A=0 dan target 1E melewati LDA 01. Trace pertama berbeda di PC setelah JZ.
3. 01 FE 02 FF 07 00 (LDA FE, STA FF, HALT). Tiga langkah, output tunggal sama input.
4. Contoh image 02 FE (tulis input) dan 01 FF (baca output). Jalankan step, pastikan gagal dan PC/A/log/RAM/steps sama sebelum dan sesudah.

## Rubrik penguasaan

Bagian I: 60 soal × 2 poin = 120 poin (1 aturan/konsep, 1 jawaban tepat disertai alasan). Bagian II: 16 subsoal × 5 poin = 80 poin (2 model/kontrak, 2 langkah/hitungan/trace, 1 kesimpulan dan batas). Total 200 poin.

Target penguasaan: minimal 160/200, minimal 7/10 pada tiap kelompok dasar, dan minimal 14/20 pada tiap kasus integrasi. Jika salah satu syarat belum tercapai, ulangi bab terkait, jelaskan kesalahan dan kerjakan kembali kasus tanpa melihat solusi. Ini rubrik belajar mandiri, bukan sertifikasi profesional atau klaim kompetensi hardware nyata.

## Kredit dan batas sumber

- K30 Nand2Tetris, [Project 4 — Machine Language Programming](https://www.nand2tetris.org/project04) (machine-level program, emulator, I/O) dan [Project 5 — Computer Architecture](https://www.nand2tetris.org/project05) (CPU/Memory/Computer, unit test dan program integrasi). Model MM8, image ROM, trace, tes dan asesmen ditulis mandiri, tidak memakai kode Hack.
- K29 MIT 6.004, [Sequential Logic](https://computationstructures.org/lectures/sequential/sequential.html), [Devices and Interrupts](https://computationstructures.org/lectures/interrupts/interrupts.html), [Virtual Memory](https://computationstructures.org/lectures/vm/vm.html); bab-bab sebelumnya menjadi dasar asesmen domain ini.
- K19 [RISC-V 20240411 RV32I](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), spesifikasi primer untuk perbandingan batas ISA; MM8 tidak kompatibel dengan RISC-V.

Validasi model dilakukan dalam JavaScript V8 yang tersedia: seluruh 256 pilihan input, enam fault dan dua properti wrap/HALT. Perintah reproduksi diberikan; tidak ada klaim versi Node tertentu, implementasi RTL/FPGA, hasil timing, atau pengukuran perangkat nyata. Cakupan materi dan kunci bukan pengganti pembuktian hardware.
