# Bab 5.1 A — Pointer dan masa hidup objek

C menyediakan pointer, tetapi tidak menjanjikan bahwa setiap alamat numerik sah untuk membaca memori. Kita membangun aturan portabel dari objek yang masih hidup, tipe, dan batas array. Contoh uji memakai C17; fitur C23 diberi label tersendiri.

## CSP05.01 — Objek, alamat, pointer dan null pointer

Object (objek) adalah bagian penyimpanan data yang dapat merepresentasikan nilai. Variabel bernama merupakan salah satu cara merujuk objek. Tidak semua objek memiliki nama.

Pointer adalah nilai bertipe yang dapat merujuk objek atau fungsi. Dari bahasa Inggris *point*, menunjuk. Variabel pointer sendiri juga objek: ia menyimpan nilai pointer.

Potongan ilustratif:

```c
int score = 12;
int *p = &score;
*p = 18;
```

Baris pertama membuat objek int bernilai 12. Deklarator int *p berarti p ialah pointer ke int. Operator &score mengambil alamat objek score. Operator *p mendereferensikan pointer, yakni merujuk objek yang ditunjuk. Penugasan mengubah score menjadi 18, bukan mengubah p.

Tanda * dalam deklarasi menyatakan tipe pointer; dalam ekspresi berarti indirection, akses tidak langsung. Ekspresi p dan *p berbeda tipe: p bertipe pointer ke int, sedangkan *p merupakan lvalue bertipe int. Lvalue adalah ekspresi yang menunjuk objek potensial, bukan sekadar istilah "di sebelah kiri". Jika dievaluasi tanpa objek sah, perilaku dapat tak terdefinisi.

Memberi pointer ke fungsi memungkinkan fungsi mengubah objek milik pemanggil. Parameter tetap diteruskan *by value*: fungsi menerima salinan nilai pointer, bukan variabel pointer pemanggil.

Pointer null tidak merujuk objek maupun fungsi. Dalam C17, integer constant expression bernilai nol, atau bentuk yang dikonversi ke void pointer sesuai aturan, merupakan null pointer constant. Makro `NULL` dari header standar menyediakan konstanta null yang sesuai.

```c
#include <stddef.h>
int *p = NULL;
```

Ini potongan deklarasi. Uji `p == NULL` sebelum operasi yang mensyaratkan pointer bukan null. Namun bukan null saja belum membuktikan dereferensi sah: objek harus masih hidup, tipe akses sesuai, posisi valid.

Jangan berasumsi bit null seluruhnya nol atau merupakan alamat fisik 0. Bahasa menjamin semantik perbandingan null, bukan layout universal. C23 menambahkan konstanta `nullptr` bertipe khusus; dibahas pada CSP06.08.

Pointer objek boleh dikonversi ke `void *` dan kembali ke tipe objek semula; hasil round-trip dijamin membandingkan sama. Void pointer berarti pointer objek tanpa tipe akses tertentu yang dinyatakan. Ia tidak dapat didereferensikan langsung untuk mengambil nilai objek, dan aritmetika void pointer bukan operasi standar C.

Jika mencetak pointer objek dengan printf, gunakan %p dan konversi argumen ke (void *)p. Format hasil ditentukan implementasi; jangan menganggapnya pasti bilangan heksadesimal yang bisa diolah sebagai alamat fisik.

**Epistemologi.** C adalah mesin abstrak. Validitas pointer didasarkan pada aturan bahasa, bukan apakah suatu bilangan terlihat seperti alamat RAM masuk akal.

## CSP05.02 — Pointer arithmetic, one-past dan perbandingan

Array menyediakan rangkaian objek elemen bertipe sama. Jika pointer menunjuk elemen, penambahan integer bergerak sejumlah elemen, bukan byte mentah.

```c
int a[4] = {11, 22, 33, 44};
int *p = a;
```

Pada deklarasi ini, a pada ruas kanan berubah menjadi pointer ke elemen pertama. p + 2 menunjuk a[2]. Ekspresi *(p + 2) menghasilkan 33.

Jika sizeof(int) pada platform tertentu empat byte, jarak penyimpanan antara elemen berurutan adalah empat byte. Aturan standar tetap berbicara dalam elemen, tidak bergantung angka empat.

Aturan validitas utama:
- Pointer dan hasil aritmetika harus berada di dalam array yang sama, atau tepat satu posisi sesudah elemen terakhir (*one-past*).
- Pointer one-past boleh dibentuk untuk membandingkan batas atau dikurangi kembali, tetapi tidak boleh didereferensikan.
- Membentuk pointer jauh di luar batas sudah salah menurut aturan aritmetika, walaupun belum membaca nilai.

Untuk array panjang $n>0$, indeks pointer sah secara aritmetika adalah $0,\ldots,n$. Indeks sah untuk akses elemen hanya $0,\ldots,n-1$.

Potongan ilustratif:

```c
for (int *it = a; it != a + 4; ++it) {
    /* it menunjuk elemen valid pada setiap iterasi */
}
```

Iterator mulai indeks 0. Setelah setiap iterasi ia maju satu. Ketika indeks 4, kondisi berhenti; tubuh loop tidak mengevaluasi dereferensi one-past. Invarian loop sama dengan indeks biasa.

Pengurangan dua pointer dalam array yang sama, termasuk one-past, menghasilkan selisih indeks bertipe ptrdiff_t dari header stddef.h apabila nilainya dapat direpresentasikan. Contoh (a+3)-(a+1) bernilai 2. Jangan mengurangkan pointer dari array berbeda.

Perbandingan relasional seperti operator kurang dari dan lebih dari pada elemen array sama mengikuti urutan indeks. Bahasa juga mempunyai aturan khusus anggota agregat yang sama, tetapi tidak memberikan urutan alamat total yang portabel bagi semua objek terpisah.

Pointer ke objek non-array diperlakukan seperti elemen tunggal dalam array panjang satu untuk aritmetika. Maka &x+1 dapat merepresentasikan batas one-past objek x, tetapi bukan izin mengakses variabel lain.

Kesetaraan pointer berbeda dari pengurangan. Pointer valid ke objek berbeda dengan tipe kompatibel dapat dibandingkan dengan ==. Rincian khusus seperti pointer one-past dari objek yang bersebelahan tidak memberi bukti bahwa dua objek merupakan satu array. Jangan menyimpulkan dari kesetaraan alamat numerik bahwa aritmetika lintas array dibolehkan.

## CSP05.03 — Array decay, pointer to array dan pointer-to-pointer

Array dan pointer bukan tipe yang sama. *Decay* adalah konversi otomatis ekspresi array menjadi pointer ke elemen pertama dalam kebanyakan konteks.

```c
int values[6] = {0};
int *p = values;
```

sizeof values adalah ukuran seluruh array yaitu $6\cdot\text{sizeof(int)}$, sedangkan sizeof p ukuran objek pointer. Ukuran pointer tidak dijamin sama dengan ukuran array atau int.

Dalam C17, konversi array tidak terjadi pada operand sizeof, unary &, dan string literal untuk menginisialisasi array. C23 menambahkan konteks typeof. Ambil &values: tipenya pointer ke seluruh array enam int, yaitu int (*)[6].

```c
int *list[3];
int (*row)[3];
int **pp;
```

List array tiga pointer ke int. Row pointer ke array tiga int. Pp pointer ke pointer int. Kurung bulat pada row mengubah pembacaan deklarator.

Pada array dua dimensi int grid[2][3], elemen array terluarnya ialah baris bertipe array tiga int. Jadi decay grid menjadi int (*)[3], bukan int **. Pointer ke pointer umumnya merujuk objek pointer yang kemudian merujuk int, bukan representasi baris array kontigu.

```c
int grid[2][3] = {{1, 2, 3}, {4, 5, 6}};
int (*row)[3] = grid;
int value = row[1][2];  /* 6 */
```

Row + 1 menunjuk baris kedua; langkahnya sebesar satu array tiga int. Jangan melintasi akhir baris dengan aritmetika int pointer dari baris pertama, meski penyimpanan array luar bersebelahan. Gunakan kedua indeks.

Parameter fungsi yang ditulis int a[8] disesuaikan menjadi int *a dalam deklarasi parameter (tanpa membawa ukuran array otomatis). Karena itu sizeof a di badan fungsi adalah ukuran pointer. Kirim ukuran terpisah.

Potongan ilustratif antarmuka:

```c
#include <stddef.h>

static int first_or_zero(const int *a, size_t n)
{
    if (n == 0) {
        return 0;
    }
    return a[0];
}
```

Prasyarat: jika n positif, a menunjuk array valid minimal n elemen. Jika n nol, fungsi tidak mengakses memori sehingga pointer null dapat diterima. Fungsi tidak punya cara umum menemukan panjang objek hanya dari pointer.

Pointer-to-pointer bermanfaat jika fungsi perlu mengubah variabel pointer pemanggil. Fungsi menerima int **out, lalu menulis *out untuk mengubah tujuan pointer pemanggil. Masih berlaku by value: fungsi menerima salinan alamat dari pointer itu.

Const int ** bukan pengganti aman bagi int **. Jika konversi itu diizinkan, dapat menyelundupkan alamat objek const ke variabel pointer int biasa, kemudian mencoba memodifikasinya. Gunakan tipe yang cocok pada setiap tingkat indirection.

## CSP05.04 — Const, volatile, restrict dan akses

Qualifier (pemberi kualifikasi) menambahkan aturan akses pada tipe.

- `const int *p`: pointer dapat diarahkan ulang, tetapi objek tidak boleh dimodifikasi melalui lvalue *p.
- `int *const p`: pointer sendiri tidak dapat diarahkan ulang setelah inisialisasi, tetapi objek int dapat dimodifikasi melalui *p jika memang modifiable.
- `const int *const p`: kedua batas berlaku.

Contoh const int *view = &x; dengan x int biasa memperbolehkan membaca x melalui view, dan mengubah x melalui nama x. Const pada view bukan jaminan nilai x tidak pernah berubah dari jalur lain.

Jika objek memang didefinisikan const, membuang qualifier dengan cast tidak membuatnya dapat dimodifikasi. Upaya menulis melalui pointer hasil cast terhadap objek const menyebabkan undefined behavior (UB).

Volatile berasal dari kata yang berarti mudah berubah. Akses melalui tipe volatile memiliki aturan observabilitas khusus dalam mesin abstrak C; objek dapat terpengaruh hal di luar pengetahuan implementasi. Pada platform tertentu, digunakan untuk antarmuka perangkat dengan alamat I/O terdokumentasi. Detail aksesnya implementation-defined. Ini bukan mekanisme atomik, bukan barrier universal, bukan cara aman menyinkronisasi dua thread.

Restrict menyatakan kontrak asosiasi akses melalui suatu pointer dan turunan yang berasal darinya pada eksekusi blok. Secara praktis, bila fungsi mengubah objek melalui pointer restrict, akses relevan terhadap objek tersebut harus mengikuti asosiasi yang disyaratkan. Tidak cukup mengatakan dua nilai pointer tidak sama. Dua rentang dapat tumpang tindih meski alamat awal berbeda; sebaliknya dua pointer yang hanya membaca tidak otomatis melanggar kontrak hanya karena menunjuk data sama. Aturan lengkap ada pada N3096 §6.7.3.1.

Contoh ilustratif fungsi salin array dengan rentang src dan dst tidak tumpang tindih:

```c
#include <stddef.h>

static void copy_ints(size_t n,
                      int *restrict dst,
                      const int *restrict src)
{
    for (size_t i = 0; i < n; ++i) {
        dst[i] = src[i];
    }
}
```

Kontrak: untuk n positif, src dan dst menyediakan rentang valid masing-masing n int dan tidak tumpang tindih. Syarat ini cukup untuk pemakaian restrict pada fungsi tersebut. Misalnya pemanggilan dst=a+1, src=a, n=3 pada array besar yang sama melanggar asumsi dan dapat menyebabkan UB. Gunakan memmove untuk penyalinan byte tumpang tindih sesuai kontraknya, bukan menambah restrict dan berharap hasil benar.

Compiler dapat menggunakan qualifier untuk optimasi sesuai semantik. Jangan memakai restrict sebagai permintaan performa tanpa mampu membuktikan prasyarat setiap pemanggilan.

## CSP05.05 — Lifetime, storage duration dan dangling

Lifetime adalah interval eksekusi selama objek memiliki penyimpanan yang dijamin tersedia. Storage duration adalah kategori yang menentukan masa hidup objek. Standar mengenal static, thread, automatic dan allocated.

- Static: objek hidup selama eksekusi program.
- Thread: objek terkait eksekusi satu thread. C17 menyediakan _Thread_local, C23 juga thread_local.
- Automatic: objek lokal biasa hidup selama eksekusi blok terkait; deklarasi VLA memiliki rincian berbeda.
- Allocated: objek dari alokasi dinamis hidup sejak alokasi berhasil sampai penyimpanan dibebaskan atau diubah melalui operasi yang mengakhiri lifetime.

Scope adalah bagian teks program tempat nama dapat dipakai, bukan masa hidup objek. Contoh static int count di dalam fungsi punya scope lokal tetapi storage duration static.

Dangling pointer adalah istilah informal untuk pointer yang pernah menunjuk objek, tetapi objek itu tidak lagi hidup. Memakai pointer lama setelah lifetime berakhir bukan cara sah menentukan apakah alamat "masih ada". N3096 §6.2.4 menjelaskan bahwa penggunaan nilai pointer setelah lifetime objek berakhir tidak terdefinisi. Menimpa variabel pointer dengan null tidak memerlukan pembacaan nilai lamanya; salinan lain tetap tidak boleh digunakan.

Contoh sengaja tidak sah, jangan dieksekusi: fungsi membuat int local=7; lalu melakukan return &local;. Saat fungsi selesai, lifetime local berakhir. Pointer hasil tidak boleh digunakan untuk membaca int itu.

Solusi bergantung tujuan: kembalikan nilai int jika hanya nilainya dibutuhkan, minta pemanggil menyediakan objek keluaran yang masih hidup jika perlu memodifikasi, atau gunakan alokasi dinamis dengan kepemilikan eksplisit jika harus bertahan lebih lama.

Rekursi dapat membuat beberapa objek automatic bernama sama tetapi instans berbeda. Nama sama tidak membuat alamat dan keadaan sama.

Objek automatic tak terinisialisasi tidak boleh diasumsikan nol. Beri nilai awal sebelum membaca. Static duration dengan aturan inisialisasi implisit menghasilkan nilai awal nol sesuai tipe; bukan berarti bit setiap tipe seluruhnya nol.

### Contoh uji C17 mandiri

Program berikut menguji aritmetika pointer, pointer ke array, pointer-to-pointer, dan pemanggilan restrict pada rentang terpisah. Tidak memerlukan input luar. Assert menyatakan hasil yang diharapkan; keberhasilan eksekusi tetap perlu dibuktikan oleh pengujian compiler dan runtime.

<!-- c17-test: csp05-pointer-ranges -->
```c
#include <assert.h>
#include <stddef.h>

static void select_last(int **out, int *a, size_t n)
{
    /* Contract: out is valid; a is valid for n elements if n > 0. */
    *out = n == 0 ? NULL : &a[n - 1];
}

static void copy_ints(size_t n,
                      int *restrict dst,
                      const int *restrict src)
{
    for (size_t i = 0; i < n; ++i) {
        dst[i] = src[i];
    }
}

int main(void)
{
    int a[4] = {3, 6, 9, 12};
    int b[4] = {0};
    int grid[2][3] = {{1, 2, 3}, {4, 5, 6}};
    int (*row)[3] = grid;
    int *last = NULL;
    int sum = 0;

    for (const int *p = a; p != a + 4; ++p) {
        sum += *p;
    }
    assert(sum == 30);
    assert((a + 4) - a == 4);
    assert(row[1][2] == 6);

    select_last(&last, a, 4);
    assert(last == &a[3]);
    *last = 15;
    copy_ints(4, b, a);
    assert(b[0] == 3 && b[3] == 15);
    select_last(&last, NULL, 0);
    assert(last == NULL);
    return 0;
}
```

Sum paling besar dalam loop ini 30, sehingga aman untuk tipe int standar. Loop berhenti sebelum mendereferensikan one-past, fungsi memilih elemen terakhir hanya jika ukuran positif. Copy_ints memakai dua array berbeda. Semua objek yang dirujuk masih hidup.

## Latihan bertahap

1. Apa beda objek dengan pointer yang menunjuk objek itu?
2. Jika x=7 dan p=&x, apa nilai *p?
3. Jika setelah soal 2 dilakukan *p=9, apa nilai x?
4. Apakah pass-by-pointer mengubah C menjadi bahasa pass-by-reference?
5. Apa arti pointer null?
6. Apakah bukan-null membuktikan dereferensi valid?
7. Apakah representasi null pasti semua bit nol?
8. Apakah pointer objek dapat dikonversi ke void pointer dan kembali?
9. Apakah aritmetika pada void pointer bagian standar C?
10. Format printf apa yang digunakan untuk pointer objek?
11. Array a panjang 5; a+2 menunjuk indeks mana?
12. Apakah a+5 boleh dibentuk?
13. Apakah dereferensi a+5 sah?
14. Apakah a+6 boleh dibentuk untuk kemudian langsung dikurangi?
15. Jika p=a+1 dan q=a+4, berapa q-p?
16. Apa tipe hasil pengurangan pointer?
17. Apakah dua pointer dari dua array berbeda boleh dikurangkan?
18. Pada a panjang 5, apakah a+1 mendahului a+4 menurut relasional?
19. Apa yang boleh dilakukan pada one-past agar kembali ke elemen terakhir?
20. Mengapa loop p != a+n dapat berhenti aman?
21. Apa tipe decay int a[7]?
22. Apa tipe &a pada soal 21?
23. Apakah sizeof a di tempat deklarasi selalu sama dengan sizeof pointer?
24. Apa tipe decay int g[5][3]?
25. Apakah pointer int ** cocok menerima g?
26. Apa beda int *a[3] dan int (*a)[3]?
27. Pada parameter int a[8], apakah compiler otomatis mengetahui panjang nyata dari tipe itu?
28. Apa yang perlu dikirim ke fungsi pemroses array?
29. Mengapa pointer-to-pointer membantu mengubah target pointer pemanggil?
30. Mengapa int ** tidak secara aman berubah menjadi const int **?
31. Pada const int *p, apakah p dapat diarahkan ulang?
32. Pada int *const p, apakah nilai objek yang ditunjuk dapat diubah jika objek modifiable?
33. Apakah cast menghapus sifat const objek yang benar-benar didefinisikan const?
34. Apakah volatile cukup untuk memastikan bebas data race?
35. Apakah dua pointer berbeda nilai awal pasti tidak overlap?
36. Apa yang salah dengan copy_ints(3,a+1,a) pada array minimal empat?
37. Static lokal mempunyai storage duration apa?
38. Apakah lifetime dan scope sama?
39. Mengapa return alamat local automatic tidak sah untuk kemudian dereferensi?
40. Jika pointer dangling kemudian satu variabel ditimpa NULL, apakah semua alias otomatis menjadi NULL?

## Pembahasan latihan

**1.** Objek adalah penyimpanan nilai. Pointer menyimpan nilai yang merujuk objek; pointer sendiri pun objek bila disimpan sebagai variabel.

**2.** 7.

**3.** 9.

**4.** Tidak. Nilai pointer diteruskan sebagai salinan.

**5.** Nilai pointer yang tidak menunjuk objek atau fungsi.

**6.** Tidak, juga perlu lifetime valid, posisi sah dan tipe akses sesuai.

**7.** Tidak dijamin standar.

**8.** Ya, round-trip ke tipe objek asal membandingkan sama.

**9.** Tidak.

**10.** %p dengan argumen dikonversi ke void pointer.

**11.** 2.

**12.** Ya, one-past.

**13.** Tidak.

**14.** Tidak, hasil di luar array dan one-past.

**15.** 3 elemen.

**16.** ptrdiff_t, jika selisih representable.

**17.** Tidak.

**18.** Ya, keduanya dalam array sama.

**19.** Kurangi satu untuk memperoleh pointer ke elemen terakhir (bila array tak kosong).

**20.** Invarian pointer bergerak dari elemen valid ke one-past hanya saat berhenti, tidak mengevaluasi tubuh pada one-past.

**21.** int pointer.

**22.** int (*)[7].

**23.** Tidak. Ukuran array dan ukuran pointer adalah besaran berbeda.

**24.** int (*)[3].

**25.** Tidak; pointer ke baris array tiga int berbeda dengan pointer ke objek pointer int.

**26.** Deklarasi pertama array tiga pointer; kedua pointer ke satu array tiga int.

**27.** Tidak. Parameter disesuaikan menjadi pointer.

**28.** Pointer dan jumlah elemen yang benar, disertai kontrak lifetime dan tipe.

**29.** Dereferensi pointer-to-pointer menunjuk objek pointer pemanggil yang dapat ditugasi.

**30.** Konversi dapat menyelundupkan alamat objek const ke variabel pointer int biasa; level indirection memerlukan kecocokan tipe.

**31.** Ya, pointer itu tidak const, tetapi objek tidak boleh ditulis melalui lvalue tersebut.

**32.** Ya, jika objek memang boleh dimodifikasi; p sendiri tidak dapat diarahkan ulang.

**33.** Tidak. Upaya modifikasi objek yang didefinisikan const tetap UB.

**34.** Tidak. Perlu atomik atau sinkronisasi yang tepat.

**35.** Tidak. A dan a+1 bisa menunjuk rentang yang overlap.

**36.** Rentang baca dan tulis overlap, melanggar kontrak restrict pada fungsi ini.

**37.** Static, sepanjang eksekusi program.

**38.** Tidak; scope lokasi teks untuk nama, lifetime waktu eksekusi keberadaan objek.

**39.** Lifetime objek berakhir saat blok fungsi selesai.

**40.** Tidak. Setiap alias merupakan nilai yang disimpan terpisah; jangan gunakan alias dangling.

## Evaluasi mandiri

Empat poin tiap soal, target 32 dari 40.

1. Jelaskan perubahan state saat int x=2; int *p=&x; int *q=p; *q=8;. Apakah p berubah?
2. Array int a[5]. Klasifikasikan pembentukan a+4, a+5, a+6 serta dereferensi masing-masing.
3. Buktikan invarian traversal pointer dari awal array sampai one-past; bagaimana menangani rentang nol dengan pointer null?
4. Jelaskan perbedaan int g[2][4], int (*p)[4], int **q dan ukuran saat g dipakai sebagai parameter fungsi.
5. Tulis pendekatan fungsi yang mengubah pointer pemanggil agar menunjuk elemen terakhir jika n positif, dan null jika n nol.
6. Bandingkan const int *p dan int *const p; apakah akses melalui view const menjamin nilai objek immutable?
7. Jelaskan mengapa volatile tidak membuktikan sinkronisasi dua thread.
8. Kenapa restrict pada fungsi copy_ints membutuhkan kontrak rentang, bukan hanya dst!=src?
9. Bandingkan scope dan lifetime pada static lokal, automatic lokal, dan objek alokasi yang sudah dibebaskan.
10. Uji logika program mandiri pada bab: mengapa select_last(&last,NULL,0) tidak memerlukan aritmetika pada null, dan mengapa sum/indirection aman?

## Pembahasan evaluasi

**1.** X awal 2. P memegang alamat x, q menerima salinan pointer yang sama. Menulis melalui q mengubah objek x menjadi 8. P maupun q masih menunjuk x; nilai pointer tidak berubah.

**2.** a+4 menunjuk elemen terakhir, boleh diakses selama lifetime dan tipe sesuai. a+5 one-past, boleh dibentuk tetapi tidak boleh didereferensi. a+6 merupakan hasil di luar rentang aritmetika sah; pembentukannya sendiri tidak terdefinisi.

**3.** Untuk n positif dan a valid, sebelum iterasi k, p=a+k dengan $0\le k<n$ ketika kondisi benar. Akses valid. Increment memberi indeks k+1 maksimal n. Pada k=n, kondisi berhenti sebelum akses. Untuk n nol dan a mungkin null, jangan membentuk a+0; tangani ukuran nol lebih dahulu atau gunakan loop indeks yang tidak mengevaluasi pointer arithmetic.

**4.** G adalah array dua baris, tiap baris array empat int. P pointer ke satu baris, jadi cocok menerima decay g. Q pointer ke pointer int, bukan tipe baris. Parameter array pada fungsi disesuaikan ke pointer; jika parameter ditulis int g[2][4], tipe parameter aktual pointer ke array empat int, sizeof parameter merupakan ukuran pointer.

**5.** Gunakan fungsi dengan parameter int **out, int *a, size_t n. Prasyarat out menunjuk objek pointer modifiable, a menyediakan n elemen jika n positif. Tugasnya *out = n == 0 ? NULL : &a[n-1];. Conditional operator hanya mengevaluasi cabang terpilih.

**6.** Const int *p membatasi penulisan melalui p; p sendiri dapat diarahkan ulang. Int *const p melarang penugasan ulang ke p, tetapi akses objek boleh menulis jika modifiable. View const terhadap int biasa tidak melarang penulisan melalui nama atau alias nonconst yang sah.

**7.** Volatile mengatur observabilitas akses melalui tipe terkait; ia tidak memberikan atomisitas read-modify-write atau happens-before. Data race membutuhkan pencegahan dengan mekanisme sinkronisasi atau atomik yang sesuai.

**8.** Alamat awal berbeda tidak menjamin tidak ada elemen yang sama dalam dua rentang. Contoh dst=a+1,src=a,n=3 mengakses a[1] dan a[2] pada kedua rentang, termasuk akses modifikasi. Fungsi memerlukan rentang terpisah agar kontrak restrict yang dipakai sah.

**9.** Static lokal: nama terlihat dalam blok, objek hidup sepanjang program. Automatic lokal: objek hidup selama instans blok sesuai tipe dan aturan. Objek alokasi dinamis bisa dirujuk oleh pointer dari scope lain, tetapi lifetime berakhir ketika dibebaskan; adanya nama pointer tersisa tidak menghidupkan kembali objek.

**10.** Pada operator kondisional n nol, ruas NULL dipilih; &a[n-1] tidak dievaluasi. Loop sum hanya membaca empat elemen valid; hasil 30 terwakili int. Pointer last dipakai sebelum lifetime a berakhir; dua array tujuan/sumber copy terpisah. Karena itu precondition contoh dipenuhi. Eksekusi actual masih perlu CI.

## Kredit dan batas cakupan sumber

K23: WG14, [N3096, working draft C23, 1 April 2023](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), §6.2.4 (halaman cetak 36–37), §6.3.2.1–4 (48–50), §6.5.3.2 (80), §6.5.6–9 (83–87), §6.7.3–6.7.3.1 (118–122), §6.7.6.3 (parameter). N3096 adalah draf; perbedaan fitur C17/C23 ditandai, bukan menganggap seluruh draf identik dengan setiap standar terbitan.

K33: Jens Gustedt, *Modern C, Third Edition*, Manning, [Ch11 Pointers](https://livebook.manning.com/book/modern-c-third-edition/chapter-11) dan [Ch12 The C memory model](https://livebook.manning.com/book/modern-c-third-edition/chapter-12) (isi pembuka yang tersedia), [panduan cakupan resmi penerbit](https://livebook.manning.com/learn/modern-c-third-edition), Ch11 §§11.1–11.4, Ch12 §§12.1–12.7, Ch13 §13.2, Ch16 §16.2 sebagai pemetaan. Akses isi lengkap Ch13/publikasi HAL tidak tersedia; tidak diklaim dibaca seluruhnya. Penjelasan teknis terutama ditopang draf WG14 dan latihan orisinal, bukan salinan kode buku.
