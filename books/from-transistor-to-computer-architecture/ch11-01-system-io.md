# Bab 11.1 — Komunikasi sistem, I/O, proteksi dan paralelisme

CPU yang bisa menghitung bukanlah komputer yang lengkap. Komputer juga menerima data, mengirim hasil, berbagi memori, dan menjamin bahwa suatu pekerjaan tidak merusak pekerjaan lain.

Kita akan melihat komputer sebagai kumpulan komponen yang dihubungkan oleh kontrak. Fokusnya adalah prinsip umum dan contoh arsitektur RISC-V yang disebut secara eksplisit. Alamat perangkat, latensi dan kebijakan dalam contoh numerik adalah rancangan hipotetis, bukan spesifikasi sebuah papan nyata.

## TCA11.01 — Bus, interconnect dan memory-mapped I/O

*Bus* berasal dari *omnibus*, istilah yang berarti untuk semua. Dalam komputer, bus adalah jalur komunikasi bersama dengan aturan transaksi. *Interconnect* berarti hubungan antarbagian: ia mencakup bus bersama, koneksi titik-ke-titik, dan jaringan internal.

Transaksi baca atau tulis memerlukan informasi tentang alamat, arah operasi, data, dan kapan perpindahan itu sah. Pada bus hipotetis, pengirim menaruh alamat dan sinyal baca; penerima menjawab dengan data dan sinyal siap. Jika perangkat belum siap, transaksi belum selesai.

Arbitrasi adalah proses memilih pemohon ketika beberapa komponen memerlukan jalur yang sama. Sebuah bus bersama tidak dapat sekaligus menerima dua penggerak data yang tidak terkoordinasi. Interconnect modern dapat memiliki banyak jalur dan mengizinkan beberapa transaksi yang tidak bertentangan.

Jika jalur membawa 32 bit setiap siklus pada 100 MHz, batas idealnya:

```math
B=\frac{32}{8}\times 100\cdot 10^6
=400\cdot 10^6 \text{ byte/s}
```

Bila hanya tiga dari empat siklus membawa payload, throughput data menjadi 300 MB/s (MB desimal). Ini bukan angka latency satu transaksi; throughput menghitung banyak data per waktu, sedangkan latency menghitung waktu sejak permintaan sampai jawaban.

### Perangkat dalam ruang alamat

*Memory-mapped I/O* (MMIO) adalah pemetaan register perangkat pada alamat yang bisa dipakai CPU melalui operasi memori. CPU dapat menggunakan instruksi load atau store; pemilih alamat mengalihkan transaksi ke perangkat, bukan RAM biasa.

Misalkan perangkat input satu-byte mempunyai register berikut:

| Alamat hex | Nama | Kontrak |
| --- | --- | --- |
| 0800 | STATUS | Baca bit 0 = 1 jika data siap |
| 0801 | RX | Baca data terdepan dan keluarkan dari FIFO |
| 0802 | TX | Tulis byte untuk dikirim |
| 0803 | ACK | Tulis 1 untuk mengakui event tertentu |

Satu kali pembacaan RX dapat mengubah keadaan perangkat. Dua kali baca RX tidak harus menghasilkan data yang sama. ACK mungkin menggunakan aturan *write-one-to-clear*; menulis 0 tidak membersihkan event.

Karena itu, register I/O tidak dapat diperlakukan sebagai RAM biasa. Optimasi penggabungan, pengulangan atau pemindahan operasi dapat merusak kontrak. Atribut pemetaan, lebar akses, alignment dan instruksi pengurutan mengikuti arsitektur dan perangkat. Jangan menganggap suatu instruksi load pada alamat sembarang aman.

**Landasan pengetahuan.** Alamat hanyalah identitas dalam ruang alamat. Kita mengetahui apa yang terjadi melalui peta alamat, kontrak transaksi dan dokumentasi perangkat. Membaca sebuah register status tidak membuktikan bahwa perangkat terhubung ke RAM fisik.

## TCA11.02 — Polling, interrupt dan exception

*Polling* berasal dari kegiatan meminta jawaban; CPU berulang memeriksa status perangkat. *Interrupt* berarti menyela: event asinkron meminta CPU mengalihkan eksekusi ke penangan. *Exception* berarti kejadian luar alur normal yang muncul terkait pelaksanaan instruksi, misalnya opcode ilegal atau akses yang tidak diizinkan.

Dalam RISC-V, trap adalah pemindahan kontrol ke penangan akibat interrupt atau exception. Exception bersifat sinkron terhadap instruksi; interrupt berasal dari event asinkron terhadap instruksi. RISC-V ECALL adalah contoh exception yang sengaja diminta untuk pelayanan lingkungan.

Polling sederhana: baca STATUS; jika belum siap, ulangi; jika siap, baca RX. Model waktu polling dengan interval tetap P dan event terdistribusi seragam antara dua pemeriksaan memberi penantian rata-rata:

```math
E[W]=\frac P2
```

Dengan P = 200 mikrodetik, nilai ideal rata-rata 100 mikrodetik; batas mendekati 200 mikrodetik, belum termasuk waktu menangani data. Asumsi ini tidak berlaku pada semua distribusi event.

Interrupt mengubah alur. Perangkat menyalakan request, pengendali menentukan apakah request boleh dilayani, CPU menyimpan keadaan minimum yang ditetapkan ISA, lalu penangan membaca data atau menanggapi event. Sesudah penangan, program dapat dilanjutkan atau OS memilih pekerjaan lain.

Penangan interrupt (interrupt service routine atau ISR) harus memenuhi kontrak perangkat. Untuk interrupt level-sensitive, mengakui event pada pengendali saja mungkin tidak cukup bila sumbernya masih aktif. Untuk event edge-triggered, penyimpanan event dan risiko event bergabung atau hilang bergantung perangkat.

Latensi interrupt terdiri dari beberapa bagian: menunggu kesempatan pengenalan, masuk trap, penyimpanan register, dispatch, dan layanan. Jika CPU sedang menutup interrupt, latensi bisa lebih besar. Jangan menjanjikan batas keras tanpa mengetahui semua bagian tersebut.

Contoh perangkat menghasilkan 300 event/s, setiap penangan memakai 60 mikrodetik CPU. Dengan satu penangan per event:

```math
U=300\cdot60\cdot10^{-6}=0.018
```

Artinya 1,8% waktu CPU pada model ini, belum termasuk overhead lain. Untuk event sangat sering, polling terjadwal atau penggabungan event bisa lebih efisien. Untuk event jarang, interrupt membantu menghindari pemeriksaan terus-menerus.

**Kontra contoh.** FIFO berkapasitas 4 berisi 4 byte. Interrupt untuk byte kelima tidak menciptakan kapasitas tambahan. Perlu kemampuan menahan produsen, melaporkan overflow, atau strategi kehilangan yang didefinisikan. CPU cepat tidak membuktikan kehilangan mustahil.

## TCA11.03 — DMA dan ownership buffer

DMA adalah *Direct Memory Access*, akses memori langsung oleh perangkat atau pengendali transfer tanpa CPU harus menyalin setiap byte. CPU tetap menyiapkan pekerjaan, memberikan alamat dan panjang yang sah, dan memeriksa penyelesaian.

*Buffer* adalah penyimpanan sementara. *Ownership* berarti siapa yang mempunyai hak mengakses atau mengubah buffer pada fase tertentu. Kepemilikan adalah kontrak yang mencegah penulis bersamaan, bukan fitur fisik otomatis dari RAM.

Sebuah transfer penerimaan bisa dibagi menjadi fase berikut.

1. CPU menyiapkan buffer dan descriptor (catatan alamat, panjang, kontrol). Mapping alamat DMA dibuat sesuai platform.
2. Setelah descriptor dan data awal siap dalam urutan yang disyaratkan, CPU memberi tahu perangkat.
3. Perangkat memiliki akses buffer sesuai arah transfer. CPU tidak membaca/mengubah wilayah yang belum diserahkan kembali.
4. Perangkat melaporkan completion.
5. CPU menyinkronkan akses memori sesuai API dan platform, memeriksa status/panjang, lalu menggunakan data.
6. Mapping atau buffer dilepas atau dipakai ulang setelah tidak ada akses perangkat yang tersisa.

Alamat pointer virtual CPU bukan otomatis alamat yang bisa dikirim ke perangkat. IOMMU (input/output memory management unit) dapat menerjemahkan alamat DMA menjadi alamat fisik dan membatasi wilayah yang boleh diakses perangkat.

Cache CPU dan DMA dapat koheren atau tidak koheren tergantung platform. Pada sistem tidak koheren, data terbaru mungkin masih berada dalam cache CPU ketika perangkat membaca RAM. Sebaliknya perangkat mungkin telah menulis RAM sementara CPU masih melihat salinan cache lama. Gunakan mekanisme sinkronisasi/mapping yang ditetapkan oleh sistem, bukan sekadar menambah delay.

Bahkan DMA koheren bukan berarti semua urutan publikasi descriptor otomatis benar. Perangkat dapat melihat tanda siap sebelum data descriptor bila perangkat lunak tidak memakai pengurutan yang dipersyaratkan.

Perhatikan satu contoh Linux 6.1: dokumentasinya membedakan pemetaan konsisten (coherent) dan streaming. Streaming bisa membutuhkan transfer kepemilikan CPU/perangkat dengan operasi sync yang sesuai, serta mapping/unmapping. Ini merupakan contoh API OS, bukan API semua komputer.

### Perhitungan biaya

Misalkan CPU menyalin setiap byte pada laju 200 MB/s. Untuk 65536 byte, waktu salin ideal:

```math
T_{\mathrm{copy}}=\frac{65536}{200\cdot10^6}
=327.68\ \mu \mathrm{s}
```

DMA dalam contoh mempunyai setup 12 mikrodetik, throughput 800 MB/s, dan completion overhead CPU 4 mikrodetik. Jika semuanya seri, latency:

```math
T_{\mathrm{DMA}}=12+81.92+4=97.92\ \mu \mathrm{s}
```

CPU hanya menghabiskan setup dan completion dalam model ini, tetapi perangkat dan memori tetap sibuk. Untuk 16 byte, setup dapat melebihi waktu salin CPU; DMA tidak selalu lebih cepat pada data kecil.

**Landasan pengetahuan.** Tes satu transfer sukses tidak membuktikan semua interleaving (urutan kejadian yang saling berseling) aman. Uji completion terlambat, panjang nol atau maksimum, kegagalan mapping, pembatalan, penggunaan ulang buffer, dan pemisahan kepemilikan.

## TCA11.04 — Privilege, trap vector dan context boundary

*Privilege* adalah hak khusus. CPU mempunyai aturan mengenai instruksi dan ruang alamat yang dapat diakses oleh pekerjaan pada tingkat tertentu.

Pada RISC-V konfigurasi umum dapat memiliki M-mode (machine), S-mode (supervisor), dan U-mode (user). M-mode wajib; mode lain bergantung implementasi. Tingkat hak menentukan akses terhadap CSR (control and status registers), instruksi khusus dan mekanisme proteksi.

Trap vector adalah mekanisme memilih alamat awal penangan. Pada RISC-V, CSR mtvec menyediakan basis dan mode vector M. Dalam mode direct, semua trap ke M memakai basis yang sama. Dalam mode vectored, exception sinkron memakai basis, interrupt memakai alamat basis ditambah empat kali nomor cause interrupt. Mode ini tidak berarti semua implementasi mendukung setiap pilihan alignment yang sama.

Contoh basis hipotetis 0x1000 dan interrupt cause 7:

```math
\mathrm{1000}_{16}+4\cdot7=\mathrm{101C}_{16}
```

Pada M-mode, mepc, mcause dan bagian mstatus merekam informasi yang diperlukan untuk trap dan kembali; mtval dapat berisi informasi tambahan sesuai kasus. MRET mengembalikan kontrol dan privilege menurut aturan. Hardware tidak otomatis menyimpan seluruh register integer untuk penangan.

Konteks adalah keadaan yang diperlukan untuk melanjutkan eksekusi: PC, register yang relevan, keadaan CSR, konteks translasi, serta keadaan ekstensi yang sedang digunakan. OS bertanggung jawab menyimpan/memulihkan keadaan yang diperlukan.

ABI (application binary interface) adalah kesepakatan binari antarbagian perangkat lunak. Konvensi pemanggilan fungsi membedakan register yang harus dipertahankan callee dan yang boleh diubah oleh callee. Ini berbeda dari batas trap. Interrupt terjadi di luar pemanggilan fungsi biasa; program yang terputus tidak menyiapkan register caller-saved untuk penangan. Penangan harus memelihara keadaan yang diperlukan agar kelanjutan tidak rusak.

Jika timer mengalihkan proses A ke B, B dapat memiliki nilai PC numerik sama dengan A tetapi ruang alamat berbeda. Menyalin PC saja tidak cukup. Penyimpanan keadaan, pemilihan konteks translasi, dan pemulihan register harus konsisten.

**Landasan pengetahuan.** Privilege bukan sekadar label dalam perangkat lunak. Ia harus ditegakkan oleh aturan arsitektur dan mekanisme proteksi. Pengujian bahwa program normal berjalan tidak membuktikan akses tak sah ditolak.

## TCA11.05 — Virtual address, page table dan TLB

Alamat virtual mengidentifikasi lokasi dalam ruang alamat suatu konteks. Alamat fisik menunjuk pada ruang alamat fisik yang diakses sistem. MMU (memory management unit) melakukan translasi dan pemeriksaan izin.

Halaman (*page*) adalah blok alamat berukuran tetap pada pengodean tertentu. Misalkan ukuran halaman 4096 byte, alamat virtual 32-bit. Ada 12 bit offset dan 20 bit nomor halaman virtual (VPN).

```math
4096=2^{12}
```

```math
\mathrm{VPN}=\left\lfloor\frac{a}{4096}\right\rfloor,
\qquad
o=a\bmod4096
```

Page table memetakan VPN ke nomor halaman fisik (PPN) dan menyimpan status/izin. Jika VPN 0x12 dipetakan ke PPN 0x9 dan alamat virtual 0x12345, offset adalah 0x345.

```math
a_{\mathrm{fisik}}=9\cdot4096+\mathrm{345}_{16}
=\mathrm{9345}_{16}
```

Translasi mengganti nomor halaman, bukan offset. Izin tetap harus diperiksa: halaman baca-saja tidak boleh ditulis walaupun nomor halaman fisiknya valid.

TLB (translation lookaside buffer) menyimpan hasil translasi terbaru agar CPU tidak perlu membaca tabel halaman pada setiap akses. TLB miss berarti entri tidak ada dalam cache translasi; page fault berarti akses tidak bisa diselesaikan menurut aturan translasi atau izin. Miss TLB dapat diikuti page-table walk sukses tanpa page fault.

Page-table walk adalah penelusuran entri tabel, yang dapat punya beberapa tingkat. Untuk ruang 32-bit dengan halaman 4 KiB dan entri tabel 4 byte, tabel tingkat tunggal penuh membutuhkan:

```math
2^{20}\cdot4=4194304\text{ byte}=4\text{ MiB}
```

Tabel bertingkat mengurangi kebutuhan mengalokasikan semua bagian yang tidak digunakan, dengan biaya kemungkinan beberapa akses tabel pada miss TLB.

Misalkan lookup TLB 1 ns, walk 60 ns tambahan ketika miss, dan akses data 10 ns. Hit ratio 0.98, tanpa page fault:

```math
E[T]=1+10+(1-0.98)\cdot60=12.2\text{ ns}
```

Ini model seri. Implementasi nyata bisa overlap lookup/akses, memiliki hierarki TLB, dan menggunakan cache untuk page table.

Di RISC-V, satp mengontrol translasi supervisor, termasuk mode, ASID (address-space identifier) jika tersedia dan akar tabel. Pada mode paged tertentu, PTE memiliki bit izin dan status. Perubahan tabel memerlukan sinkronisasi dengan cache translasi. SFENCE.VMA berfungsi mengurutkan update struktur memori-manajemen dan translasi berikutnya pada hart yang menjalankan instruksi sesuai cakupannya. Ia bukan broadcast otomatis ke semua hart.

Jika konteks lain masih dapat memakai translasi lama pada hart lain, OS perlu mekanisme koordinasi antarhart, sering disebut TLB shootdown. Tidak cukup hanya menulis PTE baru lalu memakai ulang halaman fisik lama.

**Kontra contoh.** Dua proses memakai VPN 5, tetapi dipetakan ke PPN 8 dan PPN 9. Cache translasi tanpa identitas ruang alamat atau invalidasi ketika beralih dapat memberikan hasil proses sebelumnya. Proteksi bergantung pada konteks, bukan sekadar angka VPN.

## TCA11.06 — Atomic read-modify-write dan memory ordering

*Atomic* berasal dari gagasan tidak terbagi. Dalam konteks ini, operasi memiliki efek yang tidak dapat diamati sebagai langkah baca dan tulis terpisah oleh pengamat sesuai kontrak arsitektur.

Dua hart membaca counter 0, masing-masing menghitung 1, kemudian menulis 1. Hasil akhir 1, padahal dua increment diharapkan menghasilkan 2. Operasi baca, hitung dan tulis biasa bukan satu tindakan atomik.

Atomic read-modify-write (RMW) menggabungkan pembacaan dan perubahan lokasi. RISC-V ekstensi A menyediakan AMO (atomic memory operation) dan LR/SC (load reserved/store conditional). AMOADD misalnya membaca nilai lama lalu menulis penjumlahan atomik pada lokasi sesuai syarat ISA.

LR merekam reservasi; SC berupaya menyimpan jika persyaratan reservasi terpenuhi dan memberi status keberhasilan. Kegagalan SC tidak otomatis berarti nilai memori telah berubah menjadi angka lain; reservasi punya syarat tersendiri. Program yang memakai LR/SC harus memeriksa status serta aturan kemajuan dan keselarasan.

Atomicity berbeda dari *memory ordering*, yaitu aturan urutan akses yang boleh diamati oleh hart lain. Bayangkan producer menulis data 37 lalu flag siap 1. Consumer membaca flag lalu data. Operasi atomik pada flag saja belum menjamin data dipublikasikan dengan urutan yang diperlukan.

Pada RISC-V RVWMO, ekstensi A menyediakan bit aq dan rl untuk menambah kendala pengurutan dalam domain memori atau I/O yang diakses. Acquire (aq) menjaga akses berikutnya agar tidak teramati sebelum operasi acquire sesuai aturan; release (rl) menjaga akses sebelumnya agar tidak teramati sesudah operasi release. FENCE mempunyai kategori predecessor dan successor untuk mengurutkan akses yang sesuai. Keduanya tidak identik dengan sinkronisasi semua domain tanpa pengecualian.

Dalam abstraksi producer/consumer, kita perlu serah terima:

1. Producer memiliki buffer kosong dan menulis seluruh data.
2. Producer mempublikasikan indikator siap dengan pengurutan release yang sesuai.
3. Consumer mengamati indikator dengan acquire yang cocok.
4. Consumer mengakses data, kemudian menyerahkan ruang kembali dengan sinkronisasi yang sesuai.

Ini algoritme konseptual, bukan kode C atau C++ yang bisa langsung dipakai. Model memori bahasa juga harus dipenuhi; atomik ISA tidak otomatis melegalkan data race dalam bahasa tingkat tinggi.

Coherence (koherensi) mengatur hubungan salinan/akses ke lokasi yang sama. Konsistensi atau ordering mengatur relasi akses ke berbagai lokasi. Cache yang koheren tidak berarti semua akses antarlokasi teramati dalam urutan program.

**Landasan pengetahuan.** Satu hasil eksekusi tidak membuktikan bahwa suatu hasil alternatif dilarang oleh model memori. Pembuktian membutuhkan aturan ISA/bahasa dan hubungan sinkronisasi, ditambah tes yang mampu mendeteksi regresi.

## TCA11.07 — Multicore, SIMD dan accelerator overview

*Core* adalah inti eksekusi. Multicore mempunyai beberapa inti yang mampu menjalankan aliran instruksi. Hart RISC-V adalah hardware thread; satu core dapat mempunyai lebih dari satu hart. Jumlah core dan jumlah hart tidak harus sama.

SIMD adalah *single instruction, multiple data*: satu operasi pada beberapa elemen data. Misalkan operasi menjumlahkan empat pasangan angka dalam satu instruksi vektor, menghasilkan empat nilai.

Multicore membagi pekerjaan independen antarunit eksekusi. SIMD membagi operasi terhadap elemen data. Keduanya dapat digunakan bersamaan, tetapi membutuhkan kemampuan yang berbeda dalam program.

Accelerator adalah perangkat komputasi yang mengoptimalkan kelas tugas. GPU banyak memanfaatkan paralelisme data dan thread; akselerator jaringan atau matriks dapat mempunyai datapath yang lebih spesifik. Akselerator mempunyai biaya persiapan, transfer dan sinkronisasi, serta keterbatasan memori dan presisi. Tidak semua pekerjaan cocok.

Misalkan 75% waktu program dapat diparalelkan ideal pada empat core, sisanya tidak. Hukum Amdahl:

```math
S=\frac{1}{(1-p)+p/N}
```

```math
S=\frac{1}{0.25+0.75/4}
=\frac{16}{7}\approx2.286
```

Empat core tidak memberi speedup empat kali karena bagian serial masih ada. Jika menambah overhead koordinasi 0,05 dari waktu dasar, speedup berkurang menjadi:

```math
\frac1{0.25+0.1875+0.05}\approx2.051
```

Contoh transfer akselerator: CPU membutuhkan 300 mikrodetik untuk suatu pekerjaan; akselerator menghitung 80 mikrodetik, tetapi setup dan transfer total 260 mikrodetik. Waktu total 340 mikrodetik, lebih lambat pada beban tersebut. Batching dapat mengubah perbandingan apabila setup diamortisasi, tetapi tidak menjamin hasil lebih cepat.

**Epistemologi.** Ukur end-to-end latency dan throughput pada beban yang ditentukan. Jangan mengutip ukuran lane teoritis atau jumlah core sebagai hasil performa program. Percepatan ideal mengandaikan data tersedia, tidak ada bottleneck memori, dan pembagian kerja sempurna.

## TCA11.08 — Debug, simulation, formal verification dan hardware test

*Debug* berarti mencari dan memperbaiki penyebab ketidaksesuaian. *Simulation* berarti menjalankan model perilaku suatu sistem; *formal verification* berarti memeriksa properti melalui aturan matematika/alat formal; *hardware test* menjalankan pengukuran pada perangkat nyata.

Setiap teknik menjawab pertanyaan berbeda.

| Teknik | Pertanyaan | Batas |
| --- | --- | --- |
| Unit test | Apakah satu komponen memenuhi contoh kontrak? | Tidak mencakup seluruh sistem |
| Simulation RTL | Apakah logika dan urutan clock memenuhi stimulus? | Timing analog bukan otomatis dimodelkan |
| Reference model | Apakah hasil instruksi sama dengan spesifikasi model? | Model dapat mempunyai bug atau cakupan terbatas |
| Formal | Apakah properti berlaku pada semua keadaan yang dimodelkan, dalam asumsi/batas tertentu? | Asumsi, abstraksi dan batas pencarian penting |
| Hardware test | Apakah implementasi fisik yang diuji bekerja pada kondisi tertentu? | Tidak membuktikan semua kondisi |

Contoh properti FIFO kecil: occupancy (jumlah isi) selalu antara nol dan kapasitas C. Untuk transisi satu operasi setiap langkah, misalkan enqueue hanya jika belum penuh dan dequeue hanya jika belum kosong. Dari occupancy awal 0:

- Enqueue sah mengubah n menjadi n+1 dengan n sebelumnya kurang dari C.
- Dequeue sah mengubah n menjadi n−1 dengan n sebelumnya lebih besar dari nol.
- Idle tidak mengubah n.

Dengan induksi atas langkah, kita membuktikan:

```math
0\le n_t\le C
```

Properti ini tidak membuktikan bahwa isi FIFO berurutan atau tidak berubah. Kita perlu properti tambahan: setiap pengeluaran memberi elemen terdepan, urutan kedatangan dipertahankan, dan data tidak diduplikasi. Jika ada enqueue/dequeue bersamaan, aturan transisinya harus dimasukkan ke model.

Strategi diagnosis: mulai dari kontrak; siapkan stimulus minimal; rekam state sebelum dan sesudah; cari transisi pertama yang tidak sesuai; tambahkan tes regresi. Tes yang hanya menguji nilai akhir dapat melewatkan store keliru di tengah, atau operasi yang terjadi dua kali tetapi menghasilkan nilai kebetulan sama.

Pada hardware nyata, setup/hold time, reset, perpindahan domain clock, impedansi jalur, tegangan, suhu, dan firmware dapat memengaruhi hasil. Waveform simulasi digital tidak menggantikan pengukuran fisik. Tes board harus mengikuti datasheet dan kondisi aman.

**Landasan pengetahuan.** Kesimpulan harus setara dengan bukti. Simulasi model lulus adalah bukti tentang model dan input yang diuji; bukti formal berlaku terhadap spesifikasi/asumsi; perangkat keras membutuhkan verifikasi tambahan. Label semua batas ini saat melaporkan hasil.

## Latihan bertahap (40 soal)

Kerjakan lima soal per unit secara berurutan. Nyatakan asumsi dan satuan pada perhitungan.

1. Bus 16-bit, 50 MHz, satu transfer/siklus. Hitung batas throughput.
2. Bus 64-bit, 200 MHz, payload setiap dua siklus. Hitung throughput.
3. Mengapa dua baca RX FIFO tidak harus sama?
4. STATUS=0 pada contoh MMIO. Bolehkah menganggap RX berisi byte valid?
5. Dua pemohon ingin satu bus bersama pada saat sama. Apa fungsi arbiter?
6. Periode polling 80 µs, event seragam. Hitung penantian rata-rata.
7. 500 interrupt/s, masing-masing 40 µs CPU. Berapa utilisasi?
8. ECALL RISC-V adalah interrupt atau exception?
9. FIFO penuh, byte baru datang. Apakah interrupt menjamin tak hilang?
10. CPU menutup interrupt 2 ms. Bisakah menjanjikan latency 20 µs dari sumber biasa?
11. DMA 32 KiB pada 400 MB/s; setup 8 µs, completion 2 µs. Hitung latency ideal.
12. Mengapa pointer virtual tidak otomatis alamat DMA?
13. Perangkat menulis buffer yang CPU masih cache pada sistem tidak koheren. Apa risikonya?
14. Apakah DMA koheren otomatis mengurutkan semua store descriptor?
15. Kapan buffer boleh dipakai ulang?
16. mtvec basis 0x2000, vectored, interrupt cause 9. Hitung alamat.
17. Basis 0x3000 mode vectored, exception sinkron. Alamat?
18. Apakah trap otomatis menyimpan seluruh register integer RISC-V?
19. Mengapa caller-saved ABI tidak cukup untuk aturan ISR?
20. Sebutkan minimal konteks dua proses virtual berbeda.
21. Halaman 4 KiB, VA 0x19ABC. Temukan VPN dan offset.
22. VPN 0x19 dipetakan ke PPN 0x3. Alamat fisik VA 0x19ABC?
23. VA 24-bit, halaman 1 KiB, entri 4 byte. Ukuran tabel tingkat tunggal penuh?
24. Hit ratio TLB 95%, hit total 12 ns, miss tambahan 80 ns. Rata-rata?
25. Apakah SFENCE.VMA lokal otomatis membersihkan semua hart?
26. Dua increment biasa dari 8 sama-sama membaca 8 lalu menulis 9. Hasil dan masalah?
27. Apa perbedaan atomicity dan ordering?
28. LR/SC menghasilkan status SC gagal. Apa yang tidak boleh dilakukan?
29. Producer mengirim flag sebelum data; bagaimana memperbaiki secara konseptual?
30. Mengapa cache koheren tidak menjamin ordering antarlokasi?
31. p=0,8 dan N=4 pada Amdahl ideal. Hitung speedup.
32. Bagian serial 20%. Batas speedup jika N bertambah tanpa batas?
33. Satu core memiliki dua hart; empat core berkonfigurasi sama memiliki berapa hart?
34. SIMD 8 lane dan 19 elemen; berapa kelompok jika tiap kelompok menangani maksimal 8?
35. CPU 250 µs, akselerator 80+120+90 µs. Mana lebih cepat?
36. FIFO C=3 n=3, enqueue datang. Transisi aman?
37. FIFO C=3 n=0, dequeue datang. Transisi aman?
38. Bukti occupancy saja menjamin urutan FIFO?
39. RTL simulation lulus. Apakah membuktikan timing fisik?
40. Tes akhir lulus, tetapi suatu store terjadi dua kali. Alat diagnosis apa berguna?

## Evaluasi mandiri (10 soal)

Setiap soal bernilai 4: aturan 1, langkah 2, batas kesimpulan 1. Target 32/40.

1. Bus 32-bit 125 MHz, 60% siklus payload. Hitung bandwidth; sebutkan batas model.
2. Event seragam pada interval polling 40 µs, penangan 15 µs; hitung rata-rata dan batas ideal total.
3. CPU copy 100 MB/s, DMA 500 MB/s dengan setup+completion 10 µs. Mana untuk 1000 byte?
4. Descriptor siap ditulis sebelum panjang, lalu perangkat membaca panjang lama. Jelaskan perbaikan.
5. mtvec basis 0x8000, vectored, cause interrupt 11 dibanding exception 11.
6. VA 0x7F123, halaman 4 KiB, PPN 0x4, izin hanya baca. Temukan PA dan hasil store.
7. Mengapa mengganti PTE lalu menyerahkan frame lama ke proses lain tanpa koordinasi berbahaya?
8. Model dua hart increment masing-masing 50 kali dengan atomic RMW, awal 7, tak ada overflow. Berapa akhir?
9. Program p=0,9, N=8, overhead 0,05. Hitung speedup model.
10. Rancang 3 properti selain hasil akhir untuk DMA/FIFO pengirim.

## Solusi latihan

1. 16/8×50 juta=100 MB/s.
2. 8×200 juta/2=800 MB/s.
3. Setiap baca dapat mengeluarkan elemen; akses memiliki efek samping.
4. Tidak; kontrak data siap belum terpenuhi.
5. Memilih satu transaksi sesuai kebijakan untuk menghindari penggerak bersamaan.
6. 80/2=40 µs, belum termasuk layanan.
7. 500×40×10^-6=0,02=2%.
8. Exception sinkron yang sengaja diminta.
9. Tidak, perlu kontrak backpressure atau penangan overflow.
10. Tidak tanpa mekanisme khusus, karena event bisa menunggu hingga CPU dapat melayani.
11. 32768/(400×10^6) detik =81,92 µs, total 91,92 µs.
12. MMU dan IOMMU dapat memiliki translasi berbeda, mapping ditentukan platform.
13. CPU dapat membaca salinan lama; perlu mekanisme sync sesuai API.
14. Tidak, visibilitas dan ordering adalah hal berbeda.
15. Setelah completion sah, transfer kepemilikan/sync selesai, dan tiada akses perangkat tersisa.
16. 0x2000+36=0x2024.
17. 0x3000, karena offset cause hanya untuk interrupt.
18. Tidak; penangan perangkat lunak harus menjaga register yang diperlukan.
19. Interrupt bukan panggilan biasa; program mungkin memakai register caller-saved saat terputus.
20. PC, register relevan, state privilege/CSR, konteks translasi, dan keadaan lain yang dipakai.
21. VPN 0x19, offset 0xABC.
22. 0x3ABC.
23. 2^(24−10)×4=65536 byte=64 KiB.
24. 12+0,05×80=16 ns.
25. Tidak. Koordinasi antarhart diperlukan sesuai lingkup.
26. 9 bukan 10, lost update.
27. Atomicity membatasi pemecahan efek operasi; ordering mengatur observasi urutan akses.
28. Tidak boleh menganggap store berhasil; tangani status sesuai algoritme.
29. Tulis data dulu lalu publikasi release; consumer memakai acquire yang cocok sebelum membaca.
30. Koherensi lokasi yang sama tidak menentukan semua relasi antara lokasi berbeda.
31. 1/(0,2+0,8/4)=2,5.
32. 1/0,2=5.
33. 8 hart, sesuai asumsi.
34. ceil(19/8)=3, kelompok terakhir 3 elemen aktif.
35. CPU, 250 melawan 290 µs.
36. Tolak/tahan enqueue; n tetap 3 sampai ada slot.
37. Tolak/tahan dequeue; jangan kurangi menjadi −1.
38. Tidak, perlu properti urutan/data.
39. Tidak; timing fisik memerlukan analisis/pengukuran yang sesuai.
40. Trace event dan state, lalu assertion jumlah store tepat satu.

## Solusi evaluasi

1. 4×125 juta×0,6=300 MB/s. Tidak menentukan latency, overhead lain atau pola transaksi.
2. 20+15=35 µs; mendekati 55 µs tanpa overhead atau antrean.
3. CPU 10 µs; DMA 2+10=12 µs. CPU lebih cepat pada model seri.
4. Siapkan semua field; sinkronisasi ordering sesuai API/platform; baru publish ownership/doorbell; tunggu completion sebelum recycle.
5. Interrupt 0x802C, exception 0x8000. Keadaan kembali ditangani sesuai cause/CSR.
6. 0x4123; store ditolak karena izin. Alamat fisik hasil hitungan tidak menghapus pemeriksaan izin.
7. Hart lain mungkin memegang translasi lama; harus sinkronisasi translasi sesuai cakupan dan tunggu konfirmasi sebelum recycle.
8. 7+100=107. Dengan RMW indivisibel tiap increment menyumbang 1.
9. 1/(0,1+0,9/8+0,05)=1/0,2625≈3,810.
10. Contoh: occupancy selalu dalam batas; setiap descriptor selesai tepat sekali; CPU tidak mengakses buffer selama device-owned; uji batas dan error. Tiga properti terpisah diperlukan.

## Kredit dan batas sumber

- K29 MIT 6.004, Chris Terman: [L16 Virtual Memory](https://computationstructures.org/lectures/vm/vm.html), [L17 Virtualizing the Processor](https://computationstructures.org/lectures/virtual/virtual.html), [L18 Devices and Interrupts](https://computationstructures.org/lectures/interrupts/interrupts.html), [L19 Concurrency and Synchronization](https://computationstructures.org/lectures/synchronization/synchronization.html), [L20 System-level Communication](https://computationstructures.org/lectures/communications/communications.html), L21 Parallel Processing (rangkaian kuliah yang sama). Model perhitungan, alamat dan desain latihan adalah asli.
- K19 RISC-V 20240411, [Machine-Level ISA](https://docs.riscv.org/reference/isa/v20240411/priv/machine.html), Supervisor-Level ISA (satp, SFENCE.VMA), [A Extension](https://docs.riscv.org/reference/isa/v20240411/unpriv/a-st-ext.html), [RVWMO](https://docs.riscv.org/reference/isa/v20240411/unpriv/rvwmo.html), [RV32I](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html): contoh privilege, trap dan ordering.
- K31 [RISC-V psABI, register/konvensi pemanggilan](https://riscv-non-isa.github.io/riscv-elf-psabi-doc/): hanya membedakan ABI panggilan biasa dari batas trap, bukan aturan lengkap handler.
- Referensi primer tambahan [Linux Kernel 6.1 Dynamic DMA mapping guide](https://docs.kernel.org/6.1/core-api/dma-api-howto.html): mapping, arah DMA, sinkronisasi buffer dan coherent/streaming mappings. Ini bukan spesifikasi universal DMA.

Bab ini tidak mengklaim pengujian perangkat nyata, conformance RISC-V, implementasi kernel atau uji benchmark. Semua nilai waktu adalah contoh matematis dengan asumsi yang disebutkan.
