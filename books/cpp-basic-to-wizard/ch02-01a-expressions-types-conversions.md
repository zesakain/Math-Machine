# Bab 2.1 A — Ekspresi, tipe dan konversi C++

Kita mengenal perbedaan sintaks dan semantik dari C serta teori bahasa. Sekarang sebuah ekspresi C++ perlu dianalisis dari tiga arah: tipe, kategori nilai, dan kapan evaluasi terjadi. Ketiga informasi itu tidak selalu tertulis eksplisit di source.

Baseline bab ini adalah C++20, dengan bagian C++23 diberi tanda. Kesimpulan yang tergantung implementasi tidak boleh dianggap pasti hanya karena komputer kita menggunakan int 32 bit.

## CPW02.01 — Tipe fundamental dan tipe extended

Fundamental berarti dasar atau fondasi. Standar C++ membedakan tipe fundamental seperti void, integral, dan floating-point dari tipe majemuk seperti pointer, reference, array, class dan fungsi.

Bool menyimpan nilai logis. Char, signed char, unsigned char merupakan tiga tipe berbeda. Signedness char biasa ditentukan implementasi. Tipe char8_t dari C++20 berbeda dari char. Wchar_t, char16_t, char32_t berguna sebagai tipe kode unit sesuai aturan masing-masing; satu kode unit bukan jaminan satu karakter Unicode utuh.

Integer standar bertanda adalah signed char, short, int, long, long long dengan lebar minimal sesuai standar. Ukuran aktual tidak harus berbeda. Jika mesin menyediakan tipe integer extended, tipe itu dapat menjadi bagian implementasi C++ tanpa menjadikan semua nama ekstensi portabel.

Contoh: long dapat berukuran 32 bit atau 64 bit. Jangan memilih long hanya karena ingin format file 64 bit. Tipe seperti std::uint32_t tersedia hanya bila implementasi memiliki tipe tepat 32 bit yang memenuhi persyaratannya. Untuk menulis algoritma batas nilai, gunakan `std::numeric_limits<T>`. Ukuran sizeof dihitung dalam byte C++; CHAR_BIT tidak harus 8.

Floating-point memiliki tipe standar float, double, long double. C++23 memperluas model konversi dengan rank dan subrank floating-point serta mendukung tipe extended bila implementasi menyediakan. Tidak otomatis semua lingkungan memiliki std::float16_t.

Epistemologi: standar menentukan batas; dokumentasi compiler menentukan implementasi yang dipilih; tes melaporkan perilaku pada konfigurasi tertentu. Ketiganya bukan sumber bukti yang sama.

## CPW02.02 — CV qualifier dan reference

CV adalah singkatan const dan volatile. Const membatasi modifikasi melalui akses yang berkualifikasi const; tidak otomatis membuktikan seluruh objek tidak berubah melalui alias lain.

Pada contoh deklarasi:

```cpp
int n = 5;
const int& view = n;
n = 8; // view sekarang membaca 8
```

Reference (dari refer, merujuk) adalah alias dalam model bahasa. Setelah diinisialisasi, assignment pada reference adalah assignment ke referent, bukan mengikat ulang reference.

Top-level const pada pointer membatasi perubahan pointer itu sendiri, sedangkan pointee const membatasi perubahan objek melalui pointer. Baca deklarasi ini:
- const int* p: pointer ke int yang dibaca sebagai const.
- int* const p: pointer yang tidak dapat diarahkan ulang melalui p.
- const int* const p: kedua pembatasan.

Volatile bukan alat sinkronisasi antar-thread dan tidak mengganti atomics. Efek akses volatile sesuai aturan abstract machine dan implementasi untuk konteks tertentu; bab concurrency membahas data race.

Const correctness adalah kontrak akses, bukan mekanisme ownership. Const reference tidak menjamin objek hidup cukup lama, dan tidak otomatis milik pemanggil atau penerima.

## CPW02.03 — Kategori nilai

Value category adalah klasifikasi ekspresi, bukan jenis objek. Lima istilah modern: lvalue, xvalue, prvalue, glvalue, rvalue. Lvalue dan xvalue merupakan glvalue: ekspresi menunjukkan identitas objek atau fungsi. Prvalue menghitung nilai atau menginisialisasi hasil. Xvalue adalah glvalue yang sumber dayanya dapat digunakan kembali. Rvalue mencakup prvalue dan xvalue.

Huruf l secara historis terkait sisi kiri assignment, tetapi definisi modern tidak sama dengan "bisa ditulis di kiri". Const lvalue sering tidak dapat di-assign. Huruf x berasal dari expiring; p dari pure pada prvalue; g dari generalized.

```text
expressions
├─ glvalue: lvalue, xvalue
└─ rvalue: xvalue, prvalue
```

Contoh int n=1; ekspresi n adalah lvalue. Ekspresi 2 adalah prvalue. std::move(n) adalah xvalue, tetapi tidak memindahkan data sendirinya. Ia menyiapkan kategori agar overload move mungkin dipilih.

Jika deklarasi int&& r=3; ekspresi nama r tetap lvalue. Tipe deklarasi r adalah int&&. Ini alasan forwarding menggunakan cast kategori, bukan hanya nama parameter.

Decltype(p) untuk unparenthesized id-expression p memberi tipe deklarasi yang relevan. Decltype((p)) mengikuti kategori ekspresi: lvalue T menghasilkan T&, xvalue T&&, prvalue T. Gunakan aturan ini untuk menguji hipotesis secara compile-time.

## CPW02.04 — Inisialisasi dan narrowing

Initialization berasal dari initial: menetapkan keadaan awal. Assignment terjadi setelah objek ada. Deklarasi int x{}; zero-initialize hasil int menjadi nol. Deklarasi int x; pada automatic local tidak otomatis menghasilkan nilai yang bisa dibaca; membaca nilai indeterminate int biasa dilarang dalam C++20/23.

Tiga bentuk yang sering ditemui:
- int a = 7; copy-initialization.
- int b(7); direct-initialization.
- int c{7}; direct-list-initialization.

Braces membantu menolak narrowing. Misalnya int x{3.5}; ill-formed, sedangkan int x=3.5; melakukan floating-integral conversion yang membuang pecahan jika nilai representabel. Conversion float-ke-int di luar batas representabel tidak aman.

Jangan menganggap braces selalu setara parentheses. Untuk `vector<int>`, `vector<int>`(3,7) membentuk tiga elemen bernilai 7, sedangkan `vector<int>`{3,7} membentuk dua elemen 3 dan 7. List-initialization dapat memberi prioritas initializer_list constructor.

Narrowing dalam list-init mengikuti aturan spesifik, termasuk pengecualian constant expression yang tepat representabel untuk beberapa integral conversion. Braces bukan bukti bahwa seluruh perhitungan runtime bebas overflow. Cek batas sebelum operasi, bukan setelah overflow.

## CPW02.05 — Operator dan precedence

Operator menentukan komputasi atau efek. Precedence menentukan pengelompokan ekspresi, associativity memilih pengelompokan ketika operator punya tingkat sama. Istilah precedence berasal dari mendahului, associativity dari asosiasi atau pengelompokan.

a+b*c menjadi a+(b*c). a−b−c dikelompokkan (a−b)−c. Assignment dikelompokkan kanan: a=b=c adalah a=(b=c). Namun pengelompokan tidak menyatakan semua urutan evaluasi.

Contoh f(g(), h()) pada C++20/23: evaluasi argumen tidak berurutan pasti kiri dahulu; inisialisasi parameter indeterminately sequenced satu terhadap lainnya, bukan interleaving bebas. Jangan menggantungkan hasil pada apakah g dipanggil sebelum h.

Built-in && dan || mengevaluasi kiri, short-circuit kanan. Built-in conditional ?: memilih hanya satu cabang. Overload operator && atau || menjadi pemanggilan operator function; ia tidak memberi short-circuit seperti operator bawaan.

Operator overload tidak dapat mengubah precedence atau jumlah operand dari operator tersebut. Ia dapat mempunyai arti yang berbeda untuk tipe class. Pilih arti yang sesuai harapan pengguna API.

## CPW02.06 — Promosi dan konversi

Promotion bukan semua conversion. Integral promotions mengubah tipe integer kecil ke int jika seluruh nilainya representabel, jika tidak ke unsigned int (aturan untuk tipe karakter khusus memiliki rincian tersendiri). Bool menjadi int 0/1. Float ke double merupakan floating-point promotion.

Usual arithmetic conversions memilih tipe umum untuk operator tertentu. Jika satu operand unsigned dan satu signed setelah promotion, keputusan mempertimbangkan rank dan representasi. Bila rank unsigned setidaknya rank signed, signed menjadi unsigned. Bila signed dapat merepresentasikan seluruh nilai unsigned, unsigned menjadi signed. Jika tidak, keduanya menjadi versi unsigned dari tipe signed.

Contoh int(-1) dan unsigned int(1) menjadi dua unsigned int untuk perbandingan. Nilai −1 berubah menjadi UINT_MAX, sehingga perbandingan kurang-dari antara −1 dan 1u salah. Jangan berharap tipe operand kiri menentukan tipe hasil.

Unsigned integer arithmetic menggunakan modulo 2^N; signed overflow pada built-in arithmetic merupakan undefined behavior. Ini berbeda dari konversi integral C++20/23 yang memilih nilai tujuan kongruen modulo lebar tujuan. Konversi tidak membenarkan mengeksekusi overflow signed lebih dahulu.

Contoh unsigned max + 1u memberi 0. Untuk int max + 1, periksa batas sebelum menghitung. Fungsi std::cmp_less sejak C++20 membantu membandingkan integer signed/unsigned tanpa jebakan konversi campuran, dengan kategori tipe yang didukungnya.

Explicit cast menuliskan maksud, tetapi bukan validasi. `static_cast<int>`(d) dapat tetap salah bila d di luar batas. Pilih tipe awal, ketahui kontrak, dan validasi representabilitas.

## CPW02.07 — Dasar overload resolution

Overload berasal dari load, menambahkan beban atau beberapa makna pada nama. Dua fungsi mempunyai satu nama dengan parameter yang berbeda secara sah. C++ mencari kandidat, memilih yang viable (dapat dipanggil menurut arity, konversi dan constraint), lalu memilih satu best viable.

Untuk fungsi f(int) dan f(double), f(2) memilih int (exact), f(2.0) memilih double. Jika f(short) dan f(double) dipanggil int, keduanya memakai konversi; tidak selalu ada pemenang.

Secara umum peringkat standard conversion sequence adalah exact match, promotion, conversion. Terdapat aturan tie-break dan urutan partial, jadi bukan sekadar menjumlahkan skor. Jika kandidat A lebih baik pada parameter pertama dan B lebih baik pada parameter kedua, bisa ambigu.

Contoh overload g(int,double) dan g(double,int), dipanggil g(1,1). Masing-masing menang pada satu argumen dan kalah pada yang lain; panggilan ambigu. Jangan mengeksekusi contoh ill-formed; diagnostic compiler adalah bukti penolakan.

Return type saja tidak membedakan overload fungsi biasa. Default argument mempengaruhi viability, tetapi tidak menambah signature pembeda. Fungsi deleted tetap dapat menjadi kandidat terbaik; jika terpilih, panggilan ill-formed.

## CPW02.08 — Kontrol dan batas kesalahan

If, switch, while, for, dan range-for memberi bentuk kontrol. Kondisi if memerlukan contextual conversion to bool; ini dapat menggunakan explicit conversion operator bool dari class yang sesuai. Switch memakai integral/enum atau conversion class yang sah, bukan arbitrary string.

If constexpr (C++17) membuang cabang berdasarkan constant expression sesuai aturan template dan konteks. Ini bukan pengganti runtime if dan tidak membuat semua syntax error tersembunyi. Dalam template, cabang discarded yang memenuhi ketentuan tidak diinstansiasi; di luar template kode masih diperiksa secara semantik.

Kesalahan perlu diklasifikasikan:
- Ill-formed: program melanggar aturan pembentukan; dalam banyak kasus diagnostic diperlukan, tetapi terdapat aturan no diagnostic required.
- Undefined behavior: standar tidak memberikan jaminan perilaku.
- Implementation-defined: implementasi memilih dan mendokumentasikan.
- Unspecified: implementasi mendapat pilihan yang diizinkan tanpa wajib mendokumentasikan pilihan itu.

Asserts berguna memeriksa invariant saat debug, tetapi dapat dihapus melalui NDEBUG. Jangan menggunakan assert sebagai satu-satunya validasi input publik. Exception adalah mekanisme kontrol error yang berbeda dari UB atau diagnostic.

### Fixture C++20

Fixture berikut membuktikan contoh portabel tanpa sengaja mengeksekusi UB. Tipe diuji dengan static_assert, nilai dan jejak diuji dengan assert biasa. Tidak mengasumsikan ukuran int tepat 32 bit.

<!-- cxx20-test: cpw-expression-conversion-contract -->
```cpp
#include <cassert>
#include <limits>
#include <optional>
#include <type_traits>
#include <utility>
#include <vector>

constexpr int chosen(int) { return 1; }
constexpr int chosen(double) { return 2; }

std::optional<int> checked_add(int a, int b) {
    constexpr int hi = std::numeric_limits<int>::max();
    constexpr int lo = std::numeric_limits<int>::min();
    if ((b > 0 && a > hi - b) || (b < 0 && a < lo - b))
        return std::nullopt;
    return a + b;
}
int main() {
    int x = 3;
    const int& read = x;
    x = 9;
    assert(read == 9);

    int&& r = 4;
    static_assert(std::is_same_v<decltype(r), int&&>);
    static_assert(std::is_same_v<decltype((r)), int&>);
    static_assert(std::is_same_v<decltype(std::move(x)), int&&>);
    static_assert(std::is_same_v<decltype(4), int>);
    static_assert(chosen(1) == 1);
    static_assert(chosen(1.0) == 2);
    static_assert(std::is_same_v<decltype(true + true), int>);

    std::vector<int> a(3, 7);
    std::vector<int> b{3, 7};
    assert((a == std::vector<int>{7,7,7}));
    assert((b == std::vector<int>{3,7}));
    unsigned u = std::numeric_limits<unsigned>::max();
    assert(u + 1u == 0u);
    assert(static_cast<unsigned>(-1) == u);
    assert(std::cmp_less(-1, 1u));

    constexpr int hi = std::numeric_limits<int>::max();
    constexpr int lo = std::numeric_limits<int>::min();
    assert(!checked_add(hi, 1));
    assert(!checked_add(lo, -1));
    assert(checked_add(hi, 0) == hi);
    assert(checked_add(lo, 0) == lo);
    assert(checked_add(8, -3) == 5);
    int calls = 0;
    auto side = [&calls] { ++calls; return true; };
    assert(!(false && side()));
    assert((true || side()));
    assert(calls == 0);
    assert((true && side()));
    assert(calls == 1);
    int total = 0;
    for (int v : b) total += v;
    assert(total == 10);
}
```

Uji checked_add aman karena hi−b hanya dihitung bila b positif, lo−b hanya bila b negatif. Kedua batas representabel. Penjumlahan dijalankan setelah pemeriksaan. Tidak ada klaim benchmark atau dukungan library C++23 dari fixture ini.

### Kredit dan batas sumber

K49 — WG21 N4950, draf C++23, tag n4950 commit 4e4de1df8ee941255b653b61d0a62050b34cf8c9. Naskah resmi [basic.tex](https://github.com/cplusplus/draft/blob/n4950/source/basic.tex) [basic.fundamental], [basic.types], [conv.rank]; [expressions.tex](https://github.com/cplusplus/draft/blob/n4950/source/expressions.tex) [basic.lval], [expr.pre], [expr.call], [conv.prom], [conv.integral], [conv.fpint], [expr.arith.conv]; [declarations.tex](https://github.com/cplusplus/draft/blob/n4950/source/declarations.tex) [dcl.ref], [dcl.init.general], [dcl.init.list], [dcl.init.ref]; [overloading.tex](https://github.com/cplusplus/draft/blob/n4950/source/overloading.tex) [over.match.viable], [over.match.best], [over.ics.rank]; [statements.tex](https://github.com/cplusplus/draft/blob/n4950/source/statements.tex) [stmt.select], [stmt.iter].

K50 — [C++ Core Guidelines](https://github.com/isocpp/CppCoreGuidelines/blob/master/CppCoreGuidelines.md), actual source blob b4065b4d7ecb11d6e13b4e3738344452ccccc252, ES.20, ES.23, ES.46, ES.100. Pedoman bukan standar normatif. Sampel K51 belum menjadi dasar bab ini. Semua soal dan fixture asli; baseline utilitas std::cmp_less C++20, bukan klaim mencakup seluruh N4950.

## Latihan bertahap

1. Apakah long pasti 64 bit?
2. Apa arti `std::numeric_limits<int>`::max()?
3. Apakah CHAR_BIT pasti 8?
4. Mengapa std::uint32_t bersyarat?
5. Apakah char dan signed char tipe sama?
6. Apakah satu char16_t selalu satu karakter Unicode?
7. Bedakan const int* dan int* const.
8. Const reference ke int nonconst: apakah nilai referent dapat berubah melalui alias?
9. Apakah assignment reference mengikat ulang?
10. Apakah volatile menghapus data race?
11. Kategori ekspresi variabel int x?
12. Kategori ekspresi 2?
13. Kategori std::move(x)?
14. int&& r=2; kategori ekspresi r?
15. Apa tipe decltype((r))?
16. int a{}; nilai a?
17. Apakah int a; local dapat selalu dibaca?
18. int a{2.5}; kategori kesalahan?
19. int a=2.5; nilai a?
20. Bedakan `vector<int>`(2,5) dan `vector<int>`{2,5}.
21. Kelompokkan 1+2*3.
22. Kelompokkan 9−3−2.
23. Apakah f(g(),h()) menjamin g dahulu?
24. false && side(); side jalan?
25. Apakah overloaded operator&& short-circuit?
26. Bool + bool bertipe apa?
27. Apakah unsigned overflow sama dengan signed overflow?
28. Maks unsigned +1u?
29. Nilai `static_cast<unsigned>`(−1)?
30. Apakah cast menjamin nilai float masuk batas int?
31. f(int), f(double); f(3.0) memilih?
32. g(int,double), g(double,int); g(1,1)?
33. Dapatkah overload hanya dibedakan return type?
34. Apakah fungsi deleted bisa dipilih overload resolution?
35. Jika bool condition false, apakah body while berjalan?
36. Apakah if constexpr sama dengan runtime if?
37. Kategori char signedness?
38. Apakah assert wajib berjalan saat NDEBUG?
39. Mengapa checked_add menghindari menghitung a+b lebih dahulu?
40. Bedakan unspecified dan implementation-defined.

## Evaluasi mandiri

1. Jelaskan mengapa decltype(r) dan decltype((r)) berbeda untuk int&& r=8.
2. Berikan contoh dua alias yang menunjukkan const reference bukan immutable object.
3. Jelaskan hasil `vector<int>`(4,2) vs `vector<int>`{4,2}.
4. Analisis tipe dan hasil int(−1) dibanding unsigned int(1), serta alternatif aman.
5. Buktikan pemeriksaan checked_add tidak overflow pada evaluasi batasnya.
6. Jelaskan mengapa mengganti built-in && dengan fungsi dua argumen tidak menjaga short-circuit.
7. Beri kondisi overload ambigu dari dua parameter dan alasan.
8. Beda diagnostic narrowing, UB signed overflow, dan pilihan ukuran long.
9. Apa risiko mengubah assert validasi input menjadi build release?
10. Buat tiga pengujian checked_add pada batas atas, batas bawah, dan nilai normal.

## Pembahasan latihan

1. Tidak, ukuran tergantung implementasi dan batas standar.
2. Nilai int terbesar yang representabel.
3. Tidak, paling sedikit delapan.
4. Hanya bila implementasi punya tipe unsigned tepat 32 bit yang memenuhi syarat.
5. Tidak, tipe berbeda.
6. Tidak, UTF-16 dapat memakai pasangan surrogate.
7. Pertama pembatasan pointee, kedua pointer tidak dapat diarahkan ulang.
8. Ya, alias nonconst boleh menulis objek yang memang nonconst.
9. Tidak, mengubah referent.
10. Tidak, perlu atomics/sinkronisasi sesuai model memori.
11. Lvalue.
12. Prvalue.
13. Xvalue.
14. Lvalue karena ekspresi nama.
15. int&.
16. Nol.
17. Tidak; int automatic belum diinisialisasi tidak aman dibaca.
18. Ill-formed narrowing.
19. 2, representabel dan truncation menuju nol.
20. [5,5] versus [2,5].
21. 1+(2*3)=7.
22. (9−3)−2=4.
23. Tidak.
24. Tidak, short-circuit.
25. Tidak, kedua operand dievaluasi untuk operator function.
26. Int karena integral promotion.
27. Tidak; unsigned modulo, signed overflow UB.
28. Nol.
29. Nilai maksimum unsigned.
30. Tidak; cek range dahulu.
31. f(double).
32. Ambigu: masing-masing unggul hanya pada satu posisi.
33. Tidak untuk fungsi biasa.
34. Ya; pemanggilan menjadi ill-formed bila terpilih.
35. Tidak, nol iterasi.
36. Tidak; compile-time discarded statement dengan ketentuan khusus.
37. Implementation-defined.
38. Tidak; NDEBUG dapat menghapus.
39. Karena perhitungan signed overflow sudah UB sebelum dapat diperiksa.
40. Implementation-defined harus didokumentasi, unspecified tidak harus menentukan satu pilihan terdokumentasi.

## Pembahasan evaluasi

1. Unparenthesized id-expression mengikuti tipe deklarasi int&&. Parenthesized expression r adalah lvalue int, maka decltype memberi int&.
2. int n=1; const int& v=n; n=9; v membaca 9, alias v tidak boleh menulis.
3. Pertama empat elemen 2; kedua dua elemen 4,2. List-init mengutamakan initializer_list yang viable.
4. Rank sama, int dikonversi ke unsigned; −1 menjadi UINT_MAX dan perbandingan kurang dari 1 salah. Gunakan std::cmp_less(−1,1u) yang benar.
5. Jika b>0, hi−b di antara 0 dan hi. Jika b<0, lo−b di antara lo dan 0. Short-circuit mencegah batas salah dihitung. Bila a memenuhi batas, a+b representabel. b=0 aman.
6. Pada fungsi, kedua argumen dievaluasi sebelum tubuh fungsi; built-in && dapat tidak mengevaluasi kanan sama sekali.
7. g(int,double) dan g(double,int), g(1,1); kedua punya satu exact dan satu conversion, tidak ada pemenang keseluruhan.
8. Narrowing list-init melanggar aturan pembentukan, overflow signed melanggar perilaku runtime, ukuran long pilihan implementasi berdasar batas standar.
9. Build release bisa melewati validasi; input tetap berbahaya. Gunakan conditional error biasa.
10. checked_add(max,1) kosong; checked_add(min,−1) kosong; checked_add(2,3) berisi 5. Ketiganya tidak mengeksekusi overflow.
