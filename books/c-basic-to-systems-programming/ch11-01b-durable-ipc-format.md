# Bab 11.1 B — Durability, komunikasi lokal dan format data

Bagian lalu membedakan descriptor, stream dan penyimpanan. Sekarang kita memperluasnya menjadi kontrak yang dapat dipakai untuk menyimpan data dengan aman, berkomunikasi dan membaca format data yang rusak tanpa menimbulkan undefined behavior.

## CSP11.06 — Cache, fsync, crash consistency dan atomic rename

Cache adalah salinan data sementara yang mempercepat akses. *Durability* (daya tahan data) berarti suatu hasil tetap dapat diperoleh setelah jenis kegagalan yang ditentukan. Kita perlu menyebutkan jenis kegagalannya: proses mati, OS crash, daya hilang, atau kerusakan media adalah keadaan berbeda.

Untuk FILE, fflush menyerahkan data buffer pustaka ke lingkungan I/O. Untuk descriptor file pada Linux, fsync meminta sinkronisasi data file dan metadata ke perangkat penyimpanan, lalu memeriksa respons. fdatasync mempunyai cakupan metadata yang diperlukan untuk pembacaan kembali, bukan semua metadata. Jika ada error, perlakukan hasil durability sebagai gagal atau tidak pasti.

fsync file tidak otomatis menyinkronkan perubahan nama pada direktori. Pada Linux, strategi penggantian file di filesystem yang mendukung operasi tersebut:

1. Buat file sementara unik pada direktori tujuan yang sama.
2. Tulis konten baru secara lengkap, periksa hasil.
3. Jika memakai stdio, fflush; lalu fsync file dan periksa.
4. Tutup dan periksa hasil sesuai aturan target.
5. rename file sementara ke nama tujuan secara atomik.
6. fsync direktori untuk meminta durability entri nama dan periksa hasil.

Dalam operasi rename yang didukung pada filesystem yang sama, pembaca nama tujuan melihat nama lama atau baru, bukan keadaan nama tujuan hilang selama penggantian. Descriptor yang sudah membuka objek lama tetap merujuk ke objek lama. Atomic rename adalah atomisitas perubahan namespace, bukan transaksi seluruh sistem file atau bukti daya tahan setelah crash. Rename lintas filesystem dapat gagal EXDEV.

Jika program crash sebelum rename, target lama masih diharapkan menjadi referensi publik dalam model. Jika crash setelah rename namun sebelum direktori sync, status tahan crash tidak boleh dijanjikan. Error setelah rename sulit dibatalkan: jangan mengatakan rollback berhasil tanpa bukti.

*Crash consistency* berarti struktur data tetap dalam keadaan yang dapat dipulihkan menurut protokol saat kegagalan terjadi. OSTEP membahas FSCK (pemeriksa filesystem) dan journaling. Journal menyimpan informasi transaksi yang diperlukan, menandai commit sesuai aturan, dan membantu pemulihan. Copy-on-write mempunyai strategi berbeda: tulis struktur baru dan publikasikan akar baru secara terkoordinasi. Keduanya tidak otomatis memberi backup dari kegagalan media atau logika aplikasi.

Test berikut hanya menguji penggantian nama dan identitas descriptor pada folder privat sementara. Ia memeriksa fsync, tetapi tidak memutus daya dan tidak mengklaim crash consistency.

<!-- posix-test: csp11-rename-replacement -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(void) {
    char dir[] = "./csp11-replace-XXXXXX";
    assert(mkdtemp(dir) != NULL);
    char target[128], temp[128];
    int n = snprintf(target, sizeof target, "%s/current", dir);
    assert(n > 0 && (size_t)n < sizeof target);
    n = snprintf(temp, sizeof temp, "%s/staged", dir);
    assert(n > 0 && (size_t)n < sizeof temp);
    int oldfd = open(target, O_CREAT|O_EXCL|O_RDWR, 0600);
    assert(oldfd >= 0);
    assert(write(oldfd, "A", 1) == 1);
    int newfd = open(temp, O_CREAT|O_EXCL|O_WRONLY, 0600);
    assert(newfd >= 0);
    assert(write(newfd, "B", 1) == 1);
    assert(fsync(newfd) == 0);
    assert(close(newfd) == 0);
    assert(rename(temp, target) == 0);
    int dirfd = open(dir, O_RDONLY|O_DIRECTORY);
    assert(dirfd >= 0);
    assert(fsync(dirfd) == 0);
    assert(close(dirfd) == 0);
    int current = open(target, O_RDONLY);
    assert(current >= 0);
    char c;
    assert(read(current, &c, 1) == 1 && c == 'B');
    assert(lseek(oldfd, 0, SEEK_SET) == 0);
    assert(read(oldfd, &c, 1) == 1 && c == 'A');
    assert(close(current) == 0);
    assert(close(oldfd) == 0);
    assert(unlink(target) == 0);
    assert(rmdir(dir) == 0);
    return 0;
}
```

O_DIRECTORY dan directory fsync di sini ditargetkan Linux; bila filesystem CI tidak mendukung fsync direktori, test gagal sebagai batas lingkungan, bukan bukti rename tidak atomik.

**Landasan pengetahuan.** Test normal tidak dapat membuktikan kondisi setelah power loss. Uji kegagalan harus memakai lingkungan yang terisolasi, model restart dan invariant recovery, bukan memutus daya komputer sehari-hari.

## CSP11.07 — Pipe, redirection dan bounded IPC

IPC berarti *inter-process communication* atau komunikasi antarproses. Pipe adalah saluran byte searah. POSIX pipe memberi dua descriptor: read end dan write end. Data dimasukkan pada write end dan dibaca berurutan pada read end.

Pipe memiliki kapasitas terbatas. Jika penuh, write blocking dapat menunggu pembaca. Jika kosong namun ada writer, read blocking dapat menunggu data. Jika semua write end ditutup dan buffer kosong, read memberi EOF. Menyisakan satu salinan write end pada proses yang tidak menggunakannya dapat menyebabkan pembaca menunggu terus.

Redirection berarti pengalihan stream. Shell dapat mengganti descriptor stdin (0), stdout (1) atau stderr (2) sebelum menjalankan program. dup2 memasang referensi descriptor ke nomor tujuan, menggantikan descriptor lama sesuai kontraknya. Ini bukan manipulasi isi file, tetapi perubahan hubungan handle.

POSIX menjamin aturan atomisitas penulisan pipe sampai PIPE_BUF dengan syarat yang relevan; penulisan yang lebih besar dapat bercampur antarwriter. Bahkan satu write atomik bukan berarti satu read mengembalikan tepat satu pesan. Pipe adalah stream byte; aplikasi perlu framing bila membutuhkan batas pesan.

Contoh berikut menggunakan pipe, fork, dup2 dan waitpid untuk komunikasi lokal, tanpa menjalankan perintah luar atau mengakses jaringan. Child menulis lima byte dan menutup stdout yang dialihkan. Parent menutup write end, membaca hingga EOF, lalu memeriksa exit status.

<!-- posix-test: csp11-pipe-redirection -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <errno.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int f[2];
    assert(pipe(f) == 0);
    pid_t child = fork();
    assert(child >= 0);
    if (child == 0) {
        if (close(f[0]) != 0) _exit(1);
        if (dup2(f[1], STDOUT_FILENO) == -1) _exit(2);
        if (f[1] != STDOUT_FILENO && close(f[1]) != 0) _exit(3);
        const char msg[] = "hello";
        size_t done = 0;
        while (done < sizeof msg - 1) {
            ssize_t n = write(STDOUT_FILENO, msg + done,
                              sizeof msg - 1 - done);
            if (n > 0) done += (size_t)n;
            else if (n < 0 && errno == EINTR) continue;
            else _exit(4);
        }
        if (close(STDOUT_FILENO) != 0) _exit(5);
        _exit(0);
    }
    assert(close(f[1]) == 0);
    char got[8] = {0};
    size_t used = 0;
    for (;;) {
        assert(used < sizeof got);
        ssize_t n = read(f[0], got + used, sizeof got - used);
        if (n > 0) used += (size_t)n;
        else if (n == 0) break;
        else if (errno != EINTR) assert(0);
    }
    assert(close(f[0]) == 0);
    int status;
    pid_t w;
    do { w = waitpid(child, &status, 0); } while (w < 0 && errno == EINTR);
    assert(w == child);
    assert(WIFEXITED(status) && WEXITSTATUS(status) == 0);
    assert(used == 5 && memcmp(got, "hello", 5) == 0);
    return 0;
}
```

Dalam kode ini stdin/stdout/stderr pada proses test diasumsikan descriptor biasa yang sudah terbuka. _exit pada child menghindari flush ulang buffer stdio milik proses parent. Untuk proses lebih kompleks, close-on-exec dan kontrol descriptor warisan penting. Jangan menunggu writer selesai sebelum mulai menguras pipe untuk data besar: writer dapat tertahan oleh kapasitas pipe dan parent tertahan menunggu writer.

*Backpressure* adalah penahanan laju produsen ketika konsumen tidak cukup cepat. Batas buffer memaksa sistem menentukan kebijakan: tunggu, laporkan penuh, atau buang data secara eksplisit sesuai kebutuhan; kehilangan diam-diam bukan kebijakan yang aman.

## CSP11.08 — TCP/UDP, socket API dan framing

Socket adalah endpoint komunikasi. Dalam POSIX, socket menghasilkan descriptor dengan domain dan tipe. TCP menyediakan aliran byte tersambung dan berurutan; UDP menyediakan datagram, yaitu unit pesan tersendiri, tanpa jaminan semua datagram sampai atau terurut.

Untuk TCP, server konseptual membuat socket, bind alamat/port, listen, accept koneksi, lalu berkomunikasi dengan descriptor koneksi. Client membuat socket dan connect. Pada UDP, aplikasi umumnya memakai sendto/recvfrom dengan alamat peer, atau dapat memakai socket UDP yang di-connect untuk menentukan peer. UDP connect tidak berarti handshake dan reliabilitas TCP.

TCP tidak mempertahankan batas write. Satu send 100 byte dapat dibaca sebagai 30 lalu 70. Dua send kecil dapat dibaca bersamaan. recv mengembalikan nol pada koneksi stream yang peer-nya menutup arah kirim secara teratur, tetapi nol dapat pula berkaitan dengan permintaan nol byte; aturan datagram berbeda, datagram kosong sah.

Framing berarti menentukan batas pesan dalam stream. Misalnya protokol memakai header panjang 2 byte big-endian. Setiap pesan memiliki 2 byte header diikuti payload sejumlah yang ditetapkan.

Jika data 00 03 41 42 43 dikirim melalui TCP, receiver bisa melihat potongan 00, 03 41, lalu 42 43. Parser perlu state: kumpulkan dua byte header, hitung n=3, kumpulkan seluruh tiga byte, baru keluarkan satu pesan.

Jika header menetapkan maksimum 1024 byte, nilai 65535 ditolak sebelum alokasi. Saat EOF tiba di tengah header/payload, laporkan pesan terpotong. Jika payload nol diperbolehkan, 00 00 menghasilkan pesan kosong, bukan EOF stream.

UDP mempertahankan batas datagram, tetapi jika receive buffer terlalu kecil, pesan bisa terpotong/dibuang sisanya sesuai API dan flag. Pengiriman UDP berhasil pada pengirim tidak membuktikan penerima mendapat data. TCP mengatur reliabilitas stream, tetapi bukan bukti aplikasi peer telah memproses atau menyimpan data. ACK tingkat aplikasi diperlukan jika kontrak membutuhkan bukti itu.

Untuk pengujian ini kita hanya memakai model chunk sequence di memori. Loopback 127.0.0.1 secara konseptual memungkinkan komunikasi pada host sendiri, tetapi tidak ada socket atau lalu lintas jaringan yang dibuat pada test bab ini.

**Landasan pengetahuan.** Kontrak transport, protokol aplikasi, dan keberhasilan bisnis adalah tiga lapisan berbeda. Jangan menggunakan hasil send sebagai bukti operasi aplikasi terpenuhi.

## CSP11.09 — Robust serialization dan endian-safe I/O

Serialisasi adalah konversi data ke urutan byte yang ditetapkan. Deserialize membaliknya setelah memvalidasi bentuk. Menulis struct C langsung dengan fwrite bukan format pertukaran yang stabil: padding, ukuran tipe, endianness dan representasi dapat berbeda.

Tentukan format byte secara eksplisit. Contoh format satu record:

| Offset | Arti |
| --- | --- |
| 0–1 | Magic bytes 4D 4D (identitas format) |
| 2 | Versi, harus 1 |
| 3–4 | Panjang payload unsigned big-endian |
| 5–akhir | Payload, maksimal 4 byte pada model |

Big-endian berarti byte paling signifikan dahulu. Untuk 513, dua byte 02 01:

```math
2\cdot256+1=513
```

Gunakan operasi dengan tipe unsigned yang cukup lebar dan validasi panjang sebelum mengakses buffer. Misal n total minimal 5. Periksa dahulu n>=5, kemudian payload length sama dengan n−5 dan maksimum 4. Jangan menghitung n−5 sebelum memastikan n>=5, karena size_t unsigned dapat wrap.

Kode C17 berikut menyusun record dan mendekode tanpa cast pointer ke struct, tanpa akses melewati batas. Test menggunakan golden bytes dan input terpotong, versi salah, ukuran terlalu besar, magic salah, dan payload nol.

<!-- c17-test: csp11-record-format -->
```c
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <string.h>

enum { HEADER = 5, LIMIT = 4 };

static size_t encode(unsigned char *out, size_t cap,
                     const unsigned char *data, size_t len) {
    if (len > LIMIT || cap < HEADER || len > cap - HEADER) return 0;
    out[0] = 0x4d; out[1] = 0x4d; out[2] = 1;
    out[3] = (unsigned char)(len / 256u);
    out[4] = (unsigned char)(len % 256u);
    if (len != 0) memcpy(out + HEADER, data, len);
    return HEADER + len;
}

static int decode(const unsigned char *in, size_t n,
                  unsigned char *out, size_t cap, size_t *len) {
    if (n < HEADER || in[0] != 0x4d || in[1] != 0x4d || in[2] != 1)
        return 0;
    uint32_t wanted = (uint32_t)in[3] * 256u + (uint32_t)in[4];
    if (wanted > LIMIT || wanted > cap || wanted != n - HEADER)
        return 0;
    if (wanted != 0) memcpy(out, in + HEADER, (size_t)wanted);
    *len = (size_t)wanted;
    return 1;
}

int main(void) {
    const unsigned char data[] = {0x00, 0xff, 0x41};
    const unsigned char golden[] = {0x4d,0x4d,1,0,3,0,0xff,0x41};
    unsigned char buf[9], out[4] = {0};
    size_t n = encode(buf, sizeof buf, data, sizeof data);
    assert(n == sizeof golden && memcmp(buf, golden, n) == 0);
    size_t len = 99;
    assert(decode(buf, n, out, sizeof out, &len));
    assert(len == sizeof data && memcmp(data,out,len) == 0);
    for (size_t i=0;i<n;i++) {
        len = 99;
        assert(!decode(buf,i,out,sizeof out,&len) && len == 99);
    }
    buf[2] = 2;
    assert(!decode(buf,n,out,sizeof out,&len));
    buf[2] = 1; buf[3] = 0xff;
    assert(!decode(buf,n,out,sizeof out,&len));
    buf[3] = 0; buf[0] = 0;
    assert(!decode(buf,n,out,sizeof out,&len));
    assert(encode(buf,4,data,sizeof data) == 0);
    n = encode(buf,sizeof buf,NULL,0);
    assert(n == HEADER && decode(buf,n,out,sizeof out,&len) && len == 0);
    return 0;
}
```

Kontrak pointer: buffer valid untuk panjang yang diberikan; encode input/output tidak overlap bila len>0, demikian pula decode. Contoh menargetkan platform dengan octet 8-bit dan uint32_t yang tersedia (Linux CI). Ia tidak mendefinisikan format teks locale. Jika payload adalah UTF-8, tambahkan validasi UTF-8 terpisah. Decoder record lengkap di atas baru dipanggil setelah framing menyediakan satu record utuh; jangan menggunakan parser sebagai pengganti framing stream.

## CSP11.10 — Logging, diagnostics dan reproducible file-format tests

Log adalah catatan kejadian. Diagnostic memberi informasi yang membantu mengisolasi penyebab kegagalan. Reproducible berarti pengujian dapat diulang dari input, versi, langkah dan hasil yang diketahui.

Format log sebaiknya membedakan stage, status, offset, jumlah yang diminta dan jumlah aktual, tanpa menumpahkan data pengguna yang sensitif. Misal decoder menolak record karena header panjang 3 tetapi payload hanya 2. Log yang berguna mencatat stage=decode, expected=3, actual=2, status=truncated.

Perhatikan tiga kelas pengujian:

- Golden test membandingkan byte yang dihasilkan dengan byte acuan yang ditulis independen.
- Roundtrip menguji decoder(encoder(x))=x untuk domain yang ditentukan.
- Negative test menguji kegagalan input rusak atau melanggar batas.

Roundtrip saja tidak cukup. Encoder dan decoder yang sama-sama membalik endianness dari spesifikasi tetap bisa lolos roundtrip, tetapi golden test mendeteksinya. Negative test memeriksa bahwa kegagalan tidak mengubah output publik atau menyebabkan akses ilegal.

Test format di atas memeriksa setiap prefix terpotong serta versi, panjang dan magic. Tambahkan kasus trailing byte, kapasitas output kurang, batas panjang maksimum dan input kosong. Catat compiler/flag yang benar-benar digunakan, input hex, dan exit status. Sanitizer dapat membantu menemukan akses di luar batas pada jalur yang teruji, tetapi bukan pembuktian semua input.

Ketika error I/O terjadi, pertahankan bukti error awal, jangan mencetak sukses setelah cleanup gagal, dan jangan mencampur data biner ke stdout jika stdout digunakan untuk protokol. Diagnostic dapat diarahkan ke stderr atau log terstruktur.

**Landasan pengetahuan.** Hasil pengujian harus memuat lingkungan dan cakupannya. Tidak ada klaim reliability jaringan, persistence power-loss, atau pengukuran performa dari tes program lokal yang singkat.


## Latihan (40 soal)

1. Apakah fflush sama dengan fsync?
2. fsync file sukses, direktori belum disinkronkan. Apa belum dijamin?
3. Rename lintas filesystem dapat gagal dengan error apa?
4. Apakah descriptor lama berubah menunjuk file baru setelah rename replacement?
5. Crash sebelum rename. Apakah konten staging sudah menjadi target publik?
6. Crash setelah rename tetapi sebelum directory fsync. Apa kesimpulan?
7. Apa peran journal?
8. Apakah journaling pengganti backup?
9. Pipe kosong, writer masih terbuka. read blocking dapat apa?
10. Pipe kosong, semua writer tutup. read nonzero request?
11. Mengapa parent perlu close write end?
12. Apa fungsi dup2(fd,1)?
13. Apakah satu write atomik PIPE_BUF selalu satu read?
14. Pipe penuh, writer blocking, parent wait sebelum baca: risiko?
15. Apa fungsi waitpid?
16. Mengapa bounded buffer membutuhkan backpressure?
17. TCP mengirim 12 byte, recv 4. Sisa?
18. Dua send TCP masing-masing 5. Apakah recv wajib dua kali 5?
19. Header panjang 00 04, payload dua byte lalu EOF. Hasil?
20. Header 00 00 dan panjang nol diizinkan. Apa artinya?
21. Siapa memakai listen dan accept?
22. UDP connect apakah sama dengan handshake TCP?
23. UDP send sukses menjamin penerima menyimpan data?
24. Buffer UDP lebih kecil dari datagram. Apa risiko?
25. Ubah nilai 258 ke header big-endian 2 byte.
26. Decode 01 00 sebagai panjang big-endian.
27. Mengapa fwrite struct tidak format portabel?
28. Record format contoh dengan n=4. Valid?
29. Record header length=4, total 8. Valid?
30. Magic salah tetapi panjang cocok. Valid?
31. Mengapa cek n>=HEADER sebelum n−HEADER?
32. Kapan memcpy boleh untuk encode/decode contoh?
33. Apa arti golden byte test?
34. Encoder/dekoder sama-sama little-endian padahal spec big-endian. Roundtrip?
35. Apakah sanitizer membuktikan semua input aman?
36. Apa yang dicatat saat payload terpotong?
37. Output biner lewat stdout, log di mana?
38. Mengapa dokumentasikan compiler/flag?
39. Jika cleanup gagal, boleh lapor sukses total?
40. Sebutkan tiga kasus negatif record.

## Evaluasi (10 soal)

Target 32/40, masing-masing 4 poin: konsep 1, metode 2, batas/hasil 1.

1. Susun urutan replacement file tahan crash sesuai dukungan Linux.
2. Apa bedanya atomic rename dan durable rename?
3. Dua proses memiliki write end pipe. Satu tutup, buffer kosong. EOF?
4. Parent harus mengirim 1 MiB dan child menerima melalui pipe kapasitas kecil. Bagaimana mencegah deadlock?
5. TCP menerima chunk 00,03 41,42 43,00 00. Parser mengeluarkan apa jika panjang nol sah?
6. Mengapa TCP send sukses tidak sama dengan ACK bisnis?
7. Record payload 01 02 03 dari format contoh. Golden bytes?
8. Header panjang FF FF pada maksimum 4. Kapan reject?
9. Rancang tiga tes komplementer untuk endianness, kerusakan input dan roundtrip.
10. Apakah test rename normal membuktikan power loss? Bagaimana perluasan bukti?

## Solusi latihan

1. Tidak; lapisan pustaka vs sinkronisasi file pada OS.
2. Durability entri nama.
3. EXDEV.
4. Tidak; tetap objek lama.
5. Belum; target lama masih referensi publik pada model.
6. Namespace saat berjalan berubah, durability setelah restart belum terjamin.
7. Mencatat informasi transaksi untuk recovery sesuai protokol.
8. Tidak.
9. Menunggu data.
10. 0, EOF.
11. Agar reader dapat melihat EOF setelah writer lain tutup.
12. Pasang fd ke nomor stdout; bukan menyalin isi.
13. Tidak; stream tidak mempertahankan batas pesan.
14. Deadlock tunggu writer dan ruang pipe.
15. Menunggu/mengambil status child tertentu.
16. Untuk mencegah pertumbuhan/kebocoran data tanpa batas; pilih kebijakan saat penuh.
17. 8 byte belum dibaca dari stream.
18. Tidak.
19. Truncated, tidak mengeluarkan pesan lengkap.
20. Pesan kosong.
21. Server TCP konseptual, pada socket pendengar.
22. Tidak; UDP menetapkan peer default.
23. Tidak.
24. Truncation dan sisa datagram dapat hilang sesuai API.
25. 01 02.
26. 256.
27. Padding, ukuran tipe, endian dan representasi dapat berbeda.
28. Tidak, header minimal 5 byte.
29. Tidak, payload aktual 3.
30. Tidak.
31. Mencegah unsigned wrap.
32. Buffer sah, cukup besar dan tak overlap ketika panjang nonnol.
33. Bandingkan hasil dengan byte acuan independen.
34. Dapat lolos; golden test mendeteksi.
35. Tidak, memeriksa jalur yang dieksekusi.
36. Stage, panjang harapan/aktual, status; jangan data sensitif.
37. stderr atau saluran terpisah.
38. Reproduksi dan atribusi hasil uji.
39. Tidak; status akhir harus mencerminkan kegagalan.
40. Header terpotong, versi salah, panjang melebihi limit (atau trailing/magic).

## Solusi evaluasi

1. Temp unik satu direktori, tulis lengkap/flush, fsync file, close check, rename, fsync direktori, laporkan error.
2. Atomic berkaitan observasi namespace selama operasi; durable memastikan recovery setelah kegagalan sesuai sync/perangkat.
3. Belum; writer lain masih terbuka.
4. Consumer menguras secara concurrent; tutup ujung yang tak dipakai, jangan wait child sebelum transfer memungkinkan selesai.
5. Pesan ABC dan satu pesan kosong; kumpulkan header/payload lintas chunk.
6. Transport belum membuktikan peer memproses atau commit data; butuh response aplikasi.
7. 4D 4D 01 00 03 01 02 03.
8. Setelah header lengkap, sebelum alokasi atau pembacaan payload.
9. Golden byte multi-byte, negative truncation/length/versi, roundtrip nilai batas. Ketiganya memeriksa properti berbeda.
10. Tidak; perlu simulasi/injeksi crash terisolasi, restart, invariant recovery, perangkat/FS yang ditentukan.

## Kredit dan batas sumber

- K34 [OSTEP v1.10 Ch42 Crash Consistency: FSCK and Journaling](https://pages.cs.wisc.edu/~remzi/OSTEP/file-journaling.pdf), §§42.1–42.3, dan Ch39 untuk operasi file.
- K38 Linux man-pages 6.20: [fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html), [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html), [pipe(7)](https://man7.org/linux/man-pages/man7/pipe.7.html), [tcp(7)](https://man7.org/linux/man-pages/man7/tcp.7.html), [udp(7)](https://man7.org/linux/man-pages/man7/udp.7.html): perilaku Linux, bukan semua platform. Halaman langsung POSIX.1-2024 Open Group tidak terbaca pada audit ini.
- K23 [WG14 N3096 §§6.2.6, 7.23, 7.26](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf): representasi objek, I/O dan operasi byte (subset C17 pada contoh). Skema record, kode, pengujian dan soal original.

Tidak ada koneksi jaringan, penulisan file di luar folder privat test, injeksi crash, atau klaim durability daya hilang. Assertion test harus aktif. Test Linux menggunakan filesystem yang mendukung fsync direktori.
