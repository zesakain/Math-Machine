# Bab 13.1 A — Proyek integratif: pustaka rekaman biner yang dapat diuji

Sekarang kita telah mempelajari C dari tipe hingga sistem operasi, pengelolaan memori, file, concurrency dan pengujian. Kita akan menyatukan beberapa bagian melalui proyek kecil yang bisa diperiksa secara lengkap.

Tujuan proyek bukan membuat database produksi. Kita merancang kontrak data dan pustaka sederhana untuk menyimpan serangkaian pengukuran. Proyek dibatasi supaya pembaca dapat memahami setiap operasi, termasuk kegagalan.

## CSP13.01 — Spesifikasi format dan API yang dapat diaudit

Satu record memuat ID sensor 16 bit, pengukuran signed 16 bit dalam satuan seperempat unit, dan flag satu byte. Format diskret ini mirip gagasan kontrak RDI, tetapi contoh kali ini benar-benar ditulis di C.

Format tetap tujuh octet:

| Offset octet | Isi |
|---:|---|
| 0 | Versi, tepat 1 |
| 1–2 | ID unsigned big-endian |
| 3–4 | Pengukuran signed two's complement 16-bit big-endian |
| 5 | Flag; bit 0 aktif, bit lain harus nol |
| 6 | Checksum jumlah enam octet sebelumnya modulo 256 |

Kita tidak melakukan cast pointer buffer ke struct. Layout C dapat mempunyai padding dan endian host yang berbeda. Kode mengodekan setiap octet secara eksplisit.

Waktu API:
- encode menerima record yang lengkap, memvalidasi flag, menulis frame tujuh byte.
- decode menerima buffer dengan panjang persis tujuh, memvalidasi versi, flag dan checksum. Hanya setelah semua valid, ia mengubah objek output.
- append menyimpan record dalam array dinamis; kegagalan alokasi tidak menghilangkan data lama.
- file reader pada level berikutnya membaca frame dengan loop yang memeriksa jumlah byte, membedakan akhir normal dari frame terpotong.

"Failure atomicity" pada model API berarti jika fungsi memberi status gagal, objek keluaran atau koleksi yang sudah ada tetap pada nilai sebelum pemanggilan. Ini tidak sama dengan atomic operation C untuk thread.

Kontrak frame ini memerlukan octet delapan bit dan tipe exact-width 16 dan 32 bit. Lingkungan lain harus menyediakan port adaptasi atau menolak build. Kita membuat syarat ini eksplisit.

Checksum modular mendeteksi pengubahan satu octet apabila nilainya benar-benar berubah. Ia tidak mendeteksi semua pengubahan beberapa octet dan bukan autentikasi kriptografis. Kita tidak mengklaim format mencegah manipulasi jahat.

## CSP13.02 — Implementasi C17, ownership dan kontrak kegagalan

Berikut model modul kecil dalam satu translation unit untuk praktikum. Pada aplikasi yang lebih besar, deklarasi publik dapat dipisah ke header dan definisi implementasi ke .c. Jangan mengubah visibility tanpa menyesuaikan kontrak API.

Contoh lengkap bermarker diuji oleh gate compiler. Asumsi: char delapan bit, uint16_t/int16_t dan uint32_t/int32_t tersedia. Record memakai int16_t sebagai nilai sumber; saat encode bilangan negatif dikonversi ke uint16_t sesuai modulo; saat decode perkalian dan penjumlahan dibatasi, nilai signed direkonstruksi secara numerik sebelum cast ke int16_t yang sudah dalam rentang. Tidak mengandalkan cast unsigned out-of-range ke signed pada C17.

<!-- c17-test: record-library -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <limits.h>
#include <stddef.h>
#include <stdlib.h>

_Static_assert(CHAR_BIT == 8, "octet required");

enum { FRAME_SIZE = 7 };

struct record {
    uint16_t id;
    int16_t quarter_units;
    unsigned char flags;
};

static unsigned char checksum(const unsigned char *src)
{
    unsigned int sum = 0;
    for (size_t i = 0; i < FRAME_SIZE - 1; ++i) {
        sum += src[i];
    }
    return (unsigned char)(sum % 256u);
}

static bool encode(struct record rec,
                   unsigned char dst[FRAME_SIZE])
{
    if (dst == NULL || rec.flags > 1u) {
        return false;
    }

    uint16_t raw = (uint16_t)rec.quarter_units;
    unsigned char frame[FRAME_SIZE] = {
        1,
        (unsigned char)(rec.id >> 8),
        (unsigned char)(rec.id & 255u),
        (unsigned char)(raw >> 8),
        (unsigned char)(raw & 255u),
        rec.flags,
        0
    };
    frame[6] = checksum(frame);
    for (size_t i = 0; i < FRAME_SIZE; ++i) {
        dst[i] = frame[i];
    }
    return true;
}

static bool decode(const unsigned char *src, size_t len,
                   struct record *out)
{
    if (src == NULL || out == NULL || len != FRAME_SIZE) {
        return false;
    }
    if (src[0] != 1 || src[5] > 1u ||
        src[6] != checksum(src)) {
        return false;
    }

    uint32_t id = (uint32_t)src[1] * 256u + src[2];
    uint32_t raw = (uint32_t)src[3] * 256u + src[4];
    int32_t signed_value = (int32_t)raw;
    if (raw >= 32768u) {
        signed_value -= 65536;
    }
    struct record next = {
        (uint16_t)id, (int16_t)signed_value, src[5]
    };
    *out = next;
    return true;
}

struct records {
    struct record *data;
    size_t len;
    size_t cap;
};

static bool append(struct records *array, struct record rec)
{
    if (rec.flags > 1u) {
        return false;
    }
    if (array->len == array->cap) {
        /* Check capacity before multiplying. */
        size_t next = array->cap == 0 ? 4 : array->cap;
        if (array->cap != 0) {
            if (next > SIZE_MAX / 2) {
                return false;
            }
            next *= 2;
        }
        if (next > SIZE_MAX / sizeof *array->data) {
            return false;
        }
        struct record *fresh =
            realloc(array->data, next * sizeof *array->data);
        if (fresh == NULL) {
            return false;
        }
        array->data = fresh;
        array->cap = next;
    }
    array->data[array->len] = rec;
    ++array->len;
    return true;
}

static bool equal_record(struct record a, struct record b)
{
    return a.id == b.id &&
           a.quarter_units == b.quarter_units &&
           a.flags == b.flags;
}

int main(void)
{
    struct records items = {0};
    const int16_t samples[] = {
        INT16_MIN, -300, -1, 0, 1, 1100, INT16_MAX
    };
    for (size_t i = 0; i < sizeof samples / sizeof samples[0]; ++i) {
        struct record value = {
            (uint16_t)(100u + i), samples[i], (unsigned char)(i % 2)
        };
        unsigned char frame[FRAME_SIZE];
        struct record got = {0};
        bool ok = encode(value, frame);
        assert(ok);
        ok = decode(frame, sizeof frame, &got);
        assert(ok && equal_record(value, got));

        /* For each altered octet, the result must be rejected. */
        for (size_t j = 0; j < FRAME_SIZE; ++j) {
            unsigned char prior = frame[j];
            frame[j] ^= 1u;
            struct record unchanged = got;
            ok = decode(frame, sizeof frame, &got);
            assert(!ok && equal_record(got, unchanged));
            frame[j] = prior;
        }

        ok = decode(frame, sizeof frame - 1, &got);
        assert(!ok && equal_record(value, got));
        ok = append(&items, got);
        assert(ok);
    }
    assert(items.len == 7);
    assert(items.cap >= items.len);
    size_t prior_len = items.len;
    bool ok = append(&items, (struct record){1, 0, 2});
    assert(!ok && items.len == prior_len);

    free(items.data);
    items.data = NULL;
    items.len = items.cap = 0;
    return 0;
}
```

**Pemeriksaan.** Test tujuh nilai batas, tujuh pengubahan satu bit pada setiap frame, record terpotong, growth melalui alokasi ulang, serta flag tidak sah. Assertion menentukan expected outcome. Pada kegagalan alokasi aktual, kode mempertahankan pointer lama karena realloc ditampung di pointer sementara. Test ini tidak memaksa kegagalan malloc, jadi bukti failure path itu berasal dari analisis kode dan kontrak fungsi, bukan injeksi runtime.

Precondition internal append: array tidak null, len≤cap, data menunjuk alokasi cukup jika cap>0, objek dimiliki caller dan tidak dimutasi serentak. Jika ingin API publik yang menolak pointer null, tambahkan pemeriksaan sebelum membaca array. Kode ini memakai helper private dengan precondition terdefinisi.

Mengapa checksum memerlukan tujuh byte meskipun hanya menghitung enam? Byte checksum sendiri dibandingkan dengan nilai hasil, sehingga perubahan checksum juga terdeteksi bila enam byte lain tetap.

## CSP13.03 — Berkas, buffering dan batas persistensi

Koleksi rekaman dapat ditulis berurutan ke sebuah stream, masing-masing frame tujuh octet. File tidak harus menyimpan metadata ukuran struct atau pointer.

Reader membuat perbedaan penting:
- tidak ada byte baru dan EOF normal: selesai,
- 1–6 byte sebelum EOF: rusak/terpotong,
- tujuh byte: validasi frame,
- error stream: laporkan kegagalan, jangan disamakan dengan EOF.

Contoh lengkap menggunakan tmpfile; tidak menyentuh nama berkas pengguna atau layanan jaringan. Byte contoh merupakan dua frame sederhana. Library stdio mengurus stream sementara. File dihapus otomatis ketika ditutup sesuai kontrak tmpfile jika operasi berhasil. Tes melakukan putaran tulis-baca; tidak mengklaim berkas persisten terhadap listrik mati.

<!-- c17-test: frame-stream-boundary -->
```c
#include <assert.h>
#include <stdio.h>
#include <stdbool.h>
#include <stddef.h>
#include <string.h>

enum status { RECORD_OK, RECORD_END, RECORD_TRUNCATED, RECORD_IO };
enum { N = 7 };

static enum status read_frame(FILE *stream, unsigned char dst[N])
{
    unsigned char temp[N];
    size_t offset = 0;
    while (offset < N) {
        size_t n = fread(temp + offset, 1, N - offset, stream);
        offset += n;
        if (ferror(stream)) {
            return RECORD_IO;
        }
        if (offset == N) {
            memcpy(dst, temp, N);
            return RECORD_OK;
        }
        if (feof(stream)) {
            return offset == 0 ? RECORD_END : RECORD_TRUNCATED;
        }
        if (n == 0) {
            return RECORD_IO;
        }
    }
    return RECORD_IO;
}

int main(void)
{
    FILE *f = tmpfile();
    assert(f != NULL);
    unsigned char frame[N] = {1, 0, 2, 0, 4, 0, 7};
    size_t n = fwrite(frame, 1, N, f);
    assert(n == N);
    n = fwrite(frame, 1, 3, f);
    assert(n == 3);
    int result = fflush(f);
    assert(result == 0);
    result = fseek(f, 0, SEEK_SET);
    assert(result == 0);

    unsigned char readback[N] = {0};
    enum status status = read_frame(f, readback);
    assert(status == RECORD_OK);
    assert(memcmp(readback, frame, N) == 0);
    status = read_frame(f, readback);
    assert(status == RECORD_TRUNCATED);
    assert(memcmp(readback, frame, N) == 0);
    status = read_frame(f, readback);
    assert(status == RECORD_END);
    result = fclose(f);
    assert(result == 0);
    return 0;
}
```

Penulisan seluruh file baru melalui temporary file kemudian rename dapat membantu menghindari pembaca melihat sebagian data dalam model sistem yang sesuai. Namun atomic rename, sinkronisasi file dan direktori, serta crash consistency bergantung API OS dan filesystem; lihat Bab 11. Tidak menyatakan tmpfile+fflush menjamin persistensi.

## CSP13.04 — Concurrency, benchmark dan ledger pengujian

Model pustaka record saat ini single-owner. Bila dua thread memanggil append secara bersamaan ke array sama tanpa sinkronisasi, akses pada len, cap dan data dapat bertentangan. Realloc dapat mengganti alamat, sehingga pembaca lama juga berisiko memakai pointer yang sudah tidak berlaku.

Pilihan sederhana:
- satu thread memiliki koleksi, produsen mengirim salinan record melalui queue yang terlindungi;
- atau satu mutex melindungi setiap perubahan dan pembacaan shared state, termasuk waktu selama pointer dipakai.

Invariant queue dan ownership merupakan kontrak berbeda dari format byte. Test encode/decode tidak membuktikan data race freedom. Test thread perlu semantik happens-before dan aturan lifetime; sanitizers membantu menemukan sebagian pelanggaran, tidak membuktikan semua schedule telah diuji.

### Benchmark yang tidak dibesar-besarkan

Pisahkan jumlah record yang diproses dari waktu:
- encode/decode CPU saja,
- append dan reallocation,
- I/O buffered,
- flush dan bila perlu persistensi,
- kontak sistem operasi lainnya.

Mengukur seribu record dan membagi waktu dapat memberikan rata-rata pada kondisi percobaan, tetapi tidak memberikan P99, jaminan deadline, atau hasil semua mesin. Catat compiler build mode, arsitektur, ukuran dataset, keadaan cache dan distribusi. Jangan memasukkan satuan nanosekon saat data sebenarnya mikrodetik.

Ledger pengujian proyek:
1. Revisi source tepat.
2. Versi GCC/Clang dan flags.
3. Daftar program utuh yang dieksekusi.
4. Input/oracle, test outcome dan exit status.
5. Batas yang belum diuji: allocation failure injection, thread stress kompetitif, crash persistensi, hardware lainnya.
6. Tidak mengganti hasil gagal dengan "lulus" hanya karena contoh dapat dikompilasi.

## Latihan proyek

1. Encode ID=1, quarter_units=0, flag=0; beri tujuh octet desimal.
2. Encode ID=2, quarter_units=-1, flag=1; beri tujuh octet desimal.
3. Encode ID=256, quarter_units=-4, flag=0; beri tujuh octet desimal.
4. Encode ID=65535, quarter_units=32767, flag=1; beri tujuh octet desimal.
5. Encode ID=1024, quarter_units=-32768, flag=1; beri tujuh octet desimal.
6. Encode ID=17, quarter_units=1024, flag=0; beri tujuh octet desimal.
7. Encode ID=255, quarter_units=-300, flag=1; beri tujuh octet desimal.
8. Encode ID=4096, quarter_units=123, flag=0; beri tujuh octet desimal.
9. Encode ID=42, quarter_units=2, flag=1; beri tujuh octet desimal.
10. Encode ID=9, quarter_units=-9, flag=0; beri tujuh octet desimal.
11. Koleksi kapasitas 4, target jumlah 1 (mulai len=0). Beri kapasitas setelah append n kali.
12. Koleksi kapasitas 4, target jumlah 4 (mulai len=0). Beri kapasitas setelah append n kali.
13. Koleksi kapasitas 4, target jumlah 7 (mulai len=0). Beri kapasitas setelah append n kali.
14. Koleksi kapasitas 8, target jumlah 9 (mulai len=0). Beri kapasitas setelah append n kali.
15. Koleksi kapasitas 8, target jumlah 15 (mulai len=0). Beri kapasitas setelah append n kali.
16. Koleksi kapasitas 16, target jumlah 17 (mulai len=0). Beri kapasitas setelah append n kali.
17. Koleksi kapasitas 16, target jumlah 32 (mulai len=0). Beri kapasitas setelah append n kali.
18. Koleksi kapasitas 16, target jumlah 33 (mulai len=0). Beri kapasitas setelah append n kali.
19. Koleksi kapasitas 4, target jumlah 10 (mulai len=0). Beri kapasitas setelah append n kali.
20. Koleksi kapasitas 32, target jumlah 1 (mulai len=0). Beri kapasitas setelah append n kali.
21. Apa beda struct layout C dan format file?
22. Mengapa periksa len sebelum checksum?
23. Mengapa decode menunda menulis out?
24. Apakah checksum sum mendeteksi semua dua perubahan?
25. Apa arti flag >1?
26. Mengapa cast signed ke uint16_t saat encode sah?
27. Mengapa decode kurangi 65536 sebelum cast signed?
28. Apa risiko realloc langsung ditaruh pada pointer lama?
29. Mengapa ukuran dikalikan sesudah pemeriksaan?
30. Kapankah append menulis len?
31. Apa precondition pointer output encode?
32. Mengapa EOF setelah 3 byte berbeda dari EOF sebelum membaca byte?
33. Apakah fflush menjamin persistensi crash?
34. Apakah tmpfile test menguji power failure?
35. Apa risiko operasi append concurrent?
36. Bagaimana satu owner melindungi koleksi?
37. Apakah benchmark rata-rata memberi P99?
38. Apa informasi compiler yang harus disimpan?
39. Apakah build berhasil membuktikan file decoder benar?
40. Apa beda failure path ditinjau dan diuji injeksi?

## Pembahasan latihan

1. 1 0 1 0 0 0 2; checksum sisa jumlah enam byte.
2. 1 0 2 255 255 1 2; checksum sisa jumlah enam byte.
3. 1 1 0 255 252 0 253; checksum sisa jumlah enam byte.
4. 1 255 255 127 255 1 126; checksum sisa jumlah enam byte.
5. 1 4 0 128 0 1 134; checksum sisa jumlah enam byte.
6. 1 0 17 4 0 0 22; checksum sisa jumlah enam byte.
7. 1 0 255 254 212 1 211; checksum sisa jumlah enam byte.
8. 1 16 0 0 123 0 140; checksum sisa jumlah enam byte.
9. 1 0 42 0 2 1 46; checksum sisa jumlah enam byte.
10. 1 0 9 255 247 0 0; checksum sisa jumlah enam byte.
11. 4, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
12. 4, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
13. 8, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
14. 16, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
15. 16, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
16. 32, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
17. 32, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
18. 64, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
19. 16, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
20. 32, dengan doubling ketika penuh (anggap alokasi sukses dan tidak overflow).
21. Layout bisa padding/endian host; format file menentukan byte posisi secara eksplisit.
22. Mencegah membaca byte yang tidak tersedia.
23. Menjaga failure atomicity.
24. Tidak, perubahan berlawanan dapat membatalkan.
25. Ada bit yang dilarang oleh kontrak.
26. Konversi ke unsigned mengikuti modulo 65536.
27. Membentuk nilai signed matematis di rentang, menghindari narrowing unsigned out-of-range.
28. Jika gagal, return null dan pointer alokasi lama hilang dari variabel.
29. Mencegah wrap ukuran dan alokasi terlalu kecil.
30. Setelah record berhasil disimpan.
31. Non-null dan menunjuk area minimal tujuh octet yang writable.
32. Yang pertama record terpotong, kedua akhir normal.
33. Tidak; OS/filesystem sync terpisah.
34. Tidak.
35. Race pada len/cap/data dan realloc mengganti alamat.
36. Produsen mengirim copy lewat mekanisme synchronized, satu owner melakukan perubahan.
37. Tidak.
38. Identitas compiler, versi, flags dan revision source.
39. Tidak, harus menjalankan test dengan expected output.
40. Tinjauan menganalisis kode/kontrak, injeksi memicu kegagalan runtime yang benar-benar diperiksa.

## Evaluasi proyek

1. Encode ID=0x1234, quarter_units=-2, flag=1. Hitung checksum.
2. Buktikan satu perubahan octet terdeteksi checksum model.
3. Beri dua perubahan yang tak terdeteksi checksum tetapi lolos kontrak.
4. Decode raw=32768 dan raw=65535 menurut signed16.
5. Buktikan failure atomicity decode untuk len salah dan checksum buruk.
6. Array cap=8,len=8, append record. Apa perubahan ketika sukses/gagal alokasi?
7. Aliran berisi 21 byte frame valid dan 2 trailing byte. Status pembacaan.
8. Jelaskan batas public API ketika pointer dst menunjuk kapasitas kurang dari tujuh.
9. Apa bukti yang dibutuhkan sebelum mengklaim thread safe?
10. Sebutkan empat gate sebelum menyebut prototipe bisa dipakai belajar.

## Pembahasan evaluasi

1. Byte 1,18,52,255,254,1; jumlah581, sisa69; frame 1 18 52 255 254 1 69.
2. Perubahan d berada antara -255 dan 255 dan bukan nol, sehingga d tidak kongruen nol modulo256. Jika checksum byte berubah sendiri, pembanding juga gagal.
3. Dalam dua byte ID, tambah satu pada satu byte dan kurangi satu pada byte lain dalam rentang, versi serta flag tetap. Jumlah tetap sama.
4. 32768−65536=−32768, 65535−65536=−1.
5. Kedua jalur return false sebelum assignment *out=next; dengan input/output valid pada precondition, nilai output tidak diubah.
6. Sukses cap16,len9 dan data mungkin berpindah. Gagal tetap cap8,len8,pointer lama; realloc hasil sementara.
7. Tiga RECORD_OK, kemudian RECORD_TRUNCATED, bukan RECORD_END untuk trailing tersebut.
8. Precondition dilanggar. Parameter pointer sendiri tidak membawa kapasitas; ubah API menerima length atau dokumentasikan syarat dan validasi di caller.
9. Aturan ownership/mutex, happens-before, semua jalur error, pengujian kompetisi/alat; finite test bukan bukti semua schedule.
10. Build dan runtime tested, input batas termasuk corrupted frame, error contract, dokumen/ledger jelas. Produksi membutuhkan validasi tambahan.

Target 24/30. Jika gagal, ulangi kontrak format, pointer dan failure path sebelum mencoba proyek lebih besar.

## Kredit dan batas

- K23 WG14 N3096 §§6.3.1.3,6.5,7.22,7.23,7.24.3 dan N1570 baseline; format orisinal, pemeriksaan integer dan file berdasar kontrak.
- K34 OSTEP v1.10 actual [File and Directories](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) dan bab file system/crash yang dialokasikan CSP11; [Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf) dasar ownership/thread. Model proyek tidak menyalin program sumber. K35 CS:APP official resources actual model sistem dan pengujian; akses buku penuh tidak diklaim.
- Kode bermarker masuk gate compiler C17; versi/perintah/outcome dicatat CI. Tidak mengklaim alokasi failure injection, data-race sanitizer, crash test, network atau perangkat keras yang belum dilakukan.
