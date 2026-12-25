# Bab 4.1 A — Class, objek dan lifetime

Di C++ sebuah object memiliki identitas, tipe, storage, dan waktu hidup (lifetime). Class memberi kita alat untuk mendesain hubungan di antara data dan operasi. Yang paling penting bagi programmer systems bukan menghafal semua keyword, melainkan mengetahui kapan objek valid, siapa pemilik resource, dan apa yang terjadi ketika objek disalin atau dipindah.

## CPW04.01 — Class dan invariant objek

Class berasal dari classis, penggolongan. Class mendefinisikan tipe: anggota data, fungsi anggota, akses, hubungan dengan tipe lain. Object adalah instance yang hidup dalam program, bukan nama tipe.

Invariant berarti sifat yang tetap berlaku pada titik observasi yang ditentukan. Contoh class BoundedCount menyimpan bilangan dari 0 sampai batas. Invariant dapat dinyatakan:

```math
0\leq \mathrm{count}\leq\mathrm{limit}
```

Bila anggota count dibiarkan public dan sembarang kode dapat menulis −1, invariant mudah rusak. Dengan anggota private dan operasi add yang memeriksa batas, class dapat menjaga representasi.

Private tidak melindungi data dari semua kesalahan memori. Ia merupakan aturan akses bahasa. Invariant juga bukan sekadar const: objek dapat mutable secara sah sepanjang setiap operasi publik menjaga kontrak.

Class vs struct dalam C++ bukan "object oriented versus data". Perbedaan default adalah akses member/base private untuk class, public untuk struct. Keduanya dapat memiliki fungsi anggota, constructor dan destructor.

Epistemologi: kita menilai desain dari apakah setiap jalur konstruksi dan operasi berhasil menghasilkan keadaan sah, serta setiap jalur gagal memenuhi kontrak perubahan. Ini pembuktian berdasarkan operasi, bukan asumsi bahwa ketentuan private saja cukup.

## CPW04.02 — Constructor dan urutan inisialisasi

Constructor berasal dari construct, membangun. Constructor menginisialisasi subobject dan menjalankan tubuh setelah inisialisasi terkait. Ia tidak memiliki return type biasa.

Gunakan member initializer list untuk membentuk member. Menulis member=nilai di tubuh constructor adalah assignment setelah inisialisasi, bukan pengganti universal initializer. Reference member dan const member tertentu membutuhkan initializer.

Urutan inisialisasi pada most-derived object: virtual bases sesuai traversal yang ditentukan, direct bases dalam urutan base-specifier, nonstatic data members dalam urutan deklarasi class, lalu body constructor. Urutan daftar initializer yang kita tulis tidak mengubah urutan member.

Contoh:
```cpp
struct Pair {
    int first;
    int second;
    explicit Pair(int x) : first{x}, second{first+1} {}
};
```
Contoh ilustratif ini mengasumsikan x+1 representabel. first dibentuk sebelum second karena deklarasinya lebih dahulu.

Default member initializer memberi nilai saat constructor tidak menyebut member tersebut. Delegating constructor memilih constructor lain pada class sendiri untuk membangun subobject. Explicit pada converting constructor dapat mencegah implicit conversion yang tidak diinginkan; bukan berarti object tidak dapat dibuat secara langsung.

Jika constructor melempar, lifetime objek utuh tidak berhasil dimulai seperti normal. Base/member yang telah selesai dibangun dihancurkan; member yang belum selesai tidak dihancurkan sebagai object selesai. Tubuh destructor object utuh biasanya tidak berjalan pada kegagalan konstruk nondelegating. Jika delegating target sudah selesai dan delegating constructor kemudian melempar, aturan khusus menghancurkan object utuh.

## CPW04.03 — Destructor dan RAII

Destructor berasal dari destruct, membongkar. Destructor menjalankan pekerjaan akhir object saat lifetime berakhir, contohnya melepaskan resource milik objek. Destructor tidak berarti memori storage selalu langsung dibebaskan: storage automatic, dynamic atau container diatur oleh mekanisme lain.

RAII adalah Resource Acquisition Is Initialization: pengelolaan resource diikat dengan lifetime pemilik. Misalnya unique_ptr memiliki ownership pointer, lock_guard menjaga mutex terkunci selama scope. Ketika keluar dari scope melalui return atau exception biasa, objek automatic yang sudah terkonstruksi dihancurkan sesuai aturan.

Destruction terjadi berlawanan dengan urutan yang relevan untuk construction: tubuh destructor dulu, kemudian member/base yang terkait menurut urutan terbalik. Local automatic object yang dibuat berurutan juga dihancurkan terbalik ketika scope berakhir.

Destructor sebaiknya tidak membiarkan exception keluar; destructor implicit exception specification bergantung pada subobject dan aturan khusus. Jika exception lolos dari noexcept destructor, terminate terjadi. Jika destructor yang sedang dijalankan dalam stack unwinding melempar keluar, terminate juga dapat terjadi. Untuk operasi tutup resource yang mungkin gagal tetapi kegagalan penting bagi caller, sediakan close/commit eksplisit dengan kontrak hasil, destructor sebagai fallback aman.

RAII tidak menjamin sinkronisasi resource atau keberhasilan penyimpanan data. Ia menjamin struktur tanggung jawab sesuai kontrak object; efek eksternal memiliki batas tersendiri.

## CPW04.04 — Lifetime dan storage duration

Lifetime adalah waktu hidup object konkret dalam model runtime. Storage duration adalah durasi penyimpanan minimal potensial. Ada empat kategori: automatic, static, thread, dynamic.

Contoh:
- Local nonstatic biasa: automatic storage.
- Global atau local static: static storage.
- thread_local: thread storage, terkait thread tertentu.
- Object yang dibuat dengan new expression: dynamic storage, sesuai pengelolaan.

Storage yang tersedia dengan ukuran/alignment sesuai belum otomatis berarti object T hidup. Umumnya lifetime object dimulai ketika storage sesuai tersedia dan inisialisasi selesai. Ada pengecualian khusus seperti union member dan implicit-lifetime type yang dibahas nanti; jangan mengandalkan byte buffer untuk semua class.

Untuk object class, lifetime berakhir saat destructor call dimulai, atau storage dilepas/dipakai kembali oleh object yang tidak bersarang, sesuai detail [basic.life]. Aturan khusus selama construction/destruction memungkinkan operasi yang ditentukan; tidak berarti object valid untuk semua penggunaan biasa.

Contoh `optional<T>` dapat memiliki storage untuk T tetapi belum memuat T. emplace membentuk T dan reset mengakhiri lifetime T, sementara object optional tetap hidup. Hal ini menunjukkan storage dan lifetime tidak identik.

Pointer/reference tidak otomatis menjadi null ketika referent berakhir lifetime. Ownership menentukan siapa bertanggung jawab mengakhiri lifetime; pinjaman harus mengikuti pemilik.

## CPW04.05 — Copy semantics

Copy berarti menyalin keadaan menurut kontrak tipe. Copy constructor membentuk object baru dari object sumber. Copy assignment mengganti keadaan object yang sudah hidup.

Tipe dengan value semantics biasanya menghasilkan dua nilai independen, misalnya `vector<int>` yang disalin. Menulis elemen vector salinan tidak menulis elemen vector asal. Namun menyalin pointer atau shared_ptr memberi alias ke resource yang sama menurut kontrak. Deep copy dan shallow copy menjelaskan hubungan representasi, bukan keberhasilan semua salinan.

Copy memberwise default menyalin tiap base/member menggunakan operasi copy masing-masing. Jika member adalah pointer mentah yang memiliki resource eksklusif, menyalin pointer saja tidak menduplikasi resource. Dua destructor dapat mencoba melepas resource sama. Gunakan tipe ownership RAII, bukan sekadar menambahkan destructor manual.

Copy assignment perlu menangani self-assignment sesuai kontrak class. Untuk tipe value sederhana, member yang aman biasanya cukup. Copy-swap terkadang membantu jaminan exception, tetapi tidak universal optimal untuk resource besar atau allocator yang berbeda.

## CPW04.06 — Move semantics

Move berarti memindahkan atau mengalihkan. Move constructor membentuk tujuan dari sumber rvalue, move assignment mengganti tujuan yang telah hidup. Nama move bukan jaminan pointer dipindah, bukan jaminan O(1), dan bukan jaminan sumber kosong.

std::move sendiri adalah cast kategori. Sumber tetap hidup sampai lifetime berakhir. Move operation yang dipilih menentukan perubahan. Untuk tipe pustaka standar yang moved-from, jaminan umum valid but unspecified kecuali kontrak lebih spesifik. unique_ptr setelah move construction ke owner baru tidak lagi memiliki pointer tersebut; vector moved-from dapat diperiksa atau diisi ulang sesuai kontrak, tetapi jangan mengasumsikan size nol pada semua keadaan.

Rvalue dari const object biasanya bukan kandidat untuk move constructor T&& nonconst. std::move(const x) menghasilkan const T&&, dapat memilih copy jika tersedia. Jadi jangan memberi std::move pada const hanya berdasarkan nama.

Untuk custom class, definisikan keadaan sumber yang valid. Bila memuat resource pointer dan size, pemindahan pointer saja dapat meninggalkan size tak konsisten. Gunakan invariant yang memperbolehkan empty state atau sinkronkan member. Pilih noexcept move hanya bila benar-benar tidak dapat melempar.

## CPW04.07 — Rule of zero dan rule of five

Rule of zero menyarankan class biasa menggunakan anggota yang mengurus lifetime sendiri, sehingga class tidak perlu menulis copy/move/destructor custom. Misalnya string, vector, unique_ptr atau tipe RAII khusus.

Rule of five adalah pedoman meninjau lima operasi terkait lifetime bila salah satunya perlu custom:
- Destructor.
- Copy constructor.
- Copy assignment.
- Move constructor.
- Move assignment.

Tidak berarti semua harus ditulis atau semua harus public. Tipe pemilik eksklusif boleh menghapus copy dan menyediakan move. Tipe immovable dapat menghapus copy dan move. Tipe rule-of-zero dapat memanfaatkan operasi default.

Contoh class UserRecord dengan string name dan `vector<int>` scores dapat memperoleh value semantics dari member; tidak perlu destructor manual. Contoh SingleOwner dengan unique_ptr tidak dapat copy secara default, tetapi move default dapat tersedia bila tidak ada deklarasi special member yang menekannya.

Epistemologi: tinjau apakah kontrak object independen, berbagi ownership, pinjaman, atau tidak bisa dipindah. Baru putuskan implementasi. Rule of five adalah heuristik desain, bukan teorema bahwa lima fungsi custom selalu meningkatkan kualitas.

## CPW04.08 — Generasi special member functions

Special member functions mencakup default constructor, copy/move constructors, copy/move assignment dan destructor. Mereka bisa implicit-declared, user-declared, user-provided, explicitly defaulted atau deleted. Istilah ini tidak sama: =default pada deklarasi pertama dapat user-declared namun bukan user-provided menurut aturan.

Jika tidak ada constructor user-declared (atau constructor template sesuai aturan), default constructor biasanya implicit-declared. Tetapi subobject yang tidak bisa default-construct dapat menyebabkan fungsi defaulted deleted. Menambah constructor berparameter menekan deklarasi default implicit.

Copy constructor implicit-declared bila belum user-declared; jika class mendeklarasikan move constructor atau move assignment, copy yang dihasilkan menjadi deleted. Copy assignment memiliki aturan terkait. Deklarasi move constructor implicit hanya bila tidak ada user-declared copy constructor, move constructor, copy assignment, move assignment, destructor; move assignment memiliki kondisi terkait yang sejalan. Member yang tidak movable/copyable dapat menyebabkan operasi defaulted deleted.

User-declared destructor, termasuk =default, dapat menekan implicit move tetapi tidak otomatis membuat object mustahil dibentuk dari rvalue, karena copy constructor const& dapat menerima rvalue. Trait `is_move_constructible<T>` menguji apakah T dapat dibentuk dari T&&, bukan apakah benar-benar memanggil move constructor.

Defaulted move yang deleted diabaikan dalam overload resolution sesuai syarat standar; jangan menyamakan semua deleted move dengan fallback copy. Jika move constructor secara eksplisit ditulis =delete dan menjadi kandidat terbaik, panggilan gagal.

Gunakan =delete untuk menyatakan operasi yang bukan bagian kontrak; =default ketika member default sesuai makna. Jangan menambahkan destructor kosong sekadar kebiasaan karena dapat mengubah generation rules.

## CPW04.09 — Copy elision

Elision berarti penghilangan. Ada dua konsep yang sering disebut copy elision secara longgar. Sejak C++17, prvalue dari tipe class yang sama pada konteks tertentu menginisialisasi result object langsung. Tidak ada temporary terpisah yang harus dimove dari sumber itu. Ini kewajiban model, bukan hanya optimasi yang bisa dimatikan.

Contoh:
```cpp
struct Token {
    Token() = default;
    Token(const Token&) = delete;
    Token(Token&&) = delete;
};
Token create() { return Token{}; }
```
Konstruksi return prvalue sejenis dapat valid meski copy/move deleted, **asalkan destructor accessible dan tidak deleted** pada konteks terkait.

Named return value optimization (NRVO) pada return local nonvolatile automatic object yang eligible merupakan izin optimasi, bukan jaminan universal. Return named local yang immovable tidak otomatis menjadi valid karena compiler biasanya melakukan NRVO.

Return std::move(local) sering menghilangkan kesempatan NRVO karena ekspresi bukan nama local sesuai syarat NRVO. Return local dapat memakai implicit move apabila syarat terpenuhi. C++23 menyederhanakan aturan move-eligible return; jangan memperluas jaminan itu ke semua return atau semua tipe.

Jangan menguji jumlah copy/move NRVO sebagai expected count universal. Tes tipe immovable pada return prvalue memberikan bukti aturan yang lebih stabil.

## CPW04.10 — Temporary lifetime dan dangling

Temporary object muncul dari materialization prvalue atau konteks lain yang didefinisikan. Umumnya temporary dihancurkan sebagai langkah terakhir evaluasi full-expression yang memuat penciptaannya. Full-expression bukan setiap subekspresi.

Const reference lokal yang langsung diinisialisasi dari temporary dapat memperpanjang lifetime temporary menurut [class.temporary]. Namun reference parameter yang menerima temporary biasanya tidak memperpanjang beyond full-expression pemanggilan. Mengembalikan reference parameter tidak meneruskan lifetime extension secara rekursif.

Contoh aman:
```cpp
const std::string& s = std::string("abc");
```
Jika s adalah reference lokal biasa pada konteks ini, temporary string hidup selama s. Contoh tak aman: const std::string& r = identity(std::string("abc")); bila identity mengembalikan reference parameter, temporary berakhir di akhir full-expression inisialisasi, lalu r dangling.

View seperti std::span dan std::string_view tidak melakukan lifetime extension. Iterator dan reference container bisa invalid tanpa owner hancur karena reallocation atau operasi lainnya. Jangan membaca pointer dangling sekadar untuk melihat apakah output "masih benar". UB dapat tampak normal.

C++23 memperluas lifetime beberapa temporary dalam range-based for initializer; aturan tersebut tidak menyelamatkan semua kasus seperti reference ke parameter by value yang telah dihancurkan. Kita mengutamakan pemilik bernama dengan lifetime eksplisit untuk kompatibilitas baseline C++20.

### Fixture C++20

Fixture menguji invariant, konstruksi member berurutan, penghancuran terbalik, partial construction, copy independence, move ownership, suppression, optional lifetime dan prvalue result. Semua resource memiliki pemilik sah. Contoh yang ill-formed atau dangling hanya dijelaskan di atas.

<!-- cxx20-test: cpw-class-object-lifetime -->
```cpp
#include <array>
#include <cassert>
#include <cstddef>
#include <memory>
#include <optional>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

class Counter {
    int limit_;
    int count_;
public:
    explicit Counter(int bound) : limit_{bound}, count_{0} {
        if (bound < 0) throw std::invalid_argument("negative limit");
    }
    bool add(int n) noexcept {
        if (n < 0 || n > limit_ - count_) return false;
        count_ += n;
        return true;
    }
    int count() const noexcept { return count_; }
};

struct Events {
    std::array<int, 16> data{};
    std::size_t used{};
    void push(int n) noexcept {
        // At most eight entries in each scenario below.
        assert(used < data.size());
        data[used++] = n;
    }
};
struct Member {
    Events& events;
    int id;
    Member(Events& e, int j, bool fail=false) : events(e), id(j) {
        if (fail) throw std::runtime_error("second member");
        events.push(id);
    }
    ~Member() noexcept { events.push(-id); }
    Member(const Member&) = delete;
    Member& operator=(const Member&) = delete;
};
struct Pair {
    Member first;
    Member second;
    explicit Pair(Events& e, bool fail=false)
        : first(e, 1), second(e, 2, fail) {}
};

struct Record {
    std::string name;
    std::vector<int> values;
};
struct Owner {
    std::unique_ptr<int> item;
};
struct CopyOnly {
    int* copies;
    explicit CopyOnly(int& n) : copies(&n) {}
    CopyOnly(const CopyOnly& other) : copies(other.copies) { ++*copies; }
};
struct Token {
    int value = 19;
    Token() = default;
    Token(const Token&) = delete;
    Token(Token&&) = delete;
};
Token create() { return Token{}; }

int main() {
    Counter c(10);
    assert(c.add(8) && c.count() == 8);
    assert(!c.add(3) && c.count() == 8);
    assert(!c.add(-1) && c.count() == 8);
    assert(c.add(2) && c.count() == 10);
    bool invalid = false;
    try { Counter bad(-2); (void)bad; }
    catch (const std::invalid_argument&) { invalid = true; }
    assert(invalid);

    Events e;
    {
        Pair p(e);
        assert(e.used == 2 && e.data[0] == 1 && e.data[1] == 2);
    }
    assert(e.used == 4 && e.data[2] == -2 && e.data[3] == -1);
    Events f;
    bool failed = false;
    try { Pair bad(f, true); (void)bad; }
    catch (const std::runtime_error&) { failed = true; }
    assert(failed && f.used == 2 && f.data[0] == 1 && f.data[1] == -1);

    Record a{"sample", {1,2}};
    Record b = a;
    b.values[0] = 9;
    assert(a.values[0] == 1 && b.values[0] == 9);
    static_assert(!std::is_copy_constructible_v<Owner>);
    Owner before{std::make_unique<int>(23)};
    Owner after = std::move(before);
    assert(!before.item && *after.item == 23);

    int copied = 0;
    CopyOnly x(copied);
    static_assert(std::is_move_constructible_v<CopyOnly>);
    CopyOnly y(std::move(x)); // copy constructor, no move constructor
    assert(copied == 1 && y.copies == &copied);

    Events g;
    std::optional<Member> slot;
    assert(!slot && g.used == 0);
    slot.emplace(g, 7);
    assert(slot && g.used == 1 && g.data[0] == 7);
    slot.reset();
    assert(!slot && g.used == 2 && g.data[1] == -7);

    Token token = create();
    assert(token.value == 19);
    const std::string& extended = std::string("alive");
    assert(extended.size() == 5);
}
```

Counter menjaga invariant count_ dari 0 sampai limit_. Pemeriksaan limit_−count_ aman karena kedua operand nonnegatif dan count_ tidak melebihi limit_. Jika add menolak, keadaan tidak berubah. Event fixture tidak mengalokasikan log dari destructor, kapasitas cukup untuk jumlah langkah yang diketahui.

CopyOnly membuktikan bahwa trait is_move_constructible bisa true tanpa move constructor. Token tidak menguji NRVO; ia menggunakan prvalue sejenis yang langsung membentuk result. Optional memperlihatkan lifetime Member bisa berakhir sebelum lifetime wrapper.

### Kredit dan batas sumber

K49 — WG21 N4950 C++23 pinned n4950 4e4de1df8ee941255b653b61d0a62050b34cf8c9: [basic.tex](https://github.com/cplusplus/draft/blob/n4950/source/basic.tex) [basic.life], [basic.stc], [class.temporary]; [classes.tex](https://github.com/cplusplus/draft/blob/n4950/source/classes.tex) [class.ctor.general], [class.default.ctor], [class.copy.ctor], [class.copy.assign], [class.dtor], [class.base.init], [class.copy.elision]; [exceptions.tex](https://github.com/cplusplus/draft/blob/n4950/source/exceptions.tex) [except.ctor], [except.spec]; [declarations.tex](https://github.com/cplusplus/draft/blob/n4950/source/declarations.tex) [dcl.fct.def.default], [dcl.fct.def.delete], [dcl.init.ref]; [statements.tex](https://github.com/cplusplus/draft/blob/n4950/source/statements.tex) [stmt.return], [stmt.ranged]. Jaminan standard moved-from [lib-intro.tex](https://github.com/cplusplus/draft/blob/n4950/source/lib-intro.tex) [lib.types.movedfrom] dan unique_ptr [memory.tex](https://github.com/cplusplus/draft/blob/n4950/source/memory.tex) [unique.ptr.single.ctor] dibedakan dari custom type.

K50 — [Core Guidelines](https://github.com/isocpp/CppCoreGuidelines/blob/master/CppCoreGuidelines.md) actual blob b4065b4d7ecb11d6e13b4e3738344452ccccc252: C.20, C.21, C.41, C.47, C.64, C.66. Pedoman rule-of-zero/five berbeda dari aturan standar. K51: halaman resmi PPP3 dan daftar slide tersedia, tetapi slide Ch2/7/8/12 berformat PPTX tidak dapat dibuka pada audit ini; tidak dijadikan rujukan isi. Contoh dan fixture asli, tidak mengeksekusi sengaja UB, tidak mengklaim CI sebelum bukti.

## Latihan bertahap

1. Apa beda class dan object?
2. Apa invariant BoundedCount?
3. Apakah private otomatis menjamin invariant?
4. Apa perbedaan default access class dan struct?
5. Apa beda initialization dan assignment di constructor?
6. Apa urutan inisialisasi member?
7. Apakah urutan initializer list mengubahnya?
8. Apa fungsi default member initializer?
9. Apa dampak explicit converting constructor?
10. Jika constructor kedua member melempar, apakah member pertama dihancurkan?
11. Kapan destructor object utuh tidak berjalan pada konstruksi gagal?
12. Apa kepanjangan RAII?
13. Destruction urutan local a,b,c?
14. Apakah destructor selalu membebaskan storage?
15. Apa yang terjadi jika destructor noexcept membiarkan exception keluar?
16. Sebutkan empat storage duration.
17. Apakah storage sesuai ukuran selalu berarti T hidup?
18. Optional disengaged memuat T hidup?
19. Apa efek optional.reset()?
20. Apakah pointer otomatis null setelah lifetime referent berakhir?
21. Beda copy constructor dan assignment?
22. Apakah menyalin `vector<int>` berbagi element storage biasa?
23. Apakah menyalin shared_ptr menggandakan resource objek?
24. Mengapa raw owning pointer default copy berisiko?
25. Apakah std::move sendiri memindah resource?
26. Apakah sumber moved-from masih hidup?
27. Apa jaminan umum moved-from tipe standard library?
28. Apa keadaan unique_ptr sumber setelah move construction biasa?
29. Apa risiko pointer dipindah tetapi size tetap nonzero?
30. Apa rule of zero?
31. Apa lima operasi rule of five?
32. Apakah rule of five mengharuskan semua copy/move tersedia?
33. Apa dampak constructor berparameter pada default constructor implicit?
34. Apa dampak deklarasi destructor custom/default pada implicit move?
35. Apakah is_move_constructible true membuktikan ada move constructor?
36. Apa beda defaulted dan user-provided?
37. Mengapa Token create() dapat valid meskipun copy/move deleted?
38. Apakah NRVO wajib?
39. Apakah return std::move(local) selalu membantu?
40. Apakah string_view memperpanjang lifetime string?
41. Kapan temporary biasanya dihancurkan?
42. Apakah lifetime extension diteruskan melalui return reference?
43. Apakah membaca pointer dangling aman jika alamat masih sama?
44. Bagaimana memeriksa invariant Counter saat add gagal?
45. Mengapa fixture tidak menguji jumlah copy pada NRVO?
46. Apakah object class dapat memiliki storage static tetapi lifetime belum mulai?
47. Mengapa object parameter harus valid selama pemakaian reference?
48. Apa yang dapat menginvalidasi iterator vector?
49. Apakah noexcept move harus selalu dipaksakan?
50. Apa tujuan penggunaan RAII untuk partial construction?

## Evaluasi mandiri

1. Rancang invariant class Range dengan lower dan upper serta kontrak constructor bila lower melebihi upper.
2. Tentukan urutan construction/destruction Pair, termasuk jika second melempar.
3. Bedakan storage dan lifetime pada `optional<Member>` emplace/reset.
4. Jelaskan copy independence Record dan mengapa shared_ptr berbeda.
5. Rancang moved-from invariant untuk class yang menyimpan unique_ptr dan ukuran.
6. Kenapa CopyOnly dalam fixture is_move_constructible true, tetapi penjumlahan counter copy terjadi?
7. Bandingkan destructor =default user-declared dengan tidak mendeklarasikan destructor dalam konteks implicit move.
8. Mengapa guaranteed prvalue result berbeda dari NRVO named local?
9. Jelaskan semantik lifetime const string& terikat temporary langsung dan melalui identity returning reference.
10. Susun tiga uji invariant untuk Counter bound=5, termasuk kegagalan, serta pembuktian tidak overflow.

## Pembahasan latihan

1. Class tipe, object instance dengan identitas/lifetime.
2. 0 sampai limit, inklusif.
3. Tidak; operasi publik masih harus menjaga kontrak.
4. Class private, struct public; juga default base access terkait.
5. Initialization membangun awal, assignment mengganti keadaan setelah ada.
6. Sesuai urutan deklarasi member, setelah base terkait.
7. Tidak.
8. Nilai awal jika constructor tidak menyediakan initializer member sendiri.
9. Membatasi implicit conversion, direct-init tetap mungkin.
10. Ya jika first selesai dibangun.
11. Pada kegagalan konstruksi nondelegating sebelum object utuh selesai; pengecualian delegating dibahas.
12. Resource Acquisition Is Initialization.
13. c,b,a.
14. Tidak; destructor dan pelepasan storage berbeda.
15. Terminate.
16. Automatic, static, thread, dynamic.
17. Tidak; perlu aturan lifetime dan inisialisasi.
18. Tidak, T belum hidup di wrapper disengaged.
19. Mengakhiri lifetime nilai T jika ada, wrapper tetap hidup.
20. Tidak.
21. Constructor membentuk object baru, assignment mengubah object yang sudah hidup.
22. Tidak untuk vector nilai biasa yang disalin.
23. Tidak, pemilik bersama atas resource sama.
24. Pointer alamat sama disalin, dua pemilik dapat melepas resource yang sama.
25. Tidak, hanya cast kategori.
26. Ya sampai lifetime berakhir.
27. Valid but unspecified kecuali jaminan spesifik.
28. Tidak memiliki pointer yang baru dipindahkan.
29. Invariant resource-size tidak konsisten.
30. Serahkan pengelolaan lifecycle pada member RAII, hindari custom special members bila cocok.
31. Destructor, copy ctor/assign, move ctor/assign.
32. Tidak; review dan delete operasi yang tidak diizinkan.
33. Menekan deklarasi implicit default ctor.
34. Menekan implicit move ctor/assign sesuai kondisi, bahkan jika =default.
35. Tidak; copy const& mungkin menerima rvalue.
36. Explicit default pada deklarasi pertama tidak user-provided, walaupun user-declared.
37. C++17 prvalue sejenis langsung menginisialisasi result, destructor harus sah.
38. Tidak.
39. Tidak; dapat mencegah NRVO.
40. Tidak.
41. Pada akhir full-expression terkait kecuali extension khusus.
42. Tidak otomatis.
43. Tidak; UB dapat tampak normal.
44. Nilai count sebelum dan sesudah harus sama apabila add menolak.
45. Karena NRVO diizinkan bukan wajib.
46. Ya; ketersediaan storage dan initialization/lifetime adalah konsep berbeda.
47. Reference tidak memperpanjang semua lifetime pemilik.
48. Reallocation, erase dan operasi lain sesuai invalidation rules.
49. Tidak; hanya jika benar-benar memenuhi non-throwing contract.
50. Member RAII yang selesai dibuat dihancurkan saat pembangunan berikutnya gagal.

## Pembahasan evaluasi

1. Invariant lower tidak melebihi upper. Constructor memeriksa input dan menolak via exception sebelum object dianggap siap; hindari keadaan setengah valid yang dapat diamati.
2. first dibangun, second dibangun; normal destructor menghancurkan second lalu first. Jika second melempar saat construction, second belum selesai, first dihancurkan; Pair utuh tidak selesai.
3. Wrapper menyimpan area potensial untuk Member. emplace memulai lifetime Member, reset menghancurkannya. Wrapper masih hidup sehingga emplace dapat dilakukan lagi. Reference lama tidak boleh dipakai tanpa memenuhi aturan lifetime baru.
4. Vector member copy memberi element independen, sehingga perubahan b tidak mengubah a. shared_ptr copy menambah pemilik atas object yang sama, sehingga perubahan pointee dapat diamati melalui pemilik lain.
5. Jika pointer null, ukuran 0; jika pointer nonnull, ukuran sesuai resource. Move transfer pointer/size ke tujuan, set ukuran sumber 0, pertahankan sumber null. Default move memberwise belum tentu menjaga invariant ini.
6. Trait menguji konstruksi dari rvalue, bukan tipe constructor terpilih. Copy ctor const& menerima xvalue. Karena custom copy menekan implicit move, copy dipilih, counter menjadi satu.
7. User-declared destructor, bahkan =default, salah satu kondisi yang menekan implicit move. Tanpa deklarasi dan tanpa kondisi penekan lain, move dapat implicit-declared, tergantung kelayakan member. Copy tidak otomatis hilang.
8. Result prvalue same-type tidak memerlukan object sumber terpisah; named local eligible NRVO hanya izin optimasi. Tanpa NRVO masih harus ada operasi yang valid menurut aturan.
9. Binding langsung ke temporary string memperpanjang lifetime lokal sesuai aturan. Temporary argument identity bertahan sampai akhir full-expression panggilan; returning reference tidak memperpanjang lagi, sehingga reference dapat dangling.
10. Dari 0, add(3) sukses count=3; add(4) gagal count tetap 3; add(2) sukses count=5. Karena limit-count berada 0..5, n hanya diterima jika 0≤n≤limit-count, maka count+n ≤limit, tidak overflow.
