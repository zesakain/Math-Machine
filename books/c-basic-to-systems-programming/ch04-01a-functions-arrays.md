# Bab 4.1 A — Fungsi, lingkup dan array

Tujuan: memecah program menjadi unit kecil yang memiliki kontrak, memahami apa yang dikirim ke fungsi, kemudian memproses kumpulan elemen tanpa melampaui batas.

## CSP04.01 — Deklarasi, definisi dan prototype fungsi

Fungsi adalah unit kode yang dipanggil untuk melakukan pekerjaan. Sebelum pemanggilan, compiler perlu mengetahui tipe fungsi. **Deklarasi** mengenalkan nama dan tipe. **Definisi** fungsi adalah deklarasi yang juga menyediakan badan implementasi. **Prototype** menetapkan tipe parameter sehingga panggilan dapat diperiksa.

Contoh deklarasi `int clamp_nonnegative(int x);`. Tipe hasil int, nama clamp_nonnegative, satu parameter int. Nama parameter pada prototype opsional; `int clamp_nonnegative(int);` juga deklarasi sah. Definisi:

```c
int clamp_nonnegative(int x)
{
    if (x < 0) return 0;
    return x;
}
```

Jika definisi terlihat sebelum pemanggilan, deklarasi tambahan tidak selalu perlu. Jika implementasi berada setelah fungsi pemanggil atau di file lain, deklarasikan dahulu. Jangan membiarkan pemanggilan tanpa deklarasi: C17 tidak lagi memiliki implicit function declaration yang valid.

Perhatikan:

- `int count(void);` menyatakan fungsi tanpa parameter.
- `void reset(void);` menyatakan fungsi tanpa hasil dan tanpa parameter.
- Di C17, deklarasi `int count();` tidak memberi informasi tentang jumlah atau tipe parameter (deklarasi gaya lama tanpa prototype). Ini bukan pilihan yang tepat untuk fungsi nol parameter.
- C23 menghapus definisi dengan identifier list gaya lama dan mengubah daftar parameter kosong menjadi tanpa parameter. Untuk kode lintas C17/C23, pakai (void) secara eksplisit.

Deklarasi berbeda yang merujuk ke satu fungsi harus bertipe kompatibel. Jika satu file mengira hasilnya int sementara definisi returning double, bukan berarti compiler otomatis menyesuaikan link antarfile. Antarmuka bersama dalam header mencegah ketidaksesuaian. Contoh ilustrasi multi-file, tidak termasuk fixture C17:

```c
/* clamp.h */
#ifndef CLAMP_H
#define CLAMP_H
int clamp_nonnegative(int x);
#endif
```

```c
/* clamp.c */
#include "clamp.h"
int clamp_nonnegative(int x)
{
    return x < 0 ? 0 : x;
}
```

File pemanggil juga meng-include clamp.h. Kompilasi masing-masing translation unit, kemudian link. Header guard mencegah isi dibaca ulang dalam translation unit sama. Tidak perlu menaruh function body biasa non-static di header yang dibaca banyak translation unit; hal itu dapat menghasilkan lebih dari satu external definition.

Return type tidak boleh array atau function type. Struct bisa menjadi nilai balik, dan pointer bisa merujuk data sesuai kontrak masa hidup (bab berikut). void berarti tidak ada nilai hasil yang bisa dipakai sebagai operand.

## CSP04.02 — Pass-by-value, parameter dan return

*Argument* adalah nilai/ekspresi pada sisi pemanggil. *Parameter* adalah objek lokal yang menerima nilai argument di dalam fungsi. C menggunakan **pass-by-value**: perubahan parameter scalar tidak langsung mengubah objek pemanggil.

Contoh ilustratif:

```c
static int bumped(int x)
{
    ++x;
    return x;
}
```

Jika int a=8 lalu `int b=bumped(a);`, a tetap 8 dan b=9. Preconditions: x tidak INT_MAX sebelum increment. Fungsi tidak melakukan magis pass-by-reference.

Pointer adalah nilai yang dapat menunjuk objek. Pointer pun dikirim by value. Dalam fungsi `void set_zero(int *p)`, menulis *p mengubah objek yang ditunjuk, bukan karena pointer parameter dikirim by reference. Menetapkan p=NULL hanya mengubah salinan pointer lokal, tidak mengubah variabel pointer pemanggil.

```c
/* ilustrasi, membutuhkan NULL dari header yang benar */
static void set_zero_if_present(int *p)
{
    if (p != NULL) *p = 0;
}
```

Pemanggilan dengan &a menyediakan alamat a. Syarat: p null atau menunjuk objek int yang dapat ditulis dan masih hidup. Tidak ada pemeriksaan C umum untuk membuktikan setiap alamat nonnull valid. Deklarasi pointer const int *p menyatakan tidak boleh memodifikasi int melalui p; ia tidak menjamin data tidak bisa berubah dari jalur lain.

Return membuat kontrol kembali ke pemanggil. Nilai ekspresi return dikonversi ke tipe hasil jika perlu. Untuk fungsi yang mengembalikan nilai, pastikan setiap jalur yang dicapai memiliki return bermakna; pada C17 jika pemanggil menggunakan hasil ketika fungsi selain main berakhir tanpa return, UB. Host main mempunyai aturan khusus: mencapai akhir main ekuivalen return 0. Gunakan int main(void) atau main dengan parameter argc/argv sesuai hosted environment.

Fungsi void dapat return; tanpa operand, atau end body. Jangan try mengembalikan nilai int dari fungsi void. Keduanya memiliki constraint berbeda.

Kontrak yang sederhana:

- Precondition: kondisi yang harus dipenuhi pemanggil.
- Postcondition: kondisi yang dijanjikan ketika fungsi selesai sesuai status.
- Efek samping: perubahan yang dilakukan pada objek/file/keadaan luar.
- Failure mode: cara fungsi menandai kegagalan, termasuk status output.

Contoh min(int a,int b) selalu menerima semua int, tidak punya side effect, mengembalikan nilai yang lebih kecil (tanpa melakukan pengurangan yang mungkin overflow). Kontrak dapat dibuktikan dua kasus comparison.

## CSP04.03 — Scope, linkage dan recursion

**Scope** (lingkup) adalah bagian teks program tempat nama terlihat. **Linkage** adalah aturan apakah beberapa deklarasi di scope atau file berbeda menunjuk entitas yang sama. **Storage duration** menentukan masa penyimpanan objek. Jangan menyamakan ketiganya.

Contoh:

```c
int total = 0;             /* file scope, external linkage */
static int local_total;    /* file scope, internal linkage */
static void add_tick(void)
{
    int step = 1;          /* block scope, automatic */
    static int calls;      /* block scope, static storage */
    ++calls;
    total += step;
    local_total += step;
}
```

Ilustrasi saja: jika dipanggil tanpa batas, increment signed dapat overflow. local_total dan calls diinisialisasi nol secara statis. calls hanya terlihat di blok fungsi tetapi masa hidupnya sepanjang program; step dibuat saat masuk blok (setiap panggilan). Linkage calls adalah none (nama objek lokal static ini bukan satu simbol external yang dapat dirujuk dari file lain). Fungsi static pada file scope mempunyai internal linkage; pemanggilan bisa dari fungsi yang melihat deklarasinya di translation unit itu.

Parameter prototype memiliki function prototype scope; nama berakhir pada akhir deklarator. Label goto memiliki function scope. Identifier objek/fungsi di luar blok mempunyai file scope mulai dari titik deklarasinya. Identifier dalam blok memiliki block scope. Shadowing terjadi ketika nama lokal menyembunyikan nama di scope luar; jangan menduga kedua objek otomatis sama.

Contoh ilustrasi:

```c
int x = 4;
{
    int x = 9;
    /* x di sini 9 */
}
/* x luar tetap 4 */
```

Potongan ini dipahami di dalam fungsi, bukan potongan lengkap file. Memakai nama sama mengurangi keterbacaan ketika kedua nilai bermakna.

### Rekursi

*Recursion* berasal dari recur, kembali mengulang. Fungsi rekursif memanggil dirinya sendiri secara langsung atau tidak langsung. C mengizinkan direct dan indirect recursion. Setiap pemanggilan mempunyai objek otomatis tersendiri. Implementasi biasanya memakai call stack (tumpukan aktivasi), tetapi standar tidak mewajibkan struktur stack tertentu atau optimisasi tail-call.

Contoh Euclid gcd unsigned dengan $gcd(a,0)=a$:

```math
\gcd(a,b)=\gcd(b,a\bmod b)\quad(b>0).
```

Pembagi b bukan nol pada langkah recursion. Sisa unsigned kurang dari b, sehingga ukuran terminasi turun ke nol. Untuk gcd(0,0), kita memilih kontrak return 0 (konvensi aplikasi); tidak mengklaim bahwa gcd positif matematika terdefinisi unik melalui semua pembagi pada kasus itu.

Jika a=48,b=18:

- gcd(48,18) memanggil gcd(18,12).
- gcd(18,12) memanggil gcd(12,6).
- gcd(12,6) memanggil gcd(6,0).
- Base case mengembalikan 6, lalu semua panggilan meneruskan hasil.

Jangan mengandalkan optimisasi tail-call untuk rekursi sangat dalam. Cabang fibonacci naif mengulang submasalah, berbeda biaya dengan loop atau memoization. Selain waktu, integer overflow dan batas kedalaman harus dipikirkan. Untuk program yang menerima jumlah tak terbatas dari pengguna, iterasi sering lebih tepat.

Contoh factorial checked dengan parameter terbatas: factorial(n) membawa risiko overflow sejak n cukup besar. Menaruh guard setelah perkalian tidak memperbaiki UB atau unsigned wrap; cek dahulu. Fungsi rekursif yang berhenti pada n=0 juga perlu mengurangi n menuju base case hanya saat n positif. Algoritma benar secara bilangan bulat tak terbatas belum tentu benar sebagai C.

## CSP04.04 — Array, indexing dan batas

Array adalah kumpulan objek berurutan dengan tipe elemen sama. Untuk C17, array ukuran tetap seperti `int a[4] = {2,4,6,8};` terdiri dari empat objek int yang tersimpan berurutan. Indeks 0-based: a[0]=2, a[3]=8. Ukuran satu elemen sizeof(int) byte C, keseluruhan 4*sizeof(int). C byte didefinisikan unit char, tidak perlu diasumsikan 8 bit.

Contoh initializer parsial `int a[4]={5,7};` menetapkan sisa elemen nol. Tetapi `int a[4];` sebagai objek otomatis tanpa initializer mempunyai nilai indeterminate; jangan langsung menjumlah isinya. Array static tanpa initializer mendapat initial zero. Ukuran biasa dari initializer dapat disimpulkan compiler: `int a[]={1,3,5};` length tiga.

Subscript `a[i]` secara semantik setara dengan `*(a+i)`: array expression umumnya dikonversi menjadi pointer elemen pertama, tambah i, lalu dereference. Pointer arithmetic memasuki/bergerak dalam array yang sama termasuk one-past; hasil di luar batas tersebut tidak legal. Pointer tepat setelah elemen terakhir boleh terbentuk sebagai sentinel, tetapi tidak boleh didereference.

Batas array tidak dikontrol otomatis oleh C. a[4] pada array empat elemen adalah akses di luar array (UB). Belum tentu langsung crash, dan tidak boleh dianggap benar hanya karena program mencetak angka yang "masuk akal". Bahkan jika dua array berdampingan, melangkahi akhir array pertama bukan cara portabel mengakses array kedua.

Salah satu sifat array: objek array bukan pointer. Jika a array aktual lokal, sizeof(a) adalah seluruh byte array. `sizeof(a)/sizeof(a[0])` memberikan jumlah elemen (array dengan ukuran lengkap dan nonzero element size), bukan nilai pointer. Ketika a adalah parameter pointer, rumus itu keliru.

Array assignment langsung seperti `a=b` untuk dua array tidak diizinkan. Copy elemen dapat dilakukan dengan loop atau fungsi perpustakaan dengan kontrak panjang/overlap. Struct yang berisi array bisa di-assign sebagai struct, bukan berarti array expression sendiri assignable.

### Mencari maksimum dengan loop

Untuk array kosong, maksimum tidak mempunyai nilai int tunggal yang bisa dipilih tanpa kebijakan. Return status agar −1 atau INT_MIN tidak diam-diam dijadikan sentinel yang bercampur dengan data sah.

Mulai dari a[0] jika n>0. Untuk tiap indeks $i\ge1$, bandingkan dan simpan terbesar. Invarian sebelum iterasi i: best adalah maksimum a[0..i−1]. Tidak melakukan penjumlahan, jadi semua nilai int legal termasuk batas ekstrem.

## CSP04.05 — Array parameter, length dan multidimensional array

Ketika menyatakan parameter `int a[10]`, C menyesuaikan deklarasi tersebut menjadi parameter pointer ke int. Angka 10 bukan panjang otomatis yang dikirim saat call. Contoh `void f(const int a[], size_t n);` ekuivalen tipe parameter pointer dengan `void f(const int *a, size_t n);`.

Panjang perlu disampaikan eksplisit atau melalui struktur/kontrak khusus. Sumber panjang yang benar adalah array aktual di pemanggil, bukan pointer parameter di dalam callee.

Syntax `int a[static 10]` pada parameter berarti kontrak akses sedikitnya 10 elemen pada argumen; bukan alokasi static dan bukan pemeriksaan runtime yang wajib. Jangan menggunakannya jika API menerima array kosong atau null. Untuk API generik a boleh null hanya ketika n=0 dan fungsi tidak mengaksesnya. Bahkan pada n=0, jangan melakukan pointer arithmetic pada null.

Array 2 dimensi `int matrix[2][3];` adalah array dua elemen, masing-masing array 3 int. Baris berurutan dan elemen di tiap baris juga berurutan. Urutan tata letak row major:

```text
matrix[0][0], matrix[0][1], matrix[0][2],
matrix[1][0], matrix[1][1], matrix[1][2]
```

Indeks yang sah: row 0..1, col 0..2. Offset byte relatif terhadap awal secara representasi: $(3r+c)\cdot sizeof(int)$ untuk indeks legal. Jangan meratakan akses dengan int* ke semua baris tanpa memperhatikan batas subarray menurut aturan pointer; gunakan matrix[r][c] atau pointer-ke-baris. `matrix[0][3]` tidak sah walaupun lokasinya bersebelahan dengan baris berikut.

Parameter `const int m[][3]` disesuaikan menjadi pointer ke array 3 const int, bukan pointer ke pointer. Untuk C17, konversi dari array-of-nonconst ke pointer-to-array-of-const mempunyai batas qualifier; gunakan matrix const sejak deklarasi saat contoh interface const (C23 menyelaraskan array qualification lebih luas). Dimensi pertama bisa dikirim length terpisah. Dimensi berikutnya harus diketahui supaya pointer arithmetic tahu ukuran baris.

VLA (variable length array) menyediakan tipe dengan ukuran runtime apabila didukung. Contoh `int m[rows][cols]` dalam fungsi memerlukan bound positif dan ukuran yang layak; C17 mengizinkan implementasi tanpa dukungan VLA. Baseline di sini memakai dimensi baris konstan atau array satu dimensi dengan panjang eksplisit, bukan mengandalkan VLA. Untuk representasi dinamis matriks datar, periksa rows*cols tidak overflow size_t dan indeks r,c sah sebelum perhitungan offset.

### Fixture C17

Gabungkan helper fungsi scalar, output parameter, rekursi dan array. Tes menggunakan data kecil yang deterministik, tanpa input eksternal.

<!-- c17-test: functions-arrays-contracts -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <limits.h>

static int clamp_nonnegative(int x);
static unsigned gcd(unsigned a, unsigned b);
static bool max_int(const int *a, size_t n, int *out);
static bool cell3(const int (*m)[3], size_t rows,
                  size_t row, size_t col, int *out);

static int clamp_nonnegative(int x)
{
    return x < 0 ? 0 : x;
}

static unsigned gcd(unsigned a, unsigned b)
{
    if (b == 0u) return a;
    return gcd(b, a % b);
}

static bool max_int(const int *a, size_t n, int *out)
{
    if (!out || !a || n == 0) return false;
    int best = a[0];
    for (size_t i = 1; i < n; ++i) {
        if (a[i] > best) best = a[i];
    }
    *out = best;
    return true;
}

static bool cell3(const int (*m)[3], size_t rows,
                  size_t row, size_t col, int *out)
{
    if (!out || !m || row >= rows || col >= 3u) return false;
    *out = m[row][col];
    return true;
}

int main(void)
{
    int source = -7;
    int answer = clamp_nonnegative(source);
    assert(source == -7 && answer == 0);
    answer = clamp_nonnegative(7);
    assert(answer == 7);
    unsigned d = gcd(48u, 18u);
    assert(d == 6u);
    d = gcd(0u, 0u);
    assert(d == 0u);
    const int data[] = { INT_MIN, -3, INT_MAX, 5 };
    size_t n = sizeof data / sizeof data[0];
    bool ok = max_int(data, n, &answer);
    assert(ok && answer == INT_MAX);
    ok = max_int(NULL, 0, &answer);
    assert(!ok && answer == INT_MAX);
    ok = max_int(data, 0, &answer);
    assert(!ok && answer == INT_MAX);
    const int m[2][3] = { {2, 4, 6}, {8, 10, 12} };
    ok = cell3(m, 2u, 1u, 2u, &answer);
    assert(ok && answer == 12);
    ok = cell3(m, 2u, 0u, 3u, &answer);
    assert(!ok && answer == 12);
    ok = cell3(m, 2u, 2u, 0u, &answer);
    assert(!ok && answer == 12);
    return 0;
}
```

Precondition pointer output pada setiap helper: null atau alamat objek int yang dapat ditulis. a/m bukan data yang dapat ditebak panjangnya oleh fungsi. Tes menolak indeks ilegal *sebelum* mengevaluasi subscript. Perhatikan max_int menolak null karena ia mensyaratkan n>0; fungsi lain yang mengembalikan total kosong mungkin menerima null,n=0. Tidak ada klaim compile pass sampai CI dijalankan.

### Kredit sumber

K33 Jens Gustedt, [Modern C, Third Edition, Chapter 7 preview](https://livebook.manning.com/book/modern-c-third-edition/chapter-7), actual pembuka fungsi modular, §7.1–7.3 heading; tidak diklaim membaca seluruh isi bab. K23 [WG14 N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), §§6.2.1–.4, 6.3.2.1, 6.5.2.1–.2, 6.7.6.2–.3, 6.9.1 actual; [WG14 N1570](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) untuk subset aturan C17 §§6.2–6.9, khususnya declarator lama, penyesuaian array dan type qualification. Kedua dokumen adalah draft dalam edisi berbeda. Contoh API, invarian, test cases dan penjelasan dibuat baru; tidak menjamin stack fisik tertentu.

## Latihan bertahap

1. Apakah `int sum(int, int);` definisi?
2. Apakah `int sum(int a,int b){ return a+b; }` prototype dan definisi?
3. Dalam C17 beda `int f();` dan `int f(void);`?
4. Mengapa header deklarasi dipakai oleh implementasi dan pemanggil?
5. Bolehkah fungsi return array langsung?
6. Apa arti void dalam tipe hasil?
7. `f` dipanggil sebelum deklarasi pada C17. Legal?
8. Mengapa function body biasa nonstatic dalam header yang di-include dua TU bermasalah?
9. `a=5; b=bumped(a);` dengan bumped menambah x satu dan return. a,b?
10. Jika fungsi mengubah parameter int lokal, objek pemanggil berubah?
11. Jika fungsi `*p=7` dengan p=&a yang valid, a?
12. Jika fungsi menetapkan pointer parameter p=NULL, pointer pemanggil berubah?
13. Parameter `const int *p` melarang apa?
14. Pointer nonnull selalu valid untuk dereference?
15. Jika hosted main berakhir tanpa return, status?
16. Fungsi biasa nonvoid mencapai akhir lalu nilai dipakai. Legal?
17. Apa precondition?
18. Apa postcondition?
19. Objek lokal otomatis dideklarasikan dalam blok. Scope?
20. File-scope `static int x;` linkage?
21. Block-scope `static int x;` linkage dan duration?
22. Parameter nama dalam prototype scope sampai mana?
23. Label goto mempunyai scope apa?
24. Jika global x=4, lalu lokal x=9 dalam blok, sesudah blok global?
25. gcd(21,14) memanggil apa sebelum base?
26. Mengapa rekursi gcd terminasi?
27. Apakah C menjamin optimisasi tail recursive?
28. Apa beda beberapa recursive invocations terhadap automatic local variables?
29. int a[4]={5,7}; nilai a[2],a[3]?
30. int a[]={2,3,4}; jumlah elemen?
31. Array empat elemen int; indeks valid?
32. Bolehkah membentuk a+4 pada array panjang 4?
33. Bolehkah mengakses a[4]?
34. Apa rumus panjang array aktual?
35. Apakah array langsung dapat diassign dengan a=b?
36. Parameter `int a[10]`: apakah compiler mengirim length 10?
37. Arti `int a[static 10]` pada parameter?
38. Array matrix[2][3] int; indeks terakhir?
39. Apakah matrix[0][3] legal walaupun row-major?
40. Parameter `int m[][3]` setara int**?

## Evaluasi mandiri

1. Buat prototype fungsi min int dua operand dan implementasi aman pada rentang int penuh.
2. Jelaskan a sebelum/sesudah dua pemanggilan set_zero_if_present(&a) dan set_zero_if_present(NULL), a awal9.
3. Perbaiki header `int sample();` untuk API nol parameter lintas C17/C23; mengapa?
4. File-scope total, file-scope static helper, block-scope static count. Klasifikasikan scope/linkage/duration yang relevan.
5. Buktikan gcd(35,22) dengan trace dan ukuran terminasi.
6. Array int a[6]={1,8,-3,8,0}; nilai elemen terakhir dan max?
7. Fungsi max_int menerima n=0 dan output awal −5. Bagaimana status dan output? Mengapa?
8. Jelaskan mengapa sizeof(a)/sizeof(a[0]) dalam `void f(int a[10])` tidak menghitung 10.
9. matrix[3][4], hitung offset legal matrix[2][1] dalam unit int; tolak matrix[1][4].
10. Buat kontrak cell3 untuk n baris dan out, jelaskan kapan tidak mengevaluasi m[row][col].

## Pembahasan latihan

1. Bukan; itu prototype, tanpa body.

2. Definisi juga deklarasi ber-prototype; addition harus representable.

3. Yang pertama tidak menyatakan parameter secara lengkap; yang kedua menetapkan nol parameter.

4. Agar compiler memeriksa tipe kompatibel dari satu sumber antarmuka.

5. Tidak; gunakan struct yang memuat array atau pointer dengan kontrak yang tepat.

6. Tidak menghasilkan nilai yang dapat dipakai sebagai operand.

7. Tidak untuk pemanggilan tanpa deklarasi; butuh proper declaration.

8. Bisa menghasilkan dua external definition untuk fungsi sama.

9. a=5,b=6.

10. Tidak, parameter menerima salinan nilai.

11. a menjadi 7 karena objek yang ditunjuk diubah.

12. Tidak, kecuali ia diberikan alamat pointer untuk dimodifikasi lewat indirection.

13. Modifikasi int melalui p. Bukan jaminan universal data tak berubah.

14. Tidak; harus menunjuk objek sesuai tipe, lifetime, batas dan akses.

15. Seperti return 0.

16. UB; semua jalur nilai harus memberikan return.

17. Syarat yang harus dipenuhi pemanggil agar kontrak berlaku.

18. Jaminan keadaan/hasil sesudah fungsi sukses atau sesuai status kontrak.

19. Dari titik deklarasi sampai akhir blok, kecuali tersembunyi; lifetime mengikuti blok/entry.

20. Internal; static storage duration.

21. No linkage, static duration; nama lokal, objek hidup sepanjang program.

22. Akhir declarator.

23. Function scope.

24. Tetap 4 jika tidak dimodifikasi melalui jalur lain.

25. gcd(14,7), lalu gcd(7,0); hasil7.

26. Jika b positif, `a%b < b` dan nonnegatif; ukuran b menurun.

27. Tidak.

28. Setiap invocation punya instance otomatis terpisah.

29. 0,0.

30. 3.

31. 0..3.

32. Ya one-past; jangan dereference.

33. Tidak, UB.

34. sizeof a / sizeof a[0]. Tidak berlaku pointer parameter.

35. Tidak, array bukan modifiable lvalue untuk assignment.

36. Tidak, parameter disesuaikan ke int*. Panjang perlu kontrak terpisah.

37. Argumen wajib memberi akses setidaknya 10 elemen; bukan otomatis alokasi atau pemeriksaan runtime.

38. matrix[1][2].

39. Tidak, melewati subarray pertama.

40. Tidak, pointer ke array 3 int (int (*)[3]).

## Pembahasan evaluasi

1. `int min_int(int a,int b);` lalu body `return a < b ? a : b;`, tidak mengurangkan operand.

2. Call pertama menulis a=0, call kedua tidak melakukan dereference dan a tetap0.

3. `int sample(void);`. C17 daftar kosong tidak prototype, C23 bermakna nol parameter; (void) konsisten.

4. total file/external/static storage; helper function file/internal (storage duration kategori objek, bukan fungsi); count block/no linkage/static storage.

5. gcd(22,13),gcd(13,9),gcd(9,4),gcd(4,1),gcd(1,0), hasil1. Argumen kedua turun sampai 0, setiap remainder hanya ketika pembagi nonzero.

6. a[5]=0 karena partial initializer; maksimum8.

7. false, tetap−5. Tidak ada maksimum konvensional untuk array kosong; output tidak diubah pada error.

8. Array declarator pada parameter disesuaikan ke pointer. Pembilang ukuran pointer; penyebut ukuran int. Kebetulan angka sama tidak mengubah fakta.

9. Offset 4·2+1=9 int. Kolom4 di luar baris panjang4 walau byte berikut mungkin row2.

10. m null atau pointer array baris legal n, out null atau writable int; tolak null, row≥rows atau col≥3 sebelum subscript. Berhasil menghasilkan nilai; gagal output lama tetap.
