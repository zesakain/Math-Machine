# Bab 9.1 A — Waktu CPU dan pipeline lima tahap

## TCA09.01 — Waktu CPU, instruction count, CPI dan frequency

Pada bab sebelumnya, kita membangun jalur data yang mampu menjalankan satu instruksi. Kini pertanyaan berubah: seberapa cepat program dapat diselesaikan, tanpa mengubah makna instruksi yang telah ditetapkan ISA?

**Waktu CPU** adalah waktu yang dihabiskan untuk eksekusi yang sedang dihitung. Tetapkan dahulu batas pengukuran. Waktu berlalu pada jam dinding dapat meliputi penjadwalan sistem operasi, waktu tidur, I/O, dan pekerjaan lain; tidak selalu sama dengan waktu CPU untuk satu thread.

**Instruction count** (IC) adalah banyak instruksi dinamis yang sungguh selesai dalam interval pengukuran. Instruksi yang muncul sekali dalam source atau executable dapat dijalankan jutaan kali melalui loop. Instruksi salah prediksi yang kemudian dibatalkan tidak dihitung sebagai instruksi arsitektural selesai dalam IC.

**CPI** adalah cycles per instruction, jumlah siklus rata-rata per instruksi selesai. **Frequency** adalah jumlah siklus per detik; istilah frekuensi berasal dari Latin *frequens*, yang berarti kerap. Dengan clock period $T_{\rm clk}=1/f$, hubungan dalam interval dengan frekuensi tetap adalah

```math
t_{\rm CPU}=IC\cdot CPI\cdot T_{\rm clk}=\frac{IC\cdot CPI}{f}.
```

Jika IC=120 juta, CPI=1.5 dan f=2 GHz, jumlah siklus 180 juta. Waktu 0.09 detik. Ini hasil model deterministik dengan data yang diasumsikan, bukan pengukuran CPU fisik.

Sebagai contoh lain, sebuah rancangan A memiliki IC=100 juta, CPI=1, clock 1 GHz. Rancangan B menjalankan IC sama, CPI=1.4, clock 2 GHz. Waktu A=0.1 detik, B=0.07 detik. CPI B lebih besar tetapi waktu lebih kecil.

**IPC** adalah instructions per cycle. Pada interval sama dengan jumlah siklus dan instruksi positif, IPC=1/CPI. Jangan merata-ratakan nilai CPI yang berasal dari kelompok dengan banyak instruksi berbeda tanpa pembobotan yang tepat.

Untuk frekuensi berubah, pisahkan interval j dengan $C_j$ siklus dan $f_j$ frekuensi. Jumlahkan $t=\sum_j C_j/f_j$. Membagi total siklus dengan rata-rata aritmetika semua frekuensi tidak otomatis tepat.

## TCA09.02 — Pipelining, latency dan throughput

**Latency** adalah waktu dari mula sebuah pekerjaan sampai hasilnya tersedia, dari Latin *latere* (tersembunyi/menunggu). **Throughput** adalah jumlah pekerjaan yang selesai per unit waktu. Keduanya berbeda.

Bayangkan lima langkah pengolahan, dengan delay kombinasi 120,180,250,150,100 ps berturut-turut. Satu pelaksanaan tanpa pembagian tahap membutuhkan jumlah 800 ps, ditambah overhead register jika dimodelkan.

**Pipeline** (jalur pengolahan bertahap) memisahkan langkah ke beberapa tahap, masing-masing dipisahkan register. Ketika instruksi pertama masuk tahap kedua, tahap pertama dapat memulai instruksi berikutnya.

Clock period minimum dalam model sederhana dengan overhead register per tahap 30 ps adalah

```math
T_{\rm clk}\geq \max(120,180,250,150,100)+30=280\ \text{ps}.
```

Overhead dapat memuat clock-to-Q, setup dan margin skew yang ditentukan desain. Syarat hold adalah kendala delay minimum terpisah; menambah clock period saja tidak otomatis memperbaiki hold violation.

Latency ideal satu instruksi melewati lima tahap adalah 5×280=1400 ps, lebih besar dari delay tanpa pipeline 800 ps. Tetapi setelah terisi penuh, satu instruksi dapat selesai setiap 280 ps.

Dalam model k tahap yang masing-masing memerlukan satu siklus, N pekerjaan independen, tanpa bubble dan dengan satu pekerjaan baru per siklus:

```math
C(N)=N+k-1.
```

Pembuktian: pekerjaan pertama selesai pada akhir siklus k. Setiap pekerjaan berikutnya selesai satu siklus setelah sebelumnya. Pekerjaan terakhir selesai pada siklus k+(N−1).

Untuk N=100, k=5, periode 280 ps, total 104×280=29120 ps=29.12 ns. Tanpa pipeline dengan waktu 800 ps per instruksi, total 80 ns. Speedup sekitar 2.75 kali, bukan otomatis lima kali.

Dua biaya muncul: pengisian dan pengosongan pipeline, serta tahap paling lambat menentukan periode semua tahap. Lebih banyak tahap juga menambah register dan potensi hazard. Ini alasan mengapa "pipeline selalu mengurangi latency" adalah kesimpulan yang salah.

## TCA09.03 — Lima tahap IF-ID-EX-MEM-WB dan register pipeline

Model pengajaran kita adalah pipeline **in-order single-issue** lima tahap. In-order berarti instruksi bergerak menurut urutan program; single-issue berarti paling banyak satu instruksi baru diterbitkan per siklus. Ini adalah rancangan abstrak yang lazim untuk menjelaskan RISC sederhana, bukan pernyataan bahwa setiap prosesor RISC-V menggunakan lima tahap.

- **IF**, instruction fetch: baca instruksi menurut PC, hitung calon PC berikutnya.
- **ID**, instruction decode: dekode opcode, baca register sumber, bentuk immediate dan sinyal kontrol.
- **EX**, execute: lakukan operasi ALU, perhitungan alamat, atau keputusan cabang dalam model ini.
- **MEM**, memory access: jalankan load/store; operasi nonmemori meneruskan hasil.
- **WB**, write-back: commit hasil register sesuai izin penulisan.

Gunakan register pipeline IF/ID, ID/EX, EX/MEM dan MEM/WB. Masing-masing menyimpan data yang dibutuhkan tahap berikutnya, termasuk PC instruksi, nilai operand, nomor register tujuan, sinyal kontrol, dan bit valid yang menandai apakah isi merupakan instruksi yang hidup.

Jika register tujuan I1 tidak ikut bergerak bersama hasil I1, tahap WB bisa menulis hasil ke register instruksi yang lain. Pipeline benar membutuhkan data **dan identitas** tetap konsisten.

Tiga instruksi independen A,B,C bergerak sebagai berikut.

| Siklus | IF | ID | EX | MEM | WB |
|---|---|---|---|---|---|
| 1 | A | — | — | — | — |
| 2 | B | A | — | — | — |
| 3 | C | B | A | — | — |
| 4 | — | C | B | A | — |
| 5 | — | — | C | B | A |
| 6 | — | — | — | C | B |
| 7 | — | — | — | — | C |

Tabel mengacu pada pekerjaan yang berada di tahap selama siklus. Register tahap berubah pada tepi clock yang disepakati. A selesai pada akhir siklus 5, C pada akhir siklus 7.

Untuk operasi load, kita asumsikan data memory menghasilkan nilai di akhir tahap MEM dan hasil dapat dipakai melalui forwarding pada EX siklus berikutnya. Untuk store, alamat dihitung di EX, data disediakan ke MEM, store berizin boleh mengubah memori di MEM. Register WB tidak ditulis oleh store. Tahap kosong direpresentasikan oleh valid=0; jangan menyamakan bit kosong dengan sebuah instruksi NOP yang sah tanpa memeriksa kontrak penghitung instruksi.

Catatan penting: sumber MIT menggunakan Beta dengan tahap RF/ALU dan jalur bypass ke RF. Ketersediaan data load berbeda menurut timing register dan memori. Trace di buku ini memakai asumsi yang telah disebutkan, bukan menyalin siklus Beta.

## TCA09.04 — Structural hazard dan resource conflict

**Hazard** adalah kondisi yang jika diabaikan dapat merusak aturan kemajuan atau hasil yang benar. Kata ini dalam bahasa Inggris merujuk pada bahaya atau risiko. **Structural hazard** muncul ketika dua pekerjaan membutuhkan sumber daya yang sama pada waktu yang sama, tetapi kapasitas sumber daya tidak mencukupi.

Misalkan IF dan MEM memakai satu port memori bersama, hanya satu akses per siklus. Saat sebuah load berada di MEM dan instruksi lain hendak melakukan fetch di IF, kedua akses konflik.

Ada beberapa solusi desain:

1. Prioritaskan akses data dan hentikan fetch pada siklus itu.
2. Tambah port sehingga dua akses dapat berjalan, jika implementasi mendukungnya.
3. Pisahkan instruction-cache dan data-cache pada tingkat tersebut, meskipun tingkat memori bawah bisa kembali berbagi bandwidth.

Pilihan pertama mempertahankan arsitektur dengan biaya kesempatan fetch. Pilihan kedua dan ketiga menambah area, energi atau kompleksitas. Tidak ada satu solusi yang selalu terbaik.

Trace contoh instruksi A=load independen, B,C,D=ALU independen. IF dilakukan pada siklus 1,2,3. A memakai port MEM siklus 4, sehingga D tidak bisa difetch pada saat itu. D masuk IF siklus 5 dan selesai siklus 9, dibandingkan siklus 8 tanpa konflik.

Kita tidak boleh menambahkan stall kedua ke tahap EX A hanya karena IF berhenti; tahap depan dapat terhenti sementara tahap belakang tetap bergerak. Aturan valid, enable dan back-pressure (tekanan kembali ke tahap sebelumnya) harus dijelaskan secara eksplisit.

Konflik juga bisa terjadi pada unit perkalian tunggal, register port atau jalur write-back. Hal ini berbeda dari data dependence: dua instruksi independen pun dapat mengalami konflik struktur.

## TCA09.05 — RAW dependence, forwarding dan interlock

**Dependence** adalah hubungan semantik antar operasi, sedangkan hazard adalah persoalan timing implementasi. Contoh dua instruksi:

```text
ADD x5, x1, x2
SUB x6, x5, x3
```

SUB membaca x5 yang ditulis ADD sebelumnya. Ini **RAW** (read after write), ketergantungan baca setelah tulis. Dalam model kita, ADD berada pada EX siklus 3 dan menghasilkan x5 pada akhir siklus itu. SUB normalnya berada pada EX siklus 4, tetapi pembacaan awal di ID dapat membawa nilai x5 lama.

**Forwarding** atau bypassing mengalirkan nilai hasil langsung dari register pipeline yang tepat ke input EX, tanpa menunggu nilai ditulis ke register file lalu dibaca kembali. Pada contoh, EX/MEM ADD menyediakan nilai baru pada siklus EX SUB. Tidak diperlukan stall dalam asumsi timing ini.

Jika beberapa instruksi terdahulu menulis register sama, pilih penulis termuda yang sudah lebih tua daripada konsumen dalam urutan program. Misal A menulis x5, lalu B menulis x5 lagi, C membaca x5. Mengambil nilai A sementara B lebih baru akan salah. Bila hasil B belum tersedia, konsumen harus menunggu, bahkan jika hasil A sudah ada.

Untuk mendeteksi hazard, logika membandingkan nomor register tujuan instruksi yang valid dan diizinkan menulis dengan nomor register sumber instruksi konsumen yang sungguh dipakai. Register konstanta nol pada RV32I bukan tujuan penulisan yang efektif.

**Interlock** adalah kendali yang mencegah instruksi maju ketika syarat operand atau sumber daya belum terpenuhi. Forwarding mengurangi sebagian stall, tetapi tidak dapat menghasilkan data yang belum dihitung. Jika operand tidak siap pada saat dibutuhkan, interlock harus menahan konsumen.

WAW (write after write) dan WAR (write after read) adalah ketergantungan nama yang perlu diperhatikan pada desain yang memungkinkan penulisan atau pembacaan di luar urutan. Dalam pipeline lima tahap in-order dengan semua pembacaan/penulisan pada tahap tetap, urutan tersebut terjaga secara alami. Hal ini tidak berarti semua RAW hilang.

## Latihan berjenjang

**1.** IC=80 juta, CPI=1.25, f=2 GHz. Cari waktu CPU.

**2.** IC=50 juta, total siklus 75 juta. Cari CPI.

**3.** CPI=0.8 pada interval yang sama. Cari IPC.

**4.** Satu loop memiliki 6 instruksi dan berjalan 100 kali. Berapa IC dinamis loop jika tiap iterasi mengeksekusi keenamnya?

**5.** IC=20 juta, CPI=2, f=4 GHz. Cari waktu CPU.

**6.** Jika IC dan CPI tetap, apa akibat menggandakan f?

**7.** Sistem A menghabiskan 30 juta siklus pada 1 GHz; B 60 juta siklus pada 3 GHz. Bandingkan waktunya untuk tugas sama.

**8.** Dua fase mempunyai IC 10 dan 90, CPI 3 dan 1. Cari CPI keseluruhan.

**9.** 20 juta siklus pada 1 GHz, 40 juta siklus pada 2 GHz. Cari waktu total.

**10.** Jelaskan mengapa instruksi salah prediksi yang dibatalkan tidak boleh ditambahkan sebagai IC arsitektural selesai.

**11.** Pipeline 4 tahap ideal, N=1. Berapa siklus?

**12.** Pada 11, N=20. Berapa siklus?

**13.** Pipeline 5 tahap, clock 200 ps, 40 instruksi ideal. Cari waktu.

**14.** Pada 13, cari latency satu instruksi.

**15.** Delay tahap 80,160,120 ps dan overhead 20 ps. Cari periode minimum model.

**16.** Tanpa pipeline delay 360 ps, model 15 untuk 10 pekerjaan. Hitung speedup.

**17.** Jika satu tahap dilambatkan dari 160 ke 200 ps, periode baru pada 15?

**18.** Apakah throughput ideal lima tahap berarti lima instruksi selesai per siklus?

**19.** Jelaskan bedanya latency dan throughput.

**20.** Apakah memperkecil periode clock saja menyelesaikan semua kendala hold?

**21.** Pada pipeline 5 tahap ideal, instruksi kedua berada di EX siklus berapa?

**22.** Pada 21, instruksi keempat selesai pada akhir siklus berapa?

**23.** Instruksi load membutuhkan hasil perhitungan alamat dari tahap apa?

**24.** Tahap mana yang menulis hasil register?

**25.** Mengapa nomor register tujuan harus ikut dibawa bersama data?

**26.** Bit valid=0 pada tahap MEM. Bolehkah isinya menyebabkan store?

**27.** Apa perbedaan bubble dan NOP arsitektural?

**28.** Mengapa clock edge yang konsisten diperlukan?

**29.** Jika IF memakai satu port memori dan MEM juga membutuhkan port itu pada siklus sama, apa jenis hazard?

**30.** Dalam trace A load, B,C,D ALU independen satu port, kapan D mulai IF?

**31.** Pada 30, kapan D selesai?

**32.** Dua operasi independen memerlukan multiplier tunggal yang sibuk. Apakah data dependence diperlukan agar konflik terjadi?

**33.** Sebutkan dua strategi terhadap konflik IF/MEM.

**34.** Apa arti RAW pada urutan ADD x8,x1,x2; SUB x9,x8,x3?

**35.** Pada 34, hasil ADD siap akhir EX, SUB memerlukan awal EX berikutnya. Apakah forwarding cukup?

**36.** A menulis x5, B menulis x5, C membaca x5. Nilai siapa yang dibutuhkan C?

**37.** Jika hasil B pada 36 belum siap, apakah C boleh memakai A?

**38.** Mengapa register tujuan x0 tidak diperlakukan sama seperti register yang dapat ditulis?

**39.** Bedakan forwarding dan interlock.

**40.** Apakah pipeline lima tahap merupakan syarat ISA RV32I?

## Kunci latihan

**1.** $80\cdot10^6(1.25)/(2\cdot10^9)=0.05$ s.

**2.** 1.5.

**3.** 1.25.

**4.** 600.

**5.** 0.01 s.

**6.** Waktu menjadi setengah, dalam asumsi IC,CPI tak berubah.

**7.** A=0.03 s, B=0.02 s; B lebih cepat meskipun siklus lebih banyak.

**8.** $(10(3)+90(1))/100=1.2$.

**9.** 0.02+0.02=0.04 s.

**10.** Tidak menghasilkan efek instruksi arsitektural yang selesai; biayanya termasuk siklus terpakai, bukan IC yang sama.

**11.** 4.

**12.** 23.

**13.** $(40+4)200=8800$ ps=8.8 ns.

**14.** $5(200)=1000$ ps.

**15.** 180 ps.

**16.** $(10\cdot360)/(12\cdot180)=5/3$.

**17.** 220 ps.

**18.** Tidak, hanya satu instruksi per siklus pada pipeline single-issue ideal.

**19.** Latency adalah waktu satu operasi, throughput laju operasi selesai.

**20.** Tidak, hold bergantung pada delay minimum dan timing edge; memperlambat atau mempercepat periode tidak otomatis memperbaikinya.

**21.** Siklus 4.

**22.** Siklus 8.

**23.** EX.

**24.** WB.

**25.** Untuk memastikan hasil instruksi ditulis ke tujuan yang sesuai, bukan tujuan instruksi lain yang berada di tahap berbeda.

**26.** Tidak, valid=0 harus menonaktifkan efek.

**27.** Bubble adalah slot tanpa instruksi aktif. NOP arsitektural adalah instruksi sah yang dapat dihitung sebagai retired walaupun tidak mengubah data tertentu.

**28.** Supaya data dan kontrol antar register tahap mewakili instruksi dan siklus yang sama.

**29.** Structural hazard.

**30.** Siklus 5 karena port terpakai A di siklus 4.

**31.** Siklus 9.

**32.** Tidak, cukup kebutuhan sumber daya bersama melebihi kapasitas.

**33.** Stall fetch, atau tambah port/pisahkan cache sesuai desain.

**34.** SUB memerlukan hasil x8 dari ADD yang lebih tua.

**35.** Ya pada asumsi jalur EX/MEM→EX yang tepat.

**36.** Hasil B.

**37.** Tidak; harus menunggu B.

**38.** Pada RV32I x0 selalu nol; tulisan ke x0 tidak menghasilkan nilai baru untuk konsumen.

**39.** Forwarding memberi hasil yang sudah tersedia lewat jalur langsung; interlock menahan instruksi jika syarat belum terpenuhi.

**40.** Tidak. ISA menentukan perilaku arsitektural, bukan jumlah tahap internal.

## Evaluasi mandiri

**E1.** Rancangan X memakai 200 juta instruksi, CPI=1.2, f=2 GHz; Y 180 juta instruksi, CPI=1.5, f=3 GHz. Bandingkan waktu dan speedup.

**E2.** Dua fase dinamis, masing-masing 200 dan 800 instruksi dengan CPI 2 dan 0.75. Cari total siklus dan CPI.

**E3.** Pipeline 4 tahap delay 150,210,120,180 ps, overhead 25 ps. Cari periode, latency satu instruksi, dan waktu 50 instruksi ideal.

**E4.** Bandingkan E3 dengan model unpipelined yang memerlukan jumlah delay 660 ps per instruksi (tanpa overhead tambahan).

**E5.** Buat tabel lima tahap untuk empat instruksi independen.

**E6.** Jelaskan fungsi valid, nomor tujuan, sinyal write-enable dan operand yang dibawa register pipeline.

**E7.** IF dan MEM berbagi satu port. Instruksi pertama load, diikuti empat ALU independen. Tunjukkan siklus fetch kelima instruksi.

**E8.** Urutan ADD x3,x1,x2; ADD x4,x3,x5; SUB x6,x4,x7. Dengan forwarding ALU hasil akhir EX ke EX siklus berikutnya, cari siklus EX tiap instruksi dan jumlah stall.

**E9.** A dan B berurutan menulis x3; C membaca x3. Jika B belum selesai, jelaskan prioritas dan syarat stall.

**E10.** Jelaskan mengapa perubahan ISA untuk memaksakan jadwal pipeline tertentu dapat membatasi implementasi masa depan.

## Pembahasan evaluasi

**E1.** X $200\cdot10^6(1.2)/(2\cdot10^9)=0.12$ s. Y $180\cdot10^6(1.5)/(3\cdot10^9)=0.09$ s. Speedup $0.12/0.09=4/3$.

**E2.** Total $200(2)+800(0.75)=1000$ siklus. Total IC 1000, CPI 1.

**E3.** Periode 210+25=235 ps; latency 4×235=940 ps; 53 siklus untuk 50 instruksi, waktu 12455 ps=12.455 ns.

**E4.** Unpipelined $50(660)=33000$ ps. Speedup $33000/12455\approx2.65$.

**E5.** Instruksi I1 masuk IF siklus 1, I2 siklus 2, I3 siklus 3, I4 siklus 4. Masing-masing berada di ID,EX,MEM,WB satu, dua, tiga, empat siklus setelah IF. Maka WB terjadi 5,6,7,8; tabel dapat dibaca sebagai diagonal tahap.

**E6.** Valid membedakan instruksi hidup dan bubble, tujuan menunjukkan register hasil, write-enable mencegah penulisan yang tidak sah, operand/hasil membawa nilai yang dihitung. Semua harus bergerak sinkron dengan instruksi yang sama.

**E7.** Fetch 1,2,3,5,6. Siklus 4 dipakai akses data load; setelah itu hanya ALU sehingga port bebas.

**E8.** EX pada siklus 3,4,5. Ketergantungan masing-masing dipenuhi oleh hasil akhir EX sebelumnya yang tersedia di EX siklus berikutnya. Nol stall.

**E9.** Pilih penulis terbaru sebelum C, yaitu B. Jika nilai B tersedia, forward B. Jika belum, stall C; hasil A tidak menggantikan nilai B.

**E10.** Jumlah tahap, lokasi cabang dan jalur hasil merupakan pilihan microarchitecture. Jika ISA memaksakan jadwal tertentu, perubahan desain bisa menuntut mempertahankan efek historis yang tidak lagi efisien. Definisi arsitektural yang terpisah memungkinkan banyak implementasi benar.

## Pemeriksaan trace yang dapat direproduksi

Kode model JavaScript berikut menyimulasikan hanya aliran lima tahap dengan instruksi independen. Ia tidak menyimulasikan register ISA, timing listrik, branch atau cache. Indeks instruksi dimulai dari nol. Aturan konflik menghentikan fetch jika LD dari tahap EX lama akan berada di MEM pada siklus baru.

```javascript
function trace(ops, singlePort) {
  let pipe = [null,null,null,null,null], next = 0, cycle = 0;
  const fetch = [], retire = [];
  while (next < ops.length || pipe.slice(0,4).some(x => x !== null)) {
    cycle++;
    const conflict = singlePort && pipe[2] !== null &&
      ops[pipe[2]] === "LD";
    pipe = [
      next < ops.length && !conflict ? next++ : null,
      pipe[0], pipe[1], pipe[2], pipe[3]
    ];
    if (pipe[0] !== null) fetch.push(cycle);
    if (pipe[4] !== null) retire.push(cycle);
  }
  return { fetch, retire };
}
console.log(trace(["LD","ALU","ALU","ALU","ALU"], true));
```

Perhitungan independen model ini menghasilkan fetch [1,2,3,5,6] dan retire [5,6,7,9,10]. Untuk empat ALU tanpa konflik, fetch [1,2,3,4] dan retire [5,6,7,8]. Hasilnya cocok dengan trace dan soal, bukan pengukuran CPU aktual.

## Sumber dan batas model

K29 Chris Terman, MIT 6.004 *Computation Structures*, Spring 2017, [15.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c15/c15s1/) (waktu CPU, tahap Beta, register, data hazard dan bypass); [21.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c21/c21s1/) (overhead kedalaman, ILP). Model lima tahap IF-ID-EX-MEM-WB di sini berbeda detail timing dari Beta IF-RF-ALU-MEM-WB. Sumber K19 [RISC-V Unprivileged ISA versi 20240411, RV32I](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html) §1.1 untuk register x0 dan kebebasan implementasi ISA.

Seluruh angka clock, trace, instruksi dan soal merupakan model pengajaran buatan; bukan benchmark CPU fisik.
