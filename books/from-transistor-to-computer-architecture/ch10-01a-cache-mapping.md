# Bab 10.1 A — Cache, mapping dan kebijakan penggantian

## TCA10.01 — Locality dan cache line

Sebuah CPU tidak dapat memperoleh semua data dari penyimpanan berkapasitas besar dengan latency yang sama seperti register kecil. Salah satu solusi adalah **cache**, penyimpanan kecil yang memegang salinan blok data yang dipilih dari tingkat memori berikutnya.

Kata cache berasal dari bahasa Prancis *cacher*, menyembunyikan atau menyimpan. Dalam arsitektur, cache tidak mengubah alamat atau nilai yang seharusnya terlihat oleh program, tetapi mengubah biaya akses pada implementasi tertentu.

**Locality** (kelokalan) membuat cache berguna. Ada dua pola utama:

- **Temporal locality**: akses terhadap suatu lokasi cenderung diulang dalam waktu dekat.
- **Spatial locality**: lokasi yang berdekatan cenderung diakses bersama.

Contoh temporal: loop selalu memperbarui counter yang sama. Contoh spatial: membaca array elemen 4 byte secara berurutan. Ini kecenderungan workload, bukan hukum bahwa semua program selalu mengakses secara lokal.

Cache biasanya mengambil **line**, yaitu blok beralamat dasar yang selaras (*aligned*) dengan ukuran tertentu. Misalkan ukuran line B=16 byte. Alamat byte 35 berada pada line dengan alamat dasar 32 dan offset 3, mencakup alamat 32..47.

**Hit** berarti cache memiliki line valid yang sesuai dan dapat memenuhi jenis akses pada model. **Miss** berarti line yang diperlukan tidak tersedia atau belum memiliki izin yang sesuai. Pada bab awal ini kita modelkan cache data tunggal, akses baca/tulis biasa, tanpa coherence, tanpa prefetch, tanpa akses terbelah kecuali disebutkan.

Kapasitas data C adalah jumlah byte data dalam semua line; storage tag, valid, dirty dan metadata replacement adalah tambahan. Misalkan C=128 byte dan B=16 byte; terdapat delapan line data, terlepas dari overhead metadata.

Memperbesar B mempertahankan lebih banyak byte tetangga dalam satu refill tetapi, dengan C tetap, mengurangi jumlah line berbeda yang bisa disimpan. Jika pola akses tersebar, line besar dapat membawa banyak byte yang tidak dipakai dan mengusir data berguna. Efektivitasnya harus diuji pada workload, bukan ditentukan dari kapasitas saja.

## TCA10.02 — Direct-mapped, index, tag dan offset

**Direct-mapped cache** memetakan setiap blok memori ke tepat satu slot cache. Untuk jumlah line S dan ukuran blok B, definisikan alamat byte a nonnegatif.

```math
b=\left\lfloor\frac aB\right\rfloor,\quad
o=a\bmod B,\quad
i=b\bmod S,\quad
t=\left\lfloor\frac bS\right\rfloor.
```

b adalah nomor blok global; o adalah **offset** (jarak dari awal line), i **index** (nomor slot yang diperiksa), dan t **tag** (penanda blok). Rekonstruksi alamat:

```math
a=(tS+i)B+o.
```

Jika B dan S berupa pangkat dua serta alamat memiliki lebar A bit, pembagian field berlangsung melalui bit: offset $\log_2B$, index $\log_2S$, tag sisa $A-\log_2B-\log_2S$.

Contoh alamat 16-bit, B=16, S=8. Offset 4 bit, index 3 bit, tag 9 bit. Untuk a=0x012D=301:

- Nomor blok floor(301/16)=18.
- Offset 13.
- Index 18 mod 8=2.
- Tag floor(18/8)=2.

Slot 2 hit hanya jika valid=1 dan tag=2. Slot yang tag-nya sama tetapi valid=0 tidak hit.

Contoh dua alamat 0x012D dan 0x01AD (429). Kedua nomor blok 18 dan 26 memiliki index 2 tetapi tag berbeda 2 dan 3. Mereka konflik dalam direct-mapped, meskipun banyak slot lain kosong.

Jika alamat kedua menunjuk byte lain dalam line pertama, misalnya 0x0120, nomor bloknya sama dan setelah refill pertama akses kedua hit. Ini spatial locality.

Untuk B=16, akses 4 byte di alamat 46 mencakup 46..49. Alamat 46 berada pada line 32..47, sisanya pada line 48..63. Diperlukan dua lookup line dalam model yang mendukung akses terbelah. Alignment akses instruksi dan dukungan akses misaligned adalah syarat ISA/lingkungan terpisah; jangan menyatakan semua cross-line access selalu diizinkan.

### Trace contoh

Cache direct-mapped 4 line, B=8 byte, awal invalid. Akses baca byte 0,4,32,0,8,12.

| Alamat | Blok | Index | Tag | Hasil |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | miss |
| 4 | 0 | 0 | 0 | hit |
| 32 | 4 | 0 | 1 | miss |
| 0 | 0 | 0 | 0 | miss |
| 8 | 1 | 1 | 0 | miss |
| 12 | 1 | 1 | 0 | hit |

Empat miss, dua hit. Index 0 digantikan dua kali; index 1 diisi sekali. Hit ratio 2/6=1/3. Ini adalah hasil deterministik trace yang didefinisikan, bukan statistik aplikasi.

## TCA10.03 — Set associative dan replacement

Dalam cache **set associative**, setiap blok dipetakan ke satu set, tetapi dapat menempati salah satu W slot dalam set tersebut. Slot alternatif disebut *way*. Kata associative terkait kemampuan menemukan data dengan kecocokan penanda, bukan menentukan satu posisi fisik saja.

Jumlah line keseluruhan $L=C/B$. Jumlah set $S=L/W=C/(BW)$ dengan syarat pembagian tepat. Rumus index/tag sama seperti sebelumnya, tetapi index memilih set, lalu semua way yang relevan diperiksa.

Direct-mapped adalah W=1. Fully associative adalah S=1, semua line dalam satu set. Banyak way tidak harus pangkat dua jika pemilihan way tidak berasal langsung dari field alamat; untuk rumus bit index/offset sederhana, ukuran line dan jumlah set yang kita pakai adalah pangkat dua.

Contoh C=64 byte, B=8 byte, W=2. Ada delapan line dalam empat set. Blok 0 dan 4 sama-sama pada set 0 dengan tag 0 dan 1. Keduanya dapat tinggal bersama, menghilangkan konflik sebelumnya jika capacity/way itu cukup.

**Replacement** adalah pemilihan line yang digantikan saat miss. Jika ada way invalid, pakai terlebih dahulu. Jika seluruh way valid, pilih berdasarkan kebijakan, misalnya:

- **LRU** (*least recently used*): ganti blok yang paling lama tidak diakses.
- **FIFO** (*first in, first out*): ganti blok yang paling lama masuk, walaupun baru saja diakses.
- **Random**: pilih way memakai mekanisme acak yang ditentukan.

Misalkan satu set 2-way awal kosong, trace blok 0,1,0,2,0. Pada LRU, urutan hasil M,M,H,M,H: saat 2 masuk, 1 diganti karena lebih lama digunakan. Pada FIFO, hasil M,M,H,M,M: saat 2 masuk, 0 diganti karena lebih dulu masuk. Hit pada FIFO tidak mengubah urutan kedatangan.

LRU sering memanfaatkan pola temporal, tetapi tidak optimal untuk semua trace. Bahkan kebijakan acak tidak menjamin hit tinggi pada setiap workload, khususnya jika working set jauh lebih besar daripada kapasitas. Exact LRU membutuhkan metadata urutan, sehingga implementasi sering memakai aproksimasi. Klaim perbandingan harus menyebut kebijakan yang sebenarnya.

## TCA10.04 — Hit/miss, compulsory/capacity/conflict

**Miss rate** adalah jumlah miss dibagi seluruh akses. Hit rate dan miss rate menjumlah satu pada sistem klasifikasi dua kemungkinan dalam model ini.

Ada klasifikasi tiga C untuk miss demand (bukan akses spekulatif tambahan):

- **Compulsory miss**: pertama kali blok diakses pada trace dengan cache awal kosong.
- **Capacity miss**: miss bukan pertama pada cache referensi fully associative LRU berkapasitas data/line sama.
- **Conflict miss**: miss aktual bukan pertama ketika cache referensi fully associative LRU tadi hit.

Dalam definisi operasional ini, kita menelusuri cache model serta cache referensi dari keadaan awal sama dan **trace yang sama**. Hanya miss aktual yang diklasifikasikan. Kebijakan non-LRU lain dapat menyebabkan perbedaan yang tidak murni akibat mapping; untuk alasan itu klasifikasi harus menyebut baseline. Coherence invalidation dapat menambah jenis miss lain di luar tiga C sederhana.

Trace blok 0,4,0,4 pada cache direct-mapped empat line: semua map index 0. Dua miss pertama compulsory, dua miss berikutnya conflict karena cache fully associative empat line dapat menahan kedua blok. Total empat miss.

Trace blok 0,1,2,3,4,0 pada cache fully associative empat line LRU: lima blok pertama compulsory. Pada akses ulang 0, blok itu telah diganti karena kapasitas; miss capacity.

Alternatif: caching line membesar dapat mengurangi compulsory per byte berurutan, karena beberapa byte pertama yang belum diakses sudah dibawa oleh satu line. Namun klasifikasi compulsory berbasis blok yang ditetapkan, tidak boleh dibandingkan per alamat tanpa menyamakan ukuran blok.

Hit rate tidak cukup untuk menghitung waktu CPU. Cache lebih besar mungkin memiliki lookup lebih lambat; cache miss dapat overlap dengan akses lainnya. Kita akan menghitung AMAT dengan asumsi eksplisit pada bagian selanjutnya.

## TCA10.05 — Write-through/back, allocate dan dirty

Kita perlu menentukan apa yang terjadi ketika CPU menulis data.

**Write-through** meneruskan write ke tingkat memori bawah saat write dilakukan. Jika ada write buffer, data dapat menunggu di buffer sebelum efektif di bawah; umumnya tidak perlu mengusir line kotor dalam model write-through sederhana.

**Write-back** mengubah salinan di cache dulu. Line diberi **dirty bit** (tanda data telah dimodifikasi dan perlu ditulis ke bawah). Saat line valid kotor diganti, isinya harus dipertahankan melalui writeback (atau mekanisme penyimpanan/transfer yang tepat) sebelum informasi hilang.

Valid dan dirty berbeda: valid=1 berarti tag/data sah; dirty=1 bermakna line valid telah berubah sejak fill atau pembersihan. Platform dapat memberi aturan tambahan tentang flush dan coherence, yang nanti dibahas.

**Write allocate** pada write miss berarti memuat/menyediakan line itu ke cache lalu menulis data. **No-write allocate** berarti meneruskan write ke tingkat bawah tanpa memasukkan line. Ini merupakan pilihan terpisah dari write-through/write-back, meskipun kombinasi WB+allocate dan WT+no-allocate umum dalam model.

Contoh cache satu line, B=4 byte, awal invalid, WB+write allocate. Trace W(0), W(1), R(4), R(0).
 
- W(0): miss, refill blok 0, tulis dan tandai dirty.
- W(1): hit, ubah byte lain di blok 0, tetap dirty.
- R(4): miss, blok 0 yang kotor ditulis balik, refill blok 1 bersih.
- R(0): miss, blok 1 bersih diganti tanpa writeback, refill blok 0 bersih berisi nilai terakhir dari bawah.

Total tiga refill, satu writeback line, satu hit dan tiga miss. Tidak ada writeback tambahan dari line bersih pada akhir trace.

Write-through + no-write allocate untuk trace sama dan awal kosong:

- W(0), W(1): keduanya write miss dan masing-masing meneruskan satu write ke bawah; cache tetap kosong.
- R(4): miss, refill blok 1.
- R(0): miss, refill blok 0 menggantikan blok 1 bersih.

Total dua refill, dua write langsung, empat miss. Kedua kebijakan mempertahankan hasil baca sesuai write sebelumnya, tetapi pola traffic berbeda. Waktu total bergantung pada ukuran transfer dan kemampuan overlap; tidak cukup hanya menghitung hit.

Jika data fisik berubah lewat komponen lain, cache tunggal tanpa mekanisme invalidasi dapat memegang data lama. Itu bukan solusi yang cukup untuk multicore dan DMA. Jangan menggunakan istilah "write-through membuat setiap pengamat langsung melihat nilai baru" tanpa memory ordering dan coherence.

## Latihan berjenjang

**1.** Cache C=256 byte, B=32 byte. Berapa line data?

**2.** B=16, alamat 53. Cari alamat dasar, nomor blok dan offset.

**3.** B=32, alamat 95. Cari rentang byte line.

**4.** Membaca elemen array berurutan, locality apa yang umumnya dimanfaatkan?

**5.** Mengakses counter sama seratus kali, locality apa?

**6.** Apakah B yang lebih besar selalu meningkatkan hit rate pada kapasitas tetap?

**7.** Direct mapped B=8,S=4: alamat 51. Cari blok, index, tag, offset.

**8.** Pada 7, rekonstruksi alamat dari field.

**9.** Pada 7, beri alamat lain pada blok sama yang berbeda offset.

**10.** Pada 7, beri alamat dari blok berbeda yang memetakan index sama.

**11.** Alamat 32-bit, direct mapped B=64,S=128. Berapa bit offset/index/tag?

**12.** Jika tag cocok tetapi valid=0, hit atau miss?

**13.** B=8, akses 4 byte di alamat 6. Berapa line disentuh?

**14.** Cache DM S=2,B=4 awal kosong. Trace alamat 0,1,8,9,0. Tulis H/M.

**15.** Pada 14, cari hit rate.

**16.** Cache C=4096,B=64,W=4. Cari jumlah line dan set.

**17.** Pada 16, alamat 32-bit, berapa bit offset/index/tag?

**18.** Jika S=1, organisasi cache apa?

**19.** Jika W=1, organisasi apa?

**20.** Apakah W harus pangkat dua dalam semua rancangan?

**21.** Cache satu set 2-way LRU. Trace 0,1,0,2,1. Tulis H/M.

**22.** Pada 21, blok mana terkandung setelah trace?

**23.** Ulangi trace 21 dengan FIFO, beri H/M.

**24.** Pada 23, blok mana terkandung setelah trace?

**25.** Jika ada way invalid, apa pilihan umum pada miss?

**26.** Empat akses, tiga hit. Hit dan miss rate?

**27.** Trace blok 0,4,0 pada DM 4 line. Klasifikasikan tiga miss dengan baseline fully associative LRU 4 line.

**28.** Trace 0,1,2,0 pada FA LRU 2 line. Klasifikasikan miss terakhir.

**29.** Trace 0,0,1,1 awal cache kosong 2 line yang dapat menahan keduanya. Berapa compulsory miss?

**30.** Mengapa klasifikasi capacity perlu baseline dengan kapasitas dan ukuran blok sama?

**31.** Apakah invalidation coherence termasuk otomatis dalam tiga C sederhana?

**32.** Apa dirty bit?

**33.** Pada WB, apakah line bersih harus ditulis balik ketika diganti?

**34.** Pada WT, kapan data diteruskan ke level bawah?

**35.** Apa arti write allocate?

**36.** Apa arti no-write allocate?

**37.** Cache satu line B=4, WB+allocate. W0,W1,R4. Hit/miss, refill, writeback?

**38.** Pada trace 37 dengan WT+no-allocate, apa hit/miss, refill, write langsung?

**39.** Cache satu line WB+allocate. R0,R4. Berapa writeback?

**40.** Mengapa write-through sendiri tidak menjamin semua thread melihat urutan operasi yang sama?

## Kunci latihan

**1.** 8.

**2.** Alamat dasar 48, blok 3, offset 5.

**3.** 64..95.

**4.** Spatial locality.

**5.** Temporal locality.

**6.** Tidak. Jumlah line turun pada C tetap, dapat memperburuk konflik atau capacity miss dan traffic.

**7.** Blok 6, index 2, tag 1, offset 3.

**8.** $(1\cdot4+2)\cdot8+3=51$.

**9.** Misalnya 48 (offset 0).

**10.** Misalnya alamat 80 pada blok10, index2, tag2.

**11.** Offset 6, index 7, tag 19.

**12.** Miss.

**13.** Dua, line byte 0..7 dan 8..15.

**14.** M,H,M,H,M.

**15.** 2/5.

**16.** Line 4096/64=64; set 64/4=16.

**17.** Offset 6, index 4, tag 22.

**18.** Fully associative.

**19.** Direct mapped.

**20.** Tidak, way tidak perlu dipilih oleh bit alamat. Jumlah set/line dan implementasi menentukan pemetaan.

**21.** M,M,H,M,M.

**22.** Blok 2 dan 1; blok 0 paling lama digunakan saat 1 kembali.

**23.** M,M,H,M,H.

**24.** Blok 1 dan 2.

**25.** Pakai way invalid terlebih dahulu.

**26.** 3/4 dan 1/4.

**27.** Miss pertama blok 0 compulsory, blok4 compulsory, akses ulang 0 conflict karena baseline FA dapat menahan 0 dan 4.

**28.** Capacity: blok 0 sudah pernah diakses dan baseline FA 2 line juga miss.

**29.** Dua.

**30.** Untuk mengisolasi efek pembatasan mapping tanpa secara diam-diam membandingkan kapasitas atau granularity yang berbeda.

**31.** Tidak; dapat menjadi kategori tambahan di luar model baca tunggal.

**32.** Metadata bahwa line valid telah dimodifikasi dan data perlu dipertahankan ke bawah saat penggantian/pembersihan.

**33.** Tidak dalam model WB dengan dirty bit.

**34.** Pada operasi write, mungkin melalui write buffer.

**35.** Write miss memasukkan line ke cache sebelum/bersamaan penulisan menurut model.

**36.** Write miss diteruskan ke bawah tanpa mengisi line cache.

**37.** M,H,M; dua refill, satu writeback blok0.

**38.** M,M,M; satu refill dari R4, dua write langsung.

**39.** Nol; keduanya baca, line bersih.

**40.** Coherence dan ordering antar core diperlukan. Buffer dan kebijakan memory model dapat mengubah timing keterlihatan antar lokasi.

## Evaluasi mandiri

**E1.** Alamat 24-bit, cache 16 KiB, B=32,W=4. Cari line, set, dan pembagian bit tag/index/offset.

**E2.** Untuk cache E1, alamat 0x01345A. Hitung blok, offset, index, tag dan cek rekonstruksi.

**E3.** DM 4 line, B=8, trace alamat 0,4,32,0,8,12,32. Cari H/M, hit rate, compulsory/conflict/capacity dengan baseline FA LRU 4 line.

**E4.** Cache 2-way satu set awal kosong. Trace blok 0,1,0,2,0,1. Bandingkan LRU dan FIFO.

**E5.** Jelaskan perbedaan capacity miss dan conflict miss dengan satu trace asli untuk masing-masing.

**E6.** Cache satu line B=4 WB+allocate. Trace W0,W1,R4,R0,W0,R8. Hit/miss dan banyak refill/writeback.

**E7.** Pada E6, hitung WT+no-allocate: H/M, refill, write langsung. (Write hit memperbarui salinan dan meneruskan write.)

**E8.** Jelaskan jika line berisi tag yang sesuai tetapi valid=0 dan dirty=1 akibat state yang tidak konsisten. Apakah label hit sah? Perbaikan desain apa dibutuhkan?

**E9.** C=1024 byte, bandingkan B=16 dan B=64 untuk W=1. Jumlah line, lalu uraikan trade-off pada akses berurutan vs akses tersebar.

**E10.** Apakah peningkatan hit rate dari 90 menjadi 95 persen menjamin program dua kali lebih cepat? Jelaskan asumsi yang diperlukan.

## Pembahasan evaluasi

**E1.** C=16384 byte; line 512; set 128. Offset 5 bit, index 7 bit, tag 12 bit.

**E2.** 0x01345A desimal 78938. Dengan B=32, blok 2466, offset 26. Index $2466\bmod128=34$. Tag floor(2466/128)=19. Rekonstruksi $(19\cdot128+34)32+26=78938$.

**E3.** Trace blok 0,0,4,0,1,1,4. DM M,H,M,M,M,H,M; dua hit/7. Compulsory blok 0,4,1 masing-masing pertama, tiga miss; conflict pada ulang blok0 dan ulang blok4, dua miss. Capacity nol karena baseline mampu menahan tiga blok.

**E4.** LRU M,M,H,M,H,M; FIFO M,M,H,M,M,M. LRU mengganti 1 saat 2 datang; FIFO mengganti 0. Hit LRU setelah 2 adalah akses 0; akses 1 berikutnya miss. Pada FIFO akses 0 kembali mengganti 1, dan 1 berikutnya miss.

**E5.** Cache 2 line DM trace blok 0,2,0: akses ulang 0 miss conflict, tetapi FA 2 line hit. FA LRU 2 line trace 0,1,2,0: akses ulang 0 miss capacity karena tiga blok bersaing dua slot.

**E6.** W0 M refill blok0 dirty; W1 H; R4 M writeback blok0/refill blok1 clean; R0 M refill blok0 clean; W0 H menjadi dirty; R8 M writeback blok0/refill blok2. Total M,H,M,M,H,M, empat refill, dua writeback.

**E7.** W0 M dan W1 M diteruskan tanpa fill; R4 M refill blok1; R0 M refill blok0; W0 H update cache dan bawah; R8 M refill blok2. Tiga refill, tiga write langsung, M,M,M,M,H,M.

**E8.** Tidak, valid=0 melarang hit. State dirty tanpa valid harus didefinisikan sebagai tidak relevan/dikosongkan, atau ditangani sesuai state machine yang menjaga bahwa writeback tidak dilakukan dari data invalid. Jangan membiarkan metadata lama mengizinkan efek tak sah.

**E9.** B=16 memberi 64 line; B=64 memberi 16 line. Blok besar berpotensi mengurangi refill pada aliran berurutan, tetapi membawa data yang tidak terpakai dalam akses tersebar dan mengurangi banyak blok berbeda yang dapat disimpan. Penalti refill/metadata juga berubah.

**E10.** Tidak. Harus diketahui hit time, miss penalty, frekuensi akses, overlap dan proporsi waktu program yang dipengaruhi. Jika ada perbedaan lookup latency atau bagian lain dominan, speedup total bisa kecil atau bahkan negatif.

## Pemeriksaan model yang dapat direproduksi

Simulator JavaScript berikut menghitung hasil lookup demand pada cache set associative LRU atau FIFO untuk konfigurasi terbatas yang didefinisikan. Blok diperoleh dari alamat byte. Tidak ada coherent peer, prefetch atau akses yang terbelah.

```javascript
function cacheTrace(addresses, B, S, W, policy = "LRU") {
  const sets = Array.from({length:S}, () => []);
  return addresses.map(a => {
    const block = Math.floor(a/B), set = sets[block % S];
    const at = set.indexOf(block);
    if (at !== -1) {
      if (policy === "LRU") {
        set.splice(at,1); set.push(block);
      }
      return "H";
    }
    if (set.length === W) set.shift();
    set.push(block);
    return "M";
  }).join("");
}
console.log(cacheTrace([0,4,32,0,8,12,32],8,4,1));
console.log(cacheTrace([0,1,0,2,0,1],1,1,2,"LRU"));
console.log(cacheTrace([0,1,0,2,0,1],1,1,2,"FIFO"));
```

Hasil hit/miss: MHMMMHM, MMHMHM dan MMHMMM. Trace pertama mempunyai dua hit dan lima miss; dua trace lain sesuai E4. Simulator ini membuktikan konsistensi perhitungan trace kecil, bukan performa nyata.

## Sumber

K29 Chris Terman, MIT 6.004 Spring 2017, [14.1 Annotated Slides: Caches and the Memory Hierarchy](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/) (line, locality, valid/tag/index, direct-mapped, block size, associativity, replacement, write-back dan dirty); [14.3 Worksheet](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s3/) keluarga tracing cache. Klasifikasi tiga C menyatakan baseline secara operasional dan contoh kebijakan write-allocate/no-allocate ditambahkan sebagai elaborasi model. Tidak ada klaim bahwa satu policy menang di semua trace, bahkan jika source historis menggunakan generalisasi demikian. Angka cache, trace dan kunci orisinal.
