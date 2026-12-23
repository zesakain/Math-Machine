# Arsip kurikulum awal — komputasi ditunda

Kurikulum historis sebelum penetapan fase matematika lima domain. Materi C/C++, compiler, LLVM, graphics, Vulkan, serta capstone dipertahankan sebagai rencana fase lanjutan dan bukan agenda aktif maupun navigasi situs saat ini.

# Kurikulum Induk

*Kurikulum induk — Edisi 1.1*

# Visi

Kamu ingin menjadi pengembang yang memahami apa yang terjadi dari matematika dasar, bahasa pemrograman, mesin compiler, sampai GPU menggambar satu frame. Tujuan kita bukan menghafal API atau menjadi “bisa membuatnya” karena menyalin tutorial. Tujuannya ialah mengetahui **apa yang terjadi, mengapa itu benar, bagaimana kita mengetahuinya, kapan ia gagal, dan bagaimana membuatnya sendiri**.

Titik masuk: fondasi aritmetika dan bilangan, dari dasar sesuai Lang serta Ellis–Burzynski, lalu aljabar dasar. Tidak diasumsikan bahwa kamu sudah menguasai kalkulus, pembuktian, C/C++, arsitektur komputer, compiler, atau graphics. Istilah teknis tetap ditulis dalam bahasa Inggris setelah diberikan padanan dan penjelasan Indonesia, supaya kamu dapat membaca dokumentasi dan source code asli.

Kurikulum ini terdiri dari **15 jilid, 166 bab inti ditambah Bab 0 Fondasi (3 bagian)**, dua spesialisasi, dan dua proyek kelulusan. Jilid I–V memberikan matematika, VI–VIII fondasi pemrograman, IX–XI compiler dan bahasa, XII–XIV graphics/Vulkan, XV sintesis engineering. Ini adalah silabus lengkap dan standar penulisan; bukan klaim bahwa semua 166 bab buku ajarnya telah selesai ditulis.

Baca [naskah monolitik](BOOK.md) mulai dari [Bab 0.1](books/01-precalculus/ch00-01-numbers.md). Bagian 0.2–0.3 menyusul sebelum Bab 1.

# I. Kontrak pedagogi

## 1. Urutan pengetahuan

Tidak ada lompatan tersembunyi. Setiap bab dimulai dari daftar prasyarat dan tes kecil untuk mengecek prasyarat tersebut. Bila prasyarat belum dipahami, sisipkan penjelasan remedial dan contoh baru; jangan menyuruh pembaca menerima argumen yang belum bisa diikuti.

Materi berkembang dari benda konkret → representasi → pola → istilah → definisi → contoh → derivasi atau justifikasi → kasus batas → implementasi → eksperimen → evaluasi. Tingkat abstraksi naik satu langkah pada satu waktu.

Satu istilah baru yang esensial lebih baik dipahami tuntas daripada sepuluh istilah yang hanya dikenali namanya. Materi advanced tidak dihapus, tetapi ditempatkan setelah dasar yang membenarkannya.

## 2. Template wajib untuk setiap bab buku

1. Pertanyaan pemicu dan alasan bab ini ada. Hubungkan ke persoalan nyata sebelum menunjukkan rumus atau kode.
2. Pemeriksaan prasyarat: 2–4 pertanyaan, penjelasan alternatif bila perlu, tautan ke bab pendahulu.
3. Kamus istilah **sebelum** istilah dipakai dalam penalaran (lihat protokol di bawah).
4. Intuisi konkret: analogi, visualisasi atau contoh numerik kecil. Terangkan batas analogi.
5. Definisi formal: setiap simbol, tipe data, satuan, domain, dan kondisi keberlakuan didefinisikan eksplisit.
6. Asal-usul ide: masalah yang melahirkan konsep, bagaimana bentuk modern muncul, sumber sejarah yang dapat diperiksa; pisahkan sejarah yang terkonfirmasi dari dugaan.
7. Epistemologi: apa klaimnya, bagaimana kita tahu, bukti apa yang diperlukan, serta apa yang tidak dapat disimpulkan dari bukti tersebut.
8. Derivasi dari prinsip pertama. Tidak ada “jelas bahwa”, “kemudian diperoleh”, atau penggantian rumus tanpa alasan ketika itu membutuhkan langkah penting. Beri nama aturan yang digunakan dan jelaskan syaratnya.
9. Contoh bertahap: contoh paling kecil, contoh standar, contoh kasus batas/kontra, kemudian contoh engineering. Tunjukkan alasan setiap langkah; bukan hanya solusi akhir.
10. Kesalahan umum: mengapa jawaban keliru tampak masuk akal, tepat di mana kesalahannya, dan bagaimana memperbaikinya.
11. Lab bila relevan: alat, versi, file yang harus dibuat, lokasi, perintah, masukan, output yang diharapkan, arti output, dan cara men-debug jika gagal. Jelaskan setiap baris baru, lalu berikan kode utuh yang dapat dijalankan.
12. Latihan bertingkat: retrieval tanpa melihat catatan; contoh dengan bantuan; soal baru tanpa petunjuk; latihan transfer ke masalah berbeda. Pembahasan latihan terpisah dari soal penilaian.
13. Evaluasi: soal konseptual, soal derivasi/bukti, penerapan baru, dan proyek kecil bila sesuai.
14. Refleksi dan jembatan: ringkas konsep dalam kata-kata sendiri; apa keterbatasannya; bagaimana konsep itu menjadi prasyarat bab berikutnya.

## 3. Protokol etimologi setiap jargon

Etimologi membahas riwayat kata dan perubahan maknanya. Bukan sekadar menerjemahkan istilah. Pada kemunculan pertama **setiap** jargon atau singkatan baru, wajib ada kartu istilah. Bila sebuah bab menggunakan istilah dari jilid sebelumnya, buat tautan silang atau pengingat singkat; jangan mendefinisikan ulang dengan arti berbeda tanpa mengatakan konteksnya.

Format kartu:

- **Istilah Indonesia dan istilah asli:** ejaan, singkatan lengkap, pelafalan jika membantu.
- **Etimologi:** bahasa asal, akar kata, arti historis, dan perubahan makna ke pemakaian teknis. Untuk istilah modern, uraikan unsur kata atau asal nama yang terdokumentasi. Untuk nama proyek, jangan mengarang kepanjangan.
- **Definisi:** satu kalimat biasa, diikuti definisi formal yang sesuai tingkatan. Beri tahu apakah istilah merupakan objek, operasi, sifat, aturan, model, atau nama alat.
- **Mengapa istilah diperlukan:** pertanyaan yang tidak bisa dijawab dengan istilah sebelumnya.
- **Contoh dan noncontoh:** minimal satu masing-masing, dengan alasan.
- **Batas makna:** misalnya fungsi matematika versus function yang mempunyai side effect di C++; matrix matematika versus representasi array komputer.
- **Bukti, rujukan dan istilah lanjutan:** apa dasar definisi atau kontraknya? Sumber etimologi (kamus historis, tulisan asli, sejarah resmi), sumber teknis primer, serta hubungan dengan istilah sebelumnya.

Jika asal historis suatu kata tidak dapat diverifikasi, tulis “asal historis belum terverifikasi” dan jelaskan pembentukan kata modern jika jelas. Jangan menjadikan mnemonic atau cerita populer sebagai fakta sejarah. Kata seperti shader, rasterization, semaphore, barycentric, eigenvalue, SSA, IR, RAII, SPIR-V dan ECS tidak boleh muncul sebagai mantra tanpa kartu istilah lengkap.

Contoh kartu: **aljabar (algebra)**. Asalnya dari bahasa Arab al-jabr, bagian judul karya al-Khwarizmi mengenai operasi penyelesaian persamaan. Dalam bab awal, aljabar adalah cara menalar hubungan simbolis dengan aturan yang menjaga makna. Contoh: mencari x dalam x + 3 = 10. Noncontoh: sekadar menghitung 4 + 6 tanpa menyatakan hubungan variabel. Dalam matematika lanjut kata “aljabar” juga merujuk pada struktur abstrak; maknanya akan diperluas. [Sumber sejarah MacTutor](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/).

Contoh kartu: **algoritma (algorithm)**. Nama al-Khwarizmi dalam tradisi Latin berkembang menjadi istilah algoritma. Secara teknis, algoritma ialah prosedur terdefinisi untuk memecahkan kelas masalah; pada latihan kita, kebenaran dan terminasi dinyatakan sebagai bagian kontraknya. Resep pencarian biner adalah contoh; “cari sampai ketemu entah bagaimana” bukan spesifikasi algoritma yang memadai. [MacTutor](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/).

Contoh kartu: **vektor (vector)**. Berhubungan dengan akar Latin vehere, membawa. Dalam geometri, perpindahan yang memiliki arah dan panjang memberi intuisi; dalam linear algebra, vektor adalah elemen ruang vektor, sehingga tidak setiap vektor harus berupa panah fisik. Array hanyalah salah satu cara merepresentasikannya. [MacTutor](https://mathshistory.st-andrews.ac.uk/Miller/mathword/v/).

Contoh kartu modern: **RAII**, Resource Acquisition Is Initialization. Akronim dari frasa yang merujuk pada pola C++ di mana resource dikelola melalui lifetime objek. Contoh: file otomatis ditutup oleh destructor pemiliknya. Noncontoh: memanggil new tanpa strategi ownership dan cleanup. Singkatan ini bukan penjelasan mekanisme; bab C++ akan menjelaskan constructor, destructor, exception path, dan invariants sebelum menggunakannya.

Contoh kartu modern: **SSA**, Static Single Assignment. Nama terbentuk dari static (sifat representasi kode), single (satu), assignment (penetapan nilai). Tiap nama nilai SSA memiliki satu definisi statis; ini bukan klaim bahwa semua instruksi hanya dieksekusi sekali saat runtime. Contoh akan memakai dua cabang yang bertemu di phi. Kontrak LLVM dibaca dari [LangRef](https://llvm.org/docs/LangRef.html).

## 4. Epistemologi di setiap bidang

Epistemologi berasal dari istilah Yunani epistēmē (pengetahuan atau pemahaman) dan logos (uraian atau alasan). Di sini kita berlatih membedakan jenis pengetahuan, bukan menganggap satu metode pembuktian cocok untuk semuanya. [Stanford Encyclopedia of Philosophy, Epistemology](https://plato.stanford.edu/entries/epistemology/index.html).

| Jenis klaim | Apa yang membenarkannya | Apa yang tidak cukup |
|---|---|---|
| Matematis | Definisi, hipotesis, bukti deduktif yang valid | Banyak contoh yang kebetulan cocok |
| Bahasa pemrograman/IR | Spesifikasi untuk versi yang tepat; argumen semantik | “Di komputerku berhasil” |
| Algoritma | Bukti korektness/terminasi dan analisis biaya dalam model | Satu benchmark cepat |
| API GPU | Spesifikasi, dukungan hardware dan dependency yang sah; pengujian | Tidak ada crash atau warning saja |
| Numerik/fisika | Asumsi model, derivasi, error bound bila ada, eksperimen terhadap referensi | Gambar menyerupai referensi saja |
| Performa | Pengukuran berulang dan kondisi yang terkendali | Angka FPS satu kali tanpa kondisi |
| Sejarah/etimologi | Dokumen historis, kamus tepercaya atau arsip primer | Anecdote yang viral |

Di setiap bab, buat kotak **“Bagaimana kita mengetahui ini?”** dengan label: definisi, teorema, asumsi, observasi, estimasi, keputusan desain, atau hipotesis. Jika klaim matematis dapat dibuktikan, tunjukkan bukti; jika hanya bisa diuji, tulis desain tes dan batas kesimpulan. Jika suatu klaim tidak diketahui, katakan demikian, lalu jelaskan cara mengeceknya.

## 5. Contoh standar kedalaman (Bab fungsi dan persamaan)

Misalnya kita ingin menentukan kapan 3x + 5 = 17.

Langkah 1: x mewakili bilangan yang belum diketahui, dan tanda sama dengan menyatakan persamaan nilai. Kita bekerja pada bilangan real.

Langkah 2: kurangi 5 dari kedua sisi. Alasan: bila dua bilangan sama, menambahkan bilangan yang sama pada keduanya menjaga persamaan. Pengurangan 5 adalah penambahan −5.

```math
3x+5-5=17-5 \Rightarrow 3x=12
```

Langkah 3: kalikan kedua sisi dengan 1/3. Mengapa boleh? Karena 3 bukan nol; invers perkaliannya ada.

```math
\frac{1}{3}(3x)=\frac{1}{3}(12)\Rightarrow x=4
```

Langkah 4: substitusi x = 4 ke persamaan asal; kedua sisi bernilai 17. Ini memverifikasi bahwa 4 solusi. Mengapa tidak ada solusi lain? Setiap langkah sebelumnya dapat dibalik; persamaan tersebut ekuivalen dengan x = 4.

Kasus batas: jika koefisien x adalah 0, pembagian tidak sah. Persamaan 0x = 12 tidak memiliki solusi. Analogi neraca berguna, tetapi alasan formal tetap operasi yang menjaga kesetaraan. Inilah level kejelasan yang dituntut untuk seluruh buku, bahkan ketika topiknya register allocation atau pipeline barrier.

# II. Urutan, kapasitas, dan sistem penguasaan

Jalur utama: I → II → III → IV → V. Jilid VI dimulai paralel sejak I. Jilid VII bab logika/pembuktian dimulai lebih awal, sebelum pembuktian formal kalkulus. VIII mengikuti VI dan VII.

Setelah VIII, jalur compiler berjalan IX → X → XI. Jalur graphics berjalan XII → XIII → XIV. III wajib untuk XII; V wajib untuk XIV. XV menyatukan keduanya. Tidak perlu menunggu semua matematika selesai untuk melakukan lab kecil; tidak boleh mendalami topik yang prasyaratnya belum dikuasai.

Perkiraan perencanaan kasarnya 1.355–2.000 jam belajar aktif, termasuk latihan dan proyek. Ini bukan deadline atau janji kelulusan. Pada 10 jam/minggu tanpa jeda, kisarannya sekitar 2,6–3,8 tahun. Materi yang sudah kamu kuasai boleh dilewati melalui ujian penguasaan; materi sulit diberi waktu lebih panjang.

## Ritme satu unit belajar

- Sesi 1: baca pertanyaan pemicu dan definisi, ucapkan kembali konsep dengan bahasamu sendiri.
- Sesi 2: kerjakan derivasi dan satu contoh tanpa melihat solusi.
- Sesi 3: latihan variasi dan kesalahan umum.
- Sesi 4: implementasi, eksperimen, atau bukti alternatif.
- Sesi 5: evaluasi tanpa petunjuk; tulis apa yang dipahami dan apa yang masih diragukan.

Satu unit boleh berlangsung lebih dari seminggu. Ulang konsep dengan retrieval setelah kira-kira 1, 7, dan 30 hari; jadwal disesuaikan dengan waktu dan hasilmu. Gunakan catatan satu halaman per konsep, bukan menyalin seluruh bab.

## Rubrik kelulusan

| Aspek | Bobot |
|---|---:|
| Definisi, etimologi dan penjelasan intuisi | 20% |
| Penalaran, derivasi, bukti atau kontrak semantik | 30% |
| Soal baru dan penerapan/implementasi mandiri | 30% |
| Verifikasi, kasus batas dan kritik terhadap hasil | 20% |

Syarat kelulusan tiap jilid: target minimal 80/100 dan tidak ada miskonsepsi kritis pada prasyarat berikutnya. Soal yang gagal diperbaiki dengan contoh berbeda, lalu diuji ulang. Untuk code, proyek harus build, test yang relevan harus berjalan, dan hasil harus dapat direproduksi. Penguasaan tidak ditentukan seberapa lama membaca. AI membantu sebagai tutor dan reviewer, bukan menggantikan pekerjaan yang sedang dinilai.

# III. Silabus lengkap per jilid

## Jilid I — Basic Mathematics & Precalculus

**Perkiraan:** 60–90 jam. **Prasyarat:** Bab 0 Fondasi wajib (0.1 tersedia; 0.2–0.3 akan ditulis). Bab 1.1–1.2 sudah tersedia sebagai draf lanjutan.

**Bab 0 — Fondasi sebelum simbol aljabar (wajib; prasyarat Bab 1):** 0.1 menghitung, nol, bilangan cacah/bulat, garis bilangan, penjumlahan/pengurangan; 0.2 perkalian, pembagian, hasil kali, faktor, pangkat, kelipatan/faktor prima, FPB dan KPK; 0.3 pecahan, desimal, persen, rasional dan pengantar real. Dasar utama: Lang Bab 1 dan Ellis–Burzynski Bab 1–3. Lihat [register kredit](REFERENCES.md).

**Pertanyaan fondasi:** Bagaimana simbol mewakili suatu hubungan, dan kapan suatu manipulasi menjaga makna?

**Epistemologi:** Definisi, contoh dan bukti harus dibedakan. Menguji banyak angka tidak membuktikan identitas untuk seluruh bilangan real.

1. **Bahasa aljabar.** Bilangan, variabel, konstanta, substitusi, ekspresi dan persamaan; selesaikan persamaan linear dengan operasi yang dapat dibalik.
2. **Urutan dan ukuran.** Bilangan real, interval, pertidaksamaan, nilai mutlak, jarak pada garis bilangan; tunjukkan kapan tanda pertidaksamaan harus dibalik.
3. **Pangkat dan polinomial.** Pangkat bulat/rasional, akar, notasi ilmiah, suku sejenis, distributivitas, faktorisasi; sebutkan syarat akar dan pembagian.
4. **Pecahan aljabar.** Penyebut, faktor persekutuan, domain, persamaan rasional, solusi asing (extraneous solutions); bedakan penghilangan faktor dengan perubahan domain.
5. **Fungsi.** Relasi masukan-keluaran, domain, kodomain, range, komposisi, fungsi invers; contoh fungsi yang tidak bisa dibalik.
6. **Koordinat dan garis.** Geometri bidang, jarak, kemiringan, titik potong, persamaan garis dan sistem dua persamaan; buat grafik dari tabel.
7. **Kuadrat.** Fungsi kuadrat, parabola, titik puncak, melengkapkan kuadrat, diskriminan, bilangan kompleks sebagai pengantar.
8. **Eksponensial dan logaritma.** Pertumbuhan, eksponen negatif, invers logaritmik, skala log; turunkan aturan pangkat dan log dengan syarat domain.
9. **Trigonometri I.** Rasio segitiga, radian, lingkaran satuan, sinus, kosinus, tangen; kaitkan sudut dan koordinat.
10. **Trigonometri II.** Identitas, sudut penjumlahan, gelombang, periodisitas, proyeksi; buktikan identitas Pythagoras dari lingkaran satuan.
11. **Barisan dan limit intuitif.** Pola, jumlah aritmetika/geometri, notasi sigma, mendekati nilai dan tak hingga; bedakan limit dan nilai di titik.
12. **Sintesis dan pembuktian awal.** Kuantor sederhana, implikasi, contoh penyangkal, definisi dan justifikasi; model posisi terhadap waktu serta satuan.

**Proyek:** Model gerak satu dimensi: tabel waktu-posisi, grafik, kecepatan dan target posisi; kerjakan manual, lalu verifikasi dengan program C ketika Jilid VI sudah dimulai.

**Gerbang penguasaan:** Selesaikan soal linear, kuadrat, rasional, fungsi dan trigonometri yang bentuknya baru. Jelaskan domain, solusi ekstraneous, mengapa rumus berlaku, dan satuan.

**Referensi dan bacaan pendamping:** Serge Lang, Basic Mathematics; Ellis, Algebra; Courant & Robbins, What Is Mathematics?

## Jilid II — Calculus I — Perubahan dan akumulasi

**Perkiraan:** 80–110 jam. **Prasyarat:** I.5–I.12; bukti dasar I.12 atau VII.1–VII.2.

**Pertanyaan fondasi:** Bagaimana perubahan seketika ditentukan dari perubahan rata-rata, dan bagaimana perubahan dijumlahkan menjadi kuantitas?

**Epistemologi:** Limit adalah pernyataan dengan kondisi yang tepat, bukan penggantian angka mendekati titik. Derivasi formal dan pendekatan numerik memiliki peran berbeda.

1. **Mengapa kalkulus muncul.** Posisi, waktu, laju rata-rata, garis secant dan tangent; prediksi laju sesaat lewat tabel.
2. **Limit.** Limit satu sisi, limit hingga/tak hingga, hukum limit, bentuk tak tentu; mulai visual lalu definisi epsilon-delta secara bertahap.
3. **Kontinuitas.** Titik diskontinu, teorema nilai antara, sifat fungsi kontinu; temukan contoh dengan limit ada tetapi nilai berbeda.
4. **Definisi turunan.** Difference quotient, limit, turunan dan satuan; turunkan turunan x² dari definisi.
5. **Aturan diferensiasi.** Aturan jumlah, hasil kali, hasil bagi dan rantai; turunkan alasan bukan hanya rumus.
6. **Turunan fungsi utama.** Eksponensial, logaritma, trigonometrik, diferensiasi implisit dan turunan fungsi invers.
7. **Teorema dan grafik.** Rolle, mean value theorem, tanda turunan, maksimum/minimum, kekonkavan dan titik belok; nyatakan hipotesis.
8. **Model dan optimisasi.** Kecepatan, percepatan, laju terkait, masalah dengan batas domain, linierisasi dan Newton sebagai pengantar.
9. **Integral sebagai akumulasi.** Jumlah Riemann, luas bertanda, integral tentu, satuan dan kondisi integrabilitas.
10. **Teorema fundamental.** Hubungan diferensiasi dan integrasi, antiturunan, substitusi dasar, evaluasi integral, interpretasi lintasan.

**Proyek:** Bandingkan jarak dari kecepatan konstan dan berubah. Hitung analitik, aproksimasi dengan langkah waktu, gambar galat saat langkah diperkecil.

**Gerbang penguasaan:** Turunkan 2 rumus dari definisi, selesaikan optimisasi dan integral, jelaskan kapan teorema fundamental dapat digunakan; pisahkan aproksimasi dari hasil eksak.

**Referensi dan bacaan pendamping:** Thompson & Gardner, Calculus Made Easy (intuisi); Spivak, Calculus (ketelitian dan pembuktian).

## Jilid III — Linear Algebra — Ruang dan transformasi

**Perkiraan:** 85–120 jam. **Prasyarat:** I.4–I.10; II membantu, tetapi tidak menjadi syarat seluruh bab.

**Pertanyaan fondasi:** Apa yang tetap benar ketika objek direpresentasikan dengan koordinat berbeda?

**Epistemologi:** Vektor bukan sekadar array, matriks bukan sekadar tabel; masing-masing mempunyai struktur matematis. Rumus koordinat bergantung pada basis dan konvensi.

1. **Vektor dan ruang 2D/3D.** Komponen, magnitude, arah, operasi, kombinasi linear, posisi versus perpindahan.
2. **Produk dalam dan silang.** Dot product, norma, sudut, proyeksi, normal permukaan, cross product, orientasi; pahami dimensi dan tanda.
3. **Sistem persamaan linear.** Ax=b, eliminasi Gaussian, bentuk tangga, solusi unik/tidak ada/tak hingga; interpretasi geometris.
4. **Matriks dan komposisi.** Perkalian matriks, transpose, matriks identitas, urutan operasi, transformasi.
5. **Ruang vektor.** Span, subruang, independensi linear, basis dan dimensi, kernel/image; contoh dan noncontoh.
6. **Rank, inverse, determinan.** Hubungan invertibilitas, rank, solusi dan volume bertanda; mengapa matriks singular tidak bisa dibalik.
7. **Pemetaan linear dan basis.** Representasi suatu transformasi dalam basis berbeda, koordinat lokal/dunia, perubahan basis.
8. **Nilai dan vektor eigen.** Persamaan karakteristik, diagonalization, eigenspace, contoh yang tidak dapat didiagonalkan.
9. **Ortogonalitas dan least squares.** Gram–Schmidt, QR, proyeksi, least squares; pengantar SVD dan kestabilan numerik.
10. **Transformasi graphics.** Rotasi, scaling, refleksi, matriks affine dan koordinat homogen, urutan model-view-projection, dasar quaternion dan perbandingan dengan Euler angles.

**Proyek:** Pustaka Vec/Mat kecil dengan konvensi eksplisit, tes identitas/inverse, transformasi model dan kamera 3D; visualisasikan bila mampu.

**Gerbang penguasaan:** Hitung dan jelaskan basis, rank, produk, eigen dan perubahan koordinat; tunjukkan hasil transformasi manual sama dengan program untuk kasus yang diketahui.

**Referensi dan bacaan pendamping:** Philip Korman, Lectures on Linear Algebra and its Applications, terutama bab 1–5; bab aplikasi digunakan setelah Jilid V.

## Jilid IV — Calculus II — Integrasi, deret, dan pendekatan

**Perkiraan:** 70–100 jam. **Prasyarat:** II; III membantu geometri dan aplikasi berikutnya.

**Pertanyaan fondasi:** Bagaimana menjumlahkan kuantitas rumit dan mengaproksimasi fungsi dengan kesalahan terukur?

**Epistemologi:** Deret konvergen dan aproksimasi terpotong bukan hal yang sama; pembuktian konvergensi tidak otomatis memberi estimasi galat yang cukup.

1. **Substitusi lanjutan.** Pilih transformasi variabel, ubah batas integral, cek hasil lewat turunan.
2. **Integration by parts.** Turunkan dari aturan hasil kali; integrasi berulang dan strategi memilih faktor.
3. **Integral trigonometri.** Identitas trigonometri, substitusi trigonometri, domain dan tanda akar.
4. **Pecahan parsial.** Faktorisasi penyebut, dekomposisi rasional; cek hasil dengan substitusi kembali.
5. **Aplikasi integral.** Luas, volume, panjang kurva, kerja, momen sederhana; gambar domain dan satuan.
6. **Integral tak wajar.** Batas tak hingga dan singularitas; konvergensi/divergensi dengan limit eksplisit.
7. **Barisan dan deret.** Limit barisan, deret geometri, telescoping, nilai jumlah parsial.
8. **Uji konvergensi.** Perbandingan, integral, rasio, akar, alternating series; bedakan absolut/kondisional.
9. **Power series dan Taylor.** Radius/interval konvergensi, diferensiasi/integrasi deret dalam domain sah, sisa Taylor.
10. **Kurva parametrik dan polar.** Parameter, hubungan sudut-radius, panjang lintasan; jembatan ke koordinat 3D dan kalkulus multivariabel.

**Proyek:** Buat aproksimasi sinus/eksponensial dari Taylor, plot atau tabulasikan galat dan bandingkan dengan pustaka matematika pada interval yang diketahui.

**Gerbang penguasaan:** Pilih metode integral tanpa petunjuk metode, uji konvergensi, dan nyatakan batas galat atau batas domain aproksimasi.

**Referensi dan bacaan pendamping:** Mark Zegarelli, Calculus II For Dummies (jembatan praktik); Spivak (bagian terkait untuk argumentasi).

## Jilid V — Mathematical Methods for Graphics & Simulation

**Perkiraan:** 90–140 jam. **Prasyarat:** II, III, IV, VII.1–VII.2; C VI.1–VI.6 untuk lab.

**Pertanyaan fondasi:** Bagaimana model kontinu menjadi algoritma dengan ketidakpastian dan galat yang dipahami?

**Epistemologi:** Model fisik memiliki asumsi; diskretisasi menambah error; estimator statistik punya variasi. Ketiganya perlu dilaporkan terpisah.

1. **Fungsi multivariabel.** Domain 2D/3D, level sets, turunan parsial, kontinuitas pada lebih dari satu arah.
2. **Gradien dan Jacobian.** Turunan arah, gradien, aturan rantai multivariabel, Jacobian perubahan koordinat; turunkan secara komponen.
3. **Hessian dan optimisasi.** Turunan kedua, titik kritis, optimisasi berkendala pengantar, sensitivitas; contoh kuadrat.
4. **Integral ganda dan tiga.** Fubini dengan syarat, perubahan variabel, Jacobian, polar/sferis; luas/volume dan solid angle.
5. **Kalkulus vektor dan geometri.** Medan vektor, divergence/curl, integral garis/permukaan; normal dan kelengkungan kurva/permukaan sebagai aplikasi.
6. **Probabilitas.** Ruang sampel, peristiwa, probabilitas kondisional, independensi, variabel acak diskret dan kontinu.
7. **Distribusi dan statistik.** PDF/CDF, ekspektasi, variansi, kovariansi, hukum bilangan besar, central limit theorem secara intuitif dengan batas.
8. **Sampling dan Monte Carlo.** Inverse transform, estimasi integral, sampling berbobot, importance sampling, variansi dan sumber bias.
9. **Floating point dan galat.** Representasi, pembulatan, cancellation, absolute/relative error, conditioning, stability, epsilon.
10. **Metode numerik.** Bisection, Newton, quadrature, finite difference; pilih metode dari syarat konvergensi dan biaya.
11. **Persamaan diferensial.** ODE orde pertama, gerak/pegas, Euler eksplisit/semi-implisit, RK4, langkah waktu dan kestabilan.
12. **Eksperimen yang adil.** Seed acak, toleransi numerik, uji terhadap solusi analitik, interval ketidakpastian, benchmark yang dapat diulang.

**Proyek:** Implementasikan integrasi numerik dan Monte Carlo untuk integral yang punya solusi analitik; ukur konvergensi dan variansi. Simulasikan pegas dengan beberapa timestep.

**Gerbang penguasaan:** Turunkan gradien dan Jacobian, jelaskan PDF/ekspektasi, temukan sumber galat, bandingkan estimator atau solver secara terukur. Jangan mengklaim simulasi persis tanpa bukti.

**Referensi dan bacaan pendamping:** Korman bab 6–7; Physically Based Rendering edisi 4, bab matematika, sampling, dan geometri.

## Jilid VI — C — Pemrograman dekat dengan mesin

**Perkiraan:** 70–100 jam. **Prasyarat:** I.1 dan aritmetika; dapat berjalan paralel dengan matematika.

**Pertanyaan fondasi:** Bagaimana data dan instruksi diwujudkan di memori, dan apa yang dijamin bahasa C?

**Epistemologi:** Bedakan model abstrak bahasa, pilihan implementasi compiler, dan perilaku satu komputer. Program yang berjalan sekali belum tentu program yang sah.

1. **Alat kerja.** Terminal, folder, editor, Git lokal, Clang/gcc, kompilasi hello world, kode keluar; pahami perintah sebelum menjalankan.
2. **Representasi informasi.** Bit, byte, biner/heksadesimal, signed/unsigned, tipe integer, overflow, karakter dan floating point.
3. **Ekspresi dan kontrol.** Operator, prioritas, kondisi, loops, short-circuit, fungsi; trace nilai langkah demi langkah.
4. **Array dan string.** Indeks, batas array, null terminator, input/output terukur; uji input kosong dan panjang maksimum.
5. **Pointer.** Alamat, dereference, pointer arithmetic, array decay, null pointer, const; gambar memori sebelum kode.
6. **Storage dan lifetime.** Automatic/static/allocated storage, stack/heap sebagai model implementasi, malloc/free, dangling, leak, use-after-free.
7. **Struct, union, enum.** Komposisi data, padding, alignment, memori objek; bedakan representasi dan nilai.
8. **Modularitas dan build.** Header, translation unit, linkage, preprocessing, object file, linker, simbol dan library.
9. **File dan penanganan galat.** I/O, return codes, resource cleanup, validasi data, kontrak fungsi, batas integer.
10. **Debugging dan pengujian.** Debugger, assertion, minimal reproducer, sanitizers sesuai toolchain, unit test dan boundary cases.
11. **Jembatan arsitektur komputer.** Register, instruction set, CPU, cache, virtual memory, process, thread, ABI; baca assembly sederhana hasil Clang.
12. **Pustaka C kecil.** Interface yang jelas, build terulang, dokumentasi kepemilikan dan tes regresi; tidak ada asumsi layout tidak sah.

**Proyek:** Pustaka vektor dinamis C dengan operasi tambah/hapus, file input, kontrak memori, tes input invalid, build debug/release dan sanitizers yang didukung.

**Gerbang penguasaan:** Tulis program baru tanpa kebocoran yang terdeteksi dalam tes; jelaskan lifetime, perbedaan pointer dan array, serta bagaimana source menjadi executable.

**Referensi dan bacaan pendamping:** Dokumentasi compiler dan draft/standar C untuk versi yang dipilih saat lab; latihan lokal di PC, bukan proyek produksi.

## Jilid VII — Discrete Mathematics, Logic & Algorithms

**Perkiraan:** 80–110 jam. **Prasyarat:** I.1–I.6; VI.3 untuk coding. Bab 1–2 dibaca lebih awal sebelum II.

**Pertanyaan fondasi:** Bagaimana membuktikan prosedur berhenti, benar, dan menggunakan sumber daya secara wajar?

**Epistemologi:** Korektness, terminasi, kompleksitas asimtotik, dan kecepatan terukur adalah klaim yang berbeda. Satu tidak menggantikan lainnya.

1. **Logika proposisional.** Pernyataan, negasi, konjungsi, disjungsi, implikasi, tabel kebenaran, kuantor.
2. **Teknik pembuktian.** Bukti langsung, kontraposisi, kontradiksi, induksi, counterexample; bedakan perlu dan cukup.
3. **Himpunan, relasi, fungsi.** Subset, product, equivalence relation, bijection, relasi urutan dan komposisi.
4. **Kombinatorika.** Prinsip penjumlahan/perkalian, permutasi, kombinasi, pigeonhole principle.
5. **Asimtotik.** Big-O, Omega, Theta, worst/average case, analisis loop dan memori; nyatakan model biaya.
6. **Struktur data linear.** Array/list, stack, queue, circular buffer; invariants dan tradeoff lokalitas memori.
7. **Hash dan tree.** Hash table, collision, binary search tree, heap sebagai struktur data; amortized cost pengantar.
8. **Algoritma sorting/search.** Binary search, insertion/merge/quick sort; precondition, loop invariant, stabilitas dan kompleksitas.
9. **Graf.** Node, edge, directed graph, BFS/DFS, topological sort, shortest path dan cycle detection.
10. **Rekursi dan dynamic programming.** Recurrence, base case, memoization, tabulation, recurrence cost.
11. **Automata sebagai jembatan compiler.** Finite-state machine, regular expressions, automata deterministik/nondeterministik, keterbatasan bahasa reguler.

**Proyek:** Implementasikan parser ekspresi sederhana atau pustaka struktur data dan graf dengan invariants serta perbandingan kompleksitas teoritis vs hasil benchmark.

**Gerbang penguasaan:** Buktikan satu algoritma pencarian/sorting benar dan berhenti; analisis kompleksitas, perbaiki counterexample, bangun automaton yang menerima bahasa sederhana.

**Referensi dan bacaan pendamping:** Courant & Robbins untuk budaya bernalar; materi discrete math dan algoritma orisinal dengan referensi formal yang dipilih pada bab.

## Jilid VIII — C++ — Dasar hingga advanced systems programming

**Perkiraan:** 130–190 jam. **Prasyarat:** VI dan VII.1–VII.8; latihan kecil dapat dimulai setelah pointer/lifetime.

**Pertanyaan fondasi:** Bagaimana merancang abstraksi yang aman, terukur, dan sesuai kontrak tanpa menyembunyikan biaya?

**Epistemologi:** Bahasa menjamin beberapa hal; pilihan pustaka/desain adalah keputusan engineering. Optimisasi hanya sah jika semantik terjaga dan manfaat diukur.

1. **Transisi dari C.** Perubahan model tipe, referensi, namespace, overload, const, initialization, C++ modern sebagai bahasa tersendiri.
2. **Kelas dan objek.** Encapsulation, constructor/destructor, invariant, member, composition vs inheritance.
3. **Lifetime dan RAII.** Ownership, scope, resource acquisition, smart pointer, copy independence, exception safety.
4. **Copy/move dan value categories.** lvalue/rvalue, reference binding, rule of zero/five, move semantics, forwarding; trace lifetime.
5. **Standard library.** Containers, iterators, algorithms, strings/views/spans, invalidation, complexity guarantees.
6. **Generics dan templates.** Function/class template, specialization, deduction, type traits, concepts, constexpr; diagnosis galat template.
7. **Polymorphism.** Virtual dispatch, abstract interface, object slicing, static vs dynamic polymorphism, biaya dan tradeoff.
8. **Error handling.** Exceptions, error codes, optional/expected sesuai versi, noexcept, assertions; bedakan error pemakai dan invariant.
9. **Memory layout.** Alignment, padding, allocator, object lifetime, memory ownership, arenas, data-oriented design dan cache.
10. **Build engineering.** CMake, Ninja, MSVC/Clang, library static/shared, symbol visibility, ODR, ABI, dependency management.
11. **Concurrency I.** Thread, mutex, condition variable, task scheduling, data race dan deadlock.
12. **Concurrency II.** Atomics, memory ordering, happens-before, false sharing; tidak menulis lock-free sebelum memahami bukti dan pengujian.
13. **Performance dan diagnostics.** Profiling CPU, benchmarks terkontrol, sanitizer, fuzzing, regression test, flame graph; verifikasi sebelum mengoptimalkan.
14. **Architecture dan maintenance.** ECS sebagai contoh desain data, dependency boundaries, API design, code review, dokumentasi keputusan dan format commit.

**Proyek:** Pustaka matematika + sistem resource C++ dengan RAII dan tes lifetime, lalu mini ECS/headless simulation. Profilkan pendekatan array-of-structs vs struct-of-arrays.

**Gerbang penguasaan:** Bangun dan jelaskan library lintas beberapa translation unit, buktikan kontrak ownership, perbaiki data race sederhana, ukur optimisasi tanpa mengubah hasil.

**Referensi dan bacaan pendamping:** Standar/draft C++ versi terpilih dan dokumentasi toolchain; panduan kontribusi proyek latihan untuk praktik lokal, bukan sumber aturan bahasa.

## Jilid IX — Compiler Theory

**Perkiraan:** 100–140 jam. **Prasyarat:** VII.1–VII.11, VIII.1–VIII.10, sedikit assembly VI.11.

**Pertanyaan fondasi:** Bagaimana sebuah program diubah menjadi program lain sambil menjaga makna?

**Epistemologi:** Sintaks sah tidak selalu berarti semantik sah. Transformasi compiler dinilai terhadap aturan bahasa, bukan kemiripan teks atau hanya satu output.

1. **Model compiler.** Source language, target language, frontend, middle-end, backend, interpreter, assembler, linker; trace satu ekspresi.
2. **Lexical analysis.** Token, lexeme, finite automata, regular expressions, lokasi sumber, pelaporan input invalid.
3. **Grammar dan syntax.** CFG sebagai context-free grammar, production rules, parse tree, ambiguity, associativity dan precedence.
4. **Parsing.** Recursive descent, Pratt/parsing precedence, kesalahan dan recovery, pengantar LL/LR.
5. **AST dan semantic analysis.** Abstract syntax tree, symbol table, scope, type checking, diagnostics; bedakan struktur dan makna.
6. **Representasi antara.** IR sebagai intermediate representation, three-address code, basic block, control-flow graph, terminator.
7. **Dataflow dan SSA.** Def-use, reaching definitions, liveness, dominator, phi node, single static assignment.
8. **Optimisasi yang sah.** Constant folding, propagation, dead-code elimination, common subexpression, loop optimizations; buktikan precondition.
9. **Backend dan target.** Instruction selection, register allocation, stack frame, calling convention, object code; bedakan ISA dan ABI.
10. **Correctness dan diagnosis.** Undefined behavior implikasi bahasa, overflow/floating point, differential tests, regression tests, minimisasi reproducer.
11. **Integrasi compiler kecil.** Frontend, IR, interpreter dan codegen, test file untuk valid/invalid, review setiap tahap.

**Proyek:** Compiler mini untuk ekspresi, variabel, if/while dan fungsi: buat lexer/parser/AST/type check, IR sendiri, interpreter dan satu optimisasi dengan tes sebelum/sesudah.

**Gerbang penguasaan:** Jelaskan seluruh perjalanan ekspresi ke IR, tulis parser baru, analisis CFG dan SSA sederhana, tunjukkan mengapa optimisasi aman dan kasus ketika ia tidak aman.

**Referensi dan bacaan pendamping:** LLVM tutorial frontend sebagai jembatan implementasi setelah teori; sumber primer compiler dan bahasa yang dipilih pada bab.

## Jilid X — Programming Language Design & Semantics

**Perkiraan:** 80–120 jam. **Prasyarat:** IX dan VII.1–VII.3.

**Pertanyaan fondasi:** Apa yang membuat suatu bahasa bisa dipahami, dirancang, dan didefinisikan secara konsisten?

**Epistemologi:** Perancang menetapkan aturan sintaks/semantik; implementasi wajib mematuhinya. Keindahan sintaks adalah penilaian desain, bukan teorema kebenaran.

1. **Motivasi bahasa.** Tujuan, domain, model komputasi, tradeoff, contoh program dan non-goals.
2. **Grammar bahasa sendiri.** Notasi BNF/EBNF, reserved words, precedence, statement dan expression, kesalahan sintaks.
3. **Semantik.** Operational semantics, evaluation rules, environment/store; bedakan denotational semantics secara pengantar.
4. **Tipe.** Static/dynamic, tipe primitif/compound, type checking, coercion, subtyping/inference pengantar.
5. **Scope dan binding.** Lexical/dynamic scope, shadowing, closures, mutability, lifetime variabel.
6. **Kontrol dan fungsi.** Call/return, recursion, first-class functions, evaluation strategy, short-circuit.
7. **Memori dan efek.** Value/reference semantics, ownership/garbage collection pengantar, side effects, errors.
8. **Abstraksi bahasa.** Struct/record, variants, modules, generics/pattern matching sebagai pilihan desain.
9. **Spesifikasi dan diagnostik.** Tulis aturan formal kecil, contoh normative/non-normative, testing error dan program valid.
10. **Implementasi dan evolusi.** Interpreter terlebih dahulu, IR dan backend; compatibility, versioning, conformance tests.

**Proyek:** Desain bahasa kecil sendiri: sintaks, spesifikasi 8–15 aturan, interpreter referensi, type checker, test suite dan dokumentasi contoh; backend LLVM ditambahkan di XI.

**Gerbang penguasaan:** Orang lain dapat memahami semantik hanya dari spesifikasimu; implementasi lulus contoh dan kasus batas, jelaskan pilihan desain serta counterexample.

**Referensi dan bacaan pendamping:** LLVM Kaleidoscope untuk integrasi backend, bukan pengganti spesifikasi bahasa sendiri.

## Jilid XI — LLVM Engineering — Dari IR sampai kontribusi upstream

**Perkiraan:** 100–160 jam. **Prasyarat:** IX, X, VIII; toolchain lokal dapat disiapkan sejak VI.

**Pertanyaan fondasi:** Bagaimana memahami dan memperbaiki proyek compiler besar tanpa menebak perilaku?

**Epistemologi:** LLVM LangRef menentukan kontrak IR. Hasil satu invocation tidak membuktikan seluruh transformasi; tes regresi membantu mengunci perbaikan, bukan bukti universal.

1. **Peta source tree dan alat.** Clang vs LLVM core, opt, llc, lli, llvm-as/dis, build CMake dan target minimal, docs terhadap commit.
2. **LLVM IR I.** Module, function, type dan value, integer, floating point, instruction, terminator; baca IR dari Clang.
3. **LLVM IR II.** Branch, basic block, phi, stack allocation, load/store, getelementptr, opaque pointers; trace aliran nilai.
4. **Semantik IR.** Poison/undef/freeze, overflow flags, attributes, memory dan side effects, correctness conditions; baca LangRef langsung.
5. **Pass dan analysis.** Pass manager, analysis dependencies/invalidation, InstCombine, SimplifyCFG; jalankan opt pada reproducer minimal.
6. **Membangun frontend.** Lowering AST bahasa X ke IR, verifier, control flow dan tipe; object/JIT sebagai opsi bertahap.
7. **Backend overview.** Target-specific lowering, machine IR, instruction selection/register allocation, baca assembly; tidak perlu menguasai semua target.
8. **Testing LLVM.** lit, FileCheck, RUN/CHECK, positive/negative tests, regression tests, clang -verify jika jalur Clang.
9. **Debugging nyata.** Minimisasi input, git bisect, inspect upstream history, gunakan debugger/assertions; bedakan frontend/backend issue.
10. **Kontribusi upstream.** Pilih issue yang belum dikerjakan, baca kebijakan terbaru, buat reproducer, regression test, patch kecil, review, PR yang kamu sendiri bisa pertanggungjawabkan.
11. **Pekerjaan lanjutan.** Profiling compile time, analisis transformasi yang lebih rumit, baca paper dan proof tool jika tepat.

**Proyek:** Tambahkan LLVM backend pada bahasa kecil, lalu reproduksi satu bug atau perbaikan dokumentasi/test yang sah. Di workspace latihan, mulai dari IR add x,0; bangun alat yang diperlukan saja.

**Gerbang penguasaan:** Kamu menjelaskan perubahan IR dan precondition-nya, menulis tes yang gagal sebelum perbaikan dan lulus sesudah, memahami setiap baris patch. Target PR upstream dikirim olehmu; penerimaan ditentukan maintainer.

**Referensi dan bacaan pendamping:** LLVM LangRef, official tutorial, Testing Guide, FileCheck, GitHub contribution dan kebijakan AI saat kontribusi.

## Jilid XII — Computer Graphics — Dari piksel hingga renderer real-time

**Perkiraan:** 90–130 jam. **Prasyarat:** III, I.8–I.10, II dasar, VIII.1–VIII.10; V untuk bagian fisika cahaya lanjut.

**Pertanyaan fondasi:** Bagaimana model geometri, cahaya, dan kamera menjadi gambar yang terukur?

**Epistemologi:** Gambar yang terlihat bagus belum tentu benar secara geometri atau fotometri. Gunakan kasus analitik, buffer antara, dan perbandingan dengan referensi.

1. **Gambar digital.** Pixel, resolusi, sampling, image buffer, warna linear/sRGB, gamma vs transfer function; tulis PPM sederhana.
2. **Geometri 2D.** Point/segment/triangle, edge function, barycentric coordinates, interpolasi; render garis dan segitiga di CPU.
3. **Geometri 3D.** Mesh, vertex/index, normal, winding, culling, bounding volumes, transformasi model.
4. **Kamera dan proyeksi.** View matrix, perspective/orthographic, clip space, NDC, viewport, homogeneous divide; konvensi sumbu.
5. **Rasterization.** Coverage, depth buffer, clipping, perspektif-correct interpolation, z-fighting, aliasing.
6. **Tekstur.** UV, sampling, filtering, mipmaps, texture format, normal map, tangent space; warna data vs warna tampilan.
7. **Shading dasar.** Normal, directional/point light, diffuse/specular, Lambert secara matematis, visualisasi normal/depth.
8. **Material berbasis fisika (PBR).** Albedo, metallic, roughness, BRDF sebagai fungsi, Fresnel, microfacet pengantar, konservasi energi.
9. **Shadow dan post process.** Shadow map, bias, tonemapping, HDR, exposure, anti-aliasing, bloom dengan batas visual.
10. **Asset dan renderer architecture.** Asset import, material, scene representation, draw submission, render passes; pisahkan authoring dan runtime.
11. **GPU fundamentals.** Shader stages, SIMD/SIMT secara konsep, memory hierarchy, bandwidth, asynchronous work, pipeline bottlenecks.

**Proyek:** CPU software rasterizer: triangle coverage, depth, perspective camera, texture sampling dan pencahayaan. Hasil image file + tes piksel/geometri, tanpa membutuhkan GPU modern.

**Gerbang penguasaan:** Render objek dan jelaskan perjalanan vertex ke pixel; buktikan koordinat konsisten, tes clipping/depth/interpolasi, bedakan kesalahan material dari lighting.

**Referensi dan bacaan pendamping:** Physically Based Rendering edisi 4 untuk teori material dan geometri; sumber resmi GPU pada saat implementasi.

## Jilid XIII — Vulkan — Explicit GPU programming

**Perkiraan:** 120–170 jam. **Prasyarat:** XII, VIII.11–VIII.13, VI.11; shader dan SPIR-V diperkenalkan dari awal.

**Pertanyaan fondasi:** Bagaimana mengirim pekerjaan dan data ke GPU sambil menjaga urutan, lifetime, dan kompatibilitas?

**Epistemologi:** Vulkan specification mendefinisikan aturan API. Validation layers dapat menemukan banyak pelanggaran, tetapi tidak membuktikan keseluruhan program bebas bug atau optimal.

1. **Model Vulkan.** Host/device, instance, physical/logical device, queue family, feature/limit, extension, loader dan validation layers; query hardware nyata.
2. **Frame pertama.** Surface dan swapchain, image/view, command pool/buffer, acquire/submit/present; pelajari urutan dan kegagalannya.
3. **Shader dan pipeline.** GLSL/HLSL, SPIR-V, vertex/fragment stages, pipeline state, dynamic rendering sesuai dukungan device.
4. **Buffer dan memory.** Memory types, allocation/binding, host-visible/device-local, alignment, staging, flush/invalidate bila perlu.
5. **Descriptor dan resource.** Descriptor set/layout/pool, pipeline layout, uniform/storage buffers, push constants, texture/sampler.
6. **Image lifecycle.** Image layout, mip level/layer, image view, copy/blit, depth format, transition dengan akses yang sesuai.
7. **Synchronization I.** Fence, binary semaphore, execution vs memory dependencies, pipeline barrier, synchronization validation.
8. **Synchronization II.** Frames in flight, timeline semaphore bila didukung, ownership transfer, swapchain recreation, resource retirement; trace tiap dependency.
9. **Render architecture.** Passes, frame resources, render graph, transient resources, multi-pass lighting, shadow, post process.
10. **Compute.** Workgroup, dispatch, storage buffer/image, barriers dan akses antar-dispatch, compute untuk tugas grafik sederhana.
11. **Profiling dan debugging.** GPU timestamps, CPU frame times, capture/debugger, validation, device loss, performance portability; runtime feature fallback.
12. **Packaging dan robustness.** Resize/minimize, error codes, cleanup, resource lifetime, failure injection, portability, build dan distribusi.

**Proyek:** Renderer Vulkan C++: triangle → mesh bertekstur → kamera → depth → beberapa pass → material dasar. Gunakan validation, uji resize dan cleanup; hindari mengasumsikan GPU mendukung extension opsional.

**Gerbang penguasaan:** Render scene minimal stabil, tunjukkan synchronization chain untuk 2–3 frames in flight, tidak ada validation error dalam pengujian yang ditentukan, dan jelaskan batas perangkat serta hasil profiling.

**Referensi dan bacaan pendamping:** Khronos Vulkan Tutorial, Vulkan Guide, Vulkan Specification dan SPIR-V specification.

## Jilid XIV — Advanced Rendering — Cahaya, sampling, dan performa

**Perkiraan:** 120–180 jam. **Prasyarat:** V, XII, XIII; CPU ray tracer bisa mulai sebelum XIII selesai.

**Pertanyaan fondasi:** Bagaimana mendekati persamaan transport cahaya secara komputasi, dan bagaimana menilai kesalahan serta biaya?

**Epistemologi:** Solusi analitik jarang tersedia; estimator, model scattering, dan akurasi warna memiliki batas. Benchmark, statistik, dan referensi harus dipadankan.

1. **Ray tracing geometry.** Ray, ray-sphere/triangle intersection, coordinate space, normal orientation, epsilon dan batas numerik.
2. **Acceleration structures.** AABB, BVH, traversal, surface-area heuristic pengantar; bandingkan brute force vs BVH dengan kasus benar.
3. **Radiometri dan warna.** Radiance, irradiance, flux, solid angle, spectral/RGB representation, unit dan linear color.
4. **Reflection dan transmission.** BRDF/BTDF/BSDF, Lambert, Fresnel, microfacet distribution, roughness, energy conservation, sampling sesuai model.
5. **Rendering equation.** Integrasi arah incoming/outgoing, emitted light, indirect illumination, hubungan dengan ekspektasi Monte Carlo.
6. **Direct lighting.** Sampling lampu dan BSDF, visibility, importance sampling, multiple importance sampling; ukur variansi.
7. **Path tracing.** Bounce, throughput, emission, Russian roulette, bias/variance, pengujian scene referensi sederhana.
8. **Material lanjutan.** Dielectric, metal, layered material, transparency, volume scattering/subsurface pengantar; batas model.
9. **Real-time techniques.** Deferred/forward, tiled/clustered lighting, shadow, temporal accumulation, motion vectors, screen-space limitations.
10. **GPU scaling.** Compute path tracing sebagai opsi, wavefront ideas, memory bandwidth, divergence, BVH; hardware ray tracing hanya sebagai jalur opsional.
11. **Kualitas gambar terukur.** Exposure, tone mapping, denoising pengantar, error metrics, crop per material, kamera dan lighting sepadan, linear-space comparison.
12. **Renderer production.** Render graph, asset/shader caches, frame pacing, profiling CPU/GPU, feature fallback, regression images, dokumentasi rendering path.

**Proyek:** CPU path tracer dengan BVH dan material dasar; scene dengan solusi/kasus referensi, sampling convergence, laporan kualitas/performance. Lanjutkan salah satu fitur Vulkan realtime atau compute path tracing sesuai hardware.

**Gerbang penguasaan:** Derive langkah estimator rendering sederhana, cek PDF/normal/satuan, bandingkan noise pada budget sampel, jelaskan tradeoff bias/variansi, tunjukkan hasil nyata dengan setup sepadan, bukan klaim photorealistic 1:1 tanpa bukti.

**Referensi dan bacaan pendamping:** Pharr, Jakob & Humphreys, Physically Based Rendering: From Theory to Implementation edisi 4; Vulkan Guide/Spec.

## Jilid XV — Capstone — Research & Engineering

**Perkiraan:** 80–140 jam. **Prasyarat:** XI untuk jalur compiler; XIV untuk jalur graphics. Keduanya untuk kelulusan penuh.

**Pertanyaan fondasi:** Bisakah kamu mengubah ketidaktahuan menjadi masalah yang terdefinisi, solusi yang sah, dan hasil yang bisa diverifikasi orang lain?

**Epistemologi:** Tidak mengetahui jawaban adalah titik awal riset. Pisahkan hipotesis, bukti, interpretasi, batasan, dan hasil negatif.

1. **Membaca sumber primer.** Baca standar, paper, code, issue dan test dengan pertanyaan; ringkas klaim, prasyarat dan evidence.
2. **Rumusan masalah.** Motivasi, baseline, hipotesis, acceptance criteria, scope, non-goals; jangan memilih hasil sebelum eksperimen.
3. **Reproduksi dan measurement.** Minimal reproducer, test fixture, seeded random, environment lock, logs, baseline metric, kontrol variabel.
4. **Desain dan eksperimen.** Alternatif desain, risiko, benchmark yang adil, correctness gate, code review, catatan keputusan.
5. **Capstone compiler.** Satu kontribusi nyata pada LLVM yang kamu pilih dan pahami; tambahkan regression test, perubahan kecil, dokumentasi dan review.
6. **Capstone graphics.** Satu pipeline atau fitur renderer proyek pilihan yang terisolasi: misalnya render pass, material, resource lifetime atau sampling. Buat test, demo dan benchmark tanpa menyentuh proyek lain.
7. **Integrasi lintas jalur.** Hubungkan compiler bahasa kecil/shader tooling yang aman dengan renderer bila relevan; pahami shader IR, reflection, contract dan cache invalidation.
8. **Technical writing dan defensio.** Tulis laporan orisinal, batasan, hasil negatif, README reproduksi, presentasi lisan dengan pertanyaan baru; revisi setelah review.

**Proyek:** Portofolio dua proyek: compiler sendiri + kontribusi LLVM; renderer Vulkan atau peningkatan renderer proyek pilihan + laporan eksperimen. Proyek integrasi opsional; fokus bukti, bukan ukuran patch.

**Gerbang penguasaan:** Build dapat direproduksi, tes regression ada, metrik dan kondisi transparan, kamu mampu menjelaskan setiap keputusan API/matematis/source code tanpa bantuan. Lulus berdasar kompetensi, bukan diterima PR atau jumlah bintang.

**Referensi dan bacaan pendamping:** Dokumentasi primer terkait, paper yang benar-benar dibaca, source history dan kebijakan kontribusi.

# IV. Gerbang integrasi dan hasil akhir

## Milestone pembelajaran

- **M1 — Bahasa matematika:** jilid I, latihan checkpoint dan model gerak. Kamu mampu menyelesaikan persamaan dan menjelaskan dasar setiap operasi.
- **M2 — Matematika perubahan dan ruang:** II–IV. Kamu mampu menalar limit, integral, basis, transformasi, dan aproksimasi.
- **M3 — Matematika komputasional:** V bersama VI/VII. Kamu mampu mengukur galat, menjelaskan probabilitas, dan menguji model numerik.
- **M4 — Engineer bahasa C/C++:** VI–VIII. Kamu mampu membaca low-level code, menalar lifetime, build, test, memperbaiki bug, mengukur performance, dan menjaga kontrak.
- **M5 — Compiler engineer:** IX–XI. Kamu memiliki interpreter/compiler kecil dan satu jalur kontribusi LLVM yang benar-benar kamu pahami.
- **M6 — Graphics engineer:** XII–XIV. Kamu memiliki rasterizer CPU, renderer Vulkan, dan satu eksperimen rendering lanjutan dengan hasil tervalidasi.
- **M7 — Riset dan capstone:** XV. Kamu membela keputusan, menulis laporan, melakukan review, dan menunjukkan hasil yang dapat diulang.

## Kamus istilah induk: cara membacanya

Lampiran terminologi bukan pengganti kartu pada setiap bab. Ini adalah indeks awal agar pembaca kurikulum mengenali istilah besar. Etimologi lengkap diverifikasi ketika istilah pertama kali dibahas di buku terkait, dan indeks berkembang dengan setiap bab. Untuk akronim modern, ekspansi adalah bagian awal riwayat nama, bukan klaim asal sejarah yang belum terbukti.

| Istilah | Arti inti / asal yang diketahui | Jilid utama |
|---|---|---|
| Mathematics | MacTutor menghubungkan bentuk math- dengan bahasa Yunani tentang belajar atau pengetahuan matematika | I |
| Algebra | Arab al-jabr, operasi dalam karya al-Khwarizmi | I |
| Calculus | Latin calculus, batu kecil untuk menghitung; kini studi perubahan dan akumulasi dalam konteks ini | II, IV |
| Vector | Akar Latin vehere, membawa; elemen ruang vektor | III |
| Matrix | Istilah matematika diperkenalkan oleh Sylvester; representasi transformasi/array berstruktur, tergantung konteks | III |
| Jacobian | Eponim terkait matematikawan Jacobi; matriks turunan parsial | V |
| PDF / CDF | Probability density function / cumulative distribution function; kepadatan dan probabilitas kumulatif | V |
| Monte Carlo | Nama metode statistik komputasional; sampling acak untuk menaksir kuantitas | V |
| CPU / GPU | Central / graphics processing unit; unit eksekusi utama dan unit pemrosesan grafis/komputasi paralel | VI, XII |
| ABI | Application binary interface; kontrak representasi dan pemanggilan pada tingkat biner | VI, VIII |
| API | Application programming interface; kontrak yang terlihat oleh pemrogram | VI, XIII |
| Algorithm | Berasal dari nama al-Khwarizmi; langkah pemecahan masalah | VII |
| RAII | Resource Acquisition Is Initialization; kelola resource melalui lifetime objek | VIII |
| ECS | Entity Component System; entitas, data komponennya, dan sistem pemroses | VIII |
| Compiler | Program yang menerjemahkan program ke representasi target; pemakaian historis dibahas dari arsip compiler awal | IX |
| AST | Abstract syntax tree; pohon struktur sintaks abstrak | IX |
| IR | Intermediate representation; representasi perantara suatu program | IX, XI |
| CFG | Context-free grammar atau control-flow graph sesuai konteks; dua istilah berbeda dengan akronim sama | IX |
| SSA | Static single assignment; representasi dengan satu definisi statis tiap nama nilai | IX, XI |
| JIT | Just-in-time; kompilasi ketika program/komponen hendak dijalankan | XI |
| PR | Pull request; permintaan review/penggabungan perubahan pada repositori Git, bukan bukti penerimaan | XI |
| PBR | Physically based rendering; model rendering berbasis prinsip fisik | XII, XIV |
| BRDF | Bidirectional reflectance distribution function; distribusi pantulan terhadap arah masuk dan keluar | XII, XIV |
| HDR | High dynamic range; rentang nilai cahaya yang luas dalam pipeline warna | XII |
| SPIR-V | Nama representasi biner perantara shader/compute; bedakan representation dari API | XIII |
| AABB | Axis-aligned bounding box; kotak pembatas sejajar sumbu koordinat | XIV |
| BVH | Bounding volume hierarchy; hierarki pembatas untuk mempercepat pencarian/interseksi | XIV |
| Bias & variance | Kesalahan sistematis estimator dan variasi statistiknya; definisi matematis dipelajari di V | V, XIV |
| Capstone | Secara pedagogis proyek puncak yang mengintegrasikan hasil belajar, bukan materi baru tanpa prasyarat | XV |

Sumber sejarah untuk istilah matematika: [MacTutor, Earliest Uses of Mathematical Words](https://mathshistory.st-andrews.ac.uk/Miller/mathword/) dan [sejarah Al-Khwarizmi](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/). Untuk sejarah compiler, gunakan [Computer History Museum](https://www.computerhistory.org/revolution/early-computer-companies/5/117) dan sumber asli bila tersedia. Jangan memaksa akar sejarah yang belum diverifikasi; sumber dan status verifikasi dicantumkan di kartu sebenarnya.

## Sumber belajar pendamping

- Serge Lang, Basic Mathematics dan Ellis, Algebra: sumber pendamping Jilid I.
- Silvanus P. Thompson dengan materi Martin Gardner, Calculus Made Easy: intuisi awal Jilid II/IV.
- Michael Spivak, Calculus: definisi dan pembuktian yang lebih rigor pada Jilid II/IV.
- Philip Korman, Lectures on Linear Algebra and its Applications: Jilid III dan aplikasi Jilid V.
- Mark Zegarelli, Calculus II For Dummies: latihan praktis Jilid IV.
- Richard Courant dan Herbert Robbins, What Is Mathematics?: penalaran dan sejarah ide lintas jilid.

Beberapa PDF merupakan pindaian; bagian yang belum terbaca perlu diverifikasi sebelum mengutip. Buku pendamping tidak akan disalin atau dijadikan pengganti buku orisinal; kurikulum tetap menyesuaikan kemampuanmu.

## Sumber primer teknis yang akan digunakan

- [LLVM Language Reference](https://llvm.org/docs/LangRef.html): kontrak dan semantik IR.
- [LLVM frontend tutorial](https://llvm.org/docs/tutorial/): implementasi bahasa berbasis LLVM.
- [LLVM Testing Guide](https://llvm.org/docs/TestingGuide.html) dan [FileCheck](https://llvm.org/docs/CommandGuide/FileCheck.html): regresi dan verifikasi.
- [LLVM contribution guide](https://llvm.org/docs/GitHub.html) serta [AI Tool Policy](https://llvm.org/docs/AIToolPolicy.html): cek aturan terbaru sebelum memilih atau mengirim kontribusi.
- [Khronos Vulkan Documentation](https://docs.vulkan.org/spec/latest/index.html) dan [Vulkan Guide](https://docs.vulkan.org/guide/latest/index.html): aturan API dan jembatan belajar.
- [SPIR-V overview](https://docs.vulkan.org/guide/latest/what_is_spirv.html): hubungan representasi shader dengan Vulkan.
- [Physically Based Rendering, edisi 4](https://pbr-book.org/4ed/): rendering berdasarkan derivasi, algoritma, dan implementasi.
- Dokumen versi C/C++ dan compiler yang relevan harus diperiksa sebelum bab praktik. Tidak perlu memakai standar atau ekstensi terbaru apabila tidak didukung komputer lokal.

# V. Definisi kelulusan

Keluaran akhir bukan hanya sertifikat atau kumpulan tutorial, tetapi portofolio yang dapat diperiksa:

1. Buku catatan matematika berisi derivasi, definisi, counterexample, dan eksperimen.
2. Pustaka C/C++ yang memiliki kontrak, build, test, serta dokumentasi kepemilikan resource.
3. Interpreter dan compiler bahasa kecil yang kamu desain sendiri; hasil IR dan test suite.
4. Satu kontribusi LLVM yang kamu kerjakan dan jelaskan sendiri, termasuk reproduksi, tes, patch, dan review. Jangan mengklaim kontribusi diterima sebelum maintainer memutuskan.
5. Rasterizer CPU, renderer Vulkan yang berjalan pada hardware nyata, dan eksperimen path tracing dengan bukti kualitas/performance.
6. Laporan capstone renderer atau renderer mandiri yang menyatakan masalah, baseline, keputusan teknis, hasil terukur, batasan dan reproduksi.
7. Ujian lisan: kamu dapat menjawab kasus baru dengan menalar, bukan menebak atau mengingat salinan jawaban.

Standar utama: tidak ada klaim “paham” sebelum bisa menjelaskan prinsip, menerapkan pada persoalan baru, dan menunjukkan batas keberlakuannya.

# Langkah pertama

Mulai dengan Bab 0.1, Dari menghitung hingga bilangan bulat; lanjutkan fondasi 0.2–0.3 ketika tersedia, lalu Bab 1 Bahasa Aljabar. Tidak perlu membaca seluruh buku referensi atau mulai Vulkan sekarang. Kerjakan latihan, jelaskan langkah pengerjaan, cek hasil dan prasyarat. Bila ada kesalahan, kita perbaiki konsepnya sebelum meningkatkan kesulitan.