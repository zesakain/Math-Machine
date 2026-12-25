# Bab 1.1 A — Merancang bahasa sebagai kontrak yang dapat diuji

Domain ini tidak mengulang cara membentuk token, membangun parser, atau menurunkan SSA. Kita berpindah dari pertanyaan *bagaimana menerjemahkan program?* menuju pertanyaan *program apa yang dapat kita tulis, dan apa maknanya?*

Kita akan menggunakan bahasa kecil orisinal bernama **Teras** pada beberapa percobaan. Teras bukan Lox dan bukan Python. Python hanya bahasa implementasi model.

## PLD01.01 — Bahasa dan implementasinya

Bahasa adalah seperangkat aturan yang membuat rangkaian simbol menjadi program. Implementasi adalah proses atau mesin yang merealisasikan aturan tersebut.

Istilah *language* berakar pada Latin *lingua*, lidah atau bahasa. *Implementation* berarti tindakan mewujudkan sesuatu yang telah direncanakan. Nama itu menegaskan bahwa spesifikasi dapat mendahului program yang mengimplementasikannya.

Bayangkan Teras mengizinkan ekspresi `3 + 4`. Spesifikasinya menyatakan hasilnya bilangan bulat 7.

Sebuah interpreter dapat langsung menjumlahkan bilangan. Compiler lain dapat menghasilkan instruksi mesin yang menempatkan 7 pada register. Keduanya boleh benar, bahkan jika mekanisme kerjanya berbeda.

**Bagaimana kita mengetahui kebenarannya?** Kita membandingkan perilaku teramati dengan kontrak. Kita tidak menyimpulkan bahwa pengguna wajib memakai interpreter tertentu.

Kontrak yang kurang rinci menghasilkan ruang konflik. Jika satu implementasi menganggap `2 + "3"` menjadi 5 dan yang lain menjadi teks "23", keduanya tidak dapat disebut kompatibel kecuali spesifikasi memang izinkan nondeterminisme itu.

## PLD01.02 — Kebutuhan pengguna dan tujuan desain

Bahasa khusus bidang (*domain-specific language*, DSL) adalah bahasa yang ditujukan untuk domain tugas terbatas. Bahasa tujuan umum tidak berarti dapat menyelesaikan masalah yang secara matematis mustahil; artinya cakupan aplikasi yang dituju lebih luas.

Ambil kebutuhan sistem konfigurasi pencahayaan. Pengguna hanya ingin mendefinisikan intensitas, warna, dan waktu. Mereka tidak memerlukan akses bebas ke sistem operasi.

Pilihan desain:

1. Definisikan tipe intensitas sebagai bilangan bulat 0 sampai 100.
2. Tolak nilai di luar rentang dengan diagnostic.
3. Hindari perintah I/O bebas pada konteks konfigurasi.
4. Sediakan bentuk pengulangan hanya jika konsumen benar-benar memerlukannya.

Pembatasan bukan kelemahan apabila memenuhi tujuan. Etymologi *domain* berasal dari Latin *dominium*, wilayah kekuasaan; istilah DSL menekankan batas wilayah masalah.

Bukti desain yang baik bukan banyaknya kata kunci. Bukti yang lebih kuat adalah kemampuan mengekspresikan tugas pengguna, memahami akibatnya, dan menguji implementasi.

## PLD01.03 — Sintaks, semantik statis dan semantik dinamis

Sintaks menentukan bentuk kalimat yang mungkin. Semantik menentukan arti; kata ini berasal dari Yunani *sēmantikos*, berkaitan dengan tanda atau pemberian arti.

Ada pemisahan berguna:

| Lapisan | Contoh |
|---|---|
| Sintaks | Bentuk penjumlahan mempunyai dua operand |
| Semantik statis | Nama harus memiliki deklarasi yang valid |
| Semantik dinamis | Penjumlahan dua integer menghasilkan integer |
| Kebijakan runtime | Eksekusi dibatasi kuota langkah |

Pertimbangkan `unknown + 1`. Bentuk sintaks dapat sah. Akan tetapi apabila aturan Teras mengharuskan nama terikat sebelum eksekusi, pemeriksaan statis menolaknya.

Pertimbangkan pembagian dengan operand yang baru diketahui setelah input. Pemeriksa statis sederhana dapat menerima bentuk yang benar tetapi runtime tetap perlu menolak penyebut nol.

Semantik statis bukan sinonim optimisasi; ia dapat menentukan apakah program legal. Semantik dinamis bukan sinonim tipe dinamis; bahasa dengan tipe statis juga mempunyai aturan eksekusi.

## PLD01.04 — Model abstrak dan representasi dari program

Model abstrak adalah penyederhanaan yang menyisakan sifat yang sedang dipelajari. Istilah *abstract* berasal dari Latin *abstrahere*, menarik keluar dari konteks.

Ambil penulisan permukaan `(2 + 3) * 4`. Kita tidak akan mengulang algoritma parsing CTE. Kita mulai dari pohon yang telah dibentuk:

```text
mul
├── add
│   ├── int 2
│   └── int 3
└── int 4
```

Pohon menonjolkan struktur yang diperlukan oleh aturan evaluasi. Ia tidak menyimpan semua informasi seperti komentar atau spasi.

Untuk memperlihatkan diagnostic pada teks asli, implementasi sebaiknya mempertahankan lokasi sumber secara terpisah. Mengabaikan spasi tidak sama dengan menghapus seluruh metadata.

Representasi AST adalah pilihan implementasi. Jika dua pohon atau dua representasi menyatakan struktur dan akibat yang sama, implementasi dapat memprosesnya dengan struktur data berbeda.

## PLD01.05 — Pilihan nilai, operator dan presisi

Nilai adalah objek semantik yang diperoleh dari evaluasi ekspresi. Tipe adalah klasifikasi yang membatasi operasi atau menjelaskan sifat nilai.

Pada Teras versi awal, kita memilih integer matematis tak terbatas, boolean yang berbeda dari integer, dan teks Unicode. Integer tak terbatas adalah abstraksi; mesin nyata masih memiliki memori terbatas.

Teras harus menentukan apakah `true + 1` legal. Kita memilih tidak. Ini bukan akibat matematika: bahasa lain dapat memilih konversi implicit. Ini keputusan kontrak.

Untuk bilangan pecahan, perancang mesti memilih model, misalnya floating point dengan aturan pembulatan tertentu, rasional eksak, atau desimal terbatas. RDI sudah membahas representasi; PLD menanyakan arti operator yang dapat diandalkan pengguna.

Satu aturan penjumlahan integer:

```math
\operatorname{add}(a,b)=a+b,\qquad a,b\in\mathbb Z.
```

Jangan terapkan persamaan tersebut secara otomatis untuk boolean atau string.

## PLD01.06 — Observasi, determinisme dan kesetaraan perilaku

Observasi adalah hasil yang dapat dilihat pada batas yang telah ditetapkan. *Determinism* berasal dari gagasan penetapan hasil: satu kondisi awal dan aturan tetap memberikan hasil yang sama.

Jika sebuah fungsi hanya menghitung integer, observasi dapat berupa nilai kembali atau kategori error. Jika program menulis output, observasi menyertakan urutan output.

Contoh dua implementasi menghitung 12. Implementasi kedua juga mengeluarkan tulisan ke layar. Jika teks adalah observasi, keduanya tidak setara.

Kita dapat merumuskan kontrak untuk masukan dari himpunan yang sah:

```math
\forall x\in D,\quad O_A(x)=O_B(x).
```

Persamaan membatasi klaim pada domain $D$ dan observasi $O$. Ia tidak mengatakan waktu, penggunaan memori, atau efek eksternal identik jika hal itu tidak termasuk dalam $O$.

## PLD01.07 — Bahasa host, bahasa objek dan cara implementasi

Bahasa host adalah bahasa tempat interpreter atau compiler dituliskan. Bahasa objek adalah bahasa yang dimodelkan oleh implementasi tersebut. Dalam pembahasan ini Python adalah host dan Teras adalah objek.

Jika Python membuat `bool` turunan `int`, kita tetap tidak boleh membawa perilaku tersebut begitu saja ke Teras. Kebocoran semantik host terjadi apabila implementor tanpa sengaja meminjam aturan host yang bertentangan dengan kontrak bahasa objek.

Interpreter langsung cocok untuk mencoba semantik. VM atau compiler dapat berguna untuk eksekusi berulang. Ini keputusan implementasi, bukan definisi kebenaran bahasa.

Sebelum memilih strategi, tulis spesifikasi yang dapat dijalankan pada program kecil, termasuk jenis error.

## PLD01.08 — Spesifikasi contoh dan uji regresi pertama

*Regression* dari Latin *regredi*, kembali atau mundur. Uji regresi menangkap perilaku yang benar sebelumnya tetapi rusak oleh perubahan.

Buat AST kecil Teras yang menerima integer, boolean, penjumlahan dan pembandingan integer. Kita menetapkan evaluasi kiri ke kanan serta kategori error untuk operand salah.

Fixture ini utuh dan diberi gerbang eksekusi Python. Ia bukan parser, bukan implementasi lengkap Teras, dan tidak mengklaim kinerja.

<!-- python-test: teras-language-contract -->
```python
class LangError(Exception):
    pass

def run(node):
    match node:
        case ("int", v) if type(v) is int:
            return v
        case ("bool", v) if type(v) is bool:
            return v
        case (op, a, b) if op in ("add", "lt"):
            x, y = run(a), run(b)
            if type(x) is not int or type(y) is not int:
                raise LangError("operand")
            return x + y if op == "add" else x < y
        case _:
            raise LangError("representation")

def observe(tree):
    try:
        value = run(tree)
        return ("value", type(value).__name__, value)
    except LangError as error:
        return ("error", str(error))

assert observe(("add", ("int", 4), ("int", 9))) == ("value", "int", 13)
assert observe(("lt", ("int", -4), ("int", 9))) == ("value", "bool", True)
assert observe(("add", ("bool", True), ("int", 9))) == ("error", "operand")
assert observe(("int", True)) == ("error", "representation")
print("language contract: 4 observations")
```

Perhatikan bahwa oracle memeriksa jenis hasil selain nilainya. Jika pengujian hanya menulis `True == 1` dalam Python, bug representasi boolean dapat lolos.

### Latihan bertahap

1. Sebutkan perbedaan bahasa Teras dan interpreter Python.
2. Tuliskan satu observasi yang bukan nilai kembali.
3. Tentukan legalitas sintaks dan semantik untuk nama tak dikenal.
4. Mengapa pembagian oleh nol tidak selalu terdeteksi saat membaca kode?
5. Gambarkan bentuk abstrak ekspresi `(7 - 1) + 5`.
6. Berikan satu contoh keperluan DSL untuk editor game.
7. Apa konsekuensi membolehkan akses file di DSL konfigurasi?
8. Apa arti integer matematis tak terbatas untuk implementasi dengan RAM terbatas?
9. Rancang kategori error untuk operand teks pada operasi kurang.
10. Apakah bahasa statis pasti tidak memiliki aturan dinamis?
11. Bandingkan dua interpreter yang mengembalikan 8, tetapi hanya satu mencetak 8.
12. Tentukan satu invariant yang harus sama pada interpreter dan compiler.
13. Buat satu AST input yang menguji perbedaan boolean dan integer.
14. Tentukan arti operator equality untuk boolean dan integer berbeda.
15. Tunjukkan bagaimana host dapat membuat kontrak bahasa objek bocor.
16. Buat spesifikasi operator tambah untuk teks dan jelaskan apakah coercion diizinkan.
17. Mengapa tes dengan masukan $D$ terbatas tidak membuktikan kesetaraan universal?
18. Berikan counterexample terhadap klaim bahwa implementasi cepat selalu lebih benar.
19. Buat satu aturan formal hasil perbandingan integer.
20. Tentukan kebijakan diagnostic untuk AST yang tidak dikenal.
21. Pilih tiga fitur DSL yang diperlukan dan tiga yang sengaja dikecualikan untuk data material.
22. Tentukan apakah waktu eksekusi merupakan observasi dan pada keadaan apa.
23. Tambahkan kasus integer nol pada oracle.
24. Apa akibat jika evaluasi kiri-ke-kanan tidak dinyatakan?
25. Rancang satu tabel masukan, nilai, tipe dan error untuk operasi perkalian integer.

### Jawaban latihan

1. Teras menentukan program dan artinya; interpreter Python mewujudkan aturan itu.
2. Jejak output, kategori error, atau perubahan store yang dapat dibaca.
3. Bentuk dapat benar, namun aturan nama terikat menolak program.
4. Nilai penyebut dapat bergantung pada input runtime.
5. Akar add, anak kiri sub dengan leaf 7 dan 1, anak kanan 5.
6. Misalnya pengaturan transisi material dengan parameter terbatas.
7. Pengguna atau mod dapat membaca/menulis data di luar kontrak; izin perlu dirancang eksplisit.
8. Semantik eksak sampai sumber daya habis; kegagalan resource perlu kebijakan, bukan silent wrap.
9. Misalnya kategori operand; pesan sebaiknya menunjukkan operator dan tipe aktual.
10. Tidak. Semantik runtime mengenai perilaku tetap diperlukan.
11. Setara jika hanya return diperhatikan; berbeda jika output termasuk observasi.
12. Contohnya hasil integer dan jenis error sama untuk program yang terdefinisi.
13. `("add", ("bool", True), ("int", 9))` harus ditolak sebagai operand.
14. Salah karena tipe berbeda, jika itu aturan yang dipilih; pilihan harus ditulis.
15. Menggunakan `isinstance(True, int)` pada Python menerima boolean tanpa disengaja.
16. Contoh: teks + teks memberi konkatenasi; teks + integer error, tanpa coercion.
17. Masih ada input di luar sampel; pembuktian memerlukan alasan umum atau batas domain lengkap.
18. Interpreter yang mengembalikan konstanta 0 selalu cepat tetapi salah untuk 4+9.
19. Untuk integer $a,b$, hasil benar tepat ketika $a<b$.
20. Tolak dengan kategori representation dan lokasi sumber bila tersedia.
21. Warna, roughness, metallic; tolak jaringan, penghapusan file, proses arbitrer.
22. Jika persyaratan menetapkan batas waktu atau perilaku realtime, waktu relevan; dapat di luar model fungsi murni.
23. Penjumlahan 0 dan -2 memberi tuple nilai integer -2.
24. Efek pada operand dapat terjadi dalam urutan berbeda, menghasilkan output atau error berbeda.
25. Contoh: 3,4 → integer 12; -1,7 → integer -7; true,2 → error operand.

### Evaluasi mandiri

**E1.** Buat kontrak operator minimum untuk DSL warna dengan domain jelas. **E2.** Pisahkan bentuk sintaks, pemeriksaan nama dan evaluasi pada contoh `x+5`. **E3.** Jelaskan kesetaraan dua program terhadap observasi return dan output. **E4.** Perbaiki fixture bila tipe host bocor. **E5.** Rancang lima uji positif dan lima uji negatif untuk integer literal dan penjumlahan.

### Solusi evaluasi

E1. Misalnya komponen integer 0–255, pembentukan warna menolak di luar rentang; apakah saturasi diizinkan harus dinyatakan. E2. Parser menghasilkan add dengan variable x dan literal 5; resolver memastikan x terikat, lalu evaluator mengambil nilai dan menambah jika keduanya integer. E3. Kesetaraan return saja tidak menjamin setara jika salah satu mencetak sesuatu. E4. Pakai pemeriksaan tipe eksak, bukan coercion host. E5. Positif: 0, -1, 4+9, -8+8, 7+0. Negatif: literal bool yang ditandai int, literal teks yang ditandai int, bool+int, int+bool, opcode tak dikenal.

Penilaian: 4 poin per soal, target 16/20. Jangan lanjut jika belum mampu membedakan sintaks dan makna.

**Kredit dan lingkup sumber.** K44 Robert Nystrom, *Crafting Interpreters*, naskah resmi bab 1, 2, 3 dan 11 aktual: desain bahasa vs implementasi, tujuan DSL, seluruh lintasan implementasi, tipe/fungsi/control Lox, serta analisis binding. Contoh Teras, kontrak nilai, fixture, dan latihan adalah orisinal; tidak menyalin contoh Lox. Sumber: [repository resmi penulis](https://github.com/munificent/craftinginterpreters/tree/master/book). 
