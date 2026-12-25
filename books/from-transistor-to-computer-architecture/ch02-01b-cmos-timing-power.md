# Bab 2.1 B — Gerbang kompleks, delay, energi dan implementasi

Satu inverter mempunyai dua transistor. Namun komputer membutuhkan jaringan yang bisa melakukan banyak fungsi dengan waktu dan energi yang masuk akal. Kita akan memperluas aturan gerbang komplementer tanpa kehilangan keterbacaan.

## TCA02.06 — Gerbang kompleks, AOI/OAI dan batas topologi

AOI adalah singkatan AND–OR–Invert. OAI adalah OR–AND–Invert. Nama menunjukkan urutan operasi logika yang digabung dalam satu jaringan transistor statis.

Ambil fungsi:

```math
Y=\neg((A\land B)\lor C).
```

Jaringan pull-down harus aktif jika A dan B satu, atau C satu. Susun dua nMOS A/B seri, paralel dengan nMOS C.

Jaringan pull-up adalah dualnya: pMOS A/B paralel, seri dengan pMOS C. Kondisi aktifnya:

```math
(\neg A\lor\neg B)\land\neg C
=\neg((A\land B)\lor C).
```

Ada tiga transistor nMOS dan tiga pMOS: enam untuk bentuk contoh. Jika C=1, output nol untuk semua A,B. Jika C=0, fungsi NAND(A,B).

| A | B | C | Y |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 0 |

Untuk fungsi OAI $Y=\neg((A\lor B)\land C)$, kebalikannya: jaringan nMOS A/B paralel, seri C; jaringan pMOS A/B seri, paralel C.

### Batas satu gerbang complementary

Dengan masukan langsung A, B dan seterusnya pada gate, jaringan pull-down seri-paralel nMOS bersifat monoton terhadap kenaikan bit. Menambah bit satu tidak dapat memutus jalur nMOS yang sebelumnya aktif.

Output logika negasinya bersifat non-increasing pada setiap input. AND bukan fungsi demikian: jika B=1, menaikkan A dari 0 ke 1 menaikkan output. XOR juga bisa menaikkan atau menurunkan hasil bergantung masukan lain.

Karenanya, satu pasangan pull-down/pull-up dengan asumsi input langsung tidak otomatis dapat mengimplementasi seluruh fungsi. Kita perlu inverter tambahan, masukan yang telah dikomplemen atau jaringan gerbang lain. Secara abstrak NAND universal, tetapi universalitas jaringan tidak sama dengan kemampuan satu gerbang.

**Epistemologi.** Bukti monotonicity didasarkan pada topologi sakelar ideal; ia tidak menuntut transistor nyata mempunyai arus monoton tanpa pengecualian pada seluruh kondisi. Ukuran area dan delay perlu karakterisasi teknologi.

## TCA02.07 — Kapasitansi beban, sizing dan delay gerbang

*Load* (beban) dalam model gerbang berarti elemen listrik yang harus digerakkan keluaran, termasuk simpul dan gate transistor tahap berikutnya. *Sizing* berarti menentukan ukuran transistor untuk memenuhi kinerja.

Ketika inverter menarik output turun, muatan beban mengalir lewat nMOS yang aktif. Model satu resistor dan satu kapasitor dari Bab 1 memberi waktu mencapai ambang keluaran rendah VOL dari VDD:

```math
t_{\mathrm{fall}}=R_nC_L\ln\left(\frac{V_{\mathrm{DD}}}{V_{\mathrm{OL}}}\right).
```

Pengisian melalui pMOS dari nol sampai VOH memberi:

```math
t_{\mathrm{rise}}=R_pC_L\ln\left(\frac{V_{\mathrm{DD}}}{V_{\mathrm{DD}}-V_{\mathrm{OH}}}\right).
```

Kedua formula mengandaikan ambang di antara 0 dan VDD, input sudah berpindah ideal, R konstan dan C linear.

**Contoh.** Model VDD=1 V, VOL=0,1 V, VOH=0,9 V, Rn=2 kΩ, Rp=3 kΩ, CL=10 fF.

```math
R_nC_L=20\ \mathrm{ps},\qquad R_pC_L=30\ \mathrm{ps}.
```

```math
t_{\mathrm{fall}}=20\ln 10\approx46.05\ \mathrm{ps}.
```

```math
t_{\mathrm{rise}}=30\ln 10\approx69.08\ \mathrm{ps}.
```

Ini estimasi waktu model setelah input berubah seketika. Spesifikasi propagation delay sebenarnya perlu mempertimbangkan gelombang input, definisi threshold, variasi beban dan PVT; bukan mengambil nilai nominal ini sebagai jaminan.

Memperlebar transistor dapat meningkatkan arus drive dan mengurangi resistansi efektif dalam model tertentu. Namun gate transistor yang diperlebar umumnya menambah kapasitansi yang harus digerakkan tahap sebelumnya. Mengurangi delay satu tahap dapat memperlambat tahap lain.

Misalkan model buatan memiliki beban C=X+C0, dengan X proporsional lebar transistor berikutnya. Penggerak tahap sekarang membutuhkan waktu sebanding R(X+C0). Bila transistor berikutnya menjadi dua kali lebih lebar, waktu tahap berikutnya mungkin membaik, tetapi beban tahap sekarang bertambah. Tujuan optimasi adalah keseluruhan jalur, bukan hanya satu gerbang.

## TCA02.08 — Switching energy dan daya dinamis

*Energy* adalah besaran kerja/energi dalam joule. *Power* (daya) adalah laju pemakaian energi per waktu, satuannya watt.

Pada pengisian ideal dari 0 ke VDD, sumber tegangan tetap menyediakan:

```math
E_{\mathrm{supply}}=C_LV_{\mathrm{DD}}^2.
```

Separuh energi tersimpan pada kapasitor, separuh terdisipasi. Ketika kapasitor dikosongkan melalui resistor, sisa energi terdisipasi juga. Jadi satu siklus charge–discharge penuh memakai energi sumber $C_LV_{\mathrm{DD}}^2$ dalam model.

Jika frekuensi peristiwa pengisian adalah $f_{01}$ per sekon:

```math
P_{\mathrm{dyn}}=f_{01}C_LV_{\mathrm{DD}}^2.
```

Bila clock berfrekuensi f dan rata-rata jumlah transisi 0→1 per siklus adalah $\alpha$, kita dapat menulis:

```math
P_{\mathrm{dyn}}=\alpha f C_LV_{\mathrm{DD}}^2.
```

Definisi aktivitas $\alpha$ harus disebutkan. Jika seseorang menghitung kedua tepi (0→1 dan 1→0) sebagai peristiwa, faktor 1/2 dapat muncul dalam model steady-state. Jangan mencampurkan konvensi.

**Contoh.** CL=4 fF, VDD=0,8 V, clock 500 MHz, aktivitas 0,25.

```math
P=0.25(5\times10^8)(4\times10^{-15})(0.8)^2
=3.2\times10^{-7}\ \mathrm W.
```

Itu 0,32 μW untuk satu simpul model. Jika ada 2000 simpul dengan asumsi sama, hasil penjumlahan model 0,64 mW. Bukan pengukuran daya perangkat.

Mengurangi tegangan menjadi 0,7 V pada C, f dan aktivitas tetap memberi rasio daya:

```math
\frac{0.7^2}{0.8^2}=0.765625.
```

Pengurangan sekitar 23,4 persen dalam model. Namun menurunkan tegangan nyata dapat mengubah timing, noise margin, arus dan frekuensi yang aman. Tidak ada jaminan bahwa perangkat tetap menjalankan workload sama.

K29 menggunakan satu angka frekuensi pada uraian satu siklus energi. Koreksi satuan penting: CV² adalah joule per siklus ideal; fCV² adalah watt, bukan joule.

## TCA02.09 — Leakage, short-circuit dan pengurangan aktivitas

*Leakage* berarti kebocoran arus. Model sakelar off yang sempurna tidak mempunyai arus, tetapi transistor nyata dapat menghantar sedikit di bawah threshold atau melalui dielektrik dan sambungan.

Komponen daya pertama adalah daya statis:

```math
P_{\mathrm{static}}\approx V_{\mathrm{DD}}I_{\mathrm{leak}}.
```

Komponen kedua daya switching seperti sebelumnya.

Komponen ketiga *short-circuit power*: selama peralihan, pMOS dan nMOS dapat menghantar bersamaan, mengalirkan arus langsung dari catu untuk selang pendek. Bentuk peristiwa dan energi bergantung gelombang, transistor dan beban.

Dalam model pemisahan komponen pertama:

```math
P_{\mathrm{total}}\approx P_{\mathrm{static}}+P_{\mathrm{switch}}+P_{\mathrm{sc}}.
```

Sering ada komponen tambahan seperti konsumsi interconnect, clock tree, I/O dan regulator. Penjumlahan harus konsisten supaya tidak terjadi hitung ganda.

**Contoh.** VDD=1 V, kebocoran total model 40 μA; switching 150 μW; short-circuit 10 μW. Total 200 μW.

Mengurangi aktivitas sebesar separuh dalam model dengan lainnya tetap menurunkan switching menjadi 75 μW, total menjadi 125 μW. Bukan separuh daya total.

Ada tiga gagasan desain yang berbeda:

- *Clock gating*: mencegah clock berubah pada kelompok register yang tidak perlu diperbarui, dengan rangkaian yang menjamin timing.
- *Operand isolation*: menjaga input modul tak dipakai tetap stabil agar logika internal tidak terus menghitung.
- *Power gating*: memutus pasokan suatu domain; memerlukan kebijakan retensi state, isolasi dan wake-up.

Mematikan clock bukan otomatis mematikan seluruh kebocoran atau semua transisi kombinasi. Tidak asal menghubungkan gerbang AND ke clock karena glitch dapat menciptakan edge tak diinginkan.

## TCA02.10 — Layout, teknologi dan tingkat verifikasi

*Integrated circuit* (IC) adalah rangkaian yang dibuat sebagai struktur terintegrasi pada material. *Layout* adalah representasi geometris bentuk lapisan dan sambungan. *Netlist* menyatakan daftar koneksi komponen; ia tidak selalu menggambarkan posisi atau dimensi fisik.

Secara konseptual alur desain:

1. Tentukan fungsi logika dan batas timing/daya.
2. Bangun rangkaian atau deskripsi HDL.
3. Sintesis ke jaringan sel.
4. Penempatan dan routing pada model proses yang sesuai.
5. Ekstrak parasitik dan periksa aturan fisik serta kesetaraan koneksi.
6. Verifikasi fungsi, timing dan daya di kondisi yang ditetapkan.
7. Implementasi dan karakterisasi fisik jika benar-benar ada akses teknologi.

Istilah PVT merujuk *process, voltage, temperature*. Suatu batas nominal pada satu contoh bukan batas maksimum seluruh PVT. *Standard cell* adalah blok rangkaian yang telah didesain dan dikarakterisasi dalam library teknologi tertentu. Nama gerbang NAND di dua library tidak menjamin delay atau konsumsi sama.

Gambar penampang planar MIT 6.004 adalah cara mengenalkan fungsi lapisan/difusi; teknologi lain menggunakan geometri berbeda. Hukum Moore adalah pengamatan historis tren integrasi transistor, bukan hukum fisika yang menjamin laju penyusutan, kecepatan atau biaya masa depan.

Penting membedakan:
- bukti matematis fungsi gerbang,
- simulasi digital berbasis perubahan bit,
- simulasi rangkaian dengan model transistor,
- analisis timing statis,
- pemeriksaan geometri dan konektivitas layout,
- uji perangkat nyata.

Masing-masing menemukan kelas kesalahan berbeda. Sebuah desain dapat lolos tabel kebenaran tetapi gagal timing; dapat lolos model timing tetapi gagal karena parameter dan kondisi yang berbeda.

### Praktikum model sakelar yang bisa diulang

Kode berikut menguji AOI dan jaringan dual. JavaScript hanya dipakai sebagai alat model diskret; bab C akan membahas bahasa mesin secara lebih dekat. Tidak ada simulator SPICE, HDL atau pengukuran transistor yang dijalankan.

```js
let checked = 0;
for (let a = 0; a < 2; a++) {
  for (let b = 0; b < 2; b++) {
    for (let c = 0; c < 2; c++) {
      const down = Boolean((a && b) || c);
      const up = Boolean((!a || !b) && !c);
      const specification = !((a && b) || c);
      if (up === down || up !== specification) {
        throw Error("AOI mismatch");
      }
      checked++;
    }
  }
}
console.log(checked);
```

Keluaran yang diharapkan 8. Eksekusi JavaScript dalam lingkungan V8 pemeriksaan naskah menghasilkan 8; versi V8 tidak terekspos sehingga tidak membuat klaim toolchain perangkat spesifik. Coba jalankan sendiri sebagai skrip dengan Node.js yang terpasang dan catat `node --version` pada mesin sendiri. Pemeriksaan membuktikan delapan pola sah model, bukan tegangan atau delay fisik.

## Latihan berjenjang

1. AOI A=0, B=0, C=0. Hitung output.
2. AOI A=0, B=0, C=1. Hitung output.
3. AOI A=0, B=1, C=0. Hitung output.
4. AOI A=0, B=1, C=1. Hitung output.
5. AOI A=1, B=0, C=0. Hitung output.
6. AOI A=1, B=0, C=1. Hitung output.
7. AOI A=1, B=1, C=0. Hitung output.
8. AOI A=1, B=1, C=1. Hitung output.
9. Model beban 5 fF, R=2 kΩ. Hitung RC dan waktu mencapai 90 persen saat mengisi.
10. Model beban 8 fF, R=3 kΩ. Hitung RC dan waktu mencapai 90 persen saat mengisi.
11. Model beban 7 fF, R=4 kΩ. Hitung RC dan waktu mencapai 90 persen saat mengisi.
12. Model beban 9 fF, R=1 kΩ. Hitung RC dan waktu mencapai 90 persen saat mengisi.
13. Model beban 4 fF, R=6 kΩ. Hitung RC dan waktu mencapai 90 persen saat mengisi.
14. Energi satu siklus charge/discharge ideal C=2 fF dan V=1 V?
15. Energi satu siklus charge/discharge ideal C=3 fF dan V=0.8 V?
16. Energi satu siklus charge/discharge ideal C=5 fF dan V=0.6 V?
17. Energi satu siklus charge/discharge ideal C=4 fF dan V=1.2 V?
18. Energi satu siklus charge/discharge ideal C=10 fF dan V=0.5 V?
19. C=4 fF, V=1 V, clock 100 MHz, aktivitas 0.1 rising/cycle. Hitung daya switching μW.
20. C=2 fF, V=0.5 V, clock 200 MHz, aktivitas 0.5 rising/cycle. Hitung daya switching μW.
21. C=5 fF, V=0.8 V, clock 500 MHz, aktivitas 0.25 rising/cycle. Hitung daya switching μW.
22. C=8 fF, V=1 V, clock 250 MHz, aktivitas 0.2 rising/cycle. Hitung daya switching μW.
23. C=10 fF, V=0.7 V, clock 100 MHz, aktivitas 0.4 rising/cycle. Hitung daya switching μW.
24. VDD=1 V, leakage 5 μA, switching 22 μW, short-circuit 3 μW. Hitung total model.
25. VDD=0.8 V, leakage 10 μA, switching 30 μW, short-circuit 2 μW. Hitung total model.
26. VDD=1.2 V, leakage 5 μA, switching 16 μW, short-circuit 2 μW. Hitung total model.
27. VDD=0.7 V, leakage 20 μA, switching 10 μW, short-circuit 3 μW. Hitung total model.
28. VDD=1 V, leakage 50 μA, switching 20 μW, short-circuit 5 μW. Hitung total model.
29. Apa itu AOI?
30. Apa itu OAI?
31. Mengapa AND langsung tidak dapat memakai satu pasangan jaringan n/p dengan input tanpa komplemen menurut model?
32. Apakah membesarkan transistor selalu mempercepat seluruh rangkaian?
33. Bedakan energi dan daya.
34. Apakah gating clock menghapus leakage?
35. Apa beda operand isolation dan clock gating?
36. Mengapa power gating membutuhkan retensi?
37. Apa beda netlist dan layout?
38. Apa arti PVT?
39. Apakah lulus simulasi digital menjamin chip dapat difabrikasi?
40. Apa arti standard cell?

## Pembahasan latihan

1. 1, dari negasi kondisi pull-down.
2. 0, dari negasi kondisi pull-down.
3. 1, dari negasi kondisi pull-down.
4. 0, dari negasi kondisi pull-down.
5. 1, dari negasi kondisi pull-down.
6. 0, dari negasi kondisi pull-down.
7. 0, dari negasi kondisi pull-down.
8. 0, dari negasi kondisi pull-down.
9. RC=10 ps; waktu $10\ln10\approx23.03$ ps.
10. RC=24 ps; waktu $24\ln10\approx55.26$ ps.
11. RC=28 ps; waktu $28\ln10\approx64.47$ ps.
12. RC=9 ps; waktu $9\ln10\approx20.72$ ps.
13. RC=24 ps; waktu $24\ln10\approx55.26$ ps.
14. $CV^2=2$ fJ.
15. $CV^2=1.92$ fJ.
16. $CV^2=1.8$ fJ.
17. $CV^2=5.76$ fJ.
18. $CV^2=2.5$ fJ.
19. $\alpha f CV^2=0.04$ μW (fF·MHz = nW).
20. $\alpha f CV^2=0.05$ μW (fF·MHz = nW).
21. $\alpha f CV^2=0.4$ μW (fF·MHz = nW).
22. $\alpha f CV^2=0.4$ μW (fF·MHz = nW).
23. $\alpha f CV^2=0.196$ μW (fF·MHz = nW).
24. $1\cdot5+22+3=30$ μW.
25. $0.8\cdot10+30+2=40$ μW.
26. $1.2\cdot5+16+2=24$ μW.
27. $0.7\cdot20+10+3=27$ μW.
28. $1\cdot50+20+5=75$ μW.
29. AND–OR–Invert, gabungan fungsi dengan keluaran terinversi.
30. OR–AND–Invert.
31. Kondisi down monoton dan output non-increasing; AND dapat meningkat ketika satu input meningkat.
32. Tidak, input capacitance bertambah dan tahap penggerak sebelumnya dapat melambat.
33. Energi dalam joule; daya energi per sekon.
34. Tidak, mematikan perubahan clock berbeda dari memutus catu.
35. Operand isolation menjaga data input stabil, clock gating menahan perubahan clock pada domain tertentu.
36. Memutus catu dapat menghilangkan state volatil; kebijakan pemulihan perlu ditentukan.
37. Netlist menyatakan konektivitas; layout memetakan geometri dan lapisan fisik.
38. Process, voltage, temperature.
39. Tidak; layout, aturan proses, timing, parasitik dan karakterisasi berbeda.
40. Blok rangkaian yang didesain/karakterisasi untuk library proses tertentu.

## Evaluasi mandiri

1. Buat jaringan pull-up/down OAI negasi ((A OR B) AND C), buktikan dual.
2. Buktikan satu jaringan down seri-paralel monoton terhadap bit masukan.
3. R=3 kΩ,C=20 fF,VDD=1, batas low 0,2 V. Hitung delay model pelepasan.
4. Turunkan energi sumber dari pengisian kapasitor.
5. Daya switching 12 μW pada V=1 V, ubah 0,8 V dengan parameter lain tetap.
6. Jika 0→1 terjadi 25 kali per 100 clock dan 1→0 25 kali, definisikan alpha rising dan total edge.
7. Total switching 80 μW dan statis 20 μW, abaikan lainnya. Aktivitas turun 25 persen. Hitung total.
8. Berikan tiga alasan angka frekuensi tinggi tidak langsung menjadi bukti CPU lebih cepat.
9. Urutkan deskripsi fungsi, netlist, layout dan validasi fisik. Jelaskan risiko tahap terlewat.
10. Apakah uji AOI 8 pola membuktikan gate stabil pada semua suhu?

## Pembahasan evaluasi

1. Down: nMOS A/B paralel, seri C. Up: pMOS A/B seri, paralel C. Kondisi up $(\neg A\land\neg B)\lor\neg C$, negasi kondisi down.
2. Basis satu sakelar tidak berpindah dari on ke off ketika gate 0→1; AND dan OR mempertahankan monotonitas, sehingga induksi struktur.
3. RC=60 ps; $t=60\ln5\approx96.57$ ps.
4. Sumber konstan V menyediakan muatan Q=CV, maka energi VQ=CV²; energi tersimpan integral q/C menjadi setengah.
5. Rasio 0,64, daya 7,68 μW. Bukan jaminan timing.
6. Rising 0,25, total edge 0,5 per siklus. Rumus rising CV² vs edge 0,5CV² memberikan daya identik dalam steady state.
7. Switching 60, total 80 μW; pengurangan 20 persen dari total 100.
8. CPI, jumlah instruksi, beban/stall dan timing/termal berubah; pipeline dan memory behavior berbeda.
9. Spesifikasi fungsi → netlist/sintesis → layout/ekstraksi → verifikasi dan karakterisasi. Tiap tahap menguji kontrak berbeda.
10. Tidak. Ia memeriksa fungsi model diskret pada semua pola input, bukan kondisi analog, PVT atau timing.

Target 24/30, tiga poin untuk kontrak, derivasi dan interpretasi. Setelah bab ini pembaca siap menghubungkan gerbang sebagai modul kombinasi, bukan menganggap fungsi bit sebagai seluruh perilaku listrik.

## Kredit dan batas sumber

- K29 MIT 6.004 S17 [Lecture 3 CMOS](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c3/c3s1/) bagian actual jaringan kompleks, model RC dan loading/sizing; [Lecture 8 Design Tradeoffs](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c8/c8s1/) actual bagian static/dynamic power dan pengurangan transisi. Satuan CV² (energi) dan fCV² (daya) dikoreksi eksplisit.
- K32 MIT 6.012 S09 L8–9 pp8–14/2–8 tentang kanal dan variasi arus; pengayaan derivasi dan test logika sepenuhnya orisinal. Model planar dan tren historis bukan spesifikasi proses mutakhir. Weste/Harris, Harris/Harris dan Petzold belum dibaca penuh; tidak ada klaim manufaktur atau simulator fisik.
