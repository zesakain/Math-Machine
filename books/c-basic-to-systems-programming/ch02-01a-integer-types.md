# Bab 2.1 A — Tipe dasar, lebar dan rentang bilangan

Di RDI kita mempelajari bit dan bilangan mesin sebagai model matematis. Saat memasuki C, pertanyaan berubah: tipe bahasa mana yang menggunakan model tersebut, dan apa yang benar-benar dijamin?

Jangan langsung menghafal int sebagai 32 bit. Sering benar pada PC modern, tetapi bukan aturan universal bahasa.

## CSP02.01 — Sistem tipe, domain nilai dan operasi yang sah

Tipe (*type*, kategori) menentukan himpunan nilai dan aturan penggunaan suatu ekspresi/objek. Tipe bukan sekadar label yang menentukan jumlah byte.

Dalam C, integer, floating, pointer, array, struct, union dan fungsi mempunyai aturan berbeda. Kita mulai dari tipe dasar.

Tipe int mampu menyimpan bilangan bulat dalam rentangnya. Tipe double mampu menyimpan sejumlah nilai floating yang mungkin menggunakan pendekatan terhadap bilangan real. Operasi + terhadap nilai int dan terhadap double dapat menghasilkan mekanisme komputasi dan batas yang berbeda.

Misalnya 7/2 dari dua operand int memberi hasil 3, berdasarkan pembagian integer. 7.0/2.0 dari operand double memberi 3,5 pada sistem floating yang mampu merepresentasikan nilai sederhana ini. Kita membahas konversi campuran pada Bab 3.

Tipe yang sama besar dalam byte tidak otomatis sama. Dua implementasi mungkin memilih ukuran int dan float sama, tetapi keduanya tetap tipe berbeda, dengan interpretasi dan operasi berbeda.

**Epistemologi.** Aturan C ditetapkan dari tipe ekspresi dan semantik operasi, bukan dugaan bahwa semua data akhirnya bit yang bisa dibaca sesuka hati. Bukti representasi RDI menjadi prasyarat, tetapi C memberikan kontrak tambahan.

## CSP02.02 — Byte C, CHAR_BIT, sizeof dan alignment

Byte dalam C adalah unit penyimpanan yang ukurannya ditetapkan implementasi. Satu char mempunyai ukuran satu byte C menurut sizeof. Banyak PC memakai delapan bit per byte, tetapi standar C tidak memaksa semua byte berukuran delapan bit.

Macro CHAR_BIT dalam limits.h memberi jumlah bit dalam byte C. Bahasa menetapkan sekurang-kurangnya delapan.

Untuk objek tipe T yang lengkap, sizeof(T) memberi ukuran dalam byte C. Maka jumlah bit penyimpanan objek adalah sizeof(T) × CHAR_BIT. Ini dapat mencakup padding bits, sehingga bukan otomatis jumlah bit nilai.

Contoh hipotesis: CHAR_BIT=8, sizeof(int)=4. Penyimpanan int adalah 32 bit dalam implementasi ini. Bila implementasi mempunyai padding, belum cukup untuk menyimpulkan semua 32 bit menentukan nilai.

*Alignment* berarti persyaratan posisi/alamat objek relatif unit penyimpanan. C17 menyediakan operator _Alignof pada tipe untuk mendapatkan persyaratan alignment dalam byte. Ukuran dan alignment tidak harus sama. Array dan struct mengikuti aturan yang dibahas pada Bab 4–6.

Contoh program lengkap pengamatan implementasi:

<!-- c17-test: implementation-type-observation -->
```c
#include <assert.h>
#include <limits.h>
#include <stddef.h>
#include <stdio.h>

int main(void)
{
    assert(sizeof(char) == 1);
    assert(CHAR_BIT >= 8);
    assert(sizeof(short) <= sizeof(int));
    assert(sizeof(int) <= sizeof(long));
    assert(sizeof(long) <= sizeof(long long));
    printf("CHAR_BIT=%d\n", CHAR_BIT);
    printf("int size=%zu, alignment=%zu\n",
           sizeof(int), _Alignof(int));
    return 0;
}
```

Output size/alignment bergantung lingkungan. Jangan menyalin angka dari komputer teman sebagai jaminan standar. Gate memastikan assertion dan menampilkan pengamatan runner.

## CSP02.03 — signed, unsigned dan batas limits.h

Signed berarti dapat memuat nilai negatif dan nonnegatif. Unsigned menyimpan nilai nonnegatif dan aritmetika pada tipe unsigned mengikuti modulo 2 pangkat lebar nilai.

Tipe integer signed standar meliputi signed char, short int, int, long int, long long int. Setiap mempunyai tipe unsigned pasangannya. Plain char adalah tipe berbeda; apakah rentangnya seperti signed char atau unsigned char merupakan pilihan implementasi.

Untuk C17, int minimum harus mempunyai rentang yang setidaknya mencakup -32767 sampai 32767. C23 mewajibkan komplemen dua untuk representasi signed, sehingga batas bawah tipe dengan lebar N adalah:

```math
-2^{N-1},\qquad\text{batas atas }2^{N-1}-1.
```

Jangan menyamakan peraturan C23 dengan seluruh implementasi C17 lama. C17 masih mengizinkan beberapa representasi signed historis. Kode ranah C17 sebaiknya tetap memakai INT_MIN dan INT_MAX dari limits.h untuk batas aktual.

Unsigned dari lebar nilai n memiliki 0 sampai $2^n-1$, dan untuk operasi yang benar-benar bertipe unsigned, hasil dipilih modulo $2^n$.

```c
unsigned int a = 0u;
unsigned int b = a - 1u;
```

b sama dengan UINT_MAX. Ini bukan contoh signed underflow. Jika operasi melibatkan tipe kecil atau campuran, promotions dapat mengubah tipe perhitungan; kita akan membahasnya pada bab berikutnya.

Signed overflow tidak dapat dianggap wrap secara portable. Periksa batas sebelum menjumlah; contoh checked arithmetic tersedia pada Bab 3.

## CSP02.04 — Tipe exact-width, least-width dan size_t

Header stdint.h menyediakan pilihan tipe integer yang memberi informasi lebar. Nama uint32_t hanya ada jika implementasi mempunyai tipe unsigned tepat 32 bit tanpa padding sesuai kontrak. Jika ada, UINT32_MAX bernilai $2^{32}-1$.

Tipe uint_least32_t memberi sekurangnya 32 bit. Tipe uint_fast32_t memberi setidaknya 32 bit yang dianggap cocok untuk kecepatan menurut implementasi; tidak menjamin tercepat untuk semua workload.

*Size_t* adalah tipe integer unsigned yang digunakan untuk hasil sizeof dan parameter ukuran tertentu. Ia bukan sinonim int dan bukan otomatis 64 bit. *Ptrdiff_t* adalah tipe signed untuk selisih posisi pointer dalam kondisi yang diperbolehkan, dibahas pada Bab 5.

Pemakaian size_t untuk jumlah elemen masuk akal, tetapi operasi ukurannya bisa melampaui SIZE_MAX. Sebelum mengalokasikan n objek ukuran s, kita perlu memeriksa perkalian agar tidak wrap.

Contoh program lengkap:

<!-- c17-test: fixed-width-boundaries -->
```c
#include <assert.h>
#include <stdint.h>
#include <inttypes.h>
#include <limits.h>
#include <stdio.h>

int main(void)
{
    unsigned int u = UINT_MAX;
    assert(u + 1u == 0u);
    uint_least32_t value = UINT32_C(3000000000);
    assert(value > UINT32_C(1000000000));
    printf("value=%" PRIuLEAST32 "\n", value);
#ifdef UINT32_MAX
    uint32_t exact = UINT32_MAX;
    assert((uintmax_t)exact == UINTMAX_C(4294967295));
#endif
    return 0;
}
```

Macro PRIuLEAST32 berasal dari inttypes.h dan cocok untuk format integer terkait. Jangan menganggap semua uint32_t merupakan unsigned int pada setiap platform.

## CSP02.05 — Integer constants, basis dan suffix

Konstanta integer dalam kode C memiliki nilai serta tipe yang ditentukan ejaan, basis, suffix dan nilai yang muat.

- 42 adalah desimal.
- 052 adalah oktal, berarti 42 desimal.
- 0x2A adalah heksadesimal, berarti 42.
- Pada C23, 0b101010 adalah bentuk biner resmi. Beberapa compiler dahulu mendukungnya sebagai ekstensi, tetapi tidak diklaim sebagai C17 portable.
- Suffix u/U meminta kandidat unsigned; l/L dan ll/LL memengaruhi tipe kandidat.
- Dalam C17, 012 bukan 12 desimal, melainkan 10 desimal.

Untuk literal desimal tanpa suffix, C mencoba kandidat int, long int, long long int dalam urutan sesuai aturan yang berlaku. Oktal/heksadesimal mempunyai daftar kandidat yang dapat memasukkan tipe unsigned lebih awal. Jika tidak ada tipe yang dapat merepresentasikan nilai, masalah tidak diselesaikan dengan menebak wrap.

Tanda negatif dalam -5 merupakan operator unary minus pada konstanta positif 5. Hal ini penting untuk nilai batas: -2147483648 tidak selalu merupakan literal int tunggal karena tipe konstanta 2147483648 ditentukan dulu. Gunakan INT_MIN untuk batas tipe int aktual.

**Contoh.** Konstanta 0xFF memiliki nilai 255. Tidak berarti otomatis uint8_t. C memilih tipe menurut aturan literal, bukan panjang ejaan heksadesimal.

## Latihan berjenjang

1. sizeof(T)=1, CHAR_BIT=8. Berapa bit penyimpanan?
2. sizeof(T)=2, CHAR_BIT=8. Berapa bit penyimpanan?
3. sizeof(T)=4, CHAR_BIT=8. Berapa bit penyimpanan?
4. sizeof(T)=4, CHAR_BIT=16. Berapa bit penyimpanan?
5. sizeof(T)=8, CHAR_BIT=8. Berapa bit penyimpanan?
6. sizeof(T)=2, CHAR_BIT=16. Berapa bit penyimpanan?
7. sizeof(T)=1, CHAR_BIT=16. Berapa bit penyimpanan?
8. sizeof(T)=3, CHAR_BIT=8. Berapa bit penyimpanan?
9. sizeof(T)=8, CHAR_BIT=16. Berapa bit penyimpanan?
10. sizeof(T)=2, CHAR_BIT=32. Berapa bit penyimpanan?
11. Tipe unsigned model dengan 8 bit nilai. Beri rentang maksimum.
12. Tipe unsigned model dengan 16 bit nilai. Beri rentang maksimum.
13. Tipe unsigned model dengan 4 bit nilai. Beri rentang maksimum.
14. Tipe unsigned model dengan 5 bit nilai. Beri rentang maksimum.
15. Tipe unsigned model dengan 12 bit nilai. Beri rentang maksimum.
16. Misalkan signed komplemen dua 8 bit nilai termasuk tanda, tanpa padding. Beri rentang.
17. Misalkan signed komplemen dua 9 bit nilai termasuk tanda, tanpa padding. Beri rentang.
18. Misalkan signed komplemen dua 12 bit nilai termasuk tanda, tanpa padding. Beri rentang.
19. Misalkan signed komplemen dua 16 bit nilai termasuk tanda, tanpa padding. Beri rentang.
20. Misalkan signed komplemen dua 20 bit nilai termasuk tanda, tanpa padding. Beri rentang.
21. Baca nilai literal `012`.
22. Baca nilai literal `017`.
23. Baca nilai literal `0x10`.
24. Baca nilai literal `0x2A`.
25. Baca nilai literal `005`.
26. Baca nilai literal `0x100`.
27. Baca nilai literal `075`.
28. Baca nilai literal `0x0F`.
29. Baca nilai literal `25u`.
30. Baca nilai literal `0b10110` (C23).
31. Apakah char, signed char, unsigned char merupakan tipe sama?
32. Apakah sizeof(char) bisa 2 dalam C?
33. Apakah int pasti 32 bit?
34. Kapan uint32_t tersedia?
35. Apa arti uint_least32_t?
36. Apa arti uint_fast32_t?
37. Apa makna size_t?
38. Mengapa ukuran objek tidak menunjukkan semua bit nilai?
39. Apa yang terjadi pada UINT_MAX+1u?
40. Apakah signed INT_MAX+1 boleh diasumsikan wrap?

## Pembahasan latihan

1. $1\cdot8=8$ bit; belum tentu semua bit nilai.
2. $2\cdot8=16$ bit; belum tentu semua bit nilai.
3. $4\cdot8=32$ bit; belum tentu semua bit nilai.
4. $4\cdot16=64$ bit; belum tentu semua bit nilai.
5. $8\cdot8=64$ bit; belum tentu semua bit nilai.
6. $2\cdot16=32$ bit; belum tentu semua bit nilai.
7. $1\cdot16=16$ bit; belum tentu semua bit nilai.
8. $3\cdot8=24$ bit; belum tentu semua bit nilai.
9. $8\cdot16=128$ bit; belum tentu semua bit nilai.
10. $2\cdot32=64$ bit; belum tentu semua bit nilai.
11. 0 sampai $2^{8}-1=255$.
12. 0 sampai $2^{16}-1=65535$.
13. 0 sampai $2^{4}-1=15$.
14. 0 sampai $2^{5}-1=31$.
15. 0 sampai $2^{12}-1=4095$.
16. -128 sampai 127.
17. -256 sampai 255.
18. -2048 sampai 2047.
19. -32768 sampai 32767.
20. -524288 sampai 524287.
21. 10 desimal.
22. 15 desimal.
23. 16 desimal.
24. 42 desimal.
25. 5 desimal.
26. 256 desimal.
27. 61 desimal.
28. 15 desimal.
29. 25 desimal.
30. 22 desimal.
31. Tidak; tipe berbeda meski representasi/rentang plain char mengikuti implementasi.
32. Tidak, sizeof(char)=1 byte C; bit per byte dapat berbeda.
33. Tidak; batas dan ukuran ditentukan implementasi sesuai standar.
34. Jika implementasi menyediakan tipe unsigned tepat 32 bit tanpa padding sesuai kontrak.
35. Tipe unsigned minimal setidaknya 32 bit, tidak harus persis 32.
36. Tipe dengan minimal lebar 32 yang dipilih implementasi sebagai tipe fast, tidak jamin universal benchmark.
37. Tipe unsigned untuk ukuran objek dan ukuran terkait.
38. Padding bits mungkin ada.
39. Nol dengan operasi unsigned int modulo.
40. Tidak; signed overflow tidak defined secara portable.

## Evaluasi mandiri

1. Hipotetis CHAR_BIT=16, sizeof(int)=2. Apakah int pasti memiliki 32 bit nilai?
2. Tulis cara mengamati batas int aktual secara portable.
3. Buktikan batas unsigned n bit nilai.
4. Jelaskan C17 vs C23 untuk signed representation.
5. Sebutkan alasan gunakan uint_least32_t vs uint32_t.
6. Jelaskan mengapa %u belum tentu benar untuk uint32_t.
7. Hitung 011+0xA sebagai nilai literal integer biasa.
8. Apa beda negasi -5 dengan konstanta 5u?
9. Sebutkan alasan cek overflow ukuran alokasi.
10. Bagaimana menulis bukti portable vs ukuran aktual?

## Pembahasan evaluasi

1. Tidak, 32 bit penyimpanan; lihat representasi, tanda dan padding.
2. Gunakan INT_MIN dan INT_MAX dari limits.h; sizeof(int) dan CHAR_BIT mengamati storage.
3. Jumlah seluruh bobot 2^0 sampai 2^(n−1) sama 2^n−1.
4. C17 dapat memakai beberapa representasi historis; C23 komplemen dua. Keduanya bukan izin signed overflow wrap.
5. least memastikan minimal lebar dan tersedia menurut persyaratan hosted; exact bila format benar-benar memerlukan 32 dan tipe ada.
6. typedef dapat menunjuk tipe unsigned selain unsigned int; gunakan macro PRIu32 dari inttypes bila tipe ada.
7. Oktal 9 + heksadesimal 10=19; tipe int kecil.
8. -5 unary minus pada int kecil; 5u unsigned int. Tipe berbeda dan operasi mixed membutuhkan konversi.
9. size_t unsigned bisa wrap; hasil kecil salah akan memberi kapasitas kurang daripada permintaan.
10. Gunakan jaminan standar untuk rentang minimal, amati macro/sizeof di lingkungan teruji, catat versi dan jangan ekstrapolasi.

Target 24/30. Jangan lanjut sebelum membedakan lebar storage, tipe ekspresi dan rentang nilai.

## Kredit sumber

- K23 WG14 [N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf) §§5.2.4.2.1,6.2.5–6.2.8,6.4.4.1,7.22.1–5 actual pp22,37–43,315–318. [N1570](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) §6.2.6.2 baseline historis, stdint.h §7.20, [N2310](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n2310.pdf) early C2x diff dari standar 2018.
- K33 Jens Gustedt, [C23 implications for C libraries](https://gustedt.gitlabpages.inria.fr/c23-library/) actual bit-precise, integer format macros dan library boundary. Contoh tidak mengklaim dukungan C23 semua compiler; marker C17 diuji melalui gate. Full Modern C3 HAL tidak dapat diakses; sumber publisher dan primary draf saja. Tidak menyalin naskah.
