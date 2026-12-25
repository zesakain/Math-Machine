# Bab 15.1 A — Proyek akhir: registry aset yang memegang invariant

Kita menggabungkan RAII, tipe, reference lifetime, standard library, template, exception safety, dan pengujian dalam satu komponen kecil yang relevan untuk engine.

Registry ini bukan engine lengkap. Ia menyimpan aset bernama, memberi identitas handle generasional, dan tidak mengembalikan pointer tanpa kontrak lifetime. Kita menggunakan model sekuensial terlebih dahulu.

## CPW15.01 — Kontrak domain dan invariant

*Registry* adalah tempat pencatatan. Dalam model ini setiap aset yang hidup mempunyai satu slot dan generasi. Handle menyimpan dua integer: indeks slot dan nomor generasi.

Bila kita menghapus aset A lalu menyimpan aset B pada slot sama, handle lama A tidak boleh mengacu ke B.

Invariant:

1. Slot kosong tidak dapat diakses.
2. Slot hidup hanya dapat dibaca dengan handle yang generasinya sama.
3. Penghapusan menaikkan generasi.
4. Generasi yang mencapai nilai maksimum tidak boleh wrap dan menghidupkan handle lama; slot dipensiunkan.
5. Hasil baca adalah salinan optional, sehingga tidak tergantung lifetime slot.

Identitas ini hanya sah untuk satu registry. Handle dari registry lain dapat mempunyai bit yang sama. Registry tidak mengklaim keamanan capability atau identitas global.

## CPW15.02 — Desain tipe dan ownership RAII

Tipe `Asset` berisi nama dan byte vector. `std::vector` dan `std::string` mengelola memorinya secara RAII.

Slot menggunakan `std::optional<Asset>`: ada aset atau tidak ada. Ini berbeda dari string kosong yang mungkin masih nilai sah.

Registry sendiri tidak bisa dicopy dan tidak bisa dipindah pada model ini. Tujuan pembatasannya agar pemilik dan ruang handle lebih jelas, bukan karena copy atau move selalu buruk.

Saat baca, registry mengembalikan salinan `std::optional<Asset>`. Pembaca dapat menyimpannya setelah aset dihapus. Hal ini menghindari dangling reference, tetapi menambah biaya copy.

Pada desain lain, kita bisa memilih immutable shared ownership atau bounded borrow. Kita harus membuat kontrak lifetime dan concurrency baru sebelum mengubah API.

## CPW15.03 — Algoritma publikasi dan exception safety

Insert mencari slot kosong yang belum retired. Jika ada, konstruksi objek pada slot dengan move. Jika tidak, buat slot baru di vector.

Kita menggunakan tipe asset yang dapat dipindah tanpa melempar exception untuk allocator standar. `static_assert` dalam fixture memeriksa asumsi ini. Penyalinan aset sebelum menjadi parameter boleh gagal tanpa mengubah registry. Pertumbuhan vector dari slot yang nothrow movable menjaga jaminan yang relevan saat alokasi gagal.

Penghapusan tidak melakukan dereference jika indeks tidak valid. Setelah memastikan handle valid, reset optional dan ubah generasi. Jika generasi telah maksimum, slot retired.

Perhatikan urutannya: periksa dahulu, lakukan operasi, baru terbitkan handle sah. Ini mengurangi keadaan separuh jadi. Jangan menyebut semua exception safety kuat sebelum memeriksa operasi mana yang bisa gagal dan invariant yang dipertahankan.

## CPW15.04 — Program lengkap dan uji identitas

Fixture C++20 ini tidak membutuhkan GPU, jaringan, sistem file, atau database. Ia menggunakan generasi 8-bit agar kejadian batas dapat diuji dengan iterasi terbatas. Dalam produk, bentuk handle, kapasitas, domain persistensi dan generasi perlu desain eksplisit.

<!-- cxx20-test: cpw-asset-registry -->
```cpp
#include <cassert>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <limits>
#include <optional>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

struct Asset {
    std::string name;
    std::vector<unsigned char> bytes;
};
struct Handle {
    std::size_t slot;
    std::uint8_t generation;
};

class Registry {
    struct Slot {
        std::uint8_t generation{1};
        bool retired{false};
        std::optional<Asset> value;
    };
    static_assert(std::is_nothrow_move_constructible_v<Asset>);
    static_assert(std::is_nothrow_move_constructible_v<Slot>);
    std::vector<Slot> slots_;

    bool valid(Handle h) const noexcept {
        return h.slot < slots_.size() &&
            slots_[h.slot].value.has_value() &&
            slots_[h.slot].generation == h.generation;
    }
public:
    Registry() = default;
    Registry(const Registry&) = delete;
    Registry& operator=(const Registry&) = delete;
    Registry(Registry&&) = delete;
    Registry& operator=(Registry&&) = delete;

    Handle insert(Asset value) {
        for (std::size_t i=0; i<slots_.size(); ++i) {
            Slot& s=slots_[i];
            if (!s.retired && !s.value) {
                s.value.emplace(std::move(value));
                return {i,s.generation};
            }
        }
        slots_.push_back(Slot{1,false,std::move(value)});
        return {slots_.size()-1,1};
    }

    std::optional<Asset> read(Handle h) const {
        if (!valid(h)) return std::nullopt;
        return slots_[h.slot].value;
    }

    bool erase(Handle h) noexcept {
        if (!valid(h)) return false;
        Slot& s=slots_[h.slot];
        s.value.reset();
        if (s.generation==std::numeric_limits<std::uint8_t>::max()) {
            s.retired=true;
        } else {
            ++s.generation;
        }
        return true;
    }
};

int main() {
    Registry r;
    Handle a=r.insert({"stone",{1,2,3}});
    assert(r.read(a)->name=="stone");
    auto snapshot=r.read(a);
    assert(r.erase(a));
    Handle b=r.insert({"sky",{4}});
    assert(b.slot==a.slot && b.generation!=a.generation);
    assert(!r.read(a) && !r.erase(a));
    assert(snapshot->bytes.size()==3);
    assert(r.read(b)->bytes[0]==4);

    // Retire one slot after generation exhaustion.
    Handle current=b;
    while (current.generation<255) {
        Handle old=current;
        assert(r.erase(current));
        current=r.insert({"snow",{7}});
        assert(old.slot==current.slot);
        assert(!r.read(old));
    }
    assert(current.generation==255);
    const auto retired=current.slot;
    assert(r.erase(current));
    Handle next=r.insert({"tree",{8}});
    assert(next.slot!=retired);
    assert(!r.read(a) && !r.read(b) && !r.read(current));
    assert(!r.read(Handle{999999,1}));
    assert(r.read(next)->name=="tree");

    // Vector reallocation cannot invalidate value-based handles.
    std::vector<Handle> hs;
    for (int i=0;i<1024;++i)
        hs.push_back(r.insert({std::to_string(i),{9}}));
    for (int i=0;i<1024;++i)
        assert(r.read(hs[static_cast<std::size_t>(i)])->name==std::to_string(i));
    assert(r.read(next)->bytes[0]==8);
    std::cout << "registry generation retirement, snapshot and growth verified\n";
}
```

Satu hal penting adalah operator and `&&` pada valid melakukan short-circuit. Bila indeks melewati ukuran vector, dua ekspresi berikutnya tidak membaca slot.

Fixture mengejar mutasi generasi sampai maksimum. Pengujian ini lebih kuat daripada sekadar memasukkan satu aset dan menghapusnya, karena memeriksa skenario identitas lama dan wrap.

## CPW15.05 — Analisis biaya, batas dan tindak lanjut

Insert pada model ini mencari slot kosong secara linear. Jika jumlah slot adalah $s$, worst-case pencarian adalah $O(s)$. Vector growth bisa menyebabkan perpindahan sejumlah slot. Read validasi indeks $O(1)$, tetapi salinan payload memerlukan waktu sesuai ukuran data.

Erase validasi $O(1)$ plus penghancuran resource. Deallocation aktual dapat memiliki karakteristik implementasi sendiri.

Jangan mengubah kompleksitas menjadi angka mikrodetik tanpa benchmark yang benar. Perbaikan berikutnya dapat menggunakan free-list dan kontrak exception safety yang sesuai. Tetapi kita tidak mengambil optimisasi itu jika membuat invariant identitas rusak.

Registry ini tidak thread-safe. Jika beberapa thread membaca/menulis bersama tanpa protokol sinkronisasi, data race mungkin terjadi. Unit concurrency mengajarkan cara membangun kontrak tersebut; kode ini sengaja tidak mengklaimnya.

### Latihan

1. Jelaskan mengapa nama aset saja tidak cukup sebagai identitas.
2. Tunjukkan masalah handle yang hanya menyimpan indeks.
3. Apa yang terjadi pada generation 255 setelah dihapus?
4. Mengapa slot retired tidak digunakan lagi?
5. Apa yang terjadi jika copy snapshot gagal sebelum operasi selesai?
6. Mengapa vector reallocation tidak merusak handle nilai?
7. Apa akibat jika read mengembalikan `Asset&`?
8. Mengapa non-owning pointer dapat dangling setelah erase?
9. Jelaskan biaya read payload berukuran m.
10. Mengapa insert belum O(1)?
11. Buat free-list konseptual; invariant apa yang harus dipertahankan?
12. Mengapa tidak boleh mengklaim thread-safe dari test sekuensial?
13. Bagaimana menguji kegagalan alokasi secara deterministik?
14. Berikan counterexample bahwa generasi mengidentifikasi lintas registry.
15. Rancang versi ABI C yang memberikan handle integer dan mekanisme copy-out.

### Jawaban

1. Nama dapat berulang atau berubah.
2. A dihapus, B memakai indeks sama; handle A akan keliru menunjuk B.
3. Slot dikosongkan dan retired.
4. Menghindari wrap sehingga handle awal valid lagi.
5. Operasi read gagal; registry tidak berubah karena hanya membaca.
6. Handle tidak menyimpan alamat, melainkan indeks/generasi; indeks logis elemen tetap pada push_back.
7. Pemanggil harus mematuhi lifetime dan invalidation; erase/reallocation dapat merusak referensi.
8. Objek telah berakhir lifetime atau pindah storage.
9. Validasi indeks O(1), copy nama dan byte sebanding ukuran payload.
10. Scan slot dari awal.
11. Daftar hanya slot kosong yang boleh dipakai, tanpa duplikasi dan tidak mencakup retired; penghapusan menambah satu kali; insert mengambil hanya setelah keberhasilan.
12. Tidak menguji interleaving atau happens-before.
13. Pakai allocator/injection yang menolak alokasi tertentu; verifikasi registry tetap invariant setelah error.
14. Registry A dan B sama-sama punya slot 0 dan generation 1.
15. Tentukan handle domain, tipe fixed-width, error code, panjang buffer, siapa mengalokasi/membebaskan, batas exception, dan lifetime.

### Evaluasi proyek

**E1.** Gambarkan lifecycle slot dari 1 sampai retired. **E2.** Jelaskan exception safety insert read erase dengan asumsi. **E3.** Rancang test negatif lintas domain, overflow generasi, invalid index. **E4.** Buat rencana free-list tanpa mengganti kontrak. **E5.** Jelaskan apa yang diperlukan untuk shared registry multithread.

### Solusi

E1. Kosong gen1, hidup gen1, erase → kosong gen2, berulang, terakhir hidup gen255, erase→retired. E2. Move asset/slot nothrow diperiksa, alokasi vector dapat gagal sebelum publikasi; read menyalin dan tidak mutasi; erase tidak melempar dalam tipe resource ini. E3. Lintas domain belum dicegah sehingga harus menjadi documented limitation atau ubah handle; two others wajib ditolak. E4. Free-list menyimpan indeks yang reusable, invariant eksplisit, uji exception injection; jangan revive retired. E5. Define lock scope, handle validation dan access atomic terhadap erase, return snapshot atau ownership aman, shutdown dan pengujian race. Tidak mengklaim thread-safe sebelum dibangun/diuji.

**Kredit:** K49 N4950 [basic.life], [class.copy.ctor], [vector.capacity], [vector.modifiers], [optional] dan [except]; K50 Core Guidelines R.1/R.20, C.20/C.66. Registry, handle generasi, kode, oracle dan latihan orisinal. Tidak menyatakan kompatibilitas ABI atau performa production.
