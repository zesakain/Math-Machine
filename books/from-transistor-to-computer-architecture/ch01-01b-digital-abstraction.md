# Bab 1.1 B — Ambang tegangan, noise margin dan kontrak digital

Kita sekarang memahami bahwa tegangan berubah secara kontinu dan membutuhkan waktu untuk berubah. Bagaimana membangun jutaan komponen sehingga keluaran satu komponen dapat menjadi masukan komponen lain?

Jawabannya bukan menuntut voltase selalu tepat. Kita menetapkan daerah tegangan yang dijamin dan ruang toleransi di antaranya.

## TCA01.05 — Ambang input/output dan daerah tak terjamin

*Threshold* berarti ambang, batas nilai yang digunakan untuk menentukan jaminan. Pada model logika dua tingkat, tentukan empat ambang:

- $V_{\mathrm{IL}}$: nilai terbesar masukan yang harus terbaca nol.
- $V_{\mathrm{IH}}$: nilai terkecil masukan yang harus terbaca satu.
- $V_{\mathrm{OL}}$: nilai terbesar keluaran yang dapat dikirim saat bit nol.
- $V_{\mathrm{OH}}$: nilai terkecil keluaran yang dapat dikirim saat bit satu.

Subskrip I berarti input, O output, L low (rendah), H high (tinggi). Model berikut menganggap logika positif, dengan tegangan antara 0 dan VDD dalam kondisi operasi yang ditentukan.

```math
0\le V_{\mathrm{OL}}<V_{\mathrm{IL}}<V_{\mathrm{IH}}<V_{\mathrm{OH}}\le V_{\mathrm{DD}}.
```

Ambang tidak universal. Nilainya bergantung keluarga teknologi, tegangan catu, kondisi operasi, beban, dan desain.

**Contoh orisinal.** VDD=1,2 V, VOL=0,15 V, VIL=0,35 V, VIH=0,8 V, VOH=1,05 V.

| Tegangan masuk | Jaminan decode |
|---:|---|
| 0,12 V | 0 |
| 0,35 V | 0 |
| 0,55 V | tidak dijamin |
| 0,80 V | 1 |
| 1,10 V | 1 |

Pada daerah antara VIL dan VIH, model tidak menentukan nilai. Ini bukan bit ketiga yang selalu dapat disimpan. Perangkat nyata bisa bereaksi berbeda bergantung masukan dan riwayat.

Batas tegangan aman perangkat berbeda dari daerah logika. Di luar rentang catu, kita tidak menggunakan kontrak ini untuk menyimpulkan aman atau tidak; hal itu memerlukan spesifikasi elektris lain.

**Epistemologi.** Tabel benar berdasarkan kontrak yang kita pilih. Untuk komponen nyata, ambang bukan nilai yang boleh dikarang: perlu datasheet atau karakterisasi yang sesuai tegangan, suhu dan beban.

## TCA01.06 — Noise margin dan komposisi regeneratif

*Margin* berarti selisih atau ruang cadangan. Noise margin adalah batas gangguan tegangan pada satu sambungan model yang masih dapat ditoleransi.

Untuk bit nol, gangguan berbahaya menaikkan tegangan. Keluaran paling tinggi yang masih sah adalah VOL. Masukan masih wajib nol sampai VIL.

```math
NM_L=V_{\mathrm{IL}}-V_{\mathrm{OL}}.
```

Untuk bit satu, gangguan berbahaya menurunkan tegangan:

```math
NM_H=V_{\mathrm{OH}}-V_{\mathrm{IH}}.
```

Jika ingin satu batas magnitudo aman untuk kedua bit dalam kondisi model, pilih nilai terkecil dari keduanya.

```math
NM=\min(NM_L,NM_H).
```

Menggunakan contoh sebelumnya, margin rendah 0,20 V dan margin tinggi 0,25 V. Batas terkecil 0,20 V.

**Bukti komposisi.** Misalkan perangkat A mengirim nol dan perangkat B menerima tegangan A dengan gangguan $\eta$. Jika $v_A\le V_{\mathrm{OL}}$ dan $\eta\le NM_L$, maka:

```math
v_B=v_A+\eta
\le V_{\mathrm{OL}}+NM_L
=V_{\mathrm{IL}}.
```

Dengan asumsi semua batas operasi lain dipenuhi, B wajib membaca nol. Untuk satu, jika $v_A\ge V_{\mathrm{OH}}$ dan $\eta\ge-NM_H$, maka $v_B\ge V_{\mathrm{IH}}$.

Ketika B mengeluarkan hasil logika yang benar di daerah keluarannya sendiri, tahap berikutnya tidak harus menerima akumulasi galat analog dari seluruh rantai. Kita membuktikan komposisi dengan induksi, asalkan setiap sambungan memenuhi batas dan perangkat diberi waktu stabil yang cukup.

Namun jika satu sambungan gagal, kita tidak dapat memulihkan informasi yang telah hilang hanya melalui rumus margin. Contoh keluaran nol 0,15 V mendapat gangguan 0,30 V menjadi 0,45 V; daerah input tidak terjamin. Tidak dapat menyatakan nilai pasti.

Untuk dua keluarga perangkat berbeda, margin dihitung silang: VOL keluaran A dengan VIL masukan B, VOH keluaran A dengan VIH masukan B. Arus penggerak, kapasitas beban, domain tegangan dan timing juga harus kompatibel; margin positif saja tidak cukup.

## TCA01.07 — Voltage transfer characteristic dan gain

*Transfer characteristic* adalah karakteristik alih, hubungan antara tegangan masuk dan keluar dalam keadaan yang telah stabil. VTC merupakan singkatan *voltage transfer characteristic*. Untuk inverter:

- Masukan rendah harus menyebabkan keluaran tinggi.
- Masukan tinggi harus menyebabkan keluaran rendah.
- Di antara dua ambang masukan, kontrak bit tidak mengharuskan nilai tertentu.

Gunakan model kurva sederhana:

```math
f(v)=
\begin{cases}
1.2,&0\le v\le0.35,\\
1.2(0.8-v)/0.45,&0.35<v<0.8,\\
0,&0.8\le v\le1.2.
\end{cases}
```

Model ini bukan hasil pengukuran transistor. Ini contoh fungsi yang memenuhi ambang sebelumnya. Pada masukan sah rendah, keluar 1,2 V melebihi VOH=1,05 V. Pada masukan sah tinggi, keluar 0 V tidak melebihi VOL=0,15 V.

*Gain* adalah penguatan, rasio perubahan keluaran terhadap perubahan masukan. Pada kurva yang dapat didiferensiasi, gain lokal adalah $df/dv$.

Di daerah tengah model, kemiringannya:

```math
-\frac{1.2}{0.45}=-\frac83.
```

Tanda negatif menunjukkan ketika masukan meningkat, keluaran menurun. Magnitudo lebih dari satu berarti perubahan kecil masukan dapat menyebabkan perubahan keluaran yang lebih besar di bagian tersebut.

### Mengapa diperlukan nonlinieritas?

Untuk inverter kontinu yang memenuhi noise margin positif, beda keluaran pada dua ambang masukan sekurang-kurangnya VOH-VOL, lebih besar daripada VIH-VIL.

```math
V_{\mathrm{OH}}-V_{\mathrm{OL}}
=(V_{\mathrm{OH}}-V_{\mathrm{IH}})
+(V_{\mathrm{IH}}-V_{\mathrm{IL}})
+(V_{\mathrm{IL}}-V_{\mathrm{OL}}).
```

Dua suku margin positif, sehingga rentang keluaran itu lebih besar daripada lebar daerah input transisi. Jika fungsi dapat didiferensiasi di interval tersebut, teorema nilai rata-rata memastikan ada titik dengan magnitudo gain lebih dari satu.

Tetapi pada rentang penuh 0–VDD model keluaran juga terikat 0–VDD. Fungsi affine dengan magnitudo kemiringan lebih dari satu akan melampaui rentang keluaran. Maka satu fungsi affine dengan kemiringan tetap tidak dapat memenuhi semua syarat. Dibutuhkan perilaku nonlinier.

Tidak semua sistem nonlinier merupakan gerbang digital; syarat input, output, tabel fungsi dan waktu tetap perlu dibuktikan.

## TCA01.08 — Abstraksi gerbang, model timing dan batas fisik

*Abstraction* (abstraksi) berarti memilih aspek relevan dan menyembunyikan rincian yang tidak diperlukan pada tingkat analisis tertentu. Gerbang (*gate*, pintu kendali) adalah komponen yang memetakan masukan bit ke keluaran bit.

Kontrak gerbang kombinasi harus menjawab empat pertanyaan:

1. Masukan fisik mana yang sah untuk setiap bit?
2. Keluaran fisik manakah yang dijamin untuk setiap bit?
3. Fungsi logika apakah yang dijalankan untuk seluruh pola masukan sah?
4. Berapa lama harus menunggu sebelum keluaran baru dijamin sah?

Contoh buffer adalah fungsi $y=x$. Inverter adalah $y=1-x$ untuk $x\in\{0,1\}$. Persamaan bit tidak mengandung detik, volt, suhu, arus atau beban; itu fungsi abstrak.

*Propagation delay* ialah batas atas waktu dari masukan telah sah dan stabil menuju keluaran baru yang dijamin sah. Kita belum membahas contamination delay dan jalur kritis lengkap; keduanya diteruskan pada Bab 3.

Misalkan sebuah gerbang model memiliki batas 2 ns. Jika input terakhir menjadi sah pada 5 ns, keluaran baru dijamin sah paling lambat 7 ns dalam kondisi spesifikasi. Bisa lebih awal. Angka 7 ns bukan ramalan persis kapan fisik berubah.

Jika dua gerbang model dengan batas 2 dan 3 ns disusun seri tanpa jalur lain, output terakhir dijamin paling lambat 5 ns setelah input awal sah. Kita tidak mengukur waktu sebenarnya dari rangkaian ini. Batas diturunkan dari penjumlahan dua kontrak.

Pada rangkaian kombinasi tanpa siklus, evaluasi dapat mengikuti urutan topologis seperti yang telah dipelajari pada RDI08. Bila terdapat umpan balik, pola saat ini dapat bergantung pada riwayat. Bab sekuensial membahas kondisi itu secara terpisah.

**Epistemologi.** Tabel fungsi membuktikan hubungan bit. Analisis timing membuktikan jaminan waktu dalam model. Uji pada komponen nyata mempertimbangkan variasi proses, tegangan catu dan suhu (PVT). Tiga jenis bukti ini saling melengkapi, tetapi tidak sama.

## Latihan berjenjang

1. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 0 V?
2. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 0.35 V?
3. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 0.36 V?
4. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 0.55 V?
5. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 0.8 V?
6. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 0.79 V?
7. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 0.81 V?
8. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 1 V?
9. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 1.2 V?
10. Untuk VIL=0,35 V dan VIH=0,8 V, apa decode masukan 0.15 V?
11. VOL=0.1, VIL=0.3, VIH=0.7, VOH=0.9 volt. Hitung dua margin.
12. VOL=0.2, VIL=0.4, VIH=0.6, VOH=0.9 volt. Hitung dua margin.
13. VOL=0.05, VIL=0.25, VIH=0.8, VOH=0.95 volt. Hitung dua margin.
14. VOL=0.25, VIL=0.3, VIH=0.75, VOH=0.9 volt. Hitung dua margin.
15. VOL=0.12, VIL=0.4, VIH=0.6, VOH=0.92 volt. Hitung dua margin.
16. Dengan contoh bab, tegangan keluaran 0.1 V mendapat gangguan 0.1 V. Beri jaminan masukan.
17. Dengan contoh bab, tegangan keluaran 0.15 V mendapat gangguan 0.2 V. Beri jaminan masukan.
18. Dengan contoh bab, tegangan keluaran 0.15 V mendapat gangguan 0.22 V. Beri jaminan masukan.
19. Dengan contoh bab, tegangan keluaran 1.05 V mendapat gangguan -0.25 V. Beri jaminan masukan.
20. Dengan contoh bab, tegangan keluaran 1.05 V mendapat gangguan -0.26 V. Beri jaminan masukan.
21. Hitung VTC contoh untuk masukan 0.1 V.
22. Hitung VTC contoh untuk masukan 0.35 V.
23. Hitung VTC contoh untuk masukan 0.575 V.
24. Hitung VTC contoh untuk masukan 0.8 V.
25. Hitung VTC contoh untuk masukan 1.1 V.
26. Input valid pada 1 ns; propagation delay maksimal 2 ns. Kapan output dijamin?
27. Input valid pada 5 ns; propagation delay maksimal 7 ns. Kapan output dijamin?
28. Input valid pada 12 ns; propagation delay maksimal 4 ns. Kapan output dijamin?
29. Input valid pada 4 ns; propagation delay maksimal 0.5 ns. Kapan output dijamin?
30. Input valid pada 1.2 ns; propagation delay maksimal 3.4 ns. Kapan output dijamin?
31. Mengapa ambang tunggal tanpa daerah tak terjamin membuat toleransi lebih sulit?
32. Apakah wilayah tidak terjamin selalu menghasilkan nol?
33. Apa beda noise margin dan batas tegangan aman?
34. Apakah VTC mengukur latency?
35. Mengapa gain inverter bertanda negatif?
36. Apakah gain >1 saja cukup untuk gerbang?
37. Satu keluarga memberi VOH 1 V, keluarga lain meminta VIH 1,4 V. Apakah kompatibel?
38. Apakah tabel gerbang membuktikan noise margin?
39. Apa risiko evaluasi rangkaian bersiklus sebagai kombinasi?
40. Model memberi propagation delay 3 ns. Apakah output pasti berubah tepat 3 ns?

## Pembahasan latihan

1. Nol dijamin.
2. Nol dijamin.
3. Tidak dijamin.
4. Tidak dijamin.
5. Satu dijamin.
6. Tidak dijamin.
7. Satu dijamin.
8. Satu dijamin.
9. Satu dijamin.
10. Nol dijamin.
11. $NM_L=0.20$ V; $NM_H=0.20$ V. Batas bersama 0.20 V.
12. $NM_L=0.20$ V; $NM_H=0.30$ V. Batas bersama 0.20 V.
13. $NM_L=0.20$ V; $NM_H=0.15$ V. Batas bersama 0.15 V.
14. $NM_L=0.05$ V; $NM_H=0.15$ V. Batas bersama 0.05 V.
15. $NM_L=0.28$ V; $NM_H=0.32$ V. Batas bersama 0.28 V.
16. Masukan 0.20 V, nol dijamin.
17. Masukan 0.35 V, nol dijamin.
18. Masukan 0.37 V, tidak dijamin.
19. Masukan 0.80 V, satu dijamin.
20. Masukan 0.79 V, tidak dijamin.
21. $f(0.1)=1.2$ V (sesuai bagian fungsi).
22. $f(0.35)=1.2$ V (sesuai bagian fungsi).
23. $f(0.575)=0.6$ V (sesuai bagian fungsi).
24. $f(0.8)=0$ V (sesuai bagian fungsi).
25. $f(1.1)=0$ V (sesuai bagian fungsi).
26. Paling lambat 3 ns, bukan waktu transit pasti.
27. Paling lambat 12 ns, bukan waktu transit pasti.
28. Paling lambat 16 ns, bukan waktu transit pasti.
29. Paling lambat 4.5 ns, bukan waktu transit pasti.
30. Paling lambat 4.6 ns, bukan waktu transit pasti.
31. Tegangan sangat dekat ambang harus dipilah secara sempurna atau bisa salah akibat gangguan kecil.
32. Tidak, nilai tidak dikontrakkan.
33. Margin menentukan jaminan logika dalam kondisi operasi; batas aman menentukan risiko kerusakan listrik.
34. Tidak. VTC mengukur transfer keadaan stabil.
35. Keluaran menurun ketika masukan meningkat pada daerah transisi.
36. Tidak. Syarat jangkauan, fungsi, masukan/keluaran dan timing turut diperlukan.
37. Tidak ada jaminan satu: margin tinggi negatif.
38. Tidak. Tabel adalah kontrak bit, margin berasal dari karakterisasi elektris.
39. Keluaran bisa bergantung pada riwayat atau keadaan tak stabil.
40. Tidak, itu batas atas dengan kondisi yang ditentukan.

## Evaluasi mandiri

1. Buktikan toleransi noise rendah dan tinggi melalui pertidaksamaan.
2. Ambang 0,15;0,25;0,6;0,9 V. Apakah gangguan magnitudo 0,12 V terjamin aman untuk kedua bit?
3. Tunjukkan bahwa margin positif memaksa rentang keluaran melampaui lebar input transisi.
4. Berikan alasan affine dengan gain mutlak lebih dari satu gagal dalam batas 0..VDD.
5. Nilai VTC contoh pada 0,575 V, apakah bit output harus sah?
6. Dua inverter seri menjadi fungsi apa? Tentukan batas delay jika masing-masing 3 dan 5 ns.
7. Buktikan regresi terhadap akumulasi noise dalam rantai gerbang ideal.
8. Tentukan empat bagian kontrak gerbang dan contoh pelanggaran.
9. Sebutkan tiga batas model ketika perangkat nyata dihubungkan.
10. Bandingkan bukti tabel, model timing dan pengukuran.

## Pembahasan evaluasi

1. Untuk nol $v_A\le VOL$, tambahkan noise paling besar VIL-VOL, sehingga $v_B\le VIL$. Untuk satu $v_A\ge VOH$, kurangi paling banyak VOH-VIH, sehingga $v_B\ge VIH$.
2. Tidak: margin rendah 0,10 V dan tinggi 0,30 V. Gangguan 0,12 melampaui margin rendah.
3. Selisih VOH-VOL = margin tinggi + lebar transisi + margin rendah.
4. Rentang fungsi affine sepanjang VDD masukan adalah magnitudo gain kali VDD, lebih dari seluruh rentang keluaran yang diizinkan.
5. 0,6 V; input di daerah tak terjamin, tidak ada keharusan output bit sah.
6. Fungsi identitas; batas 8 ns setelah input sah dengan syarat komposisi.
7. Basis satu sambungan memenuhi margin. Langkah induksi: perangkat membaca bit sah, melakukan fungsi benar, menghasilkan keluaran sah; sambungan berikutnya tetap memenuhi margin. Tidak membutuhkan penjumlahan galat semua tahap.
8. Input sah, output sah, fungsi, timing. Contoh keluaran yang benar tetapi terlambat tidak memenuhi timing.
9. Kompatibilitas tegangan/arus, beban dan timing; variasi PVT harus masuk batas yang berlaku.
10. Tabel memeriksa fungsi bit; timing membuktikan jaminan waktu dari model; pengukuran menguji perilaku fisik di kondisi yang benar-benar dicoba.

Target 24/30, tiga poin per soal untuk kontrak, derivasi, interpretasi. Sebelum lanjut, bedakan daerah tak terjamin dari nilai bit ketiga dan batas aman fisik.

## Kredit sumber

- K29 Chris Terman, MIT 6.004 S17 [Lecture 2](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c2/c2s1/) bagian actual digital thresholds, static discipline, noise margins, VTC dan gain; [Lecture 3](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c3/c3s1/) bagian actual propagation delay. Model angka, fungsi dan soal dibuat orisinal; bukan karakterisasi chip nyata.
