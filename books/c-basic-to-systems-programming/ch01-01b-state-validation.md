# Bab 1.1 B — Nilai, state dan cara memeriksa program

Program pertama kita mencetak satu hasil. Sekarang kita belajar membaca perubahan state secara bertahap dan membedakan keluaran yang terlihat dari kebenaran seluruh perhitungan.

## CSP01.05 — Objek, nilai, deklarasi dan assignment

Dalam C, objek adalah area penyimpanan yang dapat mewakili nilai. Ini bukan pengertian class/object dari C++.

Deklarasi memberi informasi nama dan tipe. Definisi objek menyediakan objek sesuai aturan penyimpanan. Inisialisasi memberi nilai awal, sedangkan assignment mengubah nilai objek setelah terbentuk.

Potongan berikut hanya ilustrasi di dalam badan fungsi, bukan program lengkap:

```c
int energy = 12;
energy = 15;
int duplicate = energy;
energy = 8;
```

Setelah langkah pertama energy bernilai 12. Setelah assignment, energy 15. Setelah duplicate diinisialisasi, duplicate 15. Mengubah energy menjadi 8 tidak otomatis mengubah duplicate; keduanya objek terpisah.

| Tahap | energy | duplicate |
|---|---:|---:|
| awal | 12 | belum dibuat |
| assignment pertama | 15 | belum dibuat |
| inisialisasi duplicate | 15 | 15 |
| assignment akhir | 8 | 15 |

Tanda = di C adalah assignment dalam ekspresi, bukan persamaan aljabar yang berlaku dua arah. Tanda == digunakan untuk membandingkan kesamaan nilai.

Objek lokal tanpa inisialisasi tidak boleh langsung dianggap nol. Kita akan mempelajari storage duration dan detail nilai indeterminate lebih lanjut; untuk sekarang, beri nilai eksplisit sebelum membaca.

## CSP01.06 — Format output, tipe argumen dan status I/O

Formatted output berarti penulisan teks dengan pola format. Fungsi printf mengambil format, lalu argumen yang diperlukan. Format literal memuat karakter biasa dan penanda konversi.

Contoh potongan ilustratif:

```c
int pieces = 7;
unsigned int capacity = 12u;
double ratio = 0.5;
printf("pieces=%d capacity=%u ratio=%.2f\n",
       pieces, capacity, ratio);
```

%d digunakan untuk int, %u untuk unsigned int, %f untuk double pada printf. Penanda .2 memilih dua digit setelah titik desimal untuk konversi f dalam locale yang sesuai. Jangan menukar aturan printf dan scanf; keduanya memiliki kontrak berbeda.

Untuk menghasilkan satu persen literal pada printf, gunakan %% dalam string format.

Nilai kembalian printf biasa adalah banyaknya karakter yang berhasil ditransmisikan jika sukses, atau negatif jika terjadi kesalahan output/encoding sesuai kontrak. Buffering dapat menunda kesalahan lebih lanjut sampai flush/close; memeriksa status satu pemanggilan bukan jaminan persistensi.

### Format string sebagai data

Jangan mengirim string dari pengguna langsung sebagai format. Gunakan format tetap, misalnya printf("%s", message), setelah memastikan message merupakan string yang memenuhi kontrak akses. Dalam bab lanjutan kita akan membahas kapasitas, terminator dan parsing. Ini kebiasaan defensif, bukan eksploitasi.

## CSP01.07 — Spesifikasi, assertion dan invariant pertama

*Specification* adalah pernyataan perilaku yang diharapkan. *Assertion* adalah pernyataan yang harus benar pada titik tertentu. *Invariant* berarti kondisi yang tetap benar sepanjang langkah yang ditentukan.

Contoh program memiliki saldo awal 20 dan pengeluaran kecil berturut-turut 4 dan 5. Spesifikasi: setelah dua pengeluaran, saldo harus 11. Kita bisa mencatat state:

```math
b_0=20,\quad b_1=20-4=16,\quad b_2=16-5=11.
```

Kondisi nonnegatif berlaku pada jejak ini, karena tiap pengeluaran tidak melampaui saldo sebelumnya.

Program lengkap berikut ditandai untuk gate C17. Kita menguji nilai yang dihitung dengan oracle yang berbeda ekspresi: jumlah pengeluaran + saldo akhir sama dengan saldo awal.

<!-- c17-test: state-invariant -->
```c
#include <assert.h>
#include <stdio.h>
#include <string.h>

int main(void)
{
    const int initial = 20;
    int balance = initial;
    int spent = 0;

    balance -= 4;
    spent += 4;
    assert(balance + spent == initial);
    balance -= 5;
    spent += 5;
    assert(balance >= 0);
    assert(balance == 11);
    assert(balance + spent == initial);

    char text[32];
    int result = snprintf(text, sizeof text, "balance=%d", balance);
    assert(result >= 0);
    assert((size_t)result < sizeof text);
    assert(strcmp(text, "balance=11") == 0);
    return 0;
}
```

Di sini snprintf menulis paling banyak ukuran buffer yang diberikan, termasuk terminator jika kapasitas memungkinkan. Nilai return menunjukkan panjang yang akan ditulis tanpa terminator jika tidak terbatas, atau error negatif. Karena kita mengecek tanda negatif lebih dahulu, konversi ke size_t tidak keliru mengubah nilai negatif menjadi unsigned besar. Angka 32 adalah kapasitas dalam byte C, bukan jumlah karakter Unicode.

Kode tersebut memeriksa satu jejak. Overflow int tidak terjadi karena semua nilai kecil. Untuk input bebas, kita perlu pemeriksaan tambahan. Assertion tidak hilang dari konsep matematika hanya karena macro assert dapat dimatikan; tetapi sebagai alat runtime, assert bergantung konfigurasi NDEBUG.

## CSP01.08 — Diagnostik, undefined dan pengujian yang jujur

*Diagnostic* adalah pesan yang dibuat implementasi saat mendeteksi masalah tertentu. Standar menetapkan kebutuhan diagnostik pada pelanggaran syntax/constraint tertentu. Compiler tetap dapat menghasilkan executable setelah diagnostik, bergantung pilihan/tool.

*Undefined behavior* berarti bahasa tidak menetapkan persyaratan terhadap perilaku sebuah eksekusi yang melakukan operasi tersebut. Ini bukan sinonim pasti crash. Suatu tes mungkin tampak berhasil, namun hasil itu tidak memberikan jaminan portable.

*Implementation-defined behavior* adalah pilihan yang ditentukan dan didokumentasikan implementasi. *Unspecified behavior* memungkinkan lebih dari satu kemungkinan tanpa kewajiban mendokumentasikan pilihan tertentu untuk setiap kasus. Jangan menyempitkannya menjadi UB.

Sebagai contoh, plain char signed atau unsigned bergantung implementasi. Hal ini berbeda dari akses di luar array yang tidak sah. Kita belum perlu menulis contoh UB untuk menjalankannya, karena tidak dapat dijadikan oracle hasil tertentu.

Prosedur awal debug:
1. Baca pesan pertama compiler dan lokasi tepat.
2. Kurangi ke contoh yang lebih sempit.
3. Nyatakan input, precondition, expected output.
4. Periksa apakah operasi sah menurut bahasa.
5. Jalankan tes dengan toolchain dan konfigurasi yang tercatat.
6. Jika hasil berbeda, laporkan selisih dan batas, lalu perbaiki sumber.

Suatu kode lengkap bermarker di buku ini menjadi bahan gate yang benar-benar dicompile dan dieksekusi dalam runner CI. Potongan tanpa marker adalah ilustrasi; jangan menyimpulkan semua potongan memperoleh pengujian sama.

## Latihan berjenjang

1. Objek a diinisialisasi 3, b diinisialisasi 7, lalu a=5. Berapa nilai a,b?
2. Objek a diinisialisasi 4, b diinisialisasi 2, lalu a=8. Berapa nilai a,b?
3. Objek a diinisialisasi 11, b diinisialisasi 9, lalu a=1. Berapa nilai a,b?
4. Objek a diinisialisasi 8, b diinisialisasi 5, lalu a=0. Berapa nilai a,b?
5. Objek a diinisialisasi 0, b diinisialisasi 2, lalu a=3. Berapa nilai a,b?
6. Objek a diinisialisasi 5, b diinisialisasi 5, lalu a=7. Berapa nilai a,b?
7. Objek a diinisialisasi 9, b diinisialisasi 2, lalu a=4. Berapa nilai a,b?
8. Objek a diinisialisasi 10, b diinisialisasi 1, lalu a=8. Berapa nilai a,b?
9. Objek a diinisialisasi 12, b diinisialisasi 4, lalu a=6. Berapa nilai a,b?
10. Objek a diinisialisasi 6, b diinisialisasi 0, lalu a=2. Berapa nilai a,b?
11. Saldo awal 14, keluarkan 2, kemudian 5. Hitung saldo akhir dan invariant jumlah.
12. Saldo awal 20, keluarkan 4, kemudian 8. Hitung saldo akhir dan invariant jumlah.
13. Saldo awal 25, keluarkan 0, kemudian 15. Hitung saldo akhir dan invariant jumlah.
14. Saldo awal 8, keluarkan 3, kemudian 1. Hitung saldo akhir dan invariant jumlah.
15. Saldo awal 50, keluarkan 5, kemudian 7. Hitung saldo akhir dan invariant jumlah.
16. Saldo awal 100, keluarkan 21, kemudian 11. Hitung saldo akhir dan invariant jumlah.
17. Saldo awal 13, keluarkan 4, kemudian 7. Hitung saldo akhir dan invariant jumlah.
18. Saldo awal 12, keluarkan 0, kemudian 0. Hitung saldo akhir dan invariant jumlah.
19. Saldo awal 16, keluarkan 9, kemudian 4. Hitung saldo akhir dan invariant jumlah.
20. Saldo awal 18, keluarkan 8, kemudian 10. Hitung saldo akhir dan invariant jumlah.
21. Apa beda deklarasi dan assignment?
22. Apa beda initialization dan assignment?
23. Apakah int lokal tanpa initializer otomatis nol?
24. Apa beda = dan ==?
25. Format printf int?
26. Format printf unsigned int?
27. Format printf double?
28. Bagaimana mencetak persen literal?
29. Apa risiko format berasal langsung dari data pengguna?
30. Apa arti return printf negatif?
31. Apa beda snprintf kapasitas dengan hasil yang akan ditulis?
32. Apa itu invariant?
33. Apakah assert aktif dengan NDEBUG?
34. Apakah lulus satu assert membuktikan semua input?
35. Apa arti undefined behavior?
36. Apa itu implementation-defined?
37. Apa itu unspecified?
38. Apakah compiler harus menghasilkan pesan pada setiap UB runtime?
39. Apa itu expected output?
40. Apa beda ilustrasi dan test runnable?

## Pembahasan latihan

1. a=5, b=7; assignment tidak mengubah objek b.
2. a=8, b=2; assignment tidak mengubah objek b.
3. a=1, b=9; assignment tidak mengubah objek b.
4. a=0, b=5; assignment tidak mengubah objek b.
5. a=3, b=2; assignment tidak mengubah objek b.
6. a=7, b=5; assignment tidak mengubah objek b.
7. a=4, b=2; assignment tidak mengubah objek b.
8. a=8, b=1; assignment tidak mengubah objek b.
9. a=6, b=4; assignment tidak mengubah objek b.
10. a=2, b=0; assignment tidak mengubah objek b.
11. Saldo 7, pengeluaran 7, jumlah tetap 14.
12. Saldo 8, pengeluaran 12, jumlah tetap 20.
13. Saldo 10, pengeluaran 15, jumlah tetap 25.
14. Saldo 4, pengeluaran 4, jumlah tetap 8.
15. Saldo 38, pengeluaran 12, jumlah tetap 50.
16. Saldo 68, pengeluaran 32, jumlah tetap 100.
17. Saldo 2, pengeluaran 11, jumlah tetap 13.
18. Saldo 12, pengeluaran 0, jumlah tetap 12.
19. Saldo 3, pengeluaran 13, jumlah tetap 16.
20. Saldo 0, pengeluaran 18, jumlah tetap 18.
21. Deklarasi memperkenalkan informasi entitas; assignment menulis nilai objek setelah terbentuk.
22. Initialization menetapkan nilai awal saat objek dibentuk, assignment mengubah nilai kemudian.
23. Tidak untuk objek otomatis biasa.
24. Assignment dan perbandingan kesamaan.
25. %d.
26. %u.
27. %f (untuk desimal bentuk f; konversi lain juga tersedia).
28. %% pada format.
29. Karakter % dapat ditafsirkan sebagai penanda konversi, tidak sesuai argumen. Gunakan format tetap.
30. Kesalahan output/encoding dalam kontrak pemanggilan.
31. Kapasitas membatasi hasil fisik; return sukses menyatakan jumlah yang akan ditulis tanpa terminator.
32. Kondisi yang tetap benar sepanjang langkah tertentu.
33. Tidak untuk macro assert standar.
34. Tidak, hanya kondisi pada eksekusi itu.
35. Bahasa tidak menetapkan persyaratan behavior pada operasi tersebut.
36. Pilihan implementasi yang harus didokumentasikan sesuai standar.
37. Standar memberi kemungkinan yang diizinkan tanpa wajib mendokumentasikan pilihan tertentu.
38. Tidak. Ketentuan diagnostik terutama syntax/constraint yang ditetapkan.
39. Keluaran menurut spesifikasi yang dapat dibandingkan dengan hasil aktual.
40. Test runnable adalah program lengkap dengan marker dan gate; ilustrasi memerlukan konteks.

## Evaluasi mandiri

1. Jejak int x=5; int y=x; x=9; tentukan nilai akhir.
2. Beri kondisi precondition untuk mengurangi saldo 7 dari saldo nonnegatif.
3. Turunkan invariant saldo ditambah pengeluaran dari dua assignment.
4. Mengapa assert tidak menggantikan pemeriksaan input eksternal?
5. Beri format printf yang benar untuk int 12 dan unsigned int 3u.
6. Buffer 5 byte, snprintf return 7. Apa maknanya?
7. Status printf sukses. Apakah data sudah persisten di disk?
8. Beri contoh implementation-defined yang tidak UB.
9. Suatu executable berperilaku konsisten pada akses array salah. Apakah dapat dijadikan hasil benar?
10. Bagaimana menulis laporan uji yang jujur?

## Pembahasan evaluasi

1. x=9, y=5, dua objek terpisah.
2. Saldo sekurang-kurangnya 7 dan komputasi dalam representasi int yang digunakan.
3. Jika b+s=B, setelah b'=b-k dan s'=s+k, jumlah b'+s'=B, asalkan operasi sah.
4. Dapat dinonaktifkan; kegagalan input perlu jalur error yang didefinisikan.
5. printf("%d %u\\n", 12, 3u); format tetap.
6. Hasil akan membutuhkan 7 karakter tanpa terminator; buffer terlalu kecil, hasil terpotong jika operasi berhasil.
7. Tidak; buffering, sistem file dan sinkronisasi terpisah.
8. Signedness plain char, didokumentasikan implementasi.
9. Tidak; konsistensi satu implementasi tidak membuat operasi defined.
10. Tulis source revision, compiler versi/mode, perintah, lingkungan, input, oracle dan hasil; sebutkan batas yang belum diuji.

Target 24/30. Pastikan sendiri dapat membedakan assignment, equality, jenis behavior, dan makna hasil uji.

## Kredit sumber

- K23 [WG14 N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf) §§3,5.1.1.3,5.1.2.3,6.2.4–5,6.5.16,6.7.10,7.2,7.23.6.1 dan snprintf. N1570 draf C11 untuk konsep baseline. K33 [Modern C3 Ch2 introduction](https://livebook.manning.com/book/modern-c-third-edition/chapter-2) actual grammar/declaration/definition, bukan pembacaan lengkap buku. Kode dan soal orisinal. Gate marked examples melaporkan compiler serta hasil nyata; illustrative snippets tidak dianggap diuji.
