# Optimasi loop dan antarfungsi

## CTE09.06 — LICM, loop preheader dan speculation

LICM (*loop-invariant code motion*) memindahkan komputasi yang nilainya tetap selama putaran loop. *Invariant* ialah sifat yang tetap berlaku. Preheader ialah blok di luar loop yang mengarah ke header melalui satu tepi; biasanya dibentuk agar penempatan operasi sebelum loop lebih mudah.

Misalkan f dan g adalah bilangan integer matematis yang tetap. Loop menambahkan $f+g$ ke total setiap iterasi. Memindahkan $f+g$ sebelum loop mempertahankan hasil dan dapat mengurangi pengulangan. Namun ada dua pertanyaan yang berbeda:

1. Apakah nilainya memang invariant?
2. Apakah legal mengeksekusinya lebih awal, termasuk ketika loop tidak pernah masuk?

Jika komputasi berupa $a/b$ dan loop tidak dijalankan saat b nol, pemindahan tak bersyarat dapat memperkenalkan operasi tak terdefinisi. Ini masalah spekulasi. Kita dapat mempertahankan pelindung, atau membuktikan kondisi aman, bukan hanya memeriksa operand invariant.

Load yang beralamat tetap belum tentu menghasilkan nilai tetap jika loop menulis lokasi alias. Atribut pemanggilan juga harus cukup untuk legalitas, bukan sekadar tidak adanya modifikasi memori.

Analisis LLVM tentang loop safety dan MemorySSA membantu keputusan itu; LICM bukan sekadar pemindahan teks.

## CTE09.07 — Loop induction, strength reduction dan canonicalization

Variabel induksi mengikuti pola sepanjang putaran. Misalnya $i_0=0$ dan $i_{k+1}=i_k+1$. Maka $i_k=k$, terbukti dengan induksi.

Ekspresi afin $v_k=6i_k+11$ memenuhi:

```math
v_{k+1}=6(i_k+1)+11=v_k+6.
```

Kita dapat menjaga nilai v dan memperbaruinya dengan penambahan. Ini *strength reduction*: mengganti bentuk operasi dengan bentuk lain yang diperkirakan lebih murah. Ia tidak menjamin operasi penambahan selalu lebih cepat pada target nyata.

Contoh dengan indeks mulai 3 dan langkah 2:

```math
i_k=3+2k,\qquad 7i_k-4=17+14k.
```

Nilai awal 17, increment 14. Menggunakan increment 7 akan keliru karena langkah i adalah 2.

Untuk IR lebar tetap, overflow, poison flag dan fakta no-wrap menentukan apakah identitas aljabar tetap legal. Pointer bukan integer bebas: provenance, batas objek dan atribut inbounds GEP perlu dijaga. Jangan mengasumsikan ukuran elemen tanpa layout target.

Canonicalization mengubah struktur menjadi bentuk standar yang memudahkan analisis, misalnya loop preheader dan bentuk latch tertentu jika syarat transformasinya terpenuhi. Loop-simplify, LCSSA dan indvars adalah nama pass atau konsep terkait LLVM; mereka tidak identik dengan semua optimasi loop.

## CTE09.08 — Loop unroll, vectorization dan cost model

Unroll menyalin badan loop beberapa kali dalam satu iterasi baru. Untuk n nonnegatif dan faktor u positif:

```math
n=u\lfloor n/u\rfloor +(n\bmod u).
```

Bagian utama melaksanakan u operasi per putaran; bagian sisa menangani $n\bmod u$. Dengan n=11 dan u=4, dua putaran utama memproses delapan elemen, tiga elemen diproses pada tail.

Vectorization mengubah beberapa operasi menjadi operasi vektor bila semantiknya kompatibel. *SIMD* berarti satu instruksi melayani beberapa data. Legalitas memerlukan analisis ketergantungan, akses memori, alias, dan pengurutan operasi. Reduksi floating point membutuhkan perhatian terhadap asosiasi ulang; tail tidak boleh mengakses elemen di luar batas.

Contoh kontra: $A[i]=A[i-1]+1$. Setiap iterasi membutuhkan hasil putaran sebelumnya. Menganggap semua lane independen menghasilkan nilai salah. Algoritme prefix khusus dapat memproses ketergantungan dengan cara lain, tetapi bukan vectorization langsung.

### Model biaya kecil

Anggap badan loop memiliki biaya model 5 per iterasi dan pengujian/pembaruan loop biaya 2 per iterasi. Untuk n=12 dan faktor 4:

```math
C_{\rm scalar}=12(5+2)=84,\qquad
C_{\rm unroll}=12(5)+3(2)=66.
```

Ini mengabaikan setup, tail, register pressure, code size dan cache. Jika spill menghabiskan 25, biaya model menjadi 91, lebih besar daripada scalar. Model hanya ilustrasi, bukan hasil benchmark.

Loop interchange/tiling mengubah urutan iterasi atau membagi domain menjadi blok. Tujuannya dapat meningkatkan pemakaian kembali data, tetapi ketergantungan harus diuji; mengubah nesting bisa mengubah urutan efek atau solusi recurrence.

## CTE09.09 — Inlining, interprocedural summaries dan LTO

Inlining mengganti pemanggilan dengan versi tubuh fungsi yang sesuai. Ini membuka peluang konstanta, DCE dan simplifikasi; overhead panggilan mungkin berkurang. Namun ukuran kode dapat tumbuh, register pressure dapat berubah, dan exception handling, lifetime, ABI, atribut serta kontrak lain tetap harus dijaga.

Contoh model fungsi total $g(x)=2x+3$. Pada panggilan g(4), inlining menghasilkan $2(4)+3$ kemudian folding menjadikannya 11. Dalam tubuh fungsi nyata, pemanggilan mungkin memiliki efek selain return; jangan menghapusnya berdasarkan contoh ini.

Analisis interprocedural menggunakan ringkasan mod/ref, kemungkinan target panggilan, atau fakta argumen/return. Ringkasan dapat kehilangan presisi ketika semua panggilan disatukan. Rekursi tidak dapat di-inline tak terbatas; diperlukan batas dan pemilihan biaya.

LTO (*link-time optimization*) memanfaatkan informasi lintas unit yang tersedia pada tahap link. LLVM ThinLTO memakai ringkasan dan impor fungsi untuk skalabilitas; ini bukan berarti semua kode eksternal selalu tersedia. Simbol yang dapat diinterposisi atau kontrak link tertentu membatasi kesimpulan.

## CTE09.10 — Optimization pipeline, phase order dan differential verification

Pipeline ialah urutan pass. Urutan dapat memengaruhi hasil: inlining membuka peluang folding, folding cabang dapat membuka CFG simplification, DCE membersihkan hasil yang tak diperlukan. Satu pass dapat memunculkan pekerjaan baru untuk pass lain.

Analisis yang tersimpan harus dibatalkan atau diperbarui bila transformasi merusak validitasnya. Pass manager mengatur hubungan ini sesuai kontrak pass. Pengulangan pass harus memiliki strategi berhenti, bukan asumsi bahwa setiap perubahan selalu menuju ukuran kode terkecil.

Verifikasi diferensial membandingkan observasi yang didefinisikan pada program asli dan transformasi untuk masukan yang dipilih. Jangan menjadikan hasil UB sebagai oracle nilai tertentu. Verifier LLVM juga tidak membuktikan dua program ekuivalen; ia memeriksa aturan IR.

### Laboratorium loop

Pengujian Python berikut memakai bilangan bulat matematis dan list biasa. Pengujian menguji tail, n=0, recurrence afin, serta contoh ketergantungan loop. Ia tidak menjalankan LICM, vectorizer atau unroller LLVM.

<!-- python-test: cte09-loop-model -->
```python
def baseline(a):
    out = []
    for i in range(len(a)):
        out.append(a[i]+(7*(3+2*i)-4))
    return out

def reduced_unrolled(a, u):
    assert u > 0
    out, v = [], 17
    n = len(a)
    for start in range(0, n-n%u, u):
        for j in range(u):
            out.append(a[start+j]+v)
            v += 14
    for i in range(n-n%u, n):
        out.append(a[i]+v)
        v += 14
    return out

for n in range(24):
    a = [i*i-3*i for i in range(n)]
    for u in range(1, 9):
        assert baseline(a) == reduced_unrolled(a,u)

def dependent(a):
    b=a.copy()
    for i in range(1,len(b)):
        b[i]=b[i-1]+1
    return b
def wrong_independent(a):
    return a[:1]+[v+1 for v in a[:-1]] if a else []
assert dependent([3,0,0]) == [3,4,5]
assert wrong_independent([3,0,0]) == [3,4,1]
```

### Referensi

- K39 MIT 6.035 [L13](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/57e66cfc08c1211c4220eb322768f338_MIT6_035S10_lec13.pdf), dependensi dan scheduling; [L14](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/bbb58e097b8692298fcd4bfce4622b11_MIT6_035S10_lec14.pdf), unrolling; [L15](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/4bbcb8256a8065813db6a876da096352_MIT6_035S10_lec15.pdf), strength reduction, induction variable, LICM/SIMD; [L18](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/30e968e7054ce5538e8515126a61967e_MIT6_035S10_lec18.pdf), optimasi memori dan reuse. Contoh loop di L15 perlu memeriksa kondisi awal dan langkah berdasarkan ukuran elemen; contoh kita memakai indeks abstrak yang benar.
- K41 Cornell CS4120 [Control flow](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes/cflow/), dominance, loop dan LICM.
- K40 LLVM 21.1.8 [Passes](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/Passes.rst), licm, indvars, loop-unroll, loop-vectorize, inline, loop-simplify, lcssa; [LangRef](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst), GEP, arithmetic flags dan linkage. Nama pass dan pipeline tepat perlu diverifikasi pada versi yang dipakai.

## Latihan

1. Apa itu invariant loop?
2. Apa fungsi preheader?
3. Loop kosong dan pembagi nol. Boleh hoist pembagian tanpa bukti?
4. Load p alamat tetap, loop menulis q unknown. Invariant?
5. Apakah memory(none) membuktikan call aman dispekulasikan?
6. Jika i mulai 0 langkah 1, hitung 5i+9 pada k=3.
7. i mulai 4 langkah 3, v=2i+7. Awal dan increment?
8. i mulai 2 langkah −1, v=9i−3. Awal dan increment?
9. v awal 10 increment 8, k=4. Nilai?
10. Buktikan v=ai+b untuk increment i=d.
11. Apa masalah menganggap pointer integer bebas?
12. Apakah strength reduction selalu lebih cepat?
13. Apa tujuan canonicalization?
14. n=13,u=4. Putaran utama dan tail?
15. n=3,u=8. Putaran utama dan tail?
16. n=0,u=5. Putaran utama dan tail?
17. n=32,u=8. Putaran utama dan tail?
18. Buktikan jumlah elemen utama+tail sama n.
19. Loop A[i]=A[i−1]+2 independen?
20. A[i]=2B[i] pada array berbeda. Apakah bukti independensi cukup tanpa info alias?
21. n=20 biaya badan 3, kontrol 2. Scalar?
22. Soal sebelumnya unroll 5, abaikan overhead tail/setup. Biaya?
23. Tambah overhead spill 40 pada biaya unroll tadi. Lebih murah?
24. Mengapa tail SIMD diperlukan?
25. Apakah interchange loop selalu sah untuk write-dependent?
26. g(x)=3x−2. Inlining g(5) dan fold?
27. Satu fungsi dipanggil 100 kali. Apakah harus inline semuanya?
28. Rekursi tak terbatas di-inline menghasilkan?
29. Ringkasan context-insensitive bisa kehilangan apa?
30. LTO menjamin seluruh dynamic library tersedia?
31. ThinLTO berbeda dari menggabungkan semua tubuh secara naif karena?
32. Apakah linkage/interposition dapat menghambat inlining?
33. Urutkan peluang: inline, folding, DCE.
34. CFG berubah, dominator tree lama dipakai. Risiko?
35. Apakah verifier membuktikan hasil program sama?
36. Apakah pengujian UB memberi oracle numerik tetap?
37. n=9,u=4, berapa iterasi badan dalam tes utama?
38. Input [3,0,0] recurrence +1 dari sebelumnya menghasilkan?
39. Mengapa input panjang 0 penting pada tes?
40. Python model lolos; klaim LLVM vectorizer lolos?

## Evaluasi

1. Tunjukkan syarat legal hoist pembagian a/b.
2. i mulai −2 langkah 4, v=5i+6. Awal, delta, nilai k=3?
3. n=17,u=6. Utama dan tail?
4. n=16 badan 4 kontrol 3, faktor 4. Scalar, unroll?
5. Berikan counterexample dependensi SIMD langsung.
6. Mengapa asosiasi ulang reduksi float tidak bebas?
7. Sebutkan dua hambatan inlining selain cost.
8. Bedakan LTO dan ringkasan intraprogram biasa.
9. Mengapa fase ordering memengaruhi peluang?
10. Jelaskan audit untuk pipeline loop baru.

## Kunci latihan

1. Fakta yang tetap berlaku sepanjang putaran yang relevan.
2. Titik penempatan sebelum header di luar loop dengan struktur tepi yang sesuai.
3. Tidak; operasi berbahaya bisa dieksekusi untuk pertama kali.
4. Belum terbukti.
5. Tidak, terminasi dan exception juga penting.
6. 24.
7. 15 dan 6.
8. 15 dan −9.
9. 42.
10. v baru =a(i+d)+b=v+ad.
11. Provenance, batas objek, aturan GEP dan layout target.
12. Tidak; target dan biaya aktual menentukan.
13. Bentuk standar agar analisis/transformasi lebih mudah.
14. 3 dan 1.
15. 0 dan 3.
16. 0 dan 0.
17. 4 dan 0.
18. Algoritme pembagian: n=u floor(n/u)+n mod u.
19. Tidak, dependensi antariterasi.
20. Belum, perlu bukti akses tidak berkonflik dan batas.
21. 100.
22. 68.
23. Tidak; 108 melebihi 100.
24. Agar sisa elemen diproses tanpa akses di luar batas.
25. Tidak; harus melestarikan ketergantungan.
26. 13.
27. Tidak; pertimbangkan legalitas dan biaya.
28. Ekspansi kode tak terbatas; strategi perlu batas.
29. Korelasi argumen/hasil pada tiap panggilan.
30. Tidak.
31. Ia memakai ringkasan/impor terpilih untuk skalabilitas.
32. Ya, target aktual tidak selalu terbukti tetap.
33. Inline membuka folding, DCE membersihkan hasil yang mati; bukan satu-satunya urutan.
34. Fakta dominasi bisa tidak valid; perlu pembaruan/invalidation.
35. Tidak, ia memeriksa legalitas struktural/aturan IR.
36. Tidak.
37. 8, sisanya satu.
38. [3,4,5].
39. Menangkap operasi tambahan dan tail/batas yang salah.
40. Tidak, perlu test pass LLVM nyata.

## Kunci evaluasi

1. Operand invariant dan operasi dijamin aman pada titik baru, atau penjagaan tetap dipelihara.
2. −4, 20, 56.
3. 2 putaran, 5 elemen tail.
4. 112 dan 76, dengan asumsi model sederhana.
5. A=[2,0,0], A[i]=A[i−1]+1 memberi [2,3,4], snapshot independen [2,3,1].
6. Pembulatan, NaN dan infinity dapat memengaruhi kontrak.
7. Target panggilan belum pasti dan kontrak exception/ABI.
8. LTO melibatkan informasi lintas unit pada link; ringkasan biasa dapat terbatas pada unit tersedia.
9. Pass mengubah bentuk program/fakta; peluang berikutnya bisa muncul atau hilang.
10. Verifikasi struktur, pastikan analisis terjaga, uji n=0/tail/dependensi terhadap oracle terdefinisi, ukur biaya target terpisah.

**Ketuntasan:** 8/10 dan benar pada seluruh pertanyaan batas legalitas dan dependensi.
