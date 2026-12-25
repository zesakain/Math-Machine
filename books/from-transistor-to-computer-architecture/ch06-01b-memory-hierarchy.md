# Bab 6.1 B — Persistensi, organisasi dan kinerja memori

Kapasitas, latensi, bandwidth dan retensi adalah ukuran berbeda. Memori yang besar belum tentu cepat; memori yang menyimpan data tanpa daya belum tentu menjamin bahwa setiap tulis yang baru diterima sudah bertahan terhadap kehilangan daya.

## TCA06.05 — ROM, flash dan persistensi

ROM berarti *read-only memory*, memori hanya baca dalam kontrak operasi normal. Jika isi tetap, ROM logis merupakan fungsi alamat ke kata:

```math
y=f(a).
```

Dengan $k$ bit alamat dan $w$ bit keluaran, tabel penuh memuat $2^k$ kata $w$ bit. ROM dapat dipakai sebagai implementasi fungsi kombinatorial: alamat adalah vektor input, kata adalah hasil. Contoh tabel dua input $a,b$ menghasilkan dua output XOR dan AND:

| a | b | XOR | AND |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Decoder memilih satu baris dan jaringan tetap mengeluarkan kata baris tersebut. Implementasi fisik dapat berupa sambungan tetap atau sel yang diprogram. Perubahan alamat tetap memerlukan delay; decoder dapat mengalami glitch sebelum keluaran stabil.

Kata ROM tidak selalu berarti tidak dapat diubah sama sekali pada tingkat teknologi. Mask ROM diprogram melalui proses manufaktur; teknologi program-once dapat diprogram sekali; teknologi memori dapat diprogram ulang menyediakan mekanisme khusus pengubahan. Dari sudut pandang antarmuka, area flash yang digunakan untuk firmware dapat disajikan hanya baca selama eksekusi walaupun prosedur pembaruan firmware berbeda.

Flash merupakan penyimpanan nonvolatil. Pada model floating-gate klasik, muatan pada konduktor terisolasi memengaruhi ambang konduksi transistor. Membaca keadaan berarti mengindra perbedaan respons. Teknologi lain dapat memakai penyimpanan muatan pada lapisan perangkap; prinsip penyimpanan nonvolatil tidak berarti satu struktur fisik universal.

Jika sel dapat membedakan $2^b$ rentang keadaan secara reliabel, ia dapat menyandikan $b$ bit. Empat level membentuk dua bit, delapan tiga bit, enam belas empat bit. Lebih banyak level dalam rentang tegangan yang terbatas dapat mengurangi margin antara keadaan; kompleksitas program, pembacaan, koreksi kesalahan dan retensi perlu dipertimbangkan. Ini tidak membuktikan bahwa semua sel dengan lebih banyak bit selalu mempunyai suatu besaran latency tertentu.

Pada NAND flash, data diorganisasikan menjadi halaman dan blok. Program data lazimnya per halaman (aturan program parsial bergantung perangkat), sedangkan erase terjadi per blok, bukan menghapus sembarang satu byte begitu saja. Jika halaman yang sudah diprogram harus diganti, pengendali dapat menulis data baru ke halaman bebas dan mengubah pemetaan alamat logis. Halaman lama menjadi usang. Saat mengumpulkan kembali ruang, salin data yang masih diperlukan dari suatu blok sebelum menghapusnya.

Contoh ilustratif: satu blok memiliki empat halaman, awalnya semua valid. Jika satu halaman perlu diganti, pengendali dapat menyimpan versi baru di lokasi lain, bukan menghapus tiga halaman valid lain. Ketika blok lama dihapus, tiga halaman valid yang tersisa perlu dipindahkan jika belum tersedia salinan yang sah. Jadi satu perubahan logis dapat menyebabkan lebih dari satu penulisan fisik.

Wear leveling menyebarkan penggunaan siklus program/erase agar blok tertentu tidak menerima seluruh beban. Error correction dan pengelolaan blok buruk juga penting. Nonvolatil tidak berarti umur tulis tak terbatas atau retensi selamanya.

**Persistensi dan durability.** Nonvolatil berarti medium dirancang mempertahankan data setelah daya hilang dalam kondisi spesifikasi. Durability transaksi merupakan jaminan lebih luas bahwa data yang dianggap selesai telah mencapai keadaan yang dapat dipulihkan berdasarkan kontrak sistem. Jika pengendali masih menahan tulisan dalam buffer volatil, kehilangan daya dapat membuang tulisan itu walaupun media NAND nonvolatil. Jangan mengasumsikan sinyal “write accepted” identik dengan “durable commit”. Semantik penyimpanan harus melihat cache, controller, prosedur sinkronisasi dan proteksi daya.

HDD juga merupakan media nonvolatil dengan prinsip fisik magnetisasi. Waktu akses acak dapat dipengaruhi gerakan kepala baca-tulis dan rotasi, sementara transfer berurutan setelah posisi tercapai dapat jauh lebih efisien. Angka waktu nyata tergantung perangkat dan beban, bukan satu nilai universal.

## TCA06.06 — Kapasitas, organisasi bank dan alignment

Satu byte biasanya delapan bit dalam arsitektur yang digunakan di bab ini. Kapasitas mentah $N$ kata dengan lebar $w$ bit:

```math
C_{\rm bit}=Nw,\qquad C_{\rm byte}=Nw/8.
```

Jika $w$ bukan kelipatan delapan, kapasitas byte dalam rumus merupakan nilai ekuivalen; organisasi fisik mungkin tidak menyajikan setiap fraksi byte sebagai alamat.

Satuan biner: $1$ KiB $=2^{10}$ byte; $1$ MiB $=2^{20}$ byte. Satuan SI: $1$ kB $=1000$ byte dan $1$ MB $=10^6$ byte. Bedakan Mb (megabit) dan MB (megabyte). Selisih satuan dapat mengubah perhitungan kapasitas maupun throughput.

Jika sistem byte-addressed memiliki $a$ bit alamat, ia dapat membedakan maksimal $2^a$ alamat byte. Ini ukuran ruang alamat teoretis, bukan jumlah RAM fisik terpasang. Sebagian rentang mungkin tidak dipetakan atau ditujukan ke perangkat. Jika word-addressed, satu alamat berarti satu kata, bukan satu byte.

Contoh 1024 kata lebar 32 bit = 4096 byte =4 KiB. Dalam model word-addressed diperlukan 10 bit untuk indeks kata. Jika seluruh byte dapat diindeks individual, diperlukan 12 bit untuk 4096 alamat byte.

*Alignment* (penjajaran) berarti letak awal objek memenuhi batas yang sesuai. Alamat byte $A$ aligned terhadap batas $B>0$ jika $A\bmod B=0$. Untuk ukuran objek empat byte, mulai di alamat 16 aligned terhadap empat; mulai di 18 tidak aligned.

Misal transfer unit fisik 8 byte, alamat 6 dan panjang 4 byte: jangkau alamat 6,7,8,9. Sebagian berada dalam blok byte 0–7 dan sebagian dalam blok 8–15. Operasi dapat membutuhkan dua unit transfer dalam model tersebut. Arsitektur nyata berbeda: sebagian mendukung akses tidak aligned langsung, sebagian memecah atau melarang akses tertentu. Alignment tidak otomatis menjamin hanya satu transaksi jika ukuran objek lebih besar dari satu unit transfer.

Bank berarti kelompok lokasi yang dapat memiliki sumber daya akses internal tersendiri. Contoh empat bank interleaved dengan indeks kata $j$:

```math
b=j\bmod4,\qquad r=\lfloor j/4\rfloor.
```

Lokasi j berturut-turut 0,1,2,3 berada di bank berbeda; j=4 kembali ke bank 0 pada offset 1. Tidak sama dengan organisasi hierarkis sebelumnya yang menggunakan bagian tinggi alamat sebagai pemilih modul. Untuk perbankan yang membagi berdasarkan bit rendah, rumus ini menyebarkan akses berurutan.

Bila satu bank dapat melayani satu permintaan per slot dan empat bank bekerja independen, empat permintaan ke bank berbeda dapat diselesaikan bersama dalam satu slot pada model ideal. Empat permintaan dengan indeks kata 0,4,8,12 semuanya bank 0, membutuhkan setidaknya empat slot. Ini bank conflict, bentrok pemakaian sumber daya internal.

Ukuran bank, pengaturan alamat dan paralelisme berbeda dari jumlah port. Controller fisik dapat membatasi bandwidth total, sehingga menambah bank tidak otomatis melipatgandakan throughput nyata.

## TCA06.07 — Latensi memori, bandwidth dan burst

Latensi adalah selang waktu suatu permintaan dari titik awal yang didefinisikan sampai hasil atau komit teramati. Pastikan definisi: sejak submission (diajukan), sejak mulai dilayani, sampai data tersedia, atau sampai write durable? Ukuran berbeda tidak boleh dicampur.

Bandwidth adalah jumlah data yang dapat dipindahkan per satuan waktu. Misalnya 8 byte setiap 2 ns memberi laju ideal

```math
R=\frac{8}{2\times10^{-9}}=4\times10^9\ {\rm byte/s}=4\ {\rm GB/s}.
```

Tinggi bandwidth tidak berarti tiap permintaan memiliki latency rendah. Banyak permintaan dapat dilayani bertumpang tindih sehingga throughput agregat besar meski tiap permintaan menunggu lama.

Burst adalah transfer sekumpulan unit berurutan yang memanfaatkan satu rangkaian akses awal. Model sederhana: waktu hingga unit pertama selesai $L$, lalu setiap unit tambahan selesai setiap $t$.

Untuk $m\ge1$ unit, waktu selesai seluruhnya:

```math
T(m)=L+(m-1)t.
```

Jika tiap unit $w$ byte, bandwidth efektif transfer:

```math
R(m)=\frac{mw}{L+(m-1)t}.
```

Ketika $m\to\infty$ dan $t>0$, laju mendekati $w/t$. Jika permintaan hanya satu unit, laju efektif $w/L$. Ini efek amortisasi biaya awal.

Contoh hipotetis $L=30$ ns, $t=2$ ns, unit 8 byte. Satu unit: $8/30$ byte/ns sekitar 0,267 GB/s. Delapan unit: waktu 44 ns, bandwidth $64/44\approx1{,}455$ GB/s. Batas model burst panjang 4 GB/s. Jika hanya data unit pertama yang dibutuhkan, mengambil unit lain tidak memperbaiki latency pertama; bahkan dapat membuang bandwidth.

Pada model layanan satu server tanpa overlap, satu permintaan memerlukan 50 ns; 20 permintaan berurutan selesai dalam 1000 ns. Pada pipeline ideal dengan initiation interval 5 ns dan latency masing-masing 50 ns, waktu permintaan ke-20 selesai sejak permintaan pertama dimulai adalah $50+19(5)=145$ ns. Latensi masing-masing masih 50 ns, tetapi throughput steady-state 1 per 5 ns. Ini hanya model tanpa stall dan dengan sumber daya mencukupi.

Rata-rata tidak membatasi seluruh sampel individual. Contoh 9 akses 10 ns dan satu akses 210 ns: rata-rata $(9(10)+210)/10=30$ ns, maksimum 210 ns. Distribusi, tail, dan kondisi beban memengaruhi interpretasi. Angka benchmark harus menyebut ukuran transfer, pola alamat, topologi, queue depth, tingkat concurrency, cache, dan metrik waktu yang diukur.

## TCA06.08 — Hierarki register, cache, RAM dan penyimpanan

Hierarki menyatukan tingkat penyimpanan yang mempunyai trade-off berbeda.

- Register menyimpan sedikit data yang langsung dipakai datapath.
- Cache menyimpan salinan blok dari tingkat bawah yang kemungkinan digunakan kembali.
- Main memory umumnya menyediakan kapasitas lebih besar, sering menggunakan DRAM.
- Penyimpanan nonvolatil menyediakan retensi jangka panjang, misalnya SSD flash atau HDD.

Daftar ini merupakan pola umum, bukan batas mutlak arsitektur. Ada memori yang dikelola eksplisit oleh perangkat lunak, cache otomatis, dan berbagai organisasi campuran.

*Locality* (lokalitas) menjelaskan mengapa cache dapat berguna. Lokalitas temporal: lokasi yang baru dipakai cenderung dipakai kembali. Lokalitas spasial: lokasi dekat yang diakses sekarang cenderung ikut dipakai. Contoh akses elemen berturut-turut array memiliki lokalitas spasial, dan mengulang penjumlahan data yang sama memiliki lokalitas temporal.

Working set (himpunan kerja) adalah kumpulan lokasi yang direferensi dalam suatu interval aktivitas. Jika cache dapat memuat banyak himpunan kerja dan pemetaan/aturan penggantian tidak membuat bentrok berlebihan, banyak akses dapat dilayani di tingkat cepat. Namun program yang melompat-lompat atau mengakses lebih banyak data daripada kapasitas cache mungkin memiliki hit rate rendah.

Cache hit berarti data yang diminta ditemukan valid di cache. Cache miss berarti harus mencari atau mengambil dari tingkat bawah. Salinan berpotensi berubah: kebijakan tulis dan sinkronisasi antar komponen menentukan bagaimana data dijaga konsisten. Detail tag/index/offset, replacement, write-through/write-back, coherence dan virtual memory dipelajari kemudian; di sini hanya gambaran dasar dan model rata-rata.

Anggap setiap akses selalu memeriksa cache dengan waktu $H$. Dengan peluang miss $m$ (fraksi antara nol dan satu), biaya tambahan tingkat bawah $P$ konstan. Waktu rata-rata:

```math
\operatorname{AMAT}=(1-m)H+m(H+P)=H+mP.
```

AMAT singkatan *average memory access time*. Perhatikan $P$ adalah biaya tambahan, bukan waktu total miss. Jika yang diberikan adalah waktu total miss $M$, bentuknya $(1-m)H+mM$.

Contoh hipotetis $H=3$ ns, $P=60$ ns, hit rate 95% sehingga $m=0{,}05$. AMAT $3+0{,}05(60)=6$ ns. Akses miss sendiri tetap 63 ns. Tidak berarti seluruh akses selesai 6 ns.

Untuk dua tingkat cache serial, $H_1,H_2$ waktu pencarian lokal dan $m_1,m_2$ rasio miss masing-masing, dengan $m_2$ diukur dari permintaan yang benar-benar sampai pada L2. Biaya tingkat bawah terakhir $P$:

```math
\operatorname{AMAT}=H_1+m_1(H_2+m_2P).
```

Jangan mencampur local miss rate L2 dengan rasio global semua CPU references. Perkalian $m_1m_2$ merupakan fraksi yang melewati kedua tingkat dalam model tersebut.

Contoh $H_1=1$ ns, $m_1=0{,}1$, $H_2=4$ ns, $m_2=0{,}2$, $P=80$ ns. Maka AMAT $1+0{,}1(4+0{,}2(80))=3$ ns. Fraksi akses yang mencapai DRAM $0{,}02$. Model ini tidak memasukkan overlap, bandwidth bottleneck, prefetch, antrean, pergantian dirty block, atau variasi hit/miss penalty. Nilai prediksi harus dinilai dengan data beban nyata.

**Epistemologi.** Hierarki memberi harapan kinerja rata-rata baik tanpa menjanjikan tiap akses sama cepat. Untuk workload sensitif tail latency, periksa worst-case relevan, distribusi dan jaminan kontrak, bukan AMAT saja.

## Latihan bertahap

1. Apa singkatan ROM?
2. ROM 5 bit alamat dan 3 bit output membutuhkan berapa lokasi dan bit konten tabel penuh?
3. Apakah ROM selalu memiliki output tanpa delay?
4. Apakah read-only dalam mode operasi normal berarti medium pasti tidak pernah dapat diprogram ulang?
5. Berapa keadaan berbeda untuk menyandikan 3 bit per sel?
6. Empat level menyandikan berapa bit?
7. Mengapa level tambahan menuntut perhatian margin tegangan?
8. Pada NAND, apa beda page program dan block erase?
9. Apa yang dilakukan wear leveling?
10. Apakah flash nonvolatil menjamin setiap write accepted sudah durable?
11. Apa mekanisme penyimpanan dasar HDD?
12. Memori 512 kata 32 bit mempunyai berapa byte?
13. Ubah 2048 byte ke KiB.
14. Ubah 2 MB SI ke byte.
15. Ubah 2 MiB ke byte.
16. Berapa byte ekuivalen 80 megabit SI?
17. Alamat byte 20 aligned terhadap batas 4?
18. Alamat byte 22 aligned terhadap batas 4?
19. Transfer unit 8 byte, objek empat byte dari alamat 7: berapa blok disentuh?
20. Objek 16 byte pada alamat 16, unit 8 byte: berapa blok disentuh?
21. Sistem byte-addressed 12 bit memiliki berapa alamat teoretis?
22. Apakah semua alamat fisik pasti dipasangi RAM jika ruang alamat 32 bit?
23. Memori empat bank interleaved: indeks 13 masuk bank dan offset mana?
24. Pada bank soal 23, indeks 2,6,10 menimbulkan apa?
25. Pada model satu permintaan per bank per slot, 0,1,2,3 selesai paling awal dalam berapa slot?
26. 0,4,8,12 selesai paling awal dalam berapa slot?
27. Apa beda latency dan bandwidth?
28. Perangkat mentransfer 16 byte setiap 4 ns, bandwidth ideal?
29. Burst $L=20$ ns, $t=3$ ns, lima unit: waktu penyelesaian?
30. Tiap unit soal 29 lebar 8 byte, bandwidth efektif?
31. Pada $w=16$ byte dan $t=2$ ns, berapa batas bandwidth burst panjang?
32. Pipeline latency 60 ns, interval 10 ns, lima permintaan selesai dalam berapa waktu sejak pertama mulai?
33. Apakah pipeline soal 32 mengubah latency setiap permintaan menjadi 10 ns?
34. Apa beda lokalitas spasial dan temporal?
35. Apa arti cache hit?
36. Apa arti working set?
37. Cache H=2 ns, penalty P=50 ns, miss 10%. AMAT?
38. Pada soal 37, berapa waktu satu miss menurut model?
39. Jika semua akses miss, apakah AMAT model itu lebih kecil daripada langsung akses tingkat bawah dengan waktu 50 ns?
40. Dua cache serial dengan miss L1 20%, local miss L2 10%, berapa fraksi akses global yang mencapai tingkat bawah?

## Pembahasan latihan

**1.** Read-only memory.

**2.** $2^5=32$ lokasi, $32(3)=96$ bit isi.

**3.** Tidak, decoder dan jalur keluaran mempunyai delay.

**4.** Tidak, antarmuka operasi normal dapat memberlakukan baca saja walaupun prosedur terpisah memungkinkan update firmware.

**5.** $2^3=8$.

**6.** Dua.

**7.** Semakin banyak rentang keadaan dalam jangkauan fisik tetap, jarak antarrentang dapat lebih kecil; pembacaan dan retensi memerlukan margin.

**8.** Program lazimnya bekerja pada halaman, erase pada blok yang mengandung banyak halaman. Ukuran persis dan aturan bergantung perangkat.

**9.** Menyebarkan siklus program/erase supaya blok tertentu tidak menerima semua keausan.

**10.** Tidak, data bisa masih berada di buffer volatil atau belum mencapai kondisi yang dijamin kontrak persistensi.

**11.** Magnetisasi medium, dibaca/diubah kepala baca-tulis.

**12.** $512(32)/8=2048$ byte.

**13.** 2 KiB.

**14.** 2.000.000 byte.

**15.** $2(2^{20})=2.097.152$ byte.

**16.** $80.000.000/8=10.000.000$ byte.

**17.** Ya, sisa pembagian nol.

**18.** Tidak, sisa dua.

**19.** Dua, alamat 7 di blok 0 dan 8–10 di blok 1.

**20.** Dua, karena 16 byte mencakup 16–31, dua blok delapan byte.

**21.** $2^{12}=4096$ alamat.

**22.** Tidak; ruang alamat abstrak berbeda dari lokasi yang dipetakan atau dipasangi RAM.

**23.** Bank $13\bmod4=1$, offset $\lfloor13/4\rfloor=3$.

**24.** Ketiganya bank 2; bentrok bank dalam model satu layanan per slot.

**25.** Satu slot pada kondisi ideal.

**26.** Empat slot.

**27.** Latensi adalah durasi per permintaan; bandwidth adalah data per satuan waktu.

**28.** $16/4=4$ byte/ns $=4$ GB/s ideal.

**29.** $20+4(3)=32$ ns.

**30.** $5(8)/32=1{,}25$ GB/s.

**31.** $16/2=8$ GB/s.

**32.** $60+4(10)=100$ ns.

**33.** Tidak, 10 ns adalah interval mulai, latency tetap 60 ns.

**34.** Spasial mengacu alamat berdekatan; temporal penggunaan kembali alamat yang sama dalam waktu dekat.

**35.** Data valid yang diminta ditemukan di cache.

**36.** Kumpulan lokasi yang dipakai dalam interval aktivitas tertentu.

**37.** $2+0{,}1(50)=7$ ns.

**38.** $2+50=52$ ns.

**39.** Tidak, semua miss menghasilkan 52 ns, lebih besar daripada 50 ns jika perbandingan menggunakan model serial yang sama.

**40.** $0{,}2(0{,}1)=0{,}02$ atau 2%.

## Evaluasi mandiri

Empat poin setiap soal, target 32 dari 40.

1. ROM tabel penuh mengimplementasikan fungsi tujuh bit input dan lima bit output. Hitung ukuran konten dan jelaskan peran decoder.
2. NAND blok berisi empat halaman valid. Salah satu diperbarui di lokasi baru. Jelaskan mengapa penghapusan blok lama memerlukan perhatian data tiga halaman lain dan akibatnya pada penulisan fisik.
3. Sebuah media flash nonvolatil menerima perintah tulis, tetapi controller masih memiliki data dalam buffer volatil. Bolehkah kita menyimpulkan data tahan kehilangan daya? Jelaskan.
4. Memori memiliki $2^{18}$ kata 32 bit. Hitung kapasitas MiB, bit alamat kata, bit alamat byte bila setiap byte terindeks.
5. Akses panjang 12 byte dimulai alamat 14, unit transfer 8 byte. Sebut setiap blok tersentuh; apakah aligned pada 4 byte?
6. Delapan bank interleaved dengan $b=j\bmod8$. Tentukan bank untuk indeks 5,13,21,29 dan 5,6,7,8. Jika tiap bank satu permintaan per slot, bandingkan waktu layanan ideal.
7. Transfer burst 16 unit masing-masing 16 byte, $L=40$ ns, $t=4$ ns. Hitung waktu selesai, bandwidth efektif, dan batas asimtotik.
8. Ada 100 permintaan, masing-masing latency 80 ns, interval mulai 5 ns pada pipeline ideal. Hitung waktu selesai seluruh batch. Bandingkan tanpa overlap.
9. Cache $H=4$ ns, $P=80$ ns. Berapa hit rate minimum untuk AMAT paling banyak 12 ns? Apakah ini batas latency setiap akses?
10. L1 $H_1=2$ ns dan $m_1=0{,}05$; L2 $H_2=10$ ns dan local miss $m_2=0{,}4$; biaya bawah $P=100$ ns. Hitung AMAT dan fraksi global yang mencapai bawah. Nyatakan dua asumsi penting.

## Pembahasan evaluasi

**1.** $2^7=128$ lokasi, masing-masing lima bit, total 640 bit isi tabel. Decoder tujuh input memilih satu dari 128 baris; baris terpilih menentukan lima keluaran. Delay dan rangkaian periferal tidak terwakili hitungan bit tersebut.

**2.** Erase berlaku satu blok fisik, sehingga tiga halaman valid lain juga akan terhapus. Controller perlu mempertahankan/memindahkan data itu sebelum erase jika belum memiliki salinan aman. Pembaruan satu halaman logis dapat menyebabkan penulisan tambahan untuk memindahkan data valid. Ini meningkatkan penggunaan media dibanding jumlah tulisan logis saja.

**3.** Tidak. Nonvolatil hanya sifat retensi medium ketika data sudah tersimpan sah. Jika perintah baru pernah diterima buffer volatil, hilangnya daya dapat menghapus buffer sebelum program NAND selesai. Butuh kontrak durability/flush dan proteksi daya yang sesuai untuk menyimpulkan persistensi transaksi.

**4.** Kapasitas $2^{18}\cdot4=2^{20}$ byte =1 MiB. Alamat kata 18 bit; bila setiap byte dapat diindeks, alamat 20 bit. Ukuran fisik nyata bisa punya overhead tambahan.

**5.** Alamat 14 sampai 25 inklusif. Blok 8–15,16–23,24–31 disentuh (tiga blok). Alamat awal 14 mempunyai sisa 2 modulo 4, tidak aligned pada 4 byte.

**6.** Pertama semua bank 5, karena masing-masing berbeda kelipatan delapan. Perlu empat slot ideal. Kedua memilih bank 5,6,7,0, berbeda, sehingga satu slot ideal bila koneksi dan sumber daya lain memungkinkan.

**7.** $T=40+15(4)=100$ ns. Jumlah data $16(16)=256$ byte, sehingga bandwidth $256/100=2{,}56$ GB/s. Batas burst panjang $16/4=4$ GB/s. Angka hipotetis model, bukan benchmark.

**8.** $80+99(5)=575$ ns. Tanpa overlap, $100(80)=8000$ ns. Pipeline memperbaiki throughput batch dalam model, tidak mengurangi latency masing-masing 80 ns.

**9.** $4+80m\le12$ memberi $80m\le8$, jadi $m\le0{,}1$. Hit rate $h=1-m\ge0{,}9$ atau minimal 90%. Miss sendiri memerlukan $4+80=84$ ns, sehingga AMAT bukan batas latency tiap akses.

**10.** $\operatorname{AMAT}=2+0{,}05(10+0{,}4(100))=2+2{,}5=4{,}5$ ns. Fraksi global mencapai tingkat bawah $0{,}05(0{,}4)=0{,}02$ atau 2%. Asumsi: setelah miss, akses tingkat berikutnya terjadi serial dan menambah biaya yang dinyatakan; rasio L2 lokal terhadap akses yang sampai ke L2, bukan semua akses CPU. Tidak memasukkan overlap maupun biaya write-back tambahan.

## Kredit dan batas cakupan sumber

Chris Terman, MIT 6.004 Computation Structures, Spring 2017, [§4.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c4/c4s1/) (ROM synthesis dan decoder), [§7.1](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c7/c7s1/) (latency, throughput dan pipeline), [§14.1](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/) (flash/HDD, row accesses, hierarki, locality, hit/miss dan AMAT). Sumber primer tambahan: Micron, [Client vs. Data Center SSDs, hlm. 2](https://www.micron.com/content/dam/micron/global/public/products/technical-marketing-brief/client-vs-enterprise-performance-use-cases-tech-brief.pdf) untuk page/block erase dan garbage collection, serta [Choosing the Right NAND](https://www.micron.com/products/storage/nand-flash/choosing-the-right-nand) untuk tingkat sel dan pengelolaan media.

Perhitungan alignment, interleaving bank, burst dan durability adalah pengayaan model konseptual; latihan dan angka hipotetis disusun orisinal. Tidak mengklaim timing atau endurance perangkat tertentu. Algoritme cache detail, perangkat virtual memory dan coherence tidak dinyatakan selesai dalam bagian fondasi ini.
