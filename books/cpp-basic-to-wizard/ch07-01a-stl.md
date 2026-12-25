# Bab 7.1 A — STL, kontainer, iterator dan range

STL adalah singkatan *Standard Template Library*. Dalam penggunaan umum, istilah itu merujuk pada gaya pemrograman kontainer, iterator dan algoritma generik dalam standard library C++.

Kita tidak perlu menulis semua struktur data sendiri. Kita perlu mengetahui operasi dan kontrak yang tersedia supaya pemilihan struktur sesuai kebutuhan.

## CPW07.01 — Iterator, sentinel dan model range

*Iterator* berarti pengulang atau alat penelusur. Ia merupakan abstraksi posisi pada urutan elemen; tidak harus pointer mentah.

Sebuah rentang dapat dinyatakan melalui iterator awal dan sentinel akhir. Interval setengah terbuka $[first,last)$ mencakup seluruh elemen yang dapat ditelusuri dari first hingga sebelum last.

Untuk vector kosong, begin dan end sama. Iterator akhir tidak menunjukkan elemen yang dapat didereferensi.

Model kapasitas iterator:

| Model | Kemampuan utama |
|---|---|
| input | membaca dan maju, bisa single-pass |
| output | menulis dan maju menurut kontrak |
| forward | maju dan multi-pass |
| bidirectional | juga bergerak mundur |
| random access | melompat dan menghitung jarak konstan |
| contiguous | juga menjamin penyimpanan elemen kontigu |

Kategori output bukan rantai subtipe input yang sederhana. Suatu iterator dapat memenuhi beberapa konsep berbeda.

Sentinel dalam C++ ranges dapat mempunyai tipe berbeda dari iterator. Karena itu jangan mengasumsikan hasil end selalu dapat diperlakukan sebagai iterator yang bisa dibalik.

Range-based for menelusuri begin hingga end. Dengan `for (auto& x : v)`, x dapat merujuk elemen; dengan `auto x`, ia memperoleh nilai menurut deduksi tipe dan sifat iterator. Pada iterator proxy, arti deduksi auto memerlukan perhatian khusus.

## CPW07.02 — Vector dan string

`std::vector<T>` mengelola urutan elemen dinamis. Tipe T selain bool memperoleh kontinuitas penyimpanan yang dijanjikan. Spesialisasi vector<bool> tidak boleh diasumsikan seperti array bool biasa.

Bedakan size dari capacity.

```cpp
std::vector<int> v{7, 3, 5};
v.reserve(20);
```

Setelah operasi sukses, size tetap 3 dan capacity paling sedikit 20. Tidak ada 17 elemen tambahan yang dapat diakses. `resize(20)` barulah mengubah jumlah elemen.

Vector mendukung akses indeks konstan. Penambahan di akhir mempunyai biaya diamortisasi konstan; penambahan di tengah bisa linear.

`std::string` memiliki urutan char kontigu. Ia bisa berisi karakter null di tengah; size menghitung jumlah char, bukan panjang Unicode dalam grapheme atau code point. Data string yang sah memiliki null terminator pada data()+size(), tetapi jangan menafsirkan seluruh isi sebagai C-string jika ada null internal.

String dan vector mengelola storage sendiri. Algoritma resize, reserve dan aturan invalidasi tidak identik. Jangan menyalin aturan vector bulat-bulat ke string.

Untuk vector, `at(i)` memeriksa batas dan melempar out_of_range jika indeks tidak sah. `operator[]` menuntut indeks sah; akses di luar batas bukan cara aman untuk memeriksa keberadaan elemen.

String memiliki ketentuan khusus pada indeks size() yang merujuk nilai terminator; kita tidak memperlakukannya sebagai elemen isi ataupun tempat menulis karakter bukan null.

## CPW07.03 — Deque dan list

Deque (*double-ended queue*) memungkinkan penambahan dan pengurangan pada kedua ujung dengan biaya konstan untuk satu elemen. Ia mendukung random access tetapi tidak menjamin seluruh storage kontigu.

List adalah urutan dengan iterator bidirectional. Penyisipan atau penghapusan satu elemen pada posisi iterator yang sudah diketahui mempunyai biaya konstan. Tetapi mencari posisi elemen ke-k dengan berjalan dari awal membutuhkan hingga $O(k)$ langkah.

Contoh: jika pekerjaan selalu menambah item ke depan dan belakang serta membutuhkan akses indeks, deque patut dipertimbangkan. Jika pekerjaan memerlukan penyisipan di lokasi yang sudah diketahui dengan iterator dan kestabilan referensi elemen lain, list dapat cocok.

Performa juga dipengaruhi locality, alokasi, ukuran elemen dan pola akses. Biaya konstan algoritmik tidak menjamin list lebih cepat daripada vector.

Forward_list menawarkan iterator forward saja dan tidak memiliki size() biasa. Pilih jika operasinya sesuai, bukan semata karena nama lebih pendek.

## CPW07.04 — Map, set dan relasi urutan

Ordered associative container memakai relasi pengurutan terhadap key.

Map menyimpan pasangan key dan mapped value. Set menyimpan key. Keduanya mendukung key unik menurut ekuivalensi comparator.

Jika `comp` adalah relasi pengurutan, dua key a dan b ekuivalen bila:

```math
\neg\mathrm{comp}(a,b)\land\neg\mathrm{comp}(b,a).
```

Ekuivalensi ini tidak harus sama dengan operator==.

Comparator harus memenuhi strict weak ordering: tidak kurang dari dirinya sendiri, transitif, dan relasi ekuivalensi yang diinduksi juga transitif. Comparator `a <= b` tidak sah karena `comp(a,a)` benar.

Map menawarkan lookup logaritmik. Implementasi sering memakai pohon seimbang, tetapi standar tidak menentukan red-black tree sebagai satu-satunya cara.

`m[key]` pada map mutable dapat menyisipkan key yang belum ada dan value yang sesuai value-initialization. Untuk pembacaan yang tidak boleh menambah entri, gunakan find, contains, atau at sesuai kontrak.

Set tidak menyimpan mapped value. Multimap dan multiset mengizinkan key ekuivalen lebih dari satu; gunakan equal_range bila ingin menelusuri kelompok terkait.

Key yang menjadi dasar urutan tidak boleh diubah melalui iterator seolah-olah key biasa yang bebas diganti. Perubahan key memerlukan operasi kontainer yang sesuai agar invariant terjaga.

## CPW07.05 — Unordered container dan hash

Hash function memetakan key ke kode hash. Unordered_map dan unordered_set memakai hash dan relasi kesetaraan key.

Kewajiban penting: jika predikat kesetaraan menyatakan a dan b sama, hash(a) dan hash(b) harus sama. Kebalikannya tidak diwajibkan. Dua key berbeda dapat mempunyai hash sama; ini collision.

Kontainer mengorganisasi elemen ke bucket. Rata-rata banyak operasi lookup dapat berbiaya konstan; worst-case-nya dapat linear. Hasil bergantung distribusi hash dan kondisi kontainer.

Load factor adalah perbandingan jumlah elemen dengan jumlah bucket:

```math
\mathrm{load\ factor}=\frac{n}{b}.
```

Jika n=24 dan bucket_count=12, load factor adalah 2. Angka ini bukan jumlah pasti per bucket. Distribusinya bisa tidak merata.

`reserve` dan `rehash` pada unordered container berkaitan dengan kapasitas bucket, bukan aturan kapasitas elemen vector. Rehash mengubah posisi iterasi dan membatalkan iterator, tetapi tidak membatalkan pointer atau referensi ke elemen yang tetap ada.

Jangan bergantung pada urutan traversal hash map untuk hasil yang harus deterministik menurut key. Jika butuh urutan, urutkan key atau pilih ordered map.

## CPW07.06 — Stack, queue dan priority_queue

Container adaptor membatasi antarmuka suatu kontainer dasar supaya cocok dengan pola aktivitas tertentu.

Stack menerapkan LIFO (*last in, first out*). Item terakhir yang dimasukkan keluar pertama.

Queue menerapkan FIFO (*first in, first out*). Item pertama yang masuk keluar pertama.

Priority_queue mengambil item menurut prioritas comparator, bukan urutan kedatangan. Dengan std::less<int> default, top adalah elemen terbesar. Untuk mendapatkan elemen terkecil memakai int, std::greater<int> dapat digunakan.

Contoh urutan push 4, 8, 2.

- Stack: top 2.
- Queue: front 4.
- Priority queue default: top 8.

Pop tidak mengembalikan nilai elemen sebagai return. Baca top atau front dahulu jika diperlukan, lalu pop. Operasi front/top/pop mensyaratkan kontainer tidak kosong.

Jika dua item mempunyai prioritas ekuivalen, jangan asumsikan priority_queue mempertahankan kedatangan. Tambahkan tie-breaker yang sah jika kebutuhan memerlukan urutan pasti.

## CPW07.07 — Invalidasi dan kompleksitas

*Invalidation* berarti identitas posisi atau akses yang sebelumnya sah tidak lagi boleh dipakai. Memori mungkin terlihat masih sama pada debugger, tetapi kontrak iterator tidak mengizinkan penggunaannya.

Aturan umum bagi operasi yang dipilih:

| Operasi | Iterator/referensi yang perlu diperhatikan |
|---|---|
| vector insert dengan realokasi | semua iterator, pointer, referensi elemen dan end menjadi invalid |
| vector insert tanpa realokasi | posisi insertion dan sesudahnya, termasuk end, menjadi invalid |
| vector erase | iterator dan referensi di posisi hapus dan sesudahnya invalid |
| deque insert di ujung | semua iterator invalid, referensi elemen lama tetap valid |
| deque insert tengah | iterator dan referensi elemen invalid |
| list insert | iterator dan referensi elemen lama tetap valid |
| list erase | iterator/referensi elemen terhapus invalid |
| map/set insert | iterator/referensi elemen lama tetap valid |
| unordered rehash | iterator invalid, referensi/pointer elemen yang masih ada tetap valid |

Tabel hanya mencakup operasi itu. Deque erase, swap, assign, string modification, dan adaptor lainnya memiliki aturan lebih rinci. Untuk deque erase di ujung pertama yang tidak menghapus elemen terakhir, hanya akses elemen terhapus yang invalid; erase tengah dapat menginvalidasi semuanya termasuk end.

Jangan menguji invalidation dengan dereferensi iterator invalid. Gunakan model logis, peroleh iterator baru, dan periksa hasil yang masih berada dalam kontrak.

### Amortisasi bukan batas satu panggilan

Jika model vector tumbuh dengan menggandakan kapasitas, pemindahan elemen pada realokasi sampai kapasitas $2^k$ membutuhkan jumlah:

```math
1+2+4+\cdots+2^{k-1}=2^k-1.
```

Jadi total biaya relocation untuk banyak append pada model pertumbuhan tersebut linear terhadap kapasitas akhir. Biaya rata-rata sepanjang rangkaian konstan, walau satu append mungkin mahal.

Standar menjanjikan amortized complexity dalam kondisi yang ditetapkan, bukan faktor pertumbuhan tepat 2, alokasi tertentu, atau deadline mikrodetik.

## CPW07.08 — Algoritma generik dan sorting

Algoritma menerima iterator atau range sesuai operasi yang dibutuhkan. Dengan begitu struktur data dan metode pemrosesan dapat dipisahkan.

`std::find` mencari nilai pada rentang. Hasil dibandingkan dengan akhir rentang sebelum dereferensi.

`std::sort` memerlukan random access iterator dan relasi pengurutan yang sah. Ia menyediakan batas $O(N\log N)$ perbandingan, bukan jaminan durasi tertentu.

List tidak mempunyai iterator random access sehingga tidak cocok diberikan ke std::sort. Gunakan list.sort().

Jika urutan relatif antara elemen ekuivalen harus dipertahankan, std::stable_sort mempunyai jaminan stabilitas itu. std::sort tidak menjaminnya.

### Erase-remove

`std::remove` mengatur ulang elemen yang dipertahankan menjadi prefiks dan mengembalikan iterator akhir logis. Fungsi ini tidak mengubah size kontainer. Panggil erase untuk membuang ekor yang tidak lagi diperlukan.

C++20 menyediakan `std::erase(v, value)` untuk kontainer yang memiliki overload yang sesuai.

Jangan membaca elemen ekor setelah remove dengan asumsi masih memiliki nilai lama tertentu. Unsur yang tertinggal masih valid menurut kontrak tipe, tetapi nilainya dapat berada dalam keadaan tidak ditentukan.

## CPW07.09 — Ranges, projection dan lazy views

C++20 ranges mendukung algoritma yang menerima range, misalnya `std::ranges::sort(records, {}, &Record::score)`. Parameter pointer member pada contoh adalah projection: memilih bagian yang dibandingkan dari setiap Record.

Comparator mengurutkan nilai hasil projection. Data lain tetap melekat pada record yang dipindahkan oleh sort.

View dapat membentuk pipeline yang memfilter dan mengubah elemen tanpa langsung materialisasi seluruh hasil.

```text
data | filter(positive) | transform(double) | take(2)
```

Untuk data -1, 3, 0, 5, 7, filter memperoleh 3, 5, 7, transform memperoleh 6, 10, 14, dan take memilih dua hasil pertama, 6 dan 10.

*Lazy* berarti pemrosesan dilakukan ketika hasil diperlukan menurut kontrak operasi view. Ini tidak berarti transform hanya sekali jika view ditelusuri berulang; jangan mengandalkan jumlah panggilan efek samping pada predicate atau transform sebagai mekanisme workflow.

View concept sendiri tidak sinonim dengan semua tipe non-owning. Sebagian view dapat memiliki range dasarnya, misalnya owning_view. Pipeline di atas bila dibuat dari lvalue vector biasa merujuk vector yang harus tetap hidup.

Range C++20 juga memiliki gagasan borrowed_range. Property tersebut berkaitan dengan validitas iterator setelah objek range wrapper berakhir, bukan jaminan bahwa storage eksternal akan tetap hidup selamanya.

## CPW07.10 — Span, string_view dan kontrak lifetime

Span adalah view atas rentang elemen kontigu. String_view adalah view atas urutan karakter yang dapat dibaca tanpa kepemilikan.

`std::span<const int>` cocok untuk menerima array atau vector int hidup tanpa menyalin seluruh nilai. `std::span<int>` memungkinkan mutasi elemen melalui view.

Const pada objek span sendiri tidak sama dengan const pada tipe elemen. `const std::span<int>` masih dapat merujuk elemen yang boleh ditulis.

Span menyimpan atau mengetahui batas rentangnya. Batas itu tidak menjamin umur underlying storage, dan operator[] dalam C++20/23 masih mempunyai prasyarat indeks sah.

String_view::data() tidak dijamin diakhiri null pada akhir view. Jika perlu memberikan C-string kepada API, gunakan penyimpanan yang benar-benar memiliki terminator dalam cakupan kontrak.

Misalnya string "abcd" dapat melahirkan string_view substr(1,2) yang mewakili "bc". Pointer data menunjuk b, tetapi karakter berikut dua posisi sesudah b adalah d, bukan terminator.

Jangan mengembalikan view atas string lokal. Saat mengadaptasi lvalue vector menjadi filter view, jangan merusak storage dengan realokasi selama penelusuran.

### Fixture: memilih operasi tepat

<!-- cxx20-test: cpw07-containers-ranges -->
```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <deque>
#include <functional>
#include <list>
#include <map>
#include <queue>
#include <ranges>
#include <set>
#include <span>
#include <stack>
#include <string>
#include <string_view>
#include <unordered_map>
#include <vector>

struct Record { int id; int score; };

int main() {
    std::vector<int> v{7, 3, 5};
    v.reserve(20);
    assert(v.size() == 3 && v.capacity() >= 20);
    const int& first = v.front();
    v.push_back(4); // no reallocation because size <= reserved capacity
    assert(first == 7);
    std::erase(v, 3);
    assert((v == std::vector<int>{7, 5, 4}));

    std::deque<int> d{2, 4};
    int& kept = d.front();
    d.push_back(8); // reference to existing elements remains valid
    assert(kept == 2);
    std::list<int> l{4, 1, 3};
    auto i = l.begin();
    l.push_front(8);
    assert(*i == 4);
    l.sort();
    assert(l.front() == 1 && l.back() == 8);

    std::map<int, int> ordered{{4, 8}, {1, 9}};
    assert(ordered.begin()->first == 1 && !ordered.contains(3));
    auto n = ordered.size();
    auto missing = ordered.find(3);
    assert(missing == ordered.end() && ordered.size() == n);
    assert(ordered[3] == 0 && ordered.size() == n + 1);
    std::set<int> keys{4, 1, 4};
    assert(keys.size() == 2);

    std::unordered_map<int, int> hash{{5, 20}, {7, 40}};
    int& hold = hash.at(5);
    hash.rehash(hash.bucket_count() + 10);
    assert(hold == 20 && hash.at(7) == 40);

    std::stack<int> stack;
    std::queue<int> queue;
    std::priority_queue<int> high;
    std::priority_queue<int, std::vector<int>, std::greater<int>> low;
    for (int x : {4, 8, 2}) {
        stack.push(x); queue.push(x); high.push(x); low.push(x);
    }
    assert(stack.top() == 2 && queue.front() == 4);
    assert(high.top() == 8 && low.top() == 2);

    std::vector<Record> rows{{10, 6}, {11, 2}, {12, 4}};
    std::ranges::sort(rows, {}, &Record::score);
    assert(rows[0].id == 11 && rows[2].id == 10);

    std::vector<int> data{-1, 3, 0, 5, 7};
    auto view = data | std::views::filter([](int x){ return x > 0; })
                     | std::views::transform([](int x){ return x * 2; })
                     | std::views::take(2);
    std::vector<int> result;
    for (int x : view) result.push_back(x);
    assert((result == std::vector<int>{6, 10}));

    std::array<int, 3> a{4, 8, 12};
    std::span<int> all{a};
    auto middle = all.subspan(1, 1);
    middle[0] = 9;
    assert(a[1] == 9);
    std::string word = "abcd";
    std::string_view suffix{word};
    auto part = suffix.substr(1, 2);
    assert(part == "bc" && part.size() == 2);
}
```

Setiap assert hanya memakai objek yang masih hidup dan akses yang dijamin sah. Pada contoh rehash, kita menyimpan referensi, bukan iterator; pada deque kita juga mengamati referensi lama. Uji semacam ini tidak membuktikan keseluruhan implementasi library, tetapi menunjukkan kontrak operasi yang sedang dipelajari.

## Latihan bertahap

1. Apa arti interval setengah terbuka [first,last)?
2. Apakah end() boleh didereferensi?
3. Apa yang membedakan forward iterator dan input single-pass?
4. Apa kemampuan tambahan bidirectional iterator?
5. Apakah random access otomatis contiguous?
6. Jika vector kosong, bagaimana begin dan end?
7. Setelah vector size 3 melakukan reserve(12), berapa size?
8. Berapa batas bawah capacity sesudah reserve sukses?
9. Apa syarat mengakses v[5] pada vector?
10. Apa beda at dan operator[] pada vector?
11. Apakah vector<bool> memiliki jaminan kontinuitas bool seperti vector<int>?
12. Apakah size string selalu menghitung huruf yang terlihat manusia?
13. Kontainer apa yang efisien menambah elemen di kedua ujung dan mendukung indeks?
14. Apakah posisi iterator list ke-k dapat dicapai dalam waktu konstan untuk semua k?
15. Jika iterator posisi list telah diketahui, apa kompleksitas insert satu elemen?
16. Apa beda map dan set?
17. Apa syarat ekuivalensi dua key ordered map?
18. Apakah a<=b comparator sorting yang sah?
19. Apa efek map[k] jika k belum ada dan mapped type int?
20. Apa operasi lookup yang tidak menyisipkan?
21. Apa beda unordered_map dan map mengenai urutan?
22. Apakah key ekuivalen harus mempunyai hash sama?
23. Apakah collision berarti key sama?
24. Hitung load factor dengan 18 item dan 9 bucket.
25. Apa risiko kompleksitas worst-case hash lookup?
26. Apa efek rehash terhadap iterator?
27. Apakah rehash menghapus referensi elemen yang masih ada?
28. Dengan push 3, 6, 1, apa top stack?
29. Untuk urutan sama apa front queue?
30. Apa top priority_queue default?
31. Apakah pop mengembalikan nilai?
32. Apakah insert dengan realokasi vector mempertahankan pointer lama?
33. Apakah push_back deque mempertahankan referensi elemen lama?
34. Apakah list insert mempertahankan iterator elemen lain?
35. Apakah amortized O(1) berarti satu append pasti konstan?
36. Apa beda sort dan stable_sort?
37. Apakah std::remove mengubah size vector?
38. Apa projection pada ranges sort?
39. Urutan 2, -1, 4, 7 difilter positif lalu ditambah 1 dan diambil dua pertama. Apa hasil?
40. Mengapa string_view substr tidak boleh diasumsikan null-terminated?

## Pembahasan latihan

1. Dimulai pada first, berakhir sebelum last.
2. Tidak, past-the-end bukan elemen.
3. Forward memberi multi-pass guarantee dan kemampuan copy/equality yang sesuai.
4. Bergerak mundur.
5. Tidak. Deque memiliki random access tanpa kontinuitas menyeluruh.
6. Sama.
7. 3.
8. 12.
9. Size paling sedikit 6 dan elemen valid.
10. at memeriksa batas dan melempar ketika tidak sah; operator[] membutuhkan indeks yang sah.
11. Tidak.
12. Tidak, menghitung unit char; Unicode dan tampilan manusia dapat berbeda.
13. Deque.
14. Tidak, berjalan dari awal dapat membutuhkan k langkah.
15. Konstan.
16. Map menyimpan mapped value per key; set hanya key.
17. Comparator tidak menganggap a sebelum b ataupun b sebelum a.
18. Tidak, relasinya tidak irrefleksif.
19. Menambahkan key dengan int value-initialized menjadi 0.
20. find atau contains; at juga tidak menyisipkan dan dapat melempar.
21. Map traversal terurut comparator; unordered tidak menjanjikan urutan key.
22. Ya.
23. Tidak.
24. $18/9=2$.
25. Dapat linear.
26. Iterator menjadi invalid.
27. Tidak, rehash mempertahankan referensi dan pointer ke elemen yang tetap ada.
28. 1.
29. 3.
30. 6.
31. Tidak. Ambil top atau front dulu.
32. Tidak.
33. Ya.
34. Ya.
35. Tidak; satu realokasi bisa linear.
36. Stable_sort mempertahankan urutan relatif elemen ekuivalen; sort tidak menjamin.
37. Tidak; remove mengembalikan akhir logis.
38. Operasi yang mengambil bagian atau nilai yang dibandingkan dari elemen.
39. 3 dan 5.
40. Ia dapat berhenti di tengah underlying string, dan tidak memiliki terminator sendiri.

## Evaluasi mandiri

1. Vector int size 4 capacity 8. Simpan referensi ke elemen pertama, push dua elemen. Jelaskan size, capacity minimum, validitas referensi dan old end iterator.
2. Vector yang mulai dengan capacity 1 memakai kebijakan model doubling. Hitung total relocation ketika menambah hingga tepat 8 elemen. Apa yang tidak boleh disimpulkan tentang implementasi standar?
3. Anda sering memilih lokasi menggunakan iterator yang sudah diketahui, menyisipkan satu item, dan harus mempertahankan referensi item lama. Bandingkan list dan vector.
4. Buat comparator yang mengurutkan record berdasarkan score saja. Jelaskan ekuivalensi dua score sama dan kaitan stable_sort.
5. Mengapa hash yang membedakan dua key yang dinyatakan setara oleh equality melanggar kontrak? Apakah semua key yang berbeda harus mendapat hash berbeda?
6. Map berisi key 10 dan 30; akses m[20] pada mapped type int. Tentukan jumlah elemen sebelum dan setelah, value key baru, dan alternatif lookup nonmutasi.
7. Urutan push tugas prioritas 3, 9, 4. Jelaskan urutan pengambilan stack, queue dan priority_queue default hingga kosong, dengan prasyarat akses.
8. Kontainer vector berisi 8, 3, 8, 5. Setelah remove 8 tentukan prefiks dan size. Bagaimana membuat size mencerminkan prefiks?
9. Data 0, 2, 5, 6, 8. Pipeline filter genap lalu transform x menjadi x+3 lalu take(3). Apa hasil dan apa yang terjadi bila view memakai vector lokal yang mati sebelum ditelusuri?
10. Sebuah string "pintu" dipinjam dengan string_view substr(1,3). Apa isi dan ukuran? Mengapa tidak boleh langsung diperlakukan sebagai C-string? Berikan solusi.

## Pembahasan evaluasi

**1.** Dengan dua push, size menjadi 6. Karena kapasitas 8 cukup dan tidak ada operasi lain, realokasi tidak diperlukan. Referensi elemen pertama tetap valid. Past-the-end iterator lama invalid setelah penambahan, sehingga harus diperoleh ulang. Capacity tetap 8 dalam skenario yang ditetapkan.

**2.** Saat tumbuh dari 1 ke 2, pindahkan 1 elemen. Dari 2 ke 4, pindahkan 2. Dari 4 ke 8, pindahkan 4. Total 7 relocation. Ini analisis kebijakan model, bukan bukti faktor pertumbuhan standar harus dua atau bahwa biaya waktu nyata tertentu.

**3.** List menyediakan insert satu elemen konstan dengan posisi diketahui serta tidak menginvalidasi akses elemen lain. Vector insert di tengah dapat memindahkan banyak elemen dan membatalkan referensi. List tidak selalu terbaik: locality, biaya alokasi, dan pencarian posisi harus diperhitungkan.

**4.** Comparator dapat berbentuk [](const Record& a,const Record& b){return a.score < b.score;}. Jika score sama, kedua arah perbandingan false, sehingga ekuivalen. Stable_sort menjamin urutan relatif record dengan score sama tidak berubah.

**5.** Kontainer harus dapat mencari key yang ekuivalen melalui sistem hash. Jika equality menganggap sama tetapi hash berbeda, kontrak fungsi hash tidak dipenuhi. Key berbeda boleh collision; equality digunakan untuk membedakan.

**6.** Awalnya dua entri. Akses m[20] menyisipkan key baru dengan int 0, sehingga size menjadi tiga. find dapat mencari tanpa menyisipkan; at melempar bila key hilang; contains menjawab keberadaan.

**7.** Stack mengeluarkan 4,9,3. Queue 3,9,4. Priority queue default 9,4,3. Pada setiap langkah, periksa tidak kosong dan baca top/front sebelum memanggil pop.

**8.** Prefiks yang dipertahankan ialah 3,5. Size tetap 4; akhir logis baru berada dua posisi dari begin. Panggil v.erase(it,v.end()) dengan it hasil remove agar size menjadi 2. Jangan mengasumsikan nilai ekor akan sama dengan nilai awalnya.

**9.** Filter memberi 0,2,6,8. Transform memberi 3,5,9,11. Take menghasilkan 3,5,9. View yang meminjam vector lokal tidak memperpanjang umur vector itu; setelah mati akses view dapat menggantung. Pemilik harus tetap hidup atau gunakan mekanisme kepemilikan/materialisasi yang sesuai.

**10.** Isi "int", ukuran 3. Karakter keempat setelah awal view bukan otomatis null; pada sumber masih ada u. Gunakan std::string yang dibuat dari view bila API memerlukan C-string, dan pastikan umur string meliputi pemanggilan.

## Jejak sumber dan batas

- **K49** WG21 N4950 snapshot 4e4de1df8ee941255b653b61d0a62050b34cf8c9: [containers.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/containers.tex), blob c2b3a424fad4e63e714ffa283eec2cca8f78e50a: [vector.overview], [vector.capacity], [vector.modifiers], [deque.overview], [deque.modifiers], [list.overview], [list.modifiers], [associative.reqmts.general], [unord.req.general], [queue.defn], [priqueue.overview], [span.overview].
- [iterators.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/iterators.tex), blob d4f5e240ae5d02bc87e04abf2d0a776666e21f7f, [iterator.requirements.general], [iterator.concept.sentinel], [iterator.concept.forward], [iterator.concept.random.access], [iterator.concept.contiguous]; [algorithms.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/algorithms.tex), blob ed1d8d1cf0d8b123b2ce641566b562ee4dee87fa, [alg.find], [alg.remove], [alg.sorting.general], [sort], [stable.sort]; [ranges.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/ranges.tex), blob 851ed0248eaa663829909408ecd4c5bb6398e164, [range.range], [range.view], [range.filter], [range.transform], [range.take]; [strings.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/strings.tex), blob ccc85dcf885a318d21a3791a48f6f39d8a9d0b83, [basic.string.general], [string.capacity], [string.access], [string.view.general]. Bagian ini dipilih dari isi aktual source; bukan klaim membaca seluruh draft.
- **K50** [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), SL.str.1–2 untuk ownership dan view; R.14 tentang rentang. Sumber merupakan pedoman, bukan spesifikasi normatif iterator.
- **K51** Bjarne Stroustrup [A Tour of C++, edisi 3, Chapter 12 sample](https://www.stroustrup.com/tour3-12-Cont.pdf), pp158–161 vector, pp162–165 list/map dan unordered, pp167–169 allocator dan ringkasan kontainer. Contoh pertumbuhan dua kali lipat merupakan model pedagogis, bukan jaminan faktor pertumbuhan; struktur aktual library tidak diasumsikan. Sample yang tersedia hanya bab tersebut.

Contoh memakai C++20. Ini bukan katalog lengkap STL. Aturan invalidasi dirumuskan untuk operasi yang disebut, tidak digeneralisasi kepada semua overload, allocator, exception guarantee, dan tipe khusus. Semua latihan dan program ditulis baru; pengujian hanya menjalankan akses yang valid.
