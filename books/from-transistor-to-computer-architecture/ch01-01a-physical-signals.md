# Bab 1.1 A — Dari besaran fisik ke sinyal digital

Saat membaca bilangan 0110, kita tidak lagi bingung dengan cara menghitung nilainya. Namun sebuah chip tidak melihat tulisan 0110. Ia hanya mempunyai material yang bisa mengalami perubahan fisik.

Bab ini menjawab pertanyaan baru: apa yang membuat satu pola bit bisa mengendalikan pola bit lain secara andal? Kita tidak mengulang teori informasi RDI. Kita membangun model listrik yang diperlukan untuk memahami transistor.

Semua contoh tegangan dan rangkaian dalam bab ini merupakan model konseptual, bukan instruksi menghubungkan listrik rumah. Nilai perangkat nyata harus mengikuti spesifikasi komponennya.

## TCA01.01 — Muatan, arus, tegangan dan referensi

*Muatan* adalah sifat listrik suatu materi. Arus (*current*, aliran) mengukur berapa banyak muatan yang melewati permukaan per satuan waktu. Secara matematika, apabila $q(t)$ adalah muatan yang telah lewat sampai waktu $t$,

```math
i(t)=\frac{dq}{dt}.
```

Satuan muatan adalah coulomb (C), satuan arus ampere (A). Satu ampere berarti satu coulomb per sekon. Ini definisi besaran, bukan jumlah elektron tertentu yang dapat kita hitung dari sebuah angka voltase saja.

Tegangan (*voltage*, dari nama Alessandro Volta) adalah beda potensial listrik. Dalam model rangkaian, beda potensial satu volt berkaitan dengan transfer satu joule energi per coulomb:

```math
1\ \mathrm{V}=1\ \mathrm{J/C}.
```

Arus memiliki arah konvensional searah pergerakan muatan positif. Elektron bermuatan negatif, sehingga arah kecepatan hanyut elektronnya pada penghantar logam dapat berlawanan dengan arus konvensional.

Kita menyebut suatu titik sebagai *node*, simpul yang dianggap mempunyai satu potensial dalam model terkumpul. Tegangan selalu relatif terhadap titik referensi kedua.

### Ground dan rel catu

Ground (GND) adalah referensi potensial yang disepakati oleh rangkaian. Ground logika tidak harus identik dengan bumi fisik. Rel catu (*power rail*) menyediakan beda potensial yang diperlukan oleh perangkat.

Jika simpul A memiliki 1,1 V terhadap GND dan simpul B 0,3 V terhadap referensi yang sama, beda potensial A terhadap B adalah:

```math
V_{AB}=1.1-0.3=0.8\ \mathrm{V}.
```

Jika arah dibalik, hasilnya -0,8 V. Tidak ada konflik; orientasinya berbeda.

**Epistemologi.** Tegangan dan arus adalah besaran fisik yang dapat diukur dengan alat dan metode tertentu. Bit adalah interpretasi yang akan kita tetapkan. Mengukur 0,8 V belum membuktikan nilai bit tertentu tanpa referensi serta aturan decode.

## TCA01.02 — Resistansi, rangkaian dan neraca arus

*Resistor* berasal dari gagasan menahan aliran. Resistansi menyatakan hubungan beda potensial dan arus pada elemen ohmik. Untuk resistor ideal dengan resistansi konstan:

```math
v=iR.
```

Satuan resistansi adalah ohm, disimbolkan $\Omega$. Periksa satuan: volt dibagi ampere adalah ohm. Hubungan ini berlaku untuk elemen model ohmik; transistor tidak otomatis mengikuti satu nilai R untuk seluruh tegangan.

**Contoh.** Elemen model 2 kΩ mempunyai beda potensial 1 V.

```math
i=\frac{1\ \mathrm{V}}{2000\ \Omega}=0.0005\ \mathrm{A}=0.5\ \mathrm{mA}.
```

Rangkaian seri adalah elemen pada satu jalur tanpa cabang di antara keduanya. Dalam keadaan yang tidak menyimpan muatan pada simpul perantara, arus yang melintasi setiap elemen sama.

Dengan menjumlah beda potensial:

```math
v=iR_1+iR_2=i(R_1+R_2).
```

Maka resistansi ekuivalen seri ialah $R_1+R_2$.

Pada hubungan paralel, kedua elemen memiliki pasangan simpul ujung yang sama. Tegangannya sama, arus cabangnya dapat berbeda. Neraca arus menghasilkan:

```math
i=\frac{v}{R_1}+\frac{v}{R_2}.
```

```math
R_{\mathrm{eq}}=\frac{R_1R_2}{R_1+R_2}.
```

Untuk 3 kΩ dan 6 kΩ, ekuivalennya 2 kΩ. Seri keduanya memberi 9 kΩ. Jangan memilih rumus dari bentuk gambar saja; periksa simpul manakah yang benar-benar sama.

### Kekekalan muatan

Hukum arus Kirchhoff dalam model terkumpul menyatakan jumlah arus masuk sama dengan jumlah arus keluar jika simpul tidak menyimpan muatan neto. Bila ada kapasitor yang menyimpan muatan, arus menuju kapasitor dimasukkan sebagai cabang.

Misalnya arus masuk 0,9 mA dan dua arus cabang keluar 0,2 mA, 0,4 mA. Cabang ketiga membawa 0,3 mA apabila tidak ada akumulasi lain.

**Epistemologi.** Kesimpulan seri/paralel merupakan derivasi dari hubungan resistor ideal dan neraca muatan. Angka hasil hitungan bukan spesifikasi resistor fisik tertentu yang berubah karena toleransi, suhu atau frekuensi.

## TCA01.03 — Kapasitansi, energi dan waktu RC

*Capacitance* (kapasitansi) terkait gagasan kapasitas untuk menyimpan muatan saat terdapat beda potensial. Kapasitor ideal linear mempunyai hubungan:

```math
q=Cv.
```

Huruf C di persamaan ini adalah kapasitansi, diukur dalam farad (F), bukan coulomb. Huruf yang sama bisa berarti hal berbeda; konteks satuan membedakannya.

Diferensiasikan untuk C konstan:

```math
i=C\frac{dv}{dt}.
```

Kita dapat menurunkan model pengisian kapasitor lewat resistor. Misalkan sumber ideal menghasilkan tegangan tetap $V_S$, kapasitor mula-mula nol, dan satu resistor R berada di jalur pengisian. Hukum tegangan model rangkaian memberi:

```math
V_S=Ri+v.
```

Substitusi arus kapasitor:

```math
RC\frac{dv}{dt}=V_S-v.
```

Pisahkan variabel, integrasikan dan gunakan kondisi awal $v(0)=0$. Hasilnya:

```math
v(t)=V_S\left(1-e^{-t/(RC)}\right).
```

Periksa dengan substitusi: turunan ialah $V_Se^{-t/(RC)}/(RC)$. Dikalikan RC, hasilnya sama dengan $V_S-v(t)$; kondisi awal juga tepat.

Konstanta waktu $\tau=RC$ memiliki satuan sekon. Pada $t=\tau$, tegangan mencapai sekitar 63,2 persen dari nilai akhir. Pada waktu berhingga dalam model ideal, ia mendekat tetapi belum tepat mencapai nilai akhir.

Untuk pelepasan muatan ke referensi nol dengan $v(0)=V_0$:

```math
v(t)=V_0e^{-t/(RC)}.
```

**Contoh.** R=2 kΩ, C=3 pF, sehingga:

```math
\tau=2000(3\times10^{-12})=6\times10^{-9}\ \mathrm{s}.
```

Ini 6 ns dalam contoh model, bukan pengukuran waktu suatu chip. Berapa waktu mencapai 90 persen ketika mengisi?

```math
0.9=1-e^{-t/\tau}.
```

```math
t=\tau\ln 10\approx13.82\ \mathrm{ns}.
```

Waktu mencapai ambang lebih rendah berbeda. Kita akan memakai fakta ini ketika membahas gerbang.

### Energi kapasitor

Energi untuk menambah muatan kecil $dq$ pada tegangan yang saat itu bernilai $v=q/C$ ialah $v\,dq$. Integrasikan dari 0 hingga muatan akhir Q.

```math
E=\int_0^Q\frac{q}{C}\,dq=\frac{Q^2}{2C}=\frac12 CV^2.
```

Sumber energi ideal memasok $VQ=CV^2$ saat mengisi kapasitor dari nol melalui resistor dengan tegangan sumber tetap. Separuh akhirnya tersimpan, separuh terdisipasi pada resistor; pelepasan kemudian bisa mendisipasikan energi tersimpan. Ini berlaku pada model tersebut, bukan batas termodinamika semua komputasi.

**Epistemologi.** Persamaan RC adalah model terkumpul pertama. Jalur fisik dapat mempunyai kapasitansi terdistribusi, resistansi berubah, induktansi, sambungan dan kopling. Verifikasi model dengan substitusi mendukung matematika, bukan membuktikan bahwa parameternya tepat untuk jalur nyata.

## TCA01.04 — Sinyal kontinu, noise dan regenerasi

*Signal* (sinyal) adalah besaran yang dipakai sebagai pembawa informasi. *Noise* (gangguan) adalah perubahan dari besaran yang diinginkan, misalnya karena variasi material, kopling atau suhu.

Bayangkan sebuah pengirim mewakili intensitas pada rentang 0–1 V. Dua intensitas yang berbeda sangat sedikit mungkin sulit dibedakan. Jika ada ketidakpastian 10 mV, maka nilai ukur 0,501 V tidak membuktikan bahwa nilai asli tepat angka tersebut.

Model penyalin analog dengan galat tambahan $e_i$ mempunyai hubungan:

```math
v_{i+1}=v_i+e_i.
```

Setelah k blok,

```math
v_k=v_0+\sum_{i=0}^{k-1}e_i.
```

Jika masing-masing galat dibatasi $\lvert e_i\rvert\le\epsilon$, pertidaksamaan segitiga menghasilkan batas terburuk:

```math
\lvert v_k-v_0\rvert\le k\epsilon.
```

Galat bisa saling membatalkan; kita tidak menyatakan selalu sebesar batas atas. Namun tanpa asumsi tambahan, tidak dapat menjanjikan galat tetap kecil untuk semua k.

Dalam representasi digital, kita sengaja memilih himpunan makna diskret. Alih-alih setiap voltase merupakan pesan berbeda, banyak voltase dapat berarti bit yang sama. Sebuah penyangga digital yang berfungsi dengan kontraknya mengembalikan tegangan keluaran ke daerah sah untuk bit tersebut.

Itulah regenerasi: mengembalikan representasi yang masih dapat dibaca ke daerah keluaran yang lebih ketat. Regenerasi tidak memperbaiki semua gangguan. Bila gangguan telah melintasi batas atau sinyal tidak stabil saat dibaca, tidak ada jaminan bit benar.

**Contoh pemisahan.** Pada suatu model, 0–0,2 V dikirim sebagai nol, 0,8–1 V dikirim sebagai satu. Jika alat penerima mengizinkan 0–0,3 V untuk nol, maka keluaran 0,18 V yang mendapat gangguan +0,08 V tetap terbaca nol. Penerima kemudian dapat menghasilkan keluaran baru dekat nol, tidak wajib menyalin 0,26 V secara analog.

Model ini tetap membutuhkan waktu untuk mencapai keluaran stabil. Suatu bit digital bukan metode yang membuat fenomena listrik tiba-tiba berhenti kontinu.

## Latihan bertingkat

1. Sebanyak 5 μC lewat dalam 2 ms. Hitung arus rata-rata.
2. Sebanyak 12 μC lewat dalam 3 ms. Hitung arus rata-rata.
3. Sebanyak 9 μC lewat dalam 2 ms. Hitung arus rata-rata.
4. Sebanyak 18 μC lewat dalam 9 ms. Hitung arus rata-rata.
5. Sebanyak 7 μC lewat dalam 4 ms. Hitung arus rata-rata.
6. Model resistor 2 kΩ dengan tegangan 1 V. Hitung arus.
7. Model resistor 4 kΩ dengan tegangan 2 V. Hitung arus.
8. Model resistor 6 kΩ dengan tegangan 3 V. Hitung arus.
9. Model resistor 3 kΩ dengan tegangan 1.2 V. Hitung arus.
10. Model resistor 2 kΩ dengan tegangan 0.8 V. Hitung arus.
11. Dua resistor 2 dan 3 kΩ. Hitung ekuivalen seri dan paralel.
12. Dua resistor 3 dan 6 kΩ. Hitung ekuivalen seri dan paralel.
13. Dua resistor 4 dan 12 kΩ. Hitung ekuivalen seri dan paralel.
14. Dua resistor 6 dan 9 kΩ. Hitung ekuivalen seri dan paralel.
15. Dua resistor 8 dan 8 kΩ. Hitung ekuivalen seri dan paralel.
16. R=3 kΩ, C=2 pF. Hitung konstanta waktu RC.
17. R=1 kΩ, C=5 pF. Hitung konstanta waktu RC.
18. R=8 kΩ, C=2 pF. Hitung konstanta waktu RC.
19. R=4 kΩ, C=4 pF. Hitung konstanta waktu RC.
20. R=10 kΩ, C=1 pF. Hitung konstanta waktu RC.
21. Kapasitor 2 pF di 1 V. Hitung energi tersimpan.
22. Kapasitor 8 pF di 0.5 V. Hitung energi tersimpan.
23. Kapasitor 5 pF di 2 V. Hitung energi tersimpan.
24. Kapasitor 4 pF di 1.5 V. Hitung energi tersimpan.
25. Kapasitor 6 pF di 1 V. Hitung energi tersimpan.
26. Penyalin analog 2 blok, tiap galat maksimal 5 mV. Beri batas terburuk.
27. Penyalin analog 10 blok, tiap galat maksimal 3 mV. Beri batas terburuk.
28. Penyalin analog 7 blok, tiap galat maksimal 2 mV. Beri batas terburuk.
29. Penyalin analog 20 blok, tiap galat maksimal 4 mV. Beri batas terburuk.
30. Penyalin analog 100 blok, tiap galat maksimal 1 mV. Beri batas terburuk.
31. Apakah ground logika selalu bumi fisik?
32. Apa beda satuan farad dan coulomb?
33. Mengapa bit tidak identik dengan tegangan tertentu?
34. Apakah semua transistor merupakan resistor ohmik konstan?
35. Apa beda arah arus konvensional dengan elektron pada logam?
36. Kapan arus seri sama?
37. Apakah konstanta waktu merupakan waktu tepat mencapai tegangan final?
38. Apakah noise dijamin saling membatalkan?
39. Beri kondisi ketika regenerasi tidak menjamin hasil benar.
40. Beri alasan tidak mengklaim RC contoh sama dengan chip nyata.

## Pembahasan latihan

1. $5/2=2.5$ mA, karena μC/ms = mA.
2. $12/3=4$ mA, karena μC/ms = mA.
3. $9/2=4.5$ mA, karena μC/ms = mA.
4. $18/9=2$ mA, karena μC/ms = mA.
5. $7/4=1.75$ mA, karena μC/ms = mA.
6. $1/2=0.5$ mA.
7. $2/4=0.5$ mA.
8. $3/6=0.5$ mA.
9. $1.2/3=0.39999999999999997$ mA.
10. $0.8/2=0.4$ mA.
11. Seri 5 kΩ; paralel $6/5=1.2$ kΩ.
12. Seri 9 kΩ; paralel $18/9=2$ kΩ.
13. Seri 16 kΩ; paralel $48/16=3$ kΩ.
14. Seri 15 kΩ; paralel $54/15=3.6$ kΩ.
15. Seri 16 kΩ; paralel $64/16=4$ kΩ.
16. $3\cdot2=6$ ns.
17. $1\cdot5=5$ ns.
18. $8\cdot2=16$ ns.
19. $4\cdot4=16$ ns.
20. $10\cdot1=10$ ns.
21. $\frac12 2\cdot1^2=1$ pJ.
22. $\frac12 8\cdot0.5^2=1$ pJ.
23. $\frac12 5\cdot2^2=10$ pJ.
24. $\frac12 4\cdot1.5^2=4.5$ pJ.
25. $\frac12 6\cdot1^2=3$ pJ.
26. $2\cdot5=10$ mV. Ini batas, bukan prediksi galat aktual.
27. $10\cdot3=30$ mV. Ini batas, bukan prediksi galat aktual.
28. $7\cdot2=14$ mV. Ini batas, bukan prediksi galat aktual.
29. $20\cdot4=80$ mV. Ini batas, bukan prediksi galat aktual.
30. $100\cdot1=100$ mV. Ini batas, bukan prediksi galat aktual.
31. Tidak, ia adalah titik referensi rangkaian.
32. Farad mengukur q/V; coulomb mengukur muatan.
33. Maknanya ditetapkan oleh kontrak; beberapa tegangan bisa mengodekan bit yang sama.
34. Tidak, hubungan arus-tegangan bergantung kondisi operasi.
35. Arus konvensional mengikuti arah muatan positif; elektron bergerak berlawanan.
36. Jika tidak ada cabang/akumulasi muatan pada node perantara model.
37. Tidak. Saat satu konstanta waktu pengisian mencapai sekitar 63,2 persen.
38. Tidak tanpa model tambahan; batas terburuk menjumlah magnitudo.
39. Sinyal masuk keluar dari daerah sah, timing gagal, atau noise menembus batas.
40. Resistansi/kapasitansi dan model harus sesuai perangkat dengan kondisi operasi dan pengukuran yang sah.

## Evaluasi mandiri

1. A=0,7 V dan B=0,2 V terhadap ground sama. Hitung beda A-B dan B-A.
2. Arus masuk 1,4 mA, cabang keluar 0,3 dan 0,6 mA. Hitung cabang ketiga.
3. Buktikan seri dan paralel resistor ideal dari KCL/KVL.
4. Turunkan ODE pengisian kapasitor ideal.
5. R=5 kΩ,C=4 pF. Hitung waktu mencapai setengah tegangan akhir.
6. Kapasitor 10 pF di 0,8 V. Hitung energi dan sumber ideal saat pengisian.
7. Setelah 3 tau pelepasan, berapa persentase tegangan awal?
8. Buktikan batas galat penyalin analog k tahap.
9. Output nol 0,12 V mendapat noise 0,19 V, batas nol input 0,3 V. Apakah decoder wajib nol?
10. Apakah pengujian formula RC cukup untuk menyatakan implementasi silikon benar?

## Pembahasan evaluasi

1. 0,5 V dan -0,5 V.
2. 0,5 mA, dengan neraca simpul.
3. Seri punya arus sama, tegangan dijumlah sehingga R ekuivalen jumlah. Paralel memiliki tegangan sama, arus dijumlah sehingga konduktansi ekuivalen jumlah.
4. $V_S=Ri+v$ dan $i=Cv'$, jadi $RCv'=V_S-v$.
5. $\tau=20$ ns; $t=\tau\ln 2\approx13.86$ ns.
6. Tersimpan 3,2 pJ, sumber memberi 6,4 pJ, model pengisian resistor mendisipasikan 3,2 pJ.
7. $e^{-3}\cdot100\%\approx4.98\%$.
8. Ekspansi rekursi menjadi jumlah galat; gunakan pertidaksamaan segitiga, masing-masing maksimal epsilon.
9. Tidak: 0,31 V melewati daerah nol yang dijamin.
10. Tidak; itu menguji solusi model. Diperlukan model perangkat, PVT, beban dan validasi fisik/karakterisasi yang relevan.

Skor 0–3 per soal: model dan satuan, derivasi, interpretasi. Target 24/30. Ulangi jika satuan atau kondisi model belum jelas.

## Kredit sumber

- K29, Chris Terman, MIT 6.004 Spring 2017 [Lecture 2: The Digital Abstraction](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c2/c2s1/), bagian actual representasi voltase, galat analog, digital regeneration.
- K29 [Lecture 3: CMOS](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c3/c3s1/), bagian actual model RC, arus Ohm, resistansi dan kapasitansi jalur. [Lecture 8](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c8/c8s1/) bagian energi switching ditinjau; derivasi RC/energi di atas dibuat dari model dasar, tidak menyalin slide. Tidak ada pengukuran komponen nyata. K18 Petzold 2000 scan dan buku CMOS Weste/Harris tidak diklaim terbaca lengkap.
