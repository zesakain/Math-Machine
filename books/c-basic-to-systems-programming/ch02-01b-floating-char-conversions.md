# Bab 2.1 B — Floating, karakter, boolean dan konversi

Integer tepat untuk jumlah diskret yang muat. Tidak semua data merupakan jumlah bulat. Kita sekarang memilih tipe untuk pengukuran, teks dan kondisi, serta memeriksa bagaimana konversi memengaruhi nilai.

## CSP02.06 — Floating types, representasi dan batas float.h

Tipe floating adalah kategori nilai dengan representasi berhingga yang meliputi pendekatan pada banyak bilangan real. Tipe dasar real-floating C meliputi float, double, long double.

Double memiliki himpunan nilai setidaknya mencakup float; long double setidaknya mencakup double. Namun ukuran, basis floating dan presisi tidak boleh ditebak dari nama. Banyak implementasi memakai IEEE754 binary32 untuk float dan binary64 untuk double, tetapi C tidak mewajibkan semua platform memakai format itu.

Header float.h memberikan karakterisasi implementasi, misalnya FLT_RADIX untuk basis, DBL_MANT_DIG untuk banyaknya digit significand dalam basis tersebut, DBL_DIG untuk presisi digit desimal menurut makna macro, DBL_MAX untuk batas positif berhingga, dan DBL_EPSILON untuk jarak dari 1 ke nilai double berikutnya.

DBL_EPSILON bukan galat absolut yang berlaku di seluruh rentang, bukan juga toleransi tujuan aplikasi. ULP berubah mengikuti besar nilai seperti dibuktikan dalam RDI03.

Konstanta 2.5 bertipe double, 2.5f bertipe float, dan 2.5L bertipe long double. Suffix memilih tipe literal, bukan menjamin setiap angka desimal tepat.

Contoh program lengkap model C17:

<!-- c17-test: floating-observation -->
```c
#include <assert.h>
#include <float.h>
#include <math.h>
#include <stdio.h>

int main(void)
{
    double rate = 0.5;
    double amount = 12.0 * rate;
    assert(amount == 6.0);
    assert(DBL_MANT_DIG >= FLT_MANT_DIG ||
           DBL_DIG >= FLT_DIG);
    assert(DBL_MAX >= FLT_MAX);
    printf("radix=%d, double mantissa digits=%d\n",
           FLT_RADIX, DBL_MANT_DIG);
    return 0;
}
```

Pada lingkungan yang memenuhi format yang dapat merepresentasikan 0,5 dan 6 secara tepat, assertion nilai contoh benar. Runner Linux yang dipakai menyediakan representasi yang harus dilaporkan. Jangan mengganti tes umum floating dengan equality pada hasil yang harus dibulatkan tanpa analisis.

### Toleransi yang memiliki arti

Jika spesifikasi sensor mengizinkan selisih 0,02 unit, kita dapat memakai batas domain 0,02 sebagai toleransi. Bukan selalu DBL_EPSILON.

Untuk dua nilai berhingga dalam skala tertentu, satu model perbandingan:

```math
\lvert x-y\rvert\le a+r\max(\lvert x\rvert,\lvert y\rvert).
```

a adalah toleransi absolut, r relatif. Keduanya perlu dipilih dari kontrak aplikasi; model juga memerlukan penanganan overflow, NaN dan infinity. Ini model matematis, bukan program C universal yang aman terhadap setiap input.

## CSP02.07 — char, byte, encoding dan string literal

C membedakan char, signed char dan unsigned char. Plain char lazim dipakai menyimpan unit teks, sedangkan unsigned char dapat mengakses representasi byte objek dengan aturan yang akan dijelaskan pada Bab 5.

Satu char mengandung satu byte C, tidak sama dengan satu karakter Unicode. Di UTF-8, beberapa code point memerlukan lebih dari satu unit byte, dan satu grapheme dapat mengandung beberapa code point.

Character constant biasa 'A' memiliki tipe int, bukan char. Nilai numerik A bergantung execution character set; jangan menebak ASCII semua implementasi kecuali format mengharuskan ASCII. Huruf '0' sampai '9' memiliki urutan dan jarak satu yang dijamin oleh character set dasar C, sehingga pengurangan ch-'0' setelah validasi digit dapat digunakan.

Contoh potongan ilustratif:

```c
char letter = 'A';
unsigned char octet = 0x2Au;
const char *greeting = "hi";
```

String literal "hi" membentuk array berisi 'h', 'i', dan null character penutup '\0'. Ukuran array itu tiga byte C. Pointer greeting menunjuk elemen awal. Tidak boleh mencoba mengubah isi string literal; gunakan array yang dibuat sendiri jika perubahan diperlukan. Bab 4 membahas pointer, panjang dan capacity.

Jangan menyamakan null character, null pointer dan angka nol. Null character bernilai nol dalam konteks char, null pointer adalah nilai pointer khusus, bilangan 0 adalah integer constant yang juga dapat berperan dalam konstruksi null pointer menurut aturan konversi.

## CSP02.08 — Boolean, kondisi dan perbandingan

Boolean dinamai George Boole, yang memformalkan aljabar logika. Pada C17 tipe _Bool memuat 0 dan 1; header stdbool.h memberi nama bool, true dan false. C23 menjadikan bool, true dan false bagian bahasa dengan perubahan terkait keyword.

Ketika scalar dikonversi menjadi _Bool, hasil nol bila membanding equal to 0 dan satu bila tidak. Kondisi if memeriksa apakah scalar membanding tidak sama dengan nol. Ini mencakup pointer berdasarkan null, tetapi tidak berarti semua representasi bit nol adalah null pointer.

Contoh program C17 yang lengkap:

<!-- c17-test: boolean-and-char -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>

static bool is_decimal_digit(char ch)
{
    return ch >= '0' && ch <= '9';
}

int main(void)
{
    assert((bool)0 == false);
    assert((bool)(-4) == true);
    assert(is_decimal_digit('0'));
    assert(is_decimal_digit('9'));
    assert(is_decimal_digit('5'));
    assert(!is_decimal_digit('Q'));
    assert(('7' - '0') == 7);
    const char *p = NULL;
    assert(!p);
    return 0;
}
```

Dalam perbandingan, nilai 1 dari suatu hubungan menunjukkan benar, 0 salah. Ini tidak menyatakan nilai true selalu memiliki ukuran satu bit fisik. sizeof(bool) mengukur penyimpanan menurut implementasi.

## CSP02.09 — const, initialization dan representasi nilai

Qualifier const membatasi modifikasi objek melalui lvalue berkualifikasi tersebut. Ia tidak selalu berarti nilai dapat dihitung saat kompilasi dan tidak otomatis berarti object immutable di semua alias.

Potongan ilustratif:

```c
const int limit = 10;
int value = 3;
int copy = limit;
```

limit didefinisikan sebagai int const. Mengubah limit dengan manipulasi qualifier tidak menjadi sah hanya karena compiler menerima cast. copy adalah objek int biasa, nilainya mula-mula 10.

Pada C17, const int lokal tidak otomatis menjadi integer constant expression yang dapat digunakan di semua tempat yang memerlukan nilai compile-time. C23 menambah fitur constexpr untuk named constant dengan syarat tertentu. Bab 6 menjelaskan fitur tersebut bersama typeof dan auto.

Initialization berbeda dari assignment. Contoh array int dengan initializer list parsial mengisi sisa elemen sesuai aturan default initialization; contoh objek otomatis tanpa initializer tidak otomatis demikian. C23 memperluas empty initializer {}, tetapi C17 memakai bentuk seperti {0} untuk aggregate yang cocok.

Representasi seluruh byte nol tidak dijamin merupakan nilai floating nol atau null pointer pada semua implementasi. Untuk inisialisasi nilai gunakan sintaks yang menyatakan tipe dan nilai, bukan menyimpulkan semua bit nol merepresentasikan semua jenis nol.

## CSP02.10 — Konversi eksplisit, unit pengukuran dan kontrak numerik

Cast adalah operator konversi eksplisit, ditulis sebagai nama tipe dalam tanda kurung. Cast mengubah cara nilai diperlakukan sesuai aturan; ia tidak menjamin nilai asli dapat direpresentasikan dalam tipe target.

Contoh aman karena nilai kecil:

```c
int a = 7;
int b = 2;
double t = (double)a / (double)b;
```

t hasil 3,5 pada representasi biasa karena kedua operand dikonversi sebelum pembagian. Jika cast dilakukan setelah a/b, hasil integer 3 sudah dihitung, dan konversi ke double tidak memulihkan pecahan yang terbuang.

Konversi floating berhingga ke integer membuang bagian pecahan menuju nol jika hasil bulat dapat direpresentasikan. Jika tidak dapat direpresentasikan, kontraknya bukan "wrap" umum. Jangan melakukan cast terhadap input tak terverifikasi hanya untuk memaksa kerapian tipe.

Contoh nilai dalam rentang:
- (int)3.9 menghasilkan 3 jika nilai floating yang dievaluasi berada di antara 3 dan 4.
- (int)(-3.9) menghasilkan -3 bila berada di antara -4 dan -3.

Saat mengubah besaran fisik, satuan juga merupakan kontrak. Bilangan 1000 tanpa konteks dapat berarti mikrodetik, milidetik, byte atau count. Gunakan nama seperti duration_us dan bytes_used; hindari mencampur unit.

Untuk mengonversi milidetik ke mikrodetik secara integer, perkalian 1000 membutuhkan pemeriksaan overflow terhadap tipe target. Algoritma integer checked pada Bab 3 dan alokasi Bab 5 menjaga batas ini.

**Epistemologi.** Keberhasilan test pada nilai contoh tidak membuktikan konversi aman pada seluruh domain. Nyatakan rentang input, target dan kebijakan pembulatan. C23 checked arithmetic menambah fasilitas untuk operasi integer; ia tidak memperbaiki semua cast atau aritmetika floating secara otomatis.

## Latihan berjenjang

1. Dua operand int 7, 2. Bandingkan pembagian integer dan pembagian setelah cast ke double.
2. Dua operand int 11, 2. Bandingkan pembagian integer dan pembagian setelah cast ke double.
3. Dua operand int 9, 4. Bandingkan pembagian integer dan pembagian setelah cast ke double.
4. Dua operand int 18, 5. Bandingkan pembagian integer dan pembagian setelah cast ke double.
5. Dua operand int 3, 2. Bandingkan pembagian integer dan pembagian setelah cast ke double.
6. Dua operand int 4, 3. Bandingkan pembagian integer dan pembagian setelah cast ke double.
7. Dua operand int 12, 5. Bandingkan pembagian integer dan pembagian setelah cast ke double.
8. Dua operand int 2, 2. Bandingkan pembagian integer dan pembagian setelah cast ke double.
9. Dua operand int 16, 8. Bandingkan pembagian integer dan pembagian setelah cast ke double.
10. Dua operand int 5, 2. Bandingkan pembagian integer dan pembagian setelah cast ke double.
11. Asumsikan nilai floating 3.25 tepat, dalam rentang int. Hitung cast ke int.
12. Asumsikan nilai floating -3.25 tepat, dalam rentang int. Hitung cast ke int.
13. Asumsikan nilai floating 8.75 tepat, dalam rentang int. Hitung cast ke int.
14. Asumsikan nilai floating -7.75 tepat, dalam rentang int. Hitung cast ke int.
15. Asumsikan nilai floating 1.25 tepat, dalam rentang int. Hitung cast ke int.
16. Asumsikan nilai floating -0.75 tepat, dalam rentang int. Hitung cast ke int.
17. Asumsikan nilai floating 2.5 tepat, dalam rentang int. Hitung cast ke int.
18. Asumsikan nilai floating -2.5 tepat, dalam rentang int. Hitung cast ke int.
19. Asumsikan nilai floating 10.125 tepat, dalam rentang int. Hitung cast ke int.
20. Asumsikan nilai floating -12.125 tepat, dalam rentang int. Hitung cast ke int.
21. Tentukan nilai atau arti `'2'-'0'`.
22. Tentukan nilai atau arti `'8'-'0'`.
23. Tentukan nilai atau arti `'0'-'0'`.
24. Tentukan nilai atau arti `(bool)0`.
25. Tentukan nilai atau arti `(bool)-3`.
26. Tentukan nilai atau arti `(bool)4`.
27. Tentukan nilai atau arti `sizeof("A")`.
28. Tentukan nilai atau arti `sizeof("abc")`.
29. Tentukan nilai atau arti `sizeof(char)`.
30. Tentukan nilai atau arti `char q = 'A';`.
31. Apakah double selalu IEEE binary64?
32. Apa arti DBL_EPSILON?
33. Mengapa char bukan Unicode grapheme?
34. Apakah execution character set selalu ASCII?
35. Apa beda (bool)0 dan sizeof(bool)?
36. Apakah const int lokal C17 selalu constant expression?
37. Apakah string literal boleh diubah?
38. Mengapa cast sesudah pembagian int tidak memulihkan pecahan?
39. Apakah cast floating out-of-range aman?
40. Apa beda C17 bool dan C23 bool?

## Pembahasan latihan

1. Integer 3, hasil real model 3.5; floating dapat membulatkan hasil real.
2. Integer 5, hasil real model 5.5; floating dapat membulatkan hasil real.
3. Integer 2, hasil real model 2.25; floating dapat membulatkan hasil real.
4. Integer 3, hasil real model 3.6; floating dapat membulatkan hasil real.
5. Integer 1, hasil real model 1.5; floating dapat membulatkan hasil real.
6. Integer 1, hasil real model 1.3333333333333333; floating dapat membulatkan hasil real.
7. Integer 2, hasil real model 2.4; floating dapat membulatkan hasil real.
8. Integer 1, hasil real model 1; floating dapat membulatkan hasil real.
9. Integer 2, hasil real model 2; floating dapat membulatkan hasil real.
10. Integer 2, hasil real model 2.5; floating dapat membulatkan hasil real.
11. 3, pemotongan menuju nol.
12. -3, pemotongan menuju nol.
13. 8, pemotongan menuju nol.
14. -7, pemotongan menuju nol.
15. 1, pemotongan menuju nol.
16. 0, pemotongan menuju nol.
17. 2, pemotongan menuju nol.
18. -2, pemotongan menuju nol.
19. 10, pemotongan menuju nol.
20. -12, pemotongan menuju nol.
21. 2.
22. 8.
23. 0.
24. false.
25. true.
26. true.
27. 2 byte C.
28. 4 byte C.
29. 1 byte C.
30. objek char dengan nilai karakter A representabel.
31. Tidak menurut jaminan bahasa umum; lihat karakteristik implementasi.
32. Selisih positif dari 1 ke nilai double berikutnya, bukan toleransi universal.
33. Char satu byte C, encoding dan segmentasi teks merupakan tingkat berbeda.
34. Tidak; C tidak memaksakan ASCII secara universal.
35. Yang pertama nilai false, yang kedua ukuran penyimpanan tipe.
36. Tidak.
37. Tidak; gunakan array salinan mutable.
38. Pembagian sudah menghasilkan integer terpotong.
39. Tidak; validasi keterwakilan sebelum cast.
40. C17 stdbool.h memberi nama bool; C23 bool menjadi keyword.

## Evaluasi mandiri

1. Apa yang dapat disimpulkan dari FLT_RADIX dan DBL_MANT_DIG?
2. Mengapa 0.1+0.2 tidak selayaknya diasumsikan tepat 0.3 di semua implementasi?
3. Bandingkan sizeof("a") dengan jumlah grapheme 'a'.
4. Buktikan digit '7'-'0'=7 dari aturan karakter dasar.
5. Apakah pointer null harus direpresentasikan seluruh bit nol?
6. Berikan perbedaan const dan constexpr pada C17/C23.
7. Hitung (double)(9/4) dan (double)9/4.
8. Mengapa nama duration_ms dan duration_us membantu?
9. Jika nilai floating tepat -1,9 dalam rentang int, hasil cast?
10. Apa perbedaan bukti konversi satu kasus dan konversi seluruh domain?

## Pembahasan evaluasi

1. Basis representasi floating dan jumlah digit significand dalam basis itu; bukan seluruh format objek.
2. Representasi berhingga dan pembulatan dapat membuat hasil berbeda. Perlu format, operasi, kontrak toleransi.
3. String size dua byte C karena terminator; grapheme satu. Ukuran byte tidak identik jumlah grapheme.
4. Digit dasar berurutan dengan jarak satu, jadi selisih tujuh.
5. Tidak dijamin; gunakan null pointer constant atau initialization bertipe.
6. Const memberi batas perubahan; C17 const bukan jaminan constant expression. C23 constexpr punya kontrak named constant yang baru.
7. Pertama 2.0, kedua 2.25 pada representasi yang tepat.
8. Menjaga unit kontrak dan mencegah penggunaan nilai salah skala.
9. -1, pemotongan menuju nol.
10. Satu kasus menguji contoh; seluruh domain perlu range proof, aturan tipe dan overflow serta pembulatan yang sesuai.

Target 24/30. Cek perbedaan tipe sebelum dan sesudah operasi; bab berikutnya mengembangkan promotions dan kontrak overflow.

## Kredit sumber

- K23 WG14 [N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf) §§5.2.4.2.2,6.2.5–6,6.3.1.2/.4/.5,6.4.4.4,6.4.5,6.7.3/6.7.10 actual; N1570 draf untuk baseline C11, tidak menggantikan ISO C17.
- K33 Gustedt [C23 library notes](https://gustedt.gitlabpages.inria.fr/c23-library/) actual Unicode, const-contract, type feature macro; [Modern C3](https://gustedt.gitlabpages.inria.fr/modern-c/) official summary tentang nullptr, constexpr, auto, typeof dan initializer. HAL full PDF tidak terbaca. Model floating juga merujuk pembuktian RDI03 yang sudah diajarkan, tidak dihitung ulang. Kode marked baru diuji oleh gate CI; potongan lain ilustratif.
