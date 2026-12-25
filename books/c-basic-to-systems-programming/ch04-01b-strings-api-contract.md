# Bab 4.1 B — String C, kapasitas dan kontrak API

Array char bukan otomatis teks yang aman. Dalam bahasa C, string memiliki aturan terminasi dan masa hidup. Setelah memahami batas, kita dapat membuat fungsi kecil untuk mengambil data, menyalinnya tanpa memotong diam-diam, dan mengembalikan status kesalahan.

## CSP04.06 — C string, terminator dan length

String C adalah rangkaian karakter berurutan yang diakhiri null character pertama (nilai nol, ditulis '\0'). **Terminator** berasal dari terminate: penanda akhir data. Karakter '0' (digit nol) adalah karakter yang berbeda dari '\0'.

Contoh:

```c
char word[] = "bus";
```

Compiler membentuk array empat char: 'b','u','s','\0'. Panjang string 3; capacity array 4 byte C. sizeof word = 4 karena sizeof(char)=1, dan strlen(word)=3.

Kata kosong `""` memiliki panjang 0 tetapi tetap membutuhkan satu terminator. Karena itu string kosong bukan null pointer. Null pointer berarti tidak menunjuk objek yang sah untuk pembacaan string.

Perhatikan tiga deklarasi berikut (contoh terpisah):

```c
char a[5] = "bus";         /* b,u,s,0,0 */
char b[3] = "bus";         /* b,u,s; tidak ada terminator */
const char *p = "bus";     /* pointer ke string literal */
```

b sah diinisialisasi oleh karakter string literal yang muat, tetapi bukan string C terterminasi dalam array itu. Jangan memanggil strlen(b). Pointer p bukan array ukuran empat di variabel p; sizeof p memberi ukuran pointer. String literal C memiliki storage duration static, dan mencoba memodifikasinya adalah UB, walaupun tipe literal bukan array const char dalam C. Karena itu gunakan const char *p untuk menyatakan tidak menulisnya.

Array char dapat memiliki embedded null:

```c
char bytes[] = { 'a', '\0', 'b', '\0' };
```

strlen(bytes)=1. sizeof bytes=4. Dua nilai tersebut menjawab pertanyaan berbeda. Jika data merupakan buffer biner, pakai panjang eksplisit; jangan membuang data setelah zero byte hanya karena memakai fungsi string.

Panjang string menghitung unit char, bukan grapheme, bukan jumlah karakter visual manusia, dan bukan jumlah Unicode code point. Pada UTF-8, beberapa code point terdiri dari beberapa byte. C tidak menjamin execution character set tertentu; untuk format Unicode atau protokol, bicarakan encoding eksplisit (materi RDI). Tidak boleh mengklaim strlen sebagai penghitung huruf, terutama untuk emoji atau aksara dengan combining marks.

### Panjang yang dibatasi

strlen mensyaratkan string valid. Ia memeriksa hingga null pertama; tidak tahu capacity buffer. Jangan memanggil strlen pada data tak terbukti terterminasi. Fungsi bounded_length dapat memeriksa paling banyak cap char:

```c
/* ilustrasi; membutuhkan <stdbool.h>, <stddef.h> */
static bool bounded_length(const char *s, size_t cap, size_t *out)
{
    if (!s || !out) return false;
    for (size_t i = 0; i < cap; ++i) {
        if (s[i] == '\0') {
            *out = i;
            return true;
        }
    }
    return false;
}
```

Precondition: s null atau mengacu rangkaian minimal cap byte yang boleh dibaca. out null atau objek size_t valid yang dapat ditulis. Jika terminator dalam batas, true dan panjang ditulis; jika tidak, false dan output tidak diubah. Fungsi tidak membuat pointer arbitrer aman: capacity harus sesuai objek nyata, bukan angka yang diklaim input.

Jika cap=0, loop tidak mengevaluasi s[i] sedikit pun. Tidak ada terminator dalam rentang kosong, maka false. Jika cap=5 dan terminator di indeks4, sukses panjang4. Jika semua lima byte nonzero, gagal tanpa membaca indeks5.

Invarian sebelum iterasi i: semua indeks 0..i−1 valid dan nonzero. Jika menemukan nol pada i, i adalah indeks nol pertama. Jika loop sampai cap, tidak ada terminator di area yang boleh dibaca.

## CSP04.07 — String parsing, copying dan capacity

**Capacity** adalah jumlah elemen yang boleh dipakai di buffer, **length** adalah jumlah elemen data aktual sebelum terminator. Untuk string length L, destination butuh minimal L+1 byte. Hindari menghitung L+1 sebelum memahami batas tipe; syarat `L < cap` sekaligus menjamin L+1 representable dan ≤cap ketika keduanya size_t.

Fungsi pustaka bukan otomatis aman:

| fungsi | kontrak penting |
|---|---|
| strlen | string sumber valid dan terminasi |
| strcpy | sumber string valid, tujuan cukup untuk length+1, tidak overlap |
| strncpy | tulis n byte (padding bila sumber pendek); dapat tidak terterminasi bila sumber panjang≥n |
| strcat | tujuan sudah berisi string, kapasitas cukup untuk kedua isinya dan terminator, tidak overlap |
| strncat | n merupakan batas karakter sumber yang diappend, bukan total capacity destination |
| memcpy | salin byte tepat n; dua region tidak boleh overlap |
| memmove | salin n byte dengan semantik overlap yang aman; kedua region tetap harus sah |
| strcmp | dua string valid; hasil tanda negatif/nol/positif, bukan wajib tepat −1/0/1 |

Tidak ada fungsi yang mengetahui capacity secara ajaib melalui pointer umum. Jangan memakai strncpy sebagai substitusi drop-in "safe strcpy"; jika sumber tepat panjang n, terminator tidak ditambahkan. Menulis null manual setelah truncation dapat membuat string valid, tetapi mengubah data; kontrak harus mengungkap truncation.

Contoh copy string dengan kontrak *reject* (tolak bila tak muat), bukan truncate:

1. Pastikan sumber terbukti terterminasi dalam src_cap.
2. Dapatkan length L.
3. Jika L≥dst_cap, kembalikan status tidak cukup.
4. Gunakan memmove(dst,src,L+1), setelah kedua region valid.

memmove membolehkan overlap, seperti menghapus karakter awal string dari buffer sama. Namun perlu memastikan semua pembacaan valid sebelum menulis. Untuk append, periksa dlen valid dan src_len≤cap−dlen−1. Hindari overflow pada rumus dlen+src_len+1. Jika source dan destination overlap, gunakan memmove hanya dengan panjang snapshot yang dibuktikan; jangan memakai memcpy/strcat.

snprintf untuk format berkapasitas terbatas: bila n positif, ia membatasi tulisan ke n−1 karakter dan menambahkan terminator sesuai kontrak sukses. Return adalah jumlah yang *akan* ditulis jika kapasitas cukup (tanpa terminator), atau nilai negatif bila error encoding. Jadi periksa return negatif dahulu; jika tidak, periksa `(uintmax_t)r >= (uintmax_t)cap` untuk truncation; pada target biasa `(size_t)r >= cap` juga sah jika r representable sebagai size_t. Perbandingan uintmax_t menjaga rentang; konversi size_t/unsigned int yang relevan harus representable pada uintmax_t di C17. Untuk proyek kecil dengan cap dan format bounded di sini, pemeriksaan uintmax_t mudah.

Contoh ilustrasi:

```c
/* potongan; membutuhkan stdio.h */
char note[5];
int r = snprintf(note, sizeof note, "%s", "abcdef");
```

Pada output karakter dasar, r=6, note berisi "abcd"; truncation terdeteksi. Ini bukan success penuh, walaupun note terterminasi. Untuk cap 0, snprintf bisa dipanggil dengan null pointer sebagai tujuan untuk menghitung panjang yang diharapkan, tanpa penulisan; tidak semua fungsi string mengizinkan pointer null, bahkan pada n=0.

Jangan memakai data tak dipercaya sebagai format string langsung. Untuk mencetak data teks dengan printf/snprintf, gunakan format tetap "%s" dan parameter string valid. Jika data tidak terterminasi, API dengan panjang yang sesuai lebih tepat.

### Parsing tanpa mengubah buffer

Misal input konfigurasi sederhana "mode:12". Tujuan parse adalah membagi bidang nama dan count, lalu memeriksa bahwa count berada dalam rentang yang disepakati. Jangan menulis null pada separator string literal atau buffer const. Gunakan indeks/panjang untuk memandang substring.

Grammar untuk latihan:

- Nama 1..7 karakter dari a..z (execution alphabet C tidak dijamin seluruh huruf berurutan secara nilai, maka fixture menggunakan daftar karakter eksplisit).
- Tepat satu pemisah ':'.
- Count minimal satu digit desimal, 0..999.
- Tidak ada whitespace, sign, atau ekor; terminator harus berada dalam src_cap.

Digit char '0'..'9' berurutan menurut C. Akumulasi nilai digit dengan v baru = 10v+d; pastikan v≤(999−d)/10 sebelum operasi. Ini menghindari overflow dan menegakkan batas bisnis yang lebih kecil dari batas unsigned.

Leading zero legal dalam grammar ini; "a:000" menghasilkan count 0. Tidak boleh pakai strlen langsung untuk sumber belum terverifikasi. Setelah bounded_length, semua indeks yang lebih kecil daripada length aman untuk dibaca di bawah precondition. Embedded null menjadikan s string berakhir di sana: bytes tambahan setelah null tidak termasuk record. Jika kontrak protokol mensyaratkan seluruh buffer sebagai record exact length, perlu versi span berbasis panjang yang menolak embedded null; jangan menyebut fungsi string ini memvalidasi semua byte capacity.

## CSP04.08 — Struct awal, output parameter dan API contract

**Struct** (structure) mengelompokkan beberapa objek sebagai satu nilai; tiap anggota punya tipe dan nama. Misalnya konfigurasi berisi char name[8] dan unsigned count. Anggota diakses dengan dot jika objek struct, arrow jika pointer ke struct.

```c
struct Entry {
    char name[8];
    unsigned count;
};
```

Definisi ini membuat tag Entry, bukan instance. Deklarasi `struct Entry entry = {0};` membuat instance dengan anggota diinisialisasi nol. Bisa menggunakan initializer bernama:

```c
struct Entry entry = { .name = "mode", .count = 12u };
```

Tag struct berada di namespace tag yang berbeda dari identifier biasa. typedef dapat memberi alias tipe tanpa kata struct; bukan membuat tipe baru yang independen.

Struct dapat di-assign atau dikembalikan by value. Anggota array turut tersalin secara nilai bersama struct; sebagai array expression terpisah anggota tersebut tidak assignable secara langsung. Ukuran sizeof(struct Entry) bisa lebih besar dari jumlah sizeof anggota karena padding/alignment. Jangan serialisasi struct mentah sebagai format file lintas platform, dan jangan menguji equality semantik dengan memcmp seluruh struct. Padding dan representasi integer bisa berbeda. Untuk equality, bandingkan field menurut kontrak, misal count dan strcmp(name).

**API** (application programming interface) berarti kontrak cara bagian lain memanggil layanan. Precondition, status, ownership, kapasitas, nullability dan efek samping harus dinyatakan. Untuk parser:

- input pointer dapat null (ditolak) atau menunjuk src_cap byte readable.
- out pointer null (ditolak) atau menunjuk objek struct Entry writable yang valid.
- Sukses: isi entry baru.
- Error: out tidak berubah.
- Pemanggil tetap memiliki seluruh buffer; fungsi tidak mengalokasi atau menyimpan pointer input.
- Status membedakan null arg, no terminator, syntax, name length, dan numeric range.

Gunakan temporary struct entry, isi sementara, kemudian commit `*out = temp;` setelah seluruh validasi. Ini menghindari sebagian state berubah pada error pertengahan parse. Untuk fungsi yang melibatkan resource atau concurrent observation, commit membutuhkan disiplin tambahan; struct assignment bukan jaminan atomic.

## CSP04.09 — Test kasus batas dan decomposition fungsi

*Decomposition* berarti memecah pekerjaan menjadi bagian yang dapat dijelaskan dan dibuktikan sendiri. Uji batas bukan hanya menambah angka random; pilih titik di mana kontrak berubah dari sah menjadi tidak sah. Untuk parser, bagian helper:

- bounded_length memvalidasi terminator.
- copy_text memeriksa muat dan menangani overlap.
- valid_name_char memeriksa alfabet.
- parse_count menghitung count dengan batas.
- parse_entry menggabungkan dan memberi status.

Fixture berikut dapat dijalankan sendiri. Ia tidak memakai platform-specific API, input eksternal atau optimisasi yang tak ditentukan. Return status dibandingkan secara eksplisit; panggilan yang mengubah hasil dilakukan di luar assert.

<!-- c17-test: bounded-string-entry-api -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

struct Entry {
    char name[8];
    unsigned count;
};

enum Status {
    ST_OK, ST_NULL, ST_TERMINATOR, ST_SYNTAX,
    ST_NAME_LENGTH, ST_RANGE
};

static bool bounded_length(const char *s, size_t cap,
                           size_t *out)
{
    if (!s || !out) return false;
    for (size_t i = 0; i < cap; ++i) {
        if (s[i] == '\0') {
            *out = i;
            return true;
        }
    }
    return false;
}

static bool copy_text(char *dst, size_t dst_cap,
                      const char *src, size_t src_cap)
{
    if (!dst || !src) return false;
    size_t len;
    if (!bounded_length(src, src_cap, &len)) return false;
    if (len >= dst_cap) return false;
    memmove(dst, src, len + 1u);
    return true;
}

static bool valid_name_char(char c)
{
    const char allowed[] = "abcdefghijklmnopqrstuvwxyz";
    for (size_t i = 0; i < sizeof allowed - 1u; ++i) {
        if (c == allowed[i]) return true;
    }
    return false;
}

static enum Status parse_count(const char *s, size_t n,
                               unsigned *out)
{
    if (n == 0u) return ST_SYNTAX;
    unsigned v = 0;
    for (size_t i = 0; i < n; ++i) {
        if (s[i] < '0' || s[i] > '9') return ST_SYNTAX;
        unsigned digit = (unsigned)(s[i] - '0');
        if (v > (999u - digit) / 10u) return ST_RANGE;
        v = v * 10u + digit;
    }
    *out = v;
    return ST_OK;
}

static enum Status parse_entry(const char *src, size_t cap,
                               struct Entry *out)
{
    if (!src || !out) return ST_NULL;
    size_t len;
    if (!bounded_length(src, cap, &len)) return ST_TERMINATOR;

    size_t sep = 0;
    while (sep < len && src[sep] != ':') {
        if (!valid_name_char(src[sep])) return ST_SYNTAX;
        ++sep;
    }
    if (sep == len || sep == 0u) return ST_SYNTAX;
    struct Entry temp = {0};
    if (sep >= sizeof temp.name) return ST_NAME_LENGTH;

    /* sep < len, hence sep+1 <= len; no underflow */
    enum Status status = parse_count(src + sep + 1u,
                                    len - sep - 1u, &temp.count);
    if (status != ST_OK) return status;
    memmove(temp.name, src, sep);
    temp.name[sep] = '\0';
    *out = temp;
    return ST_OK;
}

int main(void)
{
    char buffer[5] = "old";
    bool ok = copy_text(buffer, sizeof buffer, "abcd", 5u);
    assert(ok && strcmp(buffer, "abcd") == 0);
    ok = copy_text(buffer, sizeof buffer, "abcde", 6u);
    assert(!ok && strcmp(buffer, "abcd") == 0);
    ok = copy_text(buffer, sizeof buffer, buffer + 1, 4u);
    assert(ok && strcmp(buffer, "bcd") == 0);
    ok = copy_text(buffer, sizeof buffer, "", 1u);
    assert(ok && buffer[0] == '\0');
    char no_null[] = {'a', ':', '5'};
    size_t len = 90u;
    ok = bounded_length(no_null, sizeof no_null, &len);
    assert(!ok && len == 90u);

    struct Entry e = { .name = "old", .count = 55u };
    enum Status st = parse_entry("router:999", 11u, &e);
    assert(st == ST_OK && strcmp(e.name,"router") == 0
           && e.count == 999u);
    st = parse_entry("abcdefg:0", 10u, &e);
    assert(st == ST_OK && strcmp(e.name,"abcdefg") == 0
           && e.count == 0u);
    st = parse_entry("abcdefgh:0", 11u, &e);
    assert(st == ST_NAME_LENGTH && strcmp(e.name,"abcdefg") == 0
           && e.count == 0u);
    st = parse_entry("a:1000", 7u, &e);
    assert(st == ST_RANGE && e.count == 0u);
    st = parse_entry("a:-1", 5u, &e);
    assert(st == ST_SYNTAX && e.count == 0u);
    st = parse_entry("a:", 3u, &e);
    assert(st == ST_SYNTAX);
    st = parse_entry(no_null, sizeof no_null, &e);
    assert(st == ST_TERMINATOR);
    st = parse_entry(NULL, 0u, &e);
    assert(st == ST_NULL);
    st = parse_entry("a:000", 6u, &e);
    assert(st == ST_OK && e.count == 0u && strcmp(e.name,"a") == 0);
    char note[8];
    int written = snprintf(note, sizeof note, "%s", "abcdef");
    assert(written >= 0 && (uintmax_t)written < sizeof note);
    assert(strcmp(note, "abcdef") == 0);
    int required = snprintf(NULL, 0u, "%s", "abcdef");
    assert(required == 6);
    return 0;
}
```

Sumber cap pada fixture sesuai ukuran literal (termasuk terminator). Perhatikan panjang "router:999"=10 karakter, capacity 11; "abcdefg:0"=9, capacity 10. Tidak ada panggilan yang menjanjikan kapasitas lebih besar daripada objeknya. parse_count adalah helper internal dengan precondition n karakter readable dan out valid; hanya parse_entry yang memanggil setelah memastikan area tersebut. ST_RANGE dapat muncul sebelum karakter ekor yang invalid jika nilai lebih dulu melebihi batas; kontrak mengembalikan kegagalan yang pertama ditemukan, bukan prioritas universal seluruh error.

Test minimum:

| kasus | alasan |
|---|---|
| empty name | syntax boundary |
| name 7 char | maksimal muat plus terminator |
| name 8 char | pertama terlalu panjang |
| count 0 dan 999 | sah, ujung rentang |
| count 1000 | tepat di luar rentang |
| missing separator, empty count | grammar tidak lengkap |
| invalid sign/letter | bukan digit |
| terminator pos terakhir | valid |
| tanpa terminator | reject, tidak membaca lebih jauh |
| dst_cap 0 dan length=cap | reject |
| copy overlap | semantik memmove |
| output lama pada error | properti transaksi |

Fixture bukan bukti compiler/library portability semua target. Tambahkan test untuk branch error lain, dan jalankan compiler/warning/sanitizer yang telah dikonfigurasi. Sanitizer membantu mendeteksi kesalahan pada jalur yang dijalankan; tidak membuktikan tidak ada bug pada input lain. Jangan sengaja menjalankan UB sebagai tes keberhasilan.

### Kredit sumber

K33 Jens Gustedt [Modern C, Third Edition, Chapter 6 preview](https://livebook.manning.com/book/modern-c-third-edition/chapter-6), actual pembuka jenis aggregate, array dan struct, serta [Chapter 7 preview](https://livebook.manning.com/book/modern-c-third-edition/chapter-7) pembuka modularitas. Preview Ch8 penuh tidak tersedia; tidak diklaim membaca seluruh bab library. K23 [WG14 N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf) §§6.4.5, 6.5.2.3, 6.7.2.1, 7.23.6.5, 7.26.2–.4 dan 7.26.6.4 actual, termasuk strncpy, memcpy/memmove, strcmp, strlen dan snprintf. Tambahan [WG14 N1570 C11 draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) §§7.21.6.5, 7.24.2–.6 untuk API yang diterapkan dalam C17. Semua kode, grammar, contoh dan test baru; tidak mengklaim CI telah lulus sebelum laporan aktual.

## Latihan bertahap

1. char s[]="hi"; sizeof s dan strlen(s)?
2. char s[8]="hi"; sizeof s dan strlen?
3. char s[2]="hi"; apakah string terterminasi?
4. char s[]=""; ukuran dan panjang?
5. char b[]={'x','\0','y','\0'}; sizeof dan strlen?
6. Apakah `NULL` string kosong?
7. Boleh menulis pada string literal melalui char*?
8. Apakah strlen menghitung jumlah grapheme Unicode?
9. bounded_length cap=0, apakah membaca byte?
10. Sumber lima byte, null di indeks4; bounded length?
11. Sumber lima byte nonzero semua, bounded_length cap5?
12. String length 9 perlu capacity minimum?
13. Destination cap4, source length4. Sukses copy reject?
14. Destination cap1, source kosong. Sukses?
15. Mengapa strncpy dengan n sama length sumber berbahaya untuk string output?
16. Memmove untuk dua region overlap boleh?
17. Memcpy untuk region overlap boleh?
18. strcmp mengembalikan −7. Apa artinya?
19. strncat parameter n berarti total capacity tujuan?
20. snprintf cap5 menulis teks enam char, return6. Sukses penuh?
21. snprintf cap0 dan s=NULL legal?
22. Format pengguna tidak dipercaya dalam printf; cara aman untuk string valid?
23. Destination capacity 8, length awal3, append length4. Muat?
24. Destination capacity8, length awal5, append length3. Muat?
25. Parser Entry menerima `a:7`?
26. Parser `abcdefg:999`?
27. Parser `abcdefgh:1`?
28. Parser `:12`?
29. Parser `foo`?
30. Parser `abc:001`?
31. Parser `abc:-1`?
32. Parser `abc:1000`?
33. Apa perbedaan `e.count` dan `p->count`?
34. Apakah `typedef struct Entry Entry;` membuat tipe independen baru?
35. Apakah sizeof Entry pasti 8+sizeof(unsigned)?
36. Mengapa tidak memcmp seluruh struct sebagai equality?
37. Mengapa temporary struct diisi dahulu?
38. Apakah struct assignment selalu atomik terhadap thread?
39. Test panjang nama tepat 7 dan 8 menguji apa?
40. Apakah sanitizer tanpa error berarti program benar semua input?

## Evaluasi mandiri

1. Diberi char a[4]={'A','B','C','D'} dan char b[4]={'A','B','\0','D'}. Bounded length dan strlen?
2. Kontrak copy reject dst cap4 awal "old", src string "abcdef". Output sesudah gagal?
3. Buffer b awal "abcd" capacity5. copy_text(b,5,b+2,3). Hasil dan mengapa overlap legal?
4. Pembanding dua string menghasilkan nilai -12, fungsi menguji `strcmp(a,b)==-1`. Masalah?
5. Buktikan guard append `slen <= cap-dlen-1`, setelah `dlen < cap`. Mengapa aman dari unsigned wrap?
6. snprintf(buffer,4,"%s","hex") return3. Hasil? Lalu "hexa" return4?
7. Parse `rate:999`, `rate:1000`, `rate:`, `rate:3x`, `ratE:3`. Status masing-masing?
8. Buktikan guard v≤(999−d)/10 dalam parse_count. Mengapa 999−d tidak wrap?
9. e lama {"old",8}; parser gagal setelah nama valid karena count out-of-range. Kontrak apa harus diuji?
10. Buat daftar minimum tes tambahan untuk parser setelah fixture tanpa menjalankan UB.

## Pembahasan latihan

1. 3 dan 2.

2. 8 dan 2.

3. Tidak, hanya h,i; jangan strlen.

4. 1 dan 0.

5. 4 dan 1.

6. Tidak; string kosong mempunyai objek dengan null terminator.

7. Tidak, UB. Gunakan array salinan jika butuh modifikasi.

8. Tidak, unit char sebelum null.

9. Tidak; false karena tidak ada terminator dalam rentang.

10. 4, sukses.

11. false tanpa membaca byte6.

12. 10 byte C termasuk terminator.

13. Tidak, butuh 5 byte.

14. Ya, menyalin terminator.

15. Tidak menambahkan terminator; tidak boleh dipakai sebagai string tanpa pembuktian terminator.

16. Ya jika region valid sepanjang n byte; semantics seolah lewat buffer sementara.

17. Tidak.

18. String pertama lebih kecil menurut perbedaan unsigned-char leksikografis.

19. Tidak, batas karakter sumber yang diappend.

20. Tidak, truncation; 4 char plus terminator.

21. Ya untuk fungsi ini, tanpa menulis; return panjang seharusnya atau error.

22. Gunakan `printf("%s", user_string);`, format tetap.

23. Ya; 3+4+1=8.

24. Tidak; perlu9.

25. Ya; nama a,count7.

26. Ya; 7 huruf dan 999.

27. ST_NAME_LENGTH, 8 melebihi 7.

28. ST_SYNTAX, nama kosong.

29. ST_SYNTAX, tidak ada separator.

30. ST_OK count1, leading zero legal.

31. ST_SYNTAX, tanda dilarang.

32. ST_RANGE, melebihi batas 999.

33. Yang pertama anggota objek struct, yang kedua anggota objek yang ditunjuk p.

34. Tidak; memberi alias.

35. Tidak, padding/alignment dapat menambah ukuran.

36. Padding/representasi nilai dapat berbeda walau field bermakna sama.

37. Agar hasil lama tetap jika validasi akhir gagal; assignment commit hanya setelah sukses.

38. Tidak, tidak ada jaminan atomik biasa.

39. Batas perubahan sukses menjadi tidak cukup kapasitas.

40. Tidak; hanya deteksi kelas error pada kasus dan jalur yang dijalankan.

## Pembahasan evaluasi

1. a: bounded_length false, strlen tak boleh dipanggil. b: bounded_length sukses panjang2, strlen2, capacity4.

2. false, dst tetap "old"; periksa length6≥4 sebelum memmove.

3. "cd" (panjang2); tiga byte {c,d,0}; memmove mengizinkan overlap. Capacity sumber3 sah.

4. Keluaran negatif bukan wajib −1. Uji `<0` untuk urutan.

5. cap−dlen≥1, maka pengurangan 1 sah. slen tidak melebihi sisa slot selain terminator, sehingga dlen+slen+1≤cap, representable.

6. Pertama "hex" penuh (3 lebih kecil dari 4). Kedua "hex" terpotong karena 4≥4, return menyatakan kebutuhan lebih besar; jangan mengaku sukses penuh.

7. OK, RANGE, SYNTAX, SYNTAX, SYNTAX. Huruf kapital bukan anggota alfabet yang ditetapkan.

8. d di 0..9, 999−d≥990. v integer nonnegatif, guard ekuivalen 10v+d≤999. Hasil operasi representable unsigned dan memenuhi batas.

9. Status ST_RANGE, name tetap old dan count tetap8; temp lokal boleh berubah tetapi out tidak.

10. Missing separator, empty name, huruf kapital, digit trailing, cap=0, terminator tepat akhir, copy cap=0, output NULL, embedded null sesuai kontrak string. Uji pointer sah/buffer sah; jangan sengaja memberi alamat arbitrer atau capacity palsu.
