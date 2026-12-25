# Bab 5.1 B — Memori dinamis dan keamanan batas

Pointer bukan pemilik otomatis. Ketika program mengalokasikan penyimpanan, kita harus menentukan siapa yang bertanggung jawab membebaskannya, kapan alias menjadi tidak valid, dan berapa banyak byte yang tersedia.

## CSP05.06 — malloc/calloc/realloc/free dan ownership

Fungsi alokasi dari stdlib.h memberikan penyimpanan dinamis. Malloc meminta sejumlah byte, mengembalikan pointer ke penyimpanan jika berhasil atau pointer null jika gagal. Isi awal tidak ditentukan sehingga perlu diinisialisasi sebelum dibaca sebagai nilai.

Calloc menerima jumlah elemen dan ukuran tiap elemen, menginisialisasi semua bit penyimpanan menjadi nol. Ini tidak berarti semua tipe mempunyai representasi nilai nol berupa semua bit nol; jangan menyamakan dengan inisialisasi pointer null atau floating-point 0 secara portabel.

Free mengakhiri lifetime alokasi yang diberikan. Argumen berupa pointer awal dari fungsi alokasi yang cocok dan belum dibebaskan, atau null (tidak melakukan apa pun). Pointer ke elemen tengah bukan argumen free yang sah. Membebaskan dua kali alokasi yang sama merupakan UB.

Ownership (kepemilikan) adalah disiplin desain API, bukan fitur tipe pointer C otomatis. Pemilik diberi tanggung jawab melepaskan resource. Borrower (peminjam) boleh mengakses sesuai kontrak lifetime, tetapi tidak membebaskan tanpa transfer kepemilikan.

Contoh ilustratif:

```c
#include <stdlib.h>
int *p = malloc(4 * sizeof *p);
if (p != NULL) {
    for (size_t i = 0; i < 4; ++i) {
        p[i] = (int)i;
    }
    free(p);
    p = NULL;
}
```

Ini potongan di dalam fungsi, bukan unit kompilasi lengkap. Untuk jumlah dinamis, periksa overflow sebelum perkalian seperti di CSP05.09. Pemakaian sizeof *p menghitung ukuran tipe yang ditunjuk tanpa mengevaluasi p untuk tipe non-VLA ini.

Realloc dengan ukuran baru positif mencoba mengganti alokasi. Bila berhasil, lifetime objek lama berakhir dan hasil menunjuk objek baru; isi awal dipertahankan sampai ukuran minimum lama/baru. Bagian yang membesar tidak otomatis nol. Bila gagal, hasil null dan alokasi lama tetap valid, sehingga pemilik harus mempertahankan pointer lama.

Pola ilustratif setelah ukuran baru diperiksa positif dan sesuai:

```c
int *tmp = realloc(p, new_bytes);
if (tmp != NULL) {
    p = tmp;
    /* Perbarui kapasitas; inisialisasi elemen tambahan sebelum dibaca. */
}
```

Jangan langsung menulis p = realloc(p,new_bytes) ketika kegagalan harus dipulihkan karena hasil null dapat menimpa satu-satunya referensi pemilik. Bila sukses, jangan mengevaluasi pointer lama atau alias lama, termasuk membandingkannya untuk menebak apakah alamat berpindah. Objek lama tidak hidup lagi menurut kontrak, meskipun hasil tampak numerik sama. Buat ulang pointer interior dari pointer baru dan indeks yang disimpan sebelumnya.

Realloc dengan ptr null dan ukuran positif sepadan dengan malloc. Kebijakan kami menghindari ukuran nol untuk semua operasi alokasi: tangani ukuran nol eksplisit dengan kondisi sendiri. N3096 §7.24.3.7 menetapkan realloc terhadap pointer nonnull dengan size nol sebagai UB; C17 mempunyai aturan historis implementasi-defined/deprecated yang berbeda, sehingga pola portabel aman tidak menggunakan ukuran nol sebagai free implisit.

## CSP05.07 — Alignment, padding, object representation dan effective type

Alignment adalah syarat penjajaran alamat untuk objek tipe tertentu. C17 menyediakan _Alignof dan _Alignas (makro alignof/alignas tersedia pada stdalign.h). C23 menggunakan ejaan alignof dan alignas sebagai keyword.

Misalkan suatu ABI hipotetis memiliki char ukuran/alignment 1 byte dan int ukuran/alignment 4 byte. Struktur dengan anggota char lalu int dapat memerlukan 3 byte padding (pengisi) setelah char agar int mulai offset 4. Ukuran struktur pada contoh itu bisa 8 byte. Ini contoh ABI, bukan jaminan bahwa semua int 4 byte atau seluruh layout sama.

Gunakan sizeof untuk ukuran objek, offsetof dari stddef.h untuk offset anggota yang sah, serta alignof untuk syarat penjajaran pada implementasi. Fundamental alignment tidak sama dengan alignment khusus yang lebih ketat (*over-aligned*). Malloc menjamin alignment yang sesuai dengan aturan standar untuk tipe alignment fundamental yang muat; kebutuhan extended alignment perlu fasilitas dan prasyarat yang sesuai, misalnya aligned_alloc dengan alignment dan ukuran yang valid (periksa versi standar dan dukungan).

Cast pointer tidak memindahkan data ke alamat baru dan tidak mengoreksi alignment. Mengonversi pointer ke tipe objek berbeda dengan alignment tidak terpenuhi melanggar aturan C. Bahkan bila alignment benar, masih perlu validitas tipe akses.

Object representation adalah urutan byte yang merepresentasikan nilai objek dalam penyimpanan. Ukuran satu byte C sama dengan sizeof(char)=1 dan jumlah bitnya CHAR_BIT dari limits.h, minimal delapan. Representasi nilai tidak selalu memenuhi seluruh bit; beberapa tipe/struct mempunyai padding. Nilai yang sama dapat memiliki object representation berbeda. Membaca pola byte sebagai tipe yang tidak memiliki nilai valid untuk pola itu dapat menyebabkan UB.

Effective type (tipe efektif) menentukan tipe yang sah untuk akses nilai objek. Untuk objek bertipe deklarasi, tipe deklarasinya berlaku. Penyimpanan alokasi tanpa declared type dapat memperoleh tipe efektif melalui penulisan lvalue non-character yang sesuai. Misalnya pointer int hasil malloc, lalu tulis int ke penyimpanan dan aksesnya sebagai int.

Cast sendiri tidak menetapkan tipe efektif melalui penulisan. Memasang pointer float pada lokasi objek int yang dideklarasikan tidak mengubah tipe int objek itu menjadi float.

Jika memcpy/memmove menyalin nilai dari objek bertipe ke penyimpanan tanpa declared type, aturan effective type mengambil tipe efektif sumber untuk akses yang relevan. Detailnya bergantung jenis akses dan apakah nilai dimodifikasi; rujuk §6.5 paragraf 6–7 N3096.

## CSP05.08 — Aliasing, memcpy, union dan batas type punning

Aliasing ialah situasi ketika dua ekspresi dapat merujuk penyimpanan objek sama. Alias yang sah bukan masalah intrinsik. Int *p dan int *q dapat menunjuk int yang sama dan membaca/menulisnya mengikuti aturan sekuensial.

Namun standar membatasi tipe lvalue untuk mengakses nilai objek. Daftar §6.5 mencakup tipe kompatibel dengan tipe efektif, versi qualifier yang sesuai, tipe signed/unsigned pasangan yang memenuhi syarat, tipe agregat/union yang mencakup tipe terkait, dan tipe karakter sesuai aturan. Ini bukan kebebasan menafsirkan semua pola bit melalui tipe sembarang.

Contoh yang tidak sah: mendereferensikan pointer float yang diperoleh dari cast alamat objek int untuk mengambil nilai float. Ada potensi pelanggaran tipe efektif, alignment, representasi atau ukuran. Jangan diuji dengan menjalankan kode UB untuk membuktikan portabilitas.

Untuk melihat representasi byte, gunakan array unsigned char dan memcpy. Misalnya salin int yang sudah diinisialisasi ke unsigned char bytes[sizeof x], lalu jika diperlukan kembalikan ke int lain dengan ukuran sama. Menyalin representasi yang memang valid untuk tipe tujuan ke objek tipe sama dapat mempertahankan nilai. Jangan mengasumsikan urutan byte, padding, atau format lintas platform.

Memcmp membandingkan byte, bukan kesetaraan semantik objek. Dua struct dengan anggota bernilai sama dapat memiliki padding berbeda. Floating-point dan pointer dapat memiliki representasi yang berbeda walau nilai membandingkan sama. Serialisasi portabel harus mendefinisikan format, misalnya urutan byte serta rentang nilai, bukan sekadar dump struct.

Memcpy membutuhkan kedua rentang valid dan tidak overlap. Memmove memperbolehkan overlap dengan semantik seolah byte sumber disalin dahulu ke penyimpanan sementara, lalu ke tujuan. Kedua fungsi tetap mensyaratkan ukuran yang benar dan argumen pointer sah. Untuk panjang nol pada API sendiri, tangani lebih dahulu agar tidak meneruskan null ke fungsi pustaka yang tetap mensyaratkan pointer valid.

Type punning ialah penafsiran ulang representasi melalui tipe lain. C mempunyai aturan khusus membaca anggota union berbeda dari anggota terakhir yang ditulis: representasi dapat ditafsirkan ulang menurut tipe anggota baru, tetapi mungkin bukan representasi nilai yang valid, byte yang tidak tercakup dapat unspecified, dan hasil tidak otomatis portabel. Jangan membawa aturan ini ke cast pointer lintas tipe tanpa union.

Union dengan dua struct yang memiliki common initial sequence tertentu memiliki izin khusus untuk memeriksa bagian awal yang sama ketika definisi union yang lengkap terlihat, sesuai kontrak standar. Ini bukan izin membaca seluruh anggota inactive tanpa batas. Praktik aman untuk varian data: simpan tag yang menyatakan anggota aktif dan baca hanya anggota yang sesuai.

## CSP05.09 — Buffer bounds, size_t dan checked allocation

Size_t adalah tipe unsigned yang dapat menyatakan ukuran objek sebagaimana dikembalikan sizeof. Batas maksimumnya SIZE_MAX dari stdint.h. Aritmetik unsigned membungkus modulo batas representasi; pembungkusan didefinisikan bahasa, tetapi dapat menghasilkan jumlah byte yang terlalu kecil untuk alokasi.

Jika kita membutuhkan n elemen dengan ukuran s byte, harus memastikan perkalian muat:

```math
s>0\quad\Longrightarrow\quad n\le\left\lfloor\frac{\text{SIZE\_MAX}}s\right\rfloor.
```

Potongan ilustratif fungsi:

```c
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

static bool mul_size(size_t a, size_t b, size_t *out)
{
    if (b != 0 && a > SIZE_MAX / b) {
        return false;
    }
    *out = a * b;
    return true;
}
```

Prasyarat out valid. Pembagian dilakukan sebelum perkalian; short-circuit memastikan penyebut tidak nol. Hasil out tetap tidak berubah pada kegagalan. Untuk penjumlahan a+b, uji a > SIZE_MAX-b sebelum menjumlahkan.

Jika ingin mengakses rentang buffer mulai offset off sepanjang len, jangan menulis pengecekan off+len<=cap karena penjumlahan mungkin wrap. Gunakan off<=cap dan len<=cap-off dengan evaluasi terurut (short-circuit). Hanya setelah batas valid, bentuk pointer yang sesuai; bila buffer kosong dan base null, tangani panjang nol tanpa aritmetika pointer.

Jangan mencampur size_t dengan bilangan bertanda negatif tanpa validasi. Konversi nilai negatif ke unsigned dapat menghasilkan nilai besar. Untuk ukuran yang berasal dari masukan, periksa domain sebelum konversi dan beri batas sumber daya yang masuk akal, bukan hanya mampu direpresentasikan di size_t.

Alokasi berhasil tidak menjamin semua elemen terinisialisasi. Tulis setiap elemen sebelum membaca. Kapasitas (jumlah elemen tersedia) berbeda dari panjang (jumlah elemen berisi nilai). Invarian umum vektor:

```math
0\le \text{len}\le\text{cap}.
```

Jika cap positif, buffer menunjuk penyimpanan valid minimal cap elemen. Akses biasa hanya pada indeks i kurang dari len ketika membaca; penambahan elemen menulis di indeks len hanya jika len kurang dari cap. C23 menyediakan checked arithmetic dari stdckdint.h; pemeriksaan C17 di atas tetap berguna secara portabel.

## CSP05.10 — Error path, cleanup dan failure atomicity

Error path ialah jalur eksekusi ketika operasi tidak dapat dilanjutkan. Karena C tidak otomatis memanggil destructor pada akhir scope resource, kita perlu memastikan setiap jalur bertanggung jawab.

Prinsip umum:
1. Inisialisasi pemilik resource ke keadaan kosong yang sah.
2. Periksa hasil setiap akuisisi resource.
3. Jika gagal, lepaskan hanya resource yang benar-benar berhasil diambil.
4. Setelah keberhasilan, commit perubahan keadaan metadata.
5. Dokumentasikan apakah kegagalan mempertahankan input atau meninggalkan keadaan parsial.

Failure atomicity berarti operasi yang gagal mempertahankan keadaan yang terlihat pemanggil sebagaimana kontrak. Istilah ini berbeda dari atomisitas antar-thread atau durability penyimpanan. Kita bisa membuat fungsi update vektor failure-atomic tanpa menjadikannya thread-safe.

Contoh: grow buffer dengan realloc. Hitung byte baru secara aman, panggil realloc melalui pointer sementara. Jika gagal, pointer/kapasitas/lokasi bernilai awal tetap. Jika sukses, ganti pointer dan kapasitas. Panjang tetap, bagian tambahan belum diinisialisasi.

Contoh lain, dua alokasi berurutan. Jika yang kedua gagal, lepaskan yang pertama sebelum return, atau gunakan satu label cleanup. Pendekatan label cleanup bisa mengurangi duplikasi jalur pembebasan; pastikan variabel pemilik sudah diinisialisasi null, dan return status yang sesuai. Jangan melompat melewati inisialisasi state penting lalu membersihkan resource yang belum diambil.

### Contoh uji C17 mandiri

Program berikut menguji grow buffer yang tidak mengubah keadaan pada penolakan overflow, menyalin representasi int valid ke objek int lain, dan memindahkan rentang overlap dengan memmove. Penolakan overflow merupakan skenario deterministik; kita tidak berpura-pura dapat memaksa malloc gagal secara deterministik dengan meminta ukuran besar. Jalur kegagalan allocator nyata ditangani, keberhasilan runtime masih memerlukan CI.

<!-- c17-test: csp05-checked-buffer -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>

struct Buffer {
    int *data;
    size_t len;
    size_t cap;
};

static bool reserve(struct Buffer *b, size_t cap)
{
    if (cap <= b->cap) {
        return true;
    }
    if (cap > SIZE_MAX / sizeof *b->data) {
        return false;
    }
    int *next = realloc(b->data, cap * sizeof *b->data);
    if (next == NULL) {
        return false;
    }
    b->data = next;
    b->cap = cap;
    return true;
}

int main(void)
{
    struct Buffer b = {NULL, 0, 0};
    if (!reserve(&b, 4)) {
        return EXIT_FAILURE;
    }
    b.data[0] = 7;
    b.data[1] = 11;
    b.len = 2;

    if (!reserve(&b, 8)) {
        free(b.data);
        return EXIT_FAILURE;
    }
    assert(b.len == 2 && b.cap == 8);
    assert(b.data[0] == 7 && b.data[1] == 11);

    if (sizeof *b.data > 1) {
        int *before = b.data;
        bool refused = !reserve(&b, SIZE_MAX);
        assert(refused);
        assert(b.data == before && b.cap == 8 && b.len == 2);
    }

    int x = 42, y = 0;
    unsigned char bytes[sizeof x];
    memcpy(bytes, &x, sizeof x);
    memcpy(&y, bytes, sizeof y);
    assert(x == y);

    unsigned char a[4] = {1, 2, 3, 4};
    memmove(a + 1, a, 3);
    assert(a[0] == 1 && a[1] == 1 && a[2] == 2 && a[3] == 3);

    free(b.data);
    b.data = NULL;
    b.len = b.cap = 0;
    assert(b.data == NULL && b.len == 0 && b.cap == 0);
    return EXIT_SUCCESS;
}
```

Perhatikan uji overflow hanya dipanggil bila sizeof int lebih dari satu, sehingga perkalian dengan SIZE_MAX pasti tidak dapat direpresentasikan. Pada platform C dengan int satu byte (jika CHAR_BIT besar), cabang dilewati. Tidak ada evaluasi alias lama setelah realloc sukses. Penyalinan bytes dari x ke y mengembalikan representasi yang valid untuk tipe int yang sama, dan memmove sah pada overlap dalam array unsigned char.

## Latihan bertahap

1. Header mana mendeklarasikan malloc dan free?
2. Apa nilai hasil malloc jika gagal?
3. Apakah isi malloc otomatis terinisialisasi?
4. Apakah calloc menginisialisasi semua bit menjadi nol atau semua pointer menjadi null menurut semua platform?
5. Apakah free(NULL) sah?
6. Apakah free(p+1) sah jika p menunjuk awal alokasi array?
7. Apa beda owner dan borrower dalam disiplin kontrak?
8. Mengapa sizeof *p disukai dibanding mengulang nama tipe dalam alokasi biasa?
9. Realloc ukuran positif gagal. Apakah blok lama masih valid?
10. Jika realloc berhasil, apakah alias lama boleh dipakai bila alamat tampak sama?
11. Apakah bagian baru pada realloc yang membesar otomatis nol?
12. Mengapa kebijakan eksplisit perlu untuk ukuran alokasi nol?
13. Apa alignment?
14. Apakah cast pointer ke tipe lebih ketat memperbaiki penjajaran?
15. Apa padding?
16. Apakah sizeof struct selalu jumlah sizeof seluruh anggota?
17. Header mana menyediakan offsetof?
18. Apa beda alignment fundamental dan extended?
19. Apakah ukuran byte C selalu delapan bit?
20. Apa yang menentukan effective type objek yang mempunyai deklarasi tipe?
21. Apakah cast dari int * ke float * mengubah tipe efektif objek int?
22. Apakah dua int pointer sah menunjuk int sama?
23. Apakah unsigned char dapat digunakan memeriksa representasi objek valid?
24. Mengapa memcmp tidak tepat sebagai perbandingan semantik semua struct?
25. Apakah memcpy sah untuk rentang overlap?
26. Fungsi apa yang memberi semantik salin seolah buffer sementara bila overlap?
27. Apakah membaca inactive union member selalu menghasilkan nilai portabel?
28. Apakah pola byte sembarang selalu valid untuk seluruh tipe?
29. Apa tipe hasil sizeof?
30. Mengapa perkalian size_t dapat berbahaya meski unsigned wrap terdefinisi?
31. Jika SIZE_MAX hipotetis 255 dan ukuran elemen 5, berapa jumlah maksimum elemen yang muat?
32. Apakah n=52 pada soal 31 muat?
33. Dengan cap=20, off=18,len=2, apakah rentang valid?
34. Dengan cap=20, off=18,len=3, apakah valid?
35. Mengapa uji off+len<=cap dapat salah ketika overflow?
36. Mengapa nilai negatif harus diperiksa sebelum cast ke size_t?
37. Apa beda len dan cap dalam vektor?
38. Pada len=3,cap=4, indeks terakhir yang dapat dibaca jika elemen valid?
39. Apa arti failure atomicity?
40. Jika alokasi pertama berhasil dan kedua gagal, apa tindakan cleanup umum?

## Pembahasan latihan

**1.** stdlib.h.

**2.** Null pointer.

**3.** Tidak. Representasi awal indeterminate.

**4.** Semua bit nol. Tidak dijamin setiap tipe pointer mempunyai representasi null seluruh bit nol.

**5.** Ya, tidak melakukan apa pun.

**6.** Tidak. Free mensyaratkan pointer alokasi yang cocok, bukan interior.

**7.** Owner bertanggung jawab melepaskan resource, borrower mengakses dengan lifetime yang dijamin tanpa membebaskan secara sewenang-wenang.

**8.** Otomatis mengikuti tipe pointee dan mengurangi ketidaksesuaian ketika tipe berubah.

**9.** Ya menurut kontrak realloc nonzero.

**10.** Tidak. Lifetime lama sudah berakhir.

**11.** Tidak. Inisialisasi sebelum membaca.

**12.** Aturan ukuran nol berbeda antar versi/kondisi, termasuk realloc nonnull ukuran nol UB dalam C23. Tangani eksplisit.

**13.** Syarat penjajaran alamat objek sesuai tipe.

**14.** Tidak, cast tidak memindahkan lokasi.

**15.** Bagian representasi pengisi, misalnya byte antara anggota struct untuk memenuhi alignment.

**16.** Tidak, dapat terdapat padding.

**17.** stddef.h.

**18.** Fundamental didukung untuk objek pada storage duration yang relevan sesuai standar; extended memerlukan dukungan khusus.

**19.** Tidak, CHAR_BIT minimal delapan.

**20.** Tipe yang dideklarasikan.

**21.** Tidak.

**22.** Ya, alias bukan otomatis pelanggaran.

**23.** Ya, misalnya menyalin representasi objek ke unsigned char array.

**24.** Padding dan representasi alternatif bisa berbeda walau nilai anggota sama.

**25.** Tidak untuk penyalinan dengan overlap.

**26.** Memmove.

**27.** Tidak. Representasi dapat memiliki pola yang tidak merupakan nilai sah untuk tipe lain atau hasil bergantung platform.

**28.** Tidak, tipe tertentu memiliki non-value/trap representations.

**29.** Size_t.

**30.** Hasil wrap bisa menjadi ukuran alokasi lebih kecil daripada kebutuhan, lalu loop melampaui buffer.

**31.** $\lfloor255/5\rfloor=51$.

**32.** Tidak, $52(5)=260>255$.

**33.** Ya, off<=cap dan len<=cap-off=2.

**34.** Tidak, 3 melebihi 2.

**35.** Jumlah dapat membungkus menjadi nilai kecil sehingga pengecekan lolos salah.

**36.** Konversi unsigned dapat menghasilkan nilai besar, bukan ukuran negatif yang dapat dideteksi sesudahnya secara langsung.

**37.** Len jumlah elemen bernilai yang sedang digunakan; cap jumlah elemen yang dapat disimpan.

**38.** 2.

**39.** Kegagalan operasi mempertahankan state teramati sesuai kontrak.

**40.** Lepaskan resource pertama jika tidak ditransfer, lalu laporkan kegagalan.

## Evaluasi mandiri

Empat poin tiap soal, target 32 dari 40.

1. Jelaskan urutan kondisi untuk malloc n elemen tipe int, termasuk n nol, overflow, pemeriksaan hasil, inisialisasi dan free.
2. Realloc ukuran positif gagal pada owner p. Mengapa penggunaan pointer sementara diperlukan? Jelaskan pula alias setelah sukses.
3. Jelaskan mengapa calloc tidak identik dengan inisialisasi nilai C untuk setiap tipe.
4. Suatu ABI hipotetis char ukuran/alignment 1, int ukuran/alignment 4. Struktur char,int,char dengan alignment struct 4. Hitung layout bila memakai penempatan minimal yang sesuai, dan jelaskan apakah standar mewajibkan angka ini.
5. Mengapa cast float * dari alamat int bukan cara portabel type punning? Berikan alternatif membaca representasi.
6. Buffer byte 1,2,3,4,5. Operasi memmove dari indeks 0 ke 2 sepanjang 3 byte menghasilkan apa? Mengapa memcpy tidak cocok?
7. Buktikan pengecekan n<=SIZE_MAX/s memadai untuk mencegah overflow perkalian jika s positif. Apa yang harus dilakukan saat s nol?
8. Untuk cap=64, off=60 dan len=8, tunjukkan pemeriksaan rentang tanpa penjumlahan overflow.
9. Jelaskan invarian len<=cap dan failure atomicity pada reserve. Apa yang berubah jika reserve berhasil tumbuh?
10. Mengapa uji C17 pada bab tidak menggunakan pointer lama sesudah realloc sukses, dan mengapa uji overflow dijaga oleh sizeof int lebih dari satu?

## Pembahasan evaluasi

**1.** Tangani n nol secara eksplisit sesuai kontrak. Untuk n positif cek n<=SIZE_MAX/sizeof(int). Bila muat, panggil malloc(n*sizeof *p). Jika hasil null, laporkan gagal. Bila berhasil, inisialisasi n elemen sebelum membaca, gunakan hanya batas yang sah, dan free tepat sekali oleh owner saat selesai.

**2.** Realloc mengembalikan null ketika alokasi positif gagal, sedangkan p lama masih valid. Menyimpan hasil ke pointer sementara mencegah kehilangan satu-satunya owner. Jika berhasil, lifetime lama berakhir; semua alias lama dilarang digunakan. Simpan indeks sebelum panggilan, buat ulang pointer interior dari hasil baru bila masih dalam batas.

**3.** Calloc menjamin semua bit nol, tetapi C tidak menjamin null pointer maupun floating-point zero direpresentasikan pola tersebut. Jika membutuhkan nilai tertentu, inisialisasi melalui penugasan tipe yang sesuai.

**4.** Char pertama di offset 0; padding offset 1–3; int offset 4–7; char kedua offset 8; padding tail 9–11 agar ukuran 12 sesuai alignment empat. Ini layout contoh minimal dengan asumsi ABI, bukan layout universal standar. Periksa sizeof/offsetof di implementasi.

**5.** Cast tidak mengubah alignment, effective type, atau representasi int. Dereferensi sebagai float bisa melanggar aturan tipe dan representasi. Untuk inspeksi byte, memcpy objek int ke unsigned char array sepanjang sizeof int. Jangan menafsirkan pola itu sebagai float kecuali representasi valid terjamin oleh protokol/platform.

**6.** Secara seolah buffer sementara sumber 1,2,3 disalin dahulu, lalu diletakkan pada indeks 2,3,4. Hasil 1,2,1,2,3. Rentang sumber 0–2 dan tujuan 2–4 overlap, sehingga memcpy tidak memenuhi kontrak.

**7.** Jika s positif, n<=floor(SIZE_MAX/s) berarti ns<=SIZE_MAX secara matematika. Maka perkalian unsigned tidak perlu wrap. Jika s nol, hasil matematis nol, jangan membagi nol; tangani kasus terpisah dan tentukan kebijakan ukuran nol pada API.

**8.** Off 60 tidak melebihi cap 64; sisa cap-off=4. Len 8 melebihi 4, jadi ditolak sebelum membentuk pointer untuk rentang tersebut.

**9.** Panjang tidak melebihi kapasitas; setiap elemen 0 hingga len-1 menyediakan nilai valid menurut kontrak. Reserve gagal mempertahankan pointer/cap/len lama jika pengecekan overflow atau realloc gagal. Jika berhasil, pointer dan cap dapat berubah, len tetap; data lama yang relevan terjaga dan elemen baru belum boleh dibaca sebelum inisialisasi.

**10.** Realloc sukses mengakhiri lifetime lama. Program hanya memakai b.data hasil baru. Uji refusal menyimpan before hanya untuk jalur yang secara aritmetika pasti ditolak sebelum realloc: SIZE_MAX dikalikan ukuran int lebih besar dari satu akan overflow. Bila ukuran int satu byte, asumsi ini tidak berlaku, jadi uji dilewati. Tidak ada klaim bahwa allocator gagal secara deterministik.

## Kredit dan batas cakupan sumber

K23: WG14, [N3096 working draft C23, 1 April 2023](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), §§6.2.4, 6.2.6.1–2 (halaman cetak 41–42), 6.2.8 (43–44), 6.5 paragraf 6–7 (71–72), 7.24.3 (362–364), 7.26.2.1–3 (374–375), 7.26.1. Draf C23 dan batas C17 dibedakan, khususnya ukuran nol realloc.

K33: Jens Gustedt, *Modern C, Third Edition*, Manning, [Ch12 pembuka](https://livebook.manning.com/book/modern-c-third-edition/chapter-12), [pemetaan cakupan resmi penerbit](https://livebook.manning.com/learn/modern-c-third-edition) Ch12 §§12.1–12.7, Ch13 §§13.1–13.4, Ch15 §§15.5–15.6. Isi lengkap Ch13 dan HAL tidak tersedia; klaim aturan dan contoh baru bertumpu pada draf WG14 yang dibaca. Tidak ada reproduksi program sumber, runtime baru diverifikasi setelah pengujian.
