# Bab 11.1 E — Hiperkalkulasi dan batas klaim fisik

Jika suatu model memiliki aturan lebih kuat daripada mesin Turing, model tersebut dapat menyelesaikan persoalan yang tidak dapat diputus oleh mesin Turing standar. Tetapi kesimpulan itu masih dapat berupa matematika bersyarat. Untuk menyatakan bahwa alam atau perangkat nyata menyediakan kemampuan tersebut, dibutuhkan evidence tambahan.

Dalam bagian ini kita mengikuti studi kasus Gualterio Piccinini, *Physical Computation: A Mechanistic Account* (2015), Ch. 15–16. Proposal yang dibahas adalah proposal dalam sumber tersebut; bukan laporan bahwa perangkat tertentu telah dibuat atau status riset terkini.

## PCO11.13 — Bilangan real, ketaktentuan dan hiperkalkulasi semu

### Arti hiperkalkulasi

Awalan *hyper-* berasal dari Yunani *hyper*, melampaui. Hiperkalkulasi (*hypercomputation*) menunjuk pada kemampuan memperoleh nilai fungsi yang tidak dapat dihitung mesin Turing biasa.

Piccinini membedakan hiperkalkulator genuine dan spurious (asli dalam pengertian fungsional yang dimaksud, dan semu). Dalam kerangkanya, sistem yang bahkan tidak memenuhi empat kriteria awal usability (input-output terbaca, target independen, repeatability, settability) tidak menunjukkan hiperkalkulasi yang dapat dipakai. Sebuah model genuine secara konseptual masih harus diuji apakah dapat dibangun secara fisik dan andal.

Kita tidak menjadikan kata "genuine" sebagai sertifikat perangkat nyata. Itu klasifikasi awal menurut rancangan dan fungsi. Untuk refutasi modest Physical CT, seluruh syarat harus didukung.

### Bilangan real komputabel

Bilangan real $x$ disebut komputabel jika ada algoritme yang, diberi bilangan asli $n$, menghasilkan rasional $q_n$ dengan jaminan

```math
|x-q_n|\le 2^{-n}.
```

Ini satu formulasi standar menggunakan aproksimasi efektif. Pengguna tidak memerlukan seluruh ekspansi tak hingga sekaligus. Ia dapat meminta presisi yang lebih tinggi sesuai kebutuhan.

Sebagai contoh, untuk $x=1/3$, algoritme dapat selalu mengeluarkan $q_n=1/3$ tepat. Untuk $\sqrt2$, kita dapat melakukan bagi dua pada interval awal $[1,2]$ dengan membandingkan kuadrat titik tengah rasional terhadap 2. Setelah $n$ pembagian, lebar interval $2^{-n}$. Ambil salah satu ujung atau titik tengah; diperoleh galat paling banyak $2^{-n}$. Semua perbandingan bisa dilakukan dengan aritmetika rasional efektif.

Definisi tidak mengatakan semua real komputabel rasional, atau bahwa semua bilangan irasional tidak dapat dihitung. Yang penting adalah adanya aturan aproksimasi dengan batas kesalahan efektif.

Ada hanya terhitung banyak string program berhingga dari alfabet berhingga. Setiap program yang benar-benar memberikan aproksimasi seperti di atas menentukan paling banyak satu real: jika dua real $x,y$ memenuhi jaminan untuk output yang sama, maka $|x-y|\le 2^{1-n}$ untuk setiap $n$, sehingga $x=y$.

Jadi real komputabel paling banyak terhitung. Sementara $\mathbb R$ tak terhitung. Maka terdapat real yang tidak komputabel; bahkan sebanyak tak terhitung.

Dalam interval berhingga dengan ukuran Lebesgue (model distribusi kontinu tanpa atom), setiap titik memiliki peluang nol. Gabungan terhitung titik tetap memiliki peluang nol. Oleh karena itu real yang dipilih mengikuti distribusi absolut kontinu, misalnya seragam pada $[0,1]$, dengan peluang satu bukan real komputabel. Kita harus menyatakan distribusinya; jika pembangkit selalu memberikan $1/3$, probabilitas komputabel satu, bukan nol.

### Bagaimana sebuah konstanta bisa menyembunyikan jawaban tak terkomputasi

Ambil bahasa $A\subseteq\mathbb N$ yang karakteristiknya tak komputabel, contohnya himpunan kode mesin yang berhenti pada masukan tertentu. Definisikan $b_i=1$ jika $i\in A$ dan $b_i=0$ jika tidak.

Secara matematis kita dapat menyimpan seluruh urutan tersebut dalam bilangan real

```math
r=\sum_{i=0}^{\infty} \frac{2b_i}{3^{i+1}}.
```

Deret konvergen karena dibatasi oleh $\sum_{i=0}^\infty 2/3^{i+1}=1$. Bentuk digit ternary (basis tiga) memakai digit 0 atau 2. Pengodean ini satu-satu untuk urutan bit: jika dua urutan pertama berbeda pada indeks $k$, selisih suku pertama berbeda $2/3^{k+1}$, sedangkan seluruh selisih ekor tidak lebih dari $1/3^{k+1}$. Jadi hasil berbeda sedikitnya $1/3^{k+1}$.

Jika diberikan $r$ dalam model real eksak, kita dapat menguji digit pertama: dengan $t=3r$, bila $b_0=0$ maka $0\le t\le1$, bila $b_0=1$ maka $2\le t\le3$. Bandingkan dengan $3/2$, keluarkan bit yang sesuai, lalu ganti $r\leftarrow 3r-2b_0$ untuk menggeser digit. Ulangi sampai indeks yang diminta.

Di sini setiap operasi merupakan aritmetika/perbandingan real eksak. Dalam model yang mengizinkan konstanta $r$ tak komputabel sebagai input bawaan, kita bisa membaca jawaban tentang $A$. Tetapi ini bukan algoritme Turing yang menciptakan informasi tersebut dari nol: informasi sudah terdapat dalam konstanta. Model telah diberikan sumber daya baru, setara informasi oracle pada pengodean ini.

Jika $r$ komputabel dalam pengertian aproksimasi efektif, kita bahkan dapat menemukan setiap bit $b_i$ melalui pendekatan dengan presisi yang cukup tinggi. Setelah $i$ penggeseran eksak, kesalahan pendekatan mula-mula diperbesar $3^i$, tetapi dua kelas digit mempunyai celah. Ambil galat awal kurang dari $3^{-(i+2)}/4$, maka selama tahap sampai $i$ pemilihan digit melalui ambang tetap dapat dilakukan benar. Dengan demikian komputabilitas $r$ akan mengimplikasikan komputabilitas karakteristik $A$, kontradiksi. Jadi konstanta yang diperlukan dalam contoh memang tidak komputabel.

### Mengapa presisi tidak boleh menjadi biaya gratis

Pertimbangkan dua real yang digitnya sama hingga indeks $k-1$, berbeda pada indeks $k$. Jaraknya dapat berorde $3^{-k}$. Untuk membedakan dua real semacam itu secara andal dari pengukuran yang memiliki resolusi tetap, semakin besar $k$, semakin sulit.

Perangkat yang diklaim membaca $b_i$ dari konstanta tak komputabel harus mempertahankan konstanta bersesuaian, dapat memilih indeks input, melakukan pembacaan dengan presisi yang dibutuhkan, dan mendeteksi kegagalan. Tidak ada jaminan konstruksi fisik demikian hanya dari definisi deret.

Piccinini (Ch. 15 pp. 257–259) membahas model Blum–Cucker–Shub–Smale yang memberi akses terhadap aritmetika eksak real dan konstanta tertentu. Itu dapat menjadi teori matematis yang sah dengan model biaya sendiri. Tetapi menggunakannya untuk membuktikan keberadaan alat nyata membutuhkan argumen tambahan tentang representasi, persiapan, kontrol dan presisi.

Jangan menganggap semua komputasi real eksak tidak berguna. Fungsi seperti $x\mapsto x+1$ adalah operasi yang dapat dihitung dalam analisis komputabel ketika diberikan informasi aproksimasi input yang tepat. Jika input diberikan sebagai oracle real yang tidak komputabel, operasi relatif terhadap oracle juga dapat dilakukan. Yang tidak sah ialah menyimpulkan bahwa nilai input tak komputabel dapat dibuat dari prosedur efektif hanya karena kita mampu mendefinisikan transformasi.

### Ketaktentuan: keluaran acak bukan fungsi yang ditargetkan

Pada komputasi probabilistik sebelumnya, kita menggunakan bit acak adil untuk menyelesaikan pertanyaan yang sudah ditetapkan. Di sini kita membedakan sumber bit acak dari mesin yang menghitung suatu fungsi.

Misalkan $X=(X_0,X_1,\ldots)$ adalah urutan bit independen adil yang tak hingga. Untuk suatu urutan tetap $s$, peluang bahwa $k$ bit awal persis sama dengan $s$ adalah $2^{-k}$. Kejadian bahwa seluruh urutan sama dengan $s$ merupakan irisan semua kejadian prefiks itu. Dengan kontinuitas ukuran peluang untuk kejadian menurun,

```math
\Pr[X=s]=\lim_{k\to\infty}2^{-k}=0.
```

Ada paling banyak terhitung urutan tak hingga komputabel, karena tiap urutan komputabel memiliki program berhingga yang menghasilkan bit ke-$n$ bila diberi $n$. Gabungan kejadian terhitung dengan peluang nol mempunyai peluang nol. Maka dengan peluang satu, urutan bit acak ideal tidak komputabel.

Ini bukan klaim bahwa semua urutan acak konkret ada hingga tak hingga, atau bahwa setiap string acak berhingga tidak dapat dihitung. Setiap string berhingga dapat disimpan dan dibaca oleh program berhingga. Hasil matematis di atas adalah mengenai distribusi urutan tak hingga ideal dan mengandaikan independensi dan keadilan bit.

Lebih penting, urutan tak komputabel hampir pasti bukan berarti kita memperoleh nilai sebuah fungsi nonkomputabel tertentu yang ditargetkan. Peluang bahwa urutan ideal sama dengan karakteristik masalah berhenti tertentu juga nol. Bahkan bila beberapa prefiks kebetulan sama, itu tidak memberikan metode memilih indeks dan mengetahui bit benar untuk target.

Piccinini pp. 260–261 menggunakan contoh deret kejadian acak untuk menunjukkan kelemahan bold Physical CT: jika semua proses acak direduksi menjadi satu urutan yang harus dapat dihitung mesin Turing deterministik, klaim terlalu luas. Namun sumber acak tidak otomatis memenuhi aturan target independen, kemampuan memilih indeks output yang diinginkan, dan keterulangan riwayat.

Kita tetap bisa membangun model probabilistik yang memiliki fungsi target independen dan distribusi hasil berulang, seperti RP atau BPP. Penggunaan bit acak sebagai sumber daya dalam algoritme berbeda dengan menamai seluruh urutan acak sebagai fungsi yang dihitung.

### Pisahkan empat pertanyaan

Ketika membaca klaim "model real atau acak melampaui Turing", tanyakan:

1. Apakah yang dibuktikan adalah adanya objek tak komputabel, atau algoritme yang dapat menghasilkan nilai target?
2. Apakah model memperoleh oracle, konstanta tak komputabel, atau pengukuran eksak sebagai asumsi?
3. Apakah sumber daya itu tersedia secara fisik dan dapat dibaca sesuai presisi yang dibutuhkan?
4. Apakah input-output dan kriteria keberhasilan ditentukan sebelum proses?

Jawaban pada pertanyaan pertama adalah fakta matematika; pertanyaan ketiga memerlukan evidence fisik. Jangan mengganti evidence tersebut dengan sekadar menyebut kardinalitas real.

## PCO11.14 — Supertask, relativitas dan kendala hiperkalkulasi

### Deret geometri dan supertask

*Supertask* adalah gagasan menyelesaikan tak hingga banyak tindakan dalam waktu berhingga. Awalan *super-* menekankan melampaui tugas biasa. Secara matematis, jumlah tak hingga durasi positif dapat berhingga.

Ambil durasi langkah ke-$j$ sebesar $\tau/2^{j-1}$, untuk $j=1,2,\ldots$ dan $\tau>0$. Jumlah waktu $N$ langkah adalah

```math
\sum_{j=1}^N\frac{\tau}{2^{j-1}}
=2\tau(1-2^{-N}).
```

Limitnya $2\tau$. Tidak terdapat indeks langkah terakhir: untuk setiap indeks berhingga, masih ada langkah sesudahnya. "Sampai limit" bukan langkah biasa dengan nomor natural terbesar.

Secara aritmetis, deret ini benar. Namun aturan durasi tidak membuktikan sebuah mesin dapat memperpendek operasi secara tidak terbatas. Kita harus membedakan kebenaran deret konvergen dari klaim kendali fisik.

### Mesin Turing dipercepat sebagai model kondisional

Ambil program $M$ dan masukan $w$. Bayangkan model ideal yang mensimulasikan langkah $M$ dengan durasi berurutan seperti di atas. Penanda $b$ disiapkan 0; jika $M$ berhenti pada langkah berhingga, ubah penanda ke 1 dan biarkan tetap.

Jika model menjamin bahwa pengamat dapat membaca penanda final sesudah waktu batas $2\tau$ serta bahwa semua langkah yang diperlukan dapat dilaksanakan tanpa kegagalan, maka jawaban 1 tepat bila $M$ berhenti. Jika $M$ tidak pernah berhenti, tak ada perubahan penanda sehingga jawaban 0.

Ini adalah deduksi kondisional: kita telah menambahkan operasi supertask dan pembacaan sesudah limit. Deduksi tidak melanggar teorema ketakterputusan karena mesin Turing biasa tidak memiliki operasi tersebut.

Menariknya, tidak semua deret langkah memberi keadaan limit yang jelas. Misalnya penanda berganti 0,1,0,1 terus-menerus; keadaan penanda tidak mempunyai limit unik. Karena itu kemampuan membaca keadaan final perlu dibuktikan atau dinyatakan sebagai asumsi, bukan diambil dari konvergensi waktu saja.

Piccinini membahas mesin berakselerasi pada pp. 265–266. Salah satu proposal matematis melibatkan mesin yang membuat salinan lebih kecil dan lebih cepat, lalu melanjutkan rantai tersebut. Sumber menyoroti masalah realisasi pembagian materi tak terbatas. Kita tidak perlu merancang teknologi itu untuk memahami batas klaim: pembuktian bahwa jumlah waktu konvergen tidak menyelesaikan ukuran komponen, kebutuhan energi, penyimpanan, sinyal dan reliabilitas.

### Gagasan relativistik Malament–Hogarth

Dalam fisika relativitas, waktu yang diukur sepanjang lintasan pengamat disebut waktu wajar (*proper time*). Lintasan berbeda dapat memiliki waktu wajar yang berbeda.

Suatu ruangwaktu Malament–Hogarth secara ideal memiliki titik $p$ pada lintasan pengamat berdurasi wajar berhingga, dan lintasan waktu lain dengan durasi wajar tak hingga yang seluruhnya berada dalam masa lalu kausal $p$ dalam pengertian yang relevan. Model ini memungkinkan pertanyaan matematis berikut: jika sebuah mesin berjalan sepanjang lintasan tak hingga dan mengirim sinyal bila berhenti, dapatkah pengamat menerima hasil sebelum mencapai $p$?

Sketsa kondisional dari Ch. 16 pp. 266–268:

- Tentukan input dan program $M$.
- Pada lintasan dengan waktu wajar tak hingga, tempatkan mesin yang menjalankan $M$ dan memancarkan sinyal jika berhenti.
- Pengamat berada pada lintasan berhingga menuju peristiwa $p$.
- Jika suatu sinyal sah diterima, jawab ya; bila tiba di titik baca tanpa sinyal dan seluruh syarat model terpenuhi, jawab tidak.

Jika semua asumsi komunikasi dan ketersediaan sumber daya terpenuhi, mesin berhenti pada suatu tahap berhingga tepat bila pengamat dapat menerima sinyal dalam jangka wajar berhingga pengamat. Ini menyerupai pemutus HALT dalam model yang lebih kuat.

Tidak boleh menyimpulkan bahwa sekadar gravitasi atau dilatasi waktu biasa sudah menyediakan operasi demikian. Properti geometris khusus, hubungan kausal, dan kemampuan pengamat mengidentifikasi peristiwa batas adalah asumsi inti.

### Uji usability proposal relativistik

Piccinini §3 pp. 267–270 menguraikan kendala.

**Keterbacaan.** Ketiadaan sinyal bisa berarti program tidak berhenti, tetapi juga pemancar rusak, sinyal tidak sampai, atau penerima gagal membaca. Untuk memastikan bahwa ketiadaan sinyal benar berarti tidak berhenti, dibutuhkan bukti keandalan keseluruhan jalur dan adanya peristiwa batas yang dikenali.

**Target independen.** HALT ditentukan sebelum proses, jadi syarat ini dapat dipenuhi oleh rancangan matematis.

**Repeatability.** Jika hanya ada satu peristiwa ruangwaktu yang dapat dipakai satu kali, penggunaan ulang atau pemeriksaan input lain belum tersedia. Proposal dengan beberapa peristiwa akses dapat mencoba mengatasi ini, tetapi aksesnya masih asumsi fisik.

**Settability.** Menyiapkan mesin dengan input pilihan memenuhi syarat secara konseptual. Mengambil kembali mesin tidak harus mungkin; input baru dapat memakai perangkat lain jika tersedia.

**Constructibility.** Adanya solusi persamaan relativitas dengan properti tertentu tidak sama dengan bukti bahwa kondisi yang diperlukan dapat dicapai secara fisik. Akses lokasi, persediaan penyimpanan untuk proses tak berhenti, energi, dan kontrol lintasan adalah persoalan yang harus dipenuhi. Sumber membahas hipotesis lingkungan lubang hitam, sinyal dan penyimpanan tidak terbatas sebagai proposal, bukan perangkat nyata yang dapat digunakan.

**Reliability.** Mesin, pemancar dan penerima perlu beroperasi dalam kondisi yang dijanjikan. Pada model yang menuntut waktu operasi mesin tak hingga, kegagalan perangkat bisa merusak interpretasi "tidak ada sinyal". Selain itu, distorsi sinyal dan kebutuhan presisi waktu pengukuran dapat membuat hasil tidak dapat dibaca. Sumber membahas tantangan tersebut sebagai hambatan terhadap realisasi.

Hasil analisis tidak membuktikan semua ruangwaktu hipotetis mustahil. Ia menunjukkan kesenjangan antara konsistensi model matematika, hukum fisika yang dilaporkan, dan kemampuan membangun alat terpercaya. Piccinini menilai kandidat tersebut belum memenuhi evidence yang dibutuhkan pada pembahasan tahun 2015.

## PCO11.15 — Jaringan analog dan kuantum dalam tesis fisik sederhana

### Pisahkan tiga jenis jaringan

Dalam Ch. 16 §4 pp. 270–272, Piccinini membahas jaringan saraf sebagai salah satu kandidat komputasi yang diklaim dapat melampaui Turing. Kita harus membedakan struktur, variabel yang terkait, dan domain masukan-keluaran.

**Jaringan feedforward berhingga dengan input-output digital berhingga.** Jaringan tetap memetakan sejumlah bit masukan menuju sejumlah bit output. Secara ekstensional, jika relasi tersebut merupakan fungsi deterministik total pada domain berhingga, ada rangkaian Boolean berhingga yang menghitung fungsi sama. Bukti melalui tabel kebenaran: setiap masukan ya dapat diwakili konjungsi literal yang benar tepat untuk masukan itu, gabungkan semuanya dengan OR.

Misalnya jaringan tiga input mengeluarkan satu jika input adalah 001 atau 111. Fungsi yang setara:

```math
(\neg x\land\neg y\land z)\lor(x\land y\land z).
```

Keberadaan rangkaian berhingga tidak menjamin efisiensi; tabel dapat eksponensial dalam jumlah bit input. Juga untuk keluarga jaringan dengan panjang berubah, kita memerlukan uniformitas efektif. Jangan menganggap rangkaian luar yang eksis untuk setiap panjang pasti memiliki pembuat yang komputabel.

**Jaringan recurrent dengan keadaan internal berhingga.** Recurrent berarti keluaran/input keadaan sebelumnya dapat memberi pengaruh pada langkah berikutnya. Jika jumlah unit tetap dan setiap unit hanya punya himpunan keadaan relevan berhingga, keadaan gabungan juga berhingga. Sebagai contoh, lima unit biner memiliki paling banyak $2^5$ kombinasi internal. Jika aturan transisi bergantung pada input dan keadaan gabungan, kita dapat membangun automaton berhingga yang memodelkannya.

Syarat keadaan berhingga penting. Jumlah unit berhingga yang masing-masing memiliki keadaan kontinu eksak tidak berarti jumlah keadaan gabungan berhingga. Jadi kita tidak memperluas pernyataan sumber tentang kelas jaringan praktis menjadi klaim terhadap seluruh sistem dinamika real yang mungkin.

**Jaringan dengan memori tak dibatasi atau unit yang dapat diperluas.** Jika jaringan mampu menyimulasikan operasi tape dan kendali Turing melalui aturan efektif, ia dapat mencapai universalitas Turing dalam batas ideal. Itu memerlukan konstruksi aktual, bukan hanya kata recurrent. Keberadaan memori yang dapat berkembang tidak otomatis berarti kekuatan melebihi Turing.

### Analog ideal dan bobot real eksak

Piccinini membedakan komputer analog konvensional dari Analog Recurrent Neural Network (ARNN) tertentu yang secara matematis diberi bobot real eksak, termasuk bobot tak komputabel.

Pada komputer analog konvensional, variabel kontinu dapat merepresentasikan besaran matematika seperti posisi atau tegangan dan hasil dibaca hingga toleransi tertentu. Kita menganalisis hubungan antara dinamika dan persamaan yang ingin diselesaikan. Tidak perlu beranggapan setiap digit besaran kontinu diketahui tepat.

Pada model ARNN ideal yang mempunyai bobot tak komputabel, banyak informasi tak hingga dapat disandikan dalam satu parameter seperti $r$ dari bagian sebelumnya. Jika dinamika eksak dapat mengekstrak bit parameter tersebut, model bisa memberikan output yang tidak komputabel Turing. Namun informasi tak komputabel telah diberikan pada bobot, dan keberhasilan fisik memerlukan persiapan serta pengukuran yang sangat presisi.

Contoh kondisional sederhana dari ide tersebut: fungsi simbolik $z\mapsto3z-2b$ untuk menggeser angka ternary, dengan $b$ ditentukan dari ambang $3z$. Sebuah sistem dinamika yang secara ideal mewujudkannya dapat mengekstrak urutan bit dari konstanta. Jika setiap langkah mempunyai galat, kesalahan awal dan galat berulang bisa diperbesar oleh faktor tiga. Dengan model galat $e_{j+1}\le 3e_j+\eta$,

```math
e_j\le3^j e_0+\eta\frac{3^j-1}{2}.
```

Bukti dengan induksi: jika benar pada $j$, kalikan tiga dan tambah $\eta$, lalu sederhanakan menjadi bentuk untuk $j+1$. Ketaksamaan ini berlaku selama pembacaan bit tetap berada pada cabang yang tepat; bila ambang salah dilintasi, galat bisa menjadi lebih buruk. Karena itu memilih kondisi awal yang akurat dan menjaga error merupakan prasyarat untuk ekstraksi banyak digit yang diklaim.

Ini bukan rancangan ARNN tertentu, melainkan ilustrasi matematis mengapa presisi diperlukan dalam model yang memperlakukan bobot sebagai penyimpan informasi tak terbatas. Tidak semua sistem analog tidak stabil atau tidak komputabel; analisis bergantung pada domain, persamaan dan model error yang spesifik.

### Kuantum biasa dan proposal hiperkalkulasi kuantum

Kita sudah melihat bahwa komputasi kuantum sirkuit standar, dengan keluarga efektif dan gerbang yang diperbolehkan, dapat disimulasikan klasik dalam ruang polinomial; efisiensi umum tetap menjadi pertanyaan. Maka superposisi dan entanglement sendiri tidak menunjukkan kemampuan memutus fungsi di luar Turing.

Piccinini membahas contoh historis proposal lain: Kieu mengusulkan menggunakan sistem kuantum dengan Hamiltonian yang terkait suatu persamaan Diophantine, sehingga keadaan energi dasar mengodekan keberadaan solusi bulat. Persamaan Diophantine adalah persamaan polinomial berkoefisien bulat yang menanyakan solusi bilangan bulat. Problem ke-10 Hilbert menanyakan algoritme umum untuk memutus keberadaan solusi. Teorema Matiyasevich–Robinson–Davis–Putnam menyatakan masalah itu tidak dapat diputus Turing. Kita menyatakan hasil teorema tersebut, bukan membuktikannya atau membangun perangkat fisik.

Sketsa klaim model: jika konstruksi sistem dapat dipersiapkan untuk setiap input persamaan dan evolusinya mencapai keadaan yang benar dengan cara dapat dideteksi serta dibaca, perangkat akan menjawab masalah tak terputus tersebut. Itu akan memerlukan lebih dari model sirkuit kuantum efektif standar.

Pada pembahasan pp. 271–272, Piccinini menyoroti dua kendala: kebutuhan presisi dalam persiapan/pemeliharaan sistem, dan tidak adanya kriteria penghentian/keadaan solusi yang telah terbukti dapat dipakai untuk semua input. Jika untuk menentukan kapan evolusi mencapai jawabannya kita sudah membutuhkan kemampuan menyelesaikan persoalan tak terkomputasi, perangkat tidak membantu pengamat memperoleh pengetahuan yang baru. Ini adalah kritik yang dikemukakan dalam buku 2015, bukan penilaian eksperimen baru.

### Status bukti: model vs alat

Pada contoh hiperkalkulasi real, model memberi informasi tidak komputabel dalam parameter eksak. Pada supertask, model memberi kemampuan menyelesaikan operasi tak hingga dalam waktu terukur berhingga. Pada model relativistik, asumsi ruangwaktu dan komunikasi memungkinkan membaca sinyal dari lintasan tak hingga. Pada proposal kuantum historis, asumsi persiapan, evolusi dan pengukuran keadaan tertentu menjadi titik kunci.

Setiap contoh berguna untuk memahami apa yang harus berubah pada model untuk melampaui Turing. Tidak satu pun boleh dianggap sebagai bukti fisik hanya karena dapat dirumuskan sebagai persamaan.

Menurut Piccinini, modest Physical CT menyatakan semua fungsi yang dapat dihitung secara fisik dengan pengertian penggunaan yang tepat berada dalam kelas Turing-computable. Ia menilai bukti yang ditinjau pada tahun 2015 mendukung tesis tersebut, tetapi menegaskan bahwa kebenarannya adalah pertanyaan empiris terbuka. Tesis matematis tetap terpisah: jika terdapat hiperkalkulator fisik yang memenuhi syarat, ia tidak dapat menjalankan fungsi tak komputabel dengan prosedur efektif biasa, karena teorema batas Turing pada model tetap berlaku.

Tidak perlu menyamakan "tidak terbukti dapat dibangun" dengan "terbukti mustahil". Sikap yang bertanggung jawab memisahkan apa yang ditunjukkan, asumsi yang diberikan, dan bukti yang masih diperlukan.

## Kredit dan batas sumber

- Gualterio Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press, 2015, Ch. 15 §3–4 (pp. 256–262): berbagai bold CT, real komputabel, aritmetika real eksak dan keluaran acak, peralihan ke modest.
- Buku yang sama, Ch. 16 §§1–2 (pp. 263–266): modus empiris modest, genuine/spurious hypercomputation, model akselerasi.
- Ch. 16 §3 (pp. 266–270): proposal Malament–Hogarth dan kendala realisasi/reliabilitas.
- Ch. 16 §§4–5 (pp. 270–273): kelas jaringan neural, ARNN bobot eksak, kuantum standar dan proposal Kieu, status empiris tesis. Juga Ch. 13 pp. 217–223 dan Ch. 15 pp. 249–256 untuk perbedaan variabel serta usability.

Seluruh pembahasan sumber aktual dibaca dari dokumen pengguna, halaman cetak sesuai locator tersebut. Contoh ternary, pembuktian ukuran peluang, deret geometri dan rekurensi galat adalah derivasi pedagogis mandiri untuk memahami batas model, bukan implementasi perangkat. Klaim fisik historis disajikan sebagai argumen dalam sumber; kita tidak mengubahnya menjadi pengumuman keberhasilan atau ketidakmungkinan empiris kontemporer.

## Latihan bertingkat

### Real, pengodean dan presisi

1. Apakah bilangan rasional $7/9$ merupakan real komputabel? Beri algoritme aproksimasi.
2. Apakah definisi real komputabel mengharuskan seluruh ekspansinya dikeluarkan sekaligus?
3. Jika dua real $x,y$ memiliki aproksimasi $q_n$ yang sama dengan galat maksimal $2^{-n}$ untuk semua $n$, apa yang dapat dibuktikan?
4. Setelah lima pembagian interval awal $[1,2]$ untuk $\sqrt2$, berapa lebar interval?
5. Mengapa hanya terhitung banyak real komputabel?
6. Apakah semua bilangan tak rasional tidak komputabel?
7. Jika variabel acak selalu bernilai $1/3$, berapa probabilitas bahwa nilai yang dihasilkan komputabel?
8. Untuk distribusi seragam ideal pada $[0,1]$, berapa probabilitas memilih suatu real komputabel?
9. Jika $b_0=1,b_1=0,b_i=0$ untuk $i\ge2$, hitung $r=\sum_i2b_i/3^{i+1}$.
10. Jika $b_0=0,b_1=1$ dan semua bit berikutnya nol, hitung $r$.
11. Jika semua bit satu, hitung $r$.
12. Jika $r=2/9$, terapkan pembacaan digit pertama dengan membandingkan $3r$ terhadap $3/2$.
13. Setelah digit pada soal 12 dibaca dan dikurangi, apa nilai sisa $r$?
14. Baca digit berikutnya dari sisa soal 13.
15. Bila dua urutan bit berbeda pertama kali pada indeks 4, berapa batas bawah jarak pengodean ternary dari argumen ekor?
16. Mengapa konstanta yang menyandikan karakteristik himpunan nonkomputabel tidak dapat diasumsikan tersedia melalui algoritme biasa?
17. Apa perbedaan biaya pada model real eksak dan model bit?
18. Jika suatu alat hanya dapat mengukur sampai galat $0{,}01$, apakah alat itu otomatis dapat membaca digit ternary ke-100 secara tepat?

### Urutan acak

19. Berapa probabilitas delapan bit independen adil cocok dengan prefiks delapan bit yang telah ditentukan?
20. Berapa probabilitas urutan tak hingga cocok dengan satu urutan tetap?
21. Mengapa distribusi ideal urutan independen adil hampir pasti menghasilkan urutan tak komputabel?
22. Apakah setiap string biner berhingga dapat ditulis oleh program berhingga?
23. Apakah urutan tak komputabel hampir pasti sama dengan karakteristik HALT tertentu?
24. Jika sumber acak selalu mengeluarkan nol, apakah bukti hampir pasti tak komputabel berlaku?
25. Bedakan sumber bit acak dengan pemeriksa RP untuk target independen.
26. Apa syarat usability yang tidak dipenuhi dengan sekadar menerima riwayat unik bit dan mendefinisikan target setelahnya?

### Supertask dan relasi relativistik

27. Untuk $\tau=1$, hitung jumlah empat durasi pertama $1,1/2,1/4,1/8$.
28. Untuk $\tau=3$, hitung batas waktu ideal supertask.
29. Berapa waktu enam langkah pertama untuk $\tau=2$?
30. Adakah indeks natural terakhir pada urutan semua langkah?
31. Jika penanda berganti 0 dan 1 pada tiap langkah, apakah penanda mempunyai limit?
32. Jika penanda dari awal nol dan sekali diubah ke satu ketika program berhenti, apa nilai limit jika program berhenti pada langkah ke-50?
33. Jika program tidak berhenti dan model menjamin semua langkah dijalankan, apa nilai limit penanda soal 32?
34. Mengapa kedatangan di deadline ideal saja belum cukup membuktikan penanda terbaca dalam dunia nyata?
35. Apakah bukti deret geometri konvergen merupakan bukti mesin fisik dapat menyelesaikan operasi tak hingga?
36. Mengapa model supertask tidak langsung membatalkan pembuktian formal ketakterputusan HALT untuk mesin Turing biasa?
37. Dalam sketsa Malament–Hogarth, lintasan mana memiliki waktu wajar berhingga dan mana yang tak hingga?
38. Klaim "tidak ada sinyal berarti mesin tidak berhenti" bergantung pada asumsi apa?
39. Jika hanya satu peristiwa batas dapat diakses pada seluruh sejarah, kriteria mana terancam?
40. Mengapa adanya solusi persamaan relativitas tidak identik dengan keterbangunan perangkat?
41. Jika mesin fisik rusak sebelum sempat mengirim sinyal, apakah ketiadaan sinyal reliabel sebagai jawaban tidak?
42. Apakah model relativistik yang mengizinkan memilih input mesin tetapi tidak mengembalikan mesin otomatis gagal settability?

### Jaringan dan kuantum

43. Jaringan feedforward menerima tiga bit. Jika outputnya deterministik total, berapa banyak masukan yang diperlukan untuk tabel kebenarannya?
44. Empat unit dengan masing-masing tiga keadaan diskret. Berapa konfigurasi gabungan paling banyak?
45. Apakah empat unit dengan keadaan real kontinu otomatis hanya memiliki empat atau $2^4$ keadaan?
46. Apakah keberadaan rangkaian Boolean untuk fungsi domain berhingga menjamin ukuran rangkaian polinomial terhadap panjang input?
47. Apakah model recurrent dengan memori berkembang otomatis lebih kuat dari Turing?
48. Hitung batas $e_1$ dari $e_0=0{,}001,\eta=0{,}002$ pada rekurensi $e_{j+1}\le3e_j+\eta$.
49. Ulangi untuk $e_2$ dengan nilai batas pada soal 48.
50. Hitung batas $e_3$ menggunakan rumus tertutup.
51. Jika $\eta=0$, berapa batas $e_j$?
52. Mengapa argumen ekstraksi bit dari bobot real eksak tidak sama dengan menggunakan output analog pada toleransi tertentu?
53. Apakah kuantum standar dengan himpunan gerbang efektif diketahui dapat menyelesaikan HALT?
54. Dalam proposal Kieu yang dibahas secara historis, mengapa mengetahui kapan keadaan solusi tercapai merupakan syarat penting?
55. Apakah Piccinini menyatakan modest Physical CT telah terbukti secara matematis untuk segala kemungkinan hukum fisika?

## Evaluasi mandiri

Target 32/40. Tiap soal empat poin, tuliskan asumsi yang diperlukan.

E1. Buktikan jumlah real komputabel terhitung dan jelaskan mengapa dengan distribusi seragam ideal pada $[0,1]$, peluang memilih real komputabel nol. Beri contoh distribusi lain yang tidak memiliki sifat itu.

E2. Ambil deret ternary $r=\sum_{i\ge0}2b_i/3^{i+1}$. Buktikan dua urutan bit berbeda memiliki kode berbeda, lalu uraikan algoritme pembacaan dalam model real eksak.

E3. Jika karakteristik $A$ tak komputabel, dan bilangan $r$ mengodekannya seperti E2, jelaskan mengapa $r$ juga tak komputabel. Mengapa menyediakan $r$ sebagai konstanta tidak membuktikan konstruksi fisik?

E4. Buktikan urutan tak hingga bit independen adil hampir pasti nonkomputabel. Bedakan hasil ini dari klaim menghitung HALT secara tepat.

E5. Mesin hipotetis menjalankan langkah ke-$j$ dalam waktu $5/2^{j-1}$ detik. Hitung jumlah waktu 4 langkah pertama dan limit total. Jelaskan syarat tambahan agar konstruksi penanda HALT menjadi pemutus dalam model ideal.

E6. Penanda supertask berganti tanda $(-1)^j$ pada langkah ke-$j$. Tunjukkan durasi dapat konvergen tetapi penanda tidak memiliki limit. Apa maknanya bagi usability?

E7. Uji proposal relativistik yang menafsirkan ketiadaan sinyal setelah peristiwa $p$ sebagai program tidak berhenti. Sebutkan syarat geometri yang diasumsikan dan sedikitnya empat kendala penggunaan dari bagian ini.

E8. Jaringan berhingga menerima enam bit dan mempunyai output satu bit total deterministik. Tunjukkan fungsi input-output dapat diwujudkan oleh rangkaian Boolean berhingga. Jelaskan mengapa ini tidak cukup bagi keluarga jaringan untuk semua panjang input, atau membuktikan ukuran polinomial.

E9. Model ekstraksi digit mempunyai batas $e_{j+1}\le3e_j+\eta$. Turunkan rumus batas melalui induksi dan hitung batas $e_4$ untuk $e_0=0{,}0001,\eta=0{,}0002$. Kaitkan dengan kebutuhan pembacaan beberapa digit tanpa mengklaim galat selalu tumbuh tepat menurut rumus.

E10. Bandingkan tiga klaim: "komputer kuantum standar dapat mempercepat beberapa tugas", "model ideal dengan ground state mengodekan jawaban Hilbert ke-10", "perangkat fisik yang dapat digunakan memutus Hilbert ke-10". Jelaskan jenis evidence yang diperlukan untuk berpindah dari satu klaim ke klaim lain, dan pengaruh klaim terakhir bila benar terhadap modest CT dan tesis matematis.

## Kunci latihan

### Real, pengodean dan presisi

1. Ya. Untuk input $n$, keluarkan rasional $7/9$ tepat. Galat nol memenuhi $2^{-n}$.
2. Tidak. Ia memerlukan prosedur yang menghasilkan aproksimasi rasional dengan galat efektif untuk setiap permintaan presisi.
3. $|x-y|\le |x-q_n|+|q_n-y|\le2^{1-n}$ untuk semua $n$, sehingga $x=y$.
4. $1/2^5=1/32$.
5. Program berhingga hanya terhitung banyak, dan setiap program aproksimasi benar menentukan paling banyak satu real.
6. Tidak. $\sqrt2$ dapat diaproksimasi efektif melalui bagi dua.
7. Satu.
8. Nol, karena himpunannya terhitung dan setiap titik berpeluang nol.
9. $2/3$.
10. $2/9$.
11. Deret geometri $\sum_{i=0}^\infty2/3^{i+1}=1$.
12. $3r=2/3<3/2$, sehingga $b_0=0$.
13. $r'=3r-0=2/3$.
14. $3r'=2>3/2$, sehingga $b_1=1$.
15. $3^{-(4+1)}=1/243$.
16. Jika konstanta itu komputabel, bit yang disandikannya dapat diekstrak dengan presisi efektif, menghasilkan karakteristik $A$ yang komputabel; kontradiksi.
17. Model real eksak dapat mengizinkan satu operasi pada konstanta tak komputabel secara ideal. Model bit harus merepresentasikan data dan menghitung jumlah bit/operasi. Biaya satu pada model pertama tidak otomatis tersedia pada perangkat.
18. Tidak. Digit jauh dapat tersandi pada perbedaan jauh di bawah resolusi tersebut; tidak ada jaminan membaca secara tepat.

### Urutan acak

19. $2^{-8}=1/256$.
20. Nol, limit peluang kesesuaian setiap prefiks panjang $k$ adalah $2^{-k}\to0$.
21. Urutan komputabel terhitung banyak dan setiap urutan tetap berpeluang nol, maka gabungannya berpeluang nol.
22. Ya. Program dapat menyimpan dan mengeluarkan string berhingga yang ditentukan.
23. Tidak; urutan HALT tertentu adalah satu urutan tetap sehingga peluang cocok dengannya nol dalam model acak ideal.
24. Tidak. Distribusinya terkonsentrasi pada urutan komputabel semua nol; asumsi bit adil independen gagal.
25. Sumber bit menghasilkan data acak. RP menggunakan data itu untuk mengerjakan target yang sudah didefinisikan dan mempunyai jaminan arah galat.
26. Process-independent rule: target tidak ditetapkan independen dari riwayat. Keterulangan dan kemampuan memilih nilai tertentu juga belum ditunjukkan.

### Supertask dan relasi relativistik

27. $1+1/2+1/4+1/8=15/8$.
28. $2\tau=6$ satuan waktu.
29. $2\tau(1-2^{-6})=4(63/64)=63/16$ satuan waktu.
30. Tidak.
31. Tidak; subsekuens indeks genap dan ganjil memiliki limit berbeda.
32. Satu; setelah berhenti penanda tetap satu.
33. Nol.
34. Model perlu menjamin mekanisme baca tepat sesudah limit, keadaan penanda yang dapat dikenali, dan tidak ada gangguan. Konvergensi durasi tidak menjamin semua itu.
35. Tidak; kebutuhan kecepatan, komponen dan sumber daya memerlukan evidence fisik tersendiri.
36. Model menambahkan operasi supertask yang tidak tersedia pada mesin Turing standar; teorema HALT tetap benar di dalam model standarnya.
37. Lintasan pengamat menuju peristiwa $p$ berhingga, sedangkan lintasan mesin yang diasumsikan berada dalam masa lalu relevan $p$ memiliki waktu wajar tak hingga.
38. Mesin, transmisi dan penerima harus andal, sinyal dari setiap penghentian dapat mencapai pengamat di waktu yang relevan, dan pengamat dapat mengenali batas.
39. Repeatability.
40. Konsistensi solusi matematis belum menunjukkan bahwa keadaan fisik itu ada, dapat diakses, dikendalikan dan berfungsi dengan sumber daya tersedia.
41. Tidak. Ketiadaan sinyal menjadi ambigu antara tidak berhenti dan kerusakan.
42. Tidak. Settability memerlukan kemampuan memilih input, bukan selalu memulihkan mesin yang sama.

### Jaringan dan kuantum

43. $2^3=8$.
44. $3^4=81$ keadaan gabungan.
45. Tidak. Setiap unit kontinu dapat memiliki tak terhitung banyak nilai; harus ada pengelompokan keadaan relevan berhingga untuk argumen automaton berhingga.
46. Tidak. Tabel kebenaran eksplisit mungkin eksponensial.
47. Tidak. Jika mampu menyimulasikan tape dan kontrol secara efektif, dapat mencapai Turing dalam idealisasi; kekuatan lebih besar tidak otomatis mengikuti.
48. $e_1\le3(0{,}001)+0{,}002=0{,}005$.
49. $e_2\le3(0{,}005)+0{,}002=0{,}017$.
50. $3^3(0{,}001)+0{,}002(27-1)/2=0{,}027+0{,}026=0{,}053$.
51. $e_j\le3^j e_0$.
52. Ekstraksi digit eksak dapat membutuhkan presisi yang bertambah tanpa batas dan informasi yang memang tersimpan di konstanta. Toleransi tertentu memerlukan hanya derajat aproksimasi yang dijanjikan.
53. Tidak. Model sirkuit standar efektif dapat disimulasikan mesin Turing; HALT bukan bahasa yang dapat diputus model tersebut.
54. Tanpa kriteria mengenali akhir/proyeksi ke keadaan solusi, pengguna tidak dapat mengetahui bahwa output yang dibaca adalah jawaban yang dimaksud. Ini tantangan keterbacaan dan reliabilitas.
55. Tidak. Penulis memperlakukan modest sebagai klaim empiris yang dinilai masuk akal tetapi terbuka, bukan teorema atas seluruh fisika.

## Kunci evaluasi

E1. Setiap real komputabel memiliki minimal satu program berhingga yang menghasilkan aproksimasi rasional dengan galat terikat $2^{-n}$ pada input $n$. Satu program valid menentukan paling banyak satu real melalui batas jarak $2^{1-n}$. String program terhitung, jadi real komputabel terhitung. Pada distribusi seragam ideal di $[0,1]$, singleton memiliki peluang nol; gabungan terhitung masih peluang nol. Sebaliknya distribusi yang menempatkan semua peluang pada $1/3$ memberikan real komputabel dengan probabilitas satu.

E2. Bila urutan berbeda pertama kali pada $k$, besar selisih suku pertama berbeda $2/3^{k+1}$. Ekor terbesar memiliki besar $1/3^{k+1}$, sehingga selisih total tidak dapat nol dan minimal $1/3^{k+1}$. Untuk membaca awal, kalikan $r$ dengan 3. Jika di bawah $3/2$, bit 0; jika di atas $3/2$, bit 1. Dua interval yang mungkin adalah $[0,1]$ dan $[2,3]$, jadi tak terjadi kesamaan dengan ambang. Kurangi dua kali bit dari hasil perkalian untuk mendapatkan kode ekor. Ulangi pada indeks yang diinginkan. Ini memakai aritmetika dan perbandingan real eksak yang diasumsikan.

E3. Jika $r$ punya aproksimasi efektif untuk setiap presisi, untuk membaca bit indeks $i$ pilih presisi awal yang jauh lebih kecil dari $3^{-(i+2)}$. Setelah tiap penggeseran, galat dikalikan tiga selama digit dipilih tepat. Celah antara interval bit nol dan bit satu tetap cukup untuk memutus melalui ambang; induksi memberi seluruh bit awal sampai $i$ benar. Ini menghasilkan algoritme karakteristik $A$, kontradiksi. Maka $r$ nonkomputabel. Menyediakan $r$ sebagai konstanta eksak hanyalah sumber daya pada model; belum menunjukkan cara fisik mempersiapkan nilai itu, menjaga presisi dan membaca bit target.

E4. Untuk setiap string tetap $s$ tak hingga, peluang cocok pada prefiks panjang $n$ adalah $2^{-n}$. Kejadian seluruh cocok adalah irisan kejadian menurun, sehingga peluang nol. Himpunan semua string tak hingga komputabel terhitung, maka peluang memilih salah satunya nol. Jadi hampir pasti urutan tak komputabel. HALT adalah satu fungsi target tertentu yang telah didefinisikan. Ketidakkomputabelan urutan acak tidak menjamin urutan itu sesuai HALT, malah peluang cocok seluruhnya dengan HALT tertentu nol. Tidak ada jaminan cara memilih indeks dan memperoleh bit HALT yang benar.

E5. Empat langkah pertama berdurasi $5(1+1/2+1/4+1/8)=75/8$ detik. Limit $2\cdot5=10$ detik. Model tambahan harus mengizinkan menjalankan semua langkah program, penyimpanan cukup, penanda berubah bila program berhenti dan tidak berubah lagi, pembacaan setelah batas tepat dikenali serta bebas kerusakan. Dalam model ideal dengan syarat tersebut, penanda membedakan berhenti dan tidak berhenti pada waktu batas. Realisasi fisik masih masalah tersendiri.

E6. Durasi geometri mempunyai limit hingga, tetapi subsekuens penanda indeks genap selalu satu dan indeks ganjil selalu minus satu. Tidak ada limit tunggal. Maka "setelah semua langkah" tidak selalu mendefinisikan keadaan output yang terbaca. Proses membutuhkan semantik limit dan mekanisme pembacaan yang sah; tidak cukup menyebut waktu konvergen.

E7. Asumsi geometri adalah lintasan mesin dengan waktu wajar tak hingga berada dalam masa lalu kausal suatu peristiwa $p$ yang dicapai pengamat sepanjang lintasan berdurasi wajar berhingga. Kendala: (1) memastikan lokasi bifurkasi dan lintasannya dapat diakses serta dikenali; (2) mesin dapat disiapkan dan bekerja cukup lama dengan memori/energi yang diperlukan; (3) sinyal dari setiap penghentian dapat sampai, dikenali, dan didekode; (4) ketiadaan sinyal dapat dibedakan dari kerusakan; (5) penggunaan dapat diulang untuk input berbeda; (6) titik batas dapat diidentifikasi. Jika syarat belum didukung, tidak ada pembuktian pemutus HALT fisik.

E8. Ada $2^6=64$ masukan. Untuk setiap masukan yang outputnya satu, tulis konjungsi enam literal yang benar hanya pada masukan itu. OR seluruh konjungsi menghasilkan fungsi tepat; jika tidak ada masukan ya gunakan konstanta nol. Rangkaian berhingga karena tabel berhingga. Tetapi jumlah minterm dapat eksponensial dalam panjang input. Untuk keluarga semua panjang, perlu cara seragam menghitung deskripsi rangkaian; pemilihan tabel per panjang bisa menyembunyikan informasi tidak komputabel.

E9. Basis $j=0$: batas memberi $e_0$. Andaikan benar untuk $j$:

```math
\begin{aligned}
e_{j+1}&\le3e_j+\eta\\
&\le3^{j+1}e_0+3\eta(3^j-1)/2+\eta\\
&=3^{j+1}e_0+\eta(3^{j+1}-1)/2.
\end{aligned}
```

Dengan $j=4$, $3^4=81$, maka batas $0{,}0001\cdot81+0{,}0002\cdot80/2=0{,}0081+0{,}008=0{,}0161$. Ini batas atas di model galat yang diberikan dengan cabang pembacaan tepat; tidak menyatakan kesalahan setiap pelaksanaan harus sama dengan nilai itu. Untuk banyak digit, toleransi awal dan operasi perlu cukup kecil agar ambang digit tidak salah dibaca.

E10. Klaim pertama memerlukan algoritme kuantum dan analisis biaya dengan gerbang efektif serta pembanding klasik; keunggulan atas algoritme yang diketahui bukan selalu bukti pemisahan kelas. Klaim kedua adalah pernyataan tentang model matematis, memerlukan pembuktian hubungan energi dasar dengan solusi persamaan, tetapi belum memberi prosedur persiapan, terminal dan pembacaan. Klaim ketiga memerlukan evidence keterbacaan, target independen, repeatability, settability, constructibility dan reliability sehingga nilai fungsi tak Turing-computable benar-benar diperoleh pada masukan yang dipilih. Bila klaim terakhir benar, ia mematahkan modest CT sesuai formulasi Piccinini. Tesis matematis tentang prosedur efektif standar tidak langsung dipatahkan, sebab perangkat itu harus memanfaatkan operasi fisik di luar prosedur efektif model klasik atau asumsi yang belum tertangkap.

