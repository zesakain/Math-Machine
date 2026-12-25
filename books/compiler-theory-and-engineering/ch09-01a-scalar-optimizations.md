# Optimasi skalar tanpa mengubah kontrak program

## CTE09.01 — Optimization legality, as-if dan observable behavior

Optimasi bukan sekadar mengganti instruksi menjadi bentuk lebih pendek. Kata legal berarti transformasi mempertahankan kontrak semantis yang berlaku.

Prinsip *as-if* berarti implementasi dapat memakai cara lain selama perilaku teramati yang wajib dipertahankan tidak berubah. Pada bahasa atau IR tertentu, kontrak tersebut mencakup hasil yang ditentukan, efek I/O, akses volatile yang teramati, perilaku atomik dan pengurutan yang diwajibkan.

Jika suatu program memiliki perilaku tak terdefinisi (UB), kontraknya berbeda dari program yang seluruh operasinya terdefinisi. Jangan menggunakan UB sebagai izin untuk menghapus jaminan eksekusi yang seharusnya tetap terdefinisi.

Dalam LLVM, poison adalah nilai yang dapat merambat melalui banyak operasi dan menimbulkan UB ketika dipakai dalam konteks tertentu. Undef memiliki aturan pemilihan nilai tersendiri; freeze memberikan satu pilihan stabil bila operand undef/poison. Kedua istilah bukan sinonim bilangan sewenang-wenang pada setiap operasi.

Contoh: dalam model bilangan bulat matematis, $x+0=x$. Untuk i32 add LLVM tanpa flag, operasi menggunakan aritmetika modulo. Identitas ini tetap berlaku bagi operand konkret. Namun pembenaran transformasi LLVM juga perlu memperhitungkan semantik operand nonkonkret dan flag.

### Legalitas berbeda dari keuntungan

Mengganti fungsi yang sama hasilnya dengan kode berukuran dua kali lipat bisa legal tetapi merugikan. Ukur biaya dengan model yang jelas. Jangan menduga waktu fisik dari jumlah instruksi IR saja.

## CTE09.02 — Constant folding/propagation dan algebraic simplification

*Folding* berarti menghitung operasi yang operandnya sudah konstanta; propagasi mencari konstanta di titik penggunaan. Penyederhanaan aljabar memakai identitas yang sah pada tipe dan semantik yang ditentukan.

Contoh:

```math
a=6,\quad b=a+4,\quad c=3b
```

Propagasi a lalu folding b memperoleh 10. Propagasi b lalu folding c memperoleh 30.

Pada i8 tanpa flag aritmetika, $250+10$ menghasilkan 4 karena modulo 256. Jika add memiliki nsw atau nuw, syarat flag harus dipenuhi; contoh nuw menimbulkan poison karena overflow unsigned. Ini tidak boleh dilipat menjadi 4 dengan alasan modulo biasa jika flag menjanjikan sebaliknya.

Penyederhanaan $x/x=1$ memerlukan setidaknya jaminan pembagi tidak nol dalam model biasa. Pada pembagian signed lebar tetap, nilai signed minimum dibagi −1 juga bermasalah; pada floating point, infinity dan NaN menuntut analisis lain.

Untuk IEEE floating point, mengganti $(a+b)+c$ dengan $a+(b+c)$ tidak otomatis sah: pembulatan dapat berbeda. Fast-math flags LLVM mengubah kontrak tertentu; setiap flag harus dinilai secara individual, bukan dipakai sebagai izin semua transformasi.

## CTE09.03 — Dead code elimination dan dead store boundary

Instruksi mati adalah instruksi yang dapat dihilangkan karena tidak dibutuhkan untuk perilaku yang harus dijaga. Nilai SSA tidak dipakai belum membuktikan instruksi boleh dihapus.

Misalkan tiga instruksi aritmetika total tanpa efek menghasilkan a dan b, tetapi hanya a yang dipakai untuk return. Instruksi yang menghasilkan b boleh membuangnya dalam model ini. Jika b menggunakan c yang juga menjadi tak terpakai, eliminasi dapat berantai.

Store mati berbeda. Store pertama mungkin tertimpa seluruhnya oleh store kedua sebelum ada pengamatan yang relevan. Perlu bukti tentang lokasi, ukuran, ketercapaian, jalur exception dan efek lain.

Contoh: store empat byte pada offset nol diikuti store empat byte pada offset nol. Jika tidak ada pembacaan di antaranya, kedua operasi nonvolatile/nonatomic valid dan hasil pertama tidak dapat diamati di jalur lain, store pertama berpotensi mati. Jika store kedua hanya dua byte, dua byte lain masih dapat diperlukan.

## CTE09.04 — CSE/GVN dan dominance

*Common subexpression elimination* (CSE) berarti memakai kembali hasil ekspresi yang sama. *Global value numbering* (GVN) mencoba membuktikan kesetaraan nilai melampaui persamaan sintaktis sederhana.

Misalkan a dan b nilai SSA konkret. Dua penjumlahan a+b dengan tipe, flag dan semantik yang sama dapat diberi nomor nilai sama dalam model aritmetika total. Penggunaan kembali juga harus tersedia di titik penggunaan.

Dominasi: node D mendominasi N bila setiap lintasan dari entry ke N melalui D. Definisi hasil di D dapat dipakai di N jika syarat definisi dan semantik dipenuhi.

Pada CFG berlian, ekspresi yang hanya dihitung di cabang kiri tidak mendominasi join. Kita tidak boleh langsung mengganti kalkulasi di join dengan definisi cabang kiri. Bila kedua cabang menghitung hasil sama, phi atau transformasi penempatan lain mungkin memberi jalan, tetapi bukan substitusi langsung tanpa bukti.

Load bergantung pada keadaan memori. Kesamaan alamat dan tipe saja belum cukup untuk GVN melewati store yang mungkin mengubah isi.

## CTE09.05 — Copy propagation, CFG simplification dan jump threading

Propagasi salinan mengganti penggunaan hasil salinan dengan nilai asal yang sah. Dalam SSA, pertimbangkan tipe, dominasi, dan penggunaan phi pada tepi tertentu. Dalam program variabel mutable, salinan sebelumnya dapat menjadi usang ketika sumber diubah.

CFG simplification menyederhanakan graf aliran kendali. Jika kondisi cabang terbukti konstan, tepi lain dapat dilepas dan operand phi harus diperbarui. Blok yang hanya berisi lompatan bisa digabung sesuai syarat pendahulu dan penerus.

*Jump threading* memakai fakta yang diketahui pada lintasan tertentu untuk melewati pengujian yang hasilnya sudah diketahui. Contoh: dari cabang benar pada kondisi SSA p, blok berikutnya kembali menguji p; jika nilai p sama dan kondisi terdefinisi, jalur tersebut tidak memerlukan pengujian kedua. Pada cabang lain pengujian mungkin tetap diperlukan.

Jangan menghapus komputasi efek samping yang dilakukan sebelum pengujian kedua. Pada phi, pemetaan tepi harus dijaga.

### Uji model aritmetika total dan DCE

Uji berikut menggunakan model ekspresi bilangan bulat tak terbatas, tanpa pemanggilan, memori, poison atau exception. Ia membandingkan hasil untuk masukan kecil, bukan membuktikan pass LLVM.

<!-- python-test: cte09-scalar-model -->
```python
def ev(t, env):
    if isinstance(t, int):
        return t
    if isinstance(t, str):
        return env[t]
    op, a, b = t
    a, b = ev(a, env), ev(b, env)
    return a+b if op == "+" else a*b

def fold(t):
    if not isinstance(t, tuple):
        return t
    op, a, b = t
    a, b = fold(a), fold(b)
    if isinstance(a, int) and isinstance(b, int):
        return ev((op,a,b), {})
    if op == "+" and b == 0:
        return a
    if op == "*" and b == 1:
        return a
    return op,a,b

trees = [("+", ("*", "x", 1), ("+", 4, 6)),
         ("*", ("+", "x", 0), ("*", 2, 3))]
for t in trees:
    for x in range(-12, 13):
        assert ev(t, {"x": x}) == ev(fold(t), {"x": x})
assert fold(trees[0]) == ("+", "x", 10)
# signed/unsigned modulo model differs from mathematical int
assert (250+10) % 256 == 4
assert 250+10 != 4
```

### Referensi

K39 [MIT 6.035 L9](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/646551e794a46c21a5e504a4a15fe52a_MIT6_035S10_lec09.pdf) dan [L10](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/be85c47286095ba746869450318469a7_MIT6_035S10_lec10.pdf), optimasi blok, nomor nilai dan dataflow. K40 LLVM 21.1.8, [LangRef](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst), Poison Values, Undefined Values, freeze, add, sdiv, Fast-Math Flags, volatile/atomic memory dan phi; [Passes](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/Passes.rst), dce, adce, instcombine, gvn, simplifycfg dan jump-threading. Daftar dokumentasi pass bukan jaminan lengkap setiap versi.

## Latihan

1. Sebutkan perbedaan legal dan profitable.
2. Program menghitung hasil benar tetapi kehilangan output I/O. Legal?
3. Apakah jumlah instruksi IR merupakan bukti latency?
4. Apa fungsi freeze untuk operand poison/undef?
5. Apakah UB sama dengan hasil numerik tak diketahui?
6. Hitung hasil a=8,b=a+7,c=2b.
7. Hitung i8 add 249+12 tanpa flag.
8. Hitung i8 add nuw 249+12.
9. Apakah x/x=1 sah untuk x=0?
10. Apakah asosiasi ulang floating point selalu sah?
11. Lipat $3(7+4)$ pada integer matematis.
12. Lipat $(-4+1)\cdot 2$.
13. Apa beda folding dan propagation?
14. Nilai instruksi hasil panggilan tidak dipakai tetapi panggilan menulis file. Hapus?
15. Nilai total aritmetika tanpa efek tak dipakai. Hapus?
16. a hanya dipakai b, b tidak dipakai. Apa akibat DCE b?
17. Store pertama offset 0 ukuran 8, kedua offset 0 ukuran 4. Berapa byte pertama tidak ditimpa?
18. Store pertama sebelum load yang membacanya. Mati?
19. Volatile store tertimpa. Hapus karena mati?
20. Apa yang perlu dibuktikan pada store dengan dua jalur keluar?
21. Ekspresi a+b dihitung dua kali dengan SSA sama. Faktor lain?
22. Definisi di entry dan penggunaan di blok reachable. Mendominasi?
23. Definisi hanya di cabang kiri, join memiliki cabang kanan juga. Mendominasi join?
24. Apa peran phi untuk join?
25. Dua add sama tetapi satu nsw, satu tanpa flag. Boleh identifikasi tanpa syarat?
26. Dua load alamat sama dengan store unknown di antaranya. Kesetaraan?
27. CSE menyamakan ekspresi apa?
28. GVN hanya mengenali sintaks sama?
29. a=x; x=5; gunakan a. Ganti dengan x sekarang?
30. a adalah salinan dari SSA x. Penggunaan a bisa diganti x?
31. Branch konstan true. Apa tepi yang tersisa?
32. Setelah menghapus tepi phi, apa yang harus diperbarui?
33. Cabang pertama true pada p dan pengujian kedua p SSA. Hasil kedua?
34. Apakah fakta p di jalur true berlaku pada jalur false?
35. Boleh melewati store di antara pengujian p berulang?
36. Uji model pohon ekspresi menghasilkan nilai sama semua x −12..12. Bukti universal?
37. Ubah folding x+0 menjadi 0. Masukan pembeda?
38. Ubah modulo i8 menjadi modulo 128. Kasus pembeda?
39. Apa risiko menyalin nilai load lama setelah pemanggilan eksternal?
40. Sebutkan urutan tindakan saat branch dihapus.

## Evaluasi

1. Rancang alasan menolak optimasi aritmetika yang menghapus output.
2. Hitung i8 254+7 dengan dan tanpa nuw.
3. Berikan counterexample x/x menjadi 1.
4. Jelaskan beda DCE dan DSE.
5. Jika store kedua menimpa semua byte tetapi jalur exception keluar sebelum store kedua, apa masalah?
6. Buktikan definisi satu cabang tidak mendominasi join berlian.
7. Apakah memori SSA skalar memastikan load sama?
8. Tunjukkan transformasi copy propagation tidak sah pada variabel mutable.
9. Branch khusus p=true mengarah blok yang menguji p lagi. Apa syarat threading?
10. Mengapa verifier dan pengujian diferensial saling melengkapi?

## Kunci latihan

1. Legal menjaga kontrak; profitable berarti menguntungkan model biaya.
2. Tidak bila output itu wajib teramati.
3. Tidak, perlu model/ukur target.
4. Menghasilkan pilihan stabil sesuai semantik LLVM.
5. Tidak; kontraknya berbeda.
6. a=8,b=15,c=30.
7. 5.
8. Poison karena overflow unsigned.
9. Tidak dalam model pembagian biasa.
10. Tidak, pembulatan dan nilai khusus.
11. 33.
12. −6.
13. Folding menghitung operasi konstanta, propagation menyebarkan fakta konstanta.
14. Tidak dari fakta tersebut.
15. Ya pada model yang diberikan.
16. a dapat menjadi kandidat bila tidak ada efek lain.
17. 4.
18. Tidak dari alasan overwrite setelah load.
19. Tidak hanya karena nilai tertimpa.
20. Tidak ada pengamatan relevan pada seluruh jalur yang membutuhkan bukti.
21. Tipe, flags, dominasi dan semantik yang sama.
22. Ya.
23. Tidak.
24. Mengambil operand sesuai tepi masuk.
25. Tidak; semantik overflow dapat berbeda.
26. Belum terbukti.
27. Ekspresi yang terbukti memberi nilai sama dan tersedia.
28. Tidak, bertujuan menyimpulkan kesetaraan nilai yang lebih umum.
29. Tidak secara umum karena x mutable.
30. Jika tipe dan dominasi sesuai, ya.
31. Tepi true.
32. Operand incoming yang terkait tepi tersebut.
33. True pada jalur tersebut jika p terdefinisi.
34. Tidak.
35. Tidak semata karena p sudah diketahui.
36. Bukan; hanya kasus yang diuji.
37. x=1.
38. 250+0: hasil benar 250, salah 122.
39. Pemanggilan mungkin mengubah memori.
40. Perbarui CFG, phi dan analisis yang perlu dibatalkan; verifikasi IR.

## Kunci evaluasi

1. Kontrak I/O wajib dipertahankan; kesamaan return tidak memadai.
2. Tanpa flag 5; nuw poison.
3. x=0; floating infinity juga bukan 1.
4. DCE menghapus komputasi mati; DSE membuktikan efek store tidak lagi dapat diamati.
5. Store pertama mungkin masih dapat diamati pada jalur tersebut.
6. Ada lintasan entry melalui cabang lain ke join tanpa melewati definisi.
7. Tidak, perlu bukti efek alias/pengurutan/akses.
8. a=x; x=x+1; return a, mengganti a dengan x mengubah hasil.
9. p sama, semantik cabang sah, efek pertengahan dan phi dipertahankan.
10. Verifier memeriksa struktur/aturan IR; tes membandingkan perilaku kasus model, tidak membuktikan seluruh semantik.

**Ketuntasan:** 8/10 dan seluruh kesalahan legalitas diperbaiki.
