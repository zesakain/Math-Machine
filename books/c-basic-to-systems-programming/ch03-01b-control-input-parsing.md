# Bab 3.1 B — Kendali alur, perulangan dan input tervalidasi

Program bukan hanya kumpulan ekspresi. Program perlu memilih langkah, mengulang pekerjaan, berhenti saat selesai, dan menjelaskan mengapa suatu input tidak dapat diterima.

## CSP03.05 — if/else, switch dan fallthrough

Statement adalah perintah dalam tata bahasa C. Compound statement atau blok memakai kurung kurawal dan dapat berisi deklarasi maupun statement lain. **Control flow** adalah alur perpindahan eksekusi dari satu bagian program ke bagian lain.

Struktur if memeriksa ekspresi scalar. Nol atau null berarti false; nilai lain true. Tulis blok eksplisit agar pembaca tidak menebak statement mana yang dikendalikan.

```c
if (temperature < 0) {
    mode = 1;
} else if (temperature < 30) {
    mode = 2;
} else {
    mode = 3;
}
```

Ini potongan ilustratif dengan variabel int yang telah dideklarasikan. Input −1 menghasilkan mode 1; 0 dan 29 mode 2; tepat 30 mode 3. "else if" merupakan if yang menjadi substatement dari else. Cabang pertama yang true dipilih, bukan semuanya.

Waspada *dangling else*: tanpa braces, else melekat pada if terdekat yang secara sintaks belum punya else, bukan menurut indentasi visual. Potongan:

```c
/* Tidak disarankan; else adalah milik if (b). */
if (a)
    if (b)
        x = 1;
    else
        x = 2;
```

Jika a=0, tidak ada assignment x. Jika a=1,b=0, x=2. Tulis braces untuk mengungkap struktur. Semicolon tunggal adalah null statement; `if (a);` sah tetapi mengendalikan statement kosong. Blok setelahnya tidak lagi tergantung a.

### Pemilihan multiple dengan switch

Switch memilih label berdasarkan nilai ekspresi integer (dengan integer promotions). Label case wajib integer constant expression dan tidak boleh mempunyai nilai duplikat setelah konversi ke promoted controlling type. Label default opsional dan maksimal satu dalam switch yang sama. Label bukan kondisi yang diperiksa berurutan seperti if/else.

Contoh potongan:

```c
switch (command) {
case 0:
    result = 10;
    break;
case 1:
case 2:
    result = 20;
    break;
default:
    result = -1;
    break;
}
```

Case 1 dan 2 berbagi statement yang sama. Jika tidak cocok dan default tidak ada, seluruh tubuh switch dilewati. Untuk range seperti usia 0..17, gunakan if dengan comparison, bukan case nonkonstan atau syntax range ekstensi apabila portabilitas C17 diinginkan.

*Fallthrough* berarti alur meneruskan statement berikutnya tanpa berhenti di label case lain. Tekankan bahwa break mengakhiri switch terdekat, bukan keluar dari fungsi.

```c
switch (level) {
case 2:
    flags |= 4u;
    /* sengaja fall through: tambah kemampuan dasar */
case 1:
    flags |= 1u;
    break;
default:
    break;
}
```

Jika flags awal 0 dan level=2, hasil 5. Jika level=1, hasil 1. Jika level lain hasil 0. C23 memiliki attribute [[fallthrough]]; pada C17 gunakan komentar atau struktur tanpa fallthrough yang tidak disengaja. Jangan mengasumsikan semua compiler mengenali pola komentar yang sama untuk warning.

Case adalah label, bukan blok lingkup sendiri. Dalam C17, label harus mendahului statement, bukan langsung deklarasi. Gunakan braces apabila butuh objek lokal:

```c
case 5: {
    int value = 12;
    result = value + 1;
    break;
}
```

Potongan ini hanya sah di dalam switch. Hindari deklarasi dengan initializer di awal switch sebelum case yang kemudian dilewati ketika kontrol melompat ke label; pembacaan objek otomatis yang belum diinisialisasi bermasalah. Badan switch bukan daftar fungsi yang dipanggil satu per satu.

## CSP03.06 — Loop, break, continue dan invariant

Loop ialah pengulangan. Tiga bentuk C: while, do-while, dan for. Pilih berdasarkan kapan kondisi harus diperiksa.

```c
/* tiga potongan ilustratif terpisah */
while (x > 0) {
    --x;
}
do {
    ++attempts;
} while (attempts < 3);

for (int i = 0; i < 4; ++i) {
    sum += i;
}
```

while dapat tidak menjalankan body sama sekali. do-while menjalankan body sebelum pemeriksaan kondisi, jadi minimal sekali jika alur masuk normal. for menjalankan inisialisasi sekali, memeriksa kondisi sebelum iterasi, lalu menjalankan increment/update setelah setiap iterasi normal atau continue. Ketika loop berakhir karena break, update berikutnya tidak dijalankan.

Jika sum awal 0, contoh for menghasilkan 6 (0+1+2+3). Variabel i yang dideklarasikan pada kepala for berlingkup dalam loop tersebut, bukan seluruh sisa fungsi.

**Invariant** berarti sesuatu yang tetap benar. Bukan berarti semua nilai tetap. Dalam loop penjumlahan array, setelah k elemen diproses:

```math
0\le k\le n,\qquad
S=\sum_{j=0}^{k-1}a_j .
```

Asumsi semua penjumlahan representable, dan a menunjuk array n elemen. Awalnya k=0, S=0 (jumlah kosong). Bila `k<n`, baca a[k] sah, tambahkan ke S, lalu naikkan k. Invarian benar untuk k+1. Pada kondisi gagal, k=n, maka S jumlah seluruh elemen. Ini membuktikan hasil, bukan hanya memprediksi jumlah iterasi.

Pembuktian terminasi menggunakan ukuran yang menurun: $n-k$ integer tidak negatif dan turun satu setiap iterasi. Jika user dapat memberikan n besar, invariants tidak otomatis membatasi waktu yang diterima oleh produk; kontrak kinerja terpisah.

Hindari off-by-one: untuk array dengan n elemen, indeks valid 0..n−1. Bentuk `i < n` bekerja juga saat n=0; `i <= n-1` salah jika n unsigned dan n=0 karena n−1 membungkus. Bahkan `i <= n` membaca indeks one-past ketika digunakan untuk akses array.

Hitung turun size_t dengan aman:

```c
for (size_t i = n; i != 0; ) {
    --i;
    /* gunakan indeks i */
}
```

untuk n=3: 2,1,0; n=0: tidak berjalan. Bentuk `i >= 0` untuk unsigned selalu true, bukan penghentian yang berguna. Jangan memakai decrement yang membungkus sebagai pengendalian loop tanpa kontrak.

**Break** keluar dari loop atau switch terdekat. **Continue** mengakhiri iterasi sekarang dalam loop terdekat; untuk for, lanjut ke bagian expression-3 lalu kondisi; untuk while, ke kondisi; untuk do-while, ke pemeriksaan di bawah. Continue di dalam switch yang berada di dalam loop berlaku terhadap loop, bukan switch.

Contoh potongan:

```c
int acc = 0;
for (int i = 0; i < 6; ++i) {
    if (i == 4) break;
    if (i % 2 == 0) continue;
    acc += i;
}
```

acc=1+3=4. Ketika i=4, break mencegah iterasi berikutnya. Jika i=0,2, continue masih menjalankan increment for. Dalam while manual, continue sebelum update dapat membuat loop tak maju.

### Loop tak terbatas

`for (;;)` mempunyai kondisi yang dianggap true. Harus ada cara keluar melalui break, return, interupsi terdefinisi sistem, atau memang kontrak berjalan terus. Pada model C, beberapa loop tanpa efek teramati yang kondisinya bukan ekspresi konstanta boleh diasumsikan terminasi oleh implementasi (N1570/N3096 §6.8.5). Jangan mengandalkan polling objek biasa tanpa synchronization untuk menunggu perubahan thread. Konkurensi dan atomics dibahas kemudian.

## CSP03.07 — Nested loop, early return dan goto cleanup

Loop bersarang (*nested loop*) berarti body loop luar berisi loop lain. Setiap iterasi luar dapat menjalankan seluruh iterasi dalam.

Contoh mencari pasangan $i,j$ dalam kotak 3×4 yang memenuhi i+j=4:

```c
int count = 0;
for (int i = 0; i < 3; ++i) {
    for (int j = 0; j < 4; ++j) {
        if (i + j == 4) ++count;
    }
}
```

Dua pasangan memenuhi: (1,3) dan (2,2). Ada 12 loop-body dalam; jangan menyatakan selalu $n^2$ jika kedua rentang berbeda atau batas dalam bergantung i. Segitiga `j<i` memberi jumlah $0+1+\cdots+(n-1)=n(n-1)/2$, dengan risiko overflow apabila menghitung rumus di tipe kecil.

Break hanya keluar dari loop terdalam. Untuk pencarian satu hasil, *early return* dapat keluar dari fungsi ketika hasil ditemukan. Ini cocok jika seluruh kewajiban resource telah dipenuhi atau tidak ada resource yang harus dilepas.

Kontrak fungsi pencarian contoh: terima array, panjang n, key; hasil bool dan indeks melalui output parameter. Jika tidak ditemukan, false dan indeks lama dipertahankan.

```c
/* Potongan ilustratif; membutuhkan <stddef.h>, <stdbool.h>. */
static bool find_first(const int *a, size_t n, int key,
                       size_t *out)
{
    if (!out || (!a && n != 0)) return false;
    for (size_t i = 0; i < n; ++i) {
        if (a[i] == key) {
            *out = i;
            return true;
        }
    }
    return false;
}
```

Early return menggantikan flag ditemukan dan break ganda. Invarian sebelum setiap iterasi: tidak ada key di prefiks yang telah diperiksa; maka indeks yang ditemukan adalah yang pertama.

### Goto untuk cleanup

Goto melompat ke label dalam fungsi sama. Ia bukan loop abstrak tersendiri dan tidak dapat melompat ke fungsi lain. Pembatasan penting: tidak boleh melompat dari luar ke dalam scope identifier bertipe variably modified (misalnya VLA). Bahkan ketika grammar mengizinkan melompati initializer biasa, jangan membaca objek yang belum diinisialisasi.

C tidak punya destructor otomatis umum ketika meninggalkan blok. Resource yang diperoleh harus dipertanggungjawabkan pada semua jalur keluar. Salah satu pola yang dapat diaudit adalah satu blok cleanup.

Ilustrasi, belum fixture tes (memakai malloc/free yang dipelajari lebih dalam kemudian):

```c
#include <stdlib.h>
#include <stddef.h>
#include <stdbool.h>

static bool temporary_pair(size_t n, bool allowed)
{
    bool success = false;
    unsigned char *a = NULL;
    unsigned char *b = NULL;
    if (n == 0) goto cleanup;
    a = malloc(n);
    if (!a) goto cleanup;
    b = malloc(n);
    if (!b) goto cleanup;
    if (!allowed) goto cleanup;
    a[0] = 1;
    b[0] = a[0];
    success = b[0] == 1;
cleanup:
    free(b);
    free(a);
    return success;
}
```

free(NULL) sah no-op; inisialisasi kedua pointer null sebelum setiap lompatan. Jika alokasi kedua gagal, pertama dibersihkan. Jika semuanya berhasil tetapi kebijakan menolak penggunaan, dua resource dibebaskan. Jika sukses, keduanya juga dibebaskan karena fungsi tidak mengalihkan ownership (kepemilikan resource). Jangan menambahkan return di tengah yang melewati cleanup, atau free dua kali. Prinsip serupa untuk file, tetapi fclose(NULL) tidak mempunyai kontrak no-op seperti free(NULL), sehingga perlu guard.

## CSP03.08 — Input parsing, batas dan kontrak kesalahan

Parsing berarti menganalisis teks menjadi struktur atau nilai. Membaca byte dan memahami bilangan adalah dua langkah terpisah. Contoh menerima teks "42", mengubah menjadi int 42, tetapi "42abc" harus ditolak apabila kontrak hanya mengizinkan bilangan desimal utuh.

Hindari atoi untuk data yang harus tervalidasi: ia tidak memberikan pembeda andal antara "0" dan tidak ada konversi, dan konversi di luar representabilitas tidak mempunyai mekanisme error yang memadai. scanf dengan conversion integer juga perlu kehati-hatian: angka yang tidak muat pada objek target tidak dapat dianggap tertangani oleh pengujian return count saja. Gunakan strtol pada string terminasi null yang sah, dengan end pointer dan errno.

strtol (string to long):

- Menerima whitespace awal dan tanda opsional.
- Dengan base=10, membaca desimal, berhenti pada karakter pertama yang tak cocok.
- endptr menunjuk lokasi berhenti; jika tidak ada konversi, menunjuk awal.
- Bila hasil di luar rentang long, ia mengembalikan batas dan menyetel errno=ERANGE.
- Hasil LONG_MIN/MAX dapat juga legal, sehingga errno dan endptr harus diperiksa.
- errno bukan otomatis nol setelah fungsi sukses; set nol sebelum panggilan untuk pemeriksaan ERANGE.

Locale dapat mengubah bentuk input yang diterima. Untuk protokol kecil, nyatakan grammar yang diizinkan dan periksa sendiri. Contoh menerima satu tanda opsional kemudian minimal satu digit C execution character set ('0'..'9'), tanpa spasi atau akhiran; tidak mengklaim kode byte ASCII tertentu. Bilangan ditolak jika di luar int. Fungsi lengkap:

<!-- c17-test: strict-decimal-parser -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <errno.h>
#include <limits.h>
#include <stddef.h>

static bool parse_int_decimal(const char *s, int *out)
{
    if (!s || !out) return false;
    const char *p = s;
    if (*p == '+' || *p == '-') ++p;
    if (*p == '\0') return false;
    while (*p >= '0' && *p <= '9') ++p;
    if (*p != '\0') return false;

    char *end = NULL;
    errno = 0;
    long v = strtol(s, &end, 10);
    if (end == s || *end != '\0' || errno == ERANGE)
        return false;
    if (v < INT_MIN || v > INT_MAX) return false;
    *out = (int)v;
    return true;
}

static unsigned sum_odd_before_four(void)
{
    unsigned acc = 0;
    for (unsigned i = 0; i < 6u; ++i) {
        if (i == 4u) break;
        if (i % 2u == 0u) continue;
        acc += i;
    }
    return acc;
}

int main(void)
{
    int x = 18;
    bool ok = parse_int_decimal("+0042", &x);
    assert(ok && x == 42);
    ok = parse_int_decimal("-0", &x);
    assert(ok && x == 0);
    ok = parse_int_decimal("-17", &x);
    assert(ok && x == -17);
    ok = parse_int_decimal(" 9", &x);
    assert(!ok && x == -17);
    ok = parse_int_decimal("12x", &x);
    assert(!ok && x == -17);
    ok = parse_int_decimal("+", &x);
    assert(!ok && x == -17);
    ok = parse_int_decimal("", &x);
    assert(!ok && x == -17);
    ok = parse_int_decimal(NULL, &x);
    assert(!ok && x == -17);
    ok = parse_int_decimal("0", NULL);
    assert(!ok);
    /* more decimal digits than any value bit in long */
    char huge[sizeof(long) * CHAR_BIT + 2];
    for (size_t i = 0; i + 1 < sizeof huge; ++i)
        huge[i] = '9';
    huge[sizeof huge - 1] = '\0';
    ok = parse_int_decimal(huge, &x);
    assert(!ok && x == -17);
    unsigned result = sum_odd_before_four();
    assert(result == 4u);
    return 0;
}
```

Ukuran huge dibangun dari bound representasi long, bukan asumsi long 64 bit. Test fixture tidak bergantung masukan interaktif. Parser punya precondition: s null atau menunjuk string terminasi null yang valid; fungsi tidak dapat menguji alamat arbitrer agar menjadi string yang aman.

### Membaca baris terbatas

fgets(buf,n,stream) memerlukan buffer valid minimal n byte dan n positif sesuai kontrak; gunakan n≥2 untuk pembacaan yang bermakna. Fungsi membaca maksimum n−1 karakter dan menambahkan null terminator pada sukses. Newline, bila terbaca, dipertahankan. Jika EOF sebelum karakter apa pun atau terjadi error, hasil null, jangan parse buffer sebagai baris baru.

Apabila newline tidak muncul dalam buffer sukses, bisa berarti baris sangat panjang atau baris final yang tidak diakhiri newline. Kebijakan harus membedakan: baca karakter berikutnya, terima bila EOF normal atau newline (jika kontrak panjang pas), tolak dan buang sisa baris jika ada karakter tambahan. Sebagai alternatif untuk data yang dapat mengandung byte NUL, gunakan pembaca berbasis fgetc yang menangani karakter satu per satu, karena strlen tidak mencerminkan panjang data yang memuat NUL.

Pada fgetc, simpan hasil dalam int, bukan char; perlu membedakan EOF dari nilai unsigned char yang dikonversi ke int menurut kontrak pustaka. Pada platform di mana int tidak dapat mewakili semua unsigned char, perbedaan representasi bisa memerlukan pemeriksaan indicator stream; jangan memakai trik pemeriksaan EOF semata sebagai validasi format biner universal. Pada stream teks biasa, cek ferror dan feof pada hasil EOF, jangan loop tanpa kemajuan.

Pisahkan kondisi normal, data rusak, data terlalu panjang, dan error I/O. Untuk program yang menggunakan exit status, nilai EXIT_SUCCESS/EXIT_FAILURE dari stdlib.h mengungkap kategori sukses/gagal portable; jangan menjanjikan makna numerik semua exit code lintas OS.

### Kredit sumber

K33 [Modern C, Third Edition preview Ch3](https://livebook.manning.com/book/modern-c-third-edition/chapter-3/8), pembuka actual dan pengantar §3.1; heading §§3.2–3.3 serta Ch7/19/8.5 adalah penunjuk cakupan, bukan klaim membaca seluruh teks penuh. K23 [WG14 N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf) §§6.8.2–.6 actual, §7.23.7.1–.2, §7.24.1.7 actual, khususnya case/default, jump, loop, strtol dan EOF. Tambahan [N1570 C11 draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf), §§6.8, 7.21.7, 7.22.1.4 untuk subset C17. Semua contoh/fixture dan validasi grammar merupakan karya asli. Kode fixture belum dinyatakan berhasil pada GCC/Clang sampai hasil CI diterima.

## Latihan bertahap

1. if cond=−5, cabang mana?
2. if cond=0 dan ada else?
3. if pertama salah, else if kedua benar, else terakhir?
4. `if (n); { x=2; }` dengan n=0. x?
5. Tanpa braces, else melekat pada if mana?
6. Bolehkah `switch` mengendalikan ekspresi double langsung?
7. Bolehkah case menggunakan variabel int runtime?
8. Tidak ada case cocok/default. Body switch dijalankan?
9. Case 3 menyetel x=1 tanpa break, case 4 menambah 2 lalu break. Input 3?
10. Mengapa braces di case berguna?
11. while awal kondisi false. Iterasi?
12. do-while awal kondisi false setelah body. Iterasi?
13. `for (int i=0; i<5; ++i)`. Nilai i yang diproses?
14. `for (int i=0; i<5; ++i)` dengan continue di i=1. Apakah increment terjadi?
15. `for (int i=0; i<5; ++i)` dengan break pada i=2. Iterasi sesudahnya?
16. Jika sum=0 lalu menjumlah i dari 0..4, hasil?
17. Loop unsigned indeks dari i=n; i!=0; --i sebagai update, mengakses i-1 di body. Untuk n=3, indeks?
18. Mengapa `i>=0` selalu true untuk unsigned?
19. Invarian pencarian first occurrence sebelum iterasi i?
20. Ukuran terminasi untuk indeks i yang naik dari 0 menuju n?
21. Nested 4×5, jumlah iterasi body terdalam?
22. Nested for i=0..3, j=0..i-1. Iterasi total?
23. Break pada loop dalam. Loop luar ikut selesai?
24. Continue di switch di dalam loop. Apa target?
25. Early return setelah menemukan indeks. Apa manfaat?
26. Early return ketika file masih dibuka. Risiko?
27. Goto dapat melompat label di fungsi lain?
28. Goto ke scope VLA dari luar diperbolehkan?
29. Mengapa pointer resource diinisialisasi NULL sebelum goto cleanup?
30. Apakah fclose(NULL) sama dengan free(NULL)?
31. Parser strict menerima `+3`?
32. Parser strict menerima `-0`?
33. Parser strict menerima ` 3`?
34. Parser strict menerima `3.0`?
35. Parser strict menerima `0012`?
36. strtol menerima awalan digit pada `12abc`. Mengapa parser menolak?
37. strtol return LONG_MAX. Pasti overflow?
38. fgets sukses tanpa newline. Pasti input terlalu panjang?
39. Fungsi fgets gagal dan mengembalikan null. Boleh memakai isi buffer sebagai baris terbaru?
40. Mengapa simpan hasil fgetc ke int?

## Evaluasi mandiri

1. Buat if/else untuk status x: negatif=0, 0..9=1, mulai10=2; uji −1,0,9,10.
2. Switch code 0: x=2 lalu break; case1:x=3 tanpa break; case2:x+=4 lalu break; default x=9. x awal0. Input 0,1,2,9?
3. Dengan for i=0..7, break saat i==6 dan continue saat i genap, jumlah i yang ditambahkan?
4. Buktikan loop menghitung jumlah n elemen dengan k, S. Syarat apa selain invarian?
5. Nested i=0..4, j=0..i−1, jika j=1 break, berapa body masuk dan berapa aksi setelah pemeriksaan break?
6. Jelaskan semua jalur cleanup temporary_pair ketika n=0, alokasi pertama gagal, alokasi kedua gagal, allowed false, dan sukses.
7. Perbaiki pola `while(n>0){ if(skip) continue; --n; }` agar terminasi tetap maju ketika skip terus true.
8. Parser strict: `-08`, `+`, `12 `, `000`, `++1`. Hasil?
9. Diberi string angka tepat INT_MAX dan satu string lebih besar. Jelaskan pemeriksaan yang membedakan keduanya bahkan jika long lebih lebar.
10. Buffer fgets ukuran5, line berisi empat karakter lalu newline; hasil awal tanpa newline. Kenapa tidak langsung reject dan bagaimana protokol memperbaiki?

## Pembahasan latihan

1. Cabang if; nonzero true.

2. Else dijalankan.

3. Hanya cabang kedua dijalankan.

4. 2. If mengendalikan null statement; blok selalu berjalan.

5. If terdekat yang belum mempunyai else dan legal secara grammar.

6. Tidak; controlling expression harus integer.

7. Tidak; label perlu integer constant expression.

8. Tidak.

9. x=3; alur jatuh ke case4.

10. Membuat blok statement dengan scope lokal; C17 label tidak langsung mengawali deklarasi.

11. 0.

12. 1 dari entri normal.

13. 0,1,2,3,4.

14. Ya.

15. Tidak; expression-3 untuk putaran yang break tidak dievaluasi.

16. 10.

17. 2,1,0.

18. Tak ada representasi negatif pada tipe unsigned.

19. Tidak ada key di indeks kurang dari i yang sudah diperiksa.

20. n−i menurun satu hingga 0, dengan invarian $i\le n$.

21. 20 tanpa break/continue yang memotong.

22. 0+1+2+3=6.

23. Tidak otomatis; hanya struktur switch/loop terdalam.

24. Loop yang membungkus switch; switch bukan target continue.

25. Keluar fungsi segera; tidak perlu break dua tingkat/flag tambahan.

26. Resource bocor jika kontrak mengharuskan menutupnya sebelum return.

27. Tidak.

28. Tidak; constraint C.

29. Agar seluruh jalur cleanup punya nilai diketahui; free(NULL) no-op.

30. Tidak; fclose memerlukan stream valid. Guard sebelum menutup.

31. Ya, nilai3.

32. Ya, nilai0.

33. Tidak; grammar menolak whitespace.

34. Tidak; titik bukan digit.

35. Ya, basis10, nilai12.

36. Akhiran tidak habis; endptr harus menunjuk null terminator, dan validasi grammar menolak a.

37. Tidak; hasil bisa tepat batas. Cek errno yang disetel nol sebelum panggilan.

38. Tidak; EOF akhir baris tanpa newline juga mungkin. Cek karakter lanjutan/kebijakan.

39. Tidak. EOF/no chars atau error; periksa indicator.

40. Kontrak mengembalikan int untuk byte/EOF; char dapat kehilangan pembedaan atau mengubah nilai.

## Pembahasan evaluasi

1. `if (x<0) r=0; else if (x<10) r=1; else r=2;` gunakan braces. Hasil 0,1,1,2.

2. 2,7,4,9. Case1 fallthrough; case2 langsung memakai x awal.

3. 1+3+5=9. i6 break.

4. S sum prefix, k=0 dan S=0; setiap `k<n` baca a[k] sah dan tambah representable, k naik. Berhenti k=n dengan n−k menurun. Perlu array sah, aritmetika muat, tidak ada mutasi eksternal yang melanggar model.

5. Per i=0,1,2,3,4 masuk 0,1,2,2,2 total7; aksi 0,1,1,1,1 total4.

6. n0/alloc1 fail: pointer null dibebaskan no-op. alloc2 fail: b null,a dilepas. allowed false: dua resource dilepas. Sukses: dua dilepas karena temporary, return true.

7. Kurangi n sebelum continue atau buat update pada for: `for (; n>0; --n) { if(skip) continue; ... }`. Pilih sesuai posisi indeks yang dibutuhkan.

8. −8, invalid, invalid, 0, invalid. Basis10 dan satu tanda opsional.

9. Grammar valid; strtol parse dan ERANGE jika di luar long. Jika long cukup lebar, bandingkan v dengan INT_MAX sebelum cast. INT_MAX legal, yang lebih besar invalid.

10. fgets memuat 4 karakter + terminator. Baca karakter tambahan; jika newline, baris panjang pas; EOF normal dapat diterima jika kebijakan membolehkan. Jika data lain, tolak overlength dan buang sisa; ferror berarti error I/O.
