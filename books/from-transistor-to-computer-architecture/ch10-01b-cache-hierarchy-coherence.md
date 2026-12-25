# Bab 10.1 B — Hierarki cache, layout dan coherence

## TCA10.06 — AMAT dan multilevel cache

**AMAT** (average memory access time) adalah rata-rata biaya akses pada model memori tertentu. Jika h adalah waktu lookup, m adalah fraksi miss dan P adalah penalti tambahan pada miss, model serial sederhana memberi

```math
AMAT=h+mP.
```

Buktinya: hit memakan h dan miss h+P. Ekspektasi berbobot $(1-m)h+m(h+P)$ menyederhana menjadi rumus tersebut. Jika miss total sudah mencakup hit time, jangan menambahkannya dua kali.

Contoh h=2 siklus, m=0.05 dan P=60 siklus memberi AMAT=5 siklus. Ini hasil model, bukan pengukuran CPU fisik.

### Dua level

Setiap L1 miss diserahkan ke L2 dalam model sederhana. Jika L2 hit time h2, miss rate lokal m2 dan penalti memori tambahan Pm:

```math
AMAT=h_1+m_1(h_2+m_2P_m).
```

Rumus berasal dari ekspektasi bersyarat. Miss rate lokal L2 memakai jumlah akses yang sampai ke L2 sebagai pembagi. Miss rate global sampai memori adalah $m_1m_2$. Kita tidak mengasumsikan independensi kejadian L1/L2, karena m2 memang peluang bersyarat atas L1 miss.

Contoh 1000 demand load: 80 L1 miss; 20 dari 80 juga miss di L2. Jadi m1=0.08, m2=0.25, global memory miss=0.02. Jika h1=1, h2=10, Pm=100 siklus, AMAT=3.8 siklus.

Pada write-back, korban dirty dapat menambah biaya. Jika penalti refill R, fraksi korban dirty pada miss d, dan writeback tambahan W tanpa overlap, P=R+dW. Tambahkan hanya bila biaya itu belum termasuk penalti lain.

AMAT bukan CPI. Instruksi lain mungkin dapat maju selama cache miss. **Blocking** cache menahan akses baru selama permintaan sebelumnya belum selesai pada model sederhana. **Non-blocking** cache dapat menampung beberapa permintaan outstanding. Dua sistem dengan AMAT sama dapat memiliki throughput program berbeda karena kemampuan overlap.

## TCA10.07 — Data layout, stride, blocking dan false sharing

**Data layout** adalah aturan posisi objek di memori. **Stride** adalah jarak byte antar alamat berturut-turut dalam pola akses. Kata stride dalam bahasa Inggris juga berarti panjang langkah.

Misalkan array 64 elemen 4 byte dengan base aligned, line 64 byte. Baca semua elemen berurutan. Ada empat line berbeda; jika cache mampu menahan semuanya dan awal kosong, empat compulsory miss dan 60 hit. Jika stride 64 byte dan setiap line dibaca satu elemen 4 byte, hanya 6.25 persen isi line digunakan dalam satu kali kunjungan. Ini bukan angka bandwidth perangkat yang sesungguhnya.

**AoS** (array of structures) menempatkan field satu objek berdekatan, sedangkan **SoA** (structure of arrays) menyimpan field sejenis dari banyak objek berdekatan. Ambil delapan record, masing-masing 16 byte tanpa padding, empat field 4 byte. Jika hanya field awal dari tiap record yang dibaca, layout AoS menyentuh dua line 64 byte; SoA untuk delapan field itu hanya memerlukan 32 byte dalam satu line jika aligned. Tetapi jika seluruh field tiap record selalu dipakai, AoS dapat memberikan locality baik. Ukuran, alignment, padding dan workload harus dinyatakan.

### Blocking

Blocking atau tiling membagi pekerjaan besar menjadi bagian kecil untuk mempertahankan working set aktif di cache. Ambil matriks row-major 8×8, setiap elemen 4 byte, base aligned, line16 byte, FA empat line LRU.

Urutan baris menyentuh 16 line berbeda; setiap line dibaca empat kali berturut-turut. Hasil: 16 miss, 48 hit.

Urutan kolom menyentuh delapan line per kolom. Kapasitas hanya empat line. Antara dua penggunaan line yang sama pada kolom berdampingan terdapat tujuh line lain; line tersebut telah terusir. Pada konfigurasi ini semua 64 akses miss.

Gunakan tile 4×4 dan baca dalam urutan kolom di setiap tile. Setiap tile menyentuh empat line (satu dari tiap baris). Setelah empat miss awal, line dapat dipertahankan untuk reuse. Empat tile memberi 16 miss,48 hit.

Ukuran tile terbaik tergantung kapasitas, mapping, banyak array, register, compiler dan operasi. Mengubah urutan juga harus menjaga semantik yang dijanjikan. Pengelompokan ulang operasi floating-point, misalnya, dapat mengubah pembulatan.

### False sharing

False sharing muncul ketika beberapa core mengakses objek logis berbeda tetapi objek itu berbagi cache line. Coherence bekerja pada granularitas line dalam model kita. Dua counter pada offset 0 dan 8 dalam line64, ditulis core yang berbeda, dapat menyebabkan kepemilikan line berpindah bolak-balik walaupun field yang satu tidak mengubah field lainnya.

Pemisahan counter pada line terpisah dengan alignment sesuai dapat mengurangi perpindahan tersebut tetapi menambah footprint. False sharing bukan bukti data race: dua thread dapat mengakses objek berbeda dengan sah tetapi lambat. Sebaliknya, memindah objek ke line berbeda tidak menyelesaikan data race pada lokasi yang sama.

## TCA10.08 — Coherence MESI sebagai model dan consistency

**Cache coherence** adalah aturan untuk mempertahankan keterpaduan salinan suatu lokasi/line antar cache. Kita gunakan model dua core, satu line, transaksi bus serial, write-back dan invalidasi.

**MESI** berasal dari nama empat keadaan stabil:

- M (Modified): salinan ini pemilik valid satu-satunya; nilai mungkin lebih baru dari tingkat bawah.
- E (Exclusive): salinan valid satu-satunya dan bersih.
- S (Shared): salinan bersih dapat dimiliki beberapa core.
- I (Invalid): tidak mempunyai salinan valid.

Jika satu core M atau E, core lain harus I pada line sama. Jika beberapa core memiliki salinan valid, semuanya S dengan data yang sama. Jika M ada, nilai pada tingkat bawah dapat stale.

Aturan dalam model:

1. Read miss I tanpa salinan peer: ambil dari bawah, masuk E. Jika peer E/S, keduanya S. Jika peer M, pemilik memasok data terbaru dan memperbarui bawah pada model ini; keduanya S.
2. Read hit M/E/S tidak mengubah keadaan.
3. Write pada E/M membuat atau mempertahankan M tanpa invalidasi peer.
4. Write pada S/I memperoleh ownership sebelum perubahan. Peer menjadi I; bila peer sebelumnya M, data terbaru harus ditransfer untuk menjaga byte lain. Read-for-ownership/upgrade adalah mekanisme pengadaan izin ini.
5. Eviction M memerlukan writeback atau transfer yang menjaga data. Line bersih dapat diganti tanpa penulisan balik sesuai kontrak.

Trace x awal 0:

| Tindakan | Core A | Core B | Nilai terbaru |
|---|---|---|---|
| Awal | I | I | bawah 0 |
| A baca | E | I | 0 |
| B baca | S | S | 0 |
| A tulis 7 | M | I | A:7 |
| B baca | S | S | A,B:7 dan bawah 7 |
| B tulis 9 | I | M | B:9 |
| B evict | I | I | bawah 9 |

Pada B membaca setelah A M, mengambil langsung dari bawah tanpa pemilik M akan membaca nilai lama. Implementasi aktual dapat mempunyai state transien, queue, acknowledgement, retry, directory dan varian protokol. Tabel serial ini bukan implementasi seluruh perlombaan transaksi.

### Coherence dibandingkan consistency

**Memory consistency model** menetapkan nilai load yang boleh diamati berdasarkan operasi memori. Sequential consistency (SC) mengharuskan ada satu urutan total operasi yang sesuai urutan program tiap hart dan setiap load membaca nilai yang cocok dalam urutan itu.

Coherence per lokasi tidak sendiri menjamin SC antar alamat. Contoh *store buffering*, x=y=0:

```text
Hart 0: write x=1; read y -> r0
Hart 1: write y=1; read x -> r1
```

Pada SC, r0=r1=0 mustahil. Read y=0 harus mendahului write y. Read x=0 harus mendahului write x. Tambahkan syarat write x sebelum read y serta write y sebelum read x dari urutan program. Terbentuk siklus.

Dalam model lemah dengan store buffer, kedua store dapat tertunda sebelum terlihat oleh peer, sementara read alamat lain maju. Kedua read dapat melihat 0, dan coherence per lokasi tetap dapat dipenuhi saat store akhirnya dipublikasikan.

RISC-V memakai RVWMO (RISC-V Weak Memory Ordering). Urutan yang diamati hart lain dapat berbeda dari seluruh urutan program, sesuai aturan preserved program order dan nilai load. Sinkronisasi eksplisit dapat diperlukan.

Instruksi FENCE menetapkan ordering predecessor terhadap successor untuk kelas operasi tertentu. R/W mengacu pada memory read/write; I/O pada device input/output sesuai execution environment. FENCE RW,RW adalah fence luas untuk akses memori biasa; FENCE.TSO berbeda karena tidak memaksa ordering store biasa sebelum load biasa pada kasus tertentu.

Dalam litmus sebelumnya, fence W,R pada kedua hart menegakkan store sebelumnya mendahului read berikutnya. Hasil dua nol akan bertentangan dengan ordering ini. Pernyataan tersebut berlaku pada model akses memori biasa dengan syarat ISA yang dipenuhi, bukan resep untuk program bahasa tingkat tinggi yang mengalami data race.

Fence bukan sinonim flush seluruh cache. Kontrak ISA mengenai observasi urutan, tidak menentukan bahwa setiap cache line harus dikosongkan atau setiap bit harus segera persisten ke penyimpanan.

## TCA10.09 — Prefetch, TLB dan batas performance counters

**Prefetch** mengambil data sebelum demand, berdasarkan prediksi atau petunjuk software. Ia berguna jika data tersedia tepat sebelum dipakai, dapat merugikan jika menghabiskan bandwidth, mengusir line berguna atau terlambat.

Pisahkan coverage (fraksi baseline demand miss yang dihindari), accuracy (fraksi prefetch berguna) dan timeliness (apakah data tiba tepat waktu). Contoh 100 demand dengan 20 miss baseline. Enam belas prefetch dikirim, 12 menghindari miss, dua berguna tetapi terlambat, dua tidak digunakan. Tanpa pollution tambahan, miss baru delapan. Coverage 12/20=60 persen, accuracy menurut definisi yang memasukkan hasil terlambat adalah 14/16=87.5 persen. Definisi harus dinyatakan, dan angka accuracy tidak otomatis menjamin speedup.

**TLB** (translation lookaside buffer) adalah cache terjemahan alamat, bukan cache data. Virtual page number (VPN) dipetakan ke physical page number (PPN); offset tetap sama jika ukuran halaman yang dipetakan sama.

Untuk page 4096 byte, offset 12 bit. VA 0x1234 memiliki VPN1 dan offset0x234. Jika VPN1→PPN7 sah dan izin cocok, PA 0x7234.

TLB hit berarti mapping tersedia. TLB miss memerlukan pemeriksaan struktur page table, bukan otomatis page fault. Page fault terkait mapping/izin yang gagal dalam mekanisme yang ditetapkan; detail penanganan OS dibahas kemudian.

TLB **reach** adalah cakupan byte virtual maksimum dari mapping tersimpan dalam model sederhana. 32 entry × 4 KiB=128 KiB. Hit rate juga tergantung halaman yang disentuh, conflict, reuse, page size dan context. Reach bukan kapasitas cache data.

Pada context switch, VPN sama dapat menunjuk PPN berbeda. TLB menggunakan ASID/context identifier atau invalidasi sesuai aturan. Perubahan mapping memerlukan penanganan terjemahan lama. Fence ordering biasa tidak identik dengan invalidasi TLB.

**Performance counter** menghitung kejadian mesin tertentu. RISC-V Zicntr opsional menyediakan CYCLE, TIME dan INSTRET; Zihpm menyediakan counter tambahan dengan event bergantung platform. Akses bisa dibatasi execution environment. Pada RV32, pembacaan counter lebar 64 bit memerlukan penanganan high/low yang konsisten.

Contoh hipotetis: delta cycle=10 juta dan delta instret=8 juta pada scope/interval sama. CPI=1.25. Jika demand load miss=100 ribu dan demand load access=2 juta dengan definisi konsisten, miss rate load=5 persen. Membagi load miss dengan seluruh retired instruction bukan load miss rate, melainkan miss per instruksi.

Hati-hati terhadap definisi event (access speculative, request yang digabung, refill atau retired), multiplexing, privilege, migration thread, interrupt, overflow, warmup dan noise. Tidak semua event tersedia pada setiap platform; satu counter tidak membuktikan sebab bottleneck.

## Latihan berjenjang

**1.** Hit time 2 siklus, miss rate 0.1, penalti tambah 40. Cari AMAT.

**2.** Hit time 3 ns, miss total 53 ns, miss rate 0.04. Cari AMAT.

**3.** h1=1,h2=8,Pm=80,m1=0.1,m2=0.25. Cari AMAT.

**4.** Pada 3, cari fraksi global sampai memori.

**5.** 1000 akses, 120 L1 miss, 30 dari 120 miss di L2. Cari kedua miss rate lokal dan miss global.

**6.** Hit time 1, m=0.2, penalti refill 20, seperempat korban dirty dengan writeback tambah 8. Cari AMAT tanpa overlap.

**7.** Jika hit rate dan hit time keduanya meningkat, apakah AMAT pasti turun?

**8.** Memori dasar 100 siklus, cache hit time 4, miss penalty tambahan 100. Berapa hit rate minimum agar cache tidak memperburuk AMAT?

**9.** Apa beda miss rate L2 lokal dan global?

**10.** Mengapa AMAT tidak langsung sama dengan CPI?

**11.** Array 128 elemen 4 byte, base aligned, line64. Berapa line?

**12.** Pada 11, cache cukup, baca berurutan sekali. Berapa hit/miss?

**13.** Stride64, tiap akses memakai 8 byte per line. Persentase penggunaan byte?

**14.** AoS record32 byte, delapan record aligned, hanya field awal 4-byte dibaca. Berapa line64 disentuh?

**15.** Pada 14, field yang dibaca dibuat SoA berdekatan aligned. Berapa line64?

**16.** Apakah SoA selalu lebih baik untuk semua workload?

**17.** Matriks 8×8 contoh di atas: mengapa semua akses kolom miss pada FA4 line?

**18.** Pada 17, berapa miss urutan baris?

**19.** Pada tile4×4, mengapa working set sesuai empat line?

**20.** Dua counter berbeda pada line sama, ditulis dua core. Apa fenomenanya?

**21.** Apakah false sharing membutuhkan penulisan ke variabel yang sama?

**22.** Apakah padding mengatasi race pada objek yang sama?

**23.** MESI dua core, line belum dimuat. State awal?

**24.** A baca dari keadaan awal. State A,B?

**25.** Pada 24, B baca. State?

**26.** Pada 25, A tulis. State?

**27.** Pada 26, B baca. State dan sumber nilai terbaru?

**28.** A E, B I. A tulis. State baru?

**29.** A M. Apakah nilai bawah pasti mutakhir?

**30.** Apa kewajiban ketika cache mengusir line M?

**31.** Bolehkah kedua core berada M pada line sama?

**32.** Bedakan coherence dan consistency.

**33.** Dalam litmus store buffering, apakah r0=r1=0 sah pada SC?

**34.** Apakah coherence sendiri menjamin SC?

**35.** Apa kontrak FENCE RW,RW?

**36.** Apakah fence berarti setiap line cache harus dikosongkan?

**37.** Page4 KiB, VA0x2ABC. Cari VPN,offset.

**38.** Pada 37, VPN memetakan ke PPN9. Cari PA.

**39.** Apakah TLB miss pasti page fault?

**40.** Delta cycle4 juta, instret5 juta dalam interval yang sah. Cari CPI dan IPC.

## Kunci latihan

**1.** $2+0.1(40)=6$ siklus.

**2.** Penalti ekstra 50; AMAT $3+0.04(50)=5$ ns.

**3.** $1+0.1(8+0.25(80))=3.8$.

**4.** 0.025.

**5.** m1=0.12, m2=30/120=0.25, global 0.03.

**6.** $1+0.2(20+0.25(8))=5.4$.

**7.** Tidak; penghematan penalti miss perlu melampaui kenaikan lookup.

**8.** $4+(1-r)100\leq100$, sehingga r≥0.04.

**9.** Lokal pembagi adalah request ke L2, global pembagi request demand awal.

**10.** Instruksi lain dapat overlap, tidak semua instruksi melakukan akses data, dan cache bisa non-blocking.

**11.** 8.

**12.** 8 miss,120 hit.

**13.** 12.5 persen.

**14.** Empat line; dua record per line.

**15.** Satu line, jika base aligned; total 32 byte.

**16.** Tidak. AoS mungkin cocok jika semua field satu objek dipakai bersama.

**17.** Delapan line berbeda disentuh per kolom, kapasitas hanya empat. Reuse berikut terjadi setelah line terusir.

**18.** 16.

**19.** Empat baris tile, tiap baris memakai tepat satu line.

**20.** False sharing.

**21.** Tidak; objek berbeda dalam line sama sudah cukup.

**22.** Tidak; perlu sinkronisasi semantik pada objek bersama.

**23.** I,I.

**24.** E,I.

**25.** S,S.

**26.** M,I.

**27.** S,S. A memasok nilai M terbaru dan bawah diperbarui dalam model ini.

**28.** M,I.

**29.** Tidak.

**30.** Menjaga nilai terbaru melalui writeback atau transfer sebelum salinan M hilang.

**31.** Tidak.

**32.** Coherence berurusan dengan versi/keterlihatan per lokasi, consistency dengan aturan observasi operasi, termasuk lintas lokasi.

**33.** Tidak, kendala SC menimbulkan siklus.

**34.** Tidak, memory ordering antar lokasi bisa lemah.

**35.** Menegakkan ordering read/write predecessor sebelum read/write successor sesuai RVWMO untuk memory biasa.

**36.** Tidak, kontraknya ordering, bukan mekanisme flush tertentu.

**37.** VPN2, offset0xABC.

**38.** 0x9ABC.

**39.** Tidak; page walk dapat menemukan mapping sah.

**40.** CPI0.8, IPC1.25.

## Evaluasi mandiri

**E1.** L1 h=2,m=0.05; L2 h=12,m lokal=0.2; memori tambah150 siklus. Cari AMAT dan fraksi global ke memori.

**E2.** Cache A hit1, miss rate0.1, miss penalty60. Cache B hit3, miss rate0.05, miss penalty60. Bandingkan AMAT dan jelaskan batas kesimpulan.

**E3.** 16 record16 byte aligned, field4 byte awal saja dibaca. Dengan line64, cari line AoS dan SoA. Sebutkan batasan hasil.

**E4.** Jelaskan mengapa matriks 8×8 row-major, line16 dan cache FA4 line menghasilkan 16 miss baris,64 miss kolom dan16 miss tile4×4 dengan baca kolom di tiap tile.

**E5.** MESI I,I, data awal2. A baca,A tulis5,B baca,B tulis6,A baca,B evict. Tulis state dan data terbaru setiap langkah.

**E6.** Jelaskan mengapa coherence satu alamat tidak menjamin SC lintas dua alamat. Gunakan store buffering.

**E7.** Awal x=y=0. Hart0 write x=1,FENCE W,R,read y; hart1 write y=1,FENCE W,R,read x. Mengapa dua read nol bertentangan dengan kendala ordering memory biasa?

**E8.** Prefetch30 request,18 menghindari demand miss,4 dipakai terlambat,8 tak digunakan. Baseline60 miss, tidak ada pollution. Hitung coverage, accuracy termasuk terlambat, miss baru.

**E9.** TLB64 entry page4 KiB. Hitung reach dan beri dua alasan mengapa hit rate tidak ditentukan reach saja.

**E10.** Demand load access1 juta, demand load miss25 ribu, cycle5 juta, instret4 juta pada scope sama. Cari load miss rate/CPI dan dua syarat sebelum menyatakan cache bottleneck.

## Pembahasan evaluasi

**E1.** $2+0.05(12+0.2(150))=4.1$ siklus. Miss global $0.05(0.2)=0.01$.

**E2.** A=1+6=7, B=3+3=6 siklus. AMAT B lebih rendah dalam model serial; throughput CPU juga tergantung overlap, jumlah operasi memori dan komponen lain.

**E3.** AoS field awal pada offset0,16,...,240 menyentuh empat line. SoA 16×4=64 byte aligned menyentuh satu line. Hasil berlaku pada pembacaan field awal dengan alignment dan layout yang dinyatakan, bukan semua pola akses.

**E4.** Satu baris dua line, total16 line. Empat akses tiap line berurutan sehingga satu miss/tiga hit. Urutan kolom menyentuh delapan line; sebelum reuse suatu line ada tujuh line lain, cache FA4 LRU telah mengusirnya. Tile4×4 memakai empat line, dipertahankan selama empat kolom tiap tile; empat miss per tile dari empat tile.

**E5.** I,I bawah2 → E,I nilai2 → M,I A:5 → S,S nilai5 dan bawah5 → I,M B:6 → S,S nilai6 dan bawah6 → S,I bawah6 serta A:6. S tidak memaksa harus ada dua salinan, sehingga A dapat tetap S sesudah B evict.

**E6.** Coherence per alamat dapat dipenuhi walau store tertunda sampai setelah read alamat lain. Store buffering dapat menghasilkan kedua read nol di model lemah; pada SC read nol masing-masing harus mendahului store peer, yang bersama program order menciptakan siklus.

**E7.** Fence W,R membuat store tiap hart mendahului read sesudahnya. Kedua read nol membutuhkan masing-masing read mendahului store peer yang menulis1. Kendala gabungan membentuk siklus, sehingga hasil tersebut dilarang pada akses biasa sesuai syarat model.

**E8.** Coverage18/60=30 persen. Accuracy22/30=11/15. Miss baru60−18=42 tanpa pollution.

**E9.** 256 KiB. Hit rate juga bergantung pola halaman/reuse, mapping set, kebijakan replacement, context dan page size yang dipakai.

**E10.** Miss rate25000/1000000=2.5 persen. CPI5/4=1.25. Periksa definisi event (demand/spekulatif, refill/miss), hubungan biaya miss dan total runtime, workload, serta overlap stall. Counter tidak sendiri membuktikan penyebab bottleneck.

## Pemeriksaan model yang dapat direproduksi

Kode berikut menelusuri cache FA LRU empat line, B=16 byte. Matriks 8×8, elemen4 byte dan base nol aligned. Tanpa prefetch, coherence, store atau timing.

```javascript
function countMiss(addresses, B=16, ways=4) {
  let lru = [], miss = 0;
  for (const a of addresses) {
    const b = Math.floor(a/B), pos = lru.indexOf(b);
    if (pos === -1) {
      miss++;
      if (lru.length === ways) lru.shift();
    } else lru.splice(pos,1);
    lru.push(b);
  }
  return miss;
}
const a = (r,c) => 4*(8*r+c);
let row=[], col=[], tile=[];
for(let r=0;r<8;r++) for(let c=0;c<8;c++) row.push(a(r,c));
for(let c=0;c<8;c++) for(let r=0;r<8;r++) col.push(a(r,c));
for(let rr=0;rr<8;rr+=4) for(let cc=0;cc<8;cc+=4)
  for(let c=cc;c<cc+4;c++) for(let r=rr;r<rr+4;r++)
    tile.push(a(r,c));
console.log([row,col,tile].map(x=>countMiss(x)));
```

Keluaran model [16,64,16] cocok dengan E4. Ini verifikasi trace abstrak, bukan benchmark perangkat nyata.

## Sumber

- K29 Chris Terman, MIT 6.004 Spring 2017, [14.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/) untuk AMAT/hierarki/locality; [16.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/) untuk TLB, page map dan context; [21.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c21/c21s1/) untuk shared memory, MESI dan ordering. Contoh SC dalam sumber menggunakan aksi transaksi berurutan; tidak disimpulkan coherence saja menjamin SC.
- K19 RISC-V Unprivileged ISA 20240411 [RV32I §1.7 Memory Ordering Instructions](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), [RVWMO Ch16](https://docs.riscv.org/reference/isa/v20240411/unpriv/rvwmo.html), [Zicntr/Zihpm §§7.1–7.2](https://docs.riscv.org/reference/isa/v20240411/unpriv/counters.html) untuk fence, ordering dan counter opsional. Bab ini tidak menggantikan aturan formal seluruh ISA atau memory model bahasa pemrograman.
- Data layout, stride, blocking, false sharing dan soal merupakan contoh orisinal dari granularitas line, locality dan model coherence. Detail virtual memory, trap, atomics dan concurrency disampaikan sesuai bab masing-masing. Tidak ada klaim implementasi atau pengukuran perangkat fisik.
