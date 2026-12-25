# Bab 3.1 A — Jalur data kombinasi dan pemilihan sinyal

Prasyarat: RDI05, gerbang CMOS dan abstraksi digital dari dua bab pertama TCA. Operasi Boolean di sini diperlakukan sebagai kontrak nilai; sekarang kita akan membangun hubungan fisik antarport yang memenuhi kontrak itu.

## TCA03.01 — Spesifikasi kombinasi, port dan acyclic netlist

Bayangkan sebuah kotak dengan dua masukan dan satu keluaran. Di dalam kotak itu boleh ada banyak transistor. Selama kontraknya dipenuhi, kotak dapat dipakai sebagai komponen tanpa mengetahui setiap transistornya.

**Port** adalah titik antarmuka yang memiliki nama, arah dan lebar. Kata ini berasal dari gagasan pintu masuk atau keluar. Port masukan dibaca, port keluaran digerakkan oleh komponen. Beberapa antarmuka mempunyai arah dua arah, tetapi kontraknya perlu lebih teliti.

**Net** adalah hubungan elektrik yang dipandang sebagai satu sinyal. **Netlist** adalah daftar komponen beserta hubungan antarpinnya. Sebuah pin bukan otomatis net baru: tiga pin dapat terhubung ke net yang sama.

**Kombinasi** berarti nilai keluaran stabil hanya bergantung pada kombinasi nilai masukan saat ini. Tidak ada variabel keadaan sebelumnya dalam spesifikasi ideal:

```math
F:\{0,1\}^m\longrightarrow\{0,1\}^n.
```

Waktu tunggu tetap diperlukan secara fisik. Dua masukan sama yang diberikan setelah stabil harus menghasilkan keluaran sama, walaupun sejarah transisinya berbeda.

Misalnya penguji ambang mempunyai tiga sensor $a,b,c$, semuanya bit. Spesifikasi $y=1$ jika sedikitnya dua sensor aktif.

| a | b | c | y |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |

Gunakan tiga AND dan satu OR tiga masukan. Definisikan net perantara $u=ab$, $v=ac$, $w=bc$, dan $y=u+v+w$ (tanda tambah dalam persamaan Boolean berarti OR). Ini merupakan desain, bukan sekadar tabel.

```text
a ----+---- AND ---- u --\
b ----|----/              \
      |                    OR --- y
      +---- AND ---- v ----/
c ----------/             /
b --------- AND ---- w --/
c ----------/
```

Representasi yang tidak bergantung pada gambar:

```text
INPUT a, b, c
OUTPUT y
u = AND(a,b)
v = AND(a,c)
w = AND(b,c)
y = OR3(u,v,w)
```

**Acyclic** berasal dari awalan a- (tanpa) dan cycle (putaran). Dalam model ini grafik dependensi diarahkan dari penghasil sinyal menuju konsumen; tidak boleh ada siklus.

Buktikan bahwa sebuah netlist acyclic berhingga dengan keluaran setiap komponen merupakan fungsi total memiliki nilai stabil unik. Ambil urutan topologis komponen, yaitu urutan di mana seluruh pemasok dibahas sebelum konsumennya. Urutan tersebut ada: jika setiap simpul yang belum diurutkan punya pendahulu belum diurutkan, mengikuti pendahulu terus-menerus pada grafik berhingga akan membentuk siklus. Contradiksi.

Masukan primer bernilai tertentu. Komponen pertama menentukan semua keluaran internalnya secara unik. Induksi pada urutan tersebut menentukan seluruh net yang digerakkan. Maka keluaran keseluruhan juga unik.

Arah sebaliknya tidak mutlak. Sebuah rangkaian bersiklus dapat memiliki solusi untuk masukan tertentu, tetapi tidak memenuhi disiplin acyclic ini. Contoh $u=\neg u$ tidak mempunyai solusi Boolean. Contoh $u=u$ memiliki dua solusi. Kita tidak boleh menafsirkan keduanya sebagai gerbang kombinasi yang sah. Bab sekuensial kelak memakai umpan balik dengan kontrak waktu dan penyimpanan yang dirancang khusus.

Kondisi tambahan:

- Lebar port harus cocok; penggabungan dan pemotongan bit perlu ditulis jelas.
- Net biasa pada arsitektur ini punya tepat satu penggerak aktif; aturan bus berbagi dibahas tersendiri.
- Port masukan tidak boleh diam-diam menjadi keluaran.
- Net keluaran tak boleh mengambang jika spesifikasi menjanjikan nilai digital valid.
- Persamaan dan tabel harus mencakup seluruh masukan legal. Pola ilegal dapat dibedakan menggunakan bit valid, bukan diasumsikan mustahil tanpa alasan sistem.

Tabel lengkap fungsi $m$ bit memiliki $2^m$ baris. Untuk dua operand 16 bit berarti $2^{32}$ baris hanya untuk operand. Maka fungsi besar dijelaskan menggunakan matematika, dan pembuktian modul memungkinkan kita menghindari mengisi tabel raksasa.

## TCA03.02 — Multiplexer, demultiplexer dan dekoder

### Mengarahkan data dengan select

*Multiplexer* (MUX) berasal dari multiplex, menggabungkan banyak jalur menjadi satu kanal terpilih. MUX bukan OR biasa: keluaran mengikuti masukan yang dipilih, bahkan apabila pilihan itu bernilai 0 sementara input lain bernilai 1.

MUX dua arah mempunyai $d_0,d_1,s$ sebagai masukan:

```math
y=(\neg s\land d_0)\lor(s\land d_1).
```

Jika $s=0$, hanya suku pertama yang mungkin aktif. Jika $s=1$, hanya suku kedua. Kontrak dapat dipakai per bit untuk membuat MUX bus $w$ bit. Satu sinyal select mengendalikan $w$ unit MUX bit. Sinyal select itu mempunyai fan-out besar, sehingga biaya fisiknya belum tentu sekadar $w$ kali satu angka ideal.

Untuk empat masukan, tulis indeks $s=2s_1+s_0$. Gunakan:

```math
\begin{aligned}
p&=\operatorname{MUX}(d_0,d_1,s_0),\\
q&=\operatorname{MUX}(d_2,d_3,s_0),\\
y&=\operatorname{MUX}(p,q,s_1).
\end{aligned}
```

Apabila $s_1=0$ hasil berasal dari grup bawah (indeks 0 dan 1); jika $s_1=1$ hasil berasal dari grup atas. Bukti dua kasus memvalidasi pohon empat arah. Dengan induksi, pohon $2^k$ arah membutuhkan $2^k-1$ MUX dua arah dan panjang lintasan data $k$ level.

Contoh $d_0=0011,d_1=0101,d_2=1000,d_3=1110$; $s_1s_0=10$. Maka $p=d_0$, $q=d_2$, dan $y=q=1000$. Masukan lain bukan data yang keluar.

### Memisahkan jalur

*Demultiplexer* (DEMUX) melakukan pengarah sebaliknya, dari satu data masuk ke salah satu keluaran. Dalam kontrak aktif tinggi, keluaran yang tidak dipilih bernilai 0:

```math
y_0=d\land\neg s,\qquad y_1=d\land s.
```

Demikian pula empat arah: $y_j=d\land[s=j]$. Kurung siku di sini adalah indikator Boolean suatu kondisi.

Jika data $d=0$, seluruh keluaran 0. Karena itu, inspeksi keluaran DEMUX saja tidak selalu mengungkap pilihan. Jika ingin menyimpan tujuan transfer, bawa sinyal pilihan terpisah.

*Decoder* (dekoder) memetakan kode indeks menjadi jalur aktif. Untuk dua bit:

```math
\begin{array}{ll}
e_0=\neg s_1\land\neg s_0,&e_1=\neg s_1\land s_0,\\
e_2=s_1\land\neg s_0,&e_3=s_1\land s_0.
\end{array}
```

Untuk tiap pola select stabil, tepat satu indikator bernilai satu. Pembuktian: setiap $k$ bit mengodekan tepat satu indeks dalam rentang $0$ hingga $2^k-1$. Dua indeks berbeda memiliki paling sedikit satu bit berbeda, sehingga minterm mereka tidak mungkin sama-sama 1.

Dekoder dengan enable $E$ mengalikan setiap $e_j$ dengan $E$. Jika enable 0, semua keluaran 0. DEMUX adalah dekoder yang dikalikan data, bukan selalu perangkat dengan keluaran tiga keadaan.

Contoh $s_1s_0=01$ dengan enable 1 menghasilkan urutan $(e_0,e_1,e_2,e_3)=(0,1,0,0)$. Jika ditampilkan sebagai kata biner $e_3e_2e_1e_0$, tampilannya 0010. Selalu sebutkan urutan.

### ROM dan table lookup

*Read-only memory* (ROM) secara konseptual adalah penyimpan tabel yang dapat dibaca menurut alamat. Dalam desain kombinasi kecil, satu dekoder menggerakkan jalur baris dan setiap keluaran merupakan OR dari baris yang perlu bernilai 1.

Contoh fungsi dua masukan $f_0=a\oplus b$, $f_1=a\land b$.

- Dekode alamat $2a+b$ menjadi $e_0,\ldots,e_3$.
- Hubungkan $f_0=e_1\lor e_2$.
- Hubungkan $f_1=e_3$.

Hasilnya mengodekan jumlah dua bit. Tidak ada penyimpanan yang berubah saat masukan berubah. ROM dua kolom ini dapat dilihat sebagai implementasi tabel kebenaran.

Untuk sembarang fungsi $k$ input satu output, sebuah MUX $2^k$ arah dengan input datanya diikat pada nilai tabel kebenaran juga cukup. Jika tabel memuat banyak output, dekoder bersama dapat menghemat pengulangan pengujian kondisi. Tetapi biaya jumlah baris meningkat eksponensial, sehingga teknik ini bukan pilihan universal yang selalu praktis.

## TCA03.03 — Encoder, priority encoder dan valid

*Encoder* (enkoder) adalah pemeta suatu pilihan ke kode. Kebalikan dari dekoder hanya pada himpunan masukan yang legal, misalnya kode one-hot.

Enkoder empat input dengan urutan $(r_3,r_2,r_1,r_0)$ mempunyai kontrak exactly-one-hot. Rumus indeks:

```math
b_1=r_3\lor r_2,\qquad b_0=r_3\lor r_1.
```

Jika $r_2=1$ sendiri, indeks 10. Jika dua bit aktif, hasil rumus masih suatu pola biner, tetapi belum tentu indeks salah satu pilihan. Misalnya $r_2=r_1=1$ memberi 11, padahal $r_3=0$. Jadi kontrak domain sangat penting.

Untuk encoder dengan valid tepat-satu, definisikan:

```math
V=(r_0\lor r_1\lor r_2\lor r_3)
  \land\neg\bigvee_{i<j}(r_i\land r_j).
```

Dalam desain yang menerima banyak permintaan bersamaan, jangan memakai kontrak tersebut secara terselubung. Buat **priority encoder**, enkoder yang memberi urutan prioritas eksplisit.

Ambil prioritas 3 tertinggi. Sinyal grant $g_i$ ditentukan oleh:

```math
g_i=r_i\land\bigwedge_{j>i}\neg r_j.
```

Jika $r_i=1$ dan semua yang lebih tinggi nol, permintaan $i$ menang. Permintaan tertinggi yang aktif unik; maka grant one-hot jika ada permintaan, atau semua nol jika tidak ada.

```math
\begin{aligned}
V&=r_3\lor r_2\lor r_1\lor r_0,\\
b_1&=g_3\lor g_2,\\
b_0&=g_3\lor g_1.
\end{aligned}
```

Untuk semua nol, keluaran indeks boleh ditetapkan 00, tetapi $V=0$. Untuk hanya $r_0$ aktif, indeks juga 00, tetapi $V=1$. Bit valid membuat keduanya dapat dibedakan.

Tabel ringkas memakai tanda x untuk variabel yang tidak penting dalam satu baris. Tanda ini tidak berarti tegangan tak dikenal.

| r3 | r2 | r1 | r0 | V | b1b0 |
|---|---|---|---|---|---|
| 1 | x | x | x | 1 | 11 |
| 0 | 1 | x | x | 1 | 10 |
| 0 | 0 | 1 | x | 1 | 01 |
| 0 | 0 | 0 | 1 | 1 | 00 |
| 0 | 0 | 0 | 0 | 0 | 00 |

Desain ini tidak menjamin keadilan. Jika permintaan 3 terus aktif, permintaan 0 bisa terus tidak dilayani. Ini adalah batas kontrak prioritas kombinasi. Kebijakan putaran bergilir membutuhkan keadaan tentang layanan sebelumnya, bukan sekadar persamaan yang lebih panjang.

### Menggunakan grant untuk memilih data

Empat sumber menawarkan bus $D_i$ dan permintaan $r_i$. Enkoder memberi indeks dan valid, MUX memberi bus satu sumber. Bila $V=0$, kita dapat mengeluarkan pola nol dengan MUX tambahan, tetapi konsumen tetap harus mengetahui bahwa data tidak valid. Alternatif: setiap sumber melewati AND dengan grant lalu seluruh hasil di-OR per bit. Kesetaraan berlaku karena tepat satu grant tinggi pada masukan legal. Jika dua grant tinggi, OR bukan pemilih.

## TCA03.04 — Bus, tri-state dan konflik driver

**Bus** dalam konteks ini adalah kelompok konduktor yang diperlakukan sebagai satu antarmuka data. Bus lebar 8 mempunyai delapan net; bukan satu konduktor yang secara ajaib memuat delapan tegangan independen.

**Driver** adalah rangkaian yang menggerakkan net. **Tri-state** berarti keluaran dapat menggerakkan logika 0, menggerakkan logika 1, atau berada pada impedansi tinggi $Z$ (praktis melepaskan jalur dalam model ideal).

| Enable | Data | Output |
|---|---|---|
| 0 | 0 | Z |
| 0 | 1 | Z |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

Impedansi tinggi bukan logika 0. Ketika semua driver melepaskan bus, tanpa mekanisme penahan atau bias, tegangan tidak dijamin memenuhi ambang logika. Simbol $X$ sering dipakai simulator untuk nilai tidak diketahui; simbol itu bukan tegangan fisik tertentu. Simbol $Z$ dan $X$ berbeda dari don't-care spesifikasi.

Contoh tiga driver:

| E0 E1 E2 | D0 D1 D2 | Interpretasi |
|---|---|---|
| 100 | 1 0 0 | 1 |
| 010 | 1 0 1 | 0 |
| 000 | 1 0 0 | Z |
| 101 | 1 0 0 | konflik, bukan nilai digital terjamin |
| 101 | 1 0 1 | sama nilai, tetapi dua driver aktif; kontrak eksklusif dilanggar |

Konflik antara driver kuat dapat menghasilkan arus besar, tegangan tak valid, atau kerusakan bergantung perangkat. Bahkan jika dua driver kebetulan memegang nilai yang sama, jangan menganggap desain eksklusif aman ketika keduanya diizinkan aktif. Satu output dapat berubah lebih dahulu berikutnya.

Untuk CMOS ideal, driver tri-state dapat dibuat dengan jaringan pull-up yang aktif hanya jika $E D=1$, dan pull-down aktif hanya jika $E\neg D=1$.

```math
U=E\land D,\qquad L=E\land\neg D.
```

Diimplementasikan dengan PFET yang menyala pada gerbang rendah, kontrol gerbangnya $\neg U$; kontrol NFET adalah $L$. Pada $E=0$, kedua jaringan mati. Pada $E=1$, hanya jaringan sesuai data menyala. Ini model keadaan stabil; overlap sementara karena delay kontrol, kebocoran dan batas tegangan perlu dianalisis terpisah.

### Aturan pergantian pemilik

Spesifikasi arbiter harus mencegah enable aktif bersamaan, tidak hanya untuk masukan stabil. Dekoder one-hot matematis dapat mengalami glitch dalam transisi. Salah satu cara adalah protokol break-before-make: lepaskan pemilik lama, tunggu batas waktu pelepasan yang diketahui, baru aktifkan pemilik baru. Selama interval kosong, jangan membaca bus kecuali ditetapkan mekanisme yang sah.

Bila tujuan hanya memilih satu dari beberapa sumber internal, MUX dengan satu driver keluaran sering lebih mudah dianalisis. MUX masih bisa mengalami glitch pada keluaran, tetapi bukan menyatukan beberapa keluaran push-pull aktif. Open-drain dengan pull-up merupakan jenis jaringan berbeda, tidak boleh dianggap sama dengan tri-state push-pull.

Penting: tidak ada angka arus, impedansi atau waktu aman generik yang berlaku untuk semua IC. Perangkat nyata memakai spesifikasi dan desain fisik yang sesuai.

### Kredit sumber

K29, MIT 6.004 Spring 2017, [L02 Digital Abstraction](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c2/c2s1/), bagian static discipline dan komposisi acyclic; [L04 Combinational Logic](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c4/c4s1/), slide 1–7, 21–28. K30, Nand2Tetris [Project 1](https://www.nand2tetris.org/project01), daftar chip, kontrak .tst/.cmp dan hierarki MUX/DEMUX. Tautan PDF resmi Bab 1 tidak berhasil diakses; tidak dinyatakan telah mengaudit bab tersebut secara penuh. Pembacaan tambahan: MIT 6.004 Spring 2009 [tutorial 4](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2009/1c5bd09b163f46ce16b929a3413c4892_MIT6_004s09_tutor04.pdf), Problem 3; [tutorial 11 solutions](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2009/d15c03bc8c78e5a0d730179558f3a00a_MIT6_004s09_tutor11_sol.pdf), Problem 1 A–B. Pembuktian dan contoh di sini asli; valid, grant dan perilaku konflik dirumuskan sebagai kontrak eksplisit.

## Latihan bertahap

Kerjakan tanpa melihat bagian pembahasan. Urutan bit ditulis dari bit tinggi menuju bit rendah kecuali dinyatakan sebagai tuple.

1. Port a[5], b[5], sel dan y[5]. Berapa bit input primer?
2. Dua port 3 bit sebagai input dan output 2 bit. Berapa baris tabel lengkap?
3. u=NOT(a), v=AND(u,b), y=OR(v,a). Berikan urutan evaluasi dan nilai a=0,b=1.
4. u=AND(a,b), v=XOR(a,b), y=OR(u,v). Apa fungsi y?
5. Jelaskan mengapa u=NOT(v), v=NOT(u) bukan netlist kombinasi acyclic.
6. Satu pin output AND dan satu output OR dihubungkan ke net q. Apakah model satu-driver terpenuhi?
7. Tentukan lebar result jika y merupakan konkatenasi p[3] lalu q[2].
8. u=AND(a,b), v=OR(a,c), w=NOT(u), y=AND(v,w). a=b=c=1. Evaluasi.
9. Buat netlist 2 gerbang untuk output tepat satu dari a,b dengan inverter tidak tersedia tetapi XOR tersedia.
10. Buktikan mengapa menggabungkan dua netlist DAG secara seri, tanpa koneksi balik, mempertahankan acyclic.
11. MUX d0=1,d1=0,s=1 menghasilkan?
12. MUX 4 arah data 9,6,2,12, select 11, hasil dalam 4 bit?
13. Pohon MUX 8 arah dari MUX dua arah. Jumlah modul dan tingkat lintasan data?
14. Pohon MUX 16 arah bus 5 bit. Berapa MUX bit dua arah jika tidak berbagi selain select?
15. DEMUX 4 arah d=1,s=10. Tulis (y0,y1,y2,y3).
16. DEMUX 4 arah d=0,s=11. Bisakah pilihan diketahui dari output saja?
17. Dekoder 3 bit aktif tinggi, enable 0, select 101. Output?
18. Dekoder 3 bit aktif tinggi, enable 1, select 101. Jalur aktif?
19. F(a,b)=NOT(a AND b). MUX 4 arah select 2a+b, berikan konstanta data indeks 0..3.
20. ROM 3 input menghasilkan bit 1 hanya pada alamat 2,5,7. Rumus keluaran berbasis dekoder?
21. Enkoder one-hot 4 jalur dengan hanya r3 aktif, hasil b1b0?
22. Enkoder one-hot 4 jalur r0=1 dan r2=1. Apakah legal?
23. Prioritas indeks tinggi, r3r2r1r0=0111. Grant dan indeks?
24. Prioritas indeks tinggi, request 0000. Grant dan valid?
25. Prioritas indeks tinggi, request 0001. Bedakan kasus nol semua.
26. Prioritas indeks rendah untuk r3r2r1r0=1010. Siapa menang?
27. Rancang g2 untuk prioritas tinggi dengan 6 permintaan 0..5.
28. Tiga permintaan r2,r1,r0. Tulis valid exactly-one tanpa simbol hitung.
29. Buktikan tidak ada dua grant tinggi dengan persamaan prioritas.
30. Jika r2 terus 1 dan r0 terus 1, prioritas tinggi, apakah r0 memperoleh grant akhirnya?
31. Bus 12 bit, 3 penerima. Apakah ada 36 net data terpisah?
32. Driver E=0,D=1. Keluaran apa?
33. Dua driver E0=E1=1, D0=0,D1=1. Hasil?
34. E0=E1=1, D0=D1=0. Apakah kontrak at-most-one dipenuhi?
35. Semua E=0, tanpa pull-up. Apakah konsumen pasti baca 0?
36. Kontrol PMOS aktif rendah, E=1,D=0. Gate PMOS dan NFET?
37. Kontrol PMOS aktif rendah, E=0,D=1. Gate PMOS dan NFET?
38. Pemilik lama dilepas maksimum 7 ns setelah perintah. Pemilik baru dapat aktif segera. Berapa jeda minimum ideal agar tidak overlap?
39. Apakah OR dua data bus tanpa grant setara MUX untuk semua masukan?
40. Bedakan X dalam pola priority encoder dan X simulator.

## Evaluasi mandiri

1. Tiga input a,b,c dan dua output parity dan majority. Berikan netlist logis dan hitung baris tabel.
2. Diberi u=NOT(v), v=OR(u,a). Untuk a=1 apakah ada solusi? Apakah netlist sah?
3. Rancang MUX 8 arah data 6 bit. Hitung modul bit dan level; pilih d6 jika s=110.
4. Dekoder 2 bit dengan enable e, buat output y hanya bila alamat ganjil dan e aktif; buktikan rumus.
5. Rancang encoder 3 permintaan prioritas tinggi dan kode default 00. Nyatakan grant, valid, indeks.
6. Request 1110, prioritas tinggi. Data D3=0000,D2=1111,D1=1000. Gunakan grant dan OR per bit. Mengapa bukan OR biasa?
7. Bus 3 driver memakai dekoder alamat 2 bit. Alamat 3 tidak punya sumber. Beri kontrak valid dan enable.
8. Buktikan kontrol tri-state U=ED,L=E NOT D tidak menyalakan dua jaringan pada input stabil.
9. Pelepasan driver lama berlangsung 4..8 ns, driver baru mengaktifkan diri 1..3 ns sesudah perintah. Jika perintah baru berjarak Δ, kondisi ideal agar tidak overlap?
10. Bedakan pembuktian tabel kebenaran, unique-driver dan stabilitas fisik suatu netlist MUX.

## Pembahasan latihan

1. 11, yaitu 5+5+1; y keluaran.

2. 64 baris, karena ada 6 bit input. Dua kolom hasil per baris.

3. u,v,y; u=1,v=1,y=1.

4. OR(a,b); saat 11, u=1; saat tepat satu aktif, v=1; saat 00 keduanya nol.

5. Ada siklus; pasangan (0,1) dan (1,0) sama-sama memenuhi persamaan. Tidak ada nilai unik.

6. Tidak. Dua output menggerakkan q; gunakan MUX atau kontrak bus khusus.

7. 5 bit; sebutkan p sebagai tiga bit tinggi, q dua bit rendah.

8. u=1,v=1,w=0,y=0.

9. Satu XOR sudah cukup; jika diperlukan dua unit gunakan buffer setelah XOR. Tidak wajib dua gerbang demi kontrak.

10. Urutkan semua komponen pertama sebelum komponen kedua sesuai urutan topologis masing-masing; seluruh sisi tetap maju.

11. 0 karena d1 terpilih; OR akan salah menghasilkan 1.

12. 12=1100; indeks 3.

13. 7 modul, 3 tingkat.

14. 15×5=75.

15. (0,0,1,0).

16. Tidak; seluruh output nol untuk semua pilihan.

17. Semua delapan keluaran nol.

18. e5=1, selainnya nol.

19. 1,1,1,0.

20. e2 OR e5 OR e7.

21. 11.

22. Tidak, ada dua permintaan; indeks 10 secara rumus tidak membuktikan legalitas.

23. 0100, indeks 10; V=1.

24. 0000, V=0; indeks default 00.

25. Grant 0001, V=1, indeks 00.

26. r1; indeks 01.

27. r2 AND NOT r3 AND NOT r4 AND NOT r5.

28. (r2 OR r1 OR r0) AND NOT((r2 AND r1) OR (r2 AND r0) OR (r1 AND r0)).

29. Untuk $i<j$, g_i=1 menyaratkan r_j=0, tetapi g_j=1 menyaratkan r_j=1, kontradiksi.

30. Tidak dijamin; r2 menang setiap kali. Perlu kebijakan berkeadaan untuk keadilan.

31. Tidak harus: 12 net bisa bercabang ke semua penerima; pin konsumen berjumlah 36.

32. Z; tidak menggerakkan logika 1.

33. Konflik; bukan 0 atau 1 terjamin.

34. Tidak, walaupun keluaran ideal sama-sama nol.

35. Tidak. Tegangan bus tidak dijamin valid.

36. A=NOT(E AND D)=1, B=E AND NOT D=1; PMOS mati, NFET menyala.

37. A=1,B=0; kedua perangkat mati.

38. Sekurang-kurangnya 7 ns menurut bound tersebut; tambah margin fisik dan jangan konsumsi selama interval kosong.

39. Tidak. Jika data tidak terpilih mempunyai bit 1 dan terpilih 0, OR salah. Mask masing-masing dengan grant one-hot baru setara.

40. x baris tabel adalah bebas 0/1 di spesifikasi; X simulator menandai nilai tidak diketahui/konflik, bukan pilihan optimasi otomatis.

## Pembahasan evaluasi

1. Parity = XOR(XOR(a,b),c). Majority=OR3(AND(a,b),AND(a,c),AND(b,c)). Delapan baris dengan dua output.

2. a=1 memaksa v=1,u=0. Unik pada masukan ini, tetapi tetap siklus; untuk a=0 menjadi v=u dan u=NOT(u), tanpa solusi.

3. 7×6=42 MUX bit, tiga level; s2=1 memilih grup 4..7, s1=1 memilih 6..7, s0=0 memilih 6.

4. y=e1 OR e3=(e AND NOT s1 AND s0) OR (e AND s1 AND s0)=e AND s0.

5. g2=r2; g1=r1 AND NOT r2; g0=r0 AND NOT r1 AND NOT r2. V=OR3(r0,r1,r2), b1=g2,b0=g1.

6. Grant 1000, seluruh bus keluaran 0000. OR biasa memberi 1111, karena memasukkan sumber yang kalah.

7. Enables e0,e1,e2 dari tiga minterm, V=(s!=3); ketika s=3 semua disable. Jangan membaca bus saat V=0.

8. U AND L=E AND D AND NOT D=0. Jika E=1 tepat satu dari D/not D aktif; E=0 kedua nol. Ini tidak membuktikan bebas glitch saat transisi.

9. Enable baru paling awal Δ+1; lama bisa sampai 8. Syarat Δ≥7 ns; margin desain dan timing penerima tetap perlu.

10. Tabel membuktikan nilai hasil stabil, unique-driver adalah aturan koneksi elektrik, stabilitas fisik memakai delay, ambang, loading, dan kontrak pengambilan data. Yang pertama saja tidak memadai.
