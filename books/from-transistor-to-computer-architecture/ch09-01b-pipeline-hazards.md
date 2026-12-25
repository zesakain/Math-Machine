# Bab 9.1 B — Stall, prediksi, retirement dan batas kinerja

## TCA09.06 — Load-use hazard, stall dan bubble

Pada pipeline sebelumnya, hasil ALU tersedia pada akhir EX. Namun load membutuhkan data memory pada akhir MEM. Perbedaan satu tahap ini menyebabkan **load-use hazard**, ketika instruksi berikutnya memakai hasil load terlalu cepat.

Pertimbangkan:

```text
I1: LW  x5, 0(x1)
I2: ADD x6, x5, x2
I3: XOR x7, x3, x4
```

Dalam model lima tahap kita, I1 berada pada EX siklus 3, MEM siklus 4 dan WB siklus 5. Jika I2 maju biasa, ia akan membutuhkan x5 pada EX siklus 4, sebelum load selesai. Forwarding tidak memiliki nilai yang benar pada awal siklus itu.

**Stall** adalah penahanan kemajuan suatu tahap. **Bubble** adalah slot tidak valid yang masuk ke tahap berikutnya agar instruksi yang lebih tua tetap dapat maju. Pada saat interlock mendeteksi load di EX dan konsumen di ID, tahan PC serta IF/ID dan masukkan bubble ke EX pada siklus 4. Setelah data tersedia, I2 boleh maju ke EX pada siklus 5.

| Siklus | IF | ID | EX | MEM | WB |
|---|---|---|---|---|---|
| 1 | I1 | — | — | — | — |
| 2 | I2 | I1 | — | — | — |
| 3 | I3 | I2 | I1 | — | — |
| 4 | I3 tertahan | I2 | — | I1 | — |
| 5 | — | I3 | I2 | — | I1 |
| 6 | — | — | I3 | I2 | — |
| 7 | — | — | — | I3 | I2 |
| 8 | — | — | — | — | I3 |

Kolom IF siklus 4 menunjukkan slot front-end ditahan, bukan I3 diambil dan diterbitkan kedua kali. Satu bubble menyebabkan instruksi terakhir selesai pada akhir siklus 8, bukan 7.

Dalam Beta pada K29, operand dibutuhkan pada tahap RF dan data load baru tersedia di WB, sehingga contoh load-use sumber memasukkan dua bubble meskipun punya bypass penuh. Jangan menempel angka "satu stall" atau "dua stall" ke semua arsitektur: ketersediaan nilai dan lokasi pemakaian menentukan jawabannya.

Jika load terlewat cache, hasil bisa lebih lambat daripada akhir MEM nominal. Interlock harus memakai kondisi data benar-benar siap, bukan sekadar menghitung satu siklus. Model cache miss, non-blocking cache dan penjadwalan lebih lanjut berbeda.

Compiler dapat menyusun ulang:

```text
LW  x5, 0(x1)
XOR x7, x3, x4
ADD x6, x5, x2
```

Instruksi XOR independen mengisi slot yang semula bubble, sehingga ADD memakai hasil load pada waktunya. Namun perpindahan instruksi hanya sah jika dependensi register, memori, kontrol dan semantik exception yang relevan tetap terjaga. Compiler tidak boleh memindahkan sembarang load/store hanya agar tabel pipeline tampak bagus.

## TCA09.07 — Control hazard, flush dan branch prediction

**Control hazard** muncul ketika fetch berikutnya bergantung pada keputusan instruksi kontrol, seperti cabang. Jika keputusan belum diketahui, fetch dapat menunggu atau menebak.

Dalam model RV32I tanpa instruksi compressed, PC berikutnya secara sekuensial adalah PC+4. Untuk cabang, PC target bergantung pada kondisi dan offset. Kita asumsikan keputusan cabang muncul di akhir EX.

**Branch prediction** adalah prediksi jalur program sebelum keputusan nyata tersedia. Prediksi "selalu tidak diambil" (always not taken) melanjutkan PC+4. Jika cabang tidak diambil, tidak ada instruksi yang perlu dibatalkan. Jika diambil, dua instruksi yang lebih muda berada di ID dan IF ketika cabang menyelesaikan EX.

**Flush** adalah membatalkan slot yang salah jalur dengan menghapus valid dan semua izin efek yang terkait. Fetch dialihkan ke target pada siklus setelah keputusan. Jangan menghapus instruksi yang lebih tua dan benar.

Contoh branch B di IF siklus 1, kandidat salah W1 dan W2 di IF siklus 2 dan 3. Ketika B selesai EX siklus 3 dan memutuskan taken, W1/W2 dibatalkan. Target T di IF siklus 4 dan selesai WB siklus 8. Jika prediksi benar dan target telah difetch siklus 2, target selesai siklus 6. Selisih dua siklus pada model ini.

Prediktor arah dan prediktor target adalah pertanyaan berbeda: bahkan mengetahui taken belum cukup jika alamat target belum siap. Implementasi aktual dapat memakai sejarah cabang, tabel target, atau struktur lain.

Prediktor dua-bit abstrak memiliki empat keadaan saturating 0,1,2,3: prediksi taken pada 2,3; not taken pada 0,1; outcome taken menaikkan counter hingga maksimum 3, not taken menurunkannya hingga minimum 0.

Mulai state 1 dan outcome T,T,N,T,N,N. Prediksi dan update:

| Outcome | State sebelum | Prediksi | Benar? | State sesudah |
|---|---|---|---|---|
| T | 1 | N | Tidak | 2 |
| T | 2 | T | Ya | 3 |
| N | 3 | T | Tidak | 2 |
| T | 2 | T | Ya | 3 |
| N | 3 | T | Tidak | 2 |
| N | 2 | T | Tidak | 1 |

Empat salah dari enam outcome. Ini bukan klaim bahwa prediktor dua-bit selalu buruk; urutan outcome dan state awal menentukan hasil.

Prediksi spekulatif boleh mengubah keadaan internal, termasuk metadata cache tertentu, walaupun efek arsitektural instruksi salah jalur dibatalkan. Karena itu pernyataan "flush mengembalikan seluruh keadaan fisik persis sama" terlalu kuat. Kita hanya menjamin efek arsitektural sesuai kontrak; efek mikroarsitektural merupakan isu tersendiri.

## TCA09.08 — Precise architectural effects dan exception boundary

**Exception** adalah kejadian yang mengganggu pelaksanaan normal instruksi, misalnya instruction encoding yang tidak sah atau akses memori yang harus ditolak. **Interrupt** biasanya berasal dari peristiwa asinkron eksternal. Detail trap, penyebab dan alamat kembali ditentukan ISA serta execution environment.

Precise exception berarti arsitektur menyajikan titik program yang konsisten. Dalam model fault sebelum instruksi selesai, efek semua instruksi yang lebih tua telah diterapkan, sedangkan instruksi penyebab fault dan semua instruksi yang lebih muda belum memiliki efek arsitektural yang dilarang. Handler menerima informasi penyebab serta lokasi sesuai ISA.

Contoh urutan:

```text
I1: ADD ...   (benar)
I2: LW  ...   (fault ketika akses alamat)
I3: ADD ...   (benar secara encoding)
I4: SW  ...   (muda)
```

Jika I2 fault, I1 harus menyelesaikan efeknya. I2 tidak boleh menulis hasil load yang tidak sah. I3 dan I4 salah karena secara urutan tidak seharusnya selesai sebelum trap; valid mereka dibatalkan.

Jika I3 lebih dulu mendeteksi illegal instruction sementara I2 masih belum menyelesaikan akses, trap I3 belum boleh diumumkan secara irrevocable. Jika kemudian I2 fault, I2 memiliki prioritas karena lebih tua. Jika I2 ternyata sukses, I3 menjadi fault tertua yang relevan.

Pada pipeline in-order, tahap yang lebih jauh biasanya berisi instruksi lebih tua, tetapi prioritas harus ditentukan oleh usia instruksi hidup, bukan sekadar nomor tahap jika terdapat mekanisme yang berbeda. Store tidak boleh menulis perangkat/memori secara irrevocable jika ada fault instruksi yang lebih tua belum terselesaikan. Untuk model sederhana, kita mengasumsikan pengecekan sebelumnya selesai dan izin store diaktifkan hanya jika aman; rancangan kompleks bisa memakai store queue dan commit.

Untuk interrupt, pilih batas yang sah menurut mesin dan ISA: selesaikan prefix instruksi yang lebih tua, jangan mengumumkan hasil dari instruksi yang belum diizinkan. Tidak semua kejadian memiliki semantics fault yang sama. Sebagai contoh, pembagian nol pada ekstensi integer M RISC-V memiliki hasil yang ditentukan oleh ISA, bukan otomatis trap seperti contoh DIV pada Beta atau ISA lain.

Hindari klaim bahwa pipeline bergantung pada sistem exception tertentu. Satu implementasi dapat menggunakan trap-record atau transformasi mikro-operasi; arsitektur menentukan hasil yang terlihat, bukan bagaimana hardware mencapainya.

## TCA09.09 — Superscalar, out-of-order dan retirement

**Superscalar** adalah kemampuan mikroarsitektur menangani beberapa instruksi atau mikro-operasi dalam satu siklus, bukan jaminan semuanya selalu selesai bersamaan. Jika lebar retirement maksimum w instruksi arsitektural per siklus, batas ideal CPI untuk interval panjang adalah $1/w$.

**Out-of-order execution** mengizinkan instruksi lebih muda yang operandnya siap berjalan lebih dahulu dari instruksi lebih tua yang menunggu. Hal ini berbeda dari **out-of-order retirement**, yang tidak digunakan dalam model kita. Retirement atau commit berarti menjadikan hasil instruksi bagian dari urutan arsitektural yang sah.

Contoh:

```text
I1: LW  x5, 0(x1)   ; tertunda
I2: ADD x6, x5, x2   ; RAW dari I1
I3: XOR x8, x3, x4   ; independen
I4: ADD x9, x8, x7   ; RAW dari I3
```

I1 belum siap dan I2 harus menunggu. I3 dan I4 dapat dieksekusi oleh unit tersedia, jika tidak ada kendala lain. Hasil I3/I4 ditahan sampai instruksi ini dapat retire secara urut setelah I1 dan I2.

**Register renaming** memberi nama fisik unik bagi hasil penulisan baru. Misalkan:

```text
A: ADD x5, x1, x2
B: SUB x6, x5, x3
C: XOR x5, x7, x8
```

A menulis x5, B membaca x5, C menulis x5 lagi. Dengan renaming, A menghasilkan P10, B membaca P10 dan menghasilkan P11, C menghasilkan P12. Setelah C menjadi penulis arsitektural x5 terbaru, mapping aktif berubah ke P12. B tetap membaca P10 seperti semantik awal.

WAW pada A,C dan WAR pada B,C dapat dieliminasi dengan nama fisik berbeda. RAW A→B tetap ada: B membutuhkan P10 dari A. Nama fisik tidak menyulap nilai sebelum tersedia.

**Reorder buffer** (ROB) melacak hasil dan status penyelesaian menurut urutan program. Pada model umum, instruksi di head ROB yang siap dan bebas exception dapat retire; hasil instruksi lebih muda yang siap menunggu jika head belum siap. Akibatnya kapasitas ROB terbatas bisa habis dan menghambat dispatch.

Jika branch salah prediksi, mapping renaming dan antrean spekulatif perlu dipulihkan ke checkpoint yang benar (atau metode pemulihan ekuivalen), hasil lebih muda dinyatakan tidak valid. Jika head ROB fault, trap muncul pada batas yang tepat, bukan berdasarkan instruksi mana yang kebetulan selesai dahulu.

Memori membutuhkan aturan tambahan, karena alamat load atau store mungkin belum diketahui. Load yang melewati store sebelumnya hanya aman jika hubungan alamat, ordering ISA dan mekanisme pemulihan membenarkannya. Menyelesaikan operasi di luar urutan tidak berarti mempertahankan semua hasil dalam urutan memori yang bebas.

Istilah **ILP**, instruction-level parallelism, menyatakan paralelisme yang tersedia pada level instruksi. Dependensi RAW, konflik unit, miss memori, prediksi cabang, bandwidth fetch/retire dan kapasitas buffer membatasi ILP yang dapat dimanfaatkan. Lebar empat tidak berarti speedup empat pada semua program.

## TCA09.10 — Amdahl, CPI model dan batas benchmark

Dalam model aditif sederhana, CPI dapat diperkirakan dari CPI ideal ditambah siklus hilang per instruksi.

```math
CPI=CPI_{\rm ideal}+
f_{\rm load}p_{\rm use}S_{\rm load}+
f_{\rm br}p_{\rm mis}S_{\rm br}.
```

Di sini f_load adalah fraksi instruksi load, p_use fraksi load yang memicu load-use stall, S_load banyak siklus per kejadian. f_br adalah fraksi instruksi branch, p_mis probabilitas salah prediksi bersyarat pada branch, S_br penalti siklus per salah prediksi.

Misalkan CPI ideal 1, load 25%, 40% load memicu satu stall, branch 20%, 10% branch salah prediksi dengan tiga siklus penalti. Tambahan load 0.25×0.4×1=0.1, branch 0.2×0.1×3=0.06. CPI model 1.16.

Contoh ini mengasumsikan biaya tidak bertumpuk dan tidak saling menutupi, keadaan steady-state serta fill/drain diabaikan. Pada CPU kompleks, beberapa stall dapat overlap; menjumlahkannya tanpa memeriksa model dapat menghitung ganda biaya. Counter tertentu juga tidak langsung menyatakan jumlah stall yang akan hilang jika suatu fitur diperbaiki.

**Hukum Amdahl**, dari Gene Amdahl, membatasi keuntungan dari mempercepat hanya sebagian waktu baseline. Jika fraksi waktu a dipercepat faktor s, sisanya tidak berubah,

```math
S_{\rm total}=\frac1{(1-a)+a/s}.
```

Bukti: normalisasi waktu awal menjadi 1; bagian yang tidak berubah tetap 1−a, bagian yang dipercepat menjadi a/s. Total speedup adalah rasio 1 terhadap waktu baru.

Jika 30% waktu dihabiskan pada bagian yang dapat dipercepat tiga kali, total speedup $1/(0.7+0.1)=1.25$. Bahkan jika bagian itu instan, batas speedup $1/(1-a)=10/7$. Fraksi a harus diukur terhadap waktu awal untuk workload tertentu, bukan langsung fraksi instruksi kecuali waktu per instruksi yang relevan sama.

**Benchmark** adalah prosedur pengukuran terhadap pekerjaan yang ditetapkan. Pengukuran yang dapat dibandingkan membutuhkan setidaknya input yang sama, hasil benar, konfigurasi hardware/software, compiler dan flags, mode power, kondisi warmup, metrik, dan distribusi pengulangan yang dilaporkan.

Model siklus dapat menjelaskan mekanisme dan memberi prediksi relatif pada asumsi tertentu. Ia tidak sendiri menetapkan frekuensi, panas, noise sistem operasi atau kecepatan hardware produk nyata. Data historis pada sumber MIT adalah konteks sejarah, bukan prediksi performa prosesor saat ini.

## Latihan berjenjang

**1.** Pada model load-use, load IF siklus 1. Kapan data tersedia?

**2.** Instruksi pemakai langsung berada di EX normal siklus 4. Mengapa gagal?

**3.** Dengan satu stall, kapan konsumen mencapai EX?

**4.** Pada tiga instruksi load, pemakai langsung, ALU independen, kapan instruksi terakhir retire?

**5.** Jika ALU independen dipindahkan di antara load dan pemakai, berapa stall nominal?

**6.** Jelaskan beda stall IF/ID dan bubble EX.

**7.** Jika load menghasilkan data dua siklus lebih lambat dari nominal, apakah satu stall pasti cukup?

**8.** Apakah compiler boleh mengubah urutan semua instruksi untuk menghindari stall?

**9.** Pada prediksi always-not-taken dan cabang sebenarnya taken, tahap apa yang dibatalkan bila cabang selesai di EX?

**10.** Cabang IF pada siklus 1, keputusan taken akhir EX. Kapan target pertama difetch setelah salah prediksi?

**11.** Pada 10, kapan target retire?

**12.** Jika target benar diprediksi dan difetch siklus 2, kapan retire?

**13.** Apakah flush perlu membatalkan instruksi lebih tua?

**14.** Prediktor dua-bit state 0, outcome T. Prediksi dan state baru?

**15.** Pada 14, outcome T lagi. Prediksi dan state baru?

**16.** State 3 dengan outcome N. Prediksi dan state baru?

**17.** State 2 dengan outcome N. Prediksi dan state baru?

**18.** Mengapa flush tidak membuktikan seluruh keadaan fisik pulih?

**19.** Jelaskan apa yang dimaksud precise exception pada fault instruksi.

**20.** I1 benar, I2 fault load, I3 store. Instruksi mana yang boleh selesai secara arsitektural sebelum trap?

**21.** I3 illegal decode lebih dahulu, I2 load fault belakangan. Fault mana dipilih?

**22.** Mengapa efek store spekulatif perlu ditahan?

**23.** Apakah pembagian nol selalu trap pada semua ISA?

**24.** Pada prosesor retire width 4, berapa CPI ideal untuk aliran panjang maksimal?

**25.** Jika 100 instruksi selesai dalam 50 siklus, berapa CPI dan IPC?

**26.** I1 load tertunda, I2 memakai hasil, I3 independen. Dalam OoO, instruksi mana berpotensi dieksekusi sebelum I2?

**27.** Dalam model ROB retirement in-order, I3 selesai lebih dulu. Bolehkah retire mendahului I1?

**28.** Apa peran register renaming terhadap WAR?

**29.** Apakah renaming menghapus RAW sejati?

**30.** Apa yang terjadi jika head ROB menunggu dan ROB penuh?

**31.** CPI ideal 1, load 30%, separuh trigger stall 1. Tambahan CPI load?

**32.** Branch 20%, salah prediksi 25%, penalti 4. Tambahan CPI branch?

**33.** Gabungkan 31 dan 32 secara aditif dengan ideal 1.

**34.** IC 100 juta, CPI dari 33, f=2 GHz. Cari waktu model.

**35.** Apakah dua jenis stall yang overlap selalu boleh dijumlahkan langsung?

**36.** Bagian 40% waktu dipercepat dua kali. Speedup total?

**37.** Bagian 20% dipercepat mendekati tak hingga. Batas speedup?

**38.** Mengapa fraksi load tidak otomatis sama dengan fraksi waktu yang dihabiskan menunggu load?

**39.** Sebutkan tiga kondisi pengukuran yang harus dicatat untuk benchmark.

**40.** Apakah satu trace ideal cukup menyatakan performa seluruh workload nyata?

## Kunci latihan

**1.** Akhir MEM siklus 4 dalam model ini.

**2.** Pemakai memerlukan hasil sebelum akhir MEM yang menghasilkannya.

**3.** Siklus 5.

**4.** Akhir siklus 8.

**5.** Nol, dengan hasil load tersedia sesuai model dan XOR sungguh independen.

**6.** Stall menahan keadaan instruksi pada tahap depan; bubble adalah slot tidak valid ke tahap EX agar instruksi tua maju.

**7.** Tidak. Tunggu data siap; jumlah stall bergantung timing.

**8.** Tidak; dependensi, efek memori dan exception relevan harus dipertahankan.

**9.** IF dan ID yang lebih muda/salah jalur.

**10.** Siklus 4.

**11.** Siklus 8.

**12.** Siklus 6.

**13.** Tidak, instruksi tua yang benar harus dipertahankan.

**14.** Prediksi N, state 1.

**15.** Prediksi N, state 2.

**16.** Prediksi T, state 2.

**17.** Prediksi T, state 1.

**18.** Instruksi spekulatif dapat meninggalkan metadata atau efek cache internal walaupun efek arsitektural dibatalkan.

**19.** Efek instruksi tua sudah selesai; fault dan instruksi muda tidak memiliki efek arsitektural terlarang; hasil trap cocok dengan batas urutan program.

**20.** I1; I2 fault tidak menghasilkan load sah, I3 dibatalkan.

**21.** I2, karena lebih tua.

**22.** Jika cabang atau fault lebih tua membatalkannya, penulisan yang sudah tidak dapat dibalik akan merusak efek arsitektural.

**23.** Tidak; lihat definisi ISA. Pada RISC-V integer M, pembagian nol memiliki hasil terdefinisi.

**24.** 1/4 dalam batas ideal.

**25.** CPI 0.5, IPC 2.

**26.** I3, jika operand dan sumber daya siap.

**27.** Tidak, retirement menunggu urutan.

**28.** Penulisan berikutnya menggunakan nama fisik baru sehingga pembacaan lama tetap mendapat versi yang benar.

**29.** Tidak, konsumen masih memerlukan hasil produsen.

**30.** Dispatch/fetch dapat tertahan karena tidak tersedia slot baru.

**31.** 0.3×0.5×1=0.15.

**32.** 0.2×0.25×4=0.2.

**33.** 1.35.

**34.** 0.0675 s.

**35.** Tidak; dapat menghitung ganda siklus sama.

**36.** $1/(0.6+0.4/2)=1.25$.

**37.** $1/0.8=1.25$.

**38.** Load dapat hit, miss atau overlap dengan kerja lain; biaya waktu per instruksi tidak seragam.

**39.** Misalnya input, versi compiler/flags, hardware, suhu/power, warmup dan metode metrik.

**40.** Tidak; trace model hanya menjelaskan kasus dan asumsi yang digunakan.

## Evaluasi mandiri

**E1.** Trace load x5, ADD memakai x5, ADD memakai hasil ADD sebelumnya. Beri siklus EX dan WB tiap instruksi dengan forwarding serta interlock nominal.

**E2.** Cabang B di IF siklus 1, diprediksi not taken tetapi taken saat EX. Dua instruksi salah jalur telah masuk. Jelaskan valid dan kapan target retire.

**E3.** Prediktor dua-bit mulai 1. Outcome N,T,T,T,N. Cari prediksi, state akhir dan banyak kesalahan.

**E4.** I1 benar, I2 fault alamat saat MEM, I3 illegal decode terlebih dahulu dan I4 store. Nyatakan urutan efek yang boleh terlihat sebelum handler.

**E5.** Beri contoh rename A menulis x7, B membaca x7, C menulis x7 menggunakan tiga nama fisik untuk hasil. Jelaskan ketergantungan yang tetap ada.

**E6.** ROB berisi I1 menunggu load, I2 siap hasil, I3 siap hasil. Lebar retire 2. Berapa instruksi dapat retire sekarang? Setelah I1 siap dan semua bebas fault, berapa maksimum pada siklus retire berikutnya?

**E7.** CPI ideal 0.5, load 30%, separuh load memicu 2 stall, branch 15%, 20% salah prediksi berpenalti 5. Hitung CPI model aditif.

**E8.** Untuk E7, IC=40 juta, f=2 GHz. Hitung waktu.

**E9.** 60% waktu awal dipercepat lima kali, sisanya tetap. Hitung speedup.

**E10.** Sebuah benchmark menyatakan CPI turun 25%, tetapi frequency turun 30% dan IC sama. Hitung rasio waktu baru terhadap lama, lalu jelaskan mengapa CPI saja tidak cukup.

## Pembahasan evaluasi

**E1.** Load EX3, WB5. ADD pertama EX5, WB7 karena satu bubble. ADD kedua EX6, WB8, hasil ALU sebelumnya dapat diforward. Total delapan siklus.

**E2.** B menyelesaikan EX3. W1 di ID dan W2 di IF dibatalkan (valid=0 berikutnya); tidak boleh mengubah register atau memori. T difetch4, WB8.

**E3.** State awal 1 prediksi N benar untuk N →0. Outcome T prediksi N salah →1. T prediksi N salah →2. T prediksi T benar →3. N prediksi T salah →2. Tiga kesalahan, state akhir 2.

**E4.** I1 boleh menyelesaikan efek. Trap I2 harus mendahului I3 meskipun decode I3 mendeteksi lebih dahulu. I2 tidak menulis hasil load gagal; I3,I4 dibatalkan, store tidak boleh berubah memori.

**E5.** A menulis P10 untuk x7, B memakai P10 dan menghasilkan P11, C menulis P12 untuk x7. WAW/WAR nama x7 tidak memaksa C menunggu pembacaan P10, tetapi B tetap bergantung RAW pada A.

**E6.** Nol sekarang karena head belum siap. Setelah siap, maksimal dua instruksi pertama (I1 dan I2) retire, jika semua izin terpenuhi.

**E7.** $0.5+0.3(0.5)(2)+0.15(0.2)(5)=0.95$.

**E8.** $40\cdot10^6(0.95)/(2\cdot10^9)=0.019$ s.

**E9.** $1/(0.4+0.6/5)=1/0.52=25/13$.

**E10.** Rasio $(0.75)/(0.7)=15/14\approx1.0714$. Waktu naik sekitar 7.14 persen walaupun CPI turun karena clock lebih lambat. Harus memperhitungkan ketiga faktor.

## Pemeriksaan model yang dapat direproduksi

Prediktor dua-bit dan penempatan EX dalam trace ketergantungan sederhana dapat diperiksa terpisah. Untuk model ALU hasil siap setelah satu siklus EX, load setelah dua siklus EX dihitung inklusif sampai tersedia untuk EX berikutnya. Jadwal EX single-issue berikut mencatat waktu paling awal operand tersedia; bukan simulator pipeline lengkap.

```javascript
function schedule(ops) {
  const ready = new Map(), out = [];
  let ex = 2;
  for (const op of ops) {
    ex = Math.max(ex + 1,
      ...op.src.map(r => ready.get(r) ?? 0));
    out.push({ex, wb: ex + 2});
    if (op.dst !== "x0") ready.set(op.dst, ex + (op.load ? 2 : 1));
  }
  return out;
}
function predictor(initial, outcomes) {
  let s = initial, misses = 0;
  for (const taken of outcomes) {
    if ((s >= 2) !== taken) misses++;
    s = taken ? Math.min(3, s+1) : Math.max(0, s-1);
  }
  return {state: s, misses};
}
console.log(schedule([
  {src:["x1"],dst:"x5",load:true},
  {src:["x5","x2"],dst:"x6"},
  {src:["x6","x3"],dst:"x7"}
]));
console.log(predictor(1,[false,true,true,true,false]));
```

Hasil perhitungan model: EX/WB berturut-turut (3,5), (5,7), (6,8); prediktor state akhir 2, tiga kesalahan. Asumsi operasinya hanya ALU dan load hit nominal, tanpa branch flush, tanpa konflik unit, tanpa fault, tanpa cache miss. Angka bukan performa perangkat nyata.

## Sumber dan batas

- K29 Chris Terman, MIT 6.004 Spring 2017, [15.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c15/c15s1/), bagian load-to-use, control hazard, speculation, exception/interrupt dan prioritas instruksi tua.
- K29 [21.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c21/c21s1/), bagian CPI stall, pipeline depth/overhead, RAW/WAR/WAW, renaming, dispatch, reorder buffer dan retirement. Satu kalimat historis sumber menyebut peningkatan CPI ideal dari pelebaran, tetapi derivasi berikutnya menunjukkan benar bahwa CPI ideal turun menjadi 1/N.
- K19 [RISC-V Unprivileged ISA, RV32I versi 20240411](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), perilaku PC dan register; [M extension div/rem](https://docs.riscv.org/reference/isa/v20240411/unpriv/m-st-ext.html), perilaku divisor nol tidak otomatis trap. Detail privileged trap/return ditunda pada bab sistem yang relevan. Amdahl adalah derivasi waktu ternormalisasi yang sudah dijelaskan di domain prinsip komputasi.

Semua trace, tabel prediktor, model numerik dan latihan asli. Pemeriksaan JavaScript merupakan verifikasi aritmetika/jadwal abstrak, bukan pengukuran perangkat atau implementasi ISA lengkap.
