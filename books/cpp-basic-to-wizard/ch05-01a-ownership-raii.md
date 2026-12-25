# Bab 5.1 A — Kepemilikan, RAII dan pemulihan kegagalan

Kita akan melihat siapa yang mempunyai kewajiban melepaskan suatu resource, kapan kewajiban itu berpindah, dan apa yang terjadi saat fungsi gagal.

Resource berarti sesuatu yang diperoleh dan harus dilepaskan mengikuti aturan tertentu. Contohnya memori dinamis, file terbuka, dan lock. Pointer yang dapat digunakan belum tentu merupakan pemilik resource.

## CPW05.01 — RAII dan siklus hidup resource

RAII adalah singkatan *Resource Acquisition Is Initialization*. Gagasannya menghubungkan kepemilikan resource dengan umur objek pengelola.

Konstruktor atau factory memperoleh resource dan memastikan pengelola mulai hidup dalam keadaan sah. Destruktor melepaskan resource bila pengelola masih memilikinya.

Objek lokal dengan automatic storage duration yang telah berhasil dikonstruksi akan dihancurkan ketika keluar dari lingkup secara normal. Ketika exception merambat menuju handler melalui stack unwinding, objek lokal terkait yang telah dikonstruksi juga dihancurkan dengan urutan kebalikan dari penyelesaian konstruksi.

Contoh sederhana ialah `std::lock_guard<std::mutex>`. Lock diperoleh ketika guard dibuat dan dilepaskan saat guard dihancurkan. Tidak perlu menambahkan unlock manual pada setiap return.

RAII tidak menjanjikan destruktor dijalankan pada semua kemungkinan penghentian proses. `std::abort`, penghentian paksa, atau beberapa situasi `std::terminate` tidak memberikan jaminan unwinding penuh.

### Konstruksi gagal

Jika konstruktor objek biasa gagal, destruktor objek lengkap yang tidak selesai dibangun tidak dijalankan. Base dan member yang telah selesai dikonstruksi dihancurkan sesuai aturan unwinding.

Karena itu, member pengelola resource harus sudah memiliki resource-nya sebelum operasi lain yang dapat gagal dilakukan. Member `std::unique_ptr` yang dibangun dengan benar membantu memenuhi syarat ini.

## CPW05.02 — Unique ownership dengan unique_ptr

`std::unique_ptr<T>` adalah pengelola yang memegang kepemilikan unik. Header-nya `<memory>`.

```cpp
auto p = std::make_unique<int>(17);
auto q = std::move(p);
```

Baris pertama membuat int dengan nilai 17. Baris kedua memindahkan kepemilikan kepada q. Sesudah move construction ini, p kosong.

`std::move` sendiri bukan operasi pemindahan resource. Ia menyajikan argumen sebagai rvalue yang memungkinkan move constructor atau move assignment dipilih.

Core operation:

- `get()` mengambil pointer pinjaman; tidak memindahkan kepemilikan.
- `reset()` melepaskan resource lama, dan bila diberikan pointer baru, mengelolanya.
- `release()` mengembalikan pointer tanpa menghapus objek dan mengosongkan pengelola. Penerima menjadi bertanggung jawab atas pelepasan.
- `*p` dan `p->member` mensyaratkan pointer dapat dipakai dan tidak kosong.

Jangan pernah mengadopsi pointer `p.get()` ke unique_ptr lain. Dua pengelola akan merasa berhak menghancurkan objek yang sama.

Untuk array dinamis, `std::make_unique<T[]>(n)` menggunakan bentuk array. Jangan mencampurkan pasangan alokasi array dengan delete objek tunggal.

## CPW05.03 — Shared ownership dengan shared_ptr

`std::shared_ptr<T>` menyatakan kepemilikan bersama. Resource terkait dilepaskan ketika pemilik kuat terakhir berakhir.

```cpp
auto a = std::make_shared<int>(9);
auto b = a;
a.reset();
```

b masih memiliki objek yang berisi 9. Mengosongkan a tidak menghapus objek selama b masih memiliki bagian kepemilikan.

Secara konseptual kepemilikan diwakili oleh control block, yaitu informasi pengelolaan bersama. Jangan menyatukan konsep pointer yang disimpan dengan identitas kepemilikan. Konstruktor aliasing, misalnya, dapat menghasilkan shared_ptr yang menunjukkan subobjek tetapi berbagi kepemilikan objek lain.

Membuat dua shared_ptr independen dari raw pointer yang sama bukan membuatnya berbagi control block. Cara itu berbahaya. Salin shared_ptr yang ada atau buat dengan factory yang sesuai.

`use_count()` dapat membantu ilustrasi single-threaded, tetapi bukan dasar sinkronisasi untuk menganggap akses ke objek pasti eksklusif. Berbagi umur objek bukan berarti objeknya bebas data race.

`make_shared` biasanya mengurangi kebutuhan alokasi terpisah, tetapi tidak menjamin ukuran control block tertentu atau waktu tetap. Pemilik objek terakhir dan pelepasan seluruh penyimpanan control block juga bisa berbeda apabila masih ada weak_ptr.

## CPW05.04 — Weak_ptr dan siklus kepemilikan

Gambarkan kepemilikan kuat sebagai graf. Sisi A ke B berarti A mempertahankan umur B melalui shared_ptr.

Jika A dan B masing-masing memiliki satu referensi kuat ke yang lain, menghapus seluruh pemilik eksternal tidak otomatis menghancurkan keduanya. Masing-masing masih memiliki pemilik dari siklus.

`std::weak_ptr<T>` mencatat hubungan terhadap kepemilikan bersama tanpa mempertahankan objek melalui kepemilikan kuat. Panggilan `lock()` secara atomik mencoba memperoleh shared_ptr jika objek masih hidup.

Gunakan pola ini:

```cpp
if (auto kept = observer.lock()) {
    // Gunakan objek melalui kept selama diperlukan.
}
```

Memeriksa `expired()` lalu dereferensi raw pointer bukan pengganti lock. Dalam konteks konkuren, keadaan dapat berubah di antara dua langkah.

Dalam graf keluarga sederhana, orangtua dapat memiliki anak, sedangkan anak mengamati orangtua melalui weak_ptr. Dengan demikian hubungan kembali tidak mempertahankan seluruh siklus.

Weak_ptr tidak cocok untuk mengamati resource yang dimiliki unique_ptr tanpa pengaturan lain; ia terkait sistem kepemilikan shared_ptr.

## CPW05.05 — Pinjaman dan view yang tidak memiliki resource

Pointer T* dapat mewakili alamat atau pinjaman. Referensi T& dapat menyatakan kebutuhan objek yang ada. Pilihan ini tidak memberikan jaminan umur secara otomatis.

`std::span<T>` mewakili rentang kontigu tanpa mengambil kepemilikan penyimpanan. `std::string_view` mengamati urutan karakter tanpa menyalinnya.

Jika pemilik mati, view dapat menggantung (*dangling*). Jika vector melakukan realokasi, span lama yang merujuk elemen vector juga menjadi invalid.

Bahkan view yang bertipe const tidak memperpanjang umur resource. Const membatasi operasi melalui jalur akses itu, bukan membuat penyimpanan abadi.

Tulis kontrak API secara eksplisit. Misalnya `int sum(std::span<const int>)` meminjam rentang selama fungsi berlangsung, dengan prasyarat seluruh elemennya hidup dan dapat dibaca.

Jangan menyimpan parameter view untuk digunakan kelak jika pemilik tidak menjamin umur yang cukup.

## CPW05.06 — Deleter dan pengelola resource khusus

*Deleter* adalah operasi pelepasan yang digunakan pengelola. Default deleter unique_ptr menggunakan delete sesuai bentuk tipe. Resource lain membutuhkan pasangan yang berbeda.

File C yang dibuka dengan fopen harus ditutup dengan fclose, bukan delete. Memori yang berasal dari malloc dilepaskan dengan free, bukan delete. Jangan mencampur keluarga alokasi.

Kita dapat memberi unique_ptr tipe deleter khusus:

```cpp
struct Closer {
    void operator()(FILE* p) const noexcept {
        if (p) std::fclose(p);
    }
};
```

Potongan ini hanya ilustrasi. Ia memerlukan header `<cstdio>` dan penanganan pembukaan gagal.

Jika kegagalan penutupan file penting untuk integritas data, kontrak dapat menyediakan metode close eksplisit yang melaporkan status. Destruktor tetap melaksanakan cleanup yang tidak melempar. Jangan menganggap keberhasilan cleanup terbukti hanya karena fungsi close dipanggil.

Untuk unique_ptr, perilaku tidak terdefinisi apabila deleter pada destruktornya melempar. Karena itu deleter harus memenuhi kontrak tanpa exception, bukan sekadar diberi label noexcept lalu diasumsikan benar.

State yang dipakai deleter juga harus hidup hingga pemanggilan terakhir.

## CPW05.07 — Jaminan exception safety

Jaminan ini berbicara tentang kondisi sistem jika operasi gagal.

- **Basic guarantee:** invariant tetap berlaku dan tidak terjadi kebocoran resource, tetapi keadaan dapat berubah.
- **Strong guarantee:** bila gagal, keadaan teramati dalam kontrak operasi tidak berubah.
- **No-throw guarantee:** operasi tidak keluar dengan exception; dapat melaporkan kegagalan melalui mekanisme lain jika kontraknya mengizinkan.

No-throw bukan berarti setiap operasi sukses. `noexcept` adalah exception specification bahasa. Bila exception keluar dari batas fungsi noexcept, mekanisme terminasi berlaku. Ini bukan cara mengubah operasi yang gagal menjadi aman.

### Prepare lalu commit

Misalkan objek memiliki vector bilangan. Kita ingin mengganti isinya berdasarkan data baru. Membangun vector kandidat di luar state aktif memungkinkan seluruh alokasi dan konstruksi yang dapat gagal terjadi sebelum commit.

Jika kandidat sukses, swap yang memenuhi syarat noexcept dapat menukar state aktif dengan kandidat. Kandidat kemudian menghancurkan state lama.

Argumen strong guarantee berlaku jika pembangunan calon tidak mengubah state aktif, semua perubahan yang masuk kontrak dilakukan pada commit yang tidak gagal, dan cleanup kandidat benar.

Output log atau efek luar yang sudah dikirim sebelum kandidat gagal tidak otomatis dibatalkan. Selalu nyatakan lingkup jaminan.

## CPW05.08 — Kepemilikan dalam bentuk API

Tipe parameter dan hasil memberi petunjuk siapa yang menjaga umur resource.

| Bentuk parameter | Kontrak yang lazim |
|---|---|
| const T& | pinjam untuk dibaca |
| T& | pinjam untuk diubah |
| T* | pinjam, dapat null jika kontrak mengizinkan |
| unique_ptr<T> by value | fungsi menerima kepemilikan |
| unique_ptr<T>& | fungsi dapat mengganti pemilik |
| shared_ptr<T> by value | fungsi memperoleh bagian kepemilikan |
| weak_ptr<T> | pengamat atas kepemilikan bersama |

Ini konvensi desain, bukan aturan otomatis bahwa pointer selalu pinjaman.

Untuk penyerahan unique_ptr, gunakan move secara eksplisit di pemanggil. Bila fungsi menerima unique_ptr by value lalu gagal sesudah kepemilikan dipindah, parameter lokal dapat dihancurkan saat unwinding. Jangan berasumsi pemanggil tetap memiliki resource-nya setelah exception.

Jika kontrak harus memberikan kembali resource saat gagal, rancangkan outcome yang menyimpan kepemilikan atau gunakan prepare lalu commit yang sesuai.

## CPW05.09 — Kegagalan alokasi dan cleanup parsial

Alokasi dan konstruksi adalah tindakan berbeda. `std::allocator<T>::allocate(n)` memperoleh storage sesuai aturan allocator; ia tidak memulai umur semua elemen T di dalam storage itu. Konstruksi elemen adalah langkah lain.

Allocator standar dapat melempar bad_alloc apabila storage tidak dapat diperoleh, atau bad_array_new_length untuk ukuran yang melanggar batasnya.

Jika melakukan konstruksi beberapa elemen secara manual, kode harus mencatat berapa yang selesai dikonstruksi. Bila elemen keempat gagal, hancurkan tiga elemen yang telah selesai secara terbalik, lalu lepaskan storage melalui pasangan allocator yang tepat.

Untuk pekerjaan sehari-hari, lebih baik serahkan ini kepada kontainer standar. Implementasi allocator manual memerlukan pemahaman syarat ukuran, alignment dan lifetime.

Kegagalan harus diuji tanpa mencoba menghabiskan memori mesin. Suntikkan failure yang deterministik melalui konstruktor atau allocator uji.

### Fixture: ownership dan pembuktian cleanup

Contoh berikut menggunakan resource uji berupa objek heap kecil dan penghitung destruktor. Tidak membutuhkan file, jaringan, atau input.

<!-- cxx20-test: cpw05-raii-ownership-cleanup -->
```cpp
#include <cassert>
#include <memory>
#include <stdexcept>
#include <vector>
#include <utility>

struct Resource {
    int* released;
    explicit Resource(int& n) : released(&n) {}
    ~Resource() noexcept { ++*released; }
};

struct HalfBuilt {
    std::unique_ptr<Resource> first;
    explicit HalfBuilt(int& n)
        : first(std::make_unique<Resource>(n)) {
        throw std::runtime_error("injected failure");
    }
};

struct Node {
    std::shared_ptr<Node> child;
    std::weak_ptr<Node> parent;
};

struct CountDelete {
    int* calls;
    void operator()(int* p) const noexcept {
        ++*calls;
        delete p;
    }
};

void replace(std::vector<int>& active, bool fail) {
    std::vector<int> candidate{9, 4};
    if (fail) throw std::runtime_error("before commit");
    active.swap(candidate);
}

int main() {
    int released = 0;
    try {
        HalfBuilt t(released);
        assert(false);
    } catch (const std::runtime_error&) {
        assert(released == 1);
    }

    {
        auto p = std::make_unique<Resource>(released);
        auto q = std::move(p);
        assert(!p && q);
    }
    assert(released == 2);

    int calls = 0;
    {
        std::unique_ptr<int, CountDelete> p(new int(7), CountDelete{&calls});
        assert(*p == 7);
        p.reset();
        assert(calls == 1);
    }
    assert(calls == 1);

    std::weak_ptr<Node> observer;
    {
        auto root = std::make_shared<Node>();
        root->child = std::make_shared<Node>();
        root->child->parent = root;
        observer = root;
        assert(root->child->parent.lock() == root);
    }
    assert(observer.expired());
    assert(!observer.lock());

    std::vector<int> active{1, 2};
    try {
        replace(active, true);
        assert(false);
    } catch (const std::runtime_error&) {
        assert((active == std::vector<int>{1, 2}));
    }
    replace(active, false);
    assert((active == std::vector<int>{9, 4}));
}
```

Suntikan exception berada setelah first berhasil dikonstruksi, sebelum HalfBuilt selesai. Pengujian membuktikan exact cleanup pada contoh itu. Uji vector memeriksa keadaan yang dipertahankan, bukan sekadar bahwa exception tertangkap. Ini belum merupakan bukti seluruh skenario allocator failure atau kegagalan proses.

## Latihan bertahap

1. Apa kepanjangan RAII?
2. Sebutkan resource selain memori.
3. Kapan pengelola lokal normal dihancurkan?
4. Apakah objek lengkap selalu dihancurkan bila konstruktornya gagal?
5. Apa yang terjadi pada member yang selesai dibangun sebelum konstruktor gagal?
6. Apakah abort menjamin semua destruktor lokal dipanggil?
7. Apa perbedaan unique_ptr dengan raw pointer pinjaman?
8. Apa hasil move construction unique_ptr bagi sumber?
9. Apakah std::move sendiri menghapus objek?
10. Apa fungsi get?
11. Apa fungsi reset tanpa parameter?
12. Apa fungsi release?
13. Mengapa mengadopsi get() ke unique_ptr kedua salah?
14. Apa bentuk pemilik array yang sesuai?
15. a adalah shared_ptr lalu b=a. Berapa pemilik kuat dalam model tanpa pemilik lain?
16. Jika a.reset(), apakah b tetap valid?
17. Kapan resource shared dilepaskan?
18. Apakah membuat shared_ptr kedua dari raw pointer yang sama menjamin berbagi kepemilikan?
19. Apakah use_count() membuktikan akses concurrent aman?
20. Apa masalah siklus strong ownership?
21. Apa beda weak_ptr dan shared_ptr?
22. Apa hasil lock jika sudah expired?
23. Apa hasil lock jika memperoleh pemilik yang masih hidup?
24. Apakah weak_ptr menahan umur resource sebagai pemilik kuat?
25. Apa yang dimiliki span atas vector?
26. Kapan view dapat menggantung?
27. Apakah const string_view memperpanjang umur string?
28. Mengapa view yang disimpan perlu kontrak umur?
29. Pasangan pelepasan malloc apa?
30. Pasangan pelepasan fopen apa?
31. Bolehkah deleter unique_ptr melempar saat destruksi?
32. Apa arti basic guarantee?
33. Apa arti strong guarantee?
34. Apa arti no-throw guarantee?
35. Apakah noexcept berarti operasi selalu sukses?
36. Parameter apa yang cocok untuk transfer unique ownership?
37. Parameter apa yang cukup untuk pembacaan objek wajib ada selama pemanggilan?
38. Apakah allocator::allocate membangun semua elemen?
39. Jika tiga dari lima elemen telah dikonstruksi lalu gagal, berapa elemen harus dihancurkan?
40. Mengapa menggunakan suntikan kegagalan deterministik daripada menghabiskan RAM?

## Pembahasan latihan

1. Resource Acquisition Is Initialization.
2. File atau lock.
3. Pada akhir umur, misalnya keluar scope.
4. Tidak, jika konstruksi objek biasa tidak selesai.
5. Member yang sudah selesai dikonstruksi dihancurkan sesuai aturan unwinding.
6. Tidak.
7. Unique_ptr mengelola pelepasan; pointer pinjaman tidak.
8. Sumber menjadi kosong.
9. Tidak. Pemilihan move operation yang melakukan transfer.
10. Mengamati pointer yang disimpan tanpa mengambil kepemilikan.
11. Mengosongkan dan melepas resource lama jika ada.
12. Mengambil pointer dan mengosongkan pemilik tanpa melepaskan resource.
13. Membuat dua pemilik unik dari resource sama.
14. unique_ptr<T[]> atau make_unique<T[]>(n).
15. Dua.
16. Ya.
17. Ketika pemilik kuat terakhir berakhir.
18. Tidak, dapat membentuk dua control block terpisah.
19. Tidak, umur dan data-race safety merupakan kontrak berbeda.
20. Pemilik saling mempertahankan hidup setelah pemilik eksternal hilang.
21. Weak_ptr mengamati kepemilikan tanpa memegang strong ownership.
22. shared_ptr kosong.
23. Shared_ptr yang sementara mempertahankan objek hidup.
24. Tidak.
25. Span meminjam rentang, tidak memiliki penyimpanannya.
26. Jika storage mati atau menjadi invalid melalui perubahan pemilik.
27. Tidak.
28. Agar akses berikutnya masih menunjuk objek hidup yang valid.
29. free.
30. fclose.
31. Tidak; kontrak destruktornya dilanggar.
32. Invariant terjaga dan resource tidak bocor, walau state dapat berubah.
33. State teramati yang dijanjikan tetap sama jika gagal.
34. Operasi tidak keluar melalui exception.
35. Tidak.
36. unique_ptr<T> by value.
37. const T&.
38. Tidak, elemen perlu konstruksi.
39. Tiga elemen, dalam urutan terbalik, lalu lepaskan storage.
40. Kegagalan dapat diulang dengan aman dan hasil cleanup terukur.

## Evaluasi mandiri

1. Objek memiliki member unique_ptr yang dibangun sukses, kemudian konstruktor melempar. Jelaskan cleanup lengkap.
2. p memiliki int 8, q dibuat melalui move p. Jelaskan state dan tindakan destruksi yang terjadi.
3. Dua pemanggil memerlukan resource setelah fungsi pembuatnya kembali. Bandingkan return unique_ptr dengan shared_ptr untuk kebutuhan ini.
4. Graf root memiliki child kuat, child menyimpan parent kuat. Jelaskan masalah ketika root eksternal direset, lalu desain perbaikannya.
5. Fungsi mengembalikan string_view dari string lokal. Apa yang salah? Usulkan alternatif.
6. Saat custom deleter memerlukan state berupa pointer ke penghitung lokal, apa invariant umurnya?
7. Buat argumen strong guarantee untuk prepare lalu swap vector default allocator.
8. Sebuah operasi menulis output eksternal sebelum konstruksi kandidat gagal. Apakah strong guarantee seluruh efek sudah dipenuhi?
9. Fungsi menerima unique_ptr by value, lalu melempar. Apakah pemanggil pasti masih memiliki objek?
10. Jelaskan prosedur cleanup manual apabila konstruktor elemen ketiga gagal setelah alokasi storage untuk lima elemen.

## Pembahasan evaluasi

**1.** Destruktor objek lengkap tidak digunakan karena belum selesai. Member unique_ptr telah dikonstruksi, sehingga dihancurkan pada unwinding menuju handler. Resource dikeluarkan satu kali oleh deleter; storage objek yang dialokasikan melalui new-expression ditangani sesuai aturan konstruksi gagal.

**2.** q menjadi pemilik int 8, p kosong. Akhir umur p tidak melepaskan int; akhir umur q melepaskannya tepat sekali jika tidak ditransfer lagi.

**3.** Unique_ptr dapat diberikan kepada satu penerima, sementara penerima lain meminjam dengan batas umur. Jika kedua pemanggil benar-benar harus menjaga umur secara independen, shared_ptr menyatakan kepemilikan tersebut. Jangan menambahkan reference counting bila tidak diperlukan.

**4.** Child mempertahankan root dan root mempertahankan child, sehingga reset eksternal belum membuat hitungan keduanya nol. Jadikan parent weak_ptr; root menjadi pemilik kuat child, child memperoleh parent melalui lock hanya selama diperlukan.

**5.** String lokal mati saat fungsi kembali; string_view tetap merujuk penyimpanan yang sudah tidak valid. Kembalikan string yang memiliki storage, atau terima string milik pemanggil dan dokumentasikan view hanya valid selama pemilik mempertahankan storage.

**6.** Penghitung harus hidup hingga seluruh deleter terkait selesai dipanggil. Letakkan pengelola di dalam scope yang lebih pendek daripada penghitung, atau berikan state deleter yang memiliki umur sendiri.

**7.** Semua alokasi atau pengisian yang mungkin gagal dilakukan pada kandidat. State aktif tidak berubah sampai kandidat siap. Dengan allocator default yang kompatibel, swap tidak melempar. Jika fase persiapan gagal, destruktor kandidat membersihkan resource tanpa mengubah state aktif. Jika sukses, commit menukar isi; objek kandidat kemudian memiliki state lama untuk dihancurkan.

**8.** Tidak untuk lingkup efek eksternal. Output yang sudah dikirim tidak dikembalikan oleh penghancuran kandidat. Jaminan bisa dibatasi pada state in-memory, atau perlu mekanisme staging sebelum efek dipublikasikan.

**9.** Tidak. Parameter menerima kepemilikan melalui move. Saat unwinding, parameter atau owner yang menerima transfer dapat dihancurkan. Jika pemanggil harus memperoleh resource kembali, kontrak khusus perlu dirancang.

**10.** Catat jumlah elemen yang selesai dibangun, yakni dua. Jangan menghancurkan elemen ketiga yang konstruksinya gagal sebagai objek lengkap. Hancurkan elemen kedua lalu pertama, kemudian deallocate storage dengan allocator dan ukuran yang sesuai.

## Jejak sumber dan batas

- **K49** WG21 N4950, C++23 working draft, snapshot `4e4de1df8ee941255b653b61d0a62050b34cf8c9`: [memory.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/memory.tex), blob `4b01ba40068f505649ef345350c434135e354f70`, [unique.ptr], [unique.ptr.single.ctor], [unique.ptr.single.dtor], [unique.ptr.single.modifiers], [util.smartptr.shared.general], [util.smartptr.shared.dest], [util.smartptr.weak.obs], [allocator.members]. [exceptions.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/exceptions.tex), blob `f7ce5ae44c3cbc3d6f420f36942dfc5332f395cc`, [except.ctor], [except.spec], [except.terminate]. Ini sumber normatif untuk model operasi yang dipilih, bukan klaim seluruh draft telah dibaca.
- **K50** [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), R.1, R.23, R.24 dan ringkasan R.20–R.37; C.35–36. Pedoman desain, bukan aturan bahasa normatif.
- **K51** Stroustrup, [A Tour of C++, ed. 3, Ch12 sample](https://www.stroustrup.com/tour3-12-Cont.pdf), §12.7 pp167–168 membahas alasan pemilihan allocator; contoh performa sumber tidak digeneralisasi menjadi jaminan. Tidak mengklaim membaca bab ownership yang tidak diterbitkan dalam sample.

Bahasa contoh C++20. Semua kode dan latihan orisinal; pengujian tidak mengeksekusi UB. Contoh tidak menggantikan pemeriksaan syarat khusus allocator, konkurensi, atau resource OS lain.
