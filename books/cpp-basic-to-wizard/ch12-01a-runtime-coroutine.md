# Bab 12.1 A — Runtime lanjutan, coroutine dan batas ABI

## CPW12.01 — Coroutine, promise dan handle

Coroutine adalah fungsi yang dapat menangguhkan eksekusinya dan melanjutkan kemudian. Kata co mengisyaratkan kerja sama; tidak ada jaminan thread baru. Dalam C++, keberadaan co_await, co_yield atau co_return membuat definisi memenuhi sintaks coroutine.

Promise type mengatur protokol antara bahasa dan tipe hasil coroutine. Ia bukan std::promise dari futures. Pada contoh kita, promise menyimpan nilai terakhir dan exception.

coroutine_handle adalah handle terhadap coroutine state. Handle dasar bukan pemilik otomatis. Menyalin handle tanpa kebijakan kepemilikan dapat menghasilkan dua pihak yang menghancurkan state sama. Buat RAII wrapper yang memegang hak destroy tunggal dan memindahkan hak itu saat move.

## CPW12.02 — Suspend, resume dan masa hidup state

Suspend berarti menunda kemajuan eksekusi, bukan menghapus state. Resume meneruskan eksekusi dari titik penangguhan sesuai protokol. Compiler menyimpan informasi yang diperlukan untuk melanjutkan, termasuk parameter dan lokal yang hidup lintas suspend.

initial_suspend menentukan apakah tubuh mulai segera atau ditunda. final_suspend menentukan perilaku ketika fungsi selesai. Jika final_suspend menangguhkan, owner dapat menghancurkan frame setelah done. Jika frame otomatis dihancurkan, handle lama tidak boleh dipakai.

resume hanya sah pada coroutine suspended dan bukan di final suspend. destroy juga mempunyai prasyarat state suspended yang sah. done bukan pemeriksa pointer usang. Handle yang dangling tetap tidak sah.

Referensi sebagai parameter tidak memperpanjang lifetime referent. Coroutine yang meminjam lokal pemanggil dapat kembali dari suspend setelah lokal itu hilang. Hindari lambda coroutine dengan tangkapan yang berakhir terlalu awal. Gunakan nilai yang dimiliki jika cocok.

## CPW12.03 — Awaiter, penjadwalan dan pembatalan

Awaiter adalah objek protokol yang dipakai co_await. Secara konseptual:

1. await_ready menentukan apakah perlu suspend.
2. Jika belum siap, await_suspend menerima handle dan mengatur kelanjutan. Bentuk void, bool, dan handle memberikan perilaku berbeda.
3. await_resume memberi nilai hasil atau melaporkan kegagalan pada kelanjutan.

Promise dapat menyediakan await_transform untuk transformasi operand yang relevan; operator co_await dapat memilih awaiter. Ini bukan event loop otomatis. Scheduler dan I/O library harus menyediakan kapan kelanjutan siap.

Pemanggilan await_suspend bisa menerbitkan handle ke thread lain. Coroutine mungkin dilanjutkan sebelum await_suspend kembali. Desain tidak boleh mengakses state yang sudah tidak valid setelah publikasi. Jangan resume bersamaan, jangan destroy ketika operasi masih menyimpan hak resume, dan jangan memegang mutex lintas suspend tanpa kontrak yang benar.

Cancellation adalah protokol kerja sama. Stop request saja tidak membatalkan callback terdaftar. Pastikan unregister atau completion telah terkoordinasi sebelum menghancurkan state.

## CPW12.04 — Generator dan co_yield

Generator menghasilkan nilai bertahap. co_yield e setara dengan penerapan co_await terhadap hasil promise.yield_value(e). Ini memungkinkan pembaca meminta nilai berikutnya satu per satu.

Misalkan generator menghasilkan 4, 7, 10. Setelah panggilan next pertama, state berhenti pada yield 4. Panggilan berikutnya melanjutkan, menghasilkan 7. Ketika tubuh selesai, pembaca mendapat status tidak ada nilai lagi.

C++23 menyediakan std::generator dengan kontrak range/input yang spesifik; ketersediaan pustaka bergantung toolchain. Kita mengimplementasikan generator integer minimal C++20 agar protokol terlihat, bukan pengganti std::generator.

Nilai yang dikembalikan berupa referensi ke frame hanya dapat dipakai selama lifetime yang dijanjikan. Contoh kita mengembalikan integer salinan sehingga pembaca tidak menyimpan referensi yang akan tertimpa.

## CPW12.05 — Pengangkutan exception

Exception yang keluar dari tubuh coroutine ditangani melalui promise.unhandled_exception sesuai transformasi coroutine. Implementasi dapat menyimpan std::exception_ptr dan melempar kembali saat konsumen mengambil hasil. Exception pada tahap pembuatan state atau parameter dapat memiliki alur lain; jangan menyimpulkan semua exception disimpan promise.

Dalam model kita, pemanggil next mengamati exception setelah resume mengakhiri coroutine di final suspend. Ia tidak mencoba resume lagi. RAII owner kemudian destroy state tepat sekali.

## CPW12.06 — Allocator, PMR dan monotonic resource

Allocator memasok penyimpanan sesuai kontrak tipe dan container. PMR (*polymorphic memory resources*) memisahkan antarmuka resource dari kebijakan alokasi runtime. std::pmr::vector<int> dapat menerima resource berbeda tanpa mengganti tipe container.

monotonic_buffer_resource cocok untuk alokasi banyak objek sementara yang dilepas serentak. Deallocate individual tidak mengembalikan ruang kepada resource untuk penggunaan kembali menurut model monotonic. Saat buffer tidak cukup, resource dapat meminta penyimpanan upstream.

Release resource bukan pemanggilan destructor semua objek yang dibangun di dalamnya. Hancurkan container dan objek yang menggunakan resource lebih dahulu; baru release atau destroy resource. Resource juga harus hidup lebih lama dari allocator/container yang menggunakannya.

Tidak ada jaminan bahwa PMR membuat semua operasi lebih cepat atau bebas thread safety. Gunakan resource dan pengukuran yang sesuai pola alokasi.

## CPW12.07 — Alignment, object storage dan placement new

Alignment berasal dari penjajaran alamat. Tipe mempunyai persyaratan alignment dan size. Buffer berisi byte tidak otomatis menjadi objek T yang hidup hanya karena ukuran cukup.

Untuk membangun objek secara eksplisit, gunakan penyimpanan yang cukup dan terjajar, lalu placement new atau construct_at sesuai kontrak. Placement new standar untuk pointer yang diberikan tidak mengalokasikan ruang baru. Setelah dipakai, panggil destructor/destroy_at yang sesuai sebelum menggunakan ulang storage atau membebaskannya.

Jangan delete pointer ke objek yang dibangun pada array byte lokal dengan placement new. Penyimpanan itu tidak berasal dari allocating new yang sesuai.

Lifetime berbeda dari alamat; pointer lama tidak selalu otomatis dapat dipakai setelah reuse. Aturan transparent replaceability dan std::launder mempunyai kondisi spesifik. Cara sederhana adalah memakai pointer hasil konstruksi baru.

## CPW12.08 — Dynamic library dan batas ABI

API menjelaskan bagaimana sumber memanggil layanan. ABI (*application binary interface*) menjelaskan kontrak pada level representasi biner, misalnya calling convention, export symbol, alignment/layout, dan aturan interoperabilitas toolchain.

Library dinamis dapat dimuat atau ditaut secara dinamis melalui mekanisme OS/toolchain. ISO C++ tidak menyediakan satu API portable untuk seluruh proses tersebut. extern "C" meminta language linkage, tetapi bukan jaminan kompatibilitas seluruh ABI lintas platform/compiler.

Mempertukarkan std::string, exception, kelas polymorphic, atau allocator lintas library yang dibangun dengan runtime/setting berbeda dapat melanggar kontrak implementasi. Gunakan API sempit, versi eksplisit, handle opaque dan fungsi penghancuran yang disediakan library. Jangan unload library saat masih ada objek, callback atau thread yang akan memakai kodenya.

Microsoft mendokumentasikan khusus risiko alokasi di satu CRT/heap dan dealokasi di CRT/heap lain. Ini contoh platform konkret, bukan hukum bahwa setiap batas DLL harus memakai C ABI.

## CPW12.09 — C ABI, FFI dan ownership

FFI (*foreign function interface*) memungkinkan bahasa atau runtime saling memanggil. Desain kontrak bukan sekadar menyamakan parameter.

Contoh layanan opaque: make_handle memperoleh pointer atau null bila gagal; read_handle menerima handle hidup dan pointer output valid; destroy_handle menerima handle dan membebaskannya pada sisi pembuat. Pemilik tidak menggunakan handle setelah destroy. Status numerik membawa kegagalan tanpa exception melewati batas.

Buffer caller-owned memerlukan ukuran, kapasitas, lifetime dan encoding yang diketahui. Untuk struct versi biner, sepakati layout target, ukuran, alignment, versi dan aturan ekspansi. Jangan menyamakan fixed-width integer dengan jaminan ABI lintas semua sistem.

### Laboratorium C++20: coroutine, PMR, storage dan kontrak handle

Kode ini satu translation unit, bukan tes DLL lintas toolchain. Ia mencakup penghancuran state, exception, arena dan pasangan fungsi C linkage.

<!-- cxx20-test: cpw12-runtime-contract -->
```cpp
#include <cassert>
#include <coroutine>
#include <cstddef>
#include <exception>
#include <memory>
#include <memory_resource>
#include <new>
#include <optional>
#include <stdexcept>
#include <utility>
#include <vector>

class IntStream {
public:
    struct promise_type {
        int value=0;
        std::exception_ptr error;
        IntStream get_return_object() noexcept {
            return IntStream{std::coroutine_handle<promise_type>::from_promise(*this)};
        }
        std::suspend_always initial_suspend() noexcept { return {}; }
        std::suspend_always final_suspend() noexcept { return {}; }
        std::suspend_always yield_value(int v) noexcept {
            value=v; return {};
        }
        void return_void() noexcept {}
        void unhandled_exception() noexcept {error=std::current_exception();}
    };
private:
    std::coroutine_handle<promise_type> h;
    explicit IntStream(std::coroutine_handle<promise_type> v) noexcept:h(v){}
public:
    IntStream(IntStream const&)=delete;
    IntStream& operator=(IntStream const&)=delete;
    IntStream(IntStream&& other) noexcept:h(std::exchange(other.h,{})){}
    ~IntStream(){if(h) h.destroy();}
    std::optional<int> next(){
        if(!h || h.done()) return std::nullopt;
        h.resume();
        if(h.promise().error) std::rethrow_exception(h.promise().error);
        if(h.done()) return std::nullopt;
        return h.promise().value;
    }
};
struct Guard {
    int* n;
    explicit Guard(int& v):n(&v){++*n;}
    ~Guard(){--*n;}
};
IntStream series(int& active){
    Guard g(active);
    co_yield 4; co_yield 7; co_yield 10;
}
IntStream failure(){
    co_yield 5;
    throw std::runtime_error("example");
}
struct alignas(32) Item {
    int x;
    explicit Item(int v):x(v){}
};
struct Handle { int v; };
extern "C" Handle* demo_make(int value) noexcept {
    try { return new Handle{value}; }
    catch(...) { return nullptr; }
}
extern "C" int demo_read(Handle const* h,int* out) noexcept {
    if(!h || !out) return 1;
    *out=h->v;
    return 0;
}
extern "C" void demo_drop(Handle* h) noexcept {delete h;}

int main(){
    int active=0;
    {
        auto stream=series(active);
        assert(active==0);
        assert(stream.next()==4);
        assert(active==1);
        auto moved=std::move(stream);
        assert(!stream.next());
        assert(moved.next()==7);
        assert(moved.next()==10);
        assert(!moved.next());
        assert(active==0);
    }
    {
        auto early=series(active);
        assert(early.next()==4);
        assert(active==1);
    }
    assert(active==0);
    auto bad=failure();
    assert(bad.next()==5);
    bool caught=false;
    try { (void)bad.next(); }
    catch(std::runtime_error const&) {caught=true;}
    assert(caught);
    assert(!bad.next());

    alignas(std::max_align_t) std::byte buffer[1024];
    std::pmr::monotonic_buffer_resource arena(buffer,sizeof buffer);
    {
        std::pmr::vector<int> v(&arena);
        v.push_back(9); v.push_back(12);
        assert(v[0]+v[1]==21);
    }
    arena.release();

    alignas(Item) std::byte storage[sizeof(Item)];
    Item* item=::new(static_cast<void*>(storage)) Item(31);
    assert(item->x==31);
    std::destroy_at(item);

    Handle* h=demo_make(17);
    assert(h!=nullptr);
    int out=0;
    assert(demo_read(h,&out)==0 && out==17);
    assert(demo_read(nullptr,&out)==1);
    demo_drop(h);
}
```

Parameter active pada generator sengaja dipinjam dari main yang bertahan lebih lama daripada seluruh frame; ini bukan izin referensi coroutine umum. Contoh next hanya untuk generator sinkron dengan yield/final_suspend, bukan awaiter asinkron. Assertion perlu aktif untuk tes; kode produksi jangan memasukkan efek penting di dalam assertion.

### Referensi

K49 N4950 [declarations.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/declarations.tex), dcl.fct.def.coroutine dan dcl.link; [expressions.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/expressions.tex), expr.await/yield/new; [support.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/support.tex), coroutine.traits, coroutine.handle.resumption, coroutine.handle.promise, new.delete.placement; [memory.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/memory.tex), mem.res.class, mem.poly.allocator.class, mem.res.monotonic.buffer, obj.lifetime; [basic.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/basic.tex), basic.life dan basic.align. K50 [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#sscp-coro), CP.51–53. Dokumentasi resmi Microsoft [DLL CRT boundary](https://learn.microsoft.com/en-us/cpp/c-runtime-library/potential-errors-passing-crt-objects-across-dll-boundaries), bagian Causes dan contoh CRT, sebagai rujukan platform tambahan; bukan jaminan ABI universal.

## Latihan

1. Coroutine menjamin thread baru?
2. Apa beda coroutine promise dan std::promise?
3. Handle biasa owner otomatis?
4. Menyalin dua owner destroy dapat menghasilkan apa?
5. initial_suspend always berarti?
6. final_suspend always berarti?
7. Boleh resume saat final suspend?
8. Apakah done memvalidasi handle dangling?
9. Parameter referensi memperpanjang lifetime?
10. Mengapa capture lambda coroutine berbahaya?
11. await_ready true, perlu suspend?
12. await_suspend menerima apa?
13. await_resume memberi apa?
14. Apakah co_await otomatis membuat event loop?
15. Menghancurkan frame sementara callback menyimpan handle?
16. Boleh resume dua thread bersamaan?
17. co_yield diterjemahkan melalui?
18. Urutan 2,5,8. next ketiga?
19. Setelah final suspend, next dalam wrapper kita?
20. Generator menyimpan referensi ke hasil di frame. Risiko?
21. unhandled_exception pada wrapper kita melakukan apa?
22. Apakah semua exception saat konstruksi coroutine selalu disimpan promise?
23. PMR singkatan?
24. Allocator menentukan apa?
25. Monotonic deallocate individual mengembalikan ruang untuk reused?
26. Resource release memanggil destructor seluruh objek?
27. Urutan lifetime vector PMR dan resource?
28. Apakah PMR otomatis thread-safe?
29. Ukuran cukup, alignment salah. Placement new sah?
30. Apa fungsi placement new standar dengan pointer?
31. Bagaimana mengakhiri objek pada buffer lokal?
32. Pointer hasil konstruksi baru dipakai karena?
33. ABI berbeda dari API?
34. extern C menjamin ABI semua sistem?
35. ISO C++ punya mekanisme load DLL universal?
36. Kenapa hindari objek STL lintas runtime incompatible?
37. Kapan library boleh unload?
38. Apa fungsi opaque handle?
39. Siapa membebaskan handle?
40. Satu translation unit lulus tes. Bukti ABI silang DLL?

## Evaluasi

1. Jelaskan urutan initial suspend→yield→final suspend wrapper.
2. Bagaimana mencegah double destroy ketika wrapper move?
3. Apa prasyarat destroy pada contoh?
4. Tunjukkan bug referensi lifetime.
5. Mengapa cancellation perlu koordinasi callback?
6. Jelaskan pengangkutan exception pada generator.
7. Mengapa destroy vector sebelum arena.release?
8. Apa syarat placement new aman?
9. Rancang API C linkage untuk resource.
10. Apa yang harus diverifikasi sebelum library biner didistribusikan?

## Kunci latihan

1. Tidak.
2. Coroutine promise protokol bahasa; std::promise shared state future.
3. Tidak.
4. Double destroy, pelanggaran lifetime.
5. Tubuh ditunda sebelum langkah pertama.
6. State tetap suspended di akhir, owner destroy.
7. Tidak.
8. Tidak.
9. Tidak.
10. Closure dapat hancur sebelum resume.
11. Tidak untuk mekanisme await tersebut.
12. Coroutine handle.
13. Hasil atau exception sesuai protokol.
14. Tidak.
15. Tidak aman; selesaikan protokol pembatalan.
16. Tidak tanpa kontrak yang menjamin; risiko data race.
17. co_await promise.yield_value.
18. 8.
19. nullopt tanpa resume.
20. Referensi dapat tertimpa atau dangling.
21. Menyimpan current_exception.
22. Tidak.
23. Polymorphic memory resources.
24. Kontrak penyediaan storage bagi objek/container.
25. Tidak.
26. Tidak.
27. Vector dihancurkan dahulu, kemudian resource.
28. Tidak.
29. Tidak.
30. Membangun objek di storage yang diberikan; tidak mengalokasikan ruang baru.
31. destroy_at/destructor, bukan delete pointer itu.
32. Menjaga referensi pada lifetime objek baru tanpa asumsi reuse.
33. ABI kontrak biner; API antarmuka pada sumber/kontrak penggunaan.
34. Tidak.
35. Tidak.
36. Layout, allocator, implementasi bisa tidak kompatibel.
37. Setelah tak ada penggunaan kode/objek/callback terkait yang masih hidup.
38. Menyembunyikan layout internal dan memberi akses melalui kontrak.
39. Fungsi penghancuran dari pihak pembuat menurut kontrak.
40. Tidak.

## Kunci evaluasi

1. Buat state tertunda, resume mencapai yield dan menangguh, resume berikutnya lanjut, selesai di final suspend lalu owner destroy.
2. Transfer handle dan kosongkan sumber; larang copy.
3. Handle menunjuk coroutine valid suspended, tidak ada resume/callback bersamaan.
4. Coroutine menyimpan referensi lokal pemanggil, suspend, pemanggil keluar scope lalu coroutine resume membaca referensi usang.
5. Stop request tidak otomatis menghapus hak resume; callback masih dapat memakai frame yang dihancurkan.
6. unhandled_exception menyimpan exception_ptr; setelah resume next memeriksa dan rethrow.
7. Vector masih memiliki objek/storage yang dikaitkan resource; release dapat membuat storage tidak valid tanpa destructor objek.
8. Storage size/alignment cukup, lifetime yang sesuai, pakai pointer hasil konstruksi dan hancurkan sebelum storage berakhir.
9. Fungsi create/status/null, fungsi operasi dengan pointer dan ukuran sah, destroy dari pihak pembuat; jangan lempar exception melewati batas.
10. Target ABI, compiler/runtime/flags, versi, layout, export, ownership, linking dan tes lintas boundary aktual.

Ketuntasan: 8/10; seluruh soal lifetime, cancellation dan ownership harus benar.
