# Bab 5.1 A — Penyimpanan keadaan dan waktu

Dalam logika kombinatorial ideal, keluaran ditentukan oleh masukan sekarang. Tetapi komputer harus mengingat hasil sebelumnya. Kita akan mempelajari bagaimana sebuah rangkaian memiliki keadaan, bagaimana keadaan diperbarui, serta mengapa model diskret memerlukan syarat waktu fisik.

Bedakan dua tingkat sejak awal: persamaan bit menjelaskan perilaku logis; tegangan, waktu perambatan, dan kestabilan adalah bagian implementasi fisik. Persamaan Boolean saja tidak menjamin rangkaian fisik bekerja.

## TCA05.01 — Umpan balik, bistabilitas dan penyimpanan bit

Umpan balik (*feedback*) terjadi apabila keluaran memengaruhi masukannya kembali. Umpan balik positif memperkuat suatu perubahan. Ia dapat mempertahankan keadaan melalui penguatan berulang, tidak sekadar menghitung fungsi satu arah.

Dua inverter yang disambung silang memberikan model:

```math
A=\neg B,\qquad B=\neg A.
```

Pada aljabar Boolean, ada dua solusi $(A,B)=(0,1)$ atau $(1,0)$. Bistabilitas berarti dua konfigurasi stabil yang dapat mewakili dua nilai. Istilah *bi-* berarti dua.

Mengapa persamaan ini menyimpan bit? Jika sistem telah berada pada salah satu pasangan valid, masing-masing inverter mendukung nilai yang dibutuhkan inverter lain. Mengubah masukan luar tidak diperlukan selama energi diberikan dan gangguan tetap dalam batas kemampuan pemulihan.

Namun dua solusi Boolean tidak sendiri membuktikan kestabilan fisik. Inverter nyata mempunyai karakteristik transfer tegangan kontinu. Gabungkan dua karakteristik inverter menjadi pemetaan $V_{\rm out}=F(V_{\rm in})$, lalu umpan balik memaksa keadaan setimbang memenuhi $v=F(v)$.

Sebagai model iterasi ilustratif, dekat titik setimbang $v_*$, gangguan kecil $\delta$ setelah satu putaran kira-kira berubah menjadi $F'(v_*)\delta$. Jika magnitudonya kurang dari satu, gangguan kecil mengecil dalam model tersebut. Jika lebih besar dari satu, dapat menjauh. Model ini bukan pengganti analisis rangkaian waktu kontinu, tetapi menjelaskan mengapa titik setimbang belum tentu stabil.

Pada penyimpanan nyata dengan umpan balik positif, biasanya terdapat dua keadaan logis stabil dan satu keadaan setimbang antara keduanya yang tidak stabil, disebut metastabil. Kita akan membahas akibatnya pada bagian B.

Penyimpanan bit bukan persistensi tanpa daya. Sel berbasis umpan balik aktif umumnya kehilangan keadaan ketika daya dilepas; teknologi nonvolatil dibahas di bab memori.

**Epistemologi.** Struktur umpan balik menjelaskan kemungkinan memori, tetapi validitas fisik bergantung pada perangkat, suplai, noise, waktu dan kondisi operasi.

## TCA05.02 — SR latch dan keadaan terlarang

*Latch* berarti pengunci. SR berasal dari *set* (menetapkan satu) dan *reset* (menghapus menjadi nol). Kita menganalisis model latch aktif-tinggi dari dua gerbang NOR silang.

Definisikan keluaran $Q,P$, dengan harapan $P=\neg Q$ pada keadaan valid. Persamaan setimbang:

```math
Q=\neg(R\lor P),\qquad P=\neg(S\lor Q).
```

Jika $S=R=0$, persamaan menjadi dua inversi silang. Dua keadaan valid sebelumnya bertahan. Jika $S=1,R=0$, persamaan kedua memaksa $P=0$, sehingga pertama memberi $Q=1$. Jika $S=0,R=1$, pertama memaksa $Q=0$, kedua memberi $P=1$.

| S | R | Q yang dituju | P yang dituju | Makna |
| --- | --- | --- | --- | --- |
| 0 | 0 | lama | komplemen lama | simpan |
| 1 | 0 | 1 | 0 | set |
| 0 | 1 | 0 | 1 | reset |
| 1 | 1 | 0 | 0 | masukan terlarang |

Kombinasi terakhir memaksa kedua keluaran nol, sehingga relasi komplemen tidak terpenuhi. Ketika kedua kontrol dilepas sekaligus, perambatan fisik dan ketidakseimbangan dapat menentukan keadaan akhir, atau menyebabkan metastabilitas sementara. Jangan memberi hasil pasti hanya berdasarkan tabel Boolean.

Versi NAND silang menggunakan kontrol aktif-rendah, sering ditulis $\bar S,\bar R$. Operasi aktif ketika sinyal nol. Persamaan:

```math
Q=\neg(\bar S\land P),\qquad P=\neg(\bar R\land Q).
```

Jika $\bar S=\bar R=1$, simpan. Jika $\bar S=0,\bar R=1$, set. Jika $\bar S=1,\bar R=0$, reset. Jika keduanya nol, kedua keluaran menjadi satu dan keadaan tidak valid. Berhati-hatilah: keadaan terlarang bergantung pada polaritas kontrol, bukan aturan universal "kedua sinyal satu".

SR latch merupakan contoh pedagogis untuk memahami umpan balik; materi MIT 6.004 yang dirujuk menggunakan implementasi alternatif D latch berbasis multiplexer. Kita tidak menyatakan bahwa seluruh rangkaian penyimpanan nyata wajib memakai bentuk SR tersebut.

## TCA05.03 — D latch, enable dan transparansi

Huruf D berarti *data*. D latch menerima satu nilai data $D$ dan kontrol $G$ (gate atau enable). Pada model aktif-tinggi, ketika $G=1$, latch terbuka; ketika $G=0$, latch menyimpan keadaan.

Relasi ideal:

```math
Q_{\rm next}=(G\land D)\lor(\neg G\land Q).
```

Ketika $G=0$, ruas kanan menjadi $Q$. Ketika $G=1$, ruas kanan menjadi $D$. Persamaan adalah fungsi pemilihan, bukan pernyataan bahwa keluaran fisik berubah tanpa waktu perambatan.

Kita dapat membentuk model logis D latch dari SR dengan $S=G\land D$, $R=G\land\neg D$. Untuk masukan Boolean stabil, $S\land R=0$ karena $D\land\neg D=0$. Akan tetapi jalur $D$ dan $\neg D$ dapat memiliki delay berbeda. Syarat logis tidak otomatis menghilangkan seluruh hazard waktu fisik.

Alternatif MIT 6.004 menggunakan multiplexer 2-ke-1. Masukan pertama adalah $Q$ yang diumpan balik, masukan kedua $D$, pemilihnya $G$. Saat pemilih nol, lintasan umpan balik menyimpan; saat satu, data mengalir.

*Transparansi* berarti keluaran mengikuti perubahan input selama latch terbuka setelah delay yang diperlukan. Contoh latch terbuka dengan $D$ berubah dari 0 ke 1 lalu 0. Jika setiap nilai bertahan cukup lama, $Q$ dapat mengikuti semua perubahan itu. Ketika latch ditutup, ia mempertahankan nilai terakhir yang ditangkap secara sah.

Hal penting: latch bukan sakelar yang memiliki batas waktu intrinsik nol. Saat memilih mode memori, input harus stabil cukup lama sebelum dan sesudah penutupan. Untuk MUX *lenient* abstrak MIT, misalkan batas perambatan $t_{\rm PD}$ berlaku bagi jalur yang ditentukan. Menunggu satu $t_{\rm PD}$ membuat keluaran data stabil; menunggu satu lagi membuat cabang umpan balik juga siap. Setelah kontrol menutup, tahan data satu $t_{\rm PD}$ lagi. Ini derivasi konservatif untuk model tersebut, bukan angka universal semua latch.

Jika latch transparan dipakai dalam sistem dengan fungsi keadaan berikutnya $D=\neg Q$, membuka terlalu lama dapat membuat perubahan berulang di lingkar umpan balik. Persamaan $Q_{\rm next}=\neg Q$ seharusnya hanya berlaku sekali per update, bukan osilasi sepanjang fase terbuka. Ini memotivasi penyimpanan yang dipicu tepi.

## TCA05.04 — D flip-flop, edge dan register

*Flip-flop* merujuk pada elemen penyimpanan yang dapat berpindah antara dua keadaan. Dalam konvensi bab ini, flip-flop D dipicu tepi; latch peka tingkat.

Clock adalah sinyal periodik yang mengoordinasikan waktu pembaruan. Tepi naik (*rising edge*) adalah transisi 0 ke 1; tepi turun transisi 1 ke 0.

Abstraksi flip-flop D tepi naik: pada tepi aktif ke-$k$, ambil data yang telah memenuhi syarat timing. Keadaan yang tampak setelah perambatan valid:

```math
Q_{k+1}=D_k.
```

Indeks $D_k$ berarti data yang disiapkan sebelum tepi tersebut, dan $Q_k$ keadaan sebelum tepi. Jika tidak ada tepi aktif yang sah, perubahan $D$ tidak seharusnya mengubah keadaan $Q$.

Model dua latch master-slave memperjelas perbedaannya. Untuk flip-flop tepi naik, master terbuka saat clock rendah, slave tertutup. Master mengikuti $D$, tetapi keluaran slave masih tetap. Saat tepi naik, master menutup dan slave membuka, menerima nilai master yang stabil. Saat clock tinggi, master menyimpan sehingga slave walaupun terbuka tidak mendapatkan data baru. Saat tepi turun, slave menutup dan master membuka ulang.

Ini model konseptual. Rangkaian fisik harus menjamin tidak ada transparansi langsung yang meloloskan perubahan data melewati kedua latch sekaligus. Delay pengendali, variasi, dan constraint hold antara latch penting. Membalik sinyal clock dengan gerbang sembarang bukan bukti otomatis kedua fase aman.

Nand2Tetris memakai DFF sebagai primitif simulasi, dengan kontrak diskret bahwa keluaran pada langkah sekarang sama dengan masukan pada langkah sebelumnya. Simulasi logis ini mengabstraksikan rincian analog. Jangan menyamakan operasi tick/tock simulator dengan semua detail gelombang clock fisik.

Sebuah register $w$ bit dapat dibentuk secara logis dari $w$ elemen penyimpan satu bit dengan clock bersama. Vektor keadaan dapat mengambil maksimal $2^w$ konfigurasi. Jika register memiliki sinyal load $L$, masukan tiap DFF memilih data baru saat $L=1$ atau keluaran lama saat $L=0$.

```math
\mathbf Q_{k+1}=
\begin{cases}
\mathbf D_k,&L_k=1,\\
\mathbf Q_k,&L_k=0.
\end{cases}
```

Contoh register 4 bit awal 0011. Pada tepi pertama, $L=1,D=1001$, keadaan menjadi 1001. Pada tepi berikut, $L=0,D=0110$, keadaan tetap 1001. Pada tepi ketiga $L=1,D=0000$, keadaan menjadi 0000.

Tabel jejak tersebut menguji aturan update, belum menguji timing nyata atau keadaan awal setelah daya dipasang. Keadaan awal harus diberikan oleh reset atau mekanisme yang terdokumentasi.

## TCA05.05 — Setup, hold dan batas clock

*Setup time* adalah waktu minimum data harus sudah stabil sebelum tepi sampel. *Hold time* adalah waktu minimum data harus tetap stabil setelah tepi sampel. Dua kondisi ini adalah syarat operasi perangkat penyimpan.

Misalkan flip-flop sumber A mengirim data melalui logika kombinatorial ke flip-flop tujuan B. Tepi clock ideal keduanya bersamaan. Gunakan:
- $t_{\rm cq,max}$: batas atas clock-to-Q sumber.
- $t_{\rm cq,min}$: batas bawah waktu Q lama masih stabil setelah clock (contamination).
- $t_{\rm comb,max}$: batas perambatan maksimum jalur kombinatorial.
- $t_{\rm comb,min}$: batas perambatan minimum/contamination jalur.
- $t_{\rm su,B},t_{\rm h,B}$: setup dan hold tujuan.

Tepi pada waktu 0 meluncurkan data baru. Data tujuan paling lambat stabil pada

```math
t_{\rm arr,max}=t_{\rm cq,max}+t_{\rm comb,max}.
```

Tepi tujuan berikutnya pada $T$ menuntut data stabil setidaknya sejak $T-t_{\rm su,B}$. Karena itu:

```math
T\ge t_{\rm cq,max}+t_{\rm comb,max}+t_{\rm su,B}.
```

Ini syarat setup. Periksa semua jalur, gunakan maksimum ruas kanan. Frekuensi clock ideal maksimum $1/T_{\rm min}$.

Untuk hold, data lama harus bertahan setelah tepi tujuan sekarang. Perubahan data baru paling dini pada

```math
t_{\rm arr,min}=t_{\rm cq,min}+t_{\rm comb,min}.
```

Syarat hold:

```math
t_{\rm cq,min}+t_{\rm comb,min}\ge t_{\rm h,B}.
```

Perhatikan: tidak ada $T$ dalam ketidaksamaan hold ini. Memperlambat clock tidak otomatis memperbaiki hold. Jalur terlalu cepat perlu ditangani dalam desain waktu, misalnya menambah delay minimum dengan analisis ulang setup, atau memilih elemen yang sesuai.

Contoh hipotetis: $t_{\rm cq,max}=0{,}8$ ns, $t_{\rm comb,max}=3{,}2$ ns, $t_{\rm su}=0{,}5$ ns. Batas periode 4,5 ns, frekuensi sekitar 222,2 MHz sebelum margin. Jika delay minimum clock-to-Q 0,2 ns dan kombinatorial 0,1 ns, tetapi hold 0,4 ns, maka jalur lama hanya dijamin stabil 0,3 ns. Hold gagal sebesar 0,1 ns pada clock ideal. Tidak ada pilihan periode yang memperbaikinya tanpa perubahan kondisi lain.

Clock skew adalah selisih waktu kedatangan clock. Definisikan $\Delta=t_{\rm capture}-t_{\rm launch}$ untuk tepi yang secara logis bersamaan. Tepi capture sekarang pada $\Delta$, berikutnya pada $T+\Delta$. Maka:

```math
T\ge t_{\rm cq,max}+t_{\rm comb,max}+t_{\rm su,B}-\Delta
```

```math
t_{\rm cq,min}+t_{\rm comb,min}\ge t_{\rm h,B}+\Delta.
```

Skew positif memberi lebih banyak waktu setup tetapi membuat hold lebih ketat. Skew negatif sebaliknya. Jika hanya diketahui $|\Delta|\le s$, desain konservatif memasukkan $s$ pada ruas kanan masing-masing syarat (kasus terburuk berbeda). Clock jitter, ketidakpastian, variasi proses, tegangan dan suhu dapat menuntut margin tambahan.

Jika masukan luar $X$ diolah oleh logika sebelum mencapai input register, setup relatif clock untuk $X$ perlu sekurang-kurangnya $t_{\rm comb,max}+t_{\rm su}$. Hold relatif clock untuk $X$ cukup memenuhi $t_{\rm hold,X}+t_{\rm comb,min}\ge t_{\rm h}$. Ini hanya model jalur dengan asumsi stabilitas masukan lainnya dan batas delay terpercaya.

**Epistemologi.** Nilai delay dan syarat perangkat harus diketahui dari model karakterisasi yang sah untuk kondisi operasi yang dimaksud. Angka latihan bukan spesifikasi produk. Lulus simulasi Boolean tidak membuktikan setup/hold terpenuhi pada silikon.
## Latihan bertahap

1. Apa beda logika kombinatorial dan sekuensial dalam model ideal?
2. Sebut dua solusi Boolean dari inverter silang.
3. Apakah adanya dua solusi Boolean membuktikan stabilitas fisik?
4. Jika model iterasi memiliki $F'(v_*)=0{,}2$, apa akibat gangguan kecil menurut pendekatan linear?
5. Jika $F'(v_*)=1{,}5$, apa akibatnya?
6. Apakah latch aktif pasti menyimpan tanpa suplai daya?
7. Pada SR NOR, apa hasil $S=1,R=0$?
8. Pada SR NOR, apa hasil $S=0,R=1$?
9. Pada SR NOR, apa makna $S=R=0$?
10. Pada SR NOR, mengapa $S=R=1$ tidak valid?
11. Pada SR NAND aktif-rendah, kontrol apa yang berarti simpan?
12. Pada SR NAND aktif-rendah, kontrol apa yang berarti set?
13. Pada SR NAND aktif-rendah, kontrol apa yang terlarang?
14. Untuk D latch, $G=0,Q=1,D=0$. Hitung keadaan berikut ideal.
15. Untuk D latch, $G=1,Q=1,D=0$. Hitung keadaan berikut.
16. Buktikan $S=GD,R=G\neg D$ tidak sama-sama satu pada masukan stabil.
17. Apakah pembuktian soal 16 menghapus semua glitch fisik?
18. Pada latch terbuka, D berubah 0,1,0, tiap nilai stabil cukup lama. Jejak Q?
19. Apa beda latch transparan dengan flip-flop tepi aktif?
20. Jika delay model lenient MUX adalah 2 ns, berapa setup dan hold konservatif yang dijelaskan?
21. Mengapa D latch terbuka dengan $D=\neg Q$ dapat bermasalah?
22. Pada master-slave tepi naik, latch mana terbuka saat clock rendah?
23. Pada tepi naik, apa yang terjadi pada master dan slave?
24. Jika flip-flop tepi naik melihat tepi turun, apakah persamaan update aktif berlaku?
25. DFF ideal mula-mula 0, data pra-tepi 1,0,1. Tulis Q pascatepi.
26. Register 5 bit memiliki berapa konfigurasi maksimum?
27. Register awal 1010, load 0 dan data 1111. Keadaan pascatepi?
28. Register awal 1010, load 1 dan data 1111. Keadaan pascatepi?
29. Apakah simulasi DFF primitif menunjukkan rangkaian analog internal?
30. Apa beda propagation delay maksimum dan contamination delay minimum?
31. Jika delay maksimum sumber 1 ns, logika 4 ns, setup 1 ns, hitung periode minimum ideal.
32. Untuk soal 31, frekuensi maksimum ideal dalam MHz?
33. Jika delay minimum sumber 0,2 ns, logika 0,3 ns dan hold 0,4 ns, apakah lolos?
34. Jika hold pada soal 33 adalah 0,6 ns, berapa defisit?
35. Apakah memperpanjang periode menyelesaikan defisit soal 34 secara langsung?
36. Untuk $\Delta=0{,}2$ ns dan total batas setup 6 ns pada skew nol, hitung batas periode.
37. Pada soal 33, jika $\Delta=0{,}2$ ns, apakah hold lolos?
38. Jika $|\Delta|\le0{,}1$ ns dan batas setup nol-skew 4 ns, berapa periode konservatif?
39. Jika logika sebelum register memiliki delay maksimum 3 ns dan setup 0,4 ns, berapa setup masukan luar?
40. Apa arti lulus tes fungsi Boolean tetapi hold gagal?

## Pembahasan latihan

**1.** Kombinatorial hanya bergantung masukan sekarang; sekuensial juga keadaan tersimpan.

**2.** $(0,1),(1,0)$.

**3.** Tidak, dibutuhkan kestabilan tegangan dan kondisi operasi nyata.

**4.** Gangguan lokal mengecil kira-kira dengan faktor 0,2 setiap iterasi.

**5.** Gangguan kecil dapat membesar dengan faktor sekitar 1,5.

**6.** Tidak. Sel umpan balik aktif umumnya volatil.

**7.** $Q=1,P=0$, set.

**8.** $Q=0,P=1$, reset.

**9.** Simpan keadaan valid sebelumnya.

**10.** Kedua keluaran nol, bukan komplemen; melepas kontrol bersama dapat membuat keadaan akhir tak pasti.

**11.** $\bar S=\bar R=1$.

**12.** $\bar S=0,\bar R=1$.

**13.** Keduanya nol.

**14.** $Q_{\rm next}=1$.

**15.** $Q_{\rm next}=D=0$.

**16.** $S\land R=G\land D\land\neg D=0$.

**17.** Tidak. Jalur berbeda dapat mempunyai delay berbeda.

**18.** Setelah masing-masing delay, 0,1,0.

**19.** Latch mengikuti data selama fase terbuka; flip-flop hanya memperbarui pada tepi aktif menurut kontrak.

**20.** Setup $2(2)=4$ ns, hold 2 ns dalam model khusus tersebut.

**21.** Perubahan keluaran memengaruhi data lagi saat latch masih terbuka; dapat terjadi perubahan berulang.

**22.** Master; slave tertutup.

**23.** Master menutup dan memegang data; slave membuka menerima nilai stabil master.

**24.** Tidak, untuk perangkat tepi naik, tepi turun bukan tepi update yang didefinisikan.

**25.** 1,0,1.

**26.** $2^5=32$.

**27.** 1010.

**28.** 1111.

**29.** Tidak. DFF dianggap kotak primitif diskret.

**30.** Propagation maksimum membatasi kapan nilai baru valid; contamination minimum membatasi kapan nilai lama paling cepat dapat berubah.

**31.** $1+4+1=6$ ns.

**32.** $1/(6\ {\rm ns})\approx166{,}7$ MHz.

**33.** Ya, $0{,}2+0{,}3=0{,}5\ge0{,}4$ ns.

**34.** $0{,}6-0{,}5=0{,}1$ ns.

**35.** Tidak, syarat hold nol-skew tidak mengandung periode.

**36.** $6-0{,}2=5{,}8$ ns.

**37.** Tidak, hold memerlukan $0{,}4+0{,}2=0{,}6$ ns; tersedia 0,5 ns.

**38.** $4+0{,}1=4{,}1$ ns.

**39.** $3{,}4$ ns sebelum tepi.

**40.** Model fungsi benar pada nilai bit ideal, tetapi timing perangkat tidak memenuhi jaminan penangkapan data; validitas fisik belum terbukti.

## Evaluasi mandiri

Empat poin setiap soal, target 32 dari 40.

1. Tunjukkan kedua solusi Boolean inverter silang, lalu jelaskan mengapa solusi belum menentukan kestabilan fisik.
2. Turunkan empat baris SR NOR dari persamaan gerbang dan bahas kontrol terlarang.
3. Turunkan relasi D latch dari MUX, dan jelaskan kapan transparan.
4. Jelaskan mengapa dua latch fase berlawanan mampu merealisasikan update tepi naik dalam model ideal, dan syarat fisik yang belum dibuktikan.
5. Register awal 0101. Jejak input data 0011,1110,1000,0111 dengan load masing-masing 1,0,1,0. Hitung seluruh keadaan setelah tepi.
6. Jalur A–B: $t_{\rm cq,max}=0{,}7$ ns, $t_{\rm comb,max}=2{,}9$ ns, setup 0,4 ns; delay minimum 0,15 ns dan 0,10 ns, hold 0,30 ns. Hitung setup dan hold nol-skew.
7. Jalur lain batas setup 5 ns, delay minimum total 0,5 ns, hold 0,35 ns. Dengan skew positif 0,2 ns, hitung setup dan hold.
8. Tiga jalur memiliki batas setup nol-skew 4, 6, 5 ns. Jika skew tidak diketahui tandanya dan besarnya maksimal 0,2 ns, berapa periode konservatif minimum? Apakah ini otomatis membuktikan hold?
9. Jelaskan perbedaan fungsi sekuensial DFF ideal Nand2Tetris dengan flip-flop fisik.
10. Dari data model sumber maksimum 1 ns, minimum 0,2 ns; logika maksimum 4 ns, minimum 0,1 ns; setup dan hold tujuan 1 ns dan 0,5 ns. Jika menambah delay model 0,3 ns yang menambah minimum dan maksimum persis 0,3 ns, evaluasi perubahan kedua constraint.

## Pembahasan evaluasi

**1.** Substitusikan $A=\neg B$ dan $B=\neg A$. Jika $A=0$, $B=1$; jika $A=1$, $B=0$. Model tidak menyebut tegangan antara nol dan satu, gain, waktu atau noise. Titik setimbang analog tambahan bisa tidak stabil; karena itu persamaan saja tidak membuktikan pemulihan gangguan.

**2.** $S=R=0$: dua pasangan komplemen valid. $S=1,R=0$ memaksa $P=0$ sehingga $Q=1$. $S=0,R=1$ memaksa $Q=0,P=1$. $S=R=1$ memaksa $Q=P=0$; keadaan tidak memenuhi kontrak komplemen. Pelepasan kontrol bersama tidak boleh diasumsikan memilih satu keadaan tertentu.

**3.** MUX memilih $Q$ saat $G=0$ dan $D$ saat $G=1$, memberi $(\neg G\land Q)\lor(G\land D)$. Saat $G=1$, perubahan data yang memenuhi syarat perambatan dapat muncul di Q, sehingga transparan. Saat $G=0$ umpan balik menyimpan dalam model ideal.

**4.** Pada fase rendah master mengikuti data, slave menyimpan. Tepi naik menutup master lalu slave mengikuti data yang sudah dipegang master. Fase tinggi data baru tidak melewati master; tepi turun menutup slave untuk menyimpan lagi. Asumsi harus dibuktikan pada perangkat: overlap fase, hold internal dan delay, kestabilan data serta variasi kondisi operasi.

**5.** Setelah empat tepi: 0011,0011,1000,1000. Load nol mengabaikan data yang diajukan.

**6.** Setup $T\ge0{,}7+2{,}9+0{,}4=4{,}0$ ns. Hold tersedia $0{,}15+0{,}10=0{,}25$ ns, kurang daripada 0,30 ns sebesar 0,05 ns. Tidak ada periode ideal yang mengoreksi hold itu sendiri.

**7.** Setup $T\ge5-0{,}2=4{,}8$ ns. Hold menuntut $0{,}35+0{,}2=0{,}55$ ns tetapi tersedia 0,5 ns. Gagal sebesar 0,05 ns.

**8.** Jalur kritis setup nol-skew 6 ns. Tambah margin 0,2, memberi $T\ge6{,}2$ ns. Hold harus diperiksa terpisah pada delay minimum dan hold tujuan.

**9.** Simulasi diskret menjanjikan relasi $Q_{k+1}=D_k$ per langkah valid tanpa mensimulasikan tegangan. Flip-flop nyata memerlukan setup, hold, clock-to-Q, kondisi suplai dan kemungkinan metastabilitas saat constraint dilanggar. Simulasi fungsi tidak mengukur itu.

**10.** Awalnya setup $1+4+1=6$ ns, hold tersedia $0{,}2+0{,}1=0{,}3$ ns, gagal 0,2 ns. Setelah tambahan delay model, setup 6,3 ns dan hold tersedia 0,6 ns, lebih besar daripada 0,5 ns. Dalam model yang dinyatakan, hold lolos dengan margin 0,1 ns tetapi clock perlu periode lebih panjang. Perangkat nyata harus dievaluasi dengan delay minimum/maksimum yang benar-benar terkarakterisasi.

## Kredit dan batas cakupan sumber

Chris Terman, MIT 6.004 Computation Structures, Spring 2017, [§5.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c5/c5s1/), bagian Digital State, D Latch, D Register, Single-clock Synchronous Discipline dan Worked Example. Noam Nisan dan Shimon Schocken, *The Elements of Computing Systems*, Bab 3 halaman cetak 41–55, khususnya §§3.1–3.2 dan 3.4, [PDF bab resmi](https://www.nand2tetris.org/_files/ugd/44046b_1801b5682e4d4a67bd05e14235665d8b.pdf) melalui [Project 03](https://www.nand2tetris.org/project03).

Derivasi SR NOR/NAND dan contoh skew bertanda merupakan pengayaan konseptual; sumber MIT memakai D latch berbasis MUX dan hanya membahas efek skew secara umum. Tidak ada klaim bahwa naskah ini merupakan desain silikon terverifikasi. Nilai timing hipotetis dan soal disusun orisinal; tidak menyalin soal sumber.
