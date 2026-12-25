# Bab 3.1 A — Ekspresi, konversi dan keselamatan aritmetika

Prasyarat: tipe nilai C dari bab sebelumnya, representasi integer dari RDI, gerbang dan ALU dari TCA. Ketika menulis C, instruksi mesin bukan satu-satunya aturan yang harus dipenuhi. Bahasa C mempunyai kontrak abstrak tentang tipe, nilai, efek dan urutan evaluasi.

## CSP03.01 — Ekspresi, operator dan precedence

Ekspresi ialah susunan kode yang dapat menghitung nilai, menunjuk objek/fungsi, atau menghasilkan efek samping. **Operator** menyatakan operasi; **operand** adalah ekspresi yang dikenai operator. *Precedence* berarti prioritas pengikatan dalam tata bahasa, bukan urutan waktu CPU.

Contoh `2 + 3 * 4` mengikat perkalian sebagai operand kanan penjumlahan, menjadi `2 + (3 * 4)`, bernilai 14. Dengan `(2 + 3) * 4` hasilnya 20. Tanda kurung membentuk struktur sintaksis berbeda.

Asosiativitas mengatur operator yang berada pada tingkat sama. `10 - 3 - 2` dikelompokkan sebagai `(10 - 3) - 2` (=5), bukan `10 - (3 - 2)` (=9). Assignment mengikat ke kanan: `a = b = 7` berarti `a = (b = 7)`, jika kedua objek memiliki tipe dan konversi yang sah.

Tingkat prioritas dari kuat ke lemah untuk subset penting:

| tingkat | operator atau kelompok |
|---:|---|
| 1 | postfix: panggilan, indeks, anggota, increment postfix |
| 2 | unary: NOT, complement, tanda, increment prefix, dereference, address-of, sizeof; cast |
| 3 | perkalian, pembagian, remainder |
| 4 | tambah, kurang |
| 5 | shift kiri dan kanan |
| 6 | perbandingan urutan |
| 7 | perbandingan equality |
| 8 | AND bitwise |
| 9 | XOR bitwise |
| 10 | OR bitwise |
| 11 | AND logis |
| 12 | OR logis |
| 13 | operator kondisional |
| 14 | assignment termasuk compound |
| 15 | comma |

Tabel ini adalah ringkasan grammar, bukan pengganti constraint operator. Sebagian sintaks seperti conditional dan assignment memiliki pembatasan operand yang tidak ditunjukkan hanya oleh tabel. Jika ragu gunakan tanda kurung dan ekspresi sederhana.

Perhatikan perbedaan:

- `x == 5` menguji kesetaraan, memberi int 0 atau 1.
- `x = 5` mengubah x dan menghasilkan nilai assignment. Legal sebagai kondisi, tetapi sering kesalahan ketik.
- `x++` memberi nilai lama dan menjadwalkan perubahan x.
- `++x` menginkrementasi x dan memberi nilai baru.
- `x & y` AND bitwise, tidak memberikan jaminan short-circuit.
- `x && y` AND logis, memberi int 0/1 serta aturan urutan tertentu.

Remainder integer (%) tidak sama dengan modulo nonnegatif matematika untuk operand negatif. C membulatkan quotient menuju nol. Contoh `-7 / 3` =−2 dan `-7 % 3`=−1. Identitas $a=qb+r$ berlaku jika quotient dapat direpresentasikan dan pembagi bukan nol. Pembagian dan remainder dengan nol tidak sah; demikian pula ketika quotient signed keluar dari rentang, termasuk INT_MIN dibagi −1 pada representasi asimetris.

`a < b < c` tidak berarti rantai ketidaksamaan matematika. Dengan a=5,b=2,c=4, bagian pertama menghasilkan int 0, lalu `0 < 4` benar. Tulis `a < b && b < c`. Begitu pula pengujian mask harus jelas: `(flags & mask) == mask`. Jika tanda kurung dihilangkan, equality mengikat lebih kuat dari AND bitwise.

Perintah pembaca (ilustrasi, bukan unit tes):

```c
int x = 2;
int y = (x + 3) * 4;
int z = x * 4 + 3;
```

Nilai y=20 dan z=11. Nilai variabel bukan ekspresi simbolik matematika yang berubah otomatis ketika x diubah; assignment menyimpan nilai hasil evaluasi saat itu.

## CSP03.02 — Konversi implisit, promotions dan usual arithmetic conversions

*Conversion* berarti pengubahan nilai ke representasi tipe lain. **Konversi implisit** terjadi menurut aturan bahasa tanpa cast eksplisit. Banyak kesalahan terjadi ketika pengguna memahami nilai matematis tetapi lupa tipe ekspresi perantara.

**Integer promotion** (kenaikan tipe integer) mendahului banyak operator. Pada tipe standar kecil seperti signed char, unsigned char, short, unsigned short: jika seluruh nilai tipe asal dapat direpresentasikan oleh int, ubah ke int. Jika tidak, gunakan unsigned int. Bool C17 (_Bool) juga dipromosikan ke int. Plain char dapat signed atau unsigned menurut implementasi. Tidak semua tipe integer otomatis menjadi int, dan C23 menambahkan aturan tersendiri untuk tipe _BitInt.

Contoh `unsigned char x = 25;` lalu `x + 1`. Pada implementasi biasa dengan int mencakup seluruh unsigned char, hasil bertipe int, bukan unsigned char. Assignment ke objek kecil terjadi setelah operasi. Karena itu `~x` memproses nilai yang telah dipromosikan; jangan menebak bahwa hasilnya hanya selebar char. Kontrak bit level paling mudah memakai unsigned dengan lebar dan rentang yang diketahui, lalu mask/cast yang tepat.

**Usual arithmetic conversions** adalah aturan menyamakan tipe operand untuk banyak operator binary aritmetika/perbandingan/bitwise.

Untuk dua operand integer biasa setelah promosi:

1. Jika tipe sama, tidak ada perubahan.
2. Jika keduanya signed atau keduanya unsigned, ubah tipe dengan rank lebih rendah menjadi rank yang lebih tinggi.
3. Jika signedness berbeda dan rank unsigned sekurang-kurangnya rank signed, ubah signed ke unsigned tersebut.
4. Jika rank signed lebih tinggi dan tipe signed dapat mewakili semua nilai unsigned, ubah unsigned ke signed.
5. Jika rank signed lebih tinggi tetapi rentangnya tidak memuat seluruh unsigned, ubah keduanya ke tipe unsigned yang berpasangan dengan tipe signed tersebut.

Rank bukan selalu jumlah byte. Misal long int ber-rank lebih tinggi dari int, walaupun keduanya dapat punya lebar sama pada target tertentu. Untuk tipe floating real biasa, jika salah satu long double, common type long double; jika tidak dan ada double, double; jika tidak dan ada float, float. Evaluasi intermediate mungkin memakai presisi/rentang tambahan sesuai implementasi. Complex dan decimal floating memiliki aturan tambahan.

Contoh `-1 < 1u` bernilai salah. Kedua operand int/unsigned int mempunyai rank sama; −1 berubah menjadi UINT_MAX sebelum dibandingkan.

Contoh `long s = -1; unsigned int u = 1u;`. `s < u` benar jika LONG_MAX sekurang-kurangnya UINT_MAX sehingga u diubah ke long. Jika long tidak bisa mewakili seluruh unsigned int, konversi ke unsigned long membuat hasil salah. Tidak boleh memaksakan hasil berdasarkan ukuran long pada satu komputer.

Shift berbeda. Kedua operand menjalani integer promotion, tetapi tipe hasil adalah tipe promoted operand kiri; tidak menggunakan common type kedua operand. Shift count negatif atau melebihi/sama lebar promoted kiri memicu undefined behavior. Untuk unsigned, left shift legal bermakna modulo rentang tipe; right shift legal membuang bit rendah. Hindari shift kiri signed negatif atau hasil tak representable. Right shift nilai signed negatif tidak dijadikan dasar portabilitas C17.

### Cast bukan pengecekan

`(double)(7 / 2)` menghasilkan 3.0, karena operasi int terjadi dahulu. `(double)7 / 2` menghasilkan 3.5. Menempatkan cast pada hasil tidak memperbesar rentang operasi yang sudah berlangsung. Jika `a * b` overflow signed, cast hasil ke long long bukan perbaikan.

Konversi integer ke unsigned mereduksi ke rentang modulo (MAX+1). Konversi nilai tak representable ke signed pada C17 dapat memberikan hasil implementation-defined atau sinyal implementation-defined, bukan jaminan hasil tertentu. Float ke integer: bagian pecahan dibuang menuju nol; hasil integral tak representable tidak boleh dipakai sebagai cara membungkus angka. Sebelum cast, periksa rentang dengan tipe sumber dan metode yang tidak membulatkan batas secara salah.

Contoh C17: sebelum mengonversi long dari strtol menjadi int, cek `v >= INT_MIN && v <= INT_MAX`. INT_MIN dan INT_MAX dikonversi ke long (long dapat mewakili int). Setelah pemeriksaan, cast aman. Jika mengubah nilai negative ke size_t, konversi memang terdefinisi, tetapi dapat menghasilkan ukuran sangat besar; validasi semantik diperlukan.

Portabilitas: unsigned small type mungkin dipromosikan ke int. Bahkan ekspresi seperti `a * b` ketika a dan b bertipe uint16_t pada int 32 bit bisa overflow signed, padahal kedua operand awal unsigned 16. Kalikan setelah mengonversi *sebelum* operasi ke tipe yang memuat produk, misalnya unsigned long (batas minimumnya 4294967295, muat produk dua nilai 65535), jika kontrak memang uint16_t tersedia.

## CSP03.03 — Short-circuit, sequencing dan unsequenced behavior

*Sequence* berarti urutan. C membedakan pengelompokan sintaks dan relasi waktu evaluasi. `f() + g()` secara sintaks menambah kedua hasil, tetapi C tidak menetapkan apakah f atau g dipanggil pertama.

Relasi penting:

- **Sequenced before**: operasi A harus mendahului B.
- **Indeterminately sequenced**: salah satu terjadi dahulu secara lengkap, tetapi tidak ditentukan mana.
- **Unsequenced**: tidak ada relasi urutan yang dijamin antara evaluasi terkait.

Dua full expression yang berjalan berurutan (misalnya dua statement ekspresi) menyelesaikan efek yang pertama sebelum yang berikutnya. Tetapi meletakkan dua operasi dalam satu ekspresi tidak membuatnya otomatis berurutan.

Jika suatu efek samping pada objek scalar tidak diurutkan terhadap efek lain pada objek sama, atau terhadap pembacaan nilai objek sama, perilaku undefined. Bahasa tidak memberikan hasil yang wajib, walaupun pengujian satu compiler tampak konsisten.

Jangan eksekusi ilustrasi berikut; semuanya contoh buruk:

```c
/* undefined behavior: jangan dijalankan */
i = i++ + 1;
j = i++ + i;
f(i++, i++);
```

Assignment update terjadi setelah value computation operand, tetapi tidak memberikan jaminan bahwa perubahan postfix dan assignment terhadap i diurutkan seperti yang dibayangkan. Pecah ke beberapa statement. Jika yang dimaksud fungsi menerima nilai lama dua kali berturut-turut, simpan nilai pertama lalu increment pada statement tersendiri, kemudian lakukan berikutnya.

**Short-circuit** berarti evaluasi bisa berhenti lebih awal:

- `x && y` mengevaluasi x dulu; jika x bernilai nol, y tidak dievaluasi.
- `x || y` mengevaluasi x dulu; jika x bukan nol, y tidak dievaluasi.
- `cond ? a : b` mengevaluasi cond dulu, kemudian tepat satu cabang.
- Operator comma `(a,b)` mengevaluasi a dan kemudian b; hasilnya b. Koma pemisah argumen fungsi bukan operator comma.

Contoh guard aman: `den != 0 && (num / den > 2)` mencegah pembagian oleh nol, tetapi belum mencegah signed quotient tak representable pada INT_MIN/−1. Kontrak lengkap perlu memeriksa kasus overflow pembagian juga.

Contoh array: `i < n && a[i] == key` bisa melindungi akses dari indeks terlalu besar jika i tidak negatif, a menunjuk array sah sepanjang n, dan indeks valid merupakan implikasi `i<n`. Jangan membalik urutan kondisi.

Kondisi integer: nol false, selain nol true, termasuk nilai negatif. Pointer null false, pointer nonnull true (validitas akses pointer bukan hanya nonnull). Logical result bertipe int. Dalam C17, header stdbool.h menyediakan bool, true, false sebagai makro untuk _Bool,1,0; C23 mengubah status bahasa mereka, tetapi contoh di sini menggunakan subset C17.

### Ketidakpastian urutan yang sah

Dua pemanggilan fungsi yang tidak berbagi keadaan bermasalah dan masing-masing menghasilkan nilai dapat berurutan mana saja. Misalnya fungsi murni luas persegi 2 dan 3 lalu ditambah: hasil 13 tidak bergantung urutan. Akan tetapi fungsi I/O dapat menghasilkan urutan pesan berbeda; kontrak ekspresi tidak menjanjikan urutan kiri ke kanan.

Jika pengguna menginginkan urutan, nyatakan:

```c
int first = f();
int second = g();
int total = first + second;
```

Ini potongan ilustratif; fungsi f/g perlu didefinisikan, serta total harus representable. Jangan menambahkan side effect dalam argumen assert, sebab NDEBUG dapat meniadakan evaluasi assert. Tes penuh berikut memanggil fungsi sebelum assertion untuk kasus yang menetapkan nilai keluaran.

## CSP03.04 — Checked arithmetic dan validasi overflow

*Checked arithmetic* adalah operasi yang terlebih dahulu memeriksa representabilitas, lalu mengeluarkan status hasil. Penjumlahan signed di luar rentang adalah UB. Penjumlahan unsigned membungkus modulo, tetapi pembungkusan pada ukuran alokasi, indeks atau jumlah byte biasanya salah secara aplikasi.

Misal ingin menghitung jumlah signed int a+b. Jika b>0, perlu a≤INT_MAX−b. Jika b<0, perlu a≥INT_MIN−b. Pengurangan batas tersebut sendiri representable pada cabang yang relevan. Jika b=0, selalu aman.

```math
\begin{aligned}
b>0&\ \Rightarrow\ a\le INT_{\max}-b,\\
b<0&\ \Rightarrow\ a\ge INT_{\min}-b.
\end{aligned}
```

Untuk subtraction a−b, jika b>0 perlu a≥INT_MIN+b; jika b<0 perlu a≤INT_MAX+b. Jangan ubah menjadi a+(−b) tanpa memeriksa bahwa negasi b representable.

Untuk unsigned ukuran a*b pada size_t, jika a=0 hasil nol sah. Jika a≠0, perlu $b\le\lfloor SIZE_{\max}/a\rfloor$. Pembagian tidak overflow, dan guard mencegah pembagi nol. Tulis syarat sebelum melaksanakan perkalian. Untuk tipe unsigned kecil yang mengalami integer promotions, produk yang sudah dibuktikan muat dalam tipe tersebut tentu juga muat dalam int jika tipe kecil dapat dipromosikan ke int.

Perkalian signed int membutuhkan tanda. Pada a,b nonnol:

- Keduanya positif: a≤INT_MAX/b.
- a positif, b negatif: b≥INT_MIN/a.
- a negatif, b positif: a≥INT_MIN/b.
- Keduanya negatif: a≥INT_MAX/b (pembagi b negatif membalik ketidaksamaan; pembagian integer menuju nol memberikan batas integer yang benar).

Jangan menghitung abs(INT_MIN) atau -INT_MIN secara otomatis: pada rentang signed asimetris nilai positif terkait tidak muat.

### Implementasi portabel C17

Kontrak fungsi di bawah: true berarti sukses dan *out berisi hasil, false berarti tidak sukses dan objek keluaran tidak diubah. out harus menunjuk objek int/size_t valid yang masih hidup atau null (null ditolak). Tidak ada validasi pointer arbitrer yang aman hanya dari angka alamat.

<!-- c17-test: checked-integer-operations -->
```c
#include <assert.h>
#include <stdbool.h>
#include <limits.h>
#include <stdint.h>
#include <stddef.h>

static bool add_int(int a, int b, int *out)
{
    if (!out) return false;
    if ((b > 0 && a > INT_MAX - b) ||
        (b < 0 && a < INT_MIN - b)) return false;
    *out = a + b;
    return true;
}

static bool sub_int(int a, int b, int *out)
{
    if (!out) return false;
    if ((b > 0 && a < INT_MIN + b) ||
        (b < 0 && a > INT_MAX + b)) return false;
    *out = a - b;
    return true;
}

static bool mul_int(int a, int b, int *out)
{
    if (!out) return false;
    if (a > 0) {
        if ((b > 0 && a > INT_MAX / b) ||
            (b < 0 && b < INT_MIN / a)) return false;
    } else if (a < 0) {
        if ((b > 0 && a < INT_MIN / b) ||
            (b < 0 && a < INT_MAX / b)) return false;
    }
    *out = a * b;
    return true;
}

static bool mul_size(size_t a, size_t b, size_t *out)
{
    if (!out || (a != 0 && b > SIZE_MAX / a)) return false;
    *out = a * b;
    return true;
}

int main(void)
{
    int x = 123;
    bool ok = add_int(INT_MAX, 1, &x);
    assert(!ok && x == 123);
    ok = add_int(INT_MIN, 0, &x);
    assert(ok && x == INT_MIN);
    ok = sub_int(INT_MIN, 1, &x);
    assert(!ok && x == INT_MIN);
    ok = sub_int(-5, -2, &x);
    assert(ok && x == -3);
    ok = mul_int(INT_MAX, 2, &x);
    assert(!ok && x == -3);
    ok = mul_int(INT_MIN, 1, &x);
    assert(ok && x == INT_MIN);
    ok = mul_int(-7, -8, &x);
    assert(ok && x == 56);
    ok = mul_int(1, 1, NULL);
    assert(!ok);
    size_t bytes = 13;
    ok = mul_size(SIZE_MAX, 2, &bytes);
    assert(!ok && bytes == 13);
    ok = mul_size(0, SIZE_MAX, &bytes);
    assert(ok && bytes == 0);
    ok = mul_size(7, 9, &bytes);
    assert(ok && bytes == 63);
    return 0;
}
```

Tes di atas ditujukan untuk eksekusi CI compiler C17; tidak menyatakan telah diuji pada setiap target. Kontrak fungsi tidak menggunakan flag CPU secara langsung, karena C tidak menjanjikan signed wrap.

Untuk checked division, tolak b=0, dan jika a=INT_MIN,b=−1 serta rentang asimetris ($INT_{\min}<-INT_{\max}$), tolak quotient yang tidak representable. Pada implementasi C17 dengan rentang simetris, quotient tersebut dapat sah. Pada C23 komplemen dua, rentang asimetris berlaku.

### C23 sebagai opsi, bukan baseline

Draft WG14 N3096 §7.20 memperkenalkan stdckdint.h: ckd_add, ckd_sub, ckd_mul. Status true untuk ketidakrepresentabelan; false berarti hasil tepat. Operasi membayangkan perhitungan mathematical integer tanpa batas lalu konversi ke tipe keluaran. Pada kasus gagal, draft mendefinisikan nilai hasil dibungkus; jangan memakai hasil tersebut sebagai nilai sukses.

Kontrak berbeda dari helper C17 kita, yang mempertahankan objek keluaran saat gagal dan true berarti sukses. Bungkus API jika perlu agar pemanggil memiliki satu konvensi. Macro checked C23 tidak menerima setiap tipe integer: plain char, bool, bit-precise dan enum dikecualikan dalam draft ini. Pastikan library compiler memang mendukung header. Fitur ini tidak menyediakan checked division secara otomatis.

### Kredit sumber

K33 Jens Gustedt, Modern C edisi ketiga, [preview Chapter 4](https://livebook.manning.com/book/modern-c-third-edition/chapter-4), §§4.1–4.6 sebagai cakupan judul dan pembuka yang terbaca; [preview Chapter 3](https://livebook.manning.com/book/modern-c-third-edition/chapter-3/8), pengantar dan §3.1 pembuka. Teks penuh edisi tidak tersedia pada jalur akses ini, maka tidak diklaim audit lengkap atau sumber semua derivasi. K23 [WG14 N3096 2023 working draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), §§6.3.1.1–.8, 6.5, 6.5.5, 6.5.7–.17, 7.20.1 actual; tambahan [WG14 N1570 C11 committee draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) §§6.3,6.5, untuk aturan dasar pre-C23 yang dipakai dalam subset C17. Kode dan soal baru, bukan reproduksi bab buku. N3096 adalah draft, bukan pengganti seluruh ISO C23 final. N1570 bukan dokumen C17 final.

## Latihan bertahap

1. Nilai `5+2*6`?
2. Nilai `(5+2)*6`?
3. Nilai `16/4/2`?
4. Nilai `-8/3` dan `-8%3`?
5. `a=b=4` untuk int valid. Hasil a,b?
6. Bedakan `==` dan `=`.
7. Mengapa `1 < x < 9` tidak aman sebagai tes rentang?
8. Tulis tes flags mask seluruh bit aktif.
9. Nilai awal x=8. `int a=x++;` setelah full expression?
10. Nilai awal x=8. `int a=++x;`?
11. Di target int32 dan unsigned char8, tipe `unsigned char` setelah promotion?
12. Di target int16 dan unsigned short16, promotion unsigned short?
13. Apakah plain char selalu signed?
14. Nilai `-2 < 2u`?
15. Nilai `(unsigned int)-1`?
16. Long 64 bit yang muat unsigned int32; `-1L < 3u`?
17. Jika long signed tidak memuat UINT_MAX, `-1L < 3u`?
18. `(double)(9/4)`?
19. `(double)9/4`?
20. Apakah cast setelah perkalian int yang overflow memperbaiki UB?
21. `0 && f()` memanggil f?
22. `7 || f()` memanggil f?
23. `0 || f()` memanggil f?
24. `cond ? f() : g()` jika cond=−1?
25. Apakah `f()+g()` selalu memanggil f dahulu?
26. Koma pada `f(a(),b())` memaksa a dulu?
27. Apakah `i++ + i` sah untuk membaca i?
28. `i++; j=i;` dengan i awal4. Nilai j?
29. Mengapa `i < n && a[i] == 4` belum selalu aman?
30. Jelaskan risiko `assert(++x == 1)` jika NDEBUG.
31. Signed add a=INT_MAX,b=1. Hasil helper?
32. Signed add a=INT_MIN,b=-1. Hasil?
33. Signed add a=INT_MAX,b=-1. Hasil?
34. Signed sub a=INT_MAX,b=-1. Hasil?
35. Signed sub a=INT_MIN,b=1. Hasil?
36. Signed mul a=-8,b=-7. Hasil?
37. Signed mul a=INT_MAX,b=2. Hasil?
38. Size mul a=0,b=SIZE_MAX. Hasil?
39. Size mul a=SIZE_MAX,b=2. Hasil?
40. Pada ckd_add C23, arti bool true?

## Evaluasi mandiri

1. Rumus `mask & flags == mask` ketika mask=2,flags=2, analisis dan perbaiki.
2. Dengan target int32 dan unsigned int32, analisis `int x=-4; unsigned y=2;` lalu x+y dan `x<y`.
3. Kenapa `(long long)(x * y)` untuk int berpotensi salah? Beri dua strategi.
4. Beri ekspresi aman untuk memeriksa integer quotient `num/den > 5`, pada int komplemen dua.
5. Perbaiki `f(i++, i++)` jika kontrak ingin menerima i awal dan i awal+1 dengan urutan, asumsi dua increment muat.
6. Buktikan guard add untuk b<0 tidak menghitung batas yang overflow.
7. Buktikan guard multiply unsigned dengan a>0.
8. Ambil int rentang −32768..32767; a=−200,b=−200. Guard dan hasil?
9. Jika `add_int(3,4,NULL)` dipanggil, apa hasil dan kenapa?
10. Bandingkan helper C17 dan ckd_add C23, termasuk nilai output saat error.

## Pembahasan latihan

1. 17; multiplication lebih kuat.

2. 42.

3. 2, dikelompokkan (16/4)/2.

4. −2 dan −2; −8=3(−2)−2.

5. Keduanya 4, assignment mengikat ke kanan.

6. Equality menghasilkan int 0/1; assignment menyimpan nilai dan menghasilkan nilai yang disimpan.

7. Perbandingan pertama memberi 0/1, lalu dibanding dengan 9, selalu benar. Gunakan `1 < x && x < 9`.

8. `(flags & mask) == mask`.

9. a=8,x=9.

10. a=9,x=9.

11. int; seluruh rentang 0..255 muat.

12. unsigned int jika int tidak bisa mewakili 65535.

13. Tidak, pilihan signedness implementation-defined.

14. False: -2 dikonversi ke unsigned int menjadi UINT_MAX−1.

15. UINT_MAX.

16. True; 3u diubah ke long.

17. False; kedua ke unsigned long.

18. 2.0, pembagian integer terjadi dulu.

19. 2.25.

20. Tidak. Perbesar tipe sebelum perkalian atau cek dulu.

21. Tidak.

22. Tidak.

23. Ya, karena operand pertama false.

24. Hanya f, nonzero true.

25. Tidak; urutan operand + tidak ditentukan.

26. Tidak; pemisah argumen bukan comma operator.

27. Tidak, UB karena efek dan pembacaan objek scalar sama tidak diurutkan.

28. 5; dua full expression berurutan, selama increment muat.

29. Perlu i nonnegatif bila signed, a array sah sedikitnya n elemen, dan n benar.

30. Increment mungkin sama sekali tidak berjalan; efek samping tidak boleh diandalkan di assert.

31. false dan output lama tetap.

32. false; kurang dari minimum.

33. true, INT_MAX−1.

34. false; hasil melebihi INT_MAX.

35. false.

36. true, 56 (muat pada int C17 minimum).

37. false.

38. true; 0, tanpa pembagian oleh nol.

39. false; hasil tidak muat.

40. Ketidakrepresentabelan/overflow, berbeda dari helper true=sukses.

## Pembahasan evaluasi

1. Terurai mask & (flags==mask)=2 & 1=0. Pakai `(flags & mask)==mask`, hasil true.

2. x dikonversi ke unsigned 2^32−4. Hasil tambah 2^32−2, comparison false. Representasi 32 bit sesuai asumsi.

3. Operand int dikalikan dulu; signed overflow UB sebelum cast. Cast salah satu operand ke tipe yang cukup luas sebelum operasi (pastikan rentang), atau gunakan checked multiply.

4. `den != 0 && !(num == INT_MIN && den == -1) && num / den > 5`. Short circuit menolak dua kasus tak sah sebelum division.

5. `int first=i; i++; int second=i; i++; f(first,second);`. Full expressions memastikan urutan perubahan.

6. INT_MIN−b berada antara INT_MIN+1 dan 0 ketika b negatif; maksimum saat b=INT_MIN ialah 0. Jika a lebih kecil dari batas, a+b kurang dari INT_MIN; selain itu aman.

7. ab≤SIZE_MAX iff b≤floor(SIZE_MAX/a), karena b bilangan bulat nonnegatif. Pembagian batas sendiri sah.

8. INT_MAX/b menuju nol =−163. a=−200 lebih kecil dari −163, tolak; hasil matematis 40000 melampaui INT_MAX.

9. false, no dereference. Fungsi tidak dapat membuktikan pointer nonnull arbitrer valid, itu precondition terpisah.

10. Helper true=sukses, false mempertahankan output. N3096 ckd_add false=hasil matematis tepat, true=tidak representable dan nilai terbungkus. Jangan memakai hasil error; adaptasi API jika perlu.
