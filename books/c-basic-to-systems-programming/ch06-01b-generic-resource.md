# Bab 6.1 B — Generic, preprocessor dan lifecycle module

Abstraksi kode tidak hanya berarti memanggil fungsi. C memiliki preprocessor, pemilihan tipe, dan pada C23 alat inferensi tipe yang lebih baru. Kita akan membedakan substitusi token dari evaluasi ekspresi, lalu membangun batas module yang bisa diperiksa.

## CSP06.06 — Preprocessor macro, include guard dan evaluation

Preprocessor adalah tahap translasi sebelum analisis utama program C. Macro adalah aturan ekspansi token, bukan fungsi dengan tipe parameter.

Object-like macro mengganti nama dengan daftar token. Function-like macro memakai daftar parameter sebagai token yang dapat diganti. Contoh ilustratif:

```c
#define LIMIT 16
#define TWICE(x) (2 * (x))
```

TWICE(3+1) menjadi (2*(3+1)). Kurung pada parameter dan seluruh hasil membantu menjaga precedence.

Tetapi kurung tidak menyelesaikan masalah evaluasi berulang. Macro SQUARE(x) yang mengganti menjadi ((x)*(x)) akan menduplikasi argumen. Jangan memanggil SQUARE(i++) karena ekspansi memodifikasi i dua kali tanpa sequencing yang diperlukan, menyebabkan undefined behavior. Pilih fungsi yang menerima nilai sekali.

```c
static inline int square_small(int x)
{
    return x * x; /* precondition: product fits int */
}
```

Fungsi inline memiliki parameter bertipe dan argumen dievaluasi sekali pada pemanggilan. Kata inline tidak menjamin compiler memasukkan tubuh fungsi langsung di lokasi panggilan. Ia juga memiliki aturan linkage; static inline pada header biasa berguna untuk memberi definisi dengan internal linkage di setiap translation unit.

Macro untuk beberapa statement sering menggunakan pola do-while(0) agar bertindak sebagai satu statement struktur. Namun pola itu tidak membuat ekspansi hygienic: nama lokal dapat bentrok dan argumen tetap mungkin dievaluasi berulang. Untuk kontrak keamanan, sedapat mungkin pilih fungsi untuk operasi yang mempunyai side effect.

Operator # dalam replacement list melakukan stringization terhadap token argumen. Operator ## menempelkan token menjadi satu preprocessing token valid. Misalnya macro #define JOIN(a,b) a ## b, JOIN(item_,count) membentuk item_count. Stringization/pasting punya aturan expansion tersendiri; bila ingin ekspansi macro argumen sebelum token-paste, sering perlu macro perantara. Jangan mengandalkan concatenation token untuk mengganti pemeriksaan tipe.

Variadic macro C99 memakai ... dan __VA_ARGS__. C23 menambahkan __VA_OPT__ untuk menyisipkan token hanya ketika argumen variadik mempunyai isi yang relevan. Fitur itu bukan C17 portable. Pilih fitur bersama versi bahasa yang jelas.

Include guard melindungi satu header agar kontennya tidak diproses berulang dalam satu translation unit:

```c
#ifndef EXAMPLE_COUNTER_H
#define EXAMPLE_COUNTER_H

unsigned example_counter_value(void);

#endif
```

Saat pertama kali header dimasukkan, macro guard belum terdefinisi, maka deklarasi diproses. Saat dimasukkan lagi, kondisi salah. Guard bekerja per translation unit; ia bukan solusi definisi external global ganda dalam beberapa .c. Letakkan deklarasi eksternal di header, definisi tunggal di file .c (atau pola inline yang sesuai aturan).

Conditional compilation dapat memilih cabang berdasarkan standar yang dikompilasi. Jangan menyimpulkan dari compiler merek tertentu saja bahwa seluruh fitur suatu versi sudah didukung.

## CSP06.07 — _Generic, static assert dan type-generic interface

Generic berarti antarmuka dapat dipakai pada beberapa tipe dengan pemilihan implementasi yang benar. _Generic (mulai C11) memilih ekspresi berdasarkan tipe controlling expression, bukan membaca nilainya.

Contoh ilustratif:

```c
static int inc_int(int x)
{
    return x + 1; /* precondition: x < INT_MAX */
}

static double inc_double(double x)
{
    return x + 1.0;
}

#define INCREMENT(x) \
    _Generic((x), int: inc_int, double: inc_double)(x)
```

Pemilihan berdasarkan tipe x. Argumen controlling expression tidak dievaluasi; hanya hasil asosiasi yang dipilih dievaluasi. Karena macro memilih nama fungsi kemudian memanggilnya dengan x satu kali, efek samping argumen terjadi sekali pada pemanggilan ini. Ini tidak berarti semua _Generic macro aman; jika ekspansi menggunakan x dua kali pada ekspresi terpilih, masih dapat terjadi evaluasi berulang.

Setiap asosiasi harus memakai tipe objek lengkap non-variably-modified, dan tidak boleh ada dua tipe kompatibel dalam daftar. Default bersifat opsional. Tanpa default, tipe input harus cocok tepat satu asosiasi. Jika kita menambah alias typedef dari int sebagai cabang lain di samping int, cabang itu bukan tipe berbeda yang sah.

Cabang yang tidak dipilih tidak dievaluasi, tetapi tetap harus merupakan kode yang memenuhi persyaratan sintaks dan constraint yang berlaku. Tidak aman menempatkan ekspresi yang salah tipe dalam cabang lain hanya karena tidak dipilih. Pilih nama fungsi seperti contoh, kemudian argumen diperiksa pada pemanggilan fungsi terpilih.

N3096 memperjelas controlling expression mengalami konversi tipe lvalue/array/function sesuai aturan (tanpa mengevaluasi). Dalam C11/C17 pernah ada area interpretasi sekunder terkait qualifier; hindari dispatch rapuh yang mengandalkan const tingkat teratas atau decay tak jelas. Pilih tipe dasar yang tidak ambigu atau kendalikan ekspresi input eksplisit.

Static assertion adalah pemeriksaan pada translasi, bukan runtime. C17 memakai _Static_assert dengan pesan; assert.h juga menyediakan static_assert sebagai makro pada versi tersebut. Contoh:

```c
#include <limits.h>
_Static_assert(CHAR_BIT >= 8, "C byte has at least eight bits");
```

Syarat false menyebabkan diagnostic ketika translasi. C23 menambah static_assert sebagai keyword serta bentuk tanpa pesan. Static assertion tidak dapat memeriksa ukuran buffer runtime atau hasil allocator. Assert dari assert.h adalah pemeriksaan runtime yang bisa dinonaktifkan melalui NDEBUG; jangan menaruh operasi wajib di dalam assert.

Type-generic API tetap perlu kontrak numerik. Fungsi inc_int dapat menyebabkan UB jika overflow; pemilihan generik tidak membuat operasi semula aman. Periksa batas atau gunakan varian yang menerima status.

## CSP06.08 — C23 nullptr, typeof, auto, constexpr dan attribute

Bagian berikut menggambarkan fitur C23 menurut N3096, bukan kode target C17. Dukungan toolchain aktual harus diuji dengan mode standar yang sesuai. Jangan menyamakan fitur C dengan fitur bernama sama pada C++.

**nullptr.** Konstanta null bertipe nullptr_t dapat dikonversi ke tipe pointer dan menghasilkan nilai null. Ini menghindari sebagian ambiguitas literal 0 dan makro NULL bertipe berbeda. Null tetap tidak dapat didereferensikan. Contoh C23 ilustratif:

```c
#include <stddef.h>
int *p = nullptr;
```

**typeof.** Menyebut tipe ekspresi atau type-name, mempertahankan qualifier. typeof_unqual menghasilkan tipe non-atomic unqualified pada tingkat yang sesuai. Untuk tipe bukan variably modified, operand typeof tidak dievaluasi. Bila tipe variably modified, aturan evaluasi berbeda; jangan memasukkan side effect ke dalam operand sembarang.

```c
const int amount = 5;
typeof(amount) another = 6;        /* const int */
typeof_unqual(amount) mutable = 6; /* int */
```

Ini C23, bukan compile test C17. Typeof array biasa mempertahankan tipe array di konteks tersebut; parameter array yang sudah disesuaikan tetap pointer.

**Auto inference.** C23 mengizinkan deklarasi tipe disimpulkan dari initializer. Auto tidak berarti objek berubah tipe saat assignment berikutnya.

```c
auto x = 4;       /* int */
auto q = &x;      /* int * */
auto y = 1.25;    /* double */
```

Tipe disimpulkan setelah konversi yang dinyatakan standar. Gunakan bentuk deklarator identifier langsung, satu deklarasi dengan initializer yang sesuai. N3096 membatasi bentuk sintaks portabel; jangan menyalin bentuk auto *p C++ secara otomatis. Scope identifier inferensi baru juga memiliki aturan khusus; jangan merujuk nama yang sama dalam initializer untuk shadowing. C17 auto dengan tipe eksplisit memiliki makna storage-class, bukan type inference.

**Constexpr.** Dalam C23, constexpr menyediakan objek konstan dengan initializer konstan yang memenuhi syarat. Bukan dukungan umum fungsi constexpr seperti C++. Contoh:

```c
constexpr int lanes = 4;
int scratch[lanes]; /* bound constant in C23 */
```

Const int biasa pada C17 tidak otomatis menjadi integer constant expression untuk bound array atau label case. Untuk konstanta aritmetika kecil C17, enum dapat digunakan sesuai batas int.

**Attribute.** Atribut C23 menggunakan sintaks [[...]] untuk informasi pada entitas. Contoh nodiscard menganjurkan diagnostic bila hasil fungsi diabaikan; maybe_unused menandai entitas yang mungkin sengaja tidak digunakan; deprecated menandai interface lama. Atribut bukan pemeriksa kebenaran runtime. Contoh deklarasi:

```c
[[nodiscard]] bool update_value(int *out);
```

Perlu stdbool.h pada mode yang memerlukannya. Nodiscard mendorong peringatan, tidak memastikan pemanggil benar-benar memeriksa hasil. Bila atribut tidak didukung oleh toolchain, gunakan versi antarmuka yang kompatibel, dan tetap dokumentasikan status yang wajib diperiksa.

## CSP06.09 — Flexible array member dan variable-length array

Flexible array member (FAM) ialah anggota array dengan ukuran tidak lengkap pada posisi terakhir dalam struct yang memenuhi syarat anggota bernama. Ia memungkinkan header metadata dan kapasitas elemen tambahan berada pada satu alokasi.

```c
struct Packet {
    size_t len;
    unsigned char data[];
};
```

Sizeof struct Packet tidak mencakup jumlah elemen dinamis; ia memperhitungkan header dan kemungkinan padding. Offset data ialah offsetof(struct Packet,data). Untuk menampung n elemen, pola konservatif adalah sizeof(struct Packet)+n*sizeof(element), dengan pengecekan overflow perkalian serta penjumlahan. Jumlah yang ditulis pada len harus sesuai kapasitas yang benar-benar dialokasikan; mengubah len saja tidak memperbesar alokasi.

Jika n nol, header masih dapat dialokasikan, tetapi jangan mengakses data[0] atau membentuk end pointer dari array tanpa elemen; standar memiliki rincian khusus kasus FAM kosong. Tidak perlu bergantung pada padding yang kebetulan cukup untuk satu elemen.

Assignment struct yang memuat FAM hanya menyalin anggota tetap sesuai aturan, bukan otomatis seluruh payload dinamis. Untuk clone, alokasikan ukuran yang tepat, salin metadata dan konten sesuai panjang yang valid, dan perjelas owner.

VLA (*variable-length array*) adalah array yang bound-nya ditentukan runtime, misalnya parameter n yang telah diperiksa positif:

```c
void example(size_t n)
{
    /* For illustration only: caller must bound n to a safe range. */
    int tmp[n];
    tmp[0] = 1;
    /* use only valid initialized elements */
}
```

Ukuran VLA tidak berubah selama lifetime instans tersebut. Ukuran harus positif saat dievaluasi, dan terlalu besar bisa menghabiskan storage tanpa mekanisme pelaporan malloc. VLA automatic merupakan fitur opsional C11/C17, dan dukungan VLA automatic tetap conditional di C23; C23 membedakan dukungan variably modified type untuk konteks lain. Jangan bergantung pada VLA automatic ketika target tidak diketahui. Gunakan batas kapasitas kecil teruji atau alokasi dinamis dengan error handling.

VLA berbeda dari FAM. VLA menentukan ukuran satu objek array saat dibuat; FAM adalah anggota tail dari objek struct yang ukuran penyimpanannya disediakan melalui alokasi. Tidak boleh membuat member dengan tipe variably modified sembarang dalam struct.

## CSP06.10 — Resource lifecycle dan robust module boundary

Module mengelompokkan fungsi/tipe dan mendefinisikan interface public serta implementasi private. Resource lifecycle adalah urutan akuisisi, penggunaan dan pelepasan sesuai kontrak.

Untuk setiap fungsi, jelaskan:
- input: null boleh atau tidak, kapasitas, lifetime dan range;
- ownership: diterima, dipinjam, atau ditransfer;
- hasil: status, nilai keluaran, kapan state berubah;
- failure: perubahan parsial atau failure atomicity;
- concurrency: apakah diperlukan sinkronisasi luar.

Pola resource yang sering dipakai:
- initializer mengembalikan keadaan kosong sah;
- create memperoleh resource dan mengembalikan owner pada keberhasilan;
- operasi memerlukan handle masih hidup dan memeriksa status;
- destroy melepaskan tepat resource yang dimiliki;
- jika perlu, fungsi caller menimpa handle null setelah destroy, tetapi alias lain tidak otomatis berubah.

Cleanup bisa lebih sulit ketika ada beberapa resource atau callback. Gunakan jalur yang melepaskan seluruh resource yang telah diakuisisi sesuai urutan dependensi. Jangan memanggil callback dengan state setengah valid jika callback berhak masuk kembali. Pisahkan preparation dan commit agar error tidak merusak invariannya. Thread safety, reentrancy, idempotent destroy, dan failure atomicity adalah jaminan berbeda; definisikan masing-masing bila dibutuhkan.

### Contoh uji C17 mandiri

Program ini menguji generic dispatch dengan evaluasi satu kali, static assertion, FAM berukuran positif, dan cleanup yang menimpa owner. Uji tidak memakai VLA opsional atau fitur C23; kode C23 sebelumnya bersifat ilustratif. Jalur alokasi gagal ditangani melalui status.

<!-- c17-test: csp06-generic-flexible-packet -->
```c
#include <assert.h>
#include <limits.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>

_Static_assert(CHAR_BIT >= 8, "byte width");

static int identity_int(int x)
{
    return x;
}

static unsigned identity_unsigned(unsigned x)
{
    return x;
}

#define IDENTITY(x) \
    _Generic((x), int: identity_int, unsigned: identity_unsigned)(x)

struct Packet {
    size_t len;
    unsigned char data[];
};

static struct Packet *packet_create(size_t n)
{
    if (n > SIZE_MAX - sizeof(struct Packet)) {
        return NULL;
    }
    struct Packet *p = malloc(sizeof *p + n);
    if (p == NULL) {
        return NULL;
    }
    p->len = n;
    for (size_t i = 0; i < n; ++i) {
        p->data[i] = 0;
    }
    return p;
}

static bool packet_set(struct Packet *p, size_t i,
                       unsigned char value)
{
    if (p == NULL || i >= p->len) {
        return false;
    }
    p->data[i] = value;
    return true;
}

static void packet_destroy(struct Packet **owner)
{
    if (owner != NULL) {
        free(*owner);
        *owner = NULL;
    }
}

int main(void)
{
    int n = 5;
    int value = IDENTITY(n++);
    assert(value == 5 && n == 6);
    unsigned u = IDENTITY(4u);
    assert(u == 4u);

    struct Packet *p = packet_create(3);
    if (p == NULL) {
        return EXIT_FAILURE;
    }
    bool ok = packet_set(p, 1, 9);
    assert(ok && p->data[0] == 0 && p->data[1] == 9);
    ok = packet_set(p, 3, 8);
    assert(!ok && p->data[1] == 9);

    packet_destroy(&p);
    assert(p == NULL);
    packet_destroy(&p);
    assert(p == NULL);
    return EXIT_SUCCESS;
}
```

Pada IDENTITY(n++), tipe controlling expression ditentukan tanpa mengevaluasi ekspresinya. Argumen fungsi yang dipilih mengevaluasi n++ sekali. Penjumlahan ukuran allocation diperiksa; karena elemen unsigned char mempunyai sizeof satu, n sama dengan jumlah byte elemen. Indeks 3 ditolak untuk panjang 3 sebelum akses. Destroy kedua aman untuk variabel owner yang sudah diubah menjadi null, tidak memberi izin melepas alias dangling.

## Latihan bertahap

1. Apakah macro merupakan fungsi dengan parameter bertipe?
2. Apa beda object-like dan function-like macro?
3. Mengapa parameter macro ekspresi sering diberi kurung?
4. Apakah kurung mencegah evaluasi ganda SQUARE(i++)?
5. Mengapa inline function dapat lebih aman untuk argumen berefek samping?
6. Apakah inline menjamin tidak ada call instruction?
7. Apa fungsi operator # pada replacement list macro?
8. Apa fungsi operator ##?
9. Apa kegunaan include guard?
10. Apakah include guard menjamin definisi external global tidak berganda di translation unit berbeda?
11. Apakah _Generic memilih berdasarkan nilai runtime?
12. Apakah controlling expression _Generic dievaluasi?
13. Jika macro memilih function designator kemudian memanggil fungsi dengan argumen sekali, berapa evaluasi argumen runtime?
14. Bolehkah asosiasi int dan typedef int MyInt menjadi dua cabang berbeda dalam satu _Generic?
15. Apakah cabang tidak dipilih boleh melanggar constraint sintaks?
16. Apa tujuan default pada generic selection?
17. Apakah static assertion bisa menguji kegagalan malloc runtime?
18. Apa beda _Static_assert C17 dan assert runtime?
19. Mengapa operasi wajib tidak boleh ditulis dalam assert?
20. Apa tipe peran nullptr pada C23?
21. Bolehkah dereferensi nullptr?
22. Apa perbedaan typeof dan typeof_unqual?
23. Apakah typeof selalu mengevaluasi operand?
24. Mengapa operand variably modified perlu perhatian?
25. Dalam C23 auto x=4;, tipe x?
26. Apakah auto x dapat berubah tipe setelah assignment lain?
27. Apa beda auto C17 dengan inferensi auto C23?
28. Apakah constexpr C23 otomatis menyediakan fungsi constexpr model C++?
29. Apa manfaat [[nodiscard]]?
30. Apakah [[nodiscard]] membuktikan status sudah ditangani?
31. Apa posisi FAM dalam struct?
32. Apakah sizeof struct FAM mencakup payload n elemen yang diminta runtime?
33. Menambah len saja pada FAM apakah memperbesar blok?
34. Bagaimana menghitung ukuran alokasi FAM secara aman?
35. Apakah copy assignment header FAM menyalin semua byte payload?
36. Apa beda VLA dan FAM?
37. Apakah C17 menjamin semua implementasi mendukung VLA automatic?
38. Apakah n=0 valid sebagai bound VLA biasa?
39. Apa arti idempotent destroy untuk variabel owner yang dikosongkan?
40. Apakah fungsi yang failure-atomic otomatis thread-safe?

## Pembahasan latihan

**1.** Tidak. Macro mengganti token sebelum analisis program utama.

**2.** Object-like mengganti nama tanpa argumen; function-like menerima daftar argumen token.

**3.** Menjaga struktur precedence ketika argumen berupa ekspresi kompleks.

**4.** Tidak. Ekspansi masih menduplikasi i++, menghasilkan modifikasi tak tersekuens.

**5.** Fungsi mempunyai parameter bertipe dan evaluasi argumen sekali per pemanggilan.

**6.** Tidak. Compiler memilih implementasi sesuai aturan dan optimasi.

**7.** Stringization: menghasilkan literal string dari token parameter sesuai aturan.

**8.** Token-pasting: menyatukan token menjadi preprocessing token valid.

**9.** Mencegah konten header diproses berulang dalam satu translation unit.

**10.** Tidak. Guard berlaku per translation unit.

**11.** Tidak, tipe controlling expression.

**12.** Tidak.

**13.** Sekali dalam pola tersebut.

**14.** Tidak. Alias typedef int kompatibel dengan int, sehingga dua asosiasi tidak sah.

**15.** Tidak. Cabang tidak dievaluasi, tetapi harus memenuhi aturan kode.

**16.** Menyediakan pilihan ketika tidak ada tipe yang cocok, jika kontrak memang mengizinkan.

**17.** Tidak, static assertion memerlukan ekspresi konstan pada translasi.

**18.** Static assertion diperiksa saat translasi; assert memeriksa kondisi runtime ketika diaktifkan.

**19.** NDEBUG dapat menghapus evaluasinya, menghilangkan operasi wajib.

**20.** Konstanta null bertipe nullptr_t, dikonversi menjadi null pointer pada tipe pointer.

**21.** Tidak.

**22.** Typeof mempertahankan qualifier; typeof_unqual menghasilkan tipe non-atomic unqualified yang sesuai.

**23.** Tidak.

**24.** Jika tipe operand variably modified, aturan evaluasi berbeda; side effect mungkin terjadi.

**25.** Int.

**26.** Tidak. Tipe disimpulkan pada deklarasi.

**27.** Auto C17 merupakan storage-class dengan tipe eksplisit; C23 menambah type inference dengan initializer.

**28.** Tidak. C23 constexpr yang dibahas ialah specifier objek dengan initializer konstan yang memenuhi syarat.

**29.** Mendorong diagnostic bila hasil fungsi yang ditandai diabaikan.

**30.** Tidak. Diagnostic bukan bukti tindakan pemanggil.

**31.** Anggota terakhir struct yang memenuhi syarat anggota bernama.

**32.** Tidak, ukuran header statis plus padding yang diizinkan; payload memerlukan alokasi tambahan.

**33.** Tidak, metadata berubah tetapi ukuran penyimpanan tidak.

**34.** Periksa perkalian n*ukuran elemen dan penjumlahan dengan sizeof header sebelum malloc.

**35.** Tidak otomatis. Metadata tetap dan konten dinamis membutuhkan copy yang disengaja.

**36.** VLA adalah objek array dengan ukuran runtime pada deklarasi; FAM adalah tail array anggota struct yang memerlukan penyimpanan tambahan.

**37.** Tidak, VLA automatic conditional/opsional pada C17.

**38.** Tidak. Bound VLA yang dievaluasi harus positif.

**39.** Pemanggilan destroy kedua pada variabel owner yang sudah kosong tidak melakukan pelepasan ilegal; alias dangling tetap tidak sah.

**40.** Tidak. Failure atomicity adalah kontrak kegagalan, bukan sinkronisasi antar-thread.

## Evaluasi mandiri

Empat poin per soal, target 32 dari 40.

1. Jelaskan ekspansi macro TWICE(x) yang ditulis tanpa kurung pada x atau hasil. Mengapa ekspresi kompleks dan konteks luar dapat mengubah makna? Beri perbaikan.
2. Macro SQUARE(x) didefinisikan ((x)*(x)). Jelaskan mengapa SQUARE(i++) tak sah dan bagaimana menggantinya dengan fungsi.
3. Dua file .c memasukkan header dengan include guard dan definisi global external sama. Mengapa guard tidak mencegah masalah? Beri struktur deklarasi/definisi.
4. Buktikan IDENTITY(n++) pada test menaikkan n tepat sekali dengan menjelaskan pemilihan _Generic.
5. Jelaskan mengapa _Generic tidak boleh memiliki int dan typedef int sebagai asosiasi berbeda, serta mengapa syntax error dalam cabang tidak dipilih tetap masalah.
6. Bandingkan static assert, runtime assert dan error check biasa untuk kondisi hasil malloc.
7. Untuk C23 auto q=&x; jika x bertipe int, apa tipe q? Bedakan typeof(x) dan typeof_unqual(x) jika x const int.
8. Rancang syarat checked allocation untuk FAM struct berukuran H dan elemen s byte, n elemen. Beri batas perkalian dan penjumlahan.
9. Bandingkan VLA automatic dengan alokasi dinamis untuk masukan n yang berasal dari user; bahas risiko, pengujian dan penanganan gagal.
10. Jelaskan mengapa packet_destroy(&p) dapat dipanggil dua kali pada test, tetapi tidak boleh memanggil destroy terhadap alias yang menyimpan pointer lama.

## Pembahasan evaluasi

**1.** Misalnya macro TWICE(x) 2*x dengan argumen 3+1 menghasilkan token 2*3+1, bernilai 7, bukan 8. Konteks luar juga dapat mengikat operator dengan cara tak diinginkan bila tidak ada kurung hasil. Gunakan #define TWICE(x) (2*(x)). Ini memperbaiki precedence tetapi tidak memberi jaminan overflow matematis.

**2.** Ekspansi ((i++)*(i++)) dapat memodifikasi i dua kali tanpa sequencing yang dipersyaratkan; UB. Ganti dengan fungsi static inline int square_small(int x) yang menerima satu nilai dan mengembalikan x*x dengan prasyarat produk muat. Panggil square_small(i++); hanya satu evaluasi increment, selama increment dan produk sendiri sah.

**3.** Guard mencegah pengulangan dalam satu translation unit, bukan menghapus definisi dalam file lain. Header sebaiknya berisi deklarasi extern yang sesuai; satu file .c memuat definisi external tunggal. Jika memakai static inline fungsi pada header, ikuti aturan linkage internal yang berbeda.

**4.** Controlling expression _Generic bertipe int, tidak dievaluasi. Asosiasi int memilih identity_int. Argumen pada pemanggilan fungsi hasil seleksi adalah n++ yang dievaluasi sekali: nilai lama 5 dikirim, n menjadi 6. Hasil fungsi 5.

**5.** Typedef tidak membuat tipe berbeda; kedua nama menunjuk tipe kompatibel, melanggar aturan tidak ada asosiasi kompatibel ganda. Ekspresi tidak dipilih memang tidak dievaluasi, tetapi translator masih memproses sintaks dan constraint. Gunakan pilihan function designator bertipe benar, bukan ekspresi salah tipe yang diharapkan hilang.

**6.** Static assertion memeriksa sifat konstan saat translasi (misalnya tipe cukup lebar). Runtime assert memeriksa kondisi saat eksekusi jika aktif, cocok untuk asumsi internal dan test. Kegagalan malloc merupakan kemungkinan runtime biasa yang perlu if dan status/cleanup; jangan hanya assert karena bisa hilang dengan NDEBUG atau menghentikan program tanpa penanganan.

**7.** Q bertipe int pointer bila x int biasa. Jika x const int, typeof(x) menghasilkan const int; typeof_unqual(x) menghasilkan int. Typeof mempertahankan qualifier sedangkan typeof_unqual menghapus pada tingkat yang ditentukan. Sintaks ini hanya ditargetkan C23.

**8.** Untuk s positif, cek $n\le\lfloor\text{SIZE\_MAX}/s\rfloor$. Hitung $b=ns$ hanya jika sah. Lalu cek $b\le\text{SIZE\_MAX}-H$ sebelum menambah H+b. Jika s nol, tangani kebijakan tipe/ukuran terlebih dahulu tanpa pembagian nol. Pada FAM tipe elemen lengkap, sizeof elemen positif; alokasikan H+b, periksa hasil, inisialisasi metadata dan payload yang digunakan.

**9.** VLA automatic membutuhkan bound positif dan kapasitas penyimpanan yang cocok; ukuran dari user harus dibatasi agar tidak menghabiskan stack/penyimpanan automatic, dan dukungan VLA conditional. Alokasi dinamis memungkinkan pemeriksaan overflow dan hasil allocator eksplisit, plus kewajiban free. Keduanya membutuhkan bounds dan lifetime. Jangan membuat VLA besar dari nilai tak dipercaya tanpa kebijakan batas.

**10.** Destroy mengambil alamat variabel owner p, memanggil free pada blok valid atau null, lalu menulis p=NULL. Panggilan berikutnya melihat null dan free(NULL) tidak melakukan apa pun. Sebaliknya alias lama ke blok yang sama tetap dangling; bukan nilai null otomatis dan tidak boleh dipakai lagi, termasuk untuk free.

## Kredit dan batas cakupan sumber

K23: WG14, [N3096 working draft C23](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), §§6.10.1–2, 6.10.4–6.10.4.5 (halaman cetak 177–184), 6.5.1.1 (72–73), 6.7.11 (140), 6.3.2.3–4 (49–50), 6.7.2.5 (115–118), 6.7.9 (133–134), 6.7.1 (97–101), 6.7.12 (atribut), 6.7.2.1 paragraf 20 (105–106), 6.7.6.2 (126–127), 7.24.3. Klaim C23 dibatasi fitur draf dan dukungan compiler.

K33: Jens Gustedt, *Modern C, Third Edition*, Manning, [panduan cakupan resmi penerbit](https://livebook.manning.com/learn/modern-c-third-edition) Ch10 §§10.1–10.2, Ch13 §13.1.3, Ch15 §§15.5–15.6, Ch17 §§17.1–17.4, Ch18 §§18.1–18.3, Ch5 §5.6.5. Isi lengkap tidak dinyatakan dibaca karena akses naskah lengkap terbatas. Aturan teknis dipastikan dari bagian draf WG14 yang tersedia, naskah dan contoh uji ditulis orisinal.
