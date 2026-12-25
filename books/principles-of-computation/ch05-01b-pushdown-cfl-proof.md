# Bab 5.1 B — Automata tumpukan, kesetaraan CFG–PDA, dan batas CFL

**Cakupan:** PCO05.05–08. Prasyarat: bahasa formal, NFA dan epsilon, CFG, derivasi, pohon parse, bentuk normal Chomsky.

**Sumber:** Michael Sipser, MIT OpenCourseWare 18.404J/6.840J *Theory of Computation*, Fall 2020, [Lecture 4: Pushdown Automata, CFG ↔ PDA](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/a22fce6f6824c53dbb79a0da786966a6_MIT18_404f20_lec4.pdf), hlm. 6–10; [Lecture 5: The CF Pumping Lemma, Turing Machines](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/18c8cd00b14d48dc5865f3bdc41abd76_MIT18_404f20_lec5.pdf), hlm. 2–7. Lecture 4 membuktikan CFG→PDA dan menyatakan arah kebalikan; pembuktian PDA→CFG di sini adalah pengayaan mandiri. Pembuktian, contoh, serta latihan disusun baru.

## PCO05.05 — Pushdown automata dan semantik tumpukan

### Mengapa memerlukan tumpukan?

DFA dapat menyimpan jumlah informasi berhingga dalam keadaannya. NFA memiliki banyak cabang, tetapi masing-masing cabang juga hanya menggunakan keadaan dari sebuah himpunan berhingga.

Bahasa $L=\{a^nb^n:n\ge0\}$ memerlukan hubungan jumlah antara dua blok yang dapat sepanjang apa pun. Kita telah membuktikan bahwa bahasa tersebut bukan reguler. Namun ada CFG yang membangkitkannya.

Untuk membuat mesin pembacanya, tambahkan satu jenis memori: tumpukan (stack).

Bayangkan sebuah susunan piring. Kita dapat menaruh piring baru di atas tumpukan, memeriksa piring teratas, lalu mengambil piring teratas. Piring yang tertutup piring lain tidak dapat diakses langsung. Ini disiplin LIFO (*last in, first out*), yang masuk terakhir keluar terlebih dahulu.

Tumpukan tidak harus menyimpan nilai numerik. Setiap entri tumpukan adalah simbol dari alfabet tumpukan yang berhingga. Banyak entri boleh bertambah tanpa batas tetap yang ditentukan sebelumnya.

**Istilah.** PDA adalah *pushdown automaton*, automaton yang menggunakan operasi push (menaruh pada bagian atas) dan pop (mengambil simbol teratas). "Berhingga" pada kontrol internal tidak berarti panjang tumpukan selalu dibatasi.

### Dua notasi model yang setara

Pada slide MIT, PDA diperkenalkan sebagai enam unsur

```math
P=(Q,\Sigma,\Gamma,\delta,q_0,F)
```

dengan $Q$ keadaan berhingga, $\Sigma$ alfabet input, $\Gamma$ alfabet tumpukan, $\delta$ relasi transisi nondeterministik, $q_0$ awal, dan $F$ penerima.

Transisi dapat mengonsumsi simbol input atau epsilon, mem-pop simbol tertentu atau tidak mem-pop (epsilon), lalu mem-push simbol tertentu atau tidak mem-push.

Untuk tabel dan pembuktian formal, kita akan memakai model ekuivalen yang selalu membaca simbol puncak tumpukan, lalu menggantinya dengan sebuah kata tumpukan. Dengan demikian kita dapat menuliskan tujuh unsur (menambahkan simbol dasar $Z_0\in\Gamma$):

```math
P=(Q,\Sigma,\Gamma,\delta,q_0,Z_0,F),
```

```math
\delta:Q\times(\Sigma\cup\{\varepsilon\})\times\Gamma
\to\mathcal P(Q\times\Gamma^*).
```

Untuk $(q,a,A)$, sebuah pilihan $(r,\beta)\in\delta(q,a,A)$ berarti pindah ke $r$, konsumsi $a$ jika $a$ terminal (atau tidak konsumsi bila epsilon), pop $A$ dari puncak, lalu ganti dengan kata $\beta$.

Setiap himpunan pilihan transisi harus berhingga; karena $Q,\Sigma,\Gamma$ berhingga, deskripsi keseluruhan mesin berhingga. Panjang kata pengganti dapat berbeda antaraturan tetapi terbatas oleh maksimum dari daftar aturan.

Konvensi: puncak tumpukan adalah sisi **kiri** kata tumpukan.

Jika isi semula $AZ_0$ dan kita ganti $A$ dengan $BA$, isi baru $BAZ_0$: $B$ kini puncak.

Untuk meniru transisi tanpa pop, buat satu aturan bagi setiap puncak $A$, yang mengganti $A$ dengan $\beta A$ (atau $A$ saja jika tidak push). Simbol dasar segar memastikan operasi ketika tumpukan "kosong" pada model lama masih mempunyai puncak penanda pada model baru. Untuk meniru penggantian banyak simbol pada model slide, gunakan keadaan bantu dan operasi push tunggal dari kanan ke kiri. Kita akan memakai konvensi kata pengganti agar pembuktian lebih jelas.

### Konfigurasi dan langkah komputasi

Konfigurasi menyimpan tiga hal:

```math
(q,w,\alpha).
```

$q$ keadaan sekarang, $w$ bagian input yang belum dibaca, dan $\alpha$ isi tumpukan (puncak di kiri).

Jika $(r,\beta)\in\delta(q,a,A)$ dengan $a\in\Sigma$, maka

```math
(q,aw,A\gamma)\vdash (r,w,\beta\gamma).
```

Jika transisi berlabel epsilon,

```math
(q,w,A\gamma)\vdash(r,w,\beta\gamma).
```

Notasi $\vdash$ menyatakan satu langkah mesin, berbeda dari $\Rightarrow$ yang menyatakan produksi grammar. Simbol $\vdash^*$ berarti nol atau lebih langkah.

Awal dengan masukan $w$ adalah $(q_0,w,Z_0)$. Dalam mode penerimaan keadaan akhir:

```math
w\in L(P)
\iff
(q_0,w,Z_0)\vdash^*(f,\varepsilon,\alpha)
```

untuk suatu $f\in F$ dan isi tumpukan $\alpha\in\Gamma^*$.

Penerimaan harus mengonsumsi seluruh input. Tumpukan boleh tidak kosong pada mode ini. Ada pula mode penerimaan dengan tumpukan kosong, yaitu seluruh input habis dan tumpukan kosong, terlepas dari keadaan akhir. Kedua mode ekuivalen dalam daya pengenalan bagi PDA nondeterministik; pembuktiannya diberikan nanti.

Nondeterminisme berarti dibutuhkan sedikitnya satu lintasan menerima **berhingga**. Cabang yang berputar epsilon selamanya tidak membuktikan kata diterima ataupun menghalangi cabang lain yang menerima.

### Contoh: mencocokkan dua blok

Rancang PDA untuk $L=\{a^nb^n:n\ge0\}$.

Gunakan keadaan $p$ (membaca blok $a$), $q$ (membaca blok $b$), $f$ penerima. Tumpukan terdiri dari simbol penghitung $X$ dan penanda dasar $Z$.

Tuliskan aturan sebagai $(\text{keadaan},\text{input},\text{puncak})\mapsto(\text{tujuan},\text{pengganti})$.

| Keadaan | Input | Puncak | Tujuan | Pengganti |
|---|---|---|---|---|
| p | a | Z | p | XZ |
| p | a | X | p | XX |
| p | ε | Z | q | Z |
| p | ε | X | q | X |
| q | b | X | q | ε |
| q | ε | Z | f | Z |

Awal $p$, tumpukan $Z$, penerima hanya $f$. Transisi lain tidak tersedia.

Jejak untuk $aabb$:

```math
(p,aabb,Z)\vdash(p,abb,XZ)\vdash(p,bb,XXZ)
```

```math
\vdash(q,bb,XXZ)\vdash(q,b,XZ)
\vdash(q,\varepsilon,Z)\vdash(f,\varepsilon,Z).
```

Dalam fase $p$, setiap $a$ menambah satu $X$. Perpindahan epsilon ke fase $q$ menghentikan penambahan dan memulai pengurangan; setiap $b$ menghapus tepat satu $X$. Fase $q$ tidak dapat membaca $a$.

Maka invariant fase $q$: jumlah $X$ adalah banyaknya $a$ yang dibaca dikurangi banyaknya $b$ yang dibaca.

Keadaan penerima hanya dapat dicapai ketika puncak $Z$, berarti semua $X$ yang ditambahkan telah dihapus. Karena input habis, kata berbentuk $a^nb^n$. Sebaliknya jika kata berbentuk demikian, ikuti fase $p$ tepat $n$ kali, pindah, pop $n$ kali, lalu menerima.

Epsilon sendiri diterima dengan berpindah dari $p$ ke $q$ tanpa membaca input dan langsung ke $f$ saat puncak $Z$.

Kata $aab$ tidak dapat menerima karena satu $X$ tersisa. Kata $abb$ tidak dapat menerima karena $b$ terakhir tidak punya $X$ untuk di-pop. Kata $aba$ gagal karena tidak tersedia transisi membaca $a$ di fase $q$.

### Contoh: memeriksa kurung seimbang

Untuk alfabet $l,r$ (kurung buka/tutup), pertahankan satu keadaan kerja $p$ dan penerima $f$. Mulai dengan dasar $Z$.

Pada $l$, push $X$. Pada $r$, pop $X$, hanya jika puncaknya $X$. Setelah semua input dibaca, pindah epsilon ke $f$ hanya apabila puncak $Z$.

Invariant: jumlah $X$ sama dengan saldo kurung (jumlah pembuka dikurangi penutup) selama jalur masih dapat dijalankan. Bila ada prefiks saldo negatif, pop yang diperlukan dari tumpukan kosong di atas dasar tidak tersedia. Jika saldo akhir positif, mesin tidak dapat pindah ke penerima. Maka menerima tepat kata kurung seimbang.

Untuk beberapa jenis kurung, simpan jenis simbol pembuka, bukan hanya penghitung yang sama. Misalnya pembuka $l_1,l_2$ mendorong masing-masing $X_1,X_2$, dan penutup $r_i$ hanya dapat mem-pop jenis $X_i$. Jejak ini memastikan pencocokan yang bersarang berurutan, bukan semata jumlah.

Kata $l_1l_2r_1r_2$ mempunyai jumlah per jenis seimbang, tetapi ditolak: ketika membaca $r_1$, puncak $X_2$, bukan $X_1$.

### Contoh nondeterminisme: palindrom genap

Untuk $L=\{ww^R:w\in\{0,1\}^*\}$ (notasi $w^R$ membalik urutan kata), mesin perlu menebak titik tengah.

Fase awal membaca simbol dan push salinannya. Pada sembarang saat, mesin boleh berpindah epsilon ke fase pencocokan. Di fase kedua, setiap input nol harus mem-pop nol, setiap input satu harus mem-pop satu. Terima setelah input habis dan penanda dasar kembali terlihat.

Jika tebakan titik tengah terlalu awal atau terlambat, lintasan gagal karena sisa input dan tumpukan tidak sesuai. Jika kata palindrom genap, tebakan tepat menghasilkan lintasan menerima.

Ini menggambarkan bagaimana PDA nondeterministik dapat menggunakan pilihan yang tidak harus dihitung lebih dahulu dari seluruh input.

## PCO05.06 — Kesetaraan CFG dan PDA

### Arah pertama: dari grammar ke PDA

Diberikan CFG $G=(V,\Sigma,R,S)$, kita buat PDA yang meniru derivasi paling kiri sambil membaca input.

Tumpukan berisi bagian bentuk kalimat yang belum dicocokkan. Alfabet tumpukan memuat semua $V\cup\Sigma$ dan penanda dasar segar $Z$.

Pada awal, gunakan transisi epsilon untuk mengganti $Z$ menjadi $SZ$. Keadaan kerja tunggal membaca input dan memiliki aturan:

1. Jika puncak variabel $A$, untuk setiap produksi $A\to\alpha$ pada grammar, boleh ambil transisi epsilon yang mengganti $A$ menjadi $\alpha$.
2. Jika puncak terminal $a$, hanya input $a$ yang boleh dikonsumsi dan simbol $a$ di-pop.
3. Bila puncak penanda $Z$, boleh pindah ke penerima (menerima hanya jika input telah habis).

Karena puncak tumpukan di kiri, ruas kanan $\alpha$ diletakkan dengan urutan sama. Jika mengimplementasikan push dengan satu simbol setiap kali, masukkan simbol ruas kanan dari kanan ke kiri.

**Invariant derivasi.** Setelah mesin mengonsumsi prefiks $u$ dan tumpukannya $\alpha Z$ (pada fase kerja), grammar memiliki derivasi paling kiri $S\Rightarrow^*u\alpha$. Bagian $u$ sudah cocok dengan input, $\alpha$ belum dicocokkan.

Basis: sesudah inisialisasi, $u=\varepsilon,\alpha=S$, dan derivasi nol langkah.

Saat puncak variabel $A$, $\alpha=A\beta$; pergantian sesuai produksi mengubah $uA\beta$ menjadi $u\gamma\beta$ yang merupakan satu langkah derivasi paling kiri (di sebelah kiri hanya terminal yang sudah diproses).

Saat puncak terminal $a$ cocok dengan input, prefiks berubah dari $u$ menjadi $ua$ dan tumpukan dari $a\beta Z$ menjadi $\beta Z$. Bentuk kalimat tidak berubah: $ua\beta$ sama sebelum dan sesudah pencocokan.

Jika menerima, input habis dan tumpukan tinggal $Z$, jadi derivasi grammar berakhir pada kata input $w$.

Arah sebaliknya, jika grammar membangkitkan $w$, pilih derivasi paling kiri yang sesuai. Ketika puncak variabel, ambil produksi berikutnya; ketika puncak terminal, cocokkan dengan simbol input berikutnya. Derivasi paling kiri memastikan penggantian dilakukan setelah terminal paling depan yang sudah ditetapkan diproses. Akhirnya seluruh input dan simbol tumpukan cocok, sehingga mencapai penerima.

Maka $L(P)=L(G)$.

### Contoh jejak grammar

Untuk $S\to aSb\mid\varepsilon$ dan input $ab$:

```math
(q_0,ab,Z)\vdash(p,ab,SZ)
\vdash(p,ab,aSbZ)\vdash(p,b,SbZ)
```

```math
\vdash(p,b,bZ)\vdash(p,\varepsilon,Z)
\vdash(f,\varepsilon,Z).
```

Transisi pertama memasukkan awal grammar, kedua memilih produksi pembungkus, ketiga mencocokkan $a$, keempat memilih epsilon, kelima mencocokkan $b$, dan terakhir pindah penerima.

### Menyamakan mode penerimaan

Untuk pembuktian arah balik, lebih nyaman memakai penerimaan tumpukan kosong.

**Dari keadaan akhir ke tumpukan kosong.** Ambil PDA lama yang awal tumpukannya $Z_0$. Tambah simbol dasar baru $\bot$ yang tidak dikenal oleh mesin lama dan keadaan awal segar $s$. Mulai dengan $\bot$, gunakan transisi epsilon menggantinya dengan $Z_0\bot$ lalu pindah ke awal lama. Seluruh transisi lama mempertahankan jalur aslinya di atas $\bot$.

Dari setiap keadaan penerima lama, mesin boleh memilih epsilon masuk keadaan khusus pembersih. Di keadaan pembersih, hanya ada transisi epsilon yang mem-pop setiap puncak, termasuk $\bot$. Penerimaan baru terjadi apabila seluruh input sudah habis dan tumpukan kosong.

Jika mesin lama menerima, pilih pembersihan setelahnya. Sebaliknya, untuk mengosongkan $\bot$, lintasan baru harus masuk pembersih melalui penerima lama; karena pembersih tidak mengonsumsi input, masukan harus sudah habis saat berpindah. Maka lintasan lama menerima.

Penanda $\bot$ mencegah mesin baru menerima terlalu dini jika mesin lama mengosongkan tumpukan tanpa berada pada penerima.

**Dari tumpukan kosong ke keadaan akhir.** Tambahkan penanda $\bot$ baru di bawah tumpukan lama seperti sebelumnya. Jalankan semua transisi lama pada simbol lama saja. Ketika penanda baru muncul (tumpukan lama kosong), tambahkan transisi epsilon menuju keadaan penerima segar. Tidak ada transisi keluar dari penerima itu. Maka penerimaan keadaan akhir tepat terjadi ketika mesin lama mengosongkan tumpukan dengan input habis.

Kita menggunakan PDA nondeterministik. Untuk variasi deterministik dengan konvensi tanda akhir yang berbeda, ekuivalensi mode penerimaan memerlukan perhatian khusus; jangan mengklaim hasil itu tanpa memeriksa definisinya.

### Normalisasi transisi tumpukan

Kita boleh membatasi penggantian puncak $A$ menjadi kata $\beta$ dengan panjang paling banyak dua, melalui keadaan bantu baru yang tidak digunakan transisi asli.

Jika panjang $\beta=k\ge3$ dan $\beta=B_1\cdots B_k$, lakukan transisi pertama yang mengonsumsi simbol input lama (atau epsilon) dan mengganti $A$ dengan $B_{k-1}B_k$. Di keadaan bantu, tambahkan $B_{k-2}$ di atas puncak $B_{k-1}$ dengan pengganti $B_{k-2}B_{k-1}$; kemudian tambahkan simbol sebelumnya sampai $B_1$. Semua langkah bantu mengonsumsi epsilon; langkah terakhir pindah ke tujuan asli.

Karena tiap keadaan bantu memiliki hanya transisi lanjutan yang diperlukan dan nama segar khusus aturan, rangkaian tersebut tidak dapat menyimpang ke perilaku lama di tengah penggantian. Satu transisi lama diganti rangkaian yang berefek sama pada input, keadaan akhir dan isi tumpukan.

Setelah normalisasi, setiap transisi memakai panjang pengganti 0,1, atau 2. Model yang menggunakan pengganti panjang lebih besar juga dapat dikonversi langsung; normalisasi membuat jumlah variabel dan aturan grammar lebih sederhana untuk dipahami.

### Arah kedua: dari PDA ke CFG

Kita sekarang membuktikan arah PDA→CFG, yang pada slide MIT Lecture 4 dinyatakan tanpa pembuktian.

Ambil PDA yang menerima dengan tumpukan kosong dan telah dinormalisasi seperti di atas. Awal $(s,w,Z_0)$, dan penerimaan pada konfigurasi dengan input epsilon serta tumpukan kosong.

Untuk setiap $p,q\in Q$ dan $A\in\Gamma$, definisikan variabel grammar

```math
[p,A,q].
```

**Makna variabel:** membangkitkan semua kata yang dapat dikonsumsi oleh segmen lintasan yang mulai pada keadaan $p$ dengan simbol $A$ di puncak, menghapus seluruh tumpukan tambahan keturunan $A$ dan berakhir pada keadaan $q$, sambil tidak mengubah atau menyentuh bagian tumpukan di bawah $A$.

Secara formal, segmen dari tumpukan $A\gamma$ menuju $\gamma$ harus menjaga $\gamma$ sebagai sufiks tetap, dan sebelum langkah terakhir, selalu memiliki setidaknya satu simbol di atas $\gamma$. Artinya $\gamma$ pertama kali tersingkap pada akhir segmen. Kita menyebutnya segmen pop terlindung.

Segmen demikian tidak bergantung pada isi $\gamma$, karena setiap transisi sebelum akhir hanya mengamati puncak di atas $\gamma$. Jadi kita cukup mempelajari segmen yang mengeluarkan satu simbol dasar relatif.

Simbol awal grammar $S_G$ memiliki produksi

```math
S_G\to [s,Z_0,q]\qquad(q\in Q).
```

Kita izinkan setiap keadaan akhir karena mode penerimaan tumpukan kosong tidak menentukan keadaan khusus.

Sekarang buat aturan berdasarkan transisi mesin. Jika transisi mengonsumsi $a\in\Sigma\cup\{\varepsilon\}$, perhatikan bahwa $a$ pada ruas kanan grammar berarti terminal $a$ atau kata kosong.

**Kasus 0: pop tanpa pengganti.** Bila $(r,\varepsilon)\in\delta(p,a,A)$, tambah

```math
[p,A,r]\to a.
```

Satu langkah langsung menghapus $A$ dan berakhir di $r$; konsumsi $a$.

**Kasus 1: ganti dengan satu simbol.** Bila $(r,B)\in\delta(p,a,A)$, tambah bagi setiap $q\in Q$,

```math
[p,A,q]\to a[r,B,q].
```

Sesudah konsumsi awal $a$, tugas yang tersisa ialah menghapus $B$ melalui segmen terlindung dari $r$ ke $q$.

**Kasus 2: ganti dengan dua simbol.** Bila $(r,BC)\in\delta(p,a,A)$, tambah untuk setiap $u,q\in Q$,

```math
[p,A,q]\to a[r,B,u][u,C,q].
```

Karena puncak kiri, seluruh keturunan $B$ harus dihapus sebelum mesin pertama kali mencapai $C$. Keadaan pada titik pemisah ini adalah suatu $u$. Setelah itu segmen kedua menghapus $C$, berakhir pada $q$.

Semua produksi sah sebagai CFG karena ruas kiri satu variabel. Jumlah variabel paling banyak $|Q|^2|\Gamma|+1$ dan jumlah produksi berhingga.

Jika PDA menggunakan pengganti $B_1\cdots B_k$ lebih panjang, pola yang sama memberi $k$ variabel dengan pilihan semua keadaan perantara. Namun kita sudah menormalisasi agar cukup tiga kasus.

### Bukti kebenaran dua arah

**Arah grammar ke mesin.** Buktikan dengan induksi pada tinggi pohon parse variabel $[p,A,q]$.

- Jika menggunakan aturan kasus 0, satu transisi nyata menghapus $A$ dan mengonsumsi tepat $a$.
- Jika kasus 1, jalankan transisi awal yang mengganti $A$ dengan $B$, lalu gunakan segmen mesin yang dijamin oleh hipotesis induksi untuk variabel $[r,B,q]$. Sufiks bawah tetap terlindung.
- Jika kasus 2, transisi awal mengganti $A$ dengan $BC$. Hipotesis induksi pada $[r,B,u]$ menghapus $B$ beserta keturunannya dengan $C\gamma$ sebagai sufiks terlindung. Hipotesis pada $[u,C,q]$ menghapus $C$ dengan $\gamma$ sebagai sufiks. Gabungan mengonsumsi tepat concatenation kata terminal pada produksi.

Maka setiap kata yang dibangkitkan variabel memberikan segmen pop terlindung yang sesuai.

**Arah mesin ke grammar.** Buktikan dengan induksi jumlah transisi pada segmen pop terlindung yang berhingga.

Lihat transisi pertama. Ia mengonsumsi $a$ (atau epsilon) dan mengganti $A$ dengan pengganti panjang 0,1,2.

- Panjang nol: karena sufiks $\gamma$ baru tersingkap, segmen harus selesai pada langkah ini (syarat pertama kali tersingkap). Keadaan tujuan adalah $q$. Produksi kasus 0 membangkitkan $a$.
- Panjang satu $B$: sisa segmen merupakan segmen pop terlindung untuk $B$ dari keadaan $r$ ke $q$, dengan lebih sedikit transisi. Induksi memberi derivasi variabel $[r,B,q]$.
- Panjang dua $BC$: sebelum menghapus seluruh pengganti, mesin harus mencapai konfigurasi dengan puncak $C$ untuk pertama kalinya; selama $B$ dan keturunannya masih ada, bagian $C\gamma$ tidak dapat disentuh. Ambil $u$ keadaan pada titik pertama $C\gamma$ tersingkap. Bagian awal sisa segmen menghapus $B$ terlindung, bagian berikut menghapus $C$ terlindung. Keduanya lebih pendek dari segmen asli. Induksi memberi dua derivasi variabel, lalu produksi kasus 2 menggabungkannya.

Untuk simbol awal mesin, lintasan yang mengonsumsi seluruh input dan mengosongkan tumpukan merupakan segmen pop terlindung dari $Z_0$ dengan sufiks kosong: setelah tumpukan kosong, tidak ada transisi pada model top-replacement. Jadi pertama kali kosong adalah akhir lintasan menerima.

Variabel awal grammar memilih keadaan akhir $q$ yang sesuai. Kedua arah membuktikan $L(G)=L(P)$.

### Contoh aturan dari mesin

Jika PDA memiliki dua transisi

```math
(p,a,X)\mapsto(p,XX),\qquad
(p,b,X)\mapsto(p,\varepsilon),
```

grammar untuk satu variabel $[p,X,p]$ memperoleh

```math
[p,X,p]\to a[p,X,p][p,X,p]\mid b.
```

Perhatikan makna: membaca $a$ membuat satu simbol tumpukan menjadi dua, sehingga kemudian diperlukan dua segmen pop. Membaca $b$ menghapus satu simbol langsung.

Sebuah derivasi $[p,X,p]\Rightarrow a[p,X,p][p,X,p]\Rightarrow ab[p,X,p]\Rightarrow abb$ mencocokkan lintasan mulai dengan satu $X$, membaca $a$ menjadi dua $X$, lalu dua $b$ mengosongkan tumpukan.

Ini contoh lokal pola aturan, bukan otomatis seluruh grammar suatu PDA yang memiliki transisi tambahan.

### Kesimpulan dua representasi

Kelas bahasa yang dibangkitkan CFG sama persis dengan kelas bahasa yang dikenali PDA nondeterministik.

CFG nyaman untuk menjelaskan struktur hierarkis dan membuktikan keanggotaan melalui pohon. PDA nyaman untuk menjelaskan bagaimana masukan diproses dengan tumpukan.

Kesetaraan ini tidak berarti semua grammar mempunyai parser deterministik tanpa pilihan atau pencarian; PDA yang digunakan dalam bukti adalah nondeterministik.

## PCO05.07 — Sifat ketertutupan bahasa bebas konteks

### Union, concatenation, star melalui grammar

Jika $L_1,L_2$ CFL, pilih grammar $G_1,G_2$ dengan simbol awal $S_1,S_2$. Beri nama ulang variabel agar dua himpunan variabel saling lepas, dan pilih simbol awal baru $S$.

**Union:** tambahkan $S\to S_1\mid S_2$. Derivasi memilih satu grammar lalu hanya memakai aturannya. Bahasa $L_1\cup L_2$.

**Konkatenasi:** tambahkan $S\to S_1S_2$. Setiap pohon hasil memiliki subpohon pertama kata dalam $L_1$, subpohon kedua kata dalam $L_2$; yield menggabungkan kedua kata. Sebaliknya kedua pohon yang menghasilkan $u,v$ dapat ditempelkan di bawah akar baru. Bahasa $L_1L_2$.

**Star:** dari grammar $G_1$, tambah $S\to S_1S\mid\varepsilon$ dengan $S$ baru. Setiap derivasi terminal memakai sejumlah berhingga pembungkus, lalu epsilon. Yield merupakan gabungan sejumlah kata dari $L_1$. Sebaliknya untuk setiap faktor, gunakan pohon grammar lama, lalu tutup rantai setelah faktor terakhir. Bahasa $L_1^*$.

Produksi lama dipertahankan. Jika $L_1$ memuat epsilon, beberapa faktor dapat kosong, tetapi jumlah faktor pada derivasi berhingga tetap berhingga.

### Irisan CFL dengan bahasa reguler

Jika $L$ CFL dan $R$ reguler, maka $L\cap R$ CFL.

Buktikan melalui produk PDA dengan DFA. Ambil PDA $P$ bagi $L$ dan DFA $D=(Q_D,\Sigma,\delta_D,s_D,F_D)$ bagi $R$, dengan alfabet sama (perluas alfabet secara eksplisit jika berbeda).

Mesin baru menggunakan keadaan pasangan $(p,d)$, tumpukan sama dengan PDA.

- Ketika PDA mengonsumsi simbol $a$, keduanya bergerak: PDA mengikuti transisinya, DFA ke $\delta_D(d,a)$.
- Ketika PDA mengambil epsilon, komponen DFA tetap $d$ karena tidak ada input yang dibaca.
- Keadaan awal pasangan awal kedua mesin, dan penerima pasangan yang kedua komponennya menerima.

Gunakan mode penerimaan keadaan akhir pada PDA agar aturan pasangan sederhana; seluruh input harus habis.

Invariant: setelah sebuah lintasan mesin produk mengonsumsi prefiks $u$, komponen PDA dan tumpukannya mengikuti tepat salah satu lintasan PDA asli dengan konsumsi $u$, sedangkan komponen DFA tepat $\delta_D^*(s_D,u)$.

Basis dan langkah mengikuti definisi, termasuk epsilon yang tidak mengubah DFA. Maka produk menerima tepat ketika terdapat lintasan PDA menerima dan DFA menerima kata sama. Jadi bahasa irisan dikenali PDA, dan melalui kesetaraan tadi merupakan CFL.

### Mengapa dua CFL tidak selalu dapat diiriskan?

Dalam produk PDA–DFA, hanya satu tumpukan diperlukan karena DFA tidak memiliki tumpukan. Jika kedua mesin memiliki tumpukan, simulasi langsung menggunakan dua tumpukan. Model hasil bukan lagi PDA satu tumpukan yang sama.

Itu hanya alasan konstruksi tidak langsung berlaku, belum membuktikan nonclosure. Bukti negatif memerlukan contoh dan hasil ketidak-CFL.

Definisikan

```math
L_1=\{a^nb^nc^m:n,m\ge0\},\qquad
L_2=\{a^mb^nc^n:n,m\ge0\}.
```

$L_1$ CFL sebab mempunyai grammar $S\to TC$, $T\to aTb\mid\varepsilon$, $C\to cC\mid\varepsilon$. $L_2$ CFL sebab grammar $S\to AT$, $A\to aA\mid\varepsilon$, $T\to bTc\mid\varepsilon$.

Irisannya adalah $\{a^nb^nc^n:n\ge0\}$. Kita akan membuktikan pada unit sesudah ini bahwa bahasa tiga blok sama panjang tidak CFL. Maka kelas CFL tidak tertutup terhadap irisan dua bahasa bebas konteks.

### Komplemen dan selisih

Jika kelas CFL tertutup terhadap komplemen (atas alfabet bersama tetap), dan sudah diketahui tertutup terhadap union, maka oleh De Morgan kelas itu akan tertutup terhadap irisan:

```math
L_1\cap L_2=\overline{\overline{L_1}\cup\overline{L_2}}.
```

Kontradiksi dengan contoh sebelumnya setelah bukti non-CFL selesai. Jadi CFL tidak tertutup terhadap komplemen secara umum.

Selisih dua CFL juga tidak selalu CFL, sebab $\Sigma^*$ reguler (jadi CFL). Jika selisih semua CFL tertutup, maka $\Sigma^*\setminus L$ merupakan CFL untuk setiap CFL $L$, bertentangan dengan nonclosure komplemen.

Tetapi selisih CFL dengan bahasa reguler **selalu** CFL:

```math
L\setminus R=L\cap\overline R.
```

Komplemen bahasa reguler tetap reguler, kemudian gunakan closure irisan CFL dengan reguler.

Urutan penting: $R\setminus L$ tidak otomatis CFL, walaupun $R$ reguler. Ambil $R=\Sigma^*$; hasilnya komplemen CFL, yang tidak tertutup.

## PCO05.08 — Lemma pemompaan CFL dan batas pengenal

### Dua bagian yang dipompa

Pada bahasa reguler, pumping lemma muncul dari pengulangan keadaan pada satu lintasan berhingga. Pada CFL, pengulangan muncul pada rantai variabel dalam pohon parse.

Lemma pemompaan CFL:

Jika $L$ CFL, ada bilangan bulat $p\ge1$ sehingga untuk setiap $w\in L$ dengan $|w|\ge p$, terdapat lima kata $u,v,x,y,z$ dengan

```math
w=uvxyz,\qquad |vxy|\le p,\qquad |vy|\ge1,
```

```math
uv^ixy^iz\in L\qquad\text{untuk setiap }i\ge0.
```

Bagian $v$ dan $y$ dipompa bersama dengan jumlah pengulangan sama. Salah satu boleh kosong, tetapi keduanya tidak boleh kosong bersamaan.

Syarat panjang membatasi bagian yang memuat kedua potongan pompa dan bagian tengah $x$.

### Pembuktian dari pohon parse CNF

Jika $L$ CFL, pilih grammar CNF dengan $m\ge1$ variabel (termasuk awal baru), sebagaimana dibuktikan sebelumnya. Ambil $p=2^m$.

Untuk kata $w$ panjang $\ge p$, kata nonkosong memiliki pohon parse CNF. Pada bagian variabel, pohon biner penuh dengan setiap daun variabel menghasilkan satu terminal. Jika semua jalur akar–daun memiliki paling banyak $m$ simpul variabel, maka jumlah daun paling banyak $2^{m-1}$ (induksi tinggi pohon biner). Ini kurang dari $p$. Kontradiksi.

Maka ada jalur dengan setidaknya $m+1$ simpul variabel. Pilih jalur akar–daun terpanjang dan ambil $m+1$ simpul variabel paling bawah. Karena hanya ada $m$ jenis variabel, dua simpul di antaranya punya label sama, katakan $A$ pada posisi lebih atas dan lebih bawah.

Pohon bagian bawah $A$ menghasilkan substring $x$. Pohon bagian atas $A$ memiliki pohon bawah di satu bagian, dan seluruh daun di sebelah kiri/kanan bagian bawah masing-masing menghasilkan $v,y$. Maka bagian atas menghasilkan $vxy$.

Seluruh kata asli mempunyai bentuk $uvxyz$, dengan $u,z$ berasal dari bagian luar subpohon atas.

Secara derivasi kita memiliki

```math
S_0\Rightarrow^*uAz,\qquad
A\Rightarrow^*vAy,\qquad A\Rightarrow^*x.
```

Derivasi ini dapat diperoleh dengan mengembangkan semua simpul relevan kecuali kemunculan $A$ yang ditandai.

**Syarat panjang.** Simpul atas berada di antara $m+1$ simpul paling bawah dari jalur terpanjang. Tinggi subpohonnya (dalam jumlah simpul variabel hingga daun) paling banyak $m+1$: jika ada jalur lebih panjang dari simpul itu ke daun, kita bisa membuat jalur akar–daun awal lebih panjang, kontradiksi. Jadi jumlah terminal yang dihasilkan subpohon atas paling banyak $2^m=p$, yaitu $|vxy|\le p$.

**Syarat nonkosong.** Simpul $A$ bawah adalah keturunan sejati simpul $A$ atas. Di sepanjang jalur menuju bawah ada paling sedikit satu percabangan biner dengan anak saudara di luar jalur. Subpohon anak ini menghasilkan setidaknya satu terminal karena CNF kata nonkosong tidak memiliki epsilon internal. Terminal tersebut berada di $v$ atau $y$. Maka $|vy|\ge1$.

Karena kedua simpul berlabel variabel sama, kita dapat mengganti subpohon atas dengan bawah (nol pompa), atau mengulang struktur dari $A$ atas ke $A$ bawah sebanyak apa pun, lalu menutup dengan derivasi $A\Rightarrow^*x$. Secara formal,

```math
S_0\Rightarrow^*uAz
\Rightarrow^*uv^iAy^iz
\Rightarrow^*uv^ixy^iz.
```

Berlaku untuk semua $i\ge0$. Lemma terbukti.

### Urutan kuantor untuk bukti negatif

Untuk menunjukkan bahasa tidak CFL melalui pumping, lakukan negasi dengan benar:

- Untuk setiap calon panjang pemompaan $p\ge1$, pilih kata $w$ dalam bahasa dengan panjang minimal $p$.
- Untuk setiap pemisahan $w=uvxyz$ yang memenuhi $|vxy|\le p$ dan $|vy|\ge1$,
- temukan $i\ge0$ sehingga kata hasil $uv^ixy^iz$ berada di luar bahasa.

Tidak cukup memilih salah satu pemisahan yang buruk. Lemma hanya menjamin adanya satu pemisahan baik.

### Contoh 1: tiga blok sama panjang

```math
L=\{a^nb^nc^n:n\ge0\}.
```

Andaikan $L$ CFL, dengan panjang pemompaan $p$. Pilih $w=a^pb^pc^p$.

Setiap substring $vxy$ panjangnya paling besar $p$. Substring seperti itu tidak dapat memuat huruf $a$ dan $c$ sekaligus: untuk memuat kedua jenis itu, ia harus melintasi seluruh blok $b$ sepanjang $p$, ditambah minimal satu $a$ dan satu $c$, sehingga panjang minimal $p+2$.

Maka sedikitnya satu jenis huruf tidak terdapat dalam $vxy$, dan penghapusan $v,y$ tidak mengubah jumlah jenis itu, tetap $p$.

Karena $|vy|\ge1$, penghapusan mengurangi jumlah setidaknya satu jenis huruf lain. Ambil $i=0$.

Kata hasil tidak memiliki tiga jumlah yang sama. Jadi bukan anggota $L$, terlepas dari apakah urutan bloknya masih terjaga.

Ini berlaku untuk semua pemisahan sah. Kontradiksi. Maka $L$ tidak bebas konteks.

Hasil ini menyelesaikan bukti nonclosure irisan dua CFL, komplemen, dan selisih umum dari unit sebelumnya.

### Contoh 2: pengulangan kata yang sama

Bahasa penyalinan

```math
C=\{ww:w\in\{0,1\}^*\}
```

tidak CFL. Kita bantu dengan irisan bahasa reguler $R=0^*1^*0^*1^*$, tetapi lebih nyaman menuntut blok nonkosong:

```math
R=00^*11^*00^*11^*.
```

Maka $C\cap R=\{0^i1^j0^i1^j:i,j\ge1\}$. Mengapa? Untuk kata dalam $R$ terdapat tepat empat blok nonkosong bergantian mulai nol berakhir satu. Jika kata merupakan $ww$, setiap salinan mulai nol dan berakhir satu (karena huruf awal/akhir masing-masing salinan sama dengan kata penuh). Batas antar salinan adalah transisi satu ke nol, sehingga jumlah blok penuh dua kali jumlah blok $w$. Empat blok penuh berarti $w$ tepat dua blok, $0^i1^j$.

Andaikan $C$ CFL. Ketertutupan irisan CFL dengan reguler menunjukkan $C\cap R$ CFL. Ambil $p$ panjang pumping bagi irisan tersebut, dan kata

```math
s=0^p1^p0^p1^p.
```

Setiap $vxy$ panjang $\le p$ hanya dapat menyentuh paling banyak dua blok bertetangga: menyentuh blok yang terpisah oleh satu blok penuh memerlukan panjang minimal $p+2$.

Pompa nol kali. Jika salah satu blok hilang, kata hasil tidak lagi di $R$ dengan empat blok nonkosong. Jika keempat blok tetap ada, paling sedikit satu blok yang tersentuh berkurang karena $|vy|\ge1$. Blok pasangan yang seharusnya sama panjang berada dua blok jauhnya, jadi tidak tersentuh dan tetap panjang $p$. Kesamaan dua salinan rusak.

Jadi untuk setiap pemisahan sah, hasil bukan anggota irisan. Kontradiksi, sehingga $C$ tidak CFL.

Perhatikan perbedaan dengan palindrom $\{ww^R\}$ yang dapat dikenali satu tumpukan. Tumpukan mengeluarkan simbol dalam urutan terbalik, sehingga cocok untuk pencocokan terbalik; kemampuan ini tidak otomatis menyediakan penyalinan urutan yang sama.

### Contoh 3: palindrom dan pumping bukan kebalikan

Bahasa palindrom sudah memiliki CFG dan PDA. Jika kita mencoba satu pemisahan sembarang yang merusak palindrom ketika dipompa, itu tidak membantah bahwa palindrom CFL; lemma hanya menjamin ada beberapa pemisahan baik.

Untuk bahasa yang gagal pumping, kita dapat menyimpulkan tidak CFL. Jika sebuah bahasa memenuhi sifat pumping, kita tidak otomatis memiliki grammar atau PDA yang mengenalinya. Teorema yang dibuktikan hanya implikasi CFL menuju sifat pumping; kebalikannya tidak boleh digunakan tanpa teorema tersendiri.

### Kesimpulan hirarki model

Kelas bahasa reguler merupakan bagian sejati dari CFL. DFA/NFA setara dalam daya pengenalan bahasa reguler, CFG/PDA nondeterministik setara dalam daya pengenalan CFL, dan contoh tiga blok sama panjang menunjukkan ada bahasa di luar CFL.

Pada bagian berikut, kita akan mempelajari model komputasi dengan memori yang dapat dibaca dan ditulis lebih fleksibel, yaitu mesin Turing. Hasil ketidak-CFL tidak berarti bahasa tersebut tidak dapat diputuskan oleh algoritma apa pun; misalnya tiga blok sama panjang mudah diputuskan jika kita memiliki ruang penyimpanan yang memadai.

**Peta sumber.** Lecture 4 hlm. 6–7 mendefinisikan PDA dan operasi tumpukan; hlm. 8–10 mengonstruksi CFG→PDA dan menyatakan kesetaraan. Arah balik dengan variabel segmen pop terlindung dibuktikan mandiri. Lecture 5 hlm. 2 menjelaskan closure CFL serta produk dengan regular; hlm. 3–7 membuktikan pumping lemma dan aplikasi tiga blok/penyalinan. Semua pembuktian memakai konvensi tumpukan, domain, serta kuantor yang dinyatakan eksplisit.

## Latihan bertahap

### A — Tumpukan dan PDA (1–12)

1. Dengan puncak tumpukan di kiri, isi $ABZ$. Jika $A$ diganti $XY$, tulis isi baru.
2. Jika isi $XYZ$ dan $X$ di-pop tanpa pengganti, tulis isi baru.
3. Jelaskan perbedaan simbol epsilon pada transisi input dan simbol epsilon pada kata pengganti tumpukan.
4. Pada aturan $(p,a,X)\mapsto(q,YX)$, tulis konfigurasi sesudahnya jika konfigurasi awal $(p,abb,XZ)$.
5. Apakah suatu konfigurasi dengan keadaan penerima tetapi masih ada input tersisa otomatis menerima? Jelaskan.
6. Pada PDA $a^nb^n$ dalam pelajaran, tulis jejak untuk $ab$.
7. Pada mesin yang sama, apakah $aabbb$ diterima? Jelaskan dengan invariant.
8. Rancang PDA untuk bahasa $\{a^nb^{2n}:n\ge0\}$ dengan penghitung tumpukan.
9. Rancang PDA untuk kurung $l,r$ seimbang, lalu jelaskan mengapa kata $rl$ gagal.
10. Untuk dua jenis kurung, mengapa mencatat hanya jumlah pembuka tidak cukup?
11. Pada PDA palindrom genap, jelaskan satu lintasan menerima input $0110$.
12. Apakah cabang yang berputar epsilon selamanya membuat NFA/PDA otomatis menolak seluruh kata? Jelaskan.

### B — Kesetaraan CFG–PDA (13–26)

13. Untuk grammar $S\to aS\mid b$, jelaskan aturan mesin yang meniru derivasi paling kiri.
14. Tulis jejak konfigurasi pendek mesin soal 13 untuk $aab$.
15. Untuk grammar $S\to\varepsilon\mid AB$, $A\to a$, $B\to b$, bagaimana PDA menerima kata kosong dan $ab$?
16. Mengapa memasukkan ruas kanan produksi ke tumpukan harus memperhatikan urutan puncak?
17. Nyatakan invariant CFG→PDA untuk prefiks telah dibaca $u$ dan isi tumpukan $\alpha Z$.
18. Mengapa simbol dasar segar penting dalam konversi dari penerimaan keadaan akhir ke tumpukan kosong?
19. Jelaskan bagaimana pembersih tumpukan tidak menyebabkan penerimaan input yang belum habis.
20. Normalisasikan aturan $(p,a,A)\mapsto(q,BCD)$ menjadi dua aturan penggantian panjang paling banyak dua, menggunakan keadaan segar.
21. Berikan produksi CFG untuk transisi $(r,\varepsilon)\in\delta(p,a,A)$ dalam konstruksi PDA→CFG.
22. Berikan produksi CFG umum untuk transisi $(r,B)\in\delta(p,a,A)$.
23. Berikan produksi CFG umum untuk transisi $(r,BC)\in\delta(p,\varepsilon,A)$.
24. Mengapa variabel $[p,A,q]$ perlu menyimpan dua keadaan dan satu simbol tumpukan?
25. Untuk PDA satu keadaan $p$, awal tumpukan $X$, menerima kosong, aturan $(p,a,X)\mapsto(p,XX)$ dan $(p,b,X)\mapsto(p,\varepsilon)$, berikan grammar hasil.
26. Untuk mesin soal 25, apakah $aabbb$ diterima? Berikan lintasan dan derivasi grammar.

### C — Ketertutupan (27–38)

27. Buat grammar union dari $L_1=\{a^nb^n:n\ge0\}$ dan $L_2=\{c^n:n\ge0\}$.
28. Buat grammar concatenation dari $L_1,L_2$ soal 27.
29. Buat grammar untuk $\{ab\}^*$ menggunakan aturan awal star.
30. Mengapa himpunan variabel dari dua grammar perlu dibuat saling lepas sebelum union atau concat?
31. Jika $L$ CFL dan $R$ reguler, jelaskan transisi DFA saat PDA mengambil epsilon dalam produk.
32. Pada produk PDA–DFA, nyatakan syarat penerima jika keduanya memakai mode keadaan akhir.
33. Gunakan closure CFL dengan reguler untuk menyimpulkan apakah $\{a^nb^n:n\ge0\}\cap a^*b^*$ CFL.
34. Apakah irisan dua CFL selalu CFL? Tulis dua bahasa saksi dan irisan mereka.
35. Buktikan nonclosure komplemen CFL dari nonclosure irisan dan closure union.
36. Jika $L$ CFL dan $R$ reguler, buktikan $L\setminus R$ CFL.
37. Mengapa argumen pada soal 36 tidak otomatis membuktikan $R\setminus L$ CFL?
38. Jelaskan perbedaan antara alasan produk dua PDA membutuhkan dua tumpukan dan bukti nonclosure irisan.

### D — Pumping lemma CFL (39–50)

39. Nyatakan pumping lemma CFL dan urutan kuantornya.
40. Mengapa $v$ dan $y$ tidak wajib masing-masing nonkosong pada lemma CFL?
41. Pada CNF dengan lima variabel, berapa $p$ yang dipilih oleh pembuktian umum bab ini?
42. Buktikan bahwa pada pohon biner penuh dengan setiap jalur memiliki paling banyak $m$ simpul variabel, banyak daun paling banyak $2^{m-1}$.
43. Mengapa pengulangan variabel pada jalur pohon parse memungkinkan memompa dua bagian sekaligus?
44. Buktikan $\{0^n1^n2^n:n\ge0\}$ bukan CFL.
45. Untuk kata saksi $a^4b^4c^4$ dan $p=4$, apakah substring $vxy$ sah dapat memuat huruf $a$ dan $c$? Jelaskan.
46. Buktikan bahasa $\{a^nb^{2n}c^n:n\ge0\}$ bukan CFL.
47. Mengapa satu pemisahan buruk untuk satu kata tidak cukup membuktikan bahasa bukan CFL?
48. Tunjukkan $\{a^nb^nc^n:n\ge0\}$ dapat diperoleh sebagai irisan dua CFL, lalu jelaskan implikasinya.
49. Mengapa dalam pembuktian copy language, batas antara dua salinan $w$ pada $ww\in 0^+1^+0^+1^+$ pasti transisi satu ke nol?
50. Jelaskan mengapa bahasa tidak CFL belum tentu tidak dapat diputuskan oleh mesin yang lebih kuat.

## Pembahasan latihan

### A

1. Isi baru $XYBZ$; penggantian terjadi hanya pada puncak $A$, lalu urutan sufiks $BZ$ tetap.
2. Isi baru $YZ$.
3. Input epsilon berarti tidak mengonsumsi simbol input. Pengganti epsilon berarti setelah pop puncak, tidak ada simbol baru yang dipush. Kedua pilihan independen: dapat membaca input sambil pop, dapat epsilon sambil pop, dan sebagainya.
4. Konsumsi $a$ dari input $abb$, sehingga input sisa $bb$. Ganti $X$ dengan $YX$ di atas $Z$. Tujuan $q$. Hasil $(q,bb,YXZ)$.
5. Tidak. Penerimaan keadaan akhir mengharuskan lintasan berhingga berakhir di penerima setelah semua input dikonsumsi. Jika input tersisa dan tidak tersedia lintasan lanjutan yang menerima, kata ditolak.
6. $(p,ab,Z)\vdash(p,b,XZ)\vdash(q,b,XZ)\vdash(q,\varepsilon,Z)\vdash(f,\varepsilon,Z)$.
7. Tidak. Setelah dua $a$ ada dua $X$. Dua $b$ mem-pop keduanya, tetapi $b$ ketiga tidak dapat dibaca dari puncak $Z$. Jika mesin berpindah ke penerima, input belum habis. Tidak ada lintasan menerima.
8. Fase awal: pada setiap $a$ push dua $X$ (di atas puncak $A$, ganti menjadi $XXA$). Boleh berpindah epsilon ke fase kedua. Pada setiap $b$ pop satu $X$. Terima dari fase kedua hanya ketika penanda dasar terlihat dan seluruh input habis. Maka persis dua $b$ diperlukan per $a$. Jika memakai panjang pengganti maksimum dua, bagi push dua menjadi langkah bantu.
9. Fase kerja push $X$ pada $l$. Pop satu $X$ pada $r$ jika puncak $X$. Pindah menerima epsilon bila puncak $Z$ setelah input habis. Kata $rl$ diawali $r$ tetapi puncak masih $Z$, sehingga pop yang diperlukan tidak tersedia.
10. Kata $l_1l_2r_1r_2$ mempunyai dua pembuka, dua penutup, saldo tidak pernah negatif, tetapi pasangan tersusun silang. Tumpukan jenis pembuka mempunyai $X_2$ di atas ketika $r_1$ dibaca; pencocokan salah dan harus ditolak.
11. Pada fase push, baca $0$ lalu $1$, tumpukan $10Z$. Tebak tengah dengan perpindahan epsilon. Pada fase pop, baca $1$ dan pop $1$, lalu $0$ dan pop $0$. Input habis, penanda $Z$ terlihat, terima.
12. Tidak. Penerimaan nondeterministik meminta adanya satu lintasan menerima berhingga. Cabang yang tidak selesai tidak meniadakan cabang menerima lain. Jika tidak ada cabang menerima, kata ditolak secara definisi (secara teori bahasa), walaupun pencarian naif tidak selalu menemukan keputusan.

### B

13. Inisialisasi $S$ di atas dasar. Jika puncak $S$, boleh mengganti dengan $aS$ atau $b$ melalui epsilon. Jika puncak terminal $a$ atau $b$, konsumsi terminal itu dari input lalu pop. Ketika tumpukan tinggal dasar, boleh menuju penerima; input harus habis.
14. $(s,aab,Z)\vdash(p,aab,SZ)\vdash(p,aab,aSZ)\vdash(p,ab,SZ)\vdash(p,ab,aSZ)\vdash(p,b,SZ)\vdash(p,b,bZ)\vdash(p,\varepsilon,Z)\vdash(f,\varepsilon,Z)$.
15. Untuk epsilon, inisialisasi $SZ$, pilih $S\to\varepsilon$, dasar terlihat, menuju penerima. Untuk $ab$, ganti $S$ dengan $AB$, ganti puncak $A$ dengan $a$, cocokkan $a$, ganti $B$ dengan $b$, cocokkan $b$, lalu terima.
16. Derivasi paling kiri harus memproses simbol pertama ruas kanan terlebih dahulu. Dengan puncak kiri, ruas kanan $ABC$ harus berada sebagai $ABC$ di tumpukan. Jika push satu per satu, masukkan $C,B,A$ secara berurutan; terakhir $A$ menjadi puncak. Memasukkan $A,B,C$ justru membalikkan urutan.
17. Grammar dapat diderivasi dari simbol awal ke $u\alpha$; $u$ adalah terminal yang sudah dicocokkan dengan prefiks input, $\alpha$ adalah bagian bentuk kalimat yang belum diproses. Saat memperluas puncak variabel, invariant mengikuti produksi paling kiri; saat mencocokkan terminal, hanya batas antara $u$ dan $\alpha$ bergeser.
18. Jika mesin lama dapat mengosongkan tumpukan sebelum memasuki penerima, mesin baru tanpa penanda dapat keliru menerima pada mode tumpukan kosong. Penanda segar tidak dapat dipop oleh transisi lama, hanya oleh keadaan pembersih yang dapat dimasuki dari penerima lama.
19. Pembersih hanya mengambil transisi epsilon, sehingga sisa input tidak berubah. Jika input belum habis ketika masuk, setelah tumpukan kosong input tetap tersisa; syarat penerimaan kosong tidak terpenuhi.
20. Ambil keadaan bantu segar $h$. Aturan pertama $(p,a,A)\mapsto(h,CD)$; kedua $(h,\varepsilon,C)\mapsto(q,BC)$. Tumpukan akhir menjadi $BCD$ di atas sufiks semula, input dikonsumsi tepat sekali.
21. $[p,A,r]\to a$ (jika $a=\varepsilon$, produksi epsilon). Transisi langsung menghapus simbol dan berakhir pada $r$.
22. $[p,A,q]\to a[r,B,q]$ untuk setiap $q$. Simbol pengganti $B$ harus dihapus melalui segmen berikut.
23. $[p,A,q]\to[r,B,u][u,C,q]$ untuk semua $u,q\in Q$. Pilih keadaan perantara saat $B$ telah terhapus dan $C$ baru tersingkap.
24. Segmen mulai pada keadaan $p$ dengan tugas menghapus $A$, dapat menghabiskan banyak simbol input, dan berakhir pada keadaan $q$. Keadaan akhir diperlukan agar segmen berikutnya dapat dirangkai dengan benar; tanpa itu grammar bisa menggabungkan sublintasan yang tidak kompatibel.
25. Hanya ada variabel $Y=[p,X,p]$ yang relevan, dengan grammar $S_G\to Y$, $Y\to aYY\mid b$. Aturan push menjadi dua tugas pop, aturan $b$ menghapus simbol langsung.
26. Ya. Isi tumpukan dari $X$ melalui input $a,a,b,b,b$ berturut-turut menjadi $XX$, $XXX$, $XX$, $X$, $\varepsilon$. Grammar: $S_G\Rightarrow Y\Rightarrow aYY\Rightarrow aaYYY\Rightarrow aabYY\Rightarrow aabbY\Rightarrow aabbb$.

### C

27. Gunakan $T\to aTb\mid\varepsilon$, $U\to cU\mid\varepsilon$, dan awal baru $S\to T\mid U$. Bahasanya union, karena akar memilih salah satu grammar dan tidak bercampur.
28. Gunakan aturan yang sama bagi $T,U$, awal $S\to TU$. Subpohon pertama menghasilkan $a^nb^n$, kedua $c^m$, sehingga hasil $a^nb^nc^m$.
29. Grammar dasar $T\to ab$; awal baru $S\to TS\mid\varepsilon$. Setiap pemakaian $TS$ menambah satu blok $ab$, lalu epsilon menyelesaikan; hasil $(ab)^*$.
30. Jika dua grammar memiliki variabel bernama sama namun aturan berbeda, menggabungkannya begitu saja memungkinkan sebuah variabel dari grammar pertama memakai aturan grammar kedua, sehingga menghasilkan kata yang tidak semestinya. Penamaan ulang menjaga aturan masing-masing subgrammar tetap terpisah.
31. Komponen DFA tidak berubah karena tidak ada simbol input yang dikonsumsi. Komponen PDA dapat mengubah keadaan/tumpukan sesuai transisi epsilon.
32. Setelah seluruh input habis, keadaan PDA harus berada di $F_P$ dan keadaan DFA di $F_D$, sehingga himpunan penerima pasangan $F_P\times F_D$.
33. Ya: bahasa pertama CFL, kedua reguler, dan closure irisan dengan reguler berlaku. Bahkan irisan sama dengan bahasa pertama karena setiap $a^nb^n$ berada dalam $a^*b^*$.
34. Tidak. Ambil $L_1=\{a^nb^nc^m:n,m\ge0\}$ dan $L_2=\{a^mb^nc^n:n,m\ge0\}$. Keduanya CFL melalui grammar blok. Irisan $\{a^nb^nc^n:n\ge0\}$ bukan CFL berdasarkan pumping lemma.
35. Jika komplemen semua CFL selalu CFL, maka untuk dua CFL $L_1,L_2$ kedua komplemen CFL dan union kedua komplemen CFL. Mengambil komplemen lagi memberi $\overline{\overline{L_1}\cup\overline{L_2}}=L_1\cap L_2$ CFL. Ini bertentangan dengan contoh irisan yang bukan CFL.
36. $L\setminus R=L\cap\overline R$. Karena $\overline R$ reguler, closure CFL dengan reguler menjamin hasil CFL.
37. $R\setminus L=R\cap\overline L$. Namun komplemen CFL tidak selalu CFL. Bahkan dengan $R=\Sigma^*$, hasilnya persis komplemen $L$, jadi tidak ada jaminan umum.
38. Produk langsung dua PDA membutuhkan dua tumpukan, sehingga tidak memberi konstruksi PDA satu tumpukan. Namun gagal menemukan konstruksi bukan bukti ketidakmungkinan. Bukti nonclosure harus menunjukkan dua CFL yang irisannya bukan CFL, yakni dengan contoh tiga blok sama panjang dan pumping lemma.

### D

39. Jika $L$ CFL, terdapat $p\ge1$ sehingga untuk semua $w\in L$ dengan $|w|\ge p$ terdapat $u,v,x,y,z$ dengan $w=uvxyz$, $|vxy|\le p$, $|vy|\ge1$, dan untuk semua $i\ge0$, $uv^ixy^iz\in L$. Negasi untuk bukti ketidak-CFL: setiap $p$ memiliki kata saksi sehingga setiap pemisahan sah dapat dirusak oleh suatu $i$.
40. Pada pohon parse, cabang saudara di luar jalur pengulangan variabel dapat berada hanya di kiri atau hanya di kanan. Maka salah satu bagian boleh kosong. Namun ada percabangan biner pada jalur dari variabel atas ke bawah yang menghasilkan terminal di luar subpohon bawah, sehingga setidaknya satu dari $v,y$ tidak kosong.
41. $p=2^5=32$. Ini panjang yang cukup menurut bukti, bukan harus nilai terkecil.
42. Induksi $m$. Untuk $m=1$, pohon bagian variabel hanya akar daun, jumlah satu $=2^0$. Untuk $m+1$, bila akar daun, satu daun jelas tidak melampaui $2^m$. Bila internal, dua subpohon masing-masing memiliki jalur maksimal $m$ simpul; induksi memberi paling banyak $2^{m-1}$ daun per subpohon, total paling banyak $2^m$. Selesai.
43. Jika variabel $A$ atas mengembangkan $vAy$ menuju kemunculan $A$ bawah, kedua label sama sehingga struktur pembungkus dapat diulang sebanyak apa pun. Derivasi berulang menghasilkan $A\Rightarrow^*v^iAy^i$, lalu tutup dengan bagian bawah $A\Rightarrow^*x$. Bagian kiri dan kanan berkembang dengan jumlah pengulangan sama.
44. Ambil panjang pemompaan $p$, kata $0^p1^p2^p$. Setiap $vxy$ panjang $\le p$ tidak dapat memuat nol dan dua sekaligus, karena harus melintasi seluruh blok satu. Setidaknya satu jenis simbol tidak berubah bila $i=0$, tetapi jenis lain berkurang karena $|vy|\ge1$. Jumlah tiga jenis tidak lagi sama. Semua pemisahan sah gagal; bukan CFL.
45. Tidak. Untuk memuat $a$ dan $c$, substring harus mencakup empat $b$ di antaranya plus minimal satu $a$ dan satu $c$, panjang minimal enam, melebihi empat.
46. Ambil $a^pb^{2p}c^p$. Substring $vxy$ panjang $\le p$ tidak bisa menjangkau $a,c$ sekaligus karena blok $b$ panjang $2p$. Ambil $i=0$. Jika hanya jumlah $b$ berkurang, $a,c$ tetap $p$, tetapi $b$ bukan $2p$. Jika $a$ atau $c$ berkurang, yang lain tidak dapat berubah bersama karena dua blok itu tidak sama-sama disentuh; kesamaan jumlah $a,c$ rusak. Karena $|vy|\ge1$, salah satu kasus terjadi. Jadi hasil bukan anggota.
47. Lemma hanya meminta satu pemisahan yang baik untuk tiap kata panjang. Ada pemisahan buruk walaupun bahasa CFL. Negasi yang benar meminta setiap pemisahan sah dapat dirusak untuk kata saksi dari setiap calon $p$.
48. $L_1=\{a^nb^nc^m\}$ memaksa kesamaan dua blok pertama; $L_2=\{a^mb^nc^n\}$ memaksa dua blok terakhir. Irisan memaksa semuanya sama. Keduanya CFL, tetapi hasil irisan bukan CFL; ini bukti kelas CFL tidak tertutup terhadap irisan.
49. Kata empat blok dimulai nol dan berakhir satu. Karena kedua salinan identik, setiap salinan juga dimulai nol dan berakhir satu. Maka batas dari akhir salinan pertama ke awal kedua adalah satu→nol, pasti batas blok, bukan bagian tengah blok. Empat blok penuh berarti masing-masing salinan mempunyai dua blok.
50. Ketidak-CFL hanya berarti tidak ada CFG atau PDA nondeterministik satu tumpukan yang mengenali bahasa itu. Model dengan memori lebih fleksibel mungkin dapat menghitung hal yang diperlukan. Misalnya bahasa tiga blok sama panjang dapat diputuskan melalui pencatatan jumlah ketiga blok dan pemeriksaan urutan dengan memori yang cukup.

## Evaluasi penguasaan

Masing-masing soal bernilai 4 poin. Total 40; sasaran 32. Jelaskan invariant dan kondisi input habis saat menyatakan penerimaan.

1. Rancang PDA untuk $\{a^{2n}b^n:n\ge0\}$ yang menggunakan satu simbol penghitung per dua $a$. Sertakan keadaan paritas fase awal dan bukti invariant.
2. Berikan PDA untuk palindrom biner panjang sembarang, bukan hanya genap. Jelaskan peran tebakan pusat satu simbol.
3. Buktikan CFG→PDA menjaga bahasa dua arah dengan invariant derivasi paling kiri.
4. Buktikan penerimaan keadaan akhir ekuivalen dengan tumpukan kosong bagi PDA nondeterministik menggunakan penanda dasar segar, dua arah.
5. Turunkan ketiga pola produksi $[p,A,q]$ dari masing-masing bentuk transisi penggantian puncak panjang 0,1,2, serta buktikan arah mesin→grammar melalui induksi panjang lintasan.
6. Buktikan closure CFL terhadap irisan dengan bahasa reguler melalui produk mesin; sertakan keadaan, penerimaan, dan invariant epsilon.
7. Jika kelas CFL tertutup terhadap selisih dua bahasa CFL, tunjukkan kontradiksi yang akan diperoleh dari sifat union dan nonclosure irisan.
8. Buktikan pumping lemma CFL melalui CNF, termasuk alasan batas $|vxy|\le2^m$ dan $|vy|\ge1$.
9. Buktikan $\{a^nb^nc^{2n}:n\ge0\}$ bukan CFL dengan pumping lemma.
10. Buktikan bahasa copy $\{ww:w\in\{0,1\}^*\}$ bukan CFL menggunakan irisan dengan regular $0^+1^+0^+1^+$ dan argumen semua pemisahan.

### Kunci evaluasi

1. Keadaan awal $p_E$ berarti jumlah $a$ genap, $p_O$ berarti ganjil; awal $p_E$, tumpukan $Z$. Pada $a$ dari $p_E$, pindah $p_O$ tanpa perubahan tumpukan (ganti puncak $A$ dengan $A$). Pada $a$ dari $p_O$, pindah $p_E$ dan push satu $X$ di atas puncak. Perpindahan epsilon ke fase $q$ hanya boleh dari $p_E$. Pada $q$, setiap $b$ mem-pop satu $X$, tidak ada transisi membaca $a$. Terima ketika $Z$ terlihat dan seluruh input habis. Invariant fase awal setelah membaca $k$ huruf $a$: paritas keadaan adalah $k\bmod2$, jumlah $X$ adalah $\lfloor k/2\rfloor$. Perpindahan ke $q$ hanya saat $k=2n$; lalu setiap $b$ mengurangi satu, sehingga menerima tepat bila ada $n$ huruf $b$.
2. Fase push seperti mesin palindrom genap: baca simbol dan push salinannya. Nondeterministik dapat (a) perpindah epsilon langsung ke fase pop (pusat panjang nol), atau (b) membaca tepat satu simbol input tanpa mengubah tumpukan dan berpindah ke fase pop (pusat panjang satu). Di fase pop, cocokkan simbol masuk dengan puncak dan pop; terima ketika input habis serta tinggal penanda dasar. Lintasan menerima menghasilkan $w\,m\,w^R$ dengan $m=\varepsilon,0,$ atau $1$, yaitu palindrom. Sebaliknya setiap palindrom memiliki salah satu pusat tersebut, sehingga tebakan tepat memberi lintasan menerima.
3. Inisialisasi simbol awal $S$ di atas dasar. Pada variabel puncak, pilih produksi melalui epsilon; pada terminal puncak, cocokkan input dan pop. Invariant setelah prefiks $u$ dikonsumsi dan tumpukan $\alpha Z$: $S\Rightarrow^*u\alpha$ dalam derivasi paling kiri. Basis $u=\varepsilon,\alpha=S$. Produksi puncak variabel memperbarui bentuk kalimat dengan langkah paling kiri; pencocokan terminal hanya memindahkan batas prefiks, bentuk kalimat tetap sama. Jika mesin menerima, input habis dan tumpukan bagian grammar kosong, maka $S\Rightarrow^*w$. Sebaliknya untuk setiap derivasi paling kiri yang selesai, ekspansi variabel dan pencocokan terminal dapat diinterleaving sesuai urutan terminal, membimbing PDA ke penerima. Kedua arah memberi kesamaan bahasa.
4. Arah akhir→kosong: tambahkan $\bot$ yang tidak muncul pada alfabet lama, mulai dengan $\bot$ lalu masukkan tumpukan awal lama di atasnya. Jalankan transisi lama yang tidak dapat menyentuh $\bot$. Dari penerima lama, boleh masuk keadaan pembersih yang hanya mem-pop dengan epsilon sampai termasuk $\bot$. Jika mesin lama menerima, input telah habis dan pembersihan mencapai tumpukan kosong. Sebaliknya hanya pembersih dapat menghapus $\bot$, sehingga lintasan baru yang menerima harus pernah berada di penerima lama. Pembersih tidak mengonsumsi input, maka input sudah habis di penerima lama.
   
   Arah kosong→akhir: tambahkan $\bot$ di bawah tumpukan asli. Jalankan transisi lama sampai tumpukan lama kosong dan $\bot$ terlihat. Tambahkan transisi epsilon menuju penerima segar pada puncak $\bot$, tanpa transisi keluar. Lintasan baru menerima bila input habis; ini tepat keadaan mesin lama telah mengosongkan tumpukan dengan input habis. Penanda membedakan tumpukan asli kosong dari simbol biasa.
5. Variabel $[p,A,q]$ menggambarkan segmen yang menghapus $A$ dan turunannya dari $p$ ke $q$, dengan sufiks bawah terlindung dan baru tersingkap di akhir. Jika transisi pertama $(p,a,A)\mapsto(r,\varepsilon)$, buat $[p,A,r]\to a$. Jika pengganti $B$, buat $[p,A,q]\to a[r,B,q]$. Jika pengganti $BC$, buat $[p,A,q]\to a[r,B,u][u,C,q]$ untuk semua $u,q$. Epsilon input pada ruas kanan berarti kata kosong.
   
   Induksi panjang segmen: pada segmen satu langkah yang menghapus langsung, kasus nol memberi derivasi. Jika pengganti satu simbol, sisa merupakan segmen pop terlindung lebih pendek untuk $B$, sehingga induksi memberi derivasi anak. Jika dua simbol, pecah sisa lintasan saat $C$ pertama kali tersingkap. Segmen pertama menghapus $B$ tanpa menyentuh $C$ di bawahnya, kedua menghapus $C$ tanpa menyentuh sufiks awal. Keduanya lebih pendek, sehingga induksi memberi kedua variabel anak yang benar. Produksi sesuai kasus menggabungkan konsumsi simbol pertama dan subderivasi. Maka setiap segmen memberi derivasi yang tepat.
6. Ambil PDA $P$ bagi $L$, DFA $D$ bagi $R$, dengan alfabet bersama, mode PDA penerima keadaan akhir. Produk mempunyai keadaan $(p,d)$, tumpukan PDA. Jika PDA mengonsumsi $a$, komponen DFA diperbarui $\delta_D(d,a)$ dan komponen PDA/tumpukan mengikuti transisinya; jika epsilon, DFA tidak berubah. Awal pasangan awal, penerima $F_P\times F_D$. Invariant: setiap lintasan produk dengan konsumsi prefiks $u$ memproyeksikan lintasan PDA dengan konsumsi sama, sedangkan komponen DFA adalah $\delta_D^*(s_D,u)$. Sebaliknya setiap lintasan PDA dapat dilengkapi komponen DFA deterministik. Dengan input habis, ada lintasan menerima produk iff PDA menerima dan DFA menerima. Maka produk mengenali $L\cap R$, CFL oleh kesetaraan PDA–CFG.
7. Karena $\Sigma^*$ CFL, jika selisih dua CFL selalu CFL, maka $\Sigma^*\setminus L$ adalah CFL untuk setiap CFL $L$. Ini berarti closure komplemen. Bersama closure union, De Morgan memberi closure irisan dua CFL, kontradiksi dengan $L_1=\{a^nb^nc^m\}$ dan $L_2=\{a^mb^nc^n\}$ yang beririsan bahasa tiga blok sama panjang bukan CFL.
8. Ambil CNF dengan $m$ variabel, $p=2^m$. Jika kata memiliki panjang $\ge p$, pohon variabel biner penuh memiliki jalur minimal $m+1$ simpul variabel, sebab tinggi maksimal $m$ hanya memungkinkan $2^{m-1}$ daun. Pilih jalur terpanjang dan $m+1$ variabel paling bawah; ada dua label sama $A$ atas dan bawah. Karena jalur terpanjang, subpohon atas tidak memiliki lebih dari $m+1$ simpul variabel pada jalur ke daun; yield-nya $vxy$ panjang $\le2^m$. Simpul bawah menghasilkan $x$, sisa subpohon atas menghasilkan $v,y$ di kiri/kanan, dan bagian luar menghasilkan $u,z$. Antara kedua kemunculan $A$ terdapat minimal satu percabangan biner; anak saudara menghasilkan setidaknya satu terminal karena tidak ada epsilon internal. Maka $|vy|\ge1$. Struktur memberi derivasi $S_0\Rightarrow^*uAz$, $A\Rightarrow^*vAy$, $A\Rightarrow^*x$. Ulangi produksi bagian tengah $i$ kali, termasuk nol, sehingga $uv^ixy^iz\in L$ untuk semua $i\ge0$.
9. Andaikan CFL dengan panjang $p$. Ambil $a^pb^pc^{2p}$. Pada setiap pemisahan sah, $vxy$ panjangnya paling banyak $p$, jadi tidak dapat menyentuh blok $a$ dan $c$ sekaligus. Untuk $i=0$, jika penghapusan hanya mengurangi $b$, maka $a,c$ tetap tetapi $b$ tidak sama dengan $a$. Jika $a$ berkurang sedangkan $c$ tetap, hubungan $|c|=2|a|$ rusak; jika $c$ berkurang sedangkan $a$ tetap, hubungan yang sama rusak. Karena $|vy|\ge1$, sedikitnya satu kasus terjadi. Jadi semua pemisahan rusak dengan pompa nol, kontradiksi.
10. Andaikan copy language CFL. Iris dengan regular $R=0^+1^+0^+1^+$. Untuk kata copy di $R$, tiap salinan mulai nol dan berakhir satu, sehingga batas salinan berada pada transisi satu ke nol; empat blok total membuat satu salinan $0^i1^j$. Maka irisan tepat $\{0^i1^j0^i1^j:i,j\ge1\}$ dan harus CFL. Ambil panjang pumping $p$ dan kata $0^p1^p0^p1^p$. Setiap $vxy$ panjang $\le p$ menyentuh paling banyak dua blok tetangga. Pompa nol: jika suatu blok hilang, hasil tidak memiliki empat blok nonkosong dan di luar $R$. Jika tidak, setidaknya satu blok berkurang, tetapi blok pasangannya yang dua blok jauhnya tetap panjang $p$. Maka kedua salinan tidak identik. Semua pemisahan sah gagal, sehingga irisan bukan CFL. Kontradiksi.

## Daftar periksa

- Saya memahami operasi tumpukan dengan puncak dan urutan yang konsisten.
- Saya dapat membedakan epsilon input dari penggantian tumpukan kosong.
- Saya dapat merancang PDA dengan invariant serta menunjukkan kedua arah penerimaan.
- Saya mengerti mengapa CFG→PDA meniru derivasi paling kiri dan PDA→CFG meniru segmen pop terlindung.
- Saya dapat membedakan mode penerimaan akhir dan kosong, beserta konstruksi ekuivalensinya.
- Saya tidak menganggap irisan dua CFL selalu CFL, dan dapat membuktikan closure dengan bahasa reguler.
- Saya dapat membuktikan pumping CFL dan menegasikan kuantor dengan benar.
- Saya tidak menyamakan ketidak-CFL dengan ketidakmungkinan komputasi oleh semua model.
