# Bab 1.1 A — Program C pertama dan kontrak eksekusi

Kita telah membangun gambaran komputer dari transistor sampai instruksi. Sekarang kita menggunakan bahasa yang dapat mendeskripsikan pekerjaan secara lebih ringkas daripada deretan instruksi mesin.

Di bagian ini kita memakai C sebagai bahasa pemrograman sistem. Penggunaan pertama akan sederhana: program menghitung jumlah beberapa bilangan, memeriksa hasil, lalu mengakhiri eksekusi. Jangan khawatir jika sintaks baru terlihat asing; setiap bagian akan dijelaskan.

## CSP01.01 — Program, bahasa sumber dan implementasi C

Program adalah deskripsi pekerjaan yang dapat diinterpretasikan oleh mesin melalui aturan yang disepakati. Bahasa sumber adalah notasi yang dibaca manusia dan alat penerjemah.

C dikembangkan dari keluarga bahasa B/BCPL pada awal 1970-an; nama C mengikuti nama B. Dennis Ritchie menjelaskan hubungan bahasa dan pengembangan Unix dalam [artikel sejarah asli](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html). Sejarah ini memberikan alasan mengapa C dekat dengan sistem, tetapi tidak berarti semua program C harus menggunakan Unix.

Bahasa C bukan compiler tertentu. GCC, Clang, dan implementasi lain menyediakan aturan dan fasilitas untuk menerjemahkan dan menjalankan program C pada lingkungan yang dipilih.

Kita akan memakai subset ISO C17 sebagai basis contoh portabel yang dapat diuji. Fitur C23 akan diperkenalkan secara eksplisit, bukan dicampur diam-diam sehingga contoh hanya bekerja pada satu compiler.

C17 mengacu edisi ISO/IEC 9899:2018; C23 mengacu edisi yang terbit sebagai ISO/IEC 9899:2024. Draf N1570 merupakan dokumen publik pra-C11, N3096 merupakan draf 1 April 2023 sebelum final C23, dan N3220 merupakan draf awal sesudah siklus C23. Kita menyebut versi sumber sesuai dokumen, bukan menyamakan seluruh draf dengan dokumen ISO final.

**Epistemologi.** Ada tiga lapisan yang dapat ditanya. Pertama, apakah suatu konstruksi memiliki arti menurut bahasa? Kedua, apakah implementasi menyediakan semua fitur yang dibutuhkan? Ketiga, apakah program bekerja pada lingkungan nyata yang dimaksud? Kompilasi berhasil hanya menjawab sebagian pertanyaan itu.

## CSP01.02 — Source file, compiler, executable dan proses

Compiler berarti alat yang menerjemahkan suatu program dalam bahasa sumber ke representasi lain, sering kali kode target. Proses build C umum terdiri atas preprocessing, kompilasi, assembly dan linking. Ini pembagian praktis; implementasi dapat menggabungkan fase.

Berkas sumber biasanya memakai ekstensi .c. Header biasanya .h. Ekstensi adalah konvensi tooling, bukan sifat matematis teks.

Pada sistem yang menyediakan GCC, contoh langkah:

```sh
cc -std=c17 -Wall -Wextra -Wpedantic -g hello.c -o hello
./hello
```

Perintah shell ini bukan sintaks C. Opsi -std memilih mode bahasa, -Wall/-Wextra/-Wpedantic meminta diagnostik, -g meminta debug information, -o menentukan nama keluaran. Bentuk perintah bergantung compiler serta sistem operasi. Pada Windows, program dapat bernama hello.exe dan cara menjalankannya berbeda. Jangan menganggap perintah Linux selalu berlaku.

*Executable* adalah berkas yang dapat dimuat lingkungan target. *Process* adalah instans program yang berjalan dengan state, resource dan lingkungan eksekusi. Dua proses dapat menjalankan executable sama tetapi mempunyai state berbeda.

Contoh perintah di atas belum menyatakan executable dapat berjalan di arsitektur lain, OS lain, atau dengan library yang berbeda.

## CSP01.03 — main, header, statement dan return

Simpan contoh berikut sebagai hello.c. Ini program lengkap. Marker HTML sebelum kode menandai contoh yang akan diperiksa oleh CI proyek dengan compiler C17, bukan menandai kode yang harus disalin.

<!-- c17-test: hello-contract -->
```c
#include <assert.h>
#include <stdio.h>

int main(void)
{
    int count = 3;
    int total = count + 4;
    assert(total == 7);
    if (printf("total = %d\n", total) < 0) {
        return 1;
    }
    return 0;
}
```

Baca baris demi baris:

1. `#include <assert.h>` dan `#include <stdio.h>` meminta deklarasi dan fasilitas header terkait. Preprocessor mengolah direktif sebelum bagian translasi berikutnya.
2. `int main(void)` mendefinisikan fungsi main dengan hasil tipe int, tanpa parameter. Ini salah satu bentuk main yang dapat digunakan pada lingkungan hosted.
3. Kurung kurawal membentuk badan fungsi.
4. Baris count mendefinisikan objek bertipe int dan memberi nilai awal 3.
5. Baris total menghitung 3+4 lalu memberi nilai awal 7 pada objek baru.
6. Assert memeriksa bahwa total bernilai 7 saat pemeriksaan aktif. Ia bukan pengganti validasi input program produksi.
7. printf menerima format dan nilai, mencoba menulis ke standard output. Hasil negatif menandakan kesalahan output menurut kontraknya. Kita mengembalikan status gagal bila hal itu terjadi.
8. Return 0 mengakhiri pemanggilan awal main dengan status keberhasilan pada lingkungan hosted.

Output biasa di lingkungan yang berhasil:

```text
total = 7
```

C membedakan huruf besar dan kecil; Count bukan count. Tanda titik koma menutup beberapa bentuk statement/declaration. Titik koma setelah badan definisi fungsi tidak dibutuhkan.

**Catatan.** Dalam lingkungan freestanding, entry point dan fasilitas library yang tersedia dapat berbeda. Program firmware tidak harus menyediakan printf. Kita tidak menyatakan contoh hosted ini berjalan pada setiap mikrokontroler.

## CSP01.04 — Token, identifier, literal dan struktur sintaks

*Syntax* berasal dari gagasan menyusun bersama. Sintaks menentukan bentuk kalimat yang dapat dipahami bahasa. *Semantics* berarti makna: apa yang terjadi ketika konstruksi sah dievaluasi.

*Token* adalah satuan leksikal yang dikenali grammar. Dalam pernyataan:

```c
int coins = 5 + 2;
```

token-nya antara lain keyword int, identifier coins, punctuator =, integer constant 5, operator +, integer constant 2, dan ;.

*Identifier* adalah nama yang mengidentifikasi entitas, misalnya objek atau fungsi. Tidak setiap kata dapat menjadi identifier: keyword int, return, if memiliki peran bahasa sendiri.

*Literal* dalam pemakaian pengajaran berarti notasi langsung bagi nilai, misalnya 5, 2.5 atau string "halo". Grammar C membedakan constants dan string literals; istilah literal digunakan secara praktis, bukan menyamakan kedua kategori.

Tanda kutip tunggal dan ganda berbeda:

- 'A' adalah character constant biasa, bertipe int pada C.
- "A" adalah string literal yang membentuk array karakter berisi A dan terminator nol dalam model C.
- A tanpa kutip merupakan identifier.

Komentar dapat menjelaskan maksud, tetapi tidak mengubah fungsi program setelah diproses sesuai aturan bahasa. Jangan memakai komentar untuk menyembunyikan masalah logika.

Syntax yang sah belum menjamin program menghitung tujuan benar. Misalnya program total = 3-4; sah jika tipe cocok, tetapi bukan jawaban jumlah 3+4. Kebenaran perlu kontrak.

## Latihan berjenjang

1. Jika count=1 dan total=count+2, hitung total yang diharapkan.
2. Jika count=3 dan total=count+5, hitung total yang diharapkan.
3. Jika count=7 dan total=count+4, hitung total yang diharapkan.
4. Jika count=12 dan total=count+8, hitung total yang diharapkan.
5. Jika count=0 dan total=count+9, hitung total yang diharapkan.
6. Jika count=15 dan total=count+3, hitung total yang diharapkan.
7. Jika count=8 dan total=count+11, hitung total yang diharapkan.
8. Jika count=14 dan total=count+2, hitung total yang diharapkan.
9. Jika count=5 dan total=count+6, hitung total yang diharapkan.
10. Jika count=19 dan total=count+2, hitung total yang diharapkan.
11. Klasifikasikan token `int`.
12. Klasifikasikan token `total`.
13. Klasifikasikan token `7`.
14. Klasifikasikan token `return`.
15. Klasifikasikan token `=`.
16. Klasifikasikan token `;`.
17. Klasifikasikan token `"A"`.
18. Klasifikasikan token `'A'`.
19. Klasifikasikan token `main`.
20. Klasifikasikan token `printf`.
21. Apa beda compiler dan bahasa C?
22. Apakah .c merupakan bagian dari grammar bahasa?
23. Apa beda executable dan process?
24. Mengapa main void pada contoh tidak berarti hasil void?
25. Apa peran #include?
26. Mengapa printf memakai %d untuk total int?
27. Apa arti status return 0?
28. Apakah C freestanding pasti punya printf?
29. Apa beda syntax dan semantics?
30. Apa beda nama count dan Count?
31. Apa beda 'A' dan "A"?
32. Mengapa status error printf diperiksa?
33. Apakah assert selalu aktif?
34. Apa tujuan -std=c17?
35. Apa tujuan -g?
36. Apa fungsi -o hello?
37. Apakah main suatu program berarti CPU langsung mulai dari alamat fungsi itu?
38. Apakah kompilasi menjamin program benar?
39. Apakah contoh shell Linux pasti berjalan sama di Windows?
40. Apakah C23 adalah versi compiler?

## Pembahasan latihan

1. 3. Ini penjumlahan dua int kecil yang muat.
2. 8. Ini penjumlahan dua int kecil yang muat.
3. 11. Ini penjumlahan dua int kecil yang muat.
4. 20. Ini penjumlahan dua int kecil yang muat.
5. 9. Ini penjumlahan dua int kecil yang muat.
6. 18. Ini penjumlahan dua int kecil yang muat.
7. 19. Ini penjumlahan dua int kecil yang muat.
8. 16. Ini penjumlahan dua int kecil yang muat.
9. 11. Ini penjumlahan dua int kecil yang muat.
10. 21. Ini penjumlahan dua int kecil yang muat.
11. keyword.
12. identifier.
13. integer constant.
14. keyword.
15. punctuator/operator assignment.
16. punctuator.
17. string literal.
18. character constant.
19. identifier.
20. identifier nama fungsi library.
21. Bahasa menetapkan aturan; compiler adalah salah satu implementasi penerjemah.
22. Tidak, ekstensi file konvensi tooling.
23. Executable berkas; process instans eksekusi dengan state dan resource.
24. Pada int main(void), void di daftar parameter berarti tanpa parameter; hasilnya int.
25. Memproses header sehingga fasilitas deklarasinya tersedia.
26. Format ini meminta argumen int sesuai kontrak formatted output.
27. Keberhasilan pemanggilan awal main pada hosted.
28. Tidak; fasilitas bergantung implementasi dan persyaratan standar yang berlaku.
29. Bentuk program vs makna/behavior.
30. Identifier berbeda karena case-sensitive.
31. Character constant int vs array karakter string dengan terminator.
32. Agar program membedakan kegagalan output dari keberhasilan.
33. Tidak jika NDEBUG didefinisikan; jangan mengandalkannya untuk validasi input.
34. Memilih mode bahasa dari compiler yang mendukung opsi itu.
35. Meminta debug info; bukan jaminan program bebas bug.
36. Menentukan output file pada compiler yang memakai konvensi opsi tersebut.
37. Tidak harus. Lingkungan/runtime menyediakan startup dan memanggil main.
38. Tidak, banyak kesalahan logika valid secara bahasa.
39. Tidak; tool, executable suffix dan shell berbeda.
40. Tidak, merupakan revisi standar C. Dukungan compiler perlu diperiksa.

## Evaluasi mandiri

1. Baca program hello di atas, sebutkan nilai count, total dan status normal.
2. Jika printf melaporkan hasil negatif, apa yang dilakukan kode?
3. Klasifikasikan int value = 4; dari bentuk dan makna.
4. Sebutkan alur source hingga executable.
5. Mengapa hosted/freestanding harus dibedakan?
6. Bagaimana membuktikan penerjemahan dan perilaku contoh?
7. Jelaskan beda C17 dan N1570.
8. Tulis tujuan dari kode sebelum menulis kode untuk jumlah 4 dan 8.
9. Apa kelemahan memeriksa program hanya dengan membaca syntax?
10. Jelaskan alasan memisahkan contoh runnable dan potongan ilustratif.

## Pembahasan evaluasi

1. count 3, total 7, status 0 bila printf berhasil.
2. Return 1 melalui cabang if, bukan mengklaim sukses.
3. Token int, identifier value, =, constant4, ;. Definisikan objek int dengan nilai awal 4.
4. Preprocess, compile, assemble, link dalam model toolchain umum; implementasi dapat menggabungkan tahap.
5. Kontrak startup dan library berbeda; printf/main hosted bukan asumsi universal.
6. Jalankan compiler dengan flags yang tercatat, jalankan executable dan cek expected output/assert. Ini bukti kasus tertentu, bukan semua program.
7. C17 revisi ISO 2018, N1570 draf 2011; banyak aturan dasar sama tetapi bukan dokumen final sama.
8. Terima dua nilai int kecil, program menghasilkan 12 dan status sukses bila output berhasil.
9. Syntax bukan spesifikasi tujuan, tidak menjamin area batas atau operasi valid pada semua input.
10. Runnable memiliki program lengkap dan gate yang dapat dieksekusi; potongan perlu konteks sehingga tidak boleh mengklaim hasil runtime penuh.

Target 24/30; tiga poin per soal untuk kontrak, langkah, dan interpretasi. Jangan melompati pengetahuan syntax/semantics.

## Kredit sumber

- K23 WG14 [N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf) §§5.1.1.2–3,5.1.2.1–3 actual pp10–13; §6.4 lexical elements, §6.7 deklarasi. [N1570](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) versi draf C11; [N2310](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n2310.pdf) diff dari ISO C17; [N3220](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf) draf awal C2y sesudah C23. Versi berbeda dicatat; tidak mengklaim seluruh dokumen norma dibaca.
- K33 Jens Gustedt Modern C3, [author's official C23 page](https://gustedt.gitlabpages.inria.fr/modern-c/) actual, [publisher Ch2 public introduction](https://livebook.manning.com/book/modern-c-third-edition/chapter-2) actual struktur dan syntax/semantics. HAL full PDF mengembalikan Access Denied; tidak mengklaim membaca seluruh buku. K&R full tidak tersedia. Contoh kode dan soal original; program bermarker menjadi bagian gate CI, status dan compiler exact dilaporkan oleh hasil gate.
