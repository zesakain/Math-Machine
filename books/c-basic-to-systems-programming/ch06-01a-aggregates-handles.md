# Bab 6.1 A — Agregat, varian dan batas antarmuka

Program besar membutuhkan kelompok nilai yang mempunyai makna bersama. C menyediakan struct untuk menggabungkan anggota, union untuk pilihan representasi, function pointer untuk perilaku yang dapat dipilih, dan tipe tidak lengkap untuk menyembunyikan implementasi.

## CSP06.01 — Struct dan layout kontrak

Struct, singkatan *structure*, menggabungkan beberapa anggota bernama dalam satu tipe. Setiap anggota mempunyai tipe dan nilai sendiri.

```c
struct Point {
    int x;
    int y;
};

struct Point p = {.x = 3, .y = 4};
```

Ini potongan deklarasi. Tag Point berada pada name space tag; untuk menyatakan tipe, tulis struct Point atau gunakan typedef yang sesuai. Designated initializer (inisialisasi bernama) menetapkan anggota secara eksplisit. Anggota yang tidak disebut dalam initializer agregat yang sah diinisialisasi implisit sesuai aturan tipe, bukan dibiarkan acak.

Operator titik memilih anggota dari objek struct. Operator panah -> memilih anggota melalui pointer valid ke struct. Misal p.x bernilai 3; jika q=&p, q->x juga 3. Ekspresi tersebut ekuivalen dengan (*q).x pada pointer yang valid.

Penugasan struct menyalin nilai anggota. Jika struct mempunyai anggota array, penugasan seluruh struct mencakup nilai elemen array. Jika anggota pointer, penugasan hanya menyalin nilai pointer, bukan memperbanyak objek yang dirujuk. Ini disebut *shallow copy* atau salinan dangkal. Jika struct memegang resource milik sendiri, copy biasa dapat membuat dua representasi kepemilikan yang bertabrakan. Definisikan copy/deep copy atau larang penyalinan pada tingkat API.

Layout adalah penempatan anggota dan padding dalam penyimpanan. Anggota non-bit-field mengikuti urutan deklarasi dan tidak ada padding sebelum anggota pertama. Tetapi padding antaranggota atau setelah anggota terakhir diperbolehkan. Alignment setiap anggota sesuai tipe. Ukuran struct tidak wajib sama dengan jumlah sizeof semua anggota.

Contoh hipotetis ABI: char ukuran/align 1; int ukuran/align 4; struct { char flag; int amount; } memakai offset 0 dan 4, ukuran 8 bila penempatan minimum. Ini ilustrasi, bukan jaminan semua implementasi. Ukur sizeof dan offsetof anggota pada implementasi. Offset bit-field tidak bisa diperoleh seperti anggota biasa.

Kontrak layout lintas bahasa atau binary interface memerlukan kesepakatan ABI, ukuran, alignment, calling convention, urutan byte dan versi. Standar C saja tidak menetapkan semua itu. Simpan data ke format eksternal dengan aturan encoding anggota, bukan menulis seluruh struct mentah dan berharap portabel.

Memberi struct sebagai argumen fungsi menyalin nilai (semantik by value). Compiler boleh menerapkan ABI efisien tetapi perilaku logis tetap sesuai kontrak. Bila fungsi harus mengubah objek asli, terima pointer valid ke struct.

## CSP06.02 — Union, tag dan variant manual

Union berarti gabungan: beberapa anggota menggunakan penyimpanan yang tumpang tindih. Ukuran union cukup untuk anggota terbesar dan dapat mencakup padding. Berbeda dengan struct, union menyimpan nilai salah satu anggota pada satu waktu dalam pola pemakaian variant.

Variant adalah pilihan beberapa bentuk data. C dapat membangun *tagged union*, yakni union yang didampingi tag diskriminan (penanda) untuk memberitahu anggota mana yang sedang digunakan.

```c
enum Kind { KIND_EMPTY, KIND_COUNT, KIND_RATIO };

struct Item {
    enum Kind kind;
    union {
        int count;
        double ratio;
    } payload;
};
```

Ini potongan deklarasi. Invarian:
- KIND_EMPTY tidak memiliki payload yang perlu dibaca.
- KIND_COUNT menyatakan payload.count telah diinisialisasi dan boleh diakses.
- KIND_RATIO menyatakan payload.ratio telah diinisialisasi dan boleh diakses.

Pemanggil tidak boleh membaca anggota hanya karena secara sintaks tersedia. Periksa tag terlebih dahulu. Penugasan payload baru dan tag perlu dilakukan menurut kontrak sehingga objek dikembalikan dalam keadaan valid. Jika ada thread lain yang mengakses, urutan ini saja belum cukup untuk sinkronisasi; concurrency memerlukan mekanisme tambahan.

Contoh fungsi pembaca Count dengan keluaran melalui pointer dan status bool:

```c
#include <stdbool.h>
#include <stddef.h>

static bool item_count(const struct Item *x, int *out)
{
    if (x == NULL || out == NULL || x->kind != KIND_COUNT) {
        return false;
    }
    *out = x->payload.count;
    return true;
}
```

Ini potongan yang memerlukan definisi struct Item di atas, dan prasyarat pointer bukan null menunjuk objek hidup sah. Bila salah tag, keluaran tidak dimodifikasi. Null check bukan pemeriksaan semua invalid pointer.

C memiliki aturan tambahan mengenai type punning union dan common initial sequence struct, sudah dibahas pada CSP05.08. Penggunaan variant tag di sini sengaja memilih anggota aktif, bukan bergantung interpretasi ulang bit platform. Union tidak meningkatkan jumlah bytes untuk semua nilai sekaligus; menulis anggota baru dapat menimpa bagian representasi anggota lama.

Apabila pilihan payload mengandung pointer owner ke resource, mengganti tag tanpa melepas resource lama dapat menyebabkan kebocoran. Jika payload berganti, lifecycle variant harus menentukan kapan cleanup anggota lama dilakukan. Tag perlu mewakili keadaan ownership, bukan hanya penampilan data.

## CSP06.03 — Enum, bit-field dan portabilitas

Enum, singkatan *enumeration*, memberi nama integer constant untuk pilihan yang bermakna. Pada C17:

```c
enum State {
    STATE_IDLE,
    STATE_BUSY = 5,
    STATE_DONE
};
```

Nilai enumerator: idle 0, busy 5, done 6. Enumerator yang tidak memiliki penetapan eksplisit melanjutkan nilai sebelumnya ditambah satu, atau nol jika pertama.

Dalam C17, enumerator merupakan int constant dan nilainya harus dapat direpresentasikan oleh int. Akan tetapi tipe objek enum memiliki tipe integer kompatibel pilihan implementasi. Jangan menganggap sizeof(enum State) selalu sizeof(int) hanya karena enumerator bertipe int. C23 menambahkan kemampuan enum fixed underlying type dan aturan enumerator yang lebih luas, dibahas pada sumber N3096 §6.7.2.2; kode pemula di sini tetap C17.

Enum bukan pilihan yang otomatis divalidasi pada runtime. Masukan luar dapat membawa angka yang bukan label yang dimaksud. Validasi sebelum menginterpretasikan nilai; switch sebaiknya mempunyai penanganan default bila domain eksternal tidak dijamin.

Bit-field memungkinkan anggota struct memakai sejumlah bit tertentu. Contoh:

```c
struct Flags {
    unsigned enabled : 1;
    unsigned mode : 3;
};
```

Enabled mempunyai rentang 0–1 dan mode 0–7. Pilih tipe dengan signedness eksplisit. Signedness bit-field bertipe int polos implementation-defined. Alokasi arah bit dalam storage unit, boundary, ukuran unit dan alignment bergantung implementasi.

Bit-field tidak mempunyai alamat biasa dengan unary &: tidak bisa mengambil pointer ke bit-field. Lebar nol pada bit-field tanpa nama memaksa bit-field berikutnya tidak berbagi unit penyimpanan dengan yang sebelumnya, sesuai aturan. Bit-field tanpa nama dapat mengisi ruang.

Contoh field flag internal berguna untuk menamai bit, tetapi jangan menyalin object representation ke file atau protokol dan menganggap layout bit-field pasti sama lintas compiler. Untuk format bit eksplisit, gunakan shift/mask pada tipe unsigned yang lebar dan range-nya diketahui, lalu tulis byte sesuai format.

Misalkan satu byte format logis memiliki enable pada bit 0 dan mode pada posisi 1–3. Dengan input mode telah divalidasi 0–7 dan enable 0–1:

```c
unsigned packed = (mode << 1) | enable;
unsigned decoded_mode = (packed >> 1) & 7u;
unsigned decoded_enable = packed & 1u;
```

Potongan ilustratif ini mengasumsikan mode dan enable bertipe unsigned. Hasil paling besar 15, terwakili oleh unsigned C. Mask 7 mengambil tiga bit rendah. Tidak bergantung pada urutan bit-field struct. Bila menyimpan ke byte dalam format eksternal, pastikan asumsi delapan bit/unit sesuai target; unsigned char C dapat lebih lebar.

## CSP06.04 — Function pointer dan callback

Function pointer adalah pointer yang merujuk fungsi sesuai tipe fungsi. Berbeda dari pointer objek, ia tidak merujuk penyimpanan nilai int/struct biasa.

```c
static int add_small(int x, int y)
{
    return x + y; /* precondition: sum is representable */
}

int (*op)(int, int) = add_small;
```

Deklarator op dibaca: pointer ke fungsi dengan dua parameter int dan nilai balik int. Pemanggilan op(2,3) memberi lima. Nama fungsi biasanya dikonversi ke function pointer; unary & fungsi juga sah.

Typedef dapat menyederhanakan deklarasi:

```c
typedef int (*BinaryOp)(int, int);
BinaryOp operation = add_small;
```

Callback berarti fungsi yang disediakan pemanggil untuk kemudian dipanggil oleh penerima API. Fungsi pengunjung dapat menerima nilai dan pointer konteks.

```c
typedef bool (*VisitFn)(int value, void *ctx);
```

Kontrak callback mencakup tipe, kapan dipanggil, makna status return, lifetime ctx, dan aturan mutasi. Void pointer dapat dipakai untuk menunjuk objek konteks yang tipenya disepakati; callback mengonversinya kembali ke tipe objek benar. Jangan memakai void pointer sebagai penyimpanan function pointer portabel: C menjamin round-trip void pointer untuk pointer objek, bukan umum untuk pointer fungsi.

Konversi antar tipe function pointer dan kembali memang diperbolehkan sesuai standar, tetapi memanggil fungsi melalui tipe pointer fungsi yang tidak kompatibel merupakan UB. Casting tidak mengubah calling convention atau jumlah parameter fungsi nyata. Pilih adapter bertipe benar.

Jika callback boleh mengubah koleksi yang sedang ditelusuri, iterator bisa invalid. Kontrak harus menentukan bahwa callback tidak boleh memodifikasi/membebaskan koleksi, atau traversal harus dirancang untuk perubahan tersebut. *Reentrancy* berarti fungsi dipanggil kembali sebelum pemanggilan sebelumnya selesai; jangan menjanjikan reentrancy bila state global atau resource sedang dalam keadaan sementara.

## CSP06.05 — Opaque type, API handle dan ownership

Opaque berarti tidak tembus pandang. Tipe opaque menyembunyikan definisi detail struktur dari klien, sementara pointer ke tipe itu dapat dipakai melalui fungsi yang terdokumentasi.

Contoh header ilustratif:

```c
#ifndef COUNTER_H
#define COUNTER_H

#include <stdbool.h>

typedef struct Counter Counter;

Counter *counter_create(void);
void counter_destroy(Counter *c);
bool counter_increment(Counter *c);
unsigned counter_value(const Counter *c);

#endif
```

Klien mengetahui nama Counter, tetapi definisi struct Counter belum lengkap di header. Ia tidak dapat membuat Counter sebagai objek by-value dengan ukuran yang belum diketahui, menghitung sizeof Counter, atau mengakses anggota langsung. Ia boleh menyimpan pointer Counter, membandingkannya menurut aturan pointer, atau memanggil fungsi.

File implementasi memberi definisi sebenarnya:

```c
struct Counter {
    unsigned value;
};
```

Keuntungan: detail representation dapat berubah tanpa membuat kode klien yang mengikuti antarmuka bergantung pada nama anggota. Namun ini bukan jaminan kompatibilitas ABI seluruh versi: signature fungsi, konvensi panggilan, kontrak, dan pengelolaan alokasi masih harus konsisten.

Handle ialah nilai yang menandai resource melalui suatu API. Bisa berupa pointer opaque atau ID integer yang dikelola tabel. Hak untuk menggunakan handle tidak identik dengan ownership. Jika API mengembalikan pointer owner, dokumentasikan destroy yang tepat; jika ia hanya memberikan borrowed pointer, dokumentasikan lifetime dan larangan free. Klien tidak boleh mengakses resource setelah destroy, meski handle masih mempunyai bit lama.

Kode klien tidak dapat membuktikan validitas handle hanya dari bukan-null. Untuk pointer opaque, API juga membutuhkan prasyarat handle berasal dari create yang belum dihancurkan. Menambah fungsi validasi handle memerlukan strategi registrasi/identity yang sesuai; membaca object pointer dangling bukan validasi aman.

### Contoh uji C17 mandiri

Program di bawah memberi simulasi satu translation unit: deklarasi opaque tampil sebelum fungsi, lalu definisi implementasi. Dalam proyek sesungguhnya, letakkan deklarasi public di header dan definisi private di file .c. Test memeriksa callback, tagged union dan lifecycle objek; tidak mengklaim pengujian ABI lintas bahasa.

<!-- c17-test: csp06-variant-callback-handle -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <limits.h>
#include <stdlib.h>

typedef struct Counter Counter;

static Counter *counter_create(void);
static void counter_destroy(Counter *c);
static bool counter_increment(Counter *c);
static unsigned counter_value(const Counter *c);

struct Counter {
    unsigned value;
};

static Counter *counter_create(void)
{
    Counter *c = malloc(sizeof *c);
    if (c != NULL) {
        c->value = 0;
    }
    return c;
}

static void counter_destroy(Counter *c)
{
    free(c);
}

static bool counter_increment(Counter *c)
{
    if (c == NULL || c->value == UINT_MAX) {
        return false;
    }
    ++c->value;
    return true;
}

static unsigned counter_value(const Counter *c)
{
    assert(c != NULL);
    return c->value;
}

enum Kind { KIND_EMPTY, KIND_COUNT, KIND_RATIO };

struct Item {
    enum Kind kind;
    union {
        int count;
        double ratio;
    } payload;
};

static bool item_count(const struct Item *x, int *out)
{
    if (x == NULL || out == NULL || x->kind != KIND_COUNT) {
        return false;
    }
    *out = x->payload.count;
    return true;
}

typedef bool (*VisitFn)(int value, void *ctx);

static bool visit(const int *a, size_t n, VisitFn fn, void *ctx)
{
    if (fn == NULL || (n != 0 && a == NULL)) {
        return false;
    }
    for (size_t i = 0; i < n; ++i) {
        if (!fn(a[i], ctx)) {
            return false;
        }
    }
    return true;
}

static bool count_positive(int value, void *ctx)
{
    if (value > 0) {
        return counter_increment(ctx);
    }
    return true;
}

int main(void)
{
    struct Item item = {
        .kind = KIND_COUNT, .payload.count = 7
    };
    int out = -1;
    bool ok = item_count(&item, &out);
    assert(ok && out == 7);
    item.payload.ratio = 0.5;
    item.kind = KIND_RATIO;
    ok = item_count(&item, &out);
    assert(!ok && out == 7);

    Counter *c = counter_create();
    if (c == NULL) {
        return EXIT_FAILURE;
    }
    int values[] = {3, 0, -2, 7};
    ok = visit(values, sizeof values / sizeof values[0],
               count_positive, c);
    assert(ok && counter_value(c) == 2);
    counter_destroy(c);
    c = NULL;
    assert(c == NULL);
    return EXIT_SUCCESS;
}
```

Prasyarat visit: jika n>0, a merujuk n int valid dan callback tidak menginvalidasinya. Callback count_positive menerima ctx yang menunjuk Counter hidup. Ia menambah counter hanya untuk dua nilai positif. Pemeriksaan UINT_MAX menghindari wrap jika contract counter menghendaki gagal alih-alih membungkus. Callback false menghentikan traversal; perubahan yang telah terjadi tidak otomatis di-rollback, sehingga fungsi visit tidak mengklaim failure atomicity.

## Latihan bertahap

1. Apa beda struct dan array?
2. Apa nilai p.y pada Point p = {.x=3,.y=4}?
3. Apa arti designated initializer?
4. Jika q=&p, ekspresi apa memilih anggota x melalui q?
5. Apakah assignment seluruh struct menyalin anggota array menurut semantik nilai?
6. Apakah assignment struct yang memiliki pointer menyalin objek yang ditunjuk secara mendalam?
7. Mengapa shallow copy owner dapat bermasalah?
8. Apakah sebelum anggota pertama struct boleh terdapat padding tak bernama?
9. Apakah antara anggota boleh terdapat padding?
10. Apakah pengurutan anggota struct boleh diubah semaunya oleh compiler menurut model standar?
11. Apa fungsi offsetof?
12. Bolehkah mengambil offsetof pada bit-field biasa?
13. Apakah dump struct mentah format file portabel?
14. Apa beda union dan struct dari penyimpanan anggotanya?
15. Apakah sizeof union minimal cukup untuk anggota terbesar?
16. Apa fungsi tag dalam tagged union?
17. Jika kind=KIND_COUNT, anggota mana sah menurut kontrak Item?
18. Jika kind=KIND_RATIO, apakah item_count seharusnya membaca count?
19. Jika item_count gagal karena tag, apa kontrak out pada contoh?
20. Mengapa mengganti tag pada variant owner tanpa cleanup dapat bocor?
21. Pada enum {A,B=4,C}, apa nilai A,B,C?
22. Apakah enum C17 menjadikan sizeof objek enum selalu sizeof(int)?
23. Apakah enumerator C17 boleh bernilai di luar representasi int menurut standar?
24. Apakah nilai numerik eksternal otomatis divalidasi sebagai salah satu label enum?
25. Berapa nilai maksimum unsigned bit-field lebar 3?
26. Apakah signedness bit-field int polos selalu signed?
27. Apakah unary & boleh ke bit-field?
28. Mengapa bit-field kurang cocok untuk format kabel portabel?
29. Untuk enable=1, mode=5, berapa packed dengan bit 0 enable dan bit 1–3 mode?
30. Dekode packed=10 menjadi enable dan mode.
31. Apa tipe int (*op)(int,int)?
32. Apakah cast function pointer ke tipe lain mengubah signature fungsi nyata?
33. Apa fungsi callback?
34. Apa peran ctx pada callback generic dengan void pointer?
35. Apakah void pointer standar C selalu dapat menyimpan pointer fungsi secara portabel?
36. Jika callback membebaskan array yang sedang diiterasi, apa risiko?
37. Apa arti tipe opaque?
38. Apakah klien dengan hanya deklarasi struct Counter; dapat menghitung sizeof(struct Counter)?
39. Apa beda handle owner dan handle borrower?
40. Apakah handle pointer bukan null cukup membuktikan resource masih hidup?

## Pembahasan latihan

**1.** Struct menggabungkan anggota bernama yang dapat berbeda tipe; array berisi elemen bertipe sama dan diindeks.

**2.** 4.

**3.** Inisialisasi yang menamai tujuan anggota/elemen, bukan hanya posisi.

**4.** q->x, ekuivalen dengan (*q).x.

**5.** Ya, nilai elemen anggota array ikut tersalin saat struct diberikan nilai.

**6.** Tidak, hanya nilai pointer.

**7.** Dua salinan dapat menganggap dirinya owner resource sama, berisiko double free atau lifetime rancu.

**8.** Tidak untuk awal struct menurut aturan layout.

**9.** Ya.

**10.** Tidak. Alamat anggota non-bit-field naik mengikuti deklarasi.

**11.** Menghasilkan offset byte anggota struct yang sah menurut implementasi.

**12.** Tidak, bit-field tidak memiliki alamat anggota biasa yang dapat diambil.

**13.** Tidak, padding, alignment, endianness dan representasi dapat berbeda.

**14.** Struct menyediakan penyimpanan anggota bersama; union menggunakan penyimpanan tumpang tindih untuk alternatif anggota.

**15.** Ya, bisa lebih besar karena padding/alignment.

**16.** Menyatakan anggota alternatif mana yang berlaku menurut kontrak.

**17.** Payload.count.

**18.** Tidak. Harus menolak atau menangani sesuai tipe aktif.

**19.** Tidak berubah jika fungsi mengembalikan false sebelum penulisan.

**20.** Resource milik payload lama bisa kehilangan referensi owner tanpa dilepas.

**21.** 0,4,5.

**22.** Tidak, tipe integer kompatibel bagi objek enum dipilih implementasi.

**23.** Tidak dalam aturan C17, berbeda dengan ekstensi atau C23.

**24.** Tidak. Perlu validasi domain input sendiri.

**25.** $2^3-1=7$.

**26.** Tidak, implementation-defined.

**27.** Tidak.

**28.** Arah penyusunan bit, unit penyimpanan dan layout bergantung implementasi.

**29.** $5\cdot2+1=11$.

**30.** Enable 0, mode 5.

**31.** Pointer ke fungsi dua parameter int dengan hasil int.

**32.** Tidak, memanggil melalui tipe tidak kompatibel menyebabkan UB.

**33.** Memberikan perilaku yang akan dipanggil penerima API sesuai kontrak.

**34.** Membawa pointer konteks objek untuk state callback yang tipenya diketahui implementasi callback.

**35.** Tidak dijamin standar untuk function pointer.

**36.** Iterator atau pointer dapat dangling; akses berikutnya tidak valid.

**37.** Detail definisi tipe tidak diekspos ke klien melalui deklarasi incomplete.

**38.** Tidak, tipe belum lengkap.

**39.** Owner bertanggung jawab menutup/menghancurkan resource, borrower hanya menggunakan dalam lifetime sah.

**40.** Tidak, handle bisa dangling atau melanggar kontrak asal.

## Evaluasi mandiri

Empat poin tiap soal, target 32 dari 40.

1. Jelaskan layout struct {char a; int b; char c;} pada ABI hipotetis char 1/1 dan int 4/4 dengan penempatan minimal. Apakah layout tersebut universal?
2. Struct mempunyai int *data yang merupakan pointer owner. Apa yang terjadi jika struct disalin dengan assignment? Rancang prinsip kontrak aman.
3. Jelaskan invarian tagged union Item serta perubahan Count ke Ratio. Apa yang harus dilakukan jika Count sebenarnya menyimpan resource owner?
4. Enum C17 {MODE_A=2,MODE_B,MODE_C=9}. Hitung nilai, lalu jelaskan mengapa ukuran enum tidak boleh dijadikan format serialisasi universal.
5. Rancang packed flags dengan bit 0 status, bit 1–3 mode, bit 4–5 level. Input 1,3,2. Hitung packed; beri cara decode.
6. Jelaskan bagaimana callback menerima konteks yang menunjuk Counter, termasuk lifetime.
7. Mengapa ketidakcocokan tipe function pointer tidak dapat diperbaiki hanya dengan cast?
8. Bedakan declare incomplete struct dan define struct. Apa yang klien opaque Counter dapat dan tidak dapat lakukan?
9. Program uji menjalankan visit pada array 3,0,-2,7. Jelaskan nilai Counter dan mengapa tidak overflow.
10. Jika callback false menghentikan visit setelah beberapa elemen, apakah visit failure-atomic? Jelaskan kontrak alternatif yang diperlukan.

## Pembahasan evaluasi

**1.** A di offset 0, padding 1–3, b offset 4–7, c offset 8, trailing padding 9–11; total 12 pada asumsi model. C standar tidak menjamin ukuran/alignment int, atau semua pilihan padding ABI. Ukur implementasi dan jangan menggunakan model sebagai format file universal.

**2.** Assignment menyalin nilai data pointer. Keduanya menunjuk alokasi sama, tetapi tidak otomatis memperoleh dua alokasi terpisah. Ini berisiko double free jika dua salinan dianggap owner. Tetapkan API yang tidak mengizinkan copy owner biasa, atau fungsi clone yang mengalokasikan resource baru, atau transfer eksplisit yang membuat sumber kosong.

**3.** Count berarti hanya payload.count yang dapat dibaca menurut variant. Untuk Ratio, simpan nilai ratio lalu nyatakan tag Ratio sebelum keluar dari operasi. Jika payload lama memegang resource owner, bersihkan resource sesuai kontrak sebelum meninggalkan alternatif itu, atau siapkan resource baru terlebih dahulu untuk failure atomicity. Perubahan antar-thread perlu sinkronisasi terpisah.

**4.** 2,3,9. Tipe enum kompatibel dengan tipe integer yang dipilih implementasi pada C17; ukuran, alignment, representasi dan byte order tidak universal. Serialize nilai menggunakan format dengan lebar dan encoding yang ditetapkan serta validasi range.

**5.** Packed $=1+(3\cdot2)+(2\cdot16)=39$. Decode status packed & 1u, mode (packed >> 1) & 7u, level (packed >> 4) & 3u. Seluruh input harus memenuhi rentang status 0–1, mode 0–7, level 0–3; gunakan unsigned.

**6.** Visit meneruskan void pointer ctx ke callback. Karena caller mengirim pointer ke Counter hidup, callback dapat mengonversi kembali melalui parameter counter_increment yang bertipe Counter pointer. Counter harus hidup selama panggilan dan aksesnya mengikuti kontrak, termasuk tidak menghancurkannya di tengah visit.

**7.** Cast mengubah tipe ekspresi pointer, bukan definisi fungsi nyata, parameter atau ABI. C mengharuskan kompatibilitas tipe saat dipanggil, jadi cast bukan jaminan validitas. Buat wrapper dengan signature yang benar dan konversi argumen secara sah.

**8.** Decl incomplete memberi identitas tag tanpa ukuran/member. Definisi memberikan daftar anggota dan menyelesaikan tipe. Klien boleh menyimpan Counter pointer, menerima/meneruskannya melalui API. Ia tidak boleh mengalokasikan objek Counter sendiri berdasarkan sizeof tipe incomplete atau membaca member yang tidak ia ketahui.

**9.** Dua nilai positif ialah 3 dan 7. Counter bermula 0, kemudian naik dua kali menjadi 2. Nilai jauh di bawah UINT_MAX; fungsi juga mengecek batas sebelum increment untuk kontrak umum.

**10.** Tidak. Callback sebelumnya dapat telah memodifikasi Counter sebelum callback berikutnya gagal. Visit mendokumentasikan penghentian traversal, bukan rollback state. Agar failure-atomic, diperlukan mekanisme transaksi atau state sementara yang dapat dibuang bila salah satu callback gagal, dan operasi eksternal harus memiliki kontrak kompensasi/commit yang sesuai.

## Kredit dan batas cakupan sumber

K23: WG14, [N3096 working draft C23](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), §6.5.2.2–3 (halaman cetak 74–76), §6.7.2.1–3 (102–109), §6.3.2.3 (49), §6.7.6.3, §6.2.6.1, §7.24.3. Draf C23 dibedakan dari default C17, terutama enum dan tipe fungsi.

K33: Jens Gustedt, *Modern C, Third Edition*, Manning, [panduan cakupan resmi](https://livebook.manning.com/learn/modern-c-third-edition) Ch6 §§6.2–6.4, Ch10 §10.1, Ch11 §§11.2,11.4, Ch12 §12.2; [pembuka actual Ch11](https://livebook.manning.com/book/modern-c-third-edition/chapter-11) dan [Ch12](https://livebook.manning.com/book/modern-c-third-edition/chapter-12). Tidak mengklaim isi lengkap seluruh buku karena akses dibatasi. Kode, pembahasan dan contoh API orisinal, dengan validasi runtime diserahkan ke CI.
