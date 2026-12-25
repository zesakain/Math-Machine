# Bab 9.1 A — Runtime dan pengelolaan memori

## PLD09.01 — Graf objek dan referensi

Runtime adalah mekanisme yang bekerja saat program dieksekusi. Heap adalah wilayah penyimpanan untuk objek yang masa hidupnya tidak harus mengikuti frame fungsi.

Modelkan heap sebagai graf terarah $G=(V,E)$. Vertex adalah identitas objek. Tepi $u\to v$ berarti objek u menyimpan referensi kuat kepada v. Dua referensi ke satu objek bukan dua objek baru.

Misalkan A menunjuk B dan C, B menunjuk D, C juga menunjuk D. Ada empat objek dan empat tepi. Menghapus satu tepi B→D tidak membuat D tak terjangkau jika jalur A→C→D masih ada.

Graf ini merupakan model abstrak referensi; alamat memori fisik, layout, dan header objek adalah detail implementasi. Identitas bahasa tidak harus sama dengan alamat jika collector boleh memindahkan objek.

## PLD09.02 — Alokasi, ownership dan umur objek

Alokasi berarti menyediakan ruang untuk objek. Ownership adalah kontrak siapa yang bertanggung jawab atas masa hidup atau pelepasan sumber daya. Bahasa dapat memakai ownership statis, pelepasan eksplisit, reference counting atau tracing garbage collection; kombinasi mungkin.

RAII dan scope cleanup untuk file/lock dapat memberi waktu pelepasan lebih deterministik daripada GC heap. Garbage collector tidak otomatis menggantikan semua pengelolaan sumber daya eksternal.

Contoh: fungsi membuat objek H dan mengembalikannya. Jika masa hidup H semestinya melampaui frame, menghapusnya saat return membuat referensi hasil usang. Sebaliknya membiarkan semua alokasi hidup selamanya menyebabkan pertumbuhan penyimpanan.

Allocator harus menangani kegagalan dan ukuran yang valid, sedangkan collector menentukan objek yang boleh direklamasi menurut modelnya. Fragmentasi dan metadata menambah biaya; jumlah objek bukan satu-satunya ukuran penggunaan memori.

## PLD09.03 — Reachability dan root set

Root adalah referensi yang dapat diakses runtime tanpa menelusuri objek lain. Misalnya stack nilai, global, closure frame aktif, upvalue terbuka, serta objek sementara yang dipakai compiler/runtime.

Reachable berarti ada lintasan dari salah satu root, termasuk root itu sendiri. Kita tuliskan:

```math
R=\{v\in V:\exists r\in Roots,\ r\leadsto v\}.
```

Jika root A dan tepi A→B, B→C, serta D→D, maka $R=\{A,B,C\}$; D tidak terjangkau meskipun menunjuk dirinya.

Reachability adalah aproksimasi penggunaan masa depan: objek reachable mungkin tidak dibaca lagi, tetapi collector konservatif terhadap kontrak tersebut tidak membebaskannya hanya berdasarkan dugaan. Root yang salah terlewat dapat membuat objek aktif dibebaskan; root berlebih menahan objek lebih lama.

Untuk weak reference, tepi lemah tidak dianggap tepi kuat. Kolektor perlu membersihkan atau memperbarui referensi lemah sesuai kontrak setelah target diketahui tidak hidup. Tabel intern string tidak menjadi root kuat sekadar karena menyimpan semua string, jika tujuan tabel adalah berbagi representasi tanpa mempertahankan semua string selamanya.

## PLD09.04 — Mark dan sweep

Mark-sweep mempunyai dua tahap utama. Mark menandai semua objek reachable. Sweep menyusuri alokasi dan membebaskan objek yang tidak ditandai.

Untuk graf tetap, buat worklist root. Setiap kali menemukan objek baru, tandai dan tambahkan ke worklist. Ambil objek, telusuri seluruh tepi kuatnya, lalu ulangi. Tanda mencegah kunjungan tanpa akhir pada siklus.

Setelah worklist habis, sweep membuang objek tanpa tanda. Tanda objek yang bertahan disetel ulang atau epoch tanda diperbarui dengan benar untuk koleksi berikutnya.

Jika $n$ banyak alokasi dan $m_R$ banyak tepi yang diperiksa saat mark, waktu model ialah $O(n+m_R)$ ditambah biaya pelepasan sebenarnya. Ruang worklist dapat bertumbuh proporsional jumlah objek yang ditemukan. Ini bukan prediksi pause fisik.

## PLD09.05 — Siklus dan reference counting

Reference counting mencatat jumlah referensi kuat yang masuk, termasuk root. Ketika count menjadi nol, objek dapat dilepas dan count target berkurang.

Misalkan A→B dan B→A. Jika tidak ada root, kedua objek masih memiliki count 1. Reference counting sederhana tidak dapat menemukan siklus tak terjangkau ini. Collector tracing menemukan keduanya tanpa tanda dan dapat mereklamasi keduanya.

Reference counting dapat dipadukan dengan penanganan siklus, weak reference atau struktur ownership. Jangan mengatakan semua implementasi reference counting selalu membocorkan semua siklus.

Pelepasan terakhir dapat memicu rentetan pelepasan objek lain; pekerjaan dapat menumpuk pada satu titik. Atomic count lintas thread juga memiliki biaya dan aturan sinkronisasi. Tidak semua GC lebih lambat atau lebih cepat dari metode lain secara universal.

## PLD09.06 — Invarian tracing dan bukti ketepatan

Abstraksi tiga warna: putih belum ditemukan, abu-abu sudah ditemukan tetapi referensinya belum diperiksa lengkap, hitam sudah diperiksa lengkap.

Pada graf tetap:

1. Semua root ditandai abu-abu.
2. Pilih satu abu-abu, ubah setiap tetangga putih menjadi abu-abu.
3. Warnai objek yang selesai diperiksa menjadi hitam.

Invarian penting: tidak ada tepi kuat hitam→putih. Selain itu, tiap objek nonputih reachable. Buktikan induktif: root reachable, dan penandaan tetangga dari objek reachable memperpanjang lintasan.

Ketika tidak ada abu-abu, andaikan suatu objek reachable masih putih. Ambil lintasan dari root ke objek putih tersebut. Ada tepi pertama dari objek nonputih ke putih; objek nonputih itu hitam. Ini bertentangan dengan invarian. Jadi seluruh reachable telah ditemukan.

Graf berhingga menjamin terminasi karena setiap vertex masuk antrean paling banyak sekali. Pembuktian ini mengasumsikan root dan tepi kuat tidak berubah selama tracing; collector incremental/concurrent membutuhkan aturan tambahan.

## PLD09.07 — Generasi, relokasi dan write barrier

Collector generasional memisahkan objek menurut umur. Observasi empiris bahwa banyak objek muda cepat mati memotivasi pengumpulan muda yang lebih sering, bukan hukum universal.

Jika objek tua O menunjuk objek muda Y tetapi minor GC hanya menelusuri root langsung dan objek muda, Y dapat terlewat. *Write barrier* adalah tindakan runtime tambahan saat referensi ditulis, misalnya mencatat O pada remembered set agar tepi tua→muda diperiksa. Barrier harus meliputi semua penulisan relevan, termasuk jalur native yang diizinkan.

Untuk incremental tracing, jika mutator menulis referensi hitam→putih, salah satu strategi ialah mengarsir target putih menjadi abu-abu (insertion barrier); strategi lain mempertahankan snapshot dengan aturan berbeda. Tidak cukup mencatat sembarang write tanpa invarian yang jelas.

Moving collector memindahkan objek untuk memperoleh layout yang lebih padat. Semua referensi yang relevan perlu diperbarui atau menggunakan handle yang dapat diterjemahkan. Pointer raw yang tidak diketahui collector mempersulit relokasi; pinning dapat mencegah perpindahan objek tertentu, dengan tradeoff fragmentasi.

## PLD09.08 — Keselamatan GC dan finalisasi teramati

Safepoint adalah lokasi eksekusi yang memenuhi syarat collector untuk menemukan referensi relevan dan mengkoordinasikan kerja. Dalam model stop-the-world, mutator berhenti selama koleksi. Dalam collector concurrent/incremental, sinkronisasi dan barrier menjaga klaim tracing ketika graf berubah.

Contoh bug: runtime membuat string S, menyimpannya hanya pada variabel native sementara, lalu memperbesar tabel konstanta. Pembesaran dapat memicu GC sebelum S tercatat sebagai root. Solusinya termasuk mendaftarkan temporary root sebelum operasi pemicu koleksi dan melepaskannya setelah publikasi yang aman.

Finalizer adalah aksi yang mungkin dipanggil ketika objek memenuhi kondisi tertentu untuk finalisasi. Semantik waktu, ordering, thread dan kemungkinan resurrection bergantung bahasa. Tidak selalu dipanggil segera, bahkan tidak selalu dijamin dipanggil sebelum proses selesai. Gunakan cleanup eksplisit untuk resource yang perlu pelepasan tepat waktu. Finalizer bukan sekadar free memori: efek yang teramati dapat menambah aturan collector.

Stress GC memicu koleksi pada titik alokasi yang diizinkan untuk menemukan bug root sementara. Ukur latency pause serta throughput dan peak memory secara terpisah. Tidak ada angka performa fisik dari model berikut.

### Laboratorium tracing dan remembered set

<!-- python-test: pld09-tracing-model -->
```python
def mark(graph, roots):
    seen, todo = set(), list(roots)
    while todo:
        x = todo.pop()
        if x in seen:
            continue
        if x not in graph:
            raise ValueError("dangling strong reference")
        seen.add(x)
        todo.extend(graph[x])
    return seen

def sweep(graph, roots):
    live = mark(graph, roots)
    return {x: list(graph[x]) for x in live}

# Shared object and unreachable cycle.
g = {"a":["b","c"], "b":["d"], "c":["d"], "d":[],
     "u":["v"], "v":["u"]}
assert mark(g, ["a"]) == {"a","b","c","d"}
assert set(sweep(g, ["a"])) == {"a","b","c","d"}
assert sweep(g, []) == {}
# Naive reference counts retain disconnected cycle.
counts = {x:0 for x in g}
for children in g.values():
    for x in children:
        counts[x] += 1
assert counts["u"] == counts["v"] == 1
# Root omission: temporary is lost during collection.
assert "tmp" not in sweep({"tmp":[]}, [])
assert "tmp" in sweep({"tmp":[]}, ["tmp"])
# Minor collection assumes all old objects survive this cycle.
def young_live(graph, young, roots, remembered):
    seeds = set(roots) & young
    for x in remembered:
        seeds.update(set(graph[x]) & young)
    restricted = {x:[y for y in graph[x] if y in young] for x in young}
    return mark(restricted, seeds)
g2={"old":["child"], "child":["grand"], "grand":[], "dead":[]}
young={"child","grand","dead"}
assert young_live(g2,young,["old"],set()) == set()
assert young_live(g2,young,["old"],{"old"}) == {"child","grand"}
# Compare reachability to repeated closure, independent of worklist order.
for roots in [[],["a"],["u"],["a","u"],["d"]]:
    closure=set(roots)
    while True:
        nxt=closure | {y for x in closure for y in g[x]}
        if nxt==closure:
            break
        closure=nxt
    assert mark(g,roots)==closure
```

Model minor GC di atas sengaja hanya mendemonstrasikan tepi tua→muda dan tidak berpura-pura menangani promotion, weak references, relokasi, concurrency atau finalization. Remembered set adalah syarat kontrak model, bukan hasil analisis otomatis Python.

### Referensi

Robert Nystrom, *Crafting Interpreters*, [Garbage Collection](https://craftinginterpreters.com/garbage-collection.html), Reachability, Mark-Sweep, Marking the Roots, Tracing Object References, Tricolor, Sweeping Unused Objects, Weak References, When to Collect, Garbage Collection Bugs dan Design Note Generational Collectors; [Closures](https://craftinginterpreters.com/closures.html), Upvalue Objects dan Closed Upvalues. Naskah aktual [garbage-collection.md](https://github.com/munificent/craftinginterpreters/blob/main/book/garbage-collection.md), blob 8496e2d83e154e0aba2845e54fc90e29c46dedd9. Bagian barrier, relokasi dan finalizer diperluas sebagai model konseptual dengan asumsi eksplisit; clox dalam buku menggunakan mark-sweep nonmoving, bukan collector concurrent produksi.

## Latihan

1. Apa arti vertex pada graf heap?
2. Apa arti tepi kuat A→B?
3. Dua pointer menunjuk B. Jumlah objek B?
4. A→B,A→C,C→B. Hapus A→B, root A. B hidup?
5. Mengapa alamat bukan definisi universal identitas?
6. Apa beda alokasi dan koleksi?
7. Objek dikembalikan dari fungsi. Boleh otomatis hapus saat return?
8. Apa beda ownership dan GC?
9. GC menjamin file handle ditutup tepat waktu?
10. Sebutkan dua biaya selain payload objek.
11. Root A, A→B→C. R?
12. Root B, A→B→C. R?
13. Root kosong, A→A. R?
14. Root A, A→B dan B→A. R?
15. Apakah semua objek reachable dibaca di masa depan?
16. Apa risiko root terlupa?
17. Apa risiko root berlebih?
18. Tepi weak A→B saja, root A. B dipertahankan oleh tepi itu?
19. Mengapa string intern table tidak selalu root kuat?
20. Apa dua tahap mark-sweep?
21. Mengapa marker mencegah loop siklus?
22. Setelah sweep, apa yang terjadi pada tanda survivor?
23. n=100,mR=80. Apa orde model pekerjaan?
24. Siklus A↔B tanpa root. Count kuat sederhana?
25. Tracing membebaskan siklus itu?
26. Apakah semua reference counting selalu bocor siklus?
27. Warna putih berarti?
28. Warna abu-abu?
29. Warna hitam?
30. Apa invarian hitam→putih?
31. Apa pelanggaran jika mutator menambah tepi hitam→putih?
32. Barrier insertion dapat melakukan apa?
33. Objek tua O menunjuk muda Y. Minor GC perlu info apa?
34. Apakah semua objek muda mati cepat?
35. Mengapa pointer raw menyulitkan moving GC?
36. Apa fungsi pinning?
37. Apa kegunaan temporary root?
38. Finalizer pasti jalan sebelum proses keluar?
39. Apa fungsi stress GC?
40. Apa beda latency pause dan throughput?

## Evaluasi

1. Root A, A→B,C→B,D→D. Objek yang direklamasi?
2. Buktikan objek nonputih reachable dalam mark graf tetap.
3. Buktikan tidak ada reachable putih ketika gray kosong.
4. Jelaskan kegagalan reference counting pada tiga objek A→B→C→A tanpa root.
5. Mengapa collector tidak menganggap semua tepi weak sebagai kuat?
6. Tunjukkan bug minor GC tanpa remembered set.
7. Apa syarat relokasi agar identitas tetap?
8. Buat urutan alokasi yang kehilangan temporary root.
9. Mengapa cleanup lock tidak bergantung finalizer?
10. Jelaskan batas uji Python.

## Kunci latihan

1. Identitas objek.
2. A menyimpan referensi kuat ke B.
3. Satu.
4. Ya melalui C.
5. Objek dapat direlokasi tanpa mengubah identitas bahasa.
6. Alokasi menyediakan ruang; koleksi menentukan objek yang boleh direklamasi.
7. Tidak jika referensi hasil masih valid.
8. Ownership kontrak tanggung jawab; GC mencari objek yang boleh dilepas menurut model.
9. Tidak.
10. Metadata dan fragmentasi.
11. {A,B,C}.
12. {B,C}.
13. Kosong.
14. {A,B}.
15. Tidak; reachability aproksimasi aman.
16. Objek aktif dapat dibebaskan.
17. Memori dipertahankan lebih lama.
18. Tidak.
19. Agar string yang tidak digunakan lagi dapat dikoleksi.
20. Menandai reachable dan mereklamasi yang tak ditandai.
21. Objek ditemukan paling banyak sekali.
22. Reset atau kelola epoch secara sah.
23. O(180) untuk instans ini, secara umum O(n+mR), tanpa klaim waktu nyata.
24. Masing-masing 1.
25. Ya jika tidak reachable melalui root.
26. Tidak; algoritme tambahan mungkin menangani siklus.
27. Belum ditemukan.
28. Ditemukan tetapi belum selesai diperiksa.
29. Referensi kuat telah diperiksa.
30. Tidak ada tepi kuat seperti itu dalam algoritme graf tetap.
31. Invarian rusak; objek putih reachable bisa terlewat.
32. Menandai target putih menjadi abu-abu.
33. Tepi tua→muda, misalnya remembered set O.
34. Tidak; observasi statistik bukan hukum.
35. Collector mungkin tidak mengetahui lokasi yang perlu diperbarui.
36. Mencegah relokasi objek tertentu selama kontrak pin.
37. Menjaga objek selama operasi yang dapat memicu koleksi sebelum publikasi.
38. Tidak secara universal.
39. Mengekspos kesalahan root dan lifetime pada banyak titik alokasi.
40. Durasi jeda individual vs laju pekerjaan keseluruhan.

## Kunci evaluasi

1. C dan D; A dan B reachable.
2. Basis root reachable; langkah menandai tetangga objek reachable memperpanjang lintasan.
3. Lintasan root ke putih mesti memiliki tepi pertama hitam→putih, kontradiksi.
4. Setiap count tetap 1; tidak ada pelepasan nol untuk memulai.
5. Semantik weak mengizinkan target dikoleksi tanpa kehilangan strong reachability.
6. Root tua→objek muda tunggal, jika tua tak diperiksa, muda tak ditemukan.
7. Semua referensi/handle diperbarui atau pinning sah; identitas bahasa tidak berubah.
8. Buat objek baru, belum pasang root, lakukan alokasi pemicu GC, objek baru tak ditemukan; daftarkan root sebelum alokasi kedua.
9. Waktu finalizer bukan jaminan deterministik dan lock dapat menahan progress.
10. Graf tetap dan minor sederhana; tidak menguji concurrency, relocation, weak ref runtime atau finalization.

Ketuntasan: 8/10, dengan bukti reachability dan bug temporary root benar.
