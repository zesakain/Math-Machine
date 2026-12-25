# Analisis dataflow global: informasi yang belum diketahui dan yang mungkin berubah

**Prasyarat:** Bab 8.1 A. Kita sekarang memperhatikan nilai, bukan hanya kumpulan definisi, dan menguji asumsi tentang memori.

## CTE08.06 — Constant propagation, lattice TOP/BOTTOM dan executable edge

*Propagation* berarti penyebaran. Analisis propagasi konstanta bertanya apakah suatu nilai sama pada semua eksekusi yang relevan.

Misalkan tipe nilai adalah bilangan bulat matematis. Kita gunakan kisi datar berikut:

```math
L=\{\bot\}\cup\{\mathrm{Const}(n):n\in\mathbb Z\}\cup\{\top\}.
```

BOTTOM ($\bot$) berarti belum ada bukti dari lintasan yang telah diperiksa. TOP ($\top$) berarti kita tidak dapat membuktikan satu konstanta. Keduanya bukan nilai masukan program. Khususnya, keduanya bukan nilai undef atau poison LLVM.

Urutannya adalah $\bot\preceq\mathrm{Const}(n)\preceq\top$. Dua konstanta berbeda tidak dapat diperbandingkan.

Gabungan dua fakta mengikuti aturan:

```math
\bot\vee a=a,\qquad
\top\vee a=\top,\qquad
\mathrm{Const}(a)\vee\mathrm{Const}(b)=
\begin{cases}\mathrm{Const}(a)&a=b,\\\top&a\ne b.\end{cases}
```

Meskipun bilangan bulat tidak berhingga, rantai naik pada satu komponen memiliki paling banyak dua kenaikan ketat. Ini disebut *finite height*, bukan himpunan berhingga.

### Menyaring tepi graf

Bayangkan blok E menetapkan kondisi benar, T menghasilkan 7, F menghasilkan 9, dan J menggabungkan kedua nilai dengan phi. Propagasi yang memasukkan semua tepi sintaktis mendapatkan TOP.

Jika E membuktikan bahwa hanya E→T mungkin dijalankan, phi di J hanya menggabungkan operand yang berasal dari tepi yang mungkin dilalui. Hasilnya 7.

Analisis *sparse conditional constant propagation* (SCCP) menghubungkan informasi nilai SSA dengan keterlaksanaan tepi. Kata *conditional* mengacu pada kondisi cabang; *sparse* mengacu pada pemanfaatan hubungan definisi-penggunaan.

Tetapkan parameter tak diketahui sebagai TOP. Jangan menyimpulkan cabang mustahil hanya karena kondisi masih BOTTOM pada iterasi awal. Pada penutupan, tepi yang ditemukan mungkin merupakan pendekatan atas tepi konkret, bukan sertifikat bahwa setiap tepi tersebut dapat tercapai.

Contoh berulang: phi awal 0 menerima 1 pada putaran berikutnya. Hasil gabungan berubah dari BOTTOM ke 0 lalu TOP. Fakta sebelumnya tidak boleh dipertahankan setelah bukti baru membatalkannya.

LLVM SCCP sungguhan jauh lebih kaya daripada kisi datar ini: ia mengenal rentang nilai dan penanganan undef. Jangan menggunakan penyederhanaan berikut sebagai deskripsi lengkap implementasinya.

## CTE08.07 — Worklist, monotonicity dan fixed point

*Worklist* adalah daftar pekerjaan yang belum selesai. *Monoton* berarti fungsi mempertahankan urutan: jika $a\preceq b$, maka $f(a)\preceq f(b)$.

Algoritme untuk analisis naik:

1. Inisialisasi nilai internal pada titik terbawah dan pasang fakta batas.
2. Masukkan node yang perlu diproses ke antrean.
3. Hitung fakta baru berdasarkan persamaannya.
4. Jika berubah, masukkan seluruh node dependen ke antrean.
5. Berhenti saat antrean kosong.

Invarian: setiap node yang tidak menunggu pekerjaan memenuhi persamaan terhadap nilai yang sudah tersedia. Setelah satu perubahan, semua persamaan yang mungkin terganggu harus dijadwalkan kembali.

Dengan fungsi transfer monoton, permulaan yang tepat dan kisi produk berhingga tinggi, perubahan ketat tidak berlanjut tanpa batas. Ketika tidak ada pekerjaan tersisa, semua persamaan terpenuhi: itulah titik tetap.

Untuk sistem naik pada batas tetap, induksi menunjukkan setiap aproksimasi tidak melampaui setiap solusi tetap lain. Jadi hasilnya titik tetap terkecil menurut urutan yang kita pilih.

Contoh: jika tiga variabel memiliki kisi datar, paling banyak enam kenaikan ketat terjadi pada ketiga komponen. Jumlah pemanggilan transfer bisa lebih besar karena pemanggilan yang tidak mengubah fakta.

Monoton saja tidak cukup pada tinggi tak berhingga. Fungsi $f(n)=n+1$ pada bilangan asli dengan urutan biasa tak pernah berhenti dari 0.

## CTE08.08 — Must vs may, intersection/union dan soundness

*May* berarti mungkin. *Must* berarti wajib terjadi. Untuk definisi yang mungkin mencapai titik, kita mencari pendekatan atas: semua kemungkinan nyata harus masuk dalam hasil.

Untuk ekspresi yang tersedia pada semua lintasan, kita mencari pendekatan bawah terhadap fakta yang benar-benar terjamin. Satu ekspresi tambahan yang keliru bisa menyebabkan transformasi berbahaya. Satu ekspresi yang belum ditemukan hanya mengurangi peluang optimasi.

Kedua analisis dapat memakai urutan inklusi himpunan; gabungan jalur untuk yang pertama berupa union dan untuk yang kedua berupa intersection. Buku lain membalik urutan informasi sehingga nama TOP dan BOTTOM berubah; makna semantis tidak boleh berubah.

Misalkan satu lintasan mempunyai $x=1,y=2$, lintasan lain $x=2,y=1$. Keduanya menghasilkan $x+y=3$. Analisis masing-masing variabel secara terpisah menggabungkan x serta y menjadi TOP sebelum menjumlahkan.

Mengevaluasi tiap lintasan baru menggabungkan hasil disebut *meet over paths*, sesuai konvensi kisi buku yang dipakai. Menyelesaikan persamaan lokal menghasilkan *fixed-point solution*. Fungsi monoton yang belum distributif tidak menjamin kedua hasil sama. Hasil TOP dalam contoh ini aman, tetapi kurang presisi.

## CTE08.09 — Alias analysis, memory effects dan interprocedural boundary

Alias berarti dua nama dapat menunjuk lokasi memori yang beririsan. Pertanyaan alias harus mencakup alamat awal dan ukuran akses. Dalam satu objek hidup, interval byte $[0,4)$ dan $[4,8)$ tidak beririsan, sedangkan $[0,4)$ dan $[2,6)$ beririsan.

LLVM membedakan NoAlias, MayAlias, PartialAlias dan MustAlias pada kueri tertentu. MayAlias bukan bukti bahwa konflik pasti terjadi. MustAlias menyatakan alamat awal sama pada kueri yang relevan; ukuran berbeda masih perlu diperhitungkan.

Mod/Ref menanyakan apakah operasi dapat menulis atau membaca lokasi terkait. Mengetahui fungsi tidak membaca memori tidak otomatis membuktikan bahwa ia tidak menulis.

### Mengapa SSA skalar belum cukup

Satu load membaca nilai dari alamat p. Store berikutnya melalui q mungkin mengubah lokasi p. Load kedua hanya dapat memakai nilai load pertama jika efek pertengahan tidak merusak bukti (serta syarat akses, volatilitas, atomik dan legalitas lainnya terpenuhi).

MemorySSA LLVM menyusun informasi memori secara intraprosedural. MemoryDef dapat mengubah memori atau memberlakukan pengurutan; MemoryUse memakai keadaan memori; MemoryPhi menggabungkan versi yang mungkin mencapai titik. Walker dapat memakai analisis alias untuk mencari pengubah yang relevan. Ini bukan pengganti semantik memori.

Ringkasan efek fungsi dapat menyatakan bahwa pemanggilan hanya membaca memori atau hanya menyentuh daerah tertentu. Atribut memory(none) membatasi akses memori, tetapi tidak dengan sendirinya membuktikan terminasi, tiadanya exception atau legalitas spekulasi.

Analisis antarprosedur memakai graf panggilan dan ringkasan. Rekursi dapat membentuk komponen siklik sehingga ringkasan perlu mencapai titik tetap. Pemanggilan eksternal atau target tidak diketahui perlu aproksimasi konservatif kecuali ada kontrak sah. Analisis peka konteks membedakan konteks panggilan; analisis tidak peka konteks menggabungkannya.

## CTE08.10 — Dataflow verification dan counterexample

*Soundness* berarti setiap fakta yang kita pakai sesuai klaim semantisnya. Uji berikut bukan bukti soundness produksi: ini menguji solver mainan terhadap persamaan dan lintasan konkret kecil. Nilai None menyatakan BOTTOM, string "?" menyatakan TOP. Bilangan bulat menyatakan konstanta.

<!-- python-test: cte08-worklist-sccp -->
```python
def join(a, b):
    if a is None:
        return b
    if b is None or a == b:
        return a
    return "?"

def diamond(cond):
    edges, value = set(), None
    while True:
        old = (edges.copy(), value)
        if cond in (1, "?"):
            edges.update({("E", "T"), ("T", "J")})
        if cond in (0, "?"):
            edges.update({("E", "F"), ("F", "J")})
        for block, const in [("T", 7), ("F", 9)]:
            if (block, "J") in edges:
                value = join(value, const)
        if old == (edges, value):
            return edges, value

for c, concrete in [(0, {9}), (1, {7}), ("?", {7, 9})]:
    _, v = diamond(c)
    expected = next(iter(concrete)) if len(concrete) == 1 else "?"
    assert v == expected
assert diamond(None) == (set(), None)
assert join(join(None, 0), 1) == "?"
from collections import deque
def reaching(order):
    succ = {0: [1], 1: [2], 2: [1, 3], 3: []}
    pred = {i: [j for j in succ if i in succ[j]] for i in succ}
    out = {i: set() for i in succ}
    q = deque(order)
    while q:
        i = q.popleft()
        incoming = set().union(*(out[j] for j in pred[i]))
        new = incoming | ({i} if i in (0, 2) else set())
        if new != out[i]:
            out[i] = new
            q.extend(succ[i])
    for i in succ:
        assert out[i] == set().union(*(out[j] for j in pred[i])) | (
            {i} if i in (0, 2) else set())
    return out
assert reaching([0, 1, 2, 3]) == reaching([3, 2, 1, 0])
assert reaching([0, 1, 2, 3])[3] == {0, 2}
```

Uji solver dengan menghapus pembaruan tepi cabang, mengubah union menjadi intersection, atau lupa menjadwalkan ulang successor. Uji negatif semestinya menangkap perubahan yang salah pada contoh yang dirancang tepat. Tidak semua perubahan salah akan terdeteksi oleh kumpulan kecil ini.

### Referensi dan batas materi

- K39 MIT 6.035 Spring 2010, [L10](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/be85c47286095ba746869450318469a7_MIT6_035S10_lec10.pdf), [L11–12](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/33e32fb76d8c4189826ae843a4602ca3_MIT6_035S10_lec11_12.pdf), lattice, monotonicity, penyelesaian analisis dan ketelitian.
- K41 Cornell CS4120, [Dataflow](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes/dataflow/), persamaan, worklist dan available copies.
- K40 LLVM 21.1.8 (2078da43e25a4623cab2d0d60decddf709aaea28), [SCCPSolver.cpp](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/lib/Transforms/Utils/SCCPSolver.cpp), markEdgeExecutable, visitPHINode dan solveWhileResolvedUndefs; [AliasAnalysis](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/AliasAnalysis.rst); [MemorySSA](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/MemorySSA.rst); [LangRef](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst), memory effects dan undef/poison.

## Latihan

1. Gabungkan BOTTOM dengan konstanta 8.
2. Gabungkan Const(4) dengan Const(4).
3. Gabungkan Const(4) dengan Const(5).
4. Gabungkan TOP dengan BOTTOM.
5. Berapa tinggi maksimum rantai ketat satu komponen kisi datar?
6. Cabang kondisi salah menghasilkan nilai 12, benar 4. Kondisi diketahui salah; hasil phi?
7. Pada soal sebelumnya kondisi TOP; hasil phi?
8. Pada soal sebelumnya kedua hasil 4; kondisi TOP. Hasil phi?
9. Apakah BOTTOM pada kondisi membuktikan blok tidak dapat dicapai?
10. Phi loop menerima 5 mula-mula dan 5 dari backedge. Hasil?
11. Phi loop menerima 5 mula-mula dan 6 dari backedge. Hasil?
12. Berapa maksimum kenaikan ketat empat komponen kisi datar?
13. Transfer $f(S)=S\cup\{a\}$ monoton?
14. Transfer komplemen pada semesta dua elemen monoton menurut inklusi?
15. Jika definisi di node berubah, node mana harus dijadwalkan?
16. Apakah antrean kosong cukup bila ada persamaan yang tidak pernah dijadwalkan?
17. Titik tetap $f(S)=S\cup\{b\}$ dari kosong?
18. Titik tetap fungsi identitas dari kosong?
19. Apakah jumlah transfer selalu sama dengan jumlah perubahan fakta?
20. Mengapa $f(n)=n+1$ tidak berhenti dari 0?
21. Dua jalur membawa definisi {a,b} dan {b,c}. May join?
22. Dua jalur membawa ekspresi tersedia {a,b} dan {b,c}. Must join?
23. May analysis kehilangan satu definisi yang benar-benar mungkin. Aman?
24. Must analysis kehilangan satu fakta yang sungguh terjamin. Aman?
25. Jalur 1 menghasilkan $(x,y)=(2,5)$, jalur 2 $(5,2)$. Nilai jumlah tiap jalur? Hasil analisis komponen?
26. Mengapa membedakan tepi sintaktis dan tepi mungkin?
27. Apakah interval [8,12) dan [12,16) beririsan?
28. Interval [8,16) dan [11,15) beririsan berapa byte?
29. Dua akses beralamat awal sama berukuran 2 dan 8. Sama ukuran?
30. MayAlias membuktikan dua alamat sama?
31. Mod tanpa Ref berarti apa?
32. Apakah readonly membuktikan pemanggilan pasti terminasi?
33. Store q di antara dua load p, overlap belum diketahui. Boleh hapus load kedua?
34. Apakah MemoryPhi membuktikan setiap versi incoming benar-benar terjadi?
35. Graf panggilan A→B→A memerlukan apa dalam ringkasan?
36. Dua panggilan fungsi mendapat konstanta berbeda. Ringkasan context-insensitive bisa kehilangan apa?
37. Mutasi tes: join konstanta berbeda menjadi konstanta pertama. Kasus pembeda?
38. Mutasi tes: abaikan cabang salah. Kasus pembeda?
39. Mutasi tes: hilangkan penjadwalan kembali. Mengapa urutan balik membantu?
40. Apakah 40 pengujian membuktikan semua CFG LLVM benar?

## Evaluasi

1. Jelaskan kisi dengan tiga komponen dan batas kenaikannya.
2. Phi dari dua tepi berisi 11 dan 23. Tepi kedua belum diketahui, lalu mungkin. Tunjukkan perubahannya.
3. Buktikan union dengan himpunan tetap monoton.
4. Sebuah worklist selesai tetapi satu persamaan gagal. Kesimpulan?
5. Buat contoh must yang tidak sound.
6. Jelaskan contoh korelasi yang meleset dari propagasi per variabel.
7. Tentukan overlap [0,9),[6,13).
8. Sebutkan dua alasan independen mengapa memory(none) tidak cukup untuk spekulasi.
9. Apa pemeriksaan minimal jika ringkasan fungsi eksternal belum tersedia?
10. Bedakan pembuktian soundness dan uji mutasi.

## Kunci latihan

1. Konstanta 8; belum ada bukti lain.
2. Const(4).
3. TOP.
4. TOP.
5. Dua kenaikan: BOTTOM menuju konstanta menuju TOP.
6. 12; hanya tepi salah yang relevan.
7. TOP, karena 12 dan 4 berbeda.
8. Const(4).
9. Tidak; fakta belum cukup dan bisa berkembang.
10. Const(5) jika kedua tepi terlaksana.
11. TOP.
12. Delapan.
13. Ya, inklusi tetap terpelihara.
14. Tidak; himpunan kosong berada di bawah himpunan penuh, hasilnya terbalik.
15. Seluruh node yang bergantung pada fakta tersebut, langsung atau melalui propagasi.
16. Tidak. Invarian penjadwalan harus dipenuhi.
17. Himpunan {b}.
18. Kosong; bukan satu-satunya solusi.
19. Tidak; pemanggilan tanpa perubahan juga terjadi.
20. Rantai kenaikan tak berhingga; tinggi domain tidak terbatas.
21. {a,b,c}.
22. {b}.
23. Tidak, aproksimasi atas dilanggar.
24. Ya terhadap klaim fakta yang tersisa, tetapi kurang presisi.
25. Kedua jumlah 7, analisis komponen menghasilkan TOP.
26. Salah satu tepi sintaktis bisa mustahil sehingga menggabungkannya mengurangi presisi.
27. Tidak.
28. Empat byte: offset 11,12,13,14.
29. Tidak; alamat sama bukan identitas seluruh cakupan.
30. Tidak; kemungkinan konflik belum dapat dihapus.
31. Operasi mungkin menulis tetapi tidak membaca lokasi kueri.
32. Tidak.
33. Belum, bukti efek memori tidak cukup.
34. Tidak, ia menggabungkan versi yang mungkin mencapai blok.
35. Penyelesaian siklik sampai titik tetap yang aman.
36. Hubungan nilai masuk dengan hasil dari masing-masing konteks.
37. diamond('?') semestinya TOP.
38. diamond(0) semestinya 9.
39. Node diolah sebelum masukan tersedia dan perlu diproses kembali.
40. Tidak, pengujian terbatas bukan bukti universal.

## Kunci evaluasi

1. Setiap komponen bisa naik dua kali; total enam perubahan ketat komponen.
2. BOTTOM menuju 11 lalu TOP setelah tepi kedua mendapat bukti.
3. Jika $A\subseteq B$, setiap elemen $A\cup C$ berada di $B\cup C$.
4. Invarian penjadwalan atau transfer rusak, bukan bukti fixed point.
5. Pada jalur A ekspresi tersedia, jalur B tidak; memakai union membuat klaim keliru.
6. Pasangan (3,8) dan (8,3) selalu berjumlah 11, tetapi penggabungan variabel memberi TOP.
7. [6,9), panjang 3.
8. Terminasi dan exception belum dijamin.
9. Gunakan efek konservatif; jangan optimalkan berdasarkan kontrak yang tidak diketahui.
10. Pembuktian menjamin klaim dalam model; uji mutasi menilai apakah kasus tertentu mendeteksi perubahan salah.

**Ketuntasan:** minimal 8/10 evaluasi dan perbaiki setiap kesalahan soundness sebelum lanjut.
