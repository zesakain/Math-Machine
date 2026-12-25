# Bab 3.1 A — Fixed-point: bilangan dengan skala tetap

Kita telah mempelajari radix dan representasi pecahan dalam sistem biner. Sekarang bayangkan kita hanya memiliki delapan bit, tetapi harus menyimpan nilai seperti 2,75 dan -1,125.

Salah satu cara adalah menyimpan bilangan bulat dan menetapkan bahwa satu satuan pada bilangan bulat tersebut bernilai pecahan tertentu. Cara ini disebut *fixed-point* atau titik radix tetap.

**Prasyarat.** RDI Bab 1 tentang bilangan berbasis posisi dan Bab 2 tentang representasi bilangan bulat bertanda, terutama komplemen dua.

**Sumber.** K23 [WG14 N1275](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1275.pdf), draf ISO/IEC TR 18037 tanggal 20 Oktober 2007, §4.1.1 (PDF hlm.6–7), tentang titik radix implisit, tipe pecahan/akumulator dan saturasi; bagian representasi §4.2 (PDF hlm.14–15). Dokumen itu draf laporan teknis untuk ekstensi C, bukan standar C yang berlaku universal. K24 [ARM CMSIS-DSP, Fixed point datatypes](https://arm-software.github.io/CMSIS-DSP/latest/group__FIXED.html), bagian alias Q7/Q15/Q31/Q63, raw integer, saturasi, mult, toFrac, operator + dan -, serta [Vector Shift](https://arm-software.github.io/CMSIS-DSP/latest/group__BasicShift.html) untuk contoh kebijakan pustaka. Kita menggunakan model matematis sendiri; bukan laporan pengujian API atau prosesor ARM.

## RDI03.01 — Fixed-point sebagai bilangan bulat berskala

### Titik radix tidak ikut disimpan

Radix berasal dari Latin *radix*, akar atau dasar. Titik radix adalah pemisah antara bagian posisi bilangan bulat dan pecahan. Pada sistem desimal kita sering memakai koma, sedangkan notasi biner di sini menggunakan titik.

Pada $101.01_2$, tiga bit kiri dan dua bit kanan menyatakan:

```math
101.01_2=4+1+\frac14=5.25.
```

Bayangkan kita sepakat bahwa setiap representasi mempunyai tepat dua bit pecahan, sehingga titik radix tidak perlu menjadi simbol tersendiri.

Kata bit 10101 dapat disimpan sebagai bilangan bulat 21. Dengan konteks dua bit pecahan, maknanya:

```math
21\cdot2^{-2}=\frac{21}{4}=5.25.
```

Istilah *fixed* mengacu pada skala yang tetap untuk satu format. Format tidak memilih eksponen baru untuk setiap nilai, seperti floating-point yang akan dipelajari berikutnya.

### Model formal dan resolusi

Misalkan suatu format memiliki $n$ bit dan $F$ bit pecahan. Bilangan bulat yang didekode dari kata bit adalah $k$. Nilai yang diwakili:

```math
x=k\,2^{-F}.
```

Kita tulis satuan skala:

```math
\Delta=2^{-F}.
```

Jika kita menambah k satu tanpa keluar dari rentang, nilai x bertambah tepat sebesar $\Delta$.

```math
(k+1)\Delta-k\Delta=\Delta.
```

Resolusi berasal dari Latin *resolvere*, menguraikan atau melepaskan. Dalam pelajaran ini, resolusi adalah jarak nilai yang bertetangga dalam himpunan representasi, bukan jumlah digit desimal yang diperlihatkan pengguna.

### Rentang unsigned

Andaikan k didekode sebagai bilangan bulat tidak bertanda n-bit. Rentang k:

```math
0\le k\le2^n-1.
```

Kalikan dengan skala positif:

```math
0\le x\le (2^n-1)2^{-F}
=2^{n-F}-2^{-F}.
```

Untuk delapan bit dan $F=3$, resolusi $1/8$ dan nilai maksimum:

```math
(2^8-1)/8=255/8=31.875.
```

Ada 256 nilai berbeda. Memilih skala tidak menambah jumlah pola bit.

### Rentang signed komplemen dua

Untuk k bertanda komplemen dua dengan n bit, rentang bilangan bulatnya:

```math
-2^{n-1}\le k\le2^{n-1}-1.
```

Maka nilai dalam format fixed-point ini berada dalam rentang:

```math
-2^{n-1-F}\le x\le2^{n-1-F}-2^{-F}.
```

Contoh n=8 dan F=3:

```math
-16\le x\le15.875.
```

Terdapat nilai negatif -16 tetapi tidak ada +16. Ketidaksimetrian ini warisan komplemen dua, bukan kesalahan perhitungan.

Kebiasaan penamaan Q-format tidak sepenuhnya seragam; sebagian notasi memasukkan bit tanda dalam jumlah bit integral, sebagian tidak. Gunakan deklarasi eksplisit n, F, bertanda atau tidak, dan metode dekode.

Pada contoh ARM K24, alias Q15 ditulis sebagai Q dengan nol bit integral magnitudo dan 15 bit pecahan bertanda. Model dua-komplemen 16-bit dengan F=15 mempunyai rentang:

```math
-1\le x\le1-2^{-15}.
```

Jadi +1 tepat tidak terwakili dalam model ini. Pustaka dapat menyediakan operasi saturasi untuk konversi yang melampaui rentang, tetapi itu kebijakan operasi, bukan perubahan nilai maksimum format.

### Dekode dari bit mentah

Gunakan format bertanda 8-bit, F=3. Dekode bit 11101101.

**Langkah 1.** Tafsir tidak bertanda:

```math
u=128+64+32+8+4+1=237.
```

**Langkah 2.** Karena bit tanda 1, nilai komplemen dua:

```math
k=u-2^8=237-256=-19.
```

**Langkah 3.** Terapkan skala:

```math
x=-19/8=-2.375.
```

Jangan menempatkan tanda minus di depan dekode unsigned 237. Komplemen dua memiliki aturan sendiri.

### Encode nilai yang tepat terwakili

Ingin menyimpan -3.5 dalam format yang sama.

```math
k=x\,2^F=-3.5\cdot8=-28.
```

Nilai k berada dalam rentang -128 sampai 127. Karena k negatif, pola unsigned yang terkait:

```math
u=-28+256=228.
```

228 dalam biner delapan bit adalah 11100100.

Pemeriksaan balik: 228-256=-28; -28/8=-3.5.

### Pertukaran resolusi dan rentang

Bandingkan tiga format bertanda 8-bit:

| F | Resolusi | Minimum | Maksimum |
| --- | --- | --- | --- |
| 0 | 1 | -128 | 127 |
| 3 | 0.125 | -16 | 15.875 |
| 7 | 0.0078125 | -1 | 0.9921875 |

Makin besar F, jarak antar nilai makin kecil, tetapi rentang nilai juga menyusut.

Jika harus menyimpan posisi sampai 20, format F=7 tidak sesuai meskipun resolusinya tinggi. Jika harus membedakan nilai berjarak 0.01 pada daerah sekitar nol, F=3 tidak cukup.

**Epistemologi.** Rentang dan resolusi di atas diturunkan dari definisi. Kesesuaian suatu format untuk aplikasi membutuhkan toleransi galat dan batas nilai yang relevan. Tidak dapat diputuskan hanya dari jumlah bit.

**Sumber.** K23 N1275 §4.1.1, §4.2 bagian representasi dan K24 alias Q. Contoh pola bit dan rentang merupakan derivasi pedagogis baru.

## RDI03.02 — Penyelarasan skala, pembulatan dan saturasi fixed-point

### Pengubahan skala yang mempertahankan nilai

Misalkan sebuah format memakai $F_a$ bit pecahan dan format lain memakai $F_b$. Untuk mempertahankan nilai, diperlukan:

```math
k_a\,2^{-F_a}=k_b\,2^{-F_b}.
```

```math
k_b=k_a\,2^{F_b-F_a}.
```

Jika $F_b>F_a$, pengubahan skala memperbanyak faktor dua, tetapi k baru mungkin melampaui rentang format tujuan.

Jika $F_b<F_a$, pembagian dengan faktor dua mungkin menghasilkan bukan bilangan bulat. Maka perlu memilih pembulatan.

Contoh: pada F=2, nilai dengan k=7 adalah 1.75. Ubah ke F=5:

```math
k_b=7\cdot2^{5-2}=56.
```

Pemeriksaan:

```math
56/32=1.75.
```

### Mengapa penjumlahan perlu penyelarasan?

Ambil dua nilai:

```math
x=11\cdot2^{-2}=2.75,\qquad
y=-3\cdot2^{-3}=-0.375.
```

Tidak boleh langsung menjumlahkan k=11 dengan k=-3 dan membaca hasil pada satu skala, karena satuan mentah berbeda.

Pilih F=3 untuk hasil antara.

```math
x=22\cdot2^{-3},\qquad y=-3\cdot2^{-3}.
```

```math
x+y=(22-3)2^{-3}=19/8=2.375.
```

Apabila format tujuan meminta F=2, nilai mentah idealnya:

```math
k_b=19/2=9.5.
```

Dua nilai terdekat adalah 9 dan 10. Dalam model pembulatan terdekat dengan seri ke genap, pilih 10. Hasil 2.5, galat bertanda positif 0.125.

Pilih skala bersama yang cukup halus dan register hasil antara yang cukup lebar. Jika hasil antara sudah mengalami limpahan, pembulatan terakhir tidak bisa mengembalikan nilai yang hilang.

### Pembulatan menuju nol, ke bawah, ke atas dan terdekat

Tentukan $r=x\,2^F$. Jika r tidak bulat, gunakan salah satu aturan yang ditetapkan:

- Menuju nol: buang bagian pecahan besarnya, mendekati nol.
- Ke bawah: pilih bilangan bulat terbesar yang tidak melebihi r.
- Ke atas: pilih bilangan bulat terkecil yang tidak kurang dari r.
- Terdekat: pilih bilangan bulat yang jaraknya paling kecil dari r.

Jika dua pilihan terdekat sama jauh, sebuah aturan pemutus seri dibutuhkan. Salah satu pilihan adalah seri ke genap, yaitu memilih k genap.

Untuk $r=-3.5$, dua tetangga adalah -4 dan -3. Menuju nol memberi -3, ke bawah -4, ke atas -3, dan terdekat-seri-genap memberi -4.

Maka pergeseran bit ke kanan pada data signed tidak otomatis setara dengan pembulatan menuju nol. Misalnya, pembagian matematis -7 oleh 2 adalah -3.5. Pembulatan ke bawah memberi -4, sedangkan menuju nol memberi -3. Perilaku instruksi atau operator bahasa tertentu harus diperiksa terpisah.

### Galat kuantisasi

Kuantisasi berasal dari Latin *quantus*, seberapa banyak. Kita memetakan nilai dari domain yang lebih luas ke suatu himpunan nilai terpisah.

Misalkan x berada dalam rentang yang memungkinkan pemilihan tetangga terdekat dan skala $\Delta$. Bila format memakai pembulatan terdekat, jarak maksimum ke salah satu tetangga adalah $\Delta/2$.

```math
\lvert \hat x-x\rvert\le \frac{\Delta}{2}.
```

**Bukti.** Jika x persis sama dengan satu nilai yang terwakili, galat nol. Jika tidak, x berada di antara kΔ dan $(k+1)\Delta$ untuk suatu k. Kedua jarak tidak negatif dan jumlahnya Δ:

```math
(x-k\Delta)+((k+1)\Delta-x)=\Delta.
```

Jarak yang lebih kecil tidak dapat melebihi setengah Δ. Pemutus seri tidak mengubah besar galat pada titik tengah.

Ini batas galat kuantisasi tunggal. Tidak berlaku untuk limpahan, saturasi jauh di luar rentang, atau seluruh rangkaian operasi tanpa analisis lanjutan.

### Perkalian dan hasil antara

Misalkan $x=k_x2^{-F_x}$ dan $y=k_y2^{-F_y}$.

```math
xy=(k_xk_y)\,2^{-(F_x+F_y)}.
```

Jadi perkalian mentah menambahkan jumlah bit pecahan.

Contoh dengan F=3, nilai x=1.5 dan y=-1.25:

```math
k_x=12,\qquad k_y=-10.
```

```math
k_p=12(-10)=-120,\qquad F_p=6.
```

Hasil tepat:

```math
xy=-120/64=-1.875.
```

Jika ingin hasil F=3, k tujuan -120/8=-15, tepat. Akan tetapi, untuk dua operand bertanda n-bit, hasil mentah mungkin membutuhkan hingga 2n bit bertanda agar aman.

Mengapa? Magnitudo masing-masing k maksimal $2^{n-1}$, sehingga magnitudo hasil maksimal $2^{2n-2}$. Rentang signed 2n-bit mempunyai maksimum positif $2^{2n-1}-1$, yang cukup untuk nilai ini jika n≥2, juga cukup untuk hasil negatifnya.

Contoh ujung: dua nilai minimum -128 dikalikan memberi 16384. Hasil itu tidak muat pada signed 8-bit, meskipun kedua masukan sah.

### Pembagian dan faktor skala

Misalkan y tidak nol. Target hasil memiliki F_r bit pecahan.

```math
\frac{x}{y}=\frac{k_x}{k_y}
2^{F_y-F_x}.
```

Maka hasil mentah ideal:

```math
k_r^\ast=\frac{k_x}{k_y}2^{F_y-F_x+F_r}.
```

Contoh F_x=F_y=F_r=3. Ambil x=1 dan y=3, maka k_x=8, k_y=24.

```math
k_r^\ast=\frac8{24}2^3=\frac83.
```

Pembulatan terdekat memberi 3, sehingga hasil 3/8. Galat:

```math
\frac38-\frac13=\frac1{24}.
```

Jika kita membagi mentah terlebih dahulu menggunakan pembagian integer yang membuang pecahan, 8/24 menjadi 0. Memperbesar 0 kemudian tidak mengembalikan informasi pecahan. Lakukan penskalaan pembilang dengan lebar cukup sebelum pembulatan akhir.

Pembagi nol berada di luar domain pembagian matematis biasa. Kebijakan error atau hasil khusus harus ditetapkan; fixed-point tidak otomatis mewarisi aturan IEEE floating-point.

### Limpahan, saturasi dan pembungkusan

Overflow atau limpahan berarti nilai yang diinginkan berada di luar jangkauan representasi. Saturasi berasal dari Latin *saturare*, memenuhi. Dalam kebijakan saturasi, nilai dijepit ke batas rentang.

Untuk format signed 8-bit dengan F=3, bilangan mentah legal -128 sampai 127. Definisikan:

```math
\operatorname{sat}(k)=\min(127,\max(-128,k)).
```

Jika dua nilai 13 dan 8 dijumlahkan, hasil mentah masing-masing 104 dan 64. Jumlah tepat 168.

Saturasi:

```math
\operatorname{sat}(168)=127.
```

Nilai keluaran $127/8=15.875$, bukan 21.

Kebijakan lain yang dapat dimodelkan adalah pembungkusan modulo:

```math
u=k\bmod256,\quad
k_{\mathrm{akhir}}=
\begin{cases}
u,&u<128,\\
u-256,&u\ge128.
\end{cases}
```

Untuk k=168, hasil signed 168-256=-88, yaitu -11 pada F=3.

Kebijakan ketiga adalah melaporkan error dan tidak mengklaim nilai representasi yang sah.

Ketiganya mempunyai perilaku berbeda. Jangan menyatakan bahwa setiap tipe signed C membungkus ketika overflow; operasi bahasa C dengan bilangan bulat bertanda mempunyai aturan tersendiri.

### Saturasi mengubah sifat aljabar

Tentukan operasi tambah saturasi pada mentah signed delapan bit. Nilai a=100, b=50, c=-50.

```math
(a\oplus b)\oplus c
=\operatorname{sat}(127-50)=77.
```

Tetapi:

```math
a\oplus(b\oplus c)
=\operatorname{sat}(100+0)=100.
```

Kedua hasil berbeda walaupun penjumlahan bilangan bulat biasa asosiatif. Urutan operasi dan kapan saturasi diterapkan menentukan hasil.

Dalam fixed-point, akumulator lebih lebar dapat mempertahankan nilai antara dan menunda pengurangan presisi sampai saat yang tepat. Tetapi desain harus mempertimbangkan nilai maksimum jumlah banyak suku, bukan hanya lebar satu perkalian.

**Sumber.** K23 N1275 §4.1.1 dan bagian representasi §4.2, K24 dokumentasi sat, mult, toFrac, tambah jenuh dan metode tanpa jenuh, serta Vector Shift. Pembulatan, rentang, dan kebijakan overflow contoh ditentukan eksplisit; tidak mengklaim seluruh API C atau ARM menggunakan aturan yang sama.


## Latihan bertahap

Gunakan format yang dinyatakan pada tiap soal. Kebijakan pembulatan atau saturasi hanya berlaku jika dinyatakan.

### A. Skala, rentang dan representasi

**1.** k=17, F=2. Berapa nilai fixed-point?

**2.** k=-23, F=3. Berapa nilai?

**3.** F=6. Berapa resolusi, dan berapa perubahan nilai jika k bertambah 5?

**4.** Format unsigned n=5, F=2. Tentukan rentang dan jumlah nilai berbeda.

**5.** Format signed komplemen dua n=5, F=2. Tentukan rentang, jumlah nilai dan resolusi.

**6.** Format signed n=12, F=7. Tentukan nilai minimum dan maksimum eksak dalam pecahan.

**7.** Model Q15 bertanda 16-bit, F=15. Apakah +1 dan -1 dapat terwakili tepat?

**8.** Dalam format signed 8-bit F=4, dekode pola 00110100.

**9.** Dalam format signed 8-bit F=4, dekode pola 11101000.

**10.** Dalam format 8-bit F=4 unsigned, dekode pola yang sama pada soal 9.

**11.** Encode 3.125 pada signed 8-bit F=3 sebagai bit delapan posisi, bila cocok persis.

**12.** Encode -2.5 pada format soal 11.

**13.** Apakah 1.2 dapat direpresentasikan tepat pada format F=3? Jelaskan.

**14.** Apakah 1.25 dapat terwakili pada F=3? Jika ya, tentukan k.

**15.** Ambil k=76. Tentukan x bila F=2, F=4 dan F=6.

**16.** Mengapa pola bit mentah tidak memiliki satu makna fixed-point tanpa metadata format?

**17.** Untuk sensor hipotetis yang harus menampung 0 sampai 25 dengan resolusi tidak lebih dari 0.125, apakah unsigned 8-bit F=3 memenuhi kedua syarat?

**18.** Pada signed 8-bit, bandingkan F=2 dengan F=5 dari segi rentang dan resolusi.

**19.** Dengan unsigned F=4 dan kebutuhan nilai maksimum minimal 30, tentukan n terkecil.

**20.** Dengan signed F=4 dan kebutuhan nilai tepat +30 dan -30, tentukan n terkecil.

### B. Skala ulang dan operasi

**21.** k=13 pada F=3 diubah ke F=5 dengan nilai tetap. Tentukan k tujuan.

**22.** k=-24 pada F=5 diubah ke F=2 dengan nilai tetap jika mungkin.

**23.** k=15 pada F=4 diubah ke F=2. Tentukan k tujuan dengan menuju nol dan terdekat.

**24.** k=-15 pada F=4 diubah ke F=2. Tentukan k tujuan dengan menuju nol, ke bawah, ke atas dan terdekat.

**25.** Bilangan x=9/8 ingin dibulatkan ke F=2 menggunakan terdekat-seri-genap. Berapa nilai hasil dan galat bertanda?

**26.** Nilai x=-9/8 ingin dibulatkan dengan aturan sama pada F=2. Hitung hasil dan galat bertanda.

**27.** F=5, pembulatan terdekat dalam rentang. Berapa batas galat absolut satu pembulatan?

**28.** Jumlahkan x=5/4 dengan y=7/8 dengan skala bersama F=3. Berapa k akhir dan nilai?

**29.** Kurangkan y=-3/16 dari x=9/4 dengan skala bersama F=4.

**30.** Dua nilai dengan mentah k_x=5, F_x=2 dan k_y=-6, F_y=3 dikalikan. Tentukan k mentah hasil, F hasil dan nilai tepat.

**31.** Hasil soal 30 hendak disimpan pada F=2 dengan pembulatan terdekat-seri-genap. Tentukan k dan galat.

**32.** Dua operand signed 8-bit mempunyai mentah -128 dan -128. Berapa hasil mentah? Apakah signed 16-bit cukup?

**33.** Pada F=3, bagi x=2 dengan y=3 ke target F=3, pembulatan terdekat. Tentukan k dan galat bertanda.

**34.** x mempunyai k=7, F_x=2; y mempunyai k=3, F_y=3; target F_r=2. Tentukan k ideal dan hasil pembulatan terdekat.

**35.** Pada format signed 8-bit F=4, jumlah mentah 140. Tentukan keluaran saturasi dan wrap.

**36.** Pada format signed 8-bit F=4, jumlah mentah -140. Tentukan keluaran saturasi dan wrap.

**37.** Format unsigned 8-bit F=2: k=260 setelah suatu operasi. Bandingkan nilai hasil saturasi dan wrap.

**38.** Untuk signed 8-bit, operasi tambah jenuh dengan a=120,b=20,c=-20. Bandingkan $(a\oplus b)\oplus c$ dan $a\oplus(b\oplus c)$.

**39.** Jelaskan mengapa pembulatan terdekat memiliki batas setengah Δ dalam rentang tetapi saturasi dapat mempunyai galat lebih besar.

**40.** Empat hasil perkalian bertanda 8-bit mentah dapat masing-masing bernilai positif 16384. Berapa jumlah terburuknya dan lebar signed minimum yang cukup untuk hasil positif itu?

## Pembahasan latihan

### A. Skala, rentang dan representasi

**1.** $17/4=4.25$.

**2.** $-23/8=-2.875$.

**3.** $\Delta=1/64$. Lima kenaikan mentah memberi perubahan $5/64=0.078125$.

**4.** k dari 0 sampai 31. Nilai 0 sampai $31/4=7.75$, dengan 32 nilai.

**5.** k dari -16 sampai 15. Nilai -4 sampai 3.75, dengan 32 nilai; resolusi 1/4.

**6.** k minimum -2048 dan maksimum 2047. Nilai minimum $-2048/128=-16$. Maksimum $2047/128=16-1/128$.

**7.** -1 memiliki k=-32768, sah. +1 memerlukan k=32768, melebihi maksimum 32767. Jadi hanya -1 tepat terwakili.

**8.** Pola 00110100 bernilai unsigned 52 dan bertanda positif. Skala memberi $52/16=3.25$.

**9.** 11101000 bernilai unsigned 232. Dekode signed memberi $232-256=-24$. Nilai $-24/16=-1.5$.

**10.** Unsigned memberi $232/16=14.5$. Pola sama, interpretasi berbeda.

**11.** k=$3.125\cdot8=25$. Pola bit 00011001.

**12.** k=-20. Pola unsigned mentah $256-20=236$, yaitu 11101100.

**13.** $1.2\cdot8=9.6$ bukan bilangan bulat, sehingga tidak tepat terwakili.

**14.** $1.25\cdot8=10$. Jadi terwakili, k=10.

**15.** Dengan F=2, $x=19$; F=4, $x=4.75$; F=6, $x=1.1875$.

**16.** Pola bit perlu aturan signed/unsigned dan skala F agar k serta x ditentukan. Sebuah kata dapat mewakili nilai berbeda untuk format berbeda.

**17.** Ya. Resolusi F=3 adalah 0.125, dan rentang unsigned 8-bit sampai $255/8=31.875$. Kedua syarat dipenuhi dalam model.

**18.** F=2: resolusi 0.25, rentang -32 sampai 31.75. F=5: resolusi $1/32$, rentang -4 sampai $127/32=3.96875$. F=5 lebih halus tetapi rentang lebih sempit.

**19.** Butuh k maksimum setidaknya $30\cdot16=480$. Delapan bit maksimal 255, sembilan maksimal 511. Jadi n=9.

**20.** Butuh k=480 dan -480. Signed 9-bit hanya -256 sampai 255. Signed 10-bit -512 sampai 511, cukup. Jadi n=10.

### B. Skala ulang dan operasi

**21.** $k_b=13\cdot2^{5-3}=52$.

**22.** $k_b=-24/8=-3$, tepat. Kedua format mewakili -0.75.

**23.** Mentah ideal $15/4=3.75$. Menuju nol memberi 3; terdekat memberi 4.

**24.** Mentah ideal -3.75. Menuju nol -3, ke bawah -4, ke atas -3, terdekat -4.

**25.** Mentah ideal $(9/8)\cdot4=4.5$. Seri ke genap memilih k=4. Hasil 1; galat $1-9/8=-1/8$.

**26.** Mentah ideal -4.5, memilih -4. Hasil -1; galat $-1-(-9/8)=1/8$.

**27.** $\Delta/2=2^{-5}/2=1/64$.

**28.** Dengan F=3, x mempunyai k=10, y=7. Hasil $(10+7)/8=17/8=2.125$.

**29.** x menjadi k=36 dan y k=-3 pada F=4. Selisih k=39. Nilai $39/16=2.4375$.

**30.** Hasil mentah $5(-6)=-30$, F=2+3=5. Nilai $-30/32=-15/16$.

**31.** Mentah tujuan $(-15/16)\cdot4=-15/4=-3.75$. Terdekat k=-4, nilai -1, galat $-1-(-15/16)=-1/16$.

**32.** Hasil 16384. Signed 16-bit maksimum 32767 sehingga cukup.

**33.** k_x=16 dan k_y=24. Mentah ideal hasil $16\cdot8/24=16/3$. Terdekat k=5, nilai 5/8. Galat:

```math
\frac58-\frac23=-\frac1{24}.
```

**34.** Mentah tujuan:

```math
k_r^\ast=\frac73\,2^{3-2+2}=\frac{56}{3}.
```

Terdekat k=19; nilai 19/4=4.75. Hasil tepat $14/3$ karena x=7/4 dan y=3/8.

**35.** Saturasi memberi k=127, nilai $127/16=7.9375$. Wrap memberi $140-256=-116$, nilai -7.25.

**36.** Saturasi memberi k=-128, nilai -8. Wrap memberi $-140+256=116$, nilai 7.25.

**37.** Saturasi unsigned memberi k=255, nilai 63.75. Wrap modulo 256 memberi k=4, nilai 1.

**38.** Bentuk pertama: saturasi 140 menjadi 127; lalu $127-20=107$. Bentuk kedua: b+c=0; kemudian 120. Hasil 107 dan 120.

**39.** Di rentang interior, representasi tetangga dibatasi jarak Δ, sehingga pemilihan terdekat paling jauh Δ/2. Di luar rentang, saturasi menjepit nilai ke batas yang bisa berada sejauh apa pun dari nilai keinginan.

**40.** Jumlah $4\cdot16384=65536=2^{16}$. Signed 17-bit maksimum $2^{16}-1=65535$, belum cukup. Signed 18-bit maksimum $2^{17}-1$, cukup.

## Evaluasi mandiri

**E1.** Format signed 10-bit F=6. Turunkan resolusi, nilai minimum dan maksimum, jumlah nilai, dan tentukan apakah +8 dapat direpresentasikan.

**E2.** Dalam signed 8-bit F=3, encode nilai -6.25, lalu dekode hasilnya untuk verifikasi.

**E3.** Nilai x=13/8 dan y=-7/16. Hitung x+y tepat dengan penyelarasan F=4, lalu bulatkan ke F=2 dengan seri ke genap. Nyatakan galat.

**E4.** Ubah k=-31 F=5 ke F=2 dengan empat aturan: menuju nol, ke bawah, ke atas, terdekat. Bandingkan hasil numerik.

**E5.** x mempunyai k=-9, F=3; y mempunyai k=7, F=2. Hitung produk tepat, F produk, dan hasil sesudah pembulatan ke F=3.

**E6.** x=5/4, y=3/2. Target F=4. Hitung k ideal pembagian, k terdekat dan galat bertanda.

**E7.** Pada signed 8-bit F=3, jumlah mentah 150. Bandingkan tiga kebijakan: saturasi, wrap dan error eksplisit. Nyatakan nilai matematis yang diinginkan.

**E8.** Buktikan secara umum batas galat absolut pembulatan terdekat setengah Δ pada representasi yang mempunyai kisi berjarak Δ di sekitar nilai yang dibulatkan. Berikan syarat batas.

**E9.** Pilih F terbesar untuk signed 8-bit yang tetap dapat menyimpan tepat 3 dan -3. Berapa resolusi? Apakah syarat pembulatan absolut maksimum 0.02 di dalam rentang dipenuhi?

**E10.** Dua operand signed 8-bit F=3 dikalikan, lalu 10 hasil produk mentah dijumlahkan. Tentukan lebar signed akumulator minimum yang menampung jumlah positif maksimum semua produk, dan jelaskan kapan melakukan rescaling dan saturasi.

## Pembahasan evaluasi

**E1.** Resolusi $2^{-6}=1/64$. k dari -512 sampai 511, sehingga:

```math
-8\le x\le 8-\frac1{64}.
```

Ada 1024 nilai. +8 memerlukan k=512, tidak sah.

**E2.** k=$-6.25\cdot8=-50$. Pola bit setara unsigned $256-50=206$, yaitu 11001110. Dekode: $(206-256)/8=-50/8=-6.25$.

**E3.** F=4 memberi k_x=26 dan k_y=-7. Jumlah 19, nilai $19/16=1.1875$. Pada F=2, k ideal $19/4=4.75$, dibulatkan menjadi 5. Nilai 5/4, galat $5/4-19/16=1/16$.

**E4.** k ideal $-31/8=-3.875$. Menuju nol -3, ke bawah -4, ke atas -3, terdekat -4. Nilai masing-masing -0.75, -1, -0.75, -1 pada F=2.

**E5.** Produk mentah -63, F produk 5. Nilai $-63/32$. Target F=3: k ideal $-63/4=-15.75$, terdekat -16. Nilai -2, galat $-2+63/32=-1/32$.

**E6.** Rasio tepat $(5/4)/(3/2)=5/6$. Mentah ideal pada F=4 adalah $16(5/6)=40/3$. Terdekat k=13. Hasil 13/16, galat:

```math
\frac{13}{16}-\frac56=-\frac1{48}.
```

**E7.** Nilai yang diinginkan $150/8=18.75$. Saturasi k=127 memberi 15.875; wrap k=150-256=-106 memberi -13.25; error eksplisit menolak hasil di luar rentang. Pilihan berbeda tidak boleh disembunyikan oleh satu notasi bit.

**E8.** Tetangga a dan a+Δ mengapit x. Jarak dari x ke kedua tetangga berjumlah Δ. Karena keduanya tidak negatif, paling sedikit satu jarak ≤ Δ/2. Memilih tetangga terdekat menghasilkan batas itu, dengan kesamaan pada titik tengah. Syarat: dua tetangga sah dan tidak ada overflow; batas tidak berlaku untuk saturasi di luar kisi.

**E9.** Agar +3 terwakili, perlu $3\cdot 2^F\le127$. F=5 memberi 96, sah; F=6 memberi 192, tidak sah. Jadi F=5, resolusi 1/32. Batas galat terdekat $1/64=0.015625<0.02$ di kondisi interior.

**E10.** Produk positif maksimum $128^2=16384$. Sepuluh hasil memberi 163840. Signed 18-bit maksimum 131071, belum cukup; signed 19-bit maksimum 262143, cukup. Akumulasikan hasil dengan skala produk F=6 dalam penyimpan cukup lebar; setelah jumlah akhir, sesuaikan F tujuan, bulatkan dan gunakan kebijakan saturasi atau error yang disepakati jika diperlukan. Ini menghindari saturasi per-suku yang dapat mengubah hasil.

## Rangkuman

Fixed-point merepresentasikan bilangan sebagai k dengan skala $2^{-F}$. Bit mentah perlu konteks signedness, lebar dan skala. Resolusi dan rentang saling bertukar ketika F berubah pada n tetap. Penyelarasan skala, lebar perantara, aturan pembulatan, dan kebijakan overflow menentukan aritmetika. Pembulatan terdekat pada kisi yang sah memiliki batas galat absolut setengah resolusi; saturasi/wrap merupakan keputusan lain dengan sifat aljabar berbeda.

### Kredit sumber

K23 WG14 N1275 (2007), draf ekstensi embedded C, §4.1.1 dan §4.2 representasi. K24 ARM CMSIS-DSP dokumentasi fixed-point dan kebijakan fungsi terkait, diperiksa pada bagian yang disebut. Latihan, bukti, tabel dan solusi adalah bahan ajar baru, bukan kutipan atau klaim kesesuaian kompilator/perangkat yang belum diuji.
