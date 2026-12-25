# Bab 10.1 B — Penghapusan, reversibilitas dan reliabilitas fisik

Pada bagian sebelumnya kita belajar bahwa dua keadaan masukan bisa digabungkan menjadi satu hasil. Kita juga melihat bahwa entropi keluaran suatu fungsi deterministik tidak lebih besar daripada entropi masukannya dalam model distribusi yang sama.

Sekarang kita akan menghubungkan kehilangan informasi logis dengan pertanyaan fisik: kapan penghapusan informasi berhubungan dengan batas pelepasan kalor, bagaimana prosedur yang reversibel dapat menghindari penghapusan yang tidak perlu, dan bagaimana gangguan memengaruhi keandalan.

## PCO10.04 — Penghapusan logis dan batas energi Landauer

### Penghapusan adalah pemetaan banyak-ke-satu

Pertimbangkan operasi RESET yang menetapkan nilai bit menjadi nol.

```math
R(0)=0,\qquad R(1)=0.
```

Jika hanya melihat hasil, kita tidak dapat mengetahui apakah masukan awalnya 0 atau 1.

Dalam aljabar fungsi, pemetaan ini tidak injektif. Ia tidak mempunyai invers tunggal yang dapat merekonstruksi semua masukan dari keluarannya.

Operasi seperti ini disebut **irreversibel secara logis** pada batas keadaan yang kita analisis.

Istilah reversibel berasal dari Latin *revertere*, kembali. Operasi reversibel memungkinkan keadaan sebelumnya ditentukan dari keadaan sesudahnya, dengan memperhatikan seluruh variabel yang relevan.

Sebaliknya operasi negasi memenuhi:

```math
N(0)=1,\qquad N(1)=0.
```

Menerapkan N dua kali mengembalikan bit semula. Operasi itu reversibel pada model dua keadaan.

### Perbatasan sistem penting

Misalkan kita tidak hanya melihat bit keluaran, tetapi juga catatan tambahan.

Alih-alih mengerjakan RESET langsung, kita menyimpan nilai lama x pada lokasi catatan yang awalnya kosong.

Secara model keadaan, keluaran dapat berbentuk:

```math
(x,0)\longmapsto(0,x).
```

Kedua masukan sah yang mungkin menghasilkan keadaan akhir berbeda, yaitu $(0,0)$ dan $(0,1)$.

Oleh sebab itu, operasi pada pasangan tidak harus membuang nilai x, meskipun lokasi pertama direset.

Pemetaan tersebut dapat diperluas sebagai SWAP yang reversibel pada seluruh pasangan bit.

Kita tidak boleh menyamakan kehilangan informasi dalam satu bagian penyimpan dengan kehilangan informasi dalam sistem keseluruhan.

### Entropi sebelum dan sesudah reset

Jika bit awal X adil:

```math
P(X=0)=P(X=1)=\frac12,
```

maka entropi Shannon awal adalah satu bit.

Jika Y=R(X) selalu nol, entropinya nol.

```math
H(X)=1,\qquad H(Y)=0.
```

Dalam model keadaan logis, satu bit ketidakpastian hilang.

Tetapi jika X pada awalnya pasti nol, maka $H(X)=0$ dan $H(Y)=0$. Reset kali ini tidak mengurangi entropi logis distribusi itu.

Jadi kita tidak boleh menghitung banyaknya bit yang secara fisik dibawa sebuah lokasi penyimpan lalu selalu menyatakannya sebagai entropi yang dihapus.

### Hubungan entropi fisik dengan bit

Pada model termodinamika statistik sederhana, jika W keadaan mikroskopik memiliki peluang sama, entropi Boltzmann ditulis:

```math
S=k_{\rm B}\ln W,
```

dengan konstanta Boltzmann:

```math
k_{\rm B}=1.380649\times10^{-23}\ {\rm J/K}.
```

Huruf J berarti joule, satuan energi. K berarti kelvin, satuan temperatur absolut. Maka satuan k_B adalah joule per kelvin.

Pertimbangkan model memori ideal dengan dua keadaan logis, masing-masing didukung oleh jumlah keadaan mikro yang sama besar.

Anggap mula-mula kedua keadaan logis sama mungkin. Ketika memori direset ke satu keadaan logis tertentu, jumlah kelas logis yang mungkin berkurang dari dua menjadi satu.

Jika kondisi internal lain dipertahankan sesuai model, perubahan kontribusi entropi logis dalam satuan termodinamika adalah:

```math
\Delta S_{\rm memori}=-k_{\rm B}\ln2.
```

Ini adalah kasus ideal yang dipakai untuk menjelaskan batas Landauer: reset satu bit adil pada memori simetris.

Istilah entropi Shannon dan entropi termodinamika saling terkait dalam model ini melalui konversi satuan dan asumsi fisik. Tetapi keduanya bukan sekadar nama berbeda yang boleh selalu dipertukarkan.

### Batas Landauer

Rolf Landauer pada 1961 menghubungkan penghapusan informasi logis dengan pertimbangan entropi fisik. Salah satu konsekuensi yang terkenal ialah batas kalor minimum untuk reset bit adil.

Tetapkan asumsi:

1. Dua keadaan awal logis memiliki distribusi adil dan struktur memori simetris dalam model.
2. Reset harus berakhir pada satu keadaan standar.
3. Memori berinteraksi dengan lingkungan termal bertemperatur absolut T.
4. Protokol dan bagian lingkungan yang relevan diperhitungkan dalam neraca keseluruhan.

Hukum kedua termodinamika mensyaratkan entropi total tidak berkurang.

```math
\Delta S_{\rm total}
=\Delta S_{\rm memori}+\Delta S_{\rm lingkungan}\ge0.
```

Jika lingkungan panas ideal pada temperatur tetap T menerima kalor Q, perubahan entropinya adalah $Q/T$ dalam model reservoir besar.

Maka:

```math
-k_{\rm B}\ln 2+\frac{Q}{T}\ge0.
```

Karena T positif:

```math
Q\ge k_{\rm B}T\ln2.
```

Ini merupakan batas bagi model proses reset yang disebutkan. Kita tidak menyatakan bahwa semua operasi gerbang logis mengonsumsi tepat jumlah tersebut.

### Contoh perhitungan

Untuk $T=300$ K:

```math
Q_{\min}
=(1.380649\times10^{-23})(300)\ln2.
```

Nilainya sekitar:

```math
Q_{\min}\approx2.87\times10^{-21}\ {\rm J}.
```

Jika secara ideal satu juta bit adil yang independen dihapus pada kondisi sama, tanpa memanfaatkan korelasi tambahan:

```math
Q_{\min,\rm total}
=10^6\cdot2.87\times10^{-21}
\approx2.87\times10^{-15}\ {\rm J}.
```

Batas ini amat kecil dibanding banyak konsumsi energi perangkat praktis.

Tetapi ukuran kecil bukan alasan mengabaikan syarat teorema. Banyak proses nyata mempunyai tambahan disipasi, hambatan, gangguan, atau keterbatasan waktu. Energi aktual tidak dapat dihitung dari jumlah operasi logis saja.

### Jika bit tidak adil

Dalam model memori simetris, kontribusi entropi logis distribusi umum sebanding dengan entropi biner:

```math
S_{\rm logis}=k_{\rm B}\ln 2\,h_2(p).
```

Jika distribusi awal diketahui dan protokol ideal memanfaatkannya tanpa mengabaikan biaya informasi lain, pengurangan entropi ketika reset dapat lebih kecil daripada kasus satu bit adil.

Contohnya p=0 atau p=1 memberi entropi logis nol.

Namun dari fakta ini kita tidak memperoleh izin menyatakan sembarang protokol reset tidak menghasilkan kalor. Proses yang dirancang untuk masukan sudah diketahui berbeda dari proses yang harus menampung masukan tak diketahui.

Landauer pada bagian entropi dalam makalah aslinya menekankan pentingnya distribusi awal serta prosedur penyetelan yang dipilih.

### Side information dan penghitungan lengkap

Istilah *side information* berarti informasi tambahan yang tersedia tentang keadaan yang sedang diproses.

Jika X adalah bit adil dan rekaman Z menyimpan salinan X, kita mempunyai:

```math
H(X\mid Z)=0.
```

Secara logis, nilai lama dapat diketahui dari rekaman lain. Pengembalian salah satu lokasi ke nol dapat dilakukan dengan operasi pasangan reversibel dalam contoh tertentu.

Akan tetapi, informasi yang tersisa dalam Z tidak hilang begitu saja. Jika kita ingin menghapus seluruh catatan itu tanpa mempertahankan informasi lain, neraca berubah.

Jadi selalu tentukan sistem mana yang dihitung sebagai bagian operasi, informasi mana yang dipertahankan, dan keadaan apa yang akhirnya dihapus.

## PCO10.05 — Reversibilitas, informasi tambahan dan uncomputation

### Reversibel bukan berarti hasilnya selalu sama

Kita kembali ke fungsi negasi:

```math
x\longmapsto\neg x.
```

Keadaan berubah. Tetapi ia dapat dikembalikan secara pasti.

Negasi adalah involusi, yakni transformasi yang jika diterapkan dua kali menghasilkan keadaan semula.

```math
N(N(x))=x.
```

SWAP juga merupakan involusi:

```math
(a,b)\longmapsto(b,a).
```

Pemetaan reversibel pada himpunan keadaan berhingga merupakan permutasi jika domain dan kodomain adalah himpunan keadaan yang sama dan transformasi didefinisikan di semua keadaan.

Permutasi adalah penyusunan ulang anggota tanpa penghilangan atau penggandaan anggota.

### Membuat hasil AND tanpa menghapus masukan

Fungsi AND sendiri tidak injektif.

```math
0\land0=0,\quad
0\land1=0,\quad
1\land0=0.
```

Tiga pasangan menghasilkan 0.

Tetapi kita dapat menambah satu bit target c dan mempertahankan kedua masukan.

Definisikan:

```math
T(a,b,c)=(a,b,c\oplus(a\land b)).
```

Jika c awalnya nol, hasil target adalah $a\land b$.

Untuk c=1, hasilnya negasi AND. Keduanya dapat dibalik dengan transformasi yang sama.

```math
\begin{aligned}
c''&=(c\oplus ab)\oplus ab\\
&=c.
\end{aligned}
```

Karena a dan b tidak berubah, $T^2$ adalah identitas.

Landauer pada 1961 membahas transformasi reversibel tiga bit yang memiliki pola ini. Operasi tersebut sering disebut gerbang Toffoli dalam terminologi komputasi reversibel yang berkembang kemudian.

Kita tidak membangun perangkat fisik untuk melakukan gerbang ini. Kita hanya membuktikan reversibilitas fungsi abstraknya.

### Ancilla dan hasil sementara

Ancilla berasal dari Latin *ancilla*, pembantu perempuan. Dalam komputasi reversibel, istilah ini biasa dipakai untuk lokasi penyimpanan tambahan yang membantu suatu perhitungan.

Sebuah komputasi dapat memakai lokasi tambahan untuk menyimpan hasil antara yang diperlukan untuk membalik proses.

Misalnya kita ingin menghitung:

```math
f(a,b,c)=(a\land b)\oplus c.
```

Sediakan dua bit tambahan t dan r, keduanya bermula dari nol.

Langkah pertama: hitung hasil sementara t.

```math
t\leftarrow t\oplus(a\land b).
```

Langkah kedua: isi r dengan menyalin hasil yang diinginkan secara reversibel.

```math
r\leftarrow r\oplus t\oplus c.
```

Langkah ketiga: hilangkan hasil sementara dengan menerapkan lagi operasi pertama.

```math
t\leftarrow t\oplus(a\land b).
```

Karena t awalnya nol, setelah ketiga langkah hasilnya:

```math
(a,b,c,0,0)\longmapsto(a,b,c,0,f(a,b,c)).
```

Perhatikan bahwa a, b, dan c tidak dihapus. Nilai t kembali nol melalui transformasi reversibel. Hasil disimpan pada r.

### Contoh langkah demi langkah

Pilih $(a,b,c)=(1,1,0)$.

```math
(1,1,0,0,0)\to(1,1,0,1,0).
```

Salin hasil:

```math
(1,1,0,1,0)\to(1,1,0,1,1).
```

Balik komputasi t:

```math
(1,1,0,1,1)\to(1,1,0,0,1).
```

Hasil akhir r=1, sesuai $1\land1$ yang di-XOR dengan 0.

Nilai t kembali ke keadaan awal tanpa membuang r.

### Uncomputation

Istilah *uncomputation* memakai awalan *un-* untuk membalik atau membatalkan proses komputasi yang sudah dilakukan.

Bennett pada 1973 menunjukkan teknik komputasi reversibel dengan tahap menghitung sambil menyimpan sejarah yang diperlukan, menyalin hasil, kemudian membalik proses perhitungan awal.

Ini cara menghilangkan data antara melalui operasi kebalikan, bukan sekadar menghapusnya.

Dalam bentuk abstrak, anggap $U$ merupakan transformasi reversibel yang menghitung fungsi dan data antara:

```math
U(x,0)=(x,g(x)).
```

Tambahkan lokasi hasil r yang semula nol. Gunakan operasi penyalinan yang reversibel, misalnya XOR untuk bit, sehingga r menjadi hasil yang ditentukan dari $g(x)$.

Lalu jalankan invers $U^{-1}$ pada lokasi-lokasi komputasi awal tanpa menyentuh r.

Hasilnya memuat x yang dipertahankan, hasil akhir r, dan penyimpanan tambahan yang telah dikembalikan ke keadaan awal.

Ini menunjukkan bahwa tidak semua data antara harus dibuang secara logis.

### Mengapa menyalin ke lokasi kosong penting?

Operasi yang mengganti target y menjadi x, tanpa menyimpan y, tidak injektif pada seluruh pasangan $(x,y)$.

Untuk x=1, baik $(1,0)$ maupun $(1,1)$ dapat menjadi $(1,1)$.

Namun operasi XOR target:

```math
(x,y)\longmapsto(x,y\oplus x)
```

adalah reversibel.

Jika y awalnya nol, hasilnya $(x,x)$, sehingga merupakan penyalinan bit untuk keadaan awal yang ditentukan.

Jika y bukan nol, hasilnya belum tentu sama dengan x. Oleh karena itu syarat ancilla semula nol penting dalam penggunaan operasi ini sebagai penyalinan.

### Batas hasil Bennett

Bennett memberikan konstruksi tiga pita mesin Turing yang meniru komputasi deterministik tertentu dan mempertahankan input serta hasil setelah membalik sejarah komputasi.

Jika prosedur awal menghalt, mekanisme reversibel dapat menyelesaikan urutan tiga tahapnya dengan syarat pemformatan yang dijelaskan sumber.

Jika prosedur semula tidak berhenti, konstruksi itu tidak tiba pada tahap penyalinan hasil akhir yang memerlukan berhentinya komputasi.

Konstruksi dapat menggunakan ruang tambahan dan operasi ekstra. Tidak ada satu faktor pengali waktu universal bagi semua realisasi fisik.

Bennett membahas perbandingan biaya dalam model simulasi; itu tidak boleh langsung diterjemahkan menjadi konsumsi energi atau durasi suatu perangkat nyata.

### Logis reversibel dan termodinamika reversibel

Keduanya perlu dibedakan.

Reversibilitas logis berarti pemetaan keadaan mempunyai invers pada domain yang dimaksud.

Reversibilitas termodinamika memerlukan proses fisik ideal yang tidak menghasilkan entropi total bersih dalam batas serta kondisi yang ditentukan.

Suatu operasi dapat reversibel secara logis tetapi tetap membuang energi melalui gesekan, arus bocor, disipasi atau perubahan terlalu cepat.

Oleh karena itu, bukti bahwa sebuah gerbang merupakan permutasi tidak membuktikan bahwa gerbang fisik yang merealisasikannya memakai energi nol.

Batas Landauer bukan alasan untuk menyamakan biaya logis minimal dengan seluruh biaya komputer nyata.

## PCO10.06 — Galat fisik, pemulihan dan pertukaran waktu–energi

### Dua wilayah stabil dan gangguan

Dalam model Landauer, satu bit dapat direpresentasikan melalui dua keadaan stabil yang terpisah oleh hambatan energi.

Bayangkan dua lembah potensial. Sebuah partikel yang berada di lembah kiri mewakili 0; lembah kanan mewakili 1.

Kedalaman lembah serta penghalang membantu mempertahankan keadaan. Tetapi kondisi termal dapat mengganggu keadaan tersebut.

Model ini memberi intuisi mengapa penyimpanan bit mempunyai persyaratan fisik. Kita tidak memerlukan rancangan perangkat aktual untuk memahami hubungan model logis dengan stabilitas.

### Kesalahan perubahan dan kesalahan penyimpanan

Landauer, pada bagian 5–6, membahas waktu perubahan, relaksasi dan gangguan termal dalam model tertentu.

Istilah relaksasi adalah proses menuju keadaan stabil melalui dinamika fisik.

Pertimbangkan model peluruhan peluang belum selesai beralih:

```math
p_{\rm belum}(t)=e^{-t/\tau}.
```

Parameter $\tau>0$ adalah konstanta waktu relaksasi dalam model.

Pada $t=\tau$:

```math
p_{\rm belum}=e^{-1}\approx0.368.
```

Pada $t=5\tau$:

```math
p_{\rm belum}=e^{-5}\approx0.00674.
```

Dalam model itu, memberikan waktu lebih lama menurunkan peluang peralihan belum selesai.

Tetapi menunggu juga dapat membuka peluang kesalahan penyimpanan. Jadi tidak tepat menganggap bahwa waktu operasi yang lebih lama selalu memberi hasil fisik lebih baik pada semua perangkat.

### Hitung waktu menurut batas model

Jika kita menghendaki model peralihan memberi $p_{\rm belum}(t)\le\delta$ dengan $0<\delta<1$, kita dapat menyelesaikan:

```math
e^{-t/\tau}\le\delta.
```

Ambil logaritma natural:

```math
-\frac{t}{\tau}\le\ln\delta.
```

Kalikan dengan $-\tau$, sehingga arah pertidaksamaan berbalik:

```math
t\ge-\tau\ln\delta=\tau\ln\frac1\delta.
```

Jika $\delta=0.01$, maka $t\ge \tau\ln100\approx4.605\tau$.

Persamaan ini berlaku pada model eksponensial yang telah dinyatakan. Ia tidak menjadi rumus penjadwalan semua mekanisme elektronik.

### Model retensi dan batas gabungan

Misalkan pada model lain peluang memori mengalami setidaknya satu peristiwa kehilangan dalam durasi t adalah:

```math
p_{\rm hilang}(t)=1-e^{-t/T_r}.
```

Parameter $T_r$ memberikan skala waktu retensi dalam model.

Untuk waktu jauh lebih kecil daripada $T_r$, pendekatan pertama:

```math
p_{\rm hilang}(t)\approx\frac{t}{T_r}.
```

Kita dapat menjumlahkan batas peluang dua kejadian kegagalan melalui pertidaksamaan gabungan:

```math
P(A\cup B)\le P(A)+P(B).
```

Di sini A adalah peralihan belum selesai, dan B adalah kejadian kehilangan data.

Pertidaksamaan ini tidak mengandaikan A dan B independen.

Contoh: jika $P(A)\le0.002$ dan $P(B)\le0.001$, maka peluang sedikitnya satu kejadian paling besar 0.003.

Ini batas terhadap kejadian yang didefinisikan. Ia belum tentu sama dengan peluang kesalahan hasil akhir jika suatu mekanisme pemulihan dapat mengoreksi kegagalan tersebut.

### Waktu, energi, dan retensi bukan satu ukuran

Model fisik Landauer menunjukkan bagaimana perubahan energi pada dua keadaan stabil dapat memengaruhi laju peralihan dan peluang kesalahan termal.

Batas kalor Landauer bagi reset logis bukan satu-satunya batas desain. Mekanisme aktual perlu beroperasi dalam waktu yang diperlukan, mempertahankan keadaan selama dibutuhkan, dan menyediakan peluang kesalahan yang sesuai.

Sebuah proses yang terlalu lambat mungkin tidak memenuhi kebutuhan tugas. Sebuah perubahan terlalu cepat mungkin gagal mencapai keadaan yang diinginkan.

Namun kalimat "lebih cepat selalu lebih boros" atau "lebih lambat selalu lebih aman" terlalu umum. Hubungan sebenarnya bergantung pada model mekanisme dan asumsi operasi.

### Reliabilitas suatu rangkaian

Anggap perangkat harus melewati n tahap, masing-masing mempunyai peluang kegagalan p. Kita ingin menghitung peluang semua tahap berfungsi tanpa kegagalan dalam model independen.

```math
P(\text{semua tahap tanpa kegagalan})=(1-p)^n.
```

Peluang terjadi setidaknya satu kegagalan adalah:

```math
1-(1-p)^n.
```

Misalnya, untuk $p=0.01,n=4$:

```math
1-(0.99)^4\approx0.039404.
```

Namun kejadian "setidaknya satu tahap gagal" tidak selalu membuat hasil akhir salah.

Kesalahan tahap mungkin tidak berpengaruh pada hasil tertentu, atau dapat dibetulkan di tahap sesudahnya.

Jika tugas kita menilai hasil akhir, kita harus menguji dampak kegagalan pada spesifikasi hasil, bukan hanya menghitung jumlah komponen yang pernah gagal.

### Pemulihan dan status

Pemulihan adalah proses yang membawa sistem kembali ke keadaan yang sesuai setelah gangguan tertentu terdeteksi.

Misalkan sistem menyimpan keadaan data dan salinan yang dibuat ketika data benar.

Jika data utama rusak sementara salinan tetap benar, mekanisme dapat menggunakan salinan untuk memulihkan keadaan. Namun harus ada dasar untuk menentukan salinan masih benar, dan bagaimana kesalahan bersama dicegah atau ditangani.

Redundansi dapat memperbaiki keandalan, seperti pemilih mayoritas pada bagian sebelumnya.

Biayanya bisa berupa tambahan penyimpanan, waktu, proses pembanding, atau energi. Tanpa model gangguan yang sesuai, penambahan salinan tidak otomatis menjamin reliabilitas lebih tinggi.

### Batas optimasi

Dalam penilaian mekanisme, tetapkan terlebih dahulu hasil yang diinginkan dan kondisi operasi.

Selanjutnya bedakan ukuran:

- ketepatan fungsi logis;
- peluang galat atau kegagalan fisik;
- waktu pemrosesan;
- biaya energi dan sumber daya;
- kemampuan mendeteksi dan memulihkan kondisi yang salah.

Kita akhirnya kembali pada prinsip yang dipelajari dalam teori mekanisme: satu angka yang bagus tidak membuktikan seluruh sifat perangkat.

Batas Landauer membatasi proses tertentu dalam model termodinamika ideal. Model eksponensial membantu membahas waktu relaksasi atau retensi. Rumus peluang membantu menganalisis redundansi dengan asumsi yang ditentukan.

Ketiganya menjawab pertanyaan berbeda. Kita tidak boleh mempertukarkan maknanya.

## Latihan bertahap

### A. Reset dan termodinamika

1. Tuliskan keluaran RESET pada dua masukan 0 dan 1.
2. Apakah RESET injektif pada himpunan dua bit?
3. Apakah NOT memiliki invers?
4. Jika X adil dan Y=RESET(X), hitung $H(X)$ dan $H(Y)$.
5. Jika X pasti nol, hitung perubahan entropi logis ketika direset.
6. Apa perbedaan satu lokasi bit dan entropi distribusi lokasi tersebut?
7. Jika bit adil direset dalam model memori simetris, tuliskan perubahan kontribusi entropi logis fisik.
8. Tuliskan satuan konstanta Boltzmann.
9. Tuliskan batas Landauer dengan temperatur absolut T untuk reset bit adil simetris.
10. Jika temperatur menjadi dua kali lipat, bagaimana batas dalam model tersebut berubah?
11. Hitung pendekatan batas Landauer pada temperatur 600 K.
12. Pada temperatur 300 K, hitung batas total untuk 1000 bit adil independen.
13. Apakah batas Landauer menyatakan setiap gerbang logis membutuhkan kalor tertentu yang sama?
14. Jika Y menyimpan salinan sempurna dari bit X yang adil, hitung $H(X\mid Y)$.
15. Mengapa mempertahankan salinan berbeda dengan menghapus semua informasi?
16. Apa yang harus diperiksa sebelum menghubungkan entropi Shannon dengan entropi termodinamika?

### B. Reversibilitas

17. Sebutkan definisi permutasi pada himpunan keadaan berhingga.
18. Buktikan NOT diterapkan dua kali memberi bit semula.
19. Terapkan SWAP pada pasangan $(1,0)$.
20. Terapkan SWAP sekali lagi pada hasil soal 19.
21. Beri dua masukan berbeda dengan AND sama-sama menghasilkan 0.
22. Untuk $T(a,b,c)=(a,b,c\oplus ab)$, hitung $T(1,1,0)$.
23. Hitung $T(1,1,1)$.
24. Hitung $T(0,1,1)$.
25. Buktikan bahwa target c kembali ke nilai awal jika T diterapkan dua kali.
26. Definisikan ancilla dalam konteks komputasi reversibel.
27. Untuk $f(a,b,c)=ab\oplus c$, hitung $f(0,1,1)$.
28. Jalankan tiga langkah ancilla t,r semula 0 seperti dalam bab, dengan $(a,b,c)=(0,1,1)$.
29. Jalankan tiga langkah yang sama untuk $(a,b,c)=(1,1,1)$.
30. Apa perbedaan penghapusan hasil sementara dan uncomputation?
31. Jika lokasi target y awalnya 1 dan x=1, berapa hasil $y\oplus x$?
32. Mengapa operasi XOR penyalinan memerlukan target awal nol agar target benar-benar berisi salinan x?
33. Sebutkan tiga tahap utama teknik Bennett.
34. Apakah komputasi reversibel menjamin proses fisik tidak menghasilkan entropi?

### C. Waktu dan peluang galat

35. Untuk $p_{\rm belum}=e^{-t/\tau}$, hitung nilai ketika t=0.
36. Hitung nilai ketika $t=2\tau$.
37. Berapa batas waktu dalam satuan $\tau$ agar $p_{\rm belum}\le0.1$?
38. Berapa batas waktu agar $p_{\rm belum}\le0.001$?
39. Dalam model retensi $p_{\rm hilang}(t)=1-e^{-t/T_r}$, hitung peluang ketika $t=T_r$.
40. Untuk $t/T_r=0.001$, beri pendekatan orde pertama peluang kehilangan.
41. Jika $P(A)\le0.04$ dan $P(B)\le0.02$, berapa batas peluang sedikitnya satu kejadian?
42. Apakah pertidaksamaan gabungan dalam soal 41 membutuhkan independensi?
43. Untuk empat tahap independen, masing-masing peluang gagal 0.01, hitung peluang tanpa kegagalan.
44. Hitung peluang setidaknya satu kegagalan dari soal 43.
45. Untuk dua tahap independen masing-masing peluang gagal 0.1, berapa peluang sedikitnya satu kegagalan?
46. Jika dua kegagalan selalu terjadi bersama dengan peluang 0.1, apakah jawaban soal 45 tetap berlaku?
47. Mengapa peluang sedikitnya satu tahap gagal tidak selalu sama dengan peluang hasil akhir salah?
48. Apakah menunggu lebih lama selalu menurunkan seluruh jenis risiko?
49. Berikan satu contoh redundansi yang berisiko gagal akibat gangguan bersama.
50. Sebutkan lima ukuran atau kriteria yang harus dipisahkan ketika menilai suatu mekanisme.

## Pembahasan latihan

1. $R(0)=R(1)=0$.
2. Tidak, dua masukan berbeda memiliki keluaran sama.
3. Ya, NOT adalah invers bagi dirinya sendiri.
4. 1 bit dan 0 bit.
5. 0; distribusi awal maupun akhir mempunyai satu pilihan pasti.
6. Lokasi bit mempunyai dua kemungkinan keadaan dalam model; entropi distribusi bergantung pada peluang aktual keadaan yang digunakan.
7. $\Delta S_{\rm memori}=-k_{\rm B}\ln2$.
8. Joule per kelvin.
9. $Q\ge k_{\rm B}T\ln2$ dengan asumsi model yang dinyatakan.
10. Menjadi dua kali lipat karena ketergantungan linear pada temperatur.
11. Sekitar $5.74\times10^{-21}$ J.
12. $1000\cdot2.87\times10^{-21}\approx2.87\times10^{-18}$ J dengan asumsi yang diberikan.
13. Tidak. Batas berlaku pada proses reset atau penghapusan informasi dengan asumsi fisik tertentu, bukan setiap operasi secara universal.
14. 0 bit.
15. Salinan masih menyimpan informasi awal dan dapat dipakai untuk rekonstruksi. Penghapusan seluruh catatan merupakan operasi tambahan dengan neraca yang berbeda.
16. Distribusi keadaan, kesetaraan keadaan fisik yang diasumsikan, temperatur, kondisi reservoir, protokol reset dan informasi tambahan yang dipertahankan harus dinyatakan.
17. Pemetaan bijektif dari himpunan berhingga kepada dirinya sendiri.
18. $N(N(0))=N(1)=0$ dan $N(N(1))=N(0)=1$.
19. $(0,1)$.
20. $(1,0)$.
21. $(0,0)$ dan $(0,1)$.
22. $(1,1,1)$.
23. $(1,1,0)$.
24. $(0,1,1)$.
25. Target menjadi $(c\oplus ab)\oplus ab=c$, dan a,b dipertahankan.
26. Penyimpan tambahan yang membantu proses komputasi dan dapat digunakan sebagai target, hasil sementara atau sejarah.
27. $0\oplus1=1$.
28. t mula-mula 0 dan tetap 0 karena ab=0; r berubah menjadi 1; langkah pembalikan t tetap 0. Hasil $(0,1,1,0,1)$.
29. t menjadi 1; r menerima $1\oplus1=0$; t kembali 0. Hasil $(1,1,1,0,0)$.
30. Penghapusan menggabungkan keadaan tanpa menyimpan pembedaan yang diperlukan, sedangkan uncomputation menjalankan invers proses dengan informasi yang memungkinkan rekonstruksi.
31. 0.
32. Karena hasil XOR adalah y lama XOR x; jika y lama tidak nol, hasilnya tidak selalu sama dengan x.
33. Hitung sambil menyimpan informasi sejarah, salin hasil ke penyimpan terpisah, kemudian balik proses awal agar data tambahan kembali kosong.
34. Tidak. Reversibilitas logis menjelaskan pemetaan; proses fisik dapat tetap mengalami disipasi.
35. 1.
36. $e^{-2}\approx0.13534$.
37. $t\ge\tau\ln10\approx2.303\tau$.
38. $t\ge\tau\ln1000\approx6.908\tau$.
39. $1-e^{-1}\approx0.63212$.
40. Sekitar 0.001.
41. $0.04+0.02=0.06$.
42. Tidak.
43. $0.99^4=0.96059601$.
44. $1-0.96059601=0.03940399$.
45. $1-(0.9)^2=0.19$.
46. Tidak. Peluang setidaknya satu kegagalan adalah 0.1 karena kedua kegagalan selalu terjadi bersamaan.
47. Kesalahan tahap dapat dikoreksi atau kebetulan tidak memengaruhi hasil akhir.
48. Tidak. Menunggu dapat mengurangi kemungkinan peralihan belum selesai, tetapi meningkatkan waktu yang tersedia bagi gangguan penyimpanan.
49. Dua salinan informasi menerima satu gangguan yang sama sehingga keduanya rusak. Adanya dua salinan tidak menyediakan informasi benar untuk pemulihan dalam kasus itu.
50. Ketepatan logis, peluang galat, waktu, energi dan sumber daya, serta kemampuan deteksi dan pemulihan.

## Evaluasi mandiri

Nilai setiap soal 4 poin apabila kondisi, perhitungan dan alasan lengkap. Target 32 dari 40.

1. Buktikan RESET pada satu bit tidak mempunyai invers tunggal. Jelaskan bagaimana menambah lokasi penyimpan yang semula nol dapat mengembalikan lokasi pertama ke nol tanpa kehilangan bit dari sistem keseluruhan.
2. Untuk reset bit adil dalam model memori simetris dan reservoir ideal temperatur T, turunkan $Q\ge k_{\rm B}T\ln2$ memakai hukum kedua termodinamika.
3. Hitung batas kalor pada temperatur 400 K untuk satu bit adil simetris. Berapa batas ideal untuk dua juta bit adil independen pada temperatur tersebut? Apakah angka itu pasti sama dengan energi perangkat secara keseluruhan?
4. Misalkan X pasti 1 ketika suatu eksperimen dimulai. Hitung H(X), dan jelaskan mengapa pengurangan entropi logis reset X tidak harus satu bit. Sebutkan alasan proses fisik masih bisa memerlukan energi tambahan.
5. Buktikan $T(a,b,c)=(a,b,c\oplus(a\land b))$ adalah reversibel pada semua delapan kombinasi tiga bit.
6. Buat langkah komputasi reversibel untuk menghasilkan $a\land b$ pada target keluaran r, memakai ancilla t yang dikembalikan nol. Jalankan untuk a=1,b=1.
7. Mengapa penyalinan ke target kosong dengan XOR dan pembalikan sejarah menurut teknik Bennett tidak otomatis membuktikan proses fisik tanpa disipasi? Jelaskan pula apa yang terjadi jika komputasi awal tidak berhenti.
8. Pada model $p_{\rm belum}=e^{-t/\tau}$, tentukan batas t untuk peluang belum selesai tidak lebih dari $0.005$. Jika $\tau=2$ satuan waktu, hitung batas numeriknya.
9. Tiga tahap masing-masing mengalami peluang gagal independen sebesar 0.02. Hitung peluang tanpa kegagalan dan peluang setidaknya satu gagal. Mengapa hasil kedua belum membuktikan peluang miskomputasi akhir?
10. Suatu strategi pemulihan menggandakan penyimpanan dan membandingkan kedua salinan. Jelaskan mengapa model gangguan bersama, reliabilitas bagian pembanding, penggunaan waktu, serta energi perlu dianalisis sebelum menyatakan perangkat lebih andal. Kaitkan dengan perbedaan batas Landauer dan biaya aktual.

## Pembahasan evaluasi

**1.** RESET memetakan 0 dan 1 menjadi 0. Karena dua masukan berbeda mempunyai hasil sama, tidak ada fungsi invers tunggal yang merekonstruksi keduanya hanya dari hasil 0. Tambahkan lokasi awal nol dan pakai SWAP.

```math
(x,0)\longmapsto(0,x).
```

Informasi x tetap tersimpan pada lokasi kedua; keseluruhan pasangan dapat dikembalikan melalui SWAP lagi.

**2.** Dalam model yang disebutkan, perubahan kontribusi entropi memori ialah $-k_{\rm B}\ln2$. Reservoir menerima kalor Q pada temperatur T, sehingga $\Delta S_{\rm reservoir}=Q/T$.

```math
\Delta S_{\rm total}
=-k_{\rm B}\ln2+\frac QT\ge0.
```

Karena T positif:

```math
Q\ge k_{\rm B}T\ln2.
```

Kesimpulan bergantung pada neraca memori dan reservoir yang ditentukan. Ini bukan biaya tetap semua operasi logis.

**3.** Perhitungannya:

```math
Q_{\min}=(1.380649\times10^{-23})(400)\ln2
\approx3.83\times10^{-21}\ {\rm J}.
```

Untuk dua juta bit adil independen:

```math
2\times10^6Q_{\min}\approx7.66\times10^{-15}\ {\rm J}.
```

Angka tersebut adalah batas untuk proses reset ideal yang disebutkan, bukan prediksi energi keseluruhan perangkat.

**4.** Karena X pasti 1, $H(X)=-1\log_2 1=0$. Sesudah reset X pasti 0, entropinya juga nol. Jadi penurunan entropi logis pada model distribusi ini nol. Proses fisik tetap dapat menghabiskan energi untuk mengubah keadaan, mengatasi gangguan, mengendalikan waktu atau mengoperasikan bagian tambahan.

**5.** Setelah T sekali, a,b tetap dan target menjadi $c'=c\oplus ab$. Terapkan T lagi.

```math
c''=c'\oplus ab=(c\oplus ab)\oplus ab=c.
```

Maka $T(T(a,b,c))=(a,b,c)$ untuk setiap kombinasi. T merupakan invers dirinya sendiri, sehingga reversibel pada seluruh himpunan delapan keadaan.

**6.** Definisikan t,r awal nol. Hitung t melalui XOR dengan ab. Salin t ke r melalui XOR target. Lalu gunakan XOR dengan ab lagi untuk membalik t.

```math
\begin{aligned}
(1,1,0,0)&\to(1,1,1,0)\\
&\to(1,1,1,1)\\
&\to(1,1,0,1).
\end{aligned}
```

Urutan komponen adalah $(a,b,t,r)$. Hasil r=1; t kembali ke nilai awal 0; input dipertahankan.

**7.** Reversibilitas logis membuktikan bahwa invers keadaan tersedia. Perangkat fisik masih dapat mengeluarkan kalor karena disipasi atau operasi berhingga. Teknik Bennett memerlukan komputasi awal selesai sebelum menyalin hasil akhir dan membalik sejarah. Jika prosedur semula tidak berhenti, tahap penyalinan hasil akhir tersebut tidak tercapai dalam konstruksi yang dimaksud.

**8.** Turunkan batas:

```math
e^{-t/\tau}\le0.005
\quad\Longrightarrow\quad
t\ge\tau\ln200.
```

Karena $\ln200\approx5.29832$, untuk $\tau=2$:

```math
t\ge10.59664.
```

Syarat ini berlaku dalam model peluang eksponensial yang diberikan.

**9.** Dengan asumsi independen:

```math
P(\text{tanpa kegagalan})=(0.98)^3=0.941192,
```

sehingga:

```math
P(\text{ada kegagalan})=1-0.941192=0.058808.
```

Angka kedua merupakan peluang mengalami sedikitnya satu kegagalan tahap, bukan langsung peluang hasil akhir salah. Pemulihan, masking atau ketergantungan hasil pada tahap tersebut perlu diperiksa.

**10.** Jika gangguan yang sama merusak kedua salinan, pembanding mungkin melihat nilai sama yang sama-sama salah. Jika pembanding sendiri gagal, ia dapat memilih atau melaporkan keadaan yang salah. Dua salinan juga membutuhkan sumber daya tambahan, dan perbandingan serta pemulihan memerlukan waktu. Batas Landauer hanya membahas penghapusan informasi pada protokol yang tepat, bukan seluruh biaya fisik sistem redundansi. Reliability sistem harus dinilai dengan model kegagalan, fungsi, dan biaya yang sesuai.

## Rujukan dan batas cakupan

- K10 Rolf Landauer, *Irreversibility and Heat Generation in the Computing Process*, IBM Journal of Research and Development 5(3), 183–191, 1961. [Reprint tahun 2000](https://sites.pitt.edu/~jdnorton/lectures/Rotman_Summer_School_2013/thermo_computing_docs/Landauer_1961.pdf#page=1), hlm. 261–269, §§1,3–6 ditinjau. Bagian tentang reset, invers logis, distribusi awal dan entropi digunakan dengan syarat memori simetris dan reservoir ideal. Model relaksasi/retensi merupakan pembacaan pedagogis dari pembahasan §§5–6; generalisasi ke semua perangkat dihindari.
- K11 Charles H. Bennett, *Logical Reversibility of Computation*, IBM Journal of Research and Development 17(6), 525–532, 1973, DOI [10.1147/RD.176.0525](https://doi.org/10.1147/RD.176.0525). [Naskah asli](https://www.dna.caltech.edu/courses/cs191/paperscs191/bennett1973.pdf#page=1), terutama hlm. 525–528 dibaca untuk teknik simpan sejarah, salin hasil, dan balik komputasi. Konstruksi formal tiga pita dan perbandingan rinci biaya tidak dibuktikan ulang.
- K12 John von Neumann, *Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components*, 1956. [Salinan primer](https://personalpages.manchester.ac.uk/staff/nikolaos.kyparissas/uploads/VonNeumann1956.pdf#page=1), §§VII–VIII, reprint hlm. 10–13, untuk asumsi galat independen dan batas komponen keluaran. Lihat pula Bab 10.1 A.
- K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press 2015, PDF unggahan pengguna, Ch14 hlm. 237–239, tentang keberbedaan komputasi dan pengolahan informasi Shannon serta transformasi deterministik. Dalam bab ini ditambahkan syarat dukungan distribusi untuk kesamaan entropi.

Semua contoh gerbang abstrak, data sementara, kondisi reset, peluang galat dan latihan merupakan konstruksi pedagogis baru. Tidak ada perancangan perangkat elektrik atau klaim nol energi pada perangkat nyata. Kemungkinan komputasi reversibel menurut Bennett dipisahkan dari kekhawatiran historis Landauer tentang penumpukan sejarah komputasi. Neraca entropi seluruh sistem, bukan hanya satu lokasi penyimpan, diperlukan untuk menilai penghapusan.
