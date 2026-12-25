# Bab 1.1 A — Belajar C++ dengan kontrak, program kecil dan bukti

Kita sudah memahami C, representasi bit, compiler dan desain bahasa. Kini kita akan memakai C++ sebagai bahasa untuk membangun sistem yang tetap efisien, tetapi memungkinkan kita menyatakan kepemilikan resource, invariants, dan abstraksi secara eksplisit.

Tujuan pertama bukan hafal seluruh kata kunci, melainkan dapat menulis program kecil, menjelaskan setiap bagian, dan memeriksa apa yang benar-benar dijamin.

## CPW01.01 — C dan C++ sebagai bahasa yang berbeda

C++ berasal dari rancangan Bjarne Stroustrup yang menggabungkan akses tingkat mesin dengan abstraksi. Simbol ++ pada nama berasal dari operator increment dalam C; sejarah itu tidak berarti C++ adalah superset tepat dari setiap versi C.

C mengizinkan beberapa bentuk program yang tidak sah dalam C++ dan sebaliknya. Contohnya konversi implisit dari `void*` ke pointer objek pada C bukan konversi implisit umum yang sama dalam C++.

Pada C, programmer dapat memilih pasangan alokasi/pembebasan manual. Dalam C++, kita biasanya ingin objek yang memegang resource melepaskannya ketika lifetime berakhir. Kita akan mempelajari RAII secara tuntas sebelum memakai mekanisme rumit.

*Abstraction* berasal dari Latin *abstrahere*, menarik keluar atau memisahkan. Kita memilih bentuk yang menyatakan tujuan, sambil menyembunyikan rincian yang tidak perlu bagi pemanggil.

C++ bukan hanya OOP. Ia mencakup pemrograman prosedural, generik, compile-time, fungsional, dan teknik mesin-dekat.

## CPW01.02 — Standar bahasa, implementasi dan versi

*Standard* dalam engineering berarti acuan kontrak yang disepakati. Peta ini mengambil aturan C++23 dari naskah WG21 N4950, snapshot komite tanggal Mei 2023. N4950 merupakan final working draft C++23, bukan seluruh standar ISO berbayar atau dokumen C++26 yang masih berkembang.

Compiler adalah implementasi. GCC, Clang dan MSVC boleh menggunakan struktur internal berbeda. Compiler dan standard library juga dapat berasal dari vendor berbeda.

Kita memilih C++20 sebagai baseline fixture portabel, dan C++23 untuk fitur spesifik yang tersedia pada toolchain uji. Contoh C++26 harus ditandai sebagai draft dan tidak dianggap bagian dari program baseline.

Catatan status 15 Desember 2026: laporan editor WG21 [N5071](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/n5071.html) menyebut N5070 sebagai working draft **C++29**, bukan C++26. Ballot DIS C++26 versi 1 belum disetujui dan WG21 menyiapkan DIS versi 2 untuk ballot berikut; laporan resmi [N5069](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/n5069.pdf) menjelaskan konteks. Ini alasan untuk tidak mencampur proposal, working draft, standar terbit, dan support compiler. Kita tidak mengklaim telah mengaudit isi lengkap N5070 atau mengimplementasikan fitur Contracts.

Untuk memulai, simpan program sebagai `main.cpp`. Di terminal yang telah memasang GCC, jalankan:

```text
g++ -std=c++20 -Wall -Wextra -Wpedantic main.cpp -o main
./main
```

Pada PowerShell dengan GCC, nama executable biasanya `main.exe` dan jalankan `.\main.exe`. Clang dapat mengganti `g++` menjadi `clang++`. Instalasi dan path compiler tergantung sistem operasi.

Tulis `g++ --version` atau `clang++ --version` dan simpan hasilnya. Ini membuat eksperimen dapat direproduksi, tetapi versi saja tidak menjamin semua library features tersedia.

## CPW01.03 — Program pertama, entry point dan namespace

Dalam lingkungan hosted standar, fungsi `main` merupakan titik masuk program. *Entry point* artinya tempat masuk, bukan instruksi mesin pertama yang pasti dijalankan; runtime dapat melakukan inisialisasi sebelumnya.

```cpp
#include <iostream>
int main() {
    std::cout << "Hello, Teras!\n";
    return 0;
}
```

Baris pertama menyediakan deklarasi library I/O. `int main()` memperkenalkan fungsi dengan nilai kembali jenis integer. `std::cout` adalah objek output bernama cout dalam namespace std.

*Namespace* adalah ruang penamaan. Notasi `std::` membuat kita tahu nama mana yang dimaksud. Jangan mengawali setiap header dengan `using namespace std;`; itu dapat memperluas nama yang dipertimbangkan saat lookup.

`return 0` menyatakan penyelesaian yang berhasil pada model hosted. Detail pemetaan ke sistem operasi bergantung lingkungan. Freestanding tidak selalu memerlukan main dalam bentuk yang sama.

## CPW01.04 — Deklarasi, tipe, nilai dan scope

*Declaration* berasal dari Latin *declarare*, membuat sesuatu jelas. Deklarasi memperkenalkan nama, tipe, atau entitas. Definisi menyediakan entitas secara lengkap pada konteks yang sesuai.

```cpp
int square(int x);    // deklarasi fungsi
int square(int x) {   // definisi fungsi
    return x * x;
}
```

Hasil perkalian sah hanya jika dapat direpresentasikan dalam tipe hasil. Jangan mencoba overflow signed untuk belajar dari hasilnya.

Variabel `int count{0};` memulai objek integer dengan nilai 0. Kurung kurawal membantu menolak beberapa konversi narrowing. Tidak setiap deklarasi adalah definisi, dan tidak setiap definisi berarti alokasi heap.

Scope adalah wilayah di mana nama dapat dirujuk mengikuti aturan lookup. Lifetime adalah waktu ketika objek hidup. Keduanya bukan hal yang sama. Misalnya objek dengan storage statis yang namanya hanya ada dalam scope fungsi dapat hidup melampaui satu pemanggilan fungsi.

## CPW01.05 — Membaca teks dan menangani error input

Aplikasi nyata harus menolak masukan yang tidak sah. Kita akan mengurai satu baris seperti `24 3`, yang berarti 24 unit dengan harga 3.

`std::istringstream` adalah stream dengan sumber string. *Stream* berarti aliran elemen yang diproses berurutan. Memodelkan input sebagai stream dapat memisahkan logika dari keyboard sehingga mudah diuji.

Langkah:

1. Buat stream dari teks yang diterima.
2. Ekstrak dua integer.
3. Jika format salah atau di luar representasi integer, laporkan kegagalan.
4. Tolak teks tambahan setelah kedua integer.
5. Tolak jumlah/harga negatif serta batas yang telah dipilih.

Jangan memakai nilai variabel setelah ekstraksi gagal seolah-olah nilai itu benar. Flag `failbit`, `badbit`, dan `eofbit` mempunyai arti berbeda. `eofbit` saja dapat terjadi setelah ekstraksi sukses. Kondisi `if (stream >> x)` memeriksa keberhasilan operasi, bukan sekadar belum mencapai akhir file.

Pola membaca file serupa: buka dengan `std::ifstream`, periksa state, konsumsi baris, catat kegagalan I/O jika relevan. Resource file ditutup oleh objek stream ketika lifetime berakhir. Fixture di bawah menggunakan stream memori; tidak mengakses file pengguna.

## CPW01.06 — Percabangan, iterasi dan invariant

*Iteration* berasal dari Latin *iterare*, mengulangi. Invariant adalah pernyataan yang tetap benar pada tahap-tahap tertentu dari algoritma.

Misalnya kita ingin menghitung total harga untuk $n$ item identik dengan harga $p$.

Setelah memproses $k$ item, invariant jumlah adalah

```math
S_k=kp.
```

Basis: sebelum iterasi pertama, $k=0$ sehingga $S_0=0$.

Langkah: jika $S_k=kp$, tambahkan satu harga sehingga

```math
S_{k+1}=kp+p=(k+1)p.
```

Jika loop mengulangi tepat $n$ kali tanpa overflow, hasil adalah $np$. Batas representasi harus dibuktikan sebelum operasi, bukan diuji setelah signed overflow.

Di C++ `for (int i=0; i<n; ++i)` menjalankan kondisi sebelum tiap putaran. `continue` pada for biasa tetap menjalankan ekspresi increment sebelum kondisi berikut. Gunakan kurung kurawal untuk menghindari ambiguitas pembacaan if/else.

## CPW01.07 — Undefined, unspecified dan implementation-defined behavior

K49 membedakan aturan-aturan penting.

*Undefined behavior* (UB) berarti standar tidak memberi persyaratan terhadap pelaksanaan yang terkena kondisi itu. Jangan menyebut semua UB pasti crash atau selalu wrap.

*Unspecified behavior* berarti ada beberapa kemungkinan yang diizinkan tanpa perlu pemilihan didokumentasikan. Urutan evaluasi argumen fungsi adalah contoh yang memerlukan kehati-hatian.

*Implementation-defined behavior* berarti implementasi memiliki pilihan yang harus didokumentasikan. Ukuran int merupakan contoh karakteristik yang tidak harus sama pada semua mesin.

Program *ill-formed* melanggar aturan bahasa. Banyak pelanggaran memerlukan diagnostic, tetapi ada pelanggaran yang tidak memerlukan diagnostic. Kompilasi sukses bukan pembuktian program sah.

As-if rule memberi kebebasan implementasi mengubah struktur eksekusi selama observasi yang diwajibkan dipertahankan. Ia tidak memberi izin kepada programmer mengandalkan UB.

## CPW01.08 — Menulis, mengompilasi dan membuktikan program kecil

Kita akan membangun program tagihan. Kontrak: tepat dua integer dari 0 sampai 1000, tidak ada token tambahan, dan hasil tagihan adalah perkalian. Produk maksimum 1.000.000, sehingga kita memakai `long long`, dengan jangkauan yang cukup pada implementasi C++ conforming.

*Assertion* berasal dari Latin *asserere*, menyatakan atau menegaskan. Assert menyatakan klaim yang dapat diuji pada program. Assert runtime hanya dijalankan jika tidak dinonaktifkan; ia bukan validasi input production.

Fixture lengkap berikut memakai C++20. Gerbang menguji GCC dan Clang dalam mode debug dan optimisasi dengan UBSan; hasil aktual tercatat dalam artifact per commit.

<!-- cxx20-test: cpw-first-invoice -->
```cpp
#include <cassert>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>

std::optional<long long> invoice(const std::string& text) {
    std::istringstream in(text);
    long long units{}, price{};
    if (!(in >> units >> price)) return std::nullopt;
    in >> std::ws;
    if (!in.eof()) return std::nullopt;
    if (units < 0 || price < 0 || units > 1000 || price > 1000)
        return std::nullopt;
    return units * price;
}

int main() {
    assert(invoice("24 3")==72);
    assert(invoice("0 1000")==0);
    assert(invoice("1000 1000")==1000000);
    assert(invoice("  4   12  ")==48);
    assert(!invoice("bad 1"));
    assert(!invoice("1"));
    assert(!invoice("1 2 extra"));
    assert(!invoice("-1 2"));
    assert(!invoice("1001 2"));
    assert(!invoice("999999999999999999999999 1"));
    for (int n=0;n<=100;++n) {
        for (int p=0;p<=100;++p) {
            long long oracle=0;
            for (int k=0;k<n;++k) oracle+=p;
            assert(invoice(std::to_string(n)+" "+std::to_string(p))==oracle);
        }
    }
    std::cout << "invoice: 10201 cases and 10 boundaries\n";
}
```

Perulangan memeriksa 101×101 = 10.201 pasangan. Oracle memakai penjumlahan berulang, sedangkan implementasi memakai perkalian. Bukti invariant menjelaskan mengapa hasil harus sama.

Batas: model harga integer bukan sistem penagihan finansial, tidak mengurus pecahan mata uang, locale khusus, pajak, resource tak terbatas, atau input jaringan.

### Latihan

1. Apa beda C++ dan C?
2. Sebutkan dua paradigma selain object-oriented.
3. Mengapa versi compiler perlu dicatat?
4. Mana acuan versi ini: N4950 atau C++26?
5. Apakah GCC dan Clang harus mempunyai internal structure sama?
6. Apa fungsi header iostream?
7. Apa arti namespace std?
8. Apakah main selalu instruksi pertama CPU?
9. Bedakan deklarasi dan definisi fungsi.
10. Bedakan scope dan lifetime menggunakan contoh.
11. Mengapa variabel diinisialisasi sebelum digunakan?
12. Apa fungsi istringstream?
13. Mengapa nilai hasil ekstraksi gagal tidak boleh dipakai?
14. Apa perbedaan failbit dan eofbit?
15. Apakah input `4 5xyz` valid untuk invoice?
16. Apa hasil invoice untuk `0 100`?
17. Apa batas hasil terbesar kontrak?
18. Tulis basis invariant penjumlahan berulang.
19. Tulis langkah induksi.
20. Mengapa loop berhenti setelah n iterasi bila n nonnegatif?
21. Apa perbedaan UB dan unspecified behavior?
22. Mengapa ukuran int harus diperiksa pada platform tertentu?
23. Apakah berhasil compile membuktikan tidak ada UB?
24. Apakah assert boleh menggantikan validasi eksternal?
25. Berikan lima kasus negatif tambahan.

### Jawaban

1. Dua bahasa dengan aturan berbeda walau sejarah berkaitan.
2. Prosedural, generik, compile-time.
3. Hasil dan fitur library dapat berbeda antar konfigurasi.
4. N4950 sebagai working draft C++23; baseline fixture C++20.
5. Tidak, selama memenuhi persyaratan standar.
6. Memberi deklarasi/fasilitas stream.
7. Ruang penamaan library standar.
8. Tidak; runtime dapat menginisialisasi sebelum main.
9. Deklarasi memperkenalkan signature; definisi menyediakan body.
10. Nama variabel lokal statis hanya terlihat dalam scope, objek hidup melintasi panggilan.
11. Agar tidak membaca nilai indeterminate pada konteks yang tidak sah.
12. Membaca dari string sebagai stream.
13. Operasi telah gagal, sehingga tidak ada input bernilai yang sah bagi kontrak.
14. Failbit menyatakan kegagalan operasi tertentu; eofbit menunjukkan end-of-file.
15. Tidak, terdapat token/karakter tambahan.
16. 0.
17. 1.000.000.
18. $S_0=0=0p$.
19. $S_{k+1}=S_k+p=(k+1)p$.
20. i bertambah setiap iterasi, invariant $0\le i\le n$ dan kondisi i<n.
21. UB tak ada persyaratan; unspecified adalah salah satu kemungkinan yang dibolehkan.
22. Ukuran dan jangkauan bergantung implementasi dalam batas standar.
23. Tidak.
24. Tidak; assert bisa nonaktif dan program perlu kebijakan input/error.
25. Kosong, spasi saja, dua bilangan terlalu besar, `5.0 2`, `5 2 0`.

### Evaluasi

**E1.** Jelaskan tiga kontrak perilaku standar dengan contoh tanpa mengeksekusi UB. **E2.** Ubah batas invoice menjadi 5000 dengan tipe hasil yang benar. **E3.** Tulis tes whitespace, extra token, negatif. **E4.** Buktikan oracle penjumlahan. **E5.** Jelaskan apa yang belum dijamin oleh hasil CI.

### Solusi evaluasi

E1. UB signed overflow; unspecified urutan argumen; implementation-defined sizeof(int). E2. Produk 25 juta, long long memberi jangkauan sah; ubah guard dan uji 5000,5001. E3. `" 2 8 "`→16, `"2 8 x"`→gagal, `"-2 8"`→gagal. E4. Basis dan langkah induksi seperti CPW01.06, dengan batas representasi awal. E5. Tes finite, dua compiler/mode, bukan bukti seluruh platform atau seluruh program C++.

Target 16/20; setiap soal 4 poin.

**Kredit.** K49 WG21 N4950: [intro.abstract], [intro.compliance.general], [basic.def], [basic.start.main], [basic.scope.block], [stmt.for], [stmt.ranged], [ios.iostate], [istream.formatted.reqmts], [narrow.stream.objects], actual n4950 commit 4e4de1df8ee941255b653b61d0a62050b34cf8c9. K51 Stroustrup *Programming: Principles and Practice Using C++* edisi 3 official Preface pp ix–x dan Ch0 §§0.1–0.2 pp1–7 yang dapat dibaca. Preface/Tour dan sumber gratis terpilih bukan klaim pembacaan semua bab textbook. Contoh invoice, fixture, matematika dan soal orisinal.
