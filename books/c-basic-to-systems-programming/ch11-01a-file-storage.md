# Bab 11.1 A — File, stream, descriptor dan penyimpanan

Data pada register atau heap tidak otomatis bertahan ketika program berakhir. Sistem operasi menyediakan abstraksi file untuk memenuhi kebutuhan penyimpanan dan komunikasi. Kita akan mempelajari antarmuka ISO C dan POSIX secara terpisah.

Contoh kode bertanda pengujian di sini mandiri, menggunakan file sementara milik program sendiri. POSIX bukan bagian wajib dari ISO C; contoh POSIX ditujukan lingkungan Linux/POSIX dengan compiler C17. Hasil pada sistem lain perlu diverifikasi.

## CSP11.01 — File descriptor, stream dan buffering

*File* adalah objek data yang dibuka melalui sistem operasi. *Descriptor* berarti pengenal: pada POSIX, file descriptor adalah bilangan bulat nonnegatif yang merujuk pada entri descriptor proses. Entri itu merujuk ke open file description, yang antara lain menyimpan offset dan flag status. Dua descriptor bisa merujuk pada open file description yang sama, misalnya setelah dup, tanpa menjadi dua salinan file.

*Stream* berarti aliran. Dalam ISO C, objek FILE mengelola keadaan antarmuka stdio: buffering, indikator posisi, EOF, kesalahan dan aspek lain. Pada POSIX, stream file biasa umumnya memiliki descriptor di bawahnya; ISO C tidak menetapkan konsep descriptor.

Buffering menampung data sementara. Jika program menulis banyak potongan kecil dengan fwrite, pustaka bisa menggabungkannya sebelum meminta I/O sistem operasi. Buffer pustaka berbeda dari cache kernel dan cache perangkat penyimpanan. Flush buffer pustaka tidak dengan sendirinya berarti data sudah tahan kehilangan daya.

Ukuran buffer 4096 byte dapat menampung 128 potongan berukuran 32 byte:

```math
4096/32=128
```

Ini hitungan kapasitas, bukan jaminan tepat satu system call. Implementasi stdio dan mode buffering menentukan kapan flush terjadi.

Mode text vs binary dalam ISO C dapat memberi transformasi representasi yang berbeda, seperti baris baru pada beberapa platform. File format byte sebaiknya dibuka dengan mode binary. Di POSIX, pembeda b pada mode standar tidak mengubah perilaku biasa, tetapi tetap berguna untuk portabilitas C.

fread dan fwrite mengembalikan jumlah elemen, bukan jumlah byte kecuali size=1. Jika meminta 4 elemen masing-masing 8 byte dan hasil 3, tiga elemen lengkap telah dihitung. Jangan membaca elemen keempat sebagai data lengkap. Gunakan feof/ferror setelah hasil kurang untuk membedakan kondisi. Jangan memakai feof sebagai prediksi EOF sebelum melakukan baca.

Contoh berikut menunjukkan file sementara, byte nol di tengah data, hasil baca pendek dan indikator EOF.

<!-- c17-test: csp11-stdio-roundtrip -->
```c
#include <assert.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    const unsigned char src[] = {0x41, 0, 0xff, 0x42};
    unsigned char dst[8] = {0};
    FILE *f = tmpfile();
    assert(f != NULL);
    assert(fwrite(src, 1, sizeof src, f) == sizeof src);
    assert(fflush(f) == 0);
    assert(fseek(f, 0L, SEEK_SET) == 0);
    assert(fread(dst, 1, sizeof dst, f) == sizeof src);
    assert(feof(f) != 0);
    assert(ferror(f) == 0);
    assert(memcmp(src, dst, sizeof src) == 0);
    assert(fclose(f) == 0);
    return 0;
}
```

Kompilasi sebagai program C17 dengan assertion aktif (jangan gunakan NDEBUG pada test). tmpfile membuat file biner sementara yang dihapus menurut kontrak pustaka ketika ditutup normal. Kita tidak bergantung pada nama file global.

Ketika stream update mengizinkan baca dan tulis, arah operasi tidak boleh dibalik sembarang: perpindahan output ke input memerlukan fflush atau operasi positioning; perpindahan input ke output memerlukan positioning kecuali input menemui EOF. Contoh melakukan fflush dan fseek sebelum membaca.

**Landasan pengetahuan.** Nilai kembalian dan status memberikan bukti tentang operasi pada antarmuka itu. Data yang terlihat di buffer bukan jaminan telah disimpan secara persisten.

## CSP11.02 — open/read/write/close dan short I/O

POSIX open menerima pathname, flag akses dan bila diperlukan mode pembuatan. Jika sukses, hasilnya descriptor nonnegatif. Angka 0 juga valid; jangan memperlakukannya sebagai kegagalan. Kegagalan dilaporkan melalui -1 dan errno.

O_RDONLY, O_WRONLY, O_RDWR memilih akses. O_CREAT dapat menciptakan file; parameter mode wajib disediakan bila menggunakan O_CREAT. O_TRUNC dapat merusak isi file lama, maka jangan menggunakannya tanpa niat. O_EXCL bersama O_CREAT meminta pembuatan eksklusif.

read menerima descriptor, alamat buffer, jumlah yang diminta. Ia mengembalikan ssize_t: nilai positif menyatakan byte yang benar-benar dibaca, nol berarti EOF pada aliran byte yang relevan (untuk request dengan ukuran bukan nol), dan -1 menyatakan error. Satu read dapat mengembalikan data kurang karena tersisa sedikit, sinyal, atau karakteristik objek.

write juga mengembalikan banyak byte yang benar-benar diterima operasi. Jika program ingin memindahkan tepat n byte, ia harus mengakumulasi kemajuan, bukan menganggap hasil selalu sama dengan request.

Misal n=13 dan hasil berturut-turut 5, 3, 5. Offset buffer setelah tiap keberhasilan:

```math
0\longrightarrow5\longrightarrow8\longrightarrow13
```

Permintaan berikutnya harus menunjuk ke buffer+5, lalu buffer+8, dan masing-masing jumlah tersisa. Pointer hanya boleh bergerak dalam objek buffer dan batas akhir one-past yang sah.

Dengan descriptor seekable, operasi biasa mengubah offset open file description berdasarkan jumlah aktual. dup menghasilkan descriptor baru ke description yang sama; perubahan posisi dari satu dapat terlihat melalui yang lain. Dua open terpisah pada file yang sama umumnya memiliki open file description terpisah.

close melepaskan descriptor. Jangan gunakan kembali bilangan descriptor lama sebagai bukti identitas objek; sistem dapat menggunakan ulang angka itu. close tidak menjamin data file tahan crash.

**Landasan pengetahuan.** Kita harus membaca kontrak objek (file biasa, pipe, socket) dan nilai kembalian. Hasil pendek bukan otomatis error, dan nol pada read berukuran nol bukan bukti EOF.

## CSP11.03 — errno, EINTR, partial write dan cleanup

errno adalah indikator kesalahan pada antarmuka tertentu. Ia bermakna setelah fungsi memberi indikasi gagal yang sesuai kontraknya; nilai lama dapat tetap ada setelah sukses. Jangan memeriksa errno saja.

EINTR berarti operasi dapat gagal karena gangguan sinyal sebelum transfer yang dilaporkan. Jika write atau read telah memindahkan beberapa byte dan mengembalikan jumlah positif, majukan offset sebanyak jumlah itu. Jika hasil -1 dan errno==EINTR, retry sesuai kontrak fungsi yang bersangkutan.

Untuk descriptor blocking biasa, loop write_all:

1. Simpan offset kemajuan d, awal 0.
2. Jika d<n, write dari buffer+d dengan ukuran n−d yang masih representable.
3. Jika hasil positif, tambahkan hasil ke d.
4. Jika -1/EINTR, ulangi tanpa menambah d.
5. Jika error lain atau hasil nol tanpa kemajuan, berhenti dan laporkan kegagalan.

EAGAIN/EWOULDBLOCK pada nonblocking I/O bukan permintaan busy-loop tak terbatas; perlu readiness dan kebijakan waktu yang sesuai. Kode belajar berikut hanya untuk file blocking kecil; tidak mengklaim pengujian sinyal atau filesystem penuh.

<!-- posix-test: csp11-fd-io -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static int write_all(int fd, const unsigned char *p, size_t n) {
    size_t done = 0;
    while (done < n) {
        size_t left = n - done;
        if (left > (size_t)SSIZE_MAX) left = (size_t)SSIZE_MAX;
        ssize_t r = write(fd, p + done, left);
        if (r > 0) done += (size_t)r;
        else if (r < 0 && errno == EINTR) continue;
        else {
            if (r == 0) errno = EIO;
            return -1;
        }
    }
    return 0;
}

int main(void) {
    char name[] = "./csp11-io-XXXXXX";
    int fd = mkstemp(name);
    assert(fd >= 0);
    assert(unlink(name) == 0);
    const unsigned char src[] = {0, 1, 2, 0xff, 4};
    unsigned char dst[8] = {0};
    assert(write_all(fd, src, sizeof src) == 0);
    assert(lseek(fd, 0, SEEK_SET) == 0);
    size_t done = 0;
    while (done < sizeof dst) {
        ssize_t n = read(fd, dst + done, sizeof dst - done);
        if (n > 0) done += (size_t)n;
        else if (n == 0) break;
        else if (errno != EINTR) assert(0);
    }
    assert(done == sizeof src);
    assert(memcmp(src, dst, done) == 0);
    int fd2 = dup(fd);
    assert(fd2 >= 0);
    assert(lseek(fd2, 1, SEEK_SET) == 1);
    assert(read(fd, dst, 1) == 1 && dst[0] == 1);
    assert(close(fd2) == 0);
    assert(close(fd) == 0);
    return 0;
}
```

mkstemp menggunakan nama unik, lalu unlink menghapus nama dari direktori selagi descriptor masih hidup. File tetap dapat dipakai sampai referensi terakhir ditutup. Test dijalankan di folder sementara yang dapat ditulis dan assertion aktif.

Untuk produksi, pisahkan cleanup dari pelaporan error. Simpan errno utama sebelum operasi cleanup yang mungkin mengubah errno, tutup setiap resource yang dimiliki tepat sekali, lalu laporkan error semula. Kegagalan write di tengah berarti awalan mungkin sudah tertulis; retry seluruh buffer dari awal dapat menduplikasi awalan.

Ada perbedaan penting pada close: Linux dapat melepaskan descriptor sebelum mengetahui error flush. Mengulang close secara membabi buta berisiko menutup descriptor lain yang sudah memakai nomor sama. Menurut catatan man-pages 6.20, POSIX.1-2024 menstandarkan bahwa descriptor tetap terbuka pada close yang gagal dengan EINTR, berbeda dari Linux; baca aturan platform target. Contoh Linux tidak retry close dan memeriksa hasilnya sekali.

**Kontra contoh.** Jika penulis mengirim 100 byte, hasil pertama 40 dan kedua gagal EIO, melaporkan bahwa tidak ada byte ditulis adalah salah. Kontrak operasi harus mengkomunikasikan apakah awalan dapat dipakai atau transaksi harus dianggap tidak lengkap.

## CSP11.04 — Seek, metadata, directory dan permission

*Seek* berarti berpindah posisi. lseek mengubah offset open file description pada objek seekable. SEEK_SET relatif awal, SEEK_CUR relatif posisi sekarang, SEEK_END relatif akhir file. Hasil sukses merupakan posisi baru, bukan isi byte.

Jika file berukuran 100 byte dan posisi 12, lseek(fd, -3, SEEK_CUR) menghasilkan posisi 9. Membaca 4 byte menghasilkan posisi 13 jika semua byte tersedia. Pipe tidak memiliki offset seekable; lseek pada pipe gagal ESPIPE.

Seek melewati EOF tidak otomatis memperbesar file. Jika kemudian menulis, gap yang belum tertulis dapat menjadi hole (area sparse) dan read pada gap memberi byte nol menurut semantik file regular POSIX. Jumlah blok yang benar-benar dialokasikan adalah masalah filesystem.

Metadata adalah data tentang data: ukuran, mode, kepemilikan, waktu, identitas inode dan tipe objek. fstat bekerja pada descriptor yang telah dibuka; stat bekerja pada pathname, sedangkan lstat memberi informasi tentang symbolic link itu sendiri. Jangan mengasumsikan pemeriksaan pathname diikuti open akan membuka objek yang sama jika pihak lain mengubah direktori antara keduanya.

Direktori memetakan nama ke entri file/objek. opendir/readdir/closedir dipakai untuk menelusuri entri. Urutan readdir bukan urutan alfabet yang dijamin. Jika program memerlukan urutan deterministik, kumpulkan dan urutkan sendiri. Nama file bukan identifier unik global: hard link berbeda dapat merujuk pada inode sama.

Mode izin klasik POSIX memiliki bit read, write dan execute untuk pemilik, grup dan pihak lain. Pada direktori, execute berarti izin menelusuri (search); read berarti membaca daftar nama; write mengizinkan perubahan entri dengan ketentuan lain. Mode 0640 berarti owner rw, group r, others tidak memiliki bit akses. Umask menyaring bit izin pembuatan. Jika mode diminta 0666 dan umask 0027:

```math
(0666)_8\ \mathrm{AND}\ (\mathrm{NOT}\ (0027)_8)=(0640)_8
```

Hak efektif dapat dipengaruhi ACL, kredensial dan kebijakan sistem; mode klasik tidak selalu seluruh jawabannya.

**Landasan pengetahuan.** Metadata pathname adalah snapshot, bukan janji tidak berubah. Gunakan descriptor yang dimiliki untuk memeriksa dan melakukan operasi pada objek yang sama bila kontrak menuntut identitas stabil.

## CSP11.05 — File-system layout, inode dan persistence

File system mengorganisasi penyimpanan menjadi data dan metadata. Model sederhana OSTEP vsfs memakai blok tetap dan wilayah superblock, bitmap inode/data, tabel inode serta blok data. Ini bukan layout universal ext4, XFS, ZFS atau filesystem lain.

*Inode* adalah identitas/struktur metadata file pada model Unix. Ia dapat menyimpan ukuran, tipe, izin, referensi blok atau extent, dan jumlah link. Nama biasanya tersimpan dalam entri direktori, bukan bagian dari identitas inode itu sendiri.

Jika sebuah filesystem hipotetis memakai blok 4096 byte dan file berukuran 9300 byte, kebutuhan blok data penuh atau sebagian:

```math
N=\left\lceil\frac{9300}{4096}\right\rceil=3
```

Ruang data teralokasi 12288 byte pada model tanpa sparse, kompresi atau alokasi khusus. Slack internal adalah 2988 byte. Metadata tidak termasuk angka tersebut.

Jika inode mempunyai 6 pointer langsung ke blok 4096 byte, jangkauan langsung adalah 24576 byte. Sebuah blok pointer tidak langsung berisi pointer 4 byte, berarti 1024 pointer. Jika inode juga memiliki satu pointer tidak langsung tunggal, rentang data yang bisa dijangkau dalam model:

```math
(6+1024)\cdot4096=4218880\text{ byte}
```

Mengakses blok di wilayah indirect dapat memerlukan membaca blok pointer dahulu; cache dapat mengurangi biaya aktual. Banyak filesystem memakai extent atau pohon, sehingga perhitungan ini bukan ukuran file maksimum universal.

Persistence berarti data diharapkan tetap ada melampaui durasi proses atau kehilangan daya sesuai kontrak perangkat. File system menerjemahkan operasi nama/offset menjadi operasi data dan metadata. Karena sebuah perubahan file sering mengubah beberapa blok, kegagalan di tengah dapat meninggalkan struktur konsisten atau tidak tergantung protokol recovery.

Contoh pembuatan file baru memerlukan alokasi inode, entri direktori, dan mungkin blok data. Jika bitmap menyatakan blok bebas tetapi inode menunjuk ke blok tersebut, invariant alokasi rusak. Ini menjelaskan mengapa persistence berbeda dari sekadar menulis byte ke RAM cache.

**Landasan pengetahuan.** Algoritme layout model dapat dihitung, tetapi data aktual filesystem hanya bisa diketahui melalui dokumentasi dan bukti observasi implementasi yang benar. Hindari mengubah filesystem atau disk nyata untuk latihan dasar.


## Latihan bertahap (40 soal)

1. Apakah fd 0 merupakan error open?
2. Apa beda descriptor dan FILE?
3. fread size=4, nmemb=5 mengembalikan 3. Berapa byte elemen lengkap?
4. Apakah fflush menjamin power-loss durability?
5. Buffer 2048 byte dan potongan 16 byte, muat berapa?
6. Mengapa feof sebelum read tidak dapat menentukan akhir?
7. Mengapa gunakan unsigned char untuk data byte?
8. Apa bedanya text/binary stream?
9. open dengan O_CREAT harus menyertakan apa?
10. Kapan O_TRUNC berbahaya?
11. read 8 byte mengembalikan 3. Apakah error?
12. write 10 byte mengembalikan 6. Permintaan berikutnya?
13. read nonzero request pada file biasa menghasilkan 0. Apa artinya?
14. Apakah dua descriptor hasil dup memiliki offset independen?
15. Apa hasil open -1?
16. Kenapa descriptor lama jangan digunakan sesudah close?
17. write hasil 4, errno lama EINTR. Apa dilakukan?
18. read -1/EINTR pada descriptor blocking. Apa kebijakan loop?
19. write 0 padahal masih 9 byte. Apa risiko loop?
20. write -1/EAGAIN nonblocking. Apa yang tidak tepat?
21. Transfer 12, hasil 5 lalu 2. Offset dan sisa?
22. Mengapa simpan errno sebelum cleanup?
23. Mengapa Linux close EINTR tidak diulang buta?
24. write 8 dari 12 lalu gagal. Apakah rollback otomatis?
25. Seek posisi 14 plus offset −6 SEEK_CUR. Posisi?
26. File 23 byte, SEEK_END−5. Posisi?
27. lseek pipe memberi apa?
28. Seek melampaui EOF tetapi tidak menulis. Ukuran berubah?
29. 0644 artinya?
30. Umask 0022 dan mode 0666. Izin klasik hasil?
31. Mengapa fstat dapat membantu stabilitas identitas?
32. Apakah readdir wajib urut alfabet?
33. File 4097 byte, blok 4096. Jumlah blok data tanpa sparse?
34. File 12000 byte, blok 4096. Slack internal?
35. Blok indirect 4096, pointer 8. Jumlah pointer?
36. 8 pointer langsung, blok 1024. Kapasitas langsung?
37. Hard link A dan B menunjuk inode sama. Apakah data otomatis dua salinan?
38. Apa peran inode bitmap?
39. Apa risiko inode menunjuk blok yang bitmap tandai bebas?
40. Apakah layout vsfs sama dengan semua filesystem?

## Evaluasi mandiri (10 soal)

Target minimal 32/40, tiap soal 4 poin: konsep 1, langkah 2, batas 1.

1. Bandingkan stream FILE, descriptor, open file description.
2. fwrite 3 elemen size 5, hasil 2. Berapa byte lengkap dan bagaimana cek error?
3. Tulis algoritma read_exact 10 byte dengan hasil 4, -1/EINTR, 6.
4. write 6,2,-1/EIO dari total 15. Apa yang dilaporkan?
5. Dua open berbeda ke file sama dan satu dup dari yang pertama. Siapa berbagi posisi?
6. File 20 byte, seek ke 50, tulis 1. Ukuran dan gap?
7. Jelaskan izin execute direktori dan mengapa tidak sama dengan eksekusi program.
8. Block 4096, inode 4 langsung dan satu indirect pointer 4 byte. Kapasitas model?
9. File 10000 byte, blok 1024. Alokasi dan slack?
10. Mengapa satu write sukses belum membuktikan inode dan data tahan crash?

## Solusi latihan

1. Tidak; error -1.
2. Descriptor adalah handle POSIX; FILE merupakan keadaan stream pustaka C.
3. 12 byte.
4. Tidak; hanya flush pada lapisan pustaka.
5. 128.
6. Indikator baru ditetapkan setelah operasi baca menjumpai EOF.
7. Memberi representasi nilai byte tanpa tanda, termasuk 0 dan bit tinggi.
8. Text boleh menerapkan transformasi implementasi; binary untuk representasi data byte.
9. Mode pembuatan.
10. Saat file lama tidak dimaksudkan dikosongkan.
11. Bukan; tiga byte tersedia/berhasil.
12. Pointer +6, panjang 4.
13. EOF pada posisi tersebut.
14. Tidak; open file description sama.
15. Gagal; baca errno.
16. Angkanya dapat dipakai ulang.
17. Majukan 4; errno lama tidak relevan.
18. Retry tanpa kemajuan, sesuai kontrak.
19. Tidak maju, loop tanpa akhir; laporkan no-progress.
20. Busy-loop tak terbatas; gunakan readiness/kebijakan waktu.
21. 7, sisa 5.
22. Cleanup dapat mengubah errno.
23. Descriptor dapat telah ditutup lalu dipakai ulang.
24. Tidak; 8 byte mungkin terlanjur tertulis.
25. 8.
26. 18.
27. Error ESPIPE.
28. Tidak.
29. Owner rw, group r, others r.
30. 0644.
31. Mengamati objek yang dirujuk descriptor yang sudah dibuka.
32. Tidak.
33. 2.
34. 12288−12000=288 byte.
35. 512.
36. 8192 byte.
37. Tidak.
38. Melacak inode bebas/teralokasi dalam model.
39. Blok dapat dialokasikan ulang dan korupsi data.
40. Tidak; model pedagogis.

## Solusi evaluasi

1. FILE mengelola stdio; descriptor index handle proses; description memuat status dan offset, bisa dibagi oleh dup.
2. 10; hasil pendek, periksa ferror/kontrak, jangan asumsikan elemen ketiga lengkap.
3. Offset 4, ulangi tanpa kemajuan, lalu 10 selesai.
4. 8 byte telah diterima, sisa 7 tidak berhasil; tidak menjanjikan rollback.
5. Descriptor pertama dan dup; open kedua punya description terpisah.
6. 51 byte; offset 20–49 berisi nol secara logis, alokasi fisik bergantung filesystem.
7. Execute pada direktori memberi search/traversal; operasi list/ubah entri punya izin terkait.
8. (4+1024)×4096=4210688 byte.
9. 10 blok =10240 byte, slack 240.
10. Penyimpanan mungkin buffered, update beberapa struktur dapat belum durable; recovery dan sync diperlukan.

## Kredit dan batas sumber

- K23 [WG14 N3096 (2023 draft), §7.23.3, §§7.23.5–10](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), stream, direct I/O, posisi, error; contoh memakai subset C17.
- K34 OSTEP v1.10, [Ch39 Files and Directories](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), [Ch40 File System Implementation](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf), §§40.1–40.4: abstraksi, layout dan inode.
- K38 Linux man-pages 6.20, [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), [write(2)](https://man7.org/linux/man-pages/man2/write.2.html), [close(2)](https://man7.org/linux/man-pages/man2/close.2.html) (termasuk perbedaan POSIX.1-2024 EINTR), [lseek(2)](https://man7.org/linux/man-pages/man2/lseek.2.html); dokumentasi primer Linux. Halaman Open Group POSIX.1-2024 tidak dapat diakses pada pembacaan ini; tidak mengklaim cakupan lengkap standar tersebut.

Program original mandiri menargetkan pengujian C17/POSIX Linux dengan assertion aktif. Tidak ada klaim power-loss, short write/EINTR fault injection, atau pengukuran I/O fisik.
