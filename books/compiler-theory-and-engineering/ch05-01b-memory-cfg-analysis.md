# Bab 5.1 B — Memori, verifikasi dan analisis graf kendali

**Tujuan.** Kita akan memeriksa sebuah program dari dua sisi. Pertama, apakah instruksinya mematuhi kontrak representasi? Kedua, apakah perubahan yang diusulkan tetap mempertahankan perilakunya?

Graf kendali yang kecil sekalipun dapat memiliki jalur yang tidak pernah dijalankan, jalur yang bertemu kembali, dan putaran dengan beberapa pintu masuk. Nama blok saja tidak cukup untuk mengetahui hal-hal tersebut.

Bagian ini merupakan fondasi bagi SSA dan optimasi berikutnya. Kita belajar analisis yang dapat diperiksa, bukan langsung memakai paket optimasi tanpa mengetahui prasyaratnya.

## CTE05.06 — Memory load/store, address dan alias

### Alamat bukan isi

Kata *load* berarti memuat dan *store* berarti menyimpan. Alamat adalah informasi mengenai lokasi suatu objek. Nilai adalah data yang disimpan atau dihitung.

Pada IR sederhana, kita dapat menulis urutan berikut:

```text
p = address(slotA)
store p, 12
x = load p
store p, 18
y = load p
```

Sesudah urutan ini, `x` tetap 12 dan `y` adalah 18. Nilai yang sudah dimuat tidak otomatis mengikuti perubahan memori.

Kita perlu mengetahui ukuran akses, rentang lokasi, masa hidup objek, dan aturan penyelarasan alamat. Pada LLVM IR, tipe yang dibaca tersedia pada instruksi `load`; argumen `ptr` tidak menetapkan tipe elemen tersendiri.

Operasi `getelementptr` (GEP) menghitung alamat berdasarkan tipe sumber dan indeks. Ia bukan operasi pembacaan memori.

Berikut fungsi lengkap untuk mengilustrasikan perbedaan. Kita menyimpan pada elemen kedua suatu array lokal, lalu membaca kembali.

<!-- llvm-ir-test: cte05-gep-load-store -->
```llvm
define i32 @main() {
entry:
  %a = alloca [2 x i32]
  %p = getelementptr [2 x i32], ptr %a, i64 0, i64 1
  store i32 37, ptr %p
  %v = load i32, ptr %p
  %ok = icmp eq i32 %v, 37
  %code = select i1 %ok, i32 0, i32 1
  ret i32 %code
}
```

Indeks pertama, 0, memilih objek array yang menjadi dasar. Indeks kedua, 1, memilih elemen berikutnya. Offset sebenarnya mengikuti tata letak target.

Instruksi `alloca` menyediakan ruang objek selama pemanggilan fungsi dalam contoh ini. Membaca elemen lain sebelum menulisnya bukan bagian dari kontrak contoh.

### Alias dan rentang akses

*Alias* berasal dari Latin *alias*, yang bermakna "dengan cara atau nama lain". Dalam analisis memori, dua ekspresi alamat dapat merujuk kepada lokasi yang bertumpang tindih, walaupun nama sementara mereka berbeda.

Misalkan suatu model menggunakan rentang byte setengah terbuka. Akses pertama menempati $[8,12)$, akses kedua $[11,15)$.

Irisannya adalah $[11,12)$; jadi kedua akses beririsan pada byte 11. Sebaliknya $[8,12)$ dan $[12,16)$ tidak beririsan.

Perhatikan bahwa membuktikan alamat awal tidak sama belum cukup untuk menyatakan seluruh rentang akses tidak beririsan.

Sekarang amati:

```text
a = load p
store q, 99
b = load p
```

Bila operasi penyimpanan melalui `q` dapat mengubah isi yang dibaca melalui `p`, mengganti `b` dengan `a` belum tentu benar.

Analisis alias dapat memberikan informasi pasti tidak beririsan, pasti merujuk sama pada kondisi yang relevan, atau informasi konservatif bahwa irisan belum dapat disangkal. Ada juga kasus irisan parsial.

Keputusan konservatif bukanlah bukti bahwa irisan benar-benar terjadi. Ia adalah pengakuan bahwa bukti pemisahan belum tersedia.

Bahkan bukti pemisahan lokasi tidak sendirian mencukupi untuk semua optimasi. Akses volatil, atomik, pemanggilan fungsi, dan perubahan masa hidup objek mempunyai aturan tambahan.

LLVM mensyaratkan penyelarasan yang dinyatakan cocok dengan alamat yang digunakan. Menjanjikan penyelarasan yang terlalu besar dapat menyebabkan perilaku tak terdefinisi. Nilai penyelarasan bukan perintah bagi alamat agar memperbaiki dirinya.

### Apa yang harus diperiksa?

Untuk menggantikan pembacaan kedua dengan nilai lama, mulailah dari pertanyaan berikut.

1. Apakah kedua pembacaan berada pada jalur yang sesuai dan mengacu kepada lokasi serta tipe pembacaan yang sepadan?
2. Adakah penyimpanan atau pemanggilan di antaranya yang dapat mengubah lokasi tersebut?
3. Apakah akses valid dan objek masih hidup?
4. Apakah aturan efek, volatil, dan atomik mengizinkan penggantian ini?

Pertanyaan pertama berkaitan dengan graf kendali. Pertanyaan berikutnya berkaitan dengan memori dan kontrak efek. Keduanya diperlukan.

## CTE05.07 — IR verification, undefined/poison boundary

### Tiga lapisan pemeriksaan

*Verify* berarti memastikan kebenaran terhadap suatu syarat. Pemeriksa IR tidak harus menyelesaikan semua pertanyaan tentang setiap eksekusi program.

- Parser memeriksa apakah representasi tekstual dapat dibaca.
- Verifier memeriksa aturan struktur IR, termasuk tipe dan hubungan definisi dengan penggunaan.
- Analisis semantik memeriksa fakta tentang perilaku, misalnya apakah suatu alamat valid ketika dipakai.

Misalkan suatu blok menuliskan nilai hanya pada cabang kiri, tetapi blok gabungan memakai nilai itu tanpa mekanisme pemilihan dari kedua cabang. Ini dapat melanggar aturan dominasi definisi dalam SSA.

Namun program bertipe benar yang membaca pointer tidak valid dapat tetap melewati banyak pemeriksaan struktur. Keberhasilan verifier tidak membuktikan semua penggunaan pointer aman.

### Undef, poison dan freeze

Dalam LLVM, *undefined behavior* (UB) adalah keadaan di luar kontrak semantik yang dijanjikan. Jangan menafsirkannya sebagai sekadar hasil acak yang aman diamati.

`undef` menunjukkan ketidakpastian pola bit pada penggunaan nilai. Penggunaan berbeda tidak dijamin mengamati pilihan yang sama. Penggunaannya tidak dianjurkan bila representasi yang lebih tepat tersedia.

`poison` adalah nilai yang dapat muncul sebagai akibat pelanggaran kontrak suatu operasi. Banyak operasi meneruskan poison. Jika poison digunakan dalam posisi tertentu, seperti kondisi branch atau alamat pembacaan memori, eksekusi mengalami UB segera.

Perhatikan contoh ilustratif, tidak dimaksudkan dijalankan sebagai pengujian:

```llvm
%a = add i8 127, 1
%b = add nsw i8 127, 1
```

Instruksi pertama menghasilkan pola bit untuk 128 modulo 256. Bila ditafsirkan sebagai bilangan bertanda 8-bit, pola itu menunjukkan -128.

Pada instruksi kedua, `nsw` berarti *no signed wrap*. Rentang bilangan bertanda 8-bit adalah -128 hingga 127. Penjumlahan 127 dan 1 melanggar kontrak `nsw`, sehingga hasilnya poison.

Penanda `nuw` berlaku untuk batas tak bertanda. Jangan menambah salah satu penanda jika prasyaratnya belum terbukti.

`freeze` menghentikan ketidakpastian tertentu: untuk operand undef atau poison, ia memilih sebuah nilai tetap dalam satu eksekusi instruksi itu. Penggunaan hasil dinamis tersebut melihat pilihan yang sama. Pemanggilan instruksi freeze pada iterasi lain tidak harus memilih nilai yang sama.

Jika operand telah terdefinisi, freeze tidak mengubah nilainya.

Membekukan pointer poison tidak melegalkan dereferensi. Membekukan hasil penjumlahan poison juga tidak memulihkan hasil matematika yang diinginkan. Ini bukan teknik penanganan kesalahan aplikasi.

Instruksi `select` merupakan salah satu pengecualian propagasi poison: operand nilai yang tidak dipilih tidak dengan sendirinya meracuni hasil. Jangan menggeneralisasikan pengecualian ini kepada semua instruksi.

### Kontrak yang benar

Kita memisahkan fakta yang diberikan pemrogram, fakta yang telah dibuktikan analisis, dan fakta yang belum diketahui.

Sebuah transformasi memperoleh kebebasan hanya dari kontrak yang benar-benar berlaku. Ia tidak boleh mengarang prasyarat agar optimasi tampak sah.

## CTE05.08 — Dominator, immediate dominator dan dominance frontier

### Semua jalur, bukan satu jalur

*Dominate* berakar pada Latin *dominari*, menguasai. Dalam CFG, simpul $d$ mendominasi simpul $v$ apabila setiap jalur dari entry $s$ menuju $v$ melewati $d$.

Kita batasi analisis pada himpunan simpul yang dapat dicapai dari $s$. Tanpa batas ini, pernyataan tentang semua jalur ke simpul yang tidak dapat dicapai menjadi benar secara kosong.

Gunakan CFG berikut.

```text
       s
      / \
     a   b
      \ /
       j
       |
       h <---+
      / \    |
     x   t --+
```

Simpul `x` adalah exit. Panah dari `t` kembali ke `h`.

Sebelum mencapai `j`, kita dapat melewati `a` atau `b`. Jadi keduanya tidak mendominasi `j`. Simpul `j` mendominasi `h`, `t`, dan `x` karena semua jalur tersebut melewatinya.

### Persamaan himpunan

Tulis $D(v)$ untuk dominator simpul $v$ dan $P(v)$ untuk predecessor yang dapat dicapai.

```math
D(s)=\{s\}.
```

```math
D(v)=\{v\}\cup\bigcap_{p\in P(v)}D(p),\qquad v\ne s.
```

Mengapa menggunakan irisan? Setiap jalur menuju $v$ harus masuk melalui salah satu predecessor. Syarat "setiap jalur" menuntut fakta yang berlaku pada semua kemungkinan predecessor tersebut.

Buat tabel awal yang memasukkan seluruh simpul pada setiap himpunan selain entry. Ulangi persamaan, sambil mempertahankan $D(s)$, sampai tidak terjadi perubahan.

Setiap pembaruan hanya dapat membuang kandidat dominator. Karena graf dan himpunannya berhingga, iterasi pasti berhenti.

Bukti ketepatan dapat diperiksa dengan jalur yang menghindari suatu kandidat $d$. Jika ada jalur dari $s$ ke $v$ tanpa $d$, penolakan $d$ menyebar dari entry sepanjang jalur tersebut melalui irisan. Sebaliknya, dominator asli tidak pernah dibuang: selain simpul itu sendiri, dominator asli mendominasi setiap predecessor yang dapat dicapai. Invariant ini berlaku sejak inisialisasi.

Hasil contoh:

| Simpul | Himpunan dominator |
|---|---|
| s | s |
| a | s, a |
| b | s, b |
| j | s, j |
| h | s, j, h |
| t | s, j, h, t |
| x | s, j, h, x |

### Pohon dominator

Dominasi merupakan urutan parsial pada simpul reachable. Refleksif karena setiap jalur ke $v$ berakhir di $v$. Transitif karena mendominasi dominator berarti turut dilewati. Antisimetris: bila dua simpul berbeda saling mendominasi, ambil jalur sederhana dari entry menuju salah satunya. Simpul lain harus muncul lebih dahulu. Prefiks jalan menuju simpul yang muncul lebih dahulu menghindari simpul yang belakangan, sehingga salah satu klaim dominasi gugur.

Lebih kuat lagi, semua dominator suatu simpul membentuk rantai. Ambil jalur sederhana dari entry ke $v$. Misalkan dominator $a$ muncul sebelum dominator $b$. Bila ada jalur menuju $b$ yang menghindari $a$, sambungkan dengan ekor jalur sederhana dari $b$ ke $v$. Akan diperoleh jalur menuju $v$ yang menghindari $a$, sebuah kontradiksi.

Karena itu terdapat tepat satu dominator ketat terdekat bagi setiap simpul selain entry. Inilah *immediate dominator* atau `idom`. Hubungan induknya membentuk pohon berakar pada entry.

Pada contoh, induk `j` adalah `s`, bukan `a` atau `b`. Induk `h` adalah `j` dan induk `t` adalah `h`.

Pohon dominator bukan CFG. Sisi `s -> j` dalam pohon dominator tidak berarti program memiliki branch langsung dari `s` ke `j`.

### Frontier

*Frontier* adalah batas. Dominance frontier mengidentifikasi tempat dominasi mencapai predecessor tetapi tidak lagi secara ketat menguasai blok berikutnya.

```math
DF(d)=\{v:\exists p\in P(v),\ d\in D(p),\ (d\notin D(v)\ \lor\ d=v)\}.
```

Syarat terakhir penting: suatu simpul dapat berada dalam frontier dirinya sendiri jika ada sisi kembali yang sesuai.

Pada contoh, $DF(a)=DF(b)=\{j\}$ dan $DF(t)=DF(h)=\{h\}$. Simpul `h` merupakan lokasi pertemuan jalur masuk dari `j` dan jalur kembali dari `t`.

Di SSA, frontier membantu menentukan lokasi penggabungan definisi. Kita nanti juga perlu memperhitungkan definisi yang baru disisipkan dan kegunaan nilai. Frontier sendirian bukan algoritma SSA lengkap.

## CTE05.09 — Natural loop, back edge dan reducibility

### Putaran dengan kepala tunggal

Dalam konteks dominator, sisi $u\to h$ disebut *back edge* bila $h$ mendominasi $u$. Nama ini tidak ditentukan oleh letak simpul pada gambar atau oleh nomor blok.

Natural loop dari back edge tersebut memiliki header $h$. Mulai dari $\{h,u\}$, telusuri seluruh predecessor reachable dari $u$, berhenti ketika mencapai $h$. Jangan mengembangkan predecessor dari $h$.

Hasilnya adalah himpunan terkecil yang memuat kedua ujung sisi dan tertutup terhadap predecessor selain header.

Pada contoh sebelumnya, sisi $t\to h$ menghasilkan natural loop $\{h,t\}$. Simpul `j` adalah bagian yang mendahului loop, bukan anggota loop.

Mengapa header menjadi pintu masuk tunggal? Setiap simpul anggota selain header mempunyai jalur menuju $u$ yang tidak melewati header sebelum tiba di $u$. Jika ada jalan masuk dari luar himpunan tanpa header, langkah mundur akan memasukkan predecessor itu. Lebih jauh, jalan masuk yang menghindari header akan bertentangan dengan dominasi header terhadap $u$.

Untuk self-loop $h\to h$, loop alaminya cukup $\{h\}$. Jika beberapa back edge menuju header sama, kita dapat menggabungkan loop yang terkait untuk membentuk wilayah loop dengan header itu.

Natural loop tidak harus merupakan SCC maksimal. Loop dapat bersarang di dalam daerah siklik yang lebih besar.

### Reducibility

CFG yang dapat direduksi (*reducible*) dapat, pada graf reachable dengan satu entry, diuji dengan menghapus seluruh back edge menurut dominasi dan memeriksa bahwa graf sisanya asiklik.

Contoh kontra:

```text
s -> a -> b -> x
s -> b -> a -> x
```

Ada siklus $a\to b\to a$. Entry dapat masuk langsung ke `a` maupun `b`. Karena itu tidak satu pun mendominasi yang lain, sehingga kedua sisi siklus tersebut bukan back edge menurut definisi dominasi.

Menghapus seluruh back edge dominasi tidak menghilangkan siklus ini. CFG tidak reducible. Ini tidak berarti representasinya otomatis salah; beberapa strategi analisis loop saja tidak dapat menggunakan asumsi satu header.

Istilah back edge dalam DFS memiliki definisi lain, yakni sisi menuju leluhur yang masih aktif saat penelusuran, dan jangan disamakan secara umum dengan back edge dominasi.

### Program penguji analisis

Kode berikut memakai himpunan Python dan graf kecil. Ia menguji hasil dengan cara kedua yang independen: menghapus satu simpul dan memeriksa ketercapaian. Ini merupakan model pembelajaran, bukan implementasi LLVM.

<!-- python-test: cte05-dominators-cfg -->
```python
def reachable(graph, root, forbidden=None):
    seen, todo = set(), [root]
    while todo:
        v = todo.pop()
        if v == forbidden or v in seen:
            continue
        seen.add(v)
        todo.extend(graph[v])
    return seen

def analyze(graph, root):
    nodes = reachable(graph, root)
    pred = {v: {u for u in nodes if v in graph[u]} for v in nodes}
    dom = {v: set(nodes) for v in nodes}
    dom[root] = {root}
    while True:
        new = {root: {root}}
        for v in nodes - {root}:
            new[v] = {v} | set.intersection(*(dom[p] for p in pred[v]))
        if new == dom:
            break
        dom = new
    idom = {}
    for v in nodes - {root}:
        strict = dom[v] - {v}
        choices = [d for d in strict if strict <= dom[d]]
        assert len(choices) == 1
        idom[v] = choices[0]
    frontier = {
        d: {v for v in nodes
            if any(d in dom[p] for p in pred[v])
            and (d == v or d not in dom[v])}
        for d in nodes
    }
    backs = [(u, h) for u in nodes for h in graph[u] if h in dom[u]]
    loops = {}
    for u, h in backs:
        members, todo = {h}, [u]
        while todo:
            v = todo.pop()
            if v in members:
                continue
            members.add(v)
            todo.extend(pred[v])
        loops[u, h] = members
    for v in nodes:
        assert dom[v] == {d for d in nodes if v not in reachable(graph, root, d)}
    return dom, idom, frontier, loops

g = {"s": ["a", "b"], "a": ["j"], "b": ["j"], "j": ["h"],
     "h": ["t", "x"], "t": ["h"], "x": [], "dead": ["h"]}
d, i, f, loops = analyze(g, "s")
assert "dead" not in d
assert d["t"] == {"s", "j", "h", "t"}
assert i["j"] == "s" and i["h"] == "j"
assert f["a"] == {"j"} and f["b"] == {"j"}
assert f["t"] == {"h"} and f["h"] == {"h"}
assert loops == {("t", "h"): {"t", "h"}}

bad = {"s": ["a", "b"], "a": ["b", "x"],
       "b": ["a", "x"], "x": []}
d, i, f, loops = analyze(bad, "s")
assert d["a"] == {"s", "a"} and d["b"] == {"s", "b"}
assert not loops
self_loop = {"s": ["h"], "h": ["h"]}
assert analyze(self_loop, "s")[3] == {("h", "h"): {"h"}}
```

Algoritma ini sengaja mudah dibaca, bukan paling cepat. Untuk graf besar, implementasi industri menggunakan struktur dan algoritma yang lebih efisien. Pengujian penghapusan simpul tetap berguna sebagai pemeriksa lambat pada contoh kecil.

## CTE05.10 — CFG transformation dan preservation

### Perubahan graf yang dapat dipertanggungjawabkan

*Preservation* berarti pemeliharaan: sesuatu yang relevan tetap berlaku setelah transformasi.

Misalkan branch memiliki kondisi konstan benar yang terdefinisi. Kita dapat menghapus sisi menuju cabang salah. Sesudah itu, hitung kembali reachable. Blok yang tidak dapat dicapai dalam model CFG lengkap tidak berkontribusi pada eksekusi yang dimulai dari entry.

Tetapi CFG baru harus tetap konsisten. Bila blok gabungan memiliki phi, hapus argumen yang berasal dari sisi yang dihapus sesuai aturan IR. Perbarui informasi predecessor, penggunaan nilai, serta hasil analisis lama yang tidak lagi sah.

Penghapusan sebuah sisi tidak selalu membuat blok tujuan tidak dapat dicapai; mungkin masih ada sisi masuk lain.

### Pemisahan sisi

Dalam CFG berikut, sebuah sisi dapat dipecah dengan blok kosong:

```text
a -> j
a -> k -> j
```

Baris pertama adalah keadaan lama. Baris kedua adalah keadaan baru. Blok `k` hanya meneruskan kendali ke `j`.

Untuk model sederhana, setiap eksekusi yang awalnya melalui sisi itu sekarang melakukan satu langkah administratif tambahan sebelum mencapai `j`. Nilai dan efek tidak berubah.

Bila `j` mempunyai phi, sumber incoming untuk sisi ini perlu diganti dari `a` ke `k`, dengan nilai yang sama. Dalam CFG nyata, jumlah sisi dan aturan exceptional edge, alamat blok, serta metadata juga perlu diperhatikan.

Jangan menghapus suatu instruksi hanya karena hasilnya tidak dipakai. Store, panggilan berefek, atau instruksi yang dapat memengaruhi perilaku teramati memerlukan analisis lain.

### Bukti lokal dan pengujian

Untuk model sederhana, buktikan pemetaan langkah antara CFG lama dan CFG baru:

1. Identifikasi sisi atau urutan instruksi yang diganti.
2. Nyatakan prasyarat semantik dan struktural.
3. Pastikan nilai, urutan efek yang teramati, dan kemungkinan berhenti atau tidak berhenti dipertahankan menurut kontrak.
4. Verifikasi ulang struktur CFG/IR.
5. Perbarui atau hitung kembali dominator dan informasi loop.
6. Uji jalan normal dan kasus batas dengan pembanding perilaku.

Misalnya, menghapus branch yang diketahui benar sah dalam model sederhana hanya apabila kondisinya bukan poison atau undef dan penghapusan tidak membuang efek evaluasi sebelumnya.

Uji terbatas memberikan bukti untuk masukan yang diuji. Argumen preservation menentukan mengapa transformasi juga berlaku untuk masukan lain yang memenuhi prasyarat.


## Latihan bertahap

**Alamat dan efek.**

1. Setelah store 4, load, store 6, load pada alamat sama, tentukan dua hasil.
2. Apakah dua nama pointer yang berbeda membuktikan pemisahan objek?
3. Tentukan irisan byte $[5,9)$ dan $[8,10)$.
4. Tentukan irisan byte $[5,9)$ dan $[9,13)$.
5. Apakah GEP membaca isi memori?
6. Sebutkan fakta selain alamat yang diperlukan untuk load valid.
7. Dalam load p, store q, load p, kapan alias menghalangi penggantian?
8. Mengapa bukti pemisahan pointer saja tidak cukup untuk memindahkan operasi volatil?

**Verifikasi dan nilai.**

9. Apakah IR yang berhasil diparse pasti well-formed?
10. Apakah verifier menjamin pointer tidak dangling?
11. Hitung pola bit hasil add 8-bit biasa dari 255 dan 2.
12. Apakah add nuw 8-bit dari 255 dan 2 menghasilkan nilai terdefinisi?
13. Apakah add nsw 8-bit dari 100 dan 25 overflow?
14. Apakah add nsw 8-bit dari 100 dan 30 overflow?
15. Dua penggunaan undef: apakah harus sama?
16. Apa jaminan dua penggunaan hasil dinamis freeze yang sama?

**Graf contoh.** Gunakan graf $s\to a,b$, $a,b\to j$, $j\to h$, $h\to t,x$, $t\to h$.

17. Apakah s mendominasi t?
18. Apakah a mendominasi j?
19. Tentukan $D(a)$.
20. Tentukan $D(h)$.
21. Tentukan $D(x)$.
22. Tentukan idom(j).
23. Tentukan idom(x).
24. Tentukan DF(b).
25. Tentukan DF(h).
26. Tentukan DF(s).
27. Sebutkan back edge dominasi.
28. Tentukan himpunan natural loop.

**Variasi graf dan transformasi.**

29. Tambahkan simpul mati z dengan sisi z ke h. Apakah dominator h berubah?
30. Dalam graf $s\to a$, $a\to b$, $b\to a,x$, tentukan loop alamiah.
31. Dalam graf $s\to a,b$, $a\to b$, $b\to a$, adakah back edge dominasi antara a dan b?
32. Apakah graf pada soal 31 reducible?
33. Dalam graf $s\to h$, $h\to h,x$, tentukan natural loop.
34. Dalam graf $s\to a,b$, $a\to j$, $b\to j$, hapus sisi s ke b. Blok mana menjadi unreachable?
35. Apakah j ikut menjadi unreachable pada soal 34?
36. Bila sebuah phi di j sebelumnya memiliki incoming a dan b, apa penyesuaiannya setelah blok b dihapus?
37. Pecah sisi a ke j memakai k. Apa label predecessor baru bagi incoming yang bersangkutan?
38. Apakah store tanpa hasil yang digunakan otomatis dapat dibuang?
39. Mengapa dominator perlu diperiksa kembali sesudah penghapusan sisi?
40. Apakah hasil uji sepuluh input membuktikan ekuivalensi semua program?

## Pembahasan latihan

1. Hasil pertama 4, berikutnya 6. Load mengambil nilai saat itu.
2. Tidak; kedua nama dapat memuat alamat sama atau rentang beririsan.
3. $[8,9)$, tepat satu byte.
4. Kosong; ujung kanan rentang pertama tidak termasuk.
5. Tidak. GEP hanya menghitung alamat.
6. Misalnya ruang objek yang dapat diakses, ukuran, masa hidup dan penyelarasan.
7. Jika store mungkin mengubah lokasi yang dibaca. Informasi belum pasti tidak cukup untuk mengabaikan store.
8. Aturan volatil membatasi jumlah dan urutan akses sesama operasi volatil. Pemisahan lokasi bukan izin bebas.
9. Tidak. Parser dan verifier memeriksa lapisan berbeda.
10. Tidak. Masa hidup dapat bergantung pada eksekusi dan masukan.
11. $257\bmod256=1$.
12. Tidak. Kontrak tanpa unsigned wrap dilanggar dan hasil poison.
13. Tidak. 125 masih dalam rentang bertanda.
14. Ya. 130 melampaui 127; hasil poison.
15. Tidak ada jaminan demikian.
16. Keduanya mengamati nilai yang sama dari hasil eksekusi freeze tersebut.
17. Ya, semua jalur dimulai dari s.
18. Tidak; jalur s,b,j menghindari a.
19. $\{s,a\}$.
20. $\{s,j,h\}$.
21. $\{s,j,h,x\}$.
22. s, sebab hanya s mendominasi j secara ketat.
23. h, dominator ketat terdekat.
24. $\{j\}$, karena b mendominasi predecessor b tetapi bukan j.
25. $\{h\}$, sisi t ke h memenuhi syarat frontier diri sendiri.
26. Kosong; s mendominasi secara ketat semua simpul lain, dan tidak ada sisi kembali ke s.
27. t ke h.
28. $\{h,t\}$.
29. Tidak. z tidak reachable, sehingga tidak ikut menjadi kandidat predecessor dalam persamaan.
30. Back edge b ke a, loop $\{a,b\}$.
31. Tidak; keduanya dapat dicapai langsung tanpa yang lain.
32. Tidak, siklusnya tetap ada setelah semua back edge dominasi dibuang.
33. $\{h\}$.
34. b; sebelumnya satu-satunya jalan masuk berasal dari s.
35. Tidak; s,a,j masih ada.
36. Hapus incoming b, kemudian sederhanakan phi jika aturan IR dan penggunaan nilai mengizinkan.
37. k. Nilai incoming yang semula diangkut tetap sama.
38. Tidak; store dapat mengubah memori yang dibaca kemudian.
39. Penghapusan sisi menghapus kemungkinan jalur, sehingga simpul lain dapat mulai mendominasi lokasi yang sebelumnya dapat dicapai dengan menghindarinya.
40. Tidak. Itu bukti empiris terbatas, bukan bukti universal.

## Evaluasi mandiri

Kerjakan tanpa melihat pembahasan. Setiap soal bernilai 4 (total 40). Target 32; ulangi bagian yang belum dipahami, terutama soal yang melibatkan kontrak.

1. Dalam model byte, pembacaan pertama pada $[16,24)$, store pada $[22,26)$, dan pembacaan kedua pada $[16,24)$. Buktikan apakah pemisahan rentang cukup untuk menghapus pembacaan kedua.
2. Sebuah frontend menuliskan align 16 pada alamat yang hanya diketahui berpenyelarasan 4. Jelaskan dua kemungkinan penilaian dan tindakan konservatif.
3. Hitung hasil add biasa 8-bit dari 248 dan 15. Jelaskan pengaruh nuw. Jika operand dipahami sebagai bertanda, tentukan apakah nsw dilanggar.
4. Jelaskan mengapa verifier tidak membuktikan keamanan pembacaan dan freeze tidak menyelesaikan dangling pointer.
5. Gunakan graf $s\to a,b$, $a\to c$, $b\to c$, $c\to d$, $d\to c,x$. Hitung seluruh himpunan dominator.
6. Dari graf soal 5 tentukan idom(c), idom(x), DF(a), DF(c), dan loop alamiah.
7. Tambah sisi s ke d pada graf soal 5. Jelaskan dominasi c atas d, status sisi d ke c, dan reducibility.
8. Pada graf $s\to p$, $p\to q,r$, $q\to j$, $r\to j$, buktikan p mendominasi j tetapi q tidak.
9. Pecah sisi q ke j dengan blok k pada soal 8. Jika phi di j mempunyai nilai masuk u dari q dan v dari r, tuliskan nilai dan label sesudah perubahan. Jelaskan preservation.
10. Dalam CFG yang menampilkan kondisi konstan salah, cabang benar memanggil fungsi dan cabang salah langsung kembali. Berikan prasyarat untuk membuang cabang benar dan tiga pemeriksaan setelah transformasi.

## Pembahasan evaluasi

**1.** Irisan keduanya tidak kosong:

```math
[16,24)\cap[22,26)=[22,24).
```

Store dapat mengubah dua byte yang dibaca. Bukti pemisahan tidak tersedia. Dalam model ini, penghapusan pembacaan kedua hanya mungkin melalui fakta tambahan, misalnya nilai yang ditulis tidak mengubah hasil pembacaan. Tidak dapat menyimpulkan dari alamat saja.

**2.** Alamat aktual mungkin kebetulan memenuhi align 16, tetapi mungkin hanya kelipatan 4. Apabila eksekusi melanggar align 16, kontrak LLVM dilanggar. Frontend hendaknya menyatakan 4 apabila itulah jaminan yang benar, bukan menebak 16 dari tipe atau harapan kinerja.

**3.** Penjumlahan biasa menghasilkan:

```math
(248+15)\bmod256=7.
```

Untuk nuw, 263 di luar rentang 0 hingga 255, jadi hasil poison. Dalam penafsiran bertanda, 248 merupakan pola -8, sehingga $-8+15=7$ tidak overflow. nsw tidak dilanggar.

**4.** Verifier memeriksa kontrak struktur IR, bukan semua fakta runtime. Pointer dapat menunjuk objek yang telah berakhir lifetime-nya. Freeze tidak menciptakan objek atau memulihkan masa hidup; bahkan pointer poison yang dibekukan tidak menjadi dereferenceable.

**5.** Hasil persamaan irisan:

| Simpul | Dominator |
|---|---|
| s | s |
| a | s, a |
| b | s, b |
| c | s, c |
| d | s, c, d |
| x | s, c, d, x |

Dua jalur ke c membantah dominasi a maupun b. Semua jalan menuju d melalui c dan semua jalan menuju x melalui d.

**6.** idom(c) adalah s, idom(x) adalah d. $DF(a)=\{c\}$; $DF(c)=\{c\}$ karena sisi d ke c dan c mendominasi d. Loop alamiah $\{c,d\}$ dengan header c.

**7.** Sisi baru s ke d menghindari c; c tidak lagi mendominasi d. Sisi d ke c bukan back edge dominasi. Sebaliknya c ke d tetap bukan back edge karena ada jalur s,a,c tanpa d. Siklus c,d tetap ada setelah penghapusan back edge dominasi. Graf irreducible.

**8.** Satu-satunya jalan keluar s menuju p. Setiap jalur ke j melalui p. Tetapi jalur s,p,r,j menghindari q. Jadi p mendominasi j dan q tidak.

**9.** Incoming menjadi u dari k dan v dari r. Jalur q,k,j mengangkut nilai u yang lama. Bila k benar-benar hanya meneruskan tanpa efek, pilihan phi dan seluruh hasil jalur tetap sesuai. Verifikasi ulang predecessor dan nilai yang tersedia pada sisi tersebut.

**10.** Kondisi harus diketahui salah dan terdefinisi. Penghitungan ini tidak boleh menyingkirkan efek evaluasi yang sebelumnya wajib terjadi. Cabang benar boleh dibuang jika blok terkait memang tidak mempunyai jalan masuk lain dalam model graf lengkap. Periksa terminator dan predecessor, perbaiki phi/penggunaan nilai, lalu hitung ulang analisis serta uji hasil dan efek jalur yang tersisa.

## Jejak sumber dan batas

- **K39** MIT 6.035, Spring 2010, [Lecture 5](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/9cf8420476f3f673410b3b11e2bf029b_MIT6_035S10_lec05.pdf) bagian IR memori, [Lecture 6](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/275980aad79ddb35c3872f07019d3278_MIT6_035S10_lec06.pdf) slide 49–55 untuk pembacaan/penyimpanan, [Lecture 8](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/d721fd455e62d93610141e7c3f22186a_MIT6_035S10_lec08.pdf) slide 34–39 dan 68–74 untuk CFG dan transformasi kecil.
- **K40** LLVM 21.1.8, revisi tetap [LangRef.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst), bagian Well-Formedness (baris awal), Undefined Values dan Poison Values (4769–5030), add (9985–10042), load/store (11248 dan 11389), getelementptr (11747), select dan freeze (12943–13070). Periksa juga aturan target sebelum menggeneralisasikan contoh memori.
- **K41** Cornell CS4120, [Reaching definitions and SSA](https://www.cs.cornell.edu/courses/cs4120/2022sp/notes/reachdef/), bagian Dominators, Dominator dataflow analysis, dan dominance frontiers; [Lecture 26: Control Flow Analysis](https://www.cs.cornell.edu/courses/cs4120/2019sp/lectures/26cflow/lec26-sp19.pdf), hlm. 1–4 untuk dominance dan natural loop. Definisi frontier di catatan pertama memakai uraian informal yang perlu diperjelas untuk header loop. [Cornell CS6120, Lesson 5](https://www.cs.cornell.edu/courses/cs6120/2025fa/lesson/5/) menyatakan syarat dominasi *ketat* dengan eksplisit.

Definisi, contoh, kode, argumentasi dan soal dalam bab ini ditulis baru sebagai bahan pembelajaran. Analisis program contoh dibatasi oleh model graf biasa dan instruksi yang dinyatakan. Tidak diklaim telah mengimplementasikan seluruh verifier LLVM, model konkurensi, alias analysis LLVM, penanganan exception, SSA construction atau algoritma loop optimization produksi. Pembahasan lanjutan akan membangun lapisan tersebut secara bertahap.
