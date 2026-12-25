# Bab 15.2 A — Evaluasi akhir C++ Basic to Wizard

## CPW15.06 — Evaluasi integratif dan gerbang penguasaan

65 soal masing-masing 3 poin, empat kasus masing-masing 15 poin. Total 255; target 204/255 dan 10/15 pada setiap kasus. Jangan mengeksekusi snippet UB sebagai percobaan. Tuliskan alasan dan batas versi/platform.

### Soal

1. Apa beda C++ dan C?
2. Apa beda standar dan compiler?
3. Apa arti N4950 di kurikulum ini?
4. Apa makna ill-formed dan UB?
5. Apa beda deklarasi fungsi dengan definisinya?
6. Mengapa input integer perlu guard?
7. Bedakan scope dan lifetime.
8. Apa arti const pada const T&?
9. Apakah std::move selalu memindahkan objek?
10. Apakah signed overflow boleh dipakai untuk modulo?
11. Apa beda direct initialization dengan list initialization untuk narrowing?
12. Apakah precedence menetapkan urutan evaluasi operand?
13. Apa beda lvalue dan xvalue?
14. Kapan const reference dapat dangling?
15. Untuk sebuah fungsi cheap value int, pilih value atau const reference?
16. Apa beda overload dan override?
17. Apa risiko lambda menangkap local by reference lalu dikembalikan?
18. Kapan optional dan expected berguna?
19. Apa makna noexcept?
20. Apa arti rule of zero?
21. Apa beda constructor dan assignment?
22. Urutan konstruksi member ditentukan oleh apa?
23. Kapan destructor dipanggil pada objek otomatis?
24. Apa arti copy elision C++17 untuk prvalue?
25. Kenapa moved-from object tidak boleh diasumsikan kosong?
26. Apa kegunaan unique_ptr?
27. Apa risiko shared_ptr cycle?
28. Apa guna weak_ptr?
29. Apa beda basic dan strong exception guarantee?
30. Apa kontrak non-owning span?
31. Mengapa base polymorphic destructor sering virtual?
32. Apa itu object slicing?
33. Apa risiko multiple inheritance diamond?
34. Kapan CRTP cocok dibanding virtual dispatch?
35. Apa syarat behavioral substitutability?
36. Kapan vector reallocation menginvalidasi pointer/iterator?
37. Apa beda map dan unordered_map?
38. Apa arti iterator end?
39. Apa risiko range view lazy?
40. Apa beda stable_sort dan sort?
41. Apa beda template parameter type dan non-type?
42. Apa tujuan dependent typename?
43. Apa arti SFINAE?
44. Concepts berbeda dari test runtime bagaimana?
45. Apa beda constexpr, consteval dan constinit?
46. Apa arti forwarding reference?
47. Apa manfaat std::variant?
48. Kapan polymorphic allocator berguna?
49. Apa itu data race?
50. Apa beda atomic relaxed counter vs publish?
51. Mengapa condition_variable wait memakai predicate?
52. Apa porsi jthread pada shutdown?
53. Apa beda coroutine dan thread?
54. Apa bahaya coroutine frame dangling?
55. Apa kelemahan pointer ke objek lintas DLL?
56. Apa itu false sharing?
57. Mengapa benchmark memakai input variatif dan hasil dikonsumsi?
58. Apa bukti UBSan pass?
59. Registry menghapus handle gen255; apa yang dilakukan?
60. Pakailah satu kontrak untuk membaca hasil dan manajemen resource pada registry.
61. Apa beda penguasaan teori dan verifikasi engineering?
62. Mengapa tidak mengoptimasi registry sebelum tes identitas?
63. Apa yang perlu untuk API asset engine yang thread-safe?
64. Apa langkah menerjemahkan contoh C++20 ke proyek C++23?
65. Apa batas 1:1 kurikulum ini?

### Studi kasus

**Kasus 1 — Lifetime dan resource.** Desain pemilik socket/memori move-only; jelaskan ctor yang gagal, destructor, move, pinjaman, dan uji.

**Kasus 2 — Template dan API.** Desain sum untuk range angka dengan konsep yang jelas; jelaskan overflow, type deduction, return type, compile-time rejection.

**Kasus 3 — Concurrency.** Rancang bounded queue dengan close/drain, mutex dan condition variable; jelaskan data race, wake, stop dan teardown.

**Kasus 4 — Capstone engine.** Tambahkan free-list pada Registry, rancang test untuk identitas, allocation failure dan performa.

### Jawaban soal

1. Dua bahasa dengan aturan berbeda, C++ mengembangkan abstraksi, lifetime, template dan resource semantics.
2. Standar kontrak; compiler salah satu implementasi yang dapat mempunyai extension.
3. Final working draft C++23; bukan C++26 atau jaminan semua library vendor.
4. Ill-formed melanggar rule; UB membuat standar tidak memberi persyaratan eksekusi terkena kondisi itu.
5. Deklarasi signature; definisi menyertakan body.
6. Format/jangkauan dapat gagal; operasi berikutnya tidak boleh memakai nilai invalid.
7. Scope wilayah nama, lifetime interval objek hidup.
8. Akses melalui referensi tidak boleh mutasi T melalui operasi non-const; objek asli bisa saja mutable dan berubah via alias lain.
9. Tidak; cast menuju xvalue, operasi move baru terjadi bila dipilih.
10. Tidak; UB. Tipe unsigned memiliki aritmetika modulo untuk tipe hasil operasi.
11. List init menolak narrowing yang didefinisikan aturan; direct init tertentu mengizinkan konversi.
12. Tidak; precedence menentukan pengelompokan sintaks.
13. Keduanya glvalue beridentitas; xvalue menunjukkan objek yang dapat digunakan ulang resource, lvalue bukan xvalue.
14. Bila objek tujuan telah dihancurkan; lifetime extension hanya pada situasi tertentu.
15. Biasanya value; nyatakan alasan biaya dan semantik.
16. Overload beberapa fungsi dengan signature berbeda; override menggantikan virtual function pada derived.
17. Reference dangling setelah local berakhir.
18. Optional presence/absence; expected value atau error detail, C++23.
19. Spesifikasi tidak melempar keluar; jika exception lolos dari fungsi non-throwing, terminate.
20. Gunakan anggota resource-owning yang mengelola special member sehingga tidak perlu mendefinisikan manual.
21. Constructor memulai objek; assignment mengubah objek yang sudah hidup.
22. Urutan deklarasi member, bukan initializer list.
23. Saat lifetime berakhir pada keluar scope normal atau unwinding sesuai aturan.
24. Pada situasi tertentu hasil dibangun langsung; tidak sama dengan semua NRVO dijamin.
25. Kontrak umum valid tetapi state unspecified untuk banyak tipe library; tipe dapat menetapkan keadaan tertentu.
26. Ownership eksklusif dengan cleanup otomatis.
27. Reference count tak nol walau graph tidak terjangkau.
28. Referensi non-owning ke shared ownership; lock menghasilkan shared owner bila masih hidup.
29. Basic menjaga invariant dan tidak bocor; strong perubahan gagal tanpa efek teramati yang dijanjikan.
30. Range contiguity dan ukuran, tidak memperpanjang lifetime data.
31. Delete objek derived melalui base pointer perlu destructor virtual sesuai kontrak.
32. Menyalin derived ke base by value membuang bagian derived.
33. Duplikasi base subobject atau ambigu; virtual inheritance memodelkan shared base bila tepat.
34. Statik, compile-time relationship dan trade-offs yang berbeda; tidak otomatis lebih cepat.
35. Perilaku subtype memenuhi kontrak penggunaan base.
36. Ketika storage berubah akibat kapasitas baru; rujukan elemen lama invalid.
37. Ordered map berbasis comparator; unordered hash, average complexity dan worst-case berbeda.
38. Sentinel/posisi one-past; tidak untuk dereference.
39. Menunda akses; sumber harus masih valid ketika view digunakan.
40. Stable_sort menjaga relative order elemen ekuivalen; sort tidak menjanjikan itu.
41. Satu mewakili tipe; lain representasi nilai parameter sesuai aturan.
42. Memberi tahu parser nama dependent yang dimaksud sebagai tipe pada konteks yang memerlukan.
43. Substitution failure pada konteks immediate tertentu bukan hard error kandidat; kandidat dapat terhapus.
44. Constraints menentukan kelayakan template saat compile-time.
45. constexpr memungkinkan constant evaluation sesuai konteks; consteval immediate; constinit static/thread storage initialization requirement, tidak menjadikan const.
46. T&& dengan T yang dideduksi dan persyaratan khusus, kategori dipertahankan via forward.
47. Mewakili satu alternatif dari set tipe dan mengunjungi dengan std::visit; tangani valueless bila relevan.
48. Memilih memory_resource runtime untuk kelompok alokasi; lifetime resource harus melampaui pengguna.
49. Akses konflik antarthread tanpa happens-before, setidaknya satu bukan atomic sesuai definisi; UB.
50. Relaxed menyelaraskan operasi objek atomic sendiri; publication data lain memerlukan synchronization seperti release/acquire.
51. Wake spuriously atau perubahan keadaan; periksa ulang kondisi di bawah lock.
52. Destructor meminta stop dan join bila joinable; task harus cooperative untuk responsiveness.
53. Coroutine dapat suspend/resume state; tidak membuat thread baru secara otomatis.
54. Handle bisa merujuk frame sudah destroyed; ownership handle eksplisit dan jangan resume setelah done.
55. ABI, runtime allocator, ownership, exceptions dan compiler/toolchain dapat berbeda.
56. Data independen pada cache line sama memicu traffic coherence dalam situasi tertentu.
57. Mengurangi dead-code elimination/constant folding dan bias workload; tetap ukur dengan protokol.
58. Fixture yang dijalankan tidak memicu check UBSan aktif; bukan proof absence all UB.
59. Retire slot, tidak wrap.
60. Return salinan optional bila handle valid; registry RAII menjaga asset, snapshot tidak pinjam storage.
61. Teori memberi alasan umum; engineering membutuhkan test, version, platform dan batas reproduksi.
62. Performa tak bernilai jika identitas rusak; invariant dahulu dan ukur setelah itu.
63. Lock/ownership protocol, synchronization dan lifecycle; testing interleaving/race, batas platform.
64. Periksa feature/version/compiler/library, migrasi terukur, ulangi tests.
65. Semua unit peta sumber terpilih; tidak mengklaim seluruh buku berbayar atau kepakaran pembaca.

### Rubrik

**Kasus 1.** Gunakan RAII dan no copy; resource dilepas sekali, moved-from valid; jangan menyimpan borrowed view setelah owner mati; simulated resource/leak counter dan error injection. Beri 5 poin kontrak, 5 poin penalaran, 5 poin uji dan batas.

**Kasus 2.** Constraints range dan operasi, accumulator representasi cukup/guard, jenis return jelas; tes int/double, empty, invalid type dan no silent overflow. Beri 5 poin kontrak, 5 poin penalaran, 5 poin uji dan batas.

**Kasus 3.** Satu mutex untuk state, predicate not empty or closed, producer menolak close, consumer drain, notify dan join; finite race-free protocol argument plus actual stress/Tsan jika tersedia terpisah. Beri 5 poin kontrak, 5 poin penalaran, 5 poin uji dan batas.

**Kasus 4.** Free-list merekam reusable slots unik, retired dikeluarkan; transaksi perubahan ketika alokasi gagal; tests stale, generation exhaustion, invalid index, corpus dan benchmark after correctness. Beri 5 poin kontrak, 5 poin penalaran, 5 poin uji dan batas.

**Kredit dan batas:** K49–K52 source-selected, soal, kasus dan solusi orisinal. Kelulusan latihan bukan audit production, sertifikasi C++, atau jaminan kemampuan hardware/driver. Domain berikutnya Graphics Engineering & Vulkan.
