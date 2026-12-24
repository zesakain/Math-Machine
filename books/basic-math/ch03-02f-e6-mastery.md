# Bab 3.2 F — E6: penguasaan faktorisasi, latihan campuran dan evaluasi

> **Sumber utama:** Ellis–Burzynski (R2), *Elementary Algebra*, §6.1 hlm. 353 (PDF 361), §6.9 hlm. 393–394 (PDF 401–402), §6.10 hlm. 394–398 (PDF 402–406), §6.11 hlm. 398–399 (PDF 406–407), S6 hlm. 400–410 (PDF 408–418), sampai heading Bab 7 hlm. 411. Tujuan sumber mempunyai tujuh kelompok, suplementasi 75 soal bernomor 389–463, uji kompetensi 13 soal bernomor 464–476, paket solusi 265 label unik termasuk 37 jawaban suplementasi dan semua 13 evaluasi. Semua bagian dibaca utuh; hlm. 353, 394–399, 409–410 dan halaman jawaban lain sebelumnya diperiksa visual. Kredit H6/H28–H33 di [register referensi](../../REFERENCES.md). Naskah, latihan dan evaluasi ini orisinal dan mencakup seluruh keluarga kemampuan sumber, bukan reproduksi teks atau soal sumber.

## 1. Mengapa kita membutuhkan paket E6?

Mengerjakan soal dalam subbagian yang baru dipelajari itu berbeda dari mengetahui kapan harus memakai sebuah metode. Bila judul bagian adalah “selisih dua kuadrat”, kita sudah diberi petunjuk bahkan sebelum melihat bentuk soal.

Namun saat menemukan polinomial campuran dalam perhitungan selanjutnya, tidak ada siapa pun memberi tahu bahwa Anda harus mencari GCF, mengelompokkan, atau memisahkan suku tengah. Paket ini menguji pilihan metode yang mandiri, serta kemampuan memeriksa apakah solusi itu benar.

*Supplement* berkaitan dengan Latin *supplementum*, dari *supplere*, melengkapi; *proficient* berasal dari Latin *proficere*, berkaitan dengan maju/mencapai, dari *pro-* dan *facere* (H33). Di sini suplementasi ialah latihan tambahan sistematis; evaluasi penguasaan (uji kompetensi) ialah pemeriksaan kemampuan menerapkan pengetahuan, bukan menambahkan rumus.

Hasil uji adalah bukti kinerja pada soal yang diuji, bukan jaminan bahwa semua soal matematika akan selalu benar. Kita tidak mengklaim pembaca telah lulus sampai ia benar-benar mencoba.

## 2. Tujuh sasaran dari sumber dan rute belajar

| Kemampuan | Tolok ukur tindakan mandiri | Dasar | Kembali ke |
|---|---|---|---|
| Faktor kedua dari produk | Dapat mengalikan faktor, menemukan pengali yang hilang dan menyatakan kelas/domain | Distribusi, hukum pangkat, keterbagian | [3.2 A](ch03-02a-missing-factors.md) |
| Keluarkan monomial | Semua suku dibagi, pengali disimpan, ekspansi kembali | Distribusi terbalik | [3.2 A](ch03-02a-missing-factors.md) |
| GCF | Gabungkan suku sejenis, FPB koefisien, pangkat minimum dan tanda | Bukti maksimalitas dalam keterbagian | [3.2 B](ch03-02b-gcf-grouping.md) |
| Pengelompokan | Mengenali kelompok berulang setelah memasangkan atau mengatur ulang | Distribusi, uji tiga pemasangan dan batasnya | [3.2 B](ch03-02b-gcf-grouping.md) |
| Produk khusus | Mengenali monomial kuadrat, selisih kuadrat, kuadrat sempurna, mengulang bila perlu | Tiga identitas dan kelas koefisien | [3.2 C](ch03-02c-special-factors.md) |
| Trinomial monik | Enumerasi faktor konstanta, uji jumlah/produk dan tanda | Pembandingan koefisien dan bukti rasional | [3.2 D](ch03-02d-monic-trinomials.md) |
| Trinomial nonmonik | Menentukan penempatan ujung dan silang, atau AC dan pembagian tepat | Tiga syarat, teorema AC dan bukti collect–discard | [3.2 E](ch03-02e-nonmonic-trinomials.md) |

Tabel itu bukan pengganti pembuktian. Ia adalah peta agar kita dapat mengidentifikasi kesalahan yang spesifik. Bila pengali hilang dalam jawaban, kembali ke identitas produk sebelum berusaha mempercepat pengerjaan. Bila semua jawaban salah pada tanda, latih aturan tanda dan distribusi. Bila Anda selalu menemukan faktor tetapi tidak pernah dapat menjelaskan kapan strategi gagal, pelajari kembali batas kelas koefisien.

## 3. Ringkasan konsep: jaringan alasan

### A. Faktor diketahui

Jika $P=FQ$ dan $F$ diketahui nonnol sebagai polinomial, cari $Q$. Untuk faktor monomial, koefisien dibagi dan pangkat dikurangi. Identitas formal tetap berlaku sekalipun nilai numerik $F$ nol, tetapi $P/F$ sebagai hasil bagi nilai hanya boleh dihitung saat $F\ne0$. Jika hasil bagi memuat pangkat negatif atau penyebut peubah, kita belum mendapatkan faktor polinomial. Jika faktor lain diminta tetapi faktor awal tidak disebut, jawaban tidak unik secara umum.

Contoh $P=40x^4y^2$, $F=-8x^2y$: maka $Q=-5x^2y$, karena produk kembali $40x^4y^2$. Bila $F=8x^5$, hasil bagi memiliki $5y^2/x$ (pada $x\ne0$), bukan polinomial. Faktor nonnol yang merupakan konstanta rasional tidak terhalangi syarat domain peubah; tetapi jika bekerja dalam koefisien integer pembagian angka harus menghasilkan integer.

### B. GCF dan pengelompokan

Untuk bentuk baku $P$ berkoefisien integer, faktor monomial bersama maksimal diperoleh dari FPB nilai mutlak koefisien dan pangkat minimum setiap peubah. Pangkat yang tidak muncul adalah 0 secara formal. Pilih tanda negatif bila membantu menjadikan sisa lebih mudah dibaca. Gunakan simbol sementara untuk kelompok berulang: $A(U)+A(V)=A(U+V)$. Identitas ini juga berlaku bila $A=0$; kita tidak membagi nilai numerik oleh nol.

Empat suku $c_1+c_2+c_3+c_4$ mungkin lebih berguna sebagai dua kelompok. Coba ketiga pemasangan; setelah mengeluarkan GCF masing-masing, periksa apakah faktor kurung sama (atau berbeda tanda). Misal

```math
6a^2+15ab-4ac-10bc=3a(2a+5b)-2c(2a+5b)=(3a-2c)(2a+5b).
```

Empat suku dan ketiadaan faktor bersama global hanyalah petunjuk. Tidak ada pasangan yang berhasil tidak membuktikan tidak ada faktorisasi umum. Jika dua suku sejenis, gabungkan dahulu, meskipun daftar tertulis awal memiliki empat suku.

### C. Produk khusus

```math
A^2-B^2=(A+B)(A-B),\quad A^2\pm2AB+B^2=(A\pm B)^2.
```

Yang pertama adalah selisih dua kuadrat, yang kedua kuadrat jumlah atau selisih. Jangan mencampurkan bentuk. Untuk menentukan basis formal monomial, semua pangkat harus genap dan koefisien harus merupakan kuadrat dalam kelas yang kita tetapkan. Akar utama sebagai fungsi nilai berbeda dari basis formal. Untuk trinomial kuadrat sempurna, koefisien tengah genap saja tidak cukup: harus persis $\pm2AB$ dengan peubah dan eksponen yang sama.

Keluarkan semua faktor monomial bersama dahulu, kemudian ulangi pemfaktoran pada faktor yang baru bila pola tersedia. “Selesai” harus dijelaskan relatif terhadap metode/kelas koefisien. Jumlah kuadrat dari dua peubah real bebas tak teruraikan sebagai produk dua faktor linear real, tetapi ekspresi substitusi seperti $x^4+4$ dapat terurai. Contoh membantah klaim terlalu luas.

### D. Trinomial monik atau nonmonik

Untuk $X^2+bX+c$, cari $r+s=b,rs=c$, kemudian bentuk $(X+r)(X+s)$. Bila $c=0$, langsung keluarkan $X$. Jika $b=0$ dan $c>0$, tidak ada pasangan real. Jika $c<0$ dan $b=0$, pasangan harus lawan tanda dan sama magnitudo. Enumerasi integer tak nol dengan pembagi positif hingga akar $|c|$ dan semua tanda sah.

Untuk $aX^2+bXY+cY^2$, tiga syarat ujung dan silang adalah $pr=a$, $qs=c$, $ps+qr=b$. Alternatifnya cari pasangan $m+n=b,mn=ac$, pecah tengah dan kelompokkan. Metode collect–discard:

```math
(aX+mY)(aX+nY)=aQ,\qquad Q=\frac{(aX+mY)(aX+nY)}a.
```

Angka a tidak boleh hilang tanpa pembagian yang sah. Jika GCF koefisien 1 dan $a>0$, FPB kedua kurung tepat memiliki produk a; bila tidak, ganda faktor luar dapat lebih besar. Simpan faktor awal. Kegagalan enumerasi AC lengkap pada kuadrat integer satu peubah menolak faktor rasional linear; kelas real dan bentuk substitusi memerlukan bukti lain.

## 4. Strategi memilih metode secara mandiri

Tidak ada satu pohon keputusan yang menjamin semua polinomial sebarang akan terurai. Pohon ini adalah strategi untuk keluarga yang kita pelajari.

```
Bentuk baku dan kelas koefisien
    |
    +-- faktor diketahui? --> tentukan sisa, cek jenis polinomial dan domain
    |
    +-- GCF ada? --> tarik GCF; pertahankan di semua langkah
    |
    +-- dua suku --> uji selisih kuadrat; periksa tiap faktor lagi
    |
    +-- tiga suku --> uji kuadrat sempurna
    |                  atau monik / nonmonik (koefisien dan pola)
    |
    +-- empat suku atau kelompok berulang --> coba pengelompokan
    |
    +-- tidak cocok --> jelaskan tahap/kelas yang gagal
    |
    +-- ekspansi dan perbandingan koefisien
```

Misal bentuk $12p^6-156p^4+480p^2$. Apakah trinomial derajat enam bukan kuadrat? Setelah GCF $12p^2$ sisa $p^4-13p^2+40$. Gunakan basis $X=p^2$. Pasangan −5 dan −8 memberi

```math
12p^2(p^2-5)(p^2-8).
```

Dalam koefisien integer kita berhenti dengan pola yang dipelajari. Dalam real, faktor selisih kuadrat berakar $\sqrt5$ dan $\sqrt8$ dapat dipecah lagi. Dari ekspansi produk, koefisien tengah -13 benar dan konstanta 40 benar. Jika pembaca hanya menghafal rangkaian langkah, mungkin akan mengatakan “bukan kuadrat sebab derajat empat”; pembacaan basis menunjukkan jalan yang sah.

## 5. Audit sumber dan cara menggunakan latihan/solusi

R2 §6.10 memuat empat keluarga utama: faktor hilang (20), GCF/monomial (11), pengelompokan (9), produk khusus dan trinomial (35); E6 menyediakan latihan orisinal lebih banyak daripada keseluruhan paket 75 tersebut, ditambah variasi konseptual.

Source S6 mempunyai 265 jawaban pilihan dari soal 1–476 (nomor halaman dan label diperiksa, tidak semua 476 jawaban ada); soal suplementasi ada 37 jawaban pilihan dan evaluasi seluruh 13. Kita menyediakan seluruh jawaban **untuk latihan kita sendiri**, bukan menyalin kunci sumber.

Kunci sumber dibaca untuk mengecek struktur, tanda, eksponen, domain dan konvensi; kesalahan yang ditemukan pada bab ini telah dijelaskan di installment terkait.

Tiga kasus yang khusus diperiksa:
- Hlm. 395, soal 6.400 mencetak konstanta faktor 513 (angka utuh). Jangan menganggap jika angka tidak membagi koefisien integer maka faktor tidak mungkin dalam kelas rasional; contoh orisinal menggunakan konstanta besar yang sah dan hasil bagi rasional.
- Hlm. 398, soal 6.457 mencetak konstanta pecahan satu per dua, bukan 12. Kunci hlm. 410 juga memuat pecahan satu per dua. Ekstraksi teks dapat meratakan pembilang/penyebut; pemeriksaan visual memastikan interpretasi. Kita melatih koefisien pecahan secara eksplisit.
- Hlm. 398, soal ujian 6.465 mencetak produk indeks simbolik, tetapi tidak menyebut faktor pertama. Kunci memberi satu faktor lain; dari prompt saja faktor lain tidak unik. Kita tidak merekonstruksi syarat hilang sebagai kutipan sumber. Dalam paket sendiri faktor pertama diberikan eksplisit, syarat indeks dan ketidakunikan tanpa faktor awal diuji terpisah.

Suplemen pengelompokan juga mempunyai bentuk dengan suku sejenis yang perlu digabung (mis. nomor 6.422, 6.426); jangan menghitung jumlah suku sebelum normalisasi. Suplemen nomor 6.455 mempunyai pola tak homogen yang memerlukan faktor bersama, tetapi pasangan scalar tidak otomatis cocok.

Latihan kita memasukkan kedua keluarga tersebut. Hasil penilaian pada bab sebelumnya sudah memuat seluruh review lintas materi, termasuk domain, garis bilangan, pangkat, notasi ilmiah, persamaan, ekspansi dan konteks model.

**Rencana belajar:** kerjakan beberapa soal dari setiap keluarga, baru kerjakan keseluruhan campuran tanpa melihat metode dalam judul. Saat membuka solusi, tandai apakah salah karena kelas, GCF, tanda, pasangan silang, eksponen, atau hanya aritmetika.

Untuk soal simbolik, tulis batas indeks sebelum menyatakan hasil bagi sebuah polinomial. Setelah koreksi, tulis ulang solusi dengan keterangan mengapa langkah itu sah. Uji kompetensi dibuat terpisah; gunakan sebagai latihan tertutup.

## 6. Suplementasi kumulatif (109 soal)

Nomor 1–22: faktor hilang bilangan/monomial/kelompok, konstanta besar, pangkat dan tanda; 23–37 faktor bersama; 38–50 pengelompokan; 51–92 produk khusus dan trinomial campuran termasuk kegagalan pola; 93–109 kasus indeks simbolik, domain, kelompok, bentuk tak homogen, pecahan, ketidakunikan.

Kerjakan secara mandiri dahulu. Bentuk tidak cocok sebagai selisih, kuadrat atau pasangan integer boleh dilaporkan dengan alasan; jangan menyatakan tidak mungkin dalam semua kelas tanpa bukti. Pengali luar wajib ditulis.

1. Diketahui produk $63 a^{5} b^{3}$ dan faktor $7 b$. Cari faktor lain.
2. Diketahui produk $55 x^{4} y^{3} z$ dan faktor $5 x^{4}$. Cari faktor lain.
3. Diketahui produk $- 24 a^{2} b^{3} c^{6}$ dan faktor $- 4 b^{3}$. Cari faktor lain.
4. Diketahui produk $51 m^{4} n^{6} p^{3} q$ dan faktor $3 m^{4} q$. Cari faktor lain.
5. Diketahui produk $- 91 a^{6} b c^{3}$ dan faktor $13 a^{2} b$. Cari faktor lain.
6. Diketahui produk $\frac{11 a x^{7} z^{8}}{5}$ dan faktor $11 a$. Cari faktor lain.
7. Diketahui produk $13 \left(a + 5\right)^{2} \left(4 a + 20\right) \left(b - 7\right)^{4}$ dan faktor $4 a + 20$. Cari faktor lain.
8. Diketahui produk $- 21 \left(x - y\right)^{5} \left(x + 4 y\right)^{5}$ dan faktor $- 7 \left(x - y\right)^{2}$. Cari faktor lain.
9. Diketahui produk $- 15 x^{6} y^{3} \left(x - 2 y\right)^{6} \left(x + y\right)^{4}$ dan faktor $- 3 x^{2} \left(x - 2 y\right) \left(x + y\right)$. Cari faktor lain.
10. Diketahui produk $- \left(a - 5 b\right)^{8} \left(3 a + b\right)^{7} \left(7 a - 2 b\right)^{7}$ dan faktor $- \left(a - 5 b\right)^{2} \left(3 a + b\right)^{5} \left(7 a - 2 b\right)^{4}$. Cari faktor lain.
11. Diketahui produk $57 x - 76$ dan faktor $19$. Cari faktor lain.
12. Diketahui produk $17 a - 29$ dan faktor $71$. Cari faktor lain.
13. Diketahui produk $- 28 a^{4} - 56 a^{3} + 21 a$ dan faktor $- 7 a$. Cari faktor lain.
14. Diketahui produk $65 x^{5} - 26 x^{4} + 91 x^{2} + 117 x$ dan faktor $13 x$. Cari faktor lain.
15. Diketahui produk $12 y^{4} - 20 y^{2} + 8 y$ dan faktor $- 4 y$. Cari faktor lain.
16. Diketahui produk $8 m^{8} - 40 m^{4} + 48 m^{2}$ dan faktor $8 m$. Cari faktor lain.
17. Diketahui produk $- 7 x^{5} y^{5} + 28 x^{3} y^{4} - 63 x^{2} y^{3}$ dan faktor $- 7 x^{2} y^{3}$. Cari faktor lain.
18. Diketahui produk $- 5 a^{3} b \left(a + 7\right)^{2} \left(- 4 a^{2} b^{5} c^{2} \left(a + 7\right) + 9 a c^{4} \left(a + 7\right)^{2}\right)$ dan faktor $- 5 a^{3} b \left(a + 7\right)^{2}$. Cari faktor lain.
19. Diketahui produk $- c^{2} - x - 3 y$ dan faktor $-1$. Cari faktor lain.
20. Diketahui produk $a - 7 b$ dan faktor $-1$. Cari faktor lain.
21. Diketahui produk $6 x^{6} y^{4} - 12 x^{3} y^{2} + 15 x^{2} y$ dan faktor $3 x^{2} y$. Cari faktor lain.
22. Diketahui produk $x^{4} \left(p + q\right)^{7} \left(u - v\right)^{2}$ dan faktor $x^{4} \left(p + q\right)^{3}$. Cari faktor lain.
23. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $33 a + 77$.
24. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $9 x + 36$.
25. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $21 y^{2} + 77 y$.
26. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $35 a^{2} b^{2} + 15 a^{2}$.
27. Keluarkan GCF setelah membaca kelompok: $24(x+7)+40$.
28. Keluarkan GCF setelah membaca kelompok: $26(3a-2)+91$.
29. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $a^{3} m - 5 m$.
30. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $24 y^{3} - 42 y + 54$.
31. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $33 x^{4} y^{3} - 44 x^{2} y^{4} + 77 x^{2} y^{3}$.
32. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $- 28 p^{5} q + 35 p^{2} q^{2} - 14 p^{2} q$.
33. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $6 a^{4} b c + 3 a b^{5} c - 15 a b c^{2}$.
34. Keluarkan kelompok berulang dari $r^2(r+7)^3-5r(r+7)^2+(r+7)$.
35. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $A p + A q + A r$.
36. Keluarkan kelompok berulang dari $(13-4x)(3+x)+5(13-4x)(8+x)$.
37. Keluarkan kelompok berulang dari $15x(a-3)-35y(a-3)+10(a-3)$.
38. Gunakan pengelompokan (setelah GCF bila ada): $7 a x + 7 a y + 2 x + 2 y$.
39. Gunakan pengelompokan (setelah GCF bila ada): $x y + 5 x - 8 y - 40$.
40. Gunakan pengelompokan (setelah GCF bila ada): $a^{2} + a c - 11 a - 11 c$.
41. Gunakan pengelompokan (setelah GCF bila ada): $m^{2} + m p + 7 m + 7 p$.
42. Gunakan pengelompokan (setelah GCF bila ada): $r^{2} + r s - 4 r - 4 s$.
43. Gunakan pengelompokan (setelah GCF bila ada): $3 a x^{2} + 3 a y^{3} - 5 b x^{2} - 5 b y^{3}$.
44. Gunakan pengelompokan (setelah GCF bila ada): $56 a x^{2} - 84 a x y + 70 b x^{2} - 105 b x y$.
45. Gunakan pengelompokan (setelah GCF bila ada): $35 m p^{2} - 21 m q^{3} + 5 n p^{2} - 3 n q^{3}$.
46. Gunakan pengelompokan (setelah GCF bila ada): $3 x^{2} z - 8 x^{2} + 12 y z - 32 y$.
47. Gunakan pengelompokan (setelah GCF bila ada): $28 a b x^{3} + 8 a b y^{2} - 21 c x^{3} - 6 c y^{2}$.
48. Gunakan pengelompokan (setelah GCF bila ada): $\left(3 m p + 6 m\right) + \left(3 m q - 9 m\right) - \left(5 n p + 10 n\right) - \left(5 n q - 15 n\right)$.
49. Gunakan pengelompokan (setelah GCF bila ada): $\left(21 - 7 v\right) - \left(7 v + 35\right) + \left(2 u v - 6 u\right) + \left(2 u v + 10 u\right)$.
50. Gunakan pengelompokan (setelah GCF bila ada): $\left(28 - 4 x\right) - \left(8 x + 36\right) + \left(3 a x - 21 a\right) + \left(6 a x + 27 a\right)$.
51. Faktorkan jika mungkin, pilih metode: $m^{2} - 169$.
52. Faktorkan jika mungkin, pilih metode: $r^{2} - 289$.
53. Faktorkan jika mungkin, pilih metode: $a^{2} + 18 a + 81$.
54. Faktorkan jika mungkin, pilih metode: $c^{2} - 14 c + 49$.
55. Faktorkan jika mungkin, pilih metode: $y^{2} + 8 y - 33$.
56. Faktorkan jika mungkin, pilih metode: $x^{2} - 19 x + 78$.
57. Faktorkan jika mungkin, pilih metode: $p^{2} + 17 p + 60$.
58. Faktorkan jika mungkin, pilih metode: $s^{2} - 3 s - 28$.
59. Faktorkan jika mungkin, pilih metode: $n^{2} - 22 n + 121$.
60. Faktorkan jika mungkin, pilih metode: $b^{2} + 19 b + 48$.
61. Faktorkan jika mungkin, pilih metode: $15 x^{2} + 41 x + 28$.
62. Faktorkan jika mungkin, pilih metode: $21 a^{2} + 23 a - 20$.
63. Faktorkan jika mungkin, pilih metode: $16 x^{2} - 62 x + 21$.
64. Faktorkan jika mungkin, pilih metode: $36 y^{2} - 7 y - 15$.
65. Faktorkan jika mungkin, pilih metode: $55 m^{2} + 67 m - 14$.
66. Faktorkan jika mungkin, pilih metode: $12 x^{2} + 13 x y - 14 y^{2}$.
67. Faktorkan jika mungkin, pilih metode: $35 a^{2} - 29 a b + 6 b^{2}$.
68. Faktorkan jika mungkin, pilih metode: $6 x^{2} + 30 x - 216$.
69. Faktorkan jika mungkin, pilih metode: $- 7 y^{2} + 98 y - 315$.
70. Faktorkan jika mungkin, pilih metode: $5 u^{3} - 25 u^{2} - 330 u$.
71. Faktorkan jika mungkin, pilih metode: $42 y^{5} - 165 y^{4} - 108 y^{3}$.
72. Faktorkan jika mungkin, pilih metode: $7 x^{4} - 126 x^{3} + 567 x^{2}$.
73. Faktorkan jika mungkin, pilih metode: $25 x^{2} - 40 x y + 16 y^{2}$.
74. Faktorkan jika mungkin, pilih metode: $121 b^{4} + 198 b^{2} + 81$.
75. Faktorkan jika mungkin, pilih metode: $p^{6} q^{10} + 14 p^{3} q^{5} r^{2} s^{4} + 49 r^{4} s^{8}$.
76. Faktorkan jika mungkin, pilih metode: $a^{4} - 7 a^{2} b - 18 b^{2}$.
77. Faktorkan jika mungkin, pilih metode: $169 a^{10} b^{14} c^{8} - 36 x^{18} y^{16}$.
78. Faktorkan jika mungkin, pilih metode: $20 a^{2} - \frac{13 a}{2} + \frac{1}{2}$.
79. Faktorkan jika mungkin, pilih metode: $42 p^{4} - 91 p^{2} q - 196 q^{2}$.
80. Faktorkan jika mungkin, pilih metode: $m^{4} - n^{4}$.
81. Faktorkan jika mungkin, pilih metode: $4 x^{7} - 484 x^{3}$.
82. Faktorkan jika mungkin, pilih metode: $x^{2} + 9 x y + 14 y^{2}$.
83. Faktorkan jika mungkin, pilih metode: $18 a^{4} b + 33 a^{3} b - 105 a^{2} b$.
84. Faktorkan jika mungkin, pilih metode: $9 a^{2} + 12 a b + 4 b^{2}$.
85. Faktorkan jika mungkin, pilih metode: $25 x^{4} - 49$.
86. Faktorkan jika mungkin, pilih metode: $x^{2} - 14 x - 72$.
87. Uji faktor integer setelah GCF: $m^{2} + 2 m + 3$.
88. Uji faktor integer setelah GCF: $x^{2} + 6 x - 11$.
89. Uji faktor integer setelah GCF: $133 p^{2} + 49 p + 21$.
90. Uji faktor integer setelah GCF: $33 a^{2} - 9 a + 24$.
91. Uji faktor integer setelah GCF: $a^{4} + 18 a^{2} b + 25 b^{2}$.
92. Uji faktor integer setelah GCF: $15 x^{4} + 35 x^{3} + 45 x^{2}$.
93. Produk $-28x^{n+7}y^{3n-4}$ dan faktor $7x^{n+2}y^{2n+3}$; tentukan faktor polinomial lain dan syarat integer n.
94. Produk $180a^{4n+9}b^{2n-8}c^{5n+4}$, faktor $-12a^{3n+2}c^{2n-3}$. Cari faktor lain dan syarat minimum n integer.
95. Produk $-36x^{2n+4}(a-2b)^{n+6}$, faktor $9x^{n+3}(a-2b)^{2n-1}$. Cari faktor lain dan rentang n integer agar semuanya polinomial.
96. Produk $18(a+4)^5(b-2)^9$ dan faktor $6(a+4)^5(b-2)^9$. Cari faktor lain.
97. Produk $7a^3-13a^2$ dan faktor $19$. Tentukan faktor lain dalam rasional, lalu jelaskan apakah 19 faktor dalam integer.
98. Produk $-18a^5b^3(c+4)^4+30a^4b(c+4)^3$, faktor $-6a^3b(c+4)^2$. Cari faktor lain.
99. Faktorkan $18(x-2)+12$ dengan GCF numerik, lalu periksa apakah tersisa faktor bersama lagi.
100. Faktorkan $(r-5)^4r^2-4r(r-5)^3+(r-5)^2$ dengan kelompok berulang.
101. Keluarkan faktor bersama dari $(9-2x)(x+4)+5(9-2x)(2x-3)$.
102. Kelompokkan $a(3x+8)-5(3x+8)+a(2x-7)-5(2x-7)$.
103. Sederhanakan $6ab-15b-4ab-10a$, lalu jelaskan apakah metode dua pasangan langsung berlaku.
104. Sederhanakan $12p^2qr+18p^2qr-7p^3q^2r+21p^3q^2$ lalu keluarkan GCF; apakah pengelompokan dua pasang standar masih langsung sesuai?
105. Uji ketiga pemasangan pada $3x^3+5x^2+7y+11$.
106. Faktorkan jika mungkin $21a^2b^2-5ab-8b$ dengan GCF dahulu. Apakah pola homogen dengan ujung $X=ab$ dan $Y=1$ sesuai?
107. Periksa bentuk $\frac{3}{8}u^2-\frac{11}{8}u+\frac12$. Faktorkan dalam rasional.
108. Faktorkan $\frac{3}{8}u^2-\frac{7}{8}u+\frac12$ dalam rasional.
109. Buktikan bahwa satu produk saja tidak menentukan unik faktor lainnya jika faktor pertama tidak diberikan; gunakan produk $30x^4y^3$.

## 7. Pembahasan suplementasi

Gunakan setelah latihan. Pada soal faktor diketahui, operasi formal adalah mencari sisa polinomial yang jika dikalikan faktor menghasilkan produk. Pada soal GCF, hasil dapat dilanjutkan bila pola lain ditemukan. Pada pengelompokan, tanda dalam kurung harus diterapkan pada seluruh suku, dan bentuk akhir boleh ditukar urutannya. Bila pola tidak cocok, kunci menerangkan batas pengetahuan.

1. Sisa $9 a^{5} b^{2}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(7 b\right)\left(9 a^{5} b^{2}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
2. Sisa $11 y^{3} z$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(5 x^{4}\right)\left(11 y^{3} z\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
3. Sisa $6 a^{2} c^{6}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(- 4 b^{3}\right)\left(6 a^{2} c^{6}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
4. Sisa $17 n^{6} p^{3}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(3 m^{4} q\right)\left(17 n^{6} p^{3}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
5. Sisa $- 7 a^{4} c^{3}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(13 a^{2} b\right)\left(- 7 a^{4} c^{3}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
6. Sisa $\frac{x^{7} z^{8}}{5}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(11 a\right)\left(\frac{x^{7} z^{8}}{5}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
7. Sisa $13 \left(a + 5\right)^{2} \left(b - 7\right)^{4}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(4 a + 20\right)\left(13 \left(a + 5\right)^{2} \left(b - 7\right)^{4}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
8. Sisa $3 \left(x - y\right)^{3} \left(x + 4 y\right)^{5}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(- 7 \left(x - y\right)^{2}\right)\left(3 \left(x - y\right)^{3} \left(x + 4 y\right)^{5}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
9. Sisa $5 x^{4} y^{3} \left(x - 2 y\right)^{5} \left(x + y\right)^{3}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(- 3 x^{2} \left(x - 2 y\right) \left(x + y\right)\right)\left(5 x^{4} y^{3} \left(x - 2 y\right)^{5} \left(x + y\right)^{3}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
10. Sisa $\left(a - 5 b\right)^{6} \left(3 a + b\right)^{2} \left(7 a - 2 b\right)^{3}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(- \left(a - 5 b\right)^{2} \left(3 a + b\right)^{5} \left(7 a - 2 b\right)^{4}\right)\left(\left(a - 5 b\right)^{6} \left(3 a + b\right)^{2} \left(7 a - 2 b\right)^{3}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
11. Sisa $3 x - 4$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(19\right)\left(3 x - 4\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
12. Sisa $\frac{17 a}{71} - \frac{29}{71}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(71\right)\left(\frac{17 a}{71} - \frac{29}{71}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
13. Sisa $4 a^{3} + 8 a^{2} - 3$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(- 7 a\right)\left(4 a^{3} + 8 a^{2} - 3\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
14. Sisa $5 x^{4} - 2 x^{3} + 7 x + 9$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(13 x\right)\left(5 x^{4} - 2 x^{3} + 7 x + 9\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
15. Sisa $- 3 y^{3} + 5 y - 2$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(- 4 y\right)\left(- 3 y^{3} + 5 y - 2\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
16. Sisa $m^{7} - 5 m^{3} + 6 m$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(8 m\right)\left(m^{7} - 5 m^{3} + 6 m\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
17. Sisa $x^{3} y^{2} - 4 x y + 9$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(- 7 x^{2} y^{3}\right)\left(x^{3} y^{2} - 4 x y + 9\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
18. Sisa $- 4 a^{2} b^{5} c^{2} \left(a + 7\right) + 9 a c^{4} \left(a + 7\right)^{2}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(- 5 a^{3} b \left(a + 7\right)^{2}\right)\left(- 4 a^{2} b^{5} c^{2} \left(a + 7\right) + 9 a c^{4} \left(a + 7\right)^{2}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
19. Sisa $c^{2} + x + 3 y$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(-1\right)\left(c^{2} + x + 3 y\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
20. Sisa $- a + 7 b$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(-1\right)\left(- a + 7 b\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
21. Sisa $2 x^{4} y^{3} - 4 x y + 5$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(3 x^{2} y\right)\left(2 x^{4} y^{3} - 4 x y + 5\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
22. Sisa $\left(p + q\right)^{4} \left(u - v\right)^{2}$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(x^{4} \left(p + q\right)^{3}\right)\left(\left(p + q\right)^{4} \left(u - v\right)^{2}\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
23. $11$ membagi setiap kontribusi. Sisa $3 a + 7$; hasil $11\left(3 a + 7\right)$. Cek seluruh suku dengan distribusi.
24. $9$ membagi setiap kontribusi. Sisa $x + 4$; hasil $9\left(x + 4\right)$. Cek seluruh suku dengan distribusi.
25. $7 y$ membagi setiap kontribusi. Sisa $3 y + 11$; hasil $7 y\left(3 y + 11\right)$. Cek seluruh suku dengan distribusi.
26. $5 a^{2}$ membagi setiap kontribusi. Sisa $7 b^{2} + 3$; hasil $5 a^{2}\left(7 b^{2} + 3\right)$. Cek seluruh suku dengan distribusi.
27. $8$ membagi setiap kontribusi. Sisa $3 x + 26$; hasil $8\left(3 x + 26\right)$. Cek seluruh suku dengan distribusi.
28. $39$ membagi setiap kontribusi. Sisa $2 a + 1$; hasil $39\left(2 a + 1\right)$. Cek seluruh suku dengan distribusi.
29. $m$ membagi setiap kontribusi. Sisa $a^{3} - 5$; hasil $m\left(a^{3} - 5\right)$. Cek seluruh suku dengan distribusi.
30. $6$ membagi setiap kontribusi. Sisa $4 y^{3} - 7 y + 9$; hasil $6\left(4 y^{3} - 7 y + 9\right)$. Cek seluruh suku dengan distribusi.
31. $11 x^{2} y^{3}$ membagi setiap kontribusi. Sisa $3 x^{2} - 4 y + 7$; hasil $11 x^{2} y^{3}\left(3 x^{2} - 4 y + 7\right)$. Cek seluruh suku dengan distribusi.
32. $- 7 p^{2} q$ membagi setiap kontribusi. Sisa $4 p^{3} - 5 q + 2$; hasil $- 7 p^{2} q\left(4 p^{3} - 5 q + 2\right)$. Cek seluruh suku dengan distribusi.
33. $3 a b c$ membagi setiap kontribusi. Sisa $2 a^{3} + b^{4} - 5 c$; hasil $3 a b c\left(2 a^{3} + b^{4} - 5 c\right)$. Cek seluruh suku dengan distribusi.
34. $r + 7$ membagi setiap kontribusi. Sisa $r^{2} \left(r + 7\right)^{2} - 5 r \left(r + 7\right) + 1$; hasil $\left(r + 7\right)\left(r^{2} \left(r + 7\right)^{2} - 5 r \left(r + 7\right) + 1\right)$. Cek seluruh suku dengan distribusi.
35. $A$ membagi setiap kontribusi. Sisa $p + q + r$; hasil $A\left(p + q + r\right)$. Cek seluruh suku dengan distribusi.
36. $13 - 4 x$ membagi setiap kontribusi. Sisa $6 x + 43$; hasil $\left(13 - 4 x\right)\left(6 x + 43\right)$. Cek seluruh suku dengan distribusi.
37. $5(a-3)$ adalah faktor bersama; sisa $3x-7y+2$. Hasil $5(a-3)(3x-7y+2)$.
38. Kelompokkan pengali $7 a$ dan $2$. Bentuk terkelompok $\left[\left(7 a\right)\left(x + y\right)+\left(2\right)\left(x + y\right)\right]$; tarik kelompok berulang. Hasil $\left(7 a + 2\right) \left(x + y\right)$.
39. Kelompokkan pengali $x$ dan $-8$. Bentuk terkelompok $\left[\left(x\right)\left(y + 5\right)+\left(-8\right)\left(y + 5\right)\right]$; tarik kelompok berulang. Hasil $\left(x - 8\right) \left(y + 5\right)$.
40. Kelompokkan pengali $a$ dan $c$. Bentuk terkelompok $\left[\left(a\right)\left(a - 11\right)+\left(c\right)\left(a - 11\right)\right]$; tarik kelompok berulang. Hasil $\left(a - 11\right) \left(a + c\right)$.
41. Kelompokkan pengali $m$ dan $p$. Bentuk terkelompok $\left[\left(m\right)\left(m + 7\right)+\left(p\right)\left(m + 7\right)\right]$; tarik kelompok berulang. Hasil $\left(m + 7\right) \left(m + p\right)$.
42. Kelompokkan pengali $r$ dan $-4$. Bentuk terkelompok $\left[\left(r\right)\left(r + s\right)+\left(-4\right)\left(r + s\right)\right]$; tarik kelompok berulang. Hasil $\left(r - 4\right) \left(r + s\right)$.
43. Kelompokkan pengali $3 a$ dan $- 5 b$. Bentuk terkelompok $\left[\left(3 a\right)\left(x^{2} + y^{3}\right)+\left(- 5 b\right)\left(x^{2} + y^{3}\right)\right]$; tarik kelompok berulang. Hasil $\left(3 a - 5 b\right) \left(x^{2} + y^{3}\right)$.
44. Kelompokkan pengali $2 x$ dan $- 3 y$. Bentuk terkelompok $7 x\left[\left(2 x\right)\left(4 a + 5 b\right)+\left(- 3 y\right)\left(4 a + 5 b\right)\right]$; tarik kelompok berulang. Hasil $7 x \left(4 a + 5 b\right) \left(2 x - 3 y\right)$.
45. Kelompokkan pengali $5 p^{2}$ dan $- 3 q^{3}$. Bentuk terkelompok $\left[\left(5 p^{2}\right)\left(7 m + n\right)+\left(- 3 q^{3}\right)\left(7 m + n\right)\right]$; tarik kelompok berulang. Hasil $\left(7 m + n\right) \left(5 p^{2} - 3 q^{3}\right)$.
46. Kelompokkan pengali $x^{2}$ dan $4 y$. Bentuk terkelompok $\left[\left(x^{2}\right)\left(3 z - 8\right)+\left(4 y\right)\left(3 z - 8\right)\right]$; tarik kelompok berulang. Hasil $\left(x^{2} + 4 y\right) \left(3 z - 8\right)$.
47. Kelompokkan pengali $4 a b$ dan $- 3 c$. Bentuk terkelompok $\left[\left(4 a b\right)\left(7 x^{3} + 2 y^{2}\right)+\left(- 3 c\right)\left(7 x^{3} + 2 y^{2}\right)\right]$; tarik kelompok berulang. Hasil $\left(7 x^{3} + 2 y^{2}\right) \left(4 a b - 3 c\right)$.
48. Kelompokkan pengali $3 m$ dan $- 5 n$. Bentuk terkelompok $\left[\left(3 m\right)\left(p + q - 1\right)+\left(- 5 n\right)\left(p + q - 1\right)\right]$; tarik kelompok berulang. Hasil $\left(3 m - 5 n\right) \left(p + q - 1\right)$.
49. Kelompokkan pengali $2 u$ dan $-7$. Bentuk terkelompok $\left[\left(2 u\right)\left(2 v + 2\right)+\left(-7\right)\left(2 v + 2\right)\right]$; tarik kelompok berulang. Hasil $2 \left(2 u - 7\right) \left(v + 1\right)$.
50. Kelompokkan pengali $3 a$ dan $-4$. Bentuk terkelompok $\left[\left(3 a\right)\left(3 x + 2\right)+\left(-4\right)\left(3 x + 2\right)\right]$; tarik kelompok berulang. Hasil $\left(3 a - 4\right) \left(3 x + 2\right)$.
51. Selisih dua kuadrat: Basis m dan 13. Hasil $\left(m - 13\right)\left(m + 13\right)$.
52. Selisih dua kuadrat: Basis r dan 17. Hasil $\left(r - 17\right)\left(r + 17\right)$.
53. Kuadrat sempurna: Tengah 18a. Hasil $\left(a + 9\right)\left(a + 9\right)$.
54. Kuadrat sempurna: Tengah −14c. Hasil $\left(c - 7\right)\left(c - 7\right)$.
55. Monik: Jumlah 8, produk −33. Hasil $\left(y + 11\right)\left(y - 3\right)$.
56. Monik: Jumlah −19, produk 78. Hasil $\left(x - 6\right)\left(x - 13\right)$.
57. Monik: Jumlah 17, produk 60. Hasil $\left(p + 5\right)\left(p + 12\right)$.
58. Monik: Jumlah −3, produk −28. Hasil $\left(s - 7\right)\left(s + 4\right)$.
59. Kuadrat sempurna: Tengah −22n. Hasil $\left(n - 11\right)\left(n - 11\right)$.
60. Monik: Jumlah 19, produk 48. Hasil $\left(b + 3\right)\left(b + 16\right)$.
61. Nonmonik: Silang 20+21=41, ujung 15 dan 28. Hasil $\left(5 x + 7\right)\left(3 x + 4\right)$.
62. Nonmonik: Silang 35−12=23. Hasil $\left(7 a - 4\right)\left(3 a + 5\right)$.
63. Nonmonik: Silang −56−6=−62. Hasil $\left(8 x - 3\right)\left(2 x - 7\right)$.
64. Nonmonik: Silang −27+20=−7. Hasil $\left(9 y + 5\right)\left(4 y - 3\right)$.
65. Nonmonik: Silang 77−10=67. Hasil $\left(11 m - 2\right)\left(5 m + 7\right)$.
66. Nonmonik dua peubah: Silang −8+21=13. Hasil $\left(4 x + 7 y\right)\left(3 x - 2 y\right)$.
67. Nonmonik dua peubah: Silang −14−15=−29. Hasil $\left(7 a - 3 b\right)\left(5 a - 2 b\right)$.
68. GCF lalu monik: Sisa jumlah 5, produk −36. Hasil $6\left(x - 4\right)\left(x + 9\right)$.
69. GCF bertanda: Sisa jumlah −14, produk 45. Hasil $-7\left(y - 5\right)\left(y - 9\right)$.
70. GCF dan monik: Sisa jumlah −5, produk −66. Hasil $5 u\left(u + 6\right)\left(u - 11\right)$.
71. GCF tinggi/nonmonik: Silang 8−63=−55. Hasil $3 y^{3}\left(2 y - 9\right)\left(7 y + 4\right)$.
72. GCF/kuadrat sempurna: Tengah −18x. Hasil $7 x^{2}\left(x - 9\right)\left(x - 9\right)$.
73. Kuadrat sempurna: Tengah −40xy. Hasil $\left(5 x - 4 y\right)\left(5 x - 4 y\right)$.
74. Kuadrat sempurna tinggi: Tengah 198b². Hasil $\left(11 b^{2} + 9\right)\left(11 b^{2} + 9\right)$.
75. Kuadrat sempurna banyak peubah: Dua kali produk basis adalah 14p³q⁵r²s⁴. Hasil $\left(p^{3} q^{5} + 7 r^{2} s^{4}\right)\left(p^{3} q^{5} + 7 r^{2} s^{4}\right)$.
76. Monik substitusi: Jumlah −7, produk −18 dalam basis a² dan b. Hasil $\left(a^{2} - 9 b\right)\left(a^{2} + 2 b\right)$.
77. Selisih dua kuadrat: Basis monomial eksponen tinggi, semua pangkat ujung genap. Hasil $\left(13 a^{5} b^{7} c^{4} - 6 x^{9} y^{8}\right)\left(13 a^{5} b^{7} c^{4} + 6 x^{9} y^{8}\right)$.
78. Rasional/nonmonik: Bersihkan penyebut dua, hasil silang −13. Hasil $\frac{1}{2}\left(8 a - 1\right)\left(5 a - 1\right)$.
79. GCF/substitusi: Silang −21+8=−13 dalam basis p² dan q. Hasil $7\left(3 p^{2} + 4 q\right)\left(2 p^{2} - 7 q\right)$.
80. Selisih berulang: Dua putaran selisih kuadrat; jumlah tidak dipecah oleh pola yang sama. Hasil $\left(m^{2} + n^{2}\right)\left(m - n\right) \left(m + n\right)$.
81. GCF/selisih kuadrat: Basis x² dan 11; lanjut bila kelas lain memperbolehkan. Hasil $4 x^{3}\left(x^{2} - 11\right)\left(x^{2} + 11\right)$.
82. Monik dua peubah: Jumlah 9, produk 14. Hasil $\left(x + 2 y\right)\left(x + 7 y\right)$.
83. GCF/nonmonik: Silang 21−10=11. Hasil $3 a^{2} b\left(3 a - 5\right)\left(2 a + 7\right)$.
84. Kuadrat sempurna: Tengah 12ab. Hasil $\left(3 a + 2 b\right)\left(3 a + 2 b\right)$.
85. Selisih kuadrat: Basis 5x² dan 7. Hasil $\left(5 x^{2} - 7\right)\left(5 x^{2} + 7\right)$.
86. Monik: Jumlah −14 produk −72. Hasil $\left(x + 4\right)\left(x - 18\right)$.
87. GCF $1$; produk $ac=3$ menghasilkan jumlah yang mungkin $\{-4,4\}$; bukan 2. Tidak ada pasangan integer dalam pola ini; jangan menyimpulkan semua substitusi tak teruraikan.
88. GCF $1$; produk $ac=-11$ menghasilkan jumlah yang mungkin $\{-10,10\}$; bukan 6. Tidak ada pasangan integer dalam pola ini; jangan menyimpulkan semua substitusi tak teruraikan.
89. GCF $7$; produk $ac=57$ menghasilkan jumlah yang mungkin $\{-58,-22,22,58\}$; bukan 7. Tidak ada pasangan integer dalam pola ini; jangan menyimpulkan semua substitusi tak teruraikan.
90. GCF $3$; produk $ac=88$ menghasilkan jumlah yang mungkin $\{-89,-46,-26,-19,19,26,46,89\}$; bukan -3. Tidak ada pasangan integer dalam pola ini; jangan menyimpulkan semua substitusi tak teruraikan.
91. GCF $1$; produk $ac=25$ menghasilkan jumlah yang mungkin $\{-26,-10,10,26\}$; bukan 18. Tidak ada pasangan integer dalam pola ini; jangan menyimpulkan semua substitusi tak teruraikan.
92. GCF $5 x^{2}$; produk $ac=27$ menghasilkan jumlah yang mungkin $\{-28,-12,12,28\}$; bukan 7. Tidak ada pasangan integer dalam pola ini; jangan menyimpulkan semua substitusi tak teruraikan.
93. $-4x^5y^{n-7}$; supaya semua pangkat kedua faktor dan produk nonnegatif, $n\ge7$. Uji: $7(-4)=-28$, pangkat $x=(n+2)+5=n+7$, $y=(2n+3)+(n-7)=3n-4$. Jika mencoba $n<7$, hasil bagi mungkin rasional dengan domain terbatas, bukan polinomial.
94. $-15a^{n+7}b^{2n-8}c^{3n+7}$, dengan $n\ge4$ (pangkat paling ketat $2n-8\ge0$; pangkat faktor $2n-3\ge0$ juga terpenuhi). Uji koefisien dan jumlah semua pangkat.
95. $-4x^{n+1}(a-2b)^{7-n}$. Faktor diketahui memerlukan $2n-1\ge0$, jadi $n\ge1$; sisa kelompok memerlukan $n\le7$. Rentang $1\le n\le7$.
96. $3$. Semua pangkat tersisa 0; sebagai ekspresi formal hasil sah pada akar kedua kelompok walaupun hasil bagi numerik di sana tidak terdefinisi.
97. $\frac7{19}a^3-\frac{13}{19}a^2$. Dalam integer 19 tidak membagi kedua koefisien. Dalam rasional ia konstanta nonnol yang sah.
98. $3a^2b^2(c+4)^2-5a(c+4)$. Kalikan kedua suku dengan faktor yang diberikan, sehingga tanda dan eksponen asal kembali.
99. $6[3(x-2)+2]=6(3x-4)$. Sisa koefisien 3 dan −4 mempunyai FPB 1.
100. $(r-5)^2[r^2(r-5)^2-4r(r-5)+1]$. Faktor kelompok berulang berpangkat minimum 2. Jika basis $A=r(r-5)$, sisa $A^2-4A+1$ tidak memiliki pasangan integer dalam bentuk monik tersebut.
101. $(9-2x)[x+4+5(2x-3)]=(9-2x)(11x-11)=11(9-2x)(x-1)$. Ekstraksi 11 menyelesaikan faktor monomial numerik.
102. $(a-5)[(3x+8)+(2x-7)]=(a-5)(5x+1)$. Cara lain mengelompokkan semua pengali a dan −5 memberi hasil sama.
103. $2ab-15b-10a$ setelah gabungkan $ab$; tiga suku. Metode dua pasang dari keempat suku tidak boleh diterapkan tanpa memperhatikan suku sejenis. Tidak ada GCF nonunit. Tidak diklaim sebagai bukti tak teruraikan umum.
104. $p^2q(30r-7pqr+21pq)$. Sisa tiga suku setelah penggabungan; dua pasang standar tidak langsung sesuai. Jangan berpura-pura empat suku berbeda bila dua suku sejenis.
105. (12)(34): sisa $3x+5$ vs $7y+11$; (13)(24): $3x^3+7y$ vs $5x^2+11$; (14)(23): $3x^3+11$ vs $5x^2+7y$. Tidak ada sisa identik, jadi metode dua pasangan gagal.
106. $b(21a^2b-5a-8)$. Dalam ekspresi awal suku terakhir melibatkan b, bukan konstanta scalar; pola calon tidak sesuai, dan pada sisa tidak ada pola $A^2+bAB+cB^2$ dengan koefisien angka yang langsung tampak. Kesimpulan terbatas pada ekstraksi/pola ini.
107. Kali 8: $3u^2-11u+4$; produk AC 12, jumlah pasangan integer ±13, ±8, ±7, bukan −11. Jadi sisa ini tidak memiliki faktor linear rasional. GCF rasional $1/8$ tetap dikeluarkan. Jangan memaksa dua faktor meski koefisien pecahan.
108. $(3u^2-7u+4)/8=(3u-4)(u-1)/8$. Cek silang −3−4=−7 dan konstanta 4.
109. Misalnya $(5x^2)(6x^2y^3)$ dan $(3xy)(10x^3y^2)$ sama-sama menghasilkan produk tersebut. Faktor lain berbeda karena faktor awal berbeda. Informasi faktor pertama harus diberikan untuk pertanyaan hasil bagi yang unik.

## 8. Evaluasi penguasaan (21 soal)

Jangan membaca pembahasan. Materi 1–4: faktor diketahui, GCF dan pengelompokan; 5–14: bentuk khusus dan trinomial; 15–21: indeks, ketidakunikan, faktor kelompok, kegagalan, pembagi collect–discard, faktor lengkap dan klaim real.

Soal 15 memberi faktor awal eksplisit untuk menguji indeks simbolik; soal 16 sengaja menguji mengapa faktor tidak unik bila informasi awal kurang. Target minimal 18/21, namun jawaban 15, 16, 18, 19 dan 21 wajib benar sebelum melanjutkan unit berikutnya. Hitung dengan langkah konsisten, bukan hanya menebak produk.

1. Diketahui produk $35 a^{4} - 30 a^{2} + 55 a$ dan faktor $5 a$. Cari faktor lain.
2. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $- 36 b x^{2} y^{5} + 45 b x^{2} y^{4} - 27 x^{2} y^{3}$.
3. Keluarkan faktor bersama yang dimaksud, gunakan bentuk baku jika perlu: $3 a p - 21 a + 5 c p - 35 c$.
4. Gunakan pengelompokan (setelah GCF bila ada): $72 x^{2} y^{3} + 120 x^{2} y^{2} z - 126 x y^{2} - 210 x y z$.
5. Faktorkan jika mungkin, pilih metode: $63 a^{2} - 175 c^{2}$.
6. Faktorkan jika mungkin, pilih metode: $u^{4} - v^{4}$.
7. Faktorkan jika mungkin, pilih metode: $b^{2} - 22 b + 121$.
8. Faktorkan jika mungkin, pilih metode: $25 y^{2} + 70 y + 49$.
9. Faktorkan jika mungkin, pilih metode: $p^{2} - 5 p - 36$.
10. Faktorkan jika mungkin, pilih metode: $3 x^{7} - 39 x^{5} + 108 x^{3}$.
11. Faktorkan jika mungkin, pilih metode: $21 x^{2} + 23 x - 20$.
12. Faktorkan jika mungkin, pilih metode: $\frac{35 a^{2}}{3} + 6 a - \frac{8}{3}$.
13. Uji faktor integer setelah GCF: $x^{2} + 4 x - 11$.
14. Uji faktor integer setelah GCF: $35 a^{2} + 20 a b + 25 b^{2}$.
15. Produk $35x^{n+8}y^{3n-1}$ dan faktor $-7x^{n+3}y^{n+4}$. Cari faktor lain serta nilai n integer minimum agar polinomial.
16. Produk $8(a-3)^4$ tanpa faktor pertama disebut. Apakah faktor lain unik? Jelaskan.
17. Faktorkan $(p+5)^3u-6v(p+5)^2$.
18. Periksa $2x^3+5x^2+7y+13$ melalui tiga pemasangan. Apakah kegagalan metode merupakan bukti tidak mempunyai faktor apa pun?
19. Pada $Q=6x^2+9x+3$ jelaskan mengapa collect–discard tidak boleh melepaskan semua faktor luar tanpa GCF awal.
20. Faktorkan lengkap menurut pola yang dipelajari $5x^2(x^4-16)$.
21. Sebuah calon solusi menganggap $x^4+4$ tidak bisa terurai dalam real karena jumlah dua kuadrat. Tunjukkan pembantah.

## 9. Pembahasan evaluasi

Buka sesudah menyelesaikan seluruh tes.

1. Sisa $7 a^{3} - 6 a + 11$. Dengan koefisien dan pangkat atau distribusi balik, perkalian $\left(5 a\right)\left(7 a^{3} - 6 a + 11\right)$ menghasilkan produk yang diberikan. Identitas formal tetap sah pada akar faktor; hasil bagi numerik hanya bila faktor tak nol.
2. $- 9 x^{2} y^{3}$ membagi setiap kontribusi. Sisa $4 b y^{2} - 5 b y + 3$; hasil $- 9 x^{2} y^{3}\left(4 b y^{2} - 5 b y + 3\right)$. Cek seluruh suku dengan distribusi.
3. $p - 7$ membagi setiap kontribusi. Sisa $3 a + 5 c$; hasil $\left(p - 7\right)\left(3 a + 5 c\right)$. Cek seluruh suku dengan distribusi.
4. Kelompokkan pengali $4 x y$ dan $-7$. Bentuk terkelompok $6 x y\left[\left(4 x y\right)\left(3 y + 5 z\right)+\left(-7\right)\left(3 y + 5 z\right)\right]$; tarik kelompok berulang. Hasil $6 x y \left(3 y + 5 z\right) \left(4 x y - 7\right)$.
5. GCF/selisih: Sisa basis 3a dan 5c. Hasil $7\left(3 a + 5 c\right)\left(3 a - 5 c\right)$.
6. Selisih berulang: Pecah selisih dua kali. Hasil $\left(u^{2} + v^{2}\right)\left(u - v\right) \left(u + v\right)$.
7. Kuadrat sempurna: Tengah −22b. Hasil $\left(b - 11\right)\left(b - 11\right)$.
8. Kuadrat sempurna: Tengah 70y. Hasil $\left(5 y + 7\right)\left(5 y + 7\right)$.
9. Monik: Jumlah −5, produk −36. Hasil $\left(p - 9\right)\left(p + 4\right)$.
10. Monik substitusi: Dalam x², jumlah −13, produk 36. Kedua faktor dapat diurai lagi: hasil lengkap $3x^3(x-2)(x+2)(x-3)(x+3)$. Hasil $3 x^{3}\left(x^{2} - 4\right)\left(x^{2} - 9\right)$.
11. Nonmonik: Silang 35−12=23. Hasil $\left(7 x - 4\right)\left(3 x + 5\right)$.
12. Rasional/nonmonik: Bersihkan penyebut; silang 28−10=18. Hasil $\frac{1}{3}\left(7 a - 2\right)\left(5 a + 4\right)$.
13. GCF $1$; produk $ac=-11$ menghasilkan jumlah yang mungkin $\{-10,10\}$; bukan 4. Tidak ada pasangan integer dalam pola ini; jangan menyimpulkan semua substitusi tak teruraikan.
14. GCF $5$; produk $ac=35$ menghasilkan jumlah yang mungkin $\{-36,-12,12,36\}$; bukan 4. Tidak ada pasangan integer dalam pola ini; jangan menyimpulkan semua substitusi tak teruraikan.
15. $-5x^5y^{2n-5}$; n minimal 3 karena $2n-5\ge0$, pangkat lain juga nonnegatif. Cek koefisien dan jumlah pangkat.
16. Tidak. Misalnya $2(a-3)$ dan $4(a-3)^3$ atau $4(a-3)^2$ dan $2(a-3)^2$ memberikan produk sama. Faktor pertama diperlukan agar faktor lain unik dalam polinomial.
17. $(p+5)^2[u(p+5)-6v]$. Pangkat kelompok bersama minimum 2.
18. 12/34: $2x+5$ vs $7y+13$; 13/24: $2x^3+7y$ vs $5x^2+13$; 14/23: $2x^3+13$ vs $5x^2+7y$. Semua gagal, namun hanya menolak pola dua pasangan.
19. $ac=18$; pasangan 6 dan 3. $(6x+6)(6x+3)=6(x+1)\cdot3(2x+1)=6Q$. Bagi dengan 6; $Q=3(x+1)(2x+1)$, bukan hanya dua binomial tanpa 3.
20. $5x^2(x^2+4)(x^2-4)=5x^2(x^2+4)(x+2)(x-2)$. Jumlah $x^2+4$ tidak mempunyai faktor linear real.
21. $x^4+4=(x^2+2x+2)(x^2-2x+2)$. Distribusi memverifikasi; pernyataan untuk dua peubah bebas tidak otomatis diwariskan oleh substitusi.

## 10. Remediasi, penutup E6, dan tahap selanjutnya

Tentukan jenis kekeliruan terlebih dahulu:

| Jika gagal | Ulangi | Bukti siap |
|---|---|---|
| Faktor hilang, pangkat, tanda atau syarat domain | 3.2 A dan soal simbolik E6 | Tulis hasil kali balik; nyatakan syarat indeks |
| GCF bukan maksimal atau faktor luar hilang | 3.2 B | Gabung suku sejenis; tabel FPB dan pangkat minimum |
| Dua kelompok tidak cocok | 3.2 B | Uji tiga pemasangan dan alasan kegagalan |
| Selisih/kuadrat tertukar atau suku tengah salah | 3.2 C | Tulis basis lalu ekspansi identitas |
| Pasangan jumlah/produk salah | 3.2 D | Daftar pembagi, tanda dan batas kelas |
| Pengali collect–discard salah | 3.2 E | Tulis produk sementara aQ lalu pembagian a |
| Menyamakan tidak cocok dengan tak teruraikan | 3.2 C–E | Sebut kelas, bentuk, noncontoh dan bukti |

Setelah meninjau, buat satu variasi baru bagi masing-masing kategori gagal dan kerjakan tanpa kunci. Pengertian yang dapat ditransfer jauh lebih berharga daripada hafalan daftar pasangan. Gerbang penguasaan tidak mengklaim pembaca telah lulus; hasil belajar nyata diperoleh dari pekerjaan dan pemeriksaan pembaca sendiri.

**Jejak cakupan paket:** R2 §6.1 seluruh tujuh sasaran, §6.9 seluruh kelompok ringkasan dan identitas termasuk GCF, pengelompokan, produk khusus, aturan faktorisasi dan metode silang, §6.10 seluruh 75 kategori latihan (20+11+9+35), §6.11 keluarga 13 soal dengan satu instruksi faktor tidak lengkap dibahas sebagai ketidakunikan, S6 seluruh 265 label dan jawaban sumber (37 suplementasi, 13 ujian) diperiksa terhadap struktur materi dan anomali sumber.

Latihan 109, evaluasi 21, seluruh 130 pembahasan terpisah. 119 cek simbolik eksak dengan koefisien Fraction, perkalian vektor pangkat dan ekspansi SymPy; 357 substitusi eksak, 8 cek enumerasi/kegagalan, 17 identitas manual serta 19 instansiasi indeks simbolik. Jawaban konsep dan batas domain diperiksa tersendiri; sumber tidak direplikasi.

Dengan audit E6, semua seksi §6.1–6.11 dan S6 Bab 6 R2 kini mempunyai naskah, latihan dan bukti cakupan. Ini menyelesaikan unit faktorisasi sesuai sumber tersebut; bukan klaim bahwa semua teori faktor polinomial atau seluruh Basic Math telah tuntas. Berikutnya ikuti peta Basic Math Bab 3.3: akar utama dan radikal, operasi, bentuk ekuivalen dan rasionalisasi (R2 §§9.2–9.6 serta R1 Bab 3 §§2–3), kemudian persamaan akar pada 3.4 sesuai peta; jangan melompati gerbang Basic Math.

