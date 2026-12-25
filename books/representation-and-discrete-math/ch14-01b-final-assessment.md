# Bab 14.1 B — Evaluasi akhir domain

## RDI14.04 — Evaluasi akhir Representation of Information & Discrete Mathematics

Evaluasi ini menguji apakah kamu dapat berpindah dari pola bit ke nilai, dari nilai ke struktur, lalu dari struktur ke penalaran peluang. Tujuannya bukan mengenali istilah tanpa bisa menggunakan definisinya.

Kerjakan dalam dua tahap. Pertama, jawab soal 1–70 tanpa melihat pembahasan. Masing-masing kelompok berisi lima soal dari satu bab. Kedua, selesaikan empat kasus integrasi. Tuliskan asumsi, satuan, lebar representasi, dan alasan pemilihan metode apabila relevan.

Tidak perlu compiler, kalkulator khusus, atau pengetahuan bahasa C. Jika nilai eksak berbentuk pecahan, akar, perpangkatan atau deret sederhana, jawaban eksak sudah memadai.

## Bagian I — Soal singkat

### Bab 1 — Bit, basis dan representasi

**1.** Berapa banyak pola berbeda pada word 11 bit? Berapa bit minimum untuk memberi kode berbeda bagi 1300 objek?

**2.** Konversikan bilangan biner 11010101 ke desimal dan heksadesimal.

**3.** Konversikan 173 desimal ke basis 5 dengan pembagian Euclid berulang.

**4.** Tentukan nilai numeral $243_5$ menggunakan skema Horner.

**5.** Satu objek memiliki kode 19 bit. Jika kode disimpan utuh dalam byte 8-bit, berapa byte minimum dan berapa bit kapasitas tambahan? Apakah bit tambahan selalu menambah jumlah objek yang sah pada spesifikasi awal?

### Bab 2 — Integer mesin dan modulo

**6.** Berikan rentang unsigned dan signed two's complement untuk word 10 bit.

**7.** Enkode nilai −37 pada signed two's complement 8 bit. Tulis word unsigned desimal dan heksadesimal.

**8.** Dekode pola 10011110 sebagai unsigned 8 bit dan signed two's complement 8 bit.

**9.** Jika dua word signed 8 bit mewakili 100 dan 50, hitung hasil matematis penjumlahan, word hasil modulo 256, dan interpretasi signed. Identifikasi overflow.

**10.** Tentukan sisa Euclid dari −23 modulo 7 dan buktikan bahwa 19+37 kongruen dengan 0 modulo 7. Jelaskan mengapa kongruensi tidak berarti kesamaan integer.

### Bab 3 — Fixed-point dan floating-point

**11.** Skala fixed-point signed 12 bit adalah 1/16. Berikan rentang nilai representabel dan langkah antar nilai.

**12.** Dengan skala soal 11 dan pembulatan nearest-even, konversi x=1.65625. Cari q dan nilai representabel.

**13.** Pada signed 12 bit berskala 1/16, hitung hasil saturasi dari penjumlahan q=1700 dan q=600. Bandingkan hasil wrap dan hasil matematis.

**14.** Nilai 13/8 ditulis dalam biner ternormalisasi berbentuk $1.f\times2^e$. Tulis bentuk tersebut. Apakah nilai ini bisa disimpan secara eksak pada format biner dengan presisi signifikan 4 bit?

**15.** Sebuah floating-point biner mainan memiliki empat bit signifikan termasuk bit awal 1, rentang eksponen cukup, dan rounding nearest-even. Bulatkan $1.0011_2$ ke format. Jelaskan tie dan bit genap. Sebutkan mengapa model ini tidak menyatakan seluruh aturan IEEE 754.

### Bab 4 — Teks, Unicode dan byte encoding

**16.** Jelaskan perbedaan byte, code point, Unicode scalar value dan grapheme cluster melalui satu contoh: huruf "é" bisa ditulis sebagai U+00E9 atau U+0065 diikuti U+0301.

**17.** Hitung jumlah byte UTF-8 dari urutan scalar U+0042, U+00E9, U+1F600.

**18.** Apakah byte C0 AF merupakan UTF-8 valid? Mengapa?

**19.** Sebuah scalar suplementer U+1F600 dienkode sebagai pasangan surrogate UTF-16 D83D DE00. Berapa code unit dan byte pada UTF-16LE? Tulis urutan byte heksadesimal.

**20.** Enkode byte desimal 77,97 dalam Base64 standar dengan padding (alfabet A–Z, a–z, 0–9, +, /). Apakah Base64 menyembunyikan data secara kriptografis?

### Bab 5 — Boolean, mesin keadaan dan batas

**21.** Buat tabel kebenaran $(A\land B)\lor(\neg A\land C)$ untuk empat kombinasi A,B dengan C=1. Jelaskan fungsi pemilihnya.

**22.** Buktikan dengan hukum De Morgan bahwa $\neg(A\lor B)\land C$ sama dengan $\neg A\land\neg B\land C$.

**23.** Rancang automaton deterministik yang menerima tepat rangkaian bit dengan jumlah 1 genap (termasuk kosong). Nyatakan keadaan awal, keadaan menerima, dan transisi untuk 0 serta 1.

**24.** Pada mesin soal 23, lacak input 10111. Apakah diterima? Jelaskan invariant state.

**25.** Mesin deterministik mempunyai 3 bit keadaan internal dan tidak memiliki penyimpanan lain. Berapa banyak keadaan internal maksimum? Mengapa fakta ini membatasi kemampuannya menyimpan nilai integer yang terus tumbuh tanpa batas?

### Bab 6 — Pencacahan kombinatorial

**26.** Enam label berbeda ditempatkan pada tiga posisi berurutan tanpa pengulangan. Berapa susunan?

**27.** Dari sembilan objek, pilih empat tanpa urutan. Berapa pilihan?

**28.** Berapa solusi integer nonnegatif $x_1+x_2+x_3=7$?

**29.** Berapa banyak susunan huruf berbeda dari kata "MAMA"?

**30.** Dalam himpunan 50 objek, 20 berada di A, 18 di B dan 8 di keduanya. Berapa banyak di luar A∪B? Jelaskan pengurangan duplikasi.

### Bab 7 — Deret pembangkit dan rekurensi

**31.** Untuk deret formal $F(z)=1+2z+3z^2+\cdots$, tentukan koefisien $[z^2]F(z)$. Apakah kita harus mengevaluasi konvergensi numerik untuk membaca koefisien formal?

**32.** Cari koefisien $[z^4](1+z+z^2)^3$. Tafsirkan sebagai banyak triple bilangan 0,1,2 dengan jumlah 4.

**33.** Rekurensi $a_0=2,a_{n+1}=3a_n+1$. Hitung $a_1,a_2,a_3$.

**34.** Jika $a_0=0,a_1=1$ dan $a_{n+2}=a_{n+1}+a_n$, cari $a_2,a_3,a_4,a_5$. Mengapa dua kondisi awal diperlukan?

**35.** Untuk $a_n=2^n$, tulis deret pembangkit formal $A(z)$ sebagai pecahan rasional dan jelaskan dengan deret geometri.

### Bab 8 — Graf, poset dan ketergantungan

**36.** DAG mempunyai sisi A→C, B→C, C→D. Berikan satu urutan topologis dan jelaskan mengapa D tidak boleh mendahului C.

**37.** Pada 36, jika setiap tugas berdurasi satu dan tersedia prosesor tanpa batas, berapa waktu minimum untuk semua tugas? Berikan batas bawah dan jadwal yang mencapainya.

**38.** Pada poset pembagian $\{1,2,3,6\}$ dengan $a\preceq b$ jika a membagi b, berikan rantai maksimum dan antirantai terbesar beserta ukurannya.

**39.** Relasi pada integer didefinisikan oleh $a\sim b$ jika 4 membagi a−b. Tunjukkan tiga sifat relasi ekuivalen dan banyak kelas.

**40.** Graf berarah memiliki sisi A→B, B→A, B→C, C→D, D→C. Tentukan strongly connected components, lalu graf kondensasi antar komponen.

### Bab 9 — Fondasi peluang

**41.** Ruang sampel tiga hasil a,b,c bermassa 0.2,0.3,0.5. Hitung peluang $\{a,c\}$ dan komplemennya.

**42.** Sebuah cabang dipilih dengan peluang 1/4 dan memiliki dua daun seragam. Cabang lain dengan peluang 3/4 memiliki tiga daun seragam. Beri bobot seluruh daun.

**43.** Dua kartu diambil tanpa pengembalian dari empat label berbeda, tiga bertanda T. Cari peluang keduanya T.

**44.** Empat kode seragam independen dari 10 kode. Cari peluang setidaknya satu tabrakan.

**45.** Percobaan bit independen sukses dengan peluang 0.2 setiap kali. Buktikan bahwa peluang tidak pernah sukses nol, tanpa mengklaim batas deterministik waktu berhenti.

### Bab 10 — Peluang bersyarat dan independensi

**46.** $P(A)=0.4,P(B)=0.5,P(A\cap B)=0.1$. Cari $P(A\mid B)$, $P(B\mid A)$, dan uji independensi.

**47.** Tiga mode memiliki bobot 0.2,0.3,0.5 dan peluang alarm bersyarat 0.5,0.2,0.1. Cari total peluang alarm.

**48.** Prior kelas cacat 0.1; peluang alarm jika cacat 0.8, jika baik 0.2. Cari posterior cacat setelah alarm.

**49.** Dua kejadian bermassa 0.4 dan 0.6 saling lepas. Apakah independen? Jelaskan.

**50.** X,Y adalah bit independen adil dan Z=XOR(X,Y). Hitung peluang X=1,Z=1 dan peluang ketiga bit 1. Jelaskan perbedaan independensi pasangan dan bersama.

### Bab 11 — Variabel acak dan ekspektasi

**51.** X mempunyai nilai −1,2,3 dengan massa 0.2,0.5,0.3. Cari mean, CDF di 2, dan massa X²=9.

**52.** Untuk X binomial n=5,p=0.4, cari peluang tepat dua sukses.

**53.** Waktu tunggu geometrik dengan parameter 1/3. Cari ekspektasi jumlah percobaan termasuk sukses, dan peluang sukses pertama pada percobaan ketiga.

**54.** Enam indikator mempunyai peluang masing-masing 1/4. Cari ekspektasi jumlah, walaupun tidak independen.

**55.** Empat label seragam independen. Cari ekspektasi banyak pembacaan untuk mengumpulkan seluruh label.

### Bab 12 — Variansi dan konsentrasi

**56.** X nonnegatif dengan rata-rata 5. Berikan batas Markov untuk X≥25.

**57.** X bernilai 0,2,4 seragam. Cari mean dan variansi.

**58.** Mean X=10 dan simpangan baku 3. Beri batas Chebyshev untuk jarak minimal 6 dan Cantelli untuk X≥16.

**59.** Berapa ukuran sampel Bernoulli independen yang cukup menurut Chebyshev konservatif agar peluang galat ≥0.1 paling banyak 0.02?

**60.** Jika $S$ jumlah 200 indikator independen dengan p=0.1, tulis batas Chernoff untuk S≥40. Apakah formula membuktikan tingkat kesalahan perangkat fisik aktual?

### Bab 13 — Random walk

**61.** Jalan adil pada titik 0..7 mulai di 2. Cari peluang mencapai 7 sebelum 0.

**62.** Pada 61, cari mean waktu serap.

**63.** Jalan bias p=2/3, T=4, mulai 1. Cari peluang mencapai T sebelum 0.

**64.** Jalan adil tak berbatas dari i=1 menuju batas 0. Apa peluang akhirnya mencapai 0 dan apakah mean waktu berhenti berhingga?

**65.** Graf dua simpul dengan matriks transisi baris ((0.6,0.4),(0.2,0.8)). Cari distribusi stasioner.

### Bab 14 — Sintesis representasi

**66.** Dalam frame R1 dari Bab 14.1 A, label memiliki tiga byte. Berapa panjang total dan offset checksum?

**67.** Pada frame R1, q signed word 0xFE00. Cari q dan nilai berskala.

**68.** Prefix frame A7 01 00 00 00 02 00 00. Hitung checksum.

**69.** Dua delta byte independen uniform pada residu nonnol modulo 256. Berapa peluang checksum R1 gagal mendeteksi perubahan? Apa syarat yang membatasi klaim itu?

**70.** Jelaskan beda bukti $D(E(d))=d$ pada spesifikasi dengan pengujian bahwa suatu implementasi aktual mengikuti spesifikasi.

## Bagian II — Empat kasus integrasi

### Kasus A — Integer tetap, skala dan floating-point

Sebuah model nilai menggunakan word signed 12-bit dengan skala 1/32. Untuk input yang bukan kelipatan skala, konversi ke integer terdekat, ties-to-even, lalu tolak jika di luar rentang. Selain itu, kita bandingkan dengan floating-point biner mainan presisi 4 bit signifikan dan rentang eksponen cukup.

**A1.** Tentukan rentang integer q dan rentang nilai fisik v.

**A2.** Konversi x=−1.046875 ke fixed-point. Berikan kedua kandidat pada tie, pilih q sesuai aturan, dan cari nilai tersimpan.

**A3.** Enkode q dari A2 sebagai word unsigned 12-bit dalam heksadesimal tiga digit.

**A4.** Tambahkan q=1450 dan q=750. Tentukan hasil matematis, hasil wrap 12-bit signed, hasil saturasi dan hasil kontrak yang menolak overflow.

**A5.** Bulatkan nilai $1.1011_2$ ke floating-point mainan. Jelaskan mengapa galat fixed-point yang konstan dalam domain tidak sama dengan jarak antara bilangan floating-point di semua eksponen.

### Kasus B — Unicode dan framing yang dapat dibalik

Gunakan format R1 persis seperti Bab 14.1 A. Sebuah record memiliki ID 770, status 1, q=−640, dan label U+0041 diikuti U+00E9 (Aé).

**B1.** Tulis UTF-8 label dan panjang L. Jelaskan mengapa L bukan jumlah scalar.

**B2.** Tulis header 8 byte dan hitung nilai v.

**B3.** Hitung checksum dan tulis frame lengkap.

**B4.** Untuk label berikut, tentukan apakah diterima oleh domain R1 dan berikan alasan: C0 80; F0 9F 98 80; 41 F0 9F 98 80; ED A0 80.

**B5.** Buktikan checksum tidak selalu mendeteksi pertukaran byte. Berikan perubahan ID B3 yang tidak mengubah checksum, lalu jelaskan efeknya pada roundtrip dan interpretasi data.

### Kasus C — Graf tugas dan pencacahan susunan

Lima tugas A,B,C,D,E masing-masing berdurasi satu. Dependensi: A→C, B→C, B→D, C→E, D→E. Semua tugas berbeda. Eksekusi hanya boleh dimulai setelah seluruh pendahulu selesai.

**C1.** Beri dua urutan topologis berbeda.

**C2.** Hitung jumlah seluruh urutan topologis dengan pemisahan menurut tugas awal dan tugas kedua.

**C3.** Dengan prosesor tak terbatas, cari makespan minimum (waktu total penyelesaian). Buktikan melalui rantai dan jadwal.

**C4.** Dalam poset keterjangkauan tugas, beri antirantai terbesar dan buktikan lebar 2 dengan partisi menjadi dua rantai.

**C5.** Buktikan bahwa menambahkan sisi E→A membuat graf bukan DAG, lalu jelaskan mengapa tidak ada urutan topologis.

### Kasus D — Audit probabilitas checksum dan sampling

Dalam model tertentu, satu kandidat frame diuji dengan final byte uniform independen dari prefix. Jadi kandidat lolos checksum dengan peluang r. Akan tetapi, kita belum memastikan bahwa kandidat yang lolos checksum juga memenuhi semua field format.

**D1.** Tentukan r. Jika 20 kandidat independen, hitung ekspektasi jumlah yang lolos serta variansinya.

**D2.** Berikan formula eksak peluang setidaknya satu kandidat lolos dari 20 kandidat independen. Jika tidak diketahui independensi antar kandidat tetapi marginal tetap r, berikan batas gabungan.

**D3.** Dalam model berbeda, tepat satu byte pada frame sah diganti oleh byte lain. Berapa peluang checksum lolos? Jelaskan mengapa ini tidak bertentangan dengan D1.

**D4.** Untuk mengestimasi tingkat lolos aktual dengan indikator Bernoulli independen, berapa sampel cukup menurut Chebyshev konservatif untuk galat 0.025 dan peluang gagal paling banyak 0.05? Jelaskan arti cakupan prosedur.

**D5.** Suatu alat mencatat nol kandidat lolos pada 100 pengujian. Apakah itu membuktikan r aktual nol? Bedakan bukti matematika pada D1–D3 dari hasil pengamatan serta klaim performa atau integritas keamanan.

## Pembahasan Bagian I

### Bab 1

**1.** Ada $2^{11}=2048$ pola. Karena $2^{10}=1024\lt1300\leq2048$, minimum 11 bit.

**2.** Bobot posisi bernilai $128+64+16+4+1=213$. Kelompok empat bit 1101 dan 0101 membentuk D5 heksadesimal.

**3.** Pembagian: 173=5(34)+3, 34=5(6)+4, 6=5(1)+1, 1=5(0)+1. Baca sisa terbalik: $1143_5$.

**4.** $(2\cdot5+4)\cdot5+3=73$.

**5.** $\lceil19/8\rceil=3$ byte atau 24 bit. Ada lima bit penyimpanan tambahan. Jika spesifikasi menetapkannya nol, tidak ada nilai abstrak baru; representasi sah masih dibatasi kode 19-bit.

### Bab 2

**6.** Unsigned 0..1023; signed −512..511. Kedua interpretasi memiliki 1024 pola yang sama.

**7.** $256-37=219=0xDB$. Decoder signed memulihkan 219−256=−37.

**8.** Unsigned $128+16+8+4+2=158$. Signed 158−256=−98.

**9.** Jumlah matematis 150 di luar rentang signed −128..127. Word modulo 256 adalah 150 (0x96), dan interpretasi signed 150−256=−106. Terjadi overflow pada kontrak signed.

**10.** $-23=7(-4)+5$, sisa 5. $19+37=56=7\cdot8$, sehingga kongruen nol modulo 7. Integer 56 dan 0 berbeda; selisihnya kelipatan 7.

### Bab 3

**11.** q berada pada −2048..2047, jadi v dari −128 sampai $2047/16=127.9375$ dengan langkah 1/16.

**12.** $16x=26.5$, tepat di antara 26 dan 27. Pilih 26 karena genap; nilai $26/16=1.625$.

**13.** Jumlah mentah 2300 melampaui 2047. Saturasi 2047, nilai 127.9375. Wrap 2300−4096=−1796, nilai −112.25. Hasil matematis $2300/16=143.75$ tidak representabel.

**14.** $13/8=1.101_2\times2^0$. Empat bit signifikan (1,1,0,1) cukup; eksak.

**15.** Kandidat representabel terdekat adalah $1.001_2$ dan $1.010_2$. Input $1.0011_2$ tepat di tengah. Pilih $1.010_2$ karena bit signifikan terakhir 0 (genap). Model ini menyatakan presisi dan pembulatan saja, tidak seluruh format eksponen, subnormal, exception, NaN, infinity, dan aturan IEEE 754 lainnya.

### Bab 4

**16.** Byte adalah delapan bit dalam kasus ini. Code point adalah posisi integer dalam himpunan kode Unicode, sedangkan scalar value mengecualikan surrogate. U+00E9 satu scalar; U+0065 U+0301 dua scalar. Keduanya dapat menampilkan satu grapheme cluster "é". Bentuk pertama dua byte UTF-8; bentuk kedua tiga byte. Kesamaan tampilan tidak menyatakan kesamaan urutan byte.

**17.** U+0042 satu byte, U+00E9 dua byte, U+1F600 empat byte. Total tujuh byte.

**18.** Tidak. Byte C0 tidak dapat memulai urutan UTF-8 well-formed; C0 AF merupakan bentuk nonterpendek yang mencoba mengodekan U+002F. UTF-8 mensyaratkan representasi valid terpendek untuk nilai scalar.

**19.** Dua code unit 16-bit, empat byte. Little-endian menulis byte rendah dahulu pada tiap unit: 3D D8 00 DE.

**20.** Bit dua byte adalah 01001101 01100001. Gabung menjadi kelompok 010011,010110,000100 setelah dua bit nol padding internal; indeks 19,22,4 memberi T,W,E. Hasil TWE= dengan satu tanda padding. Base64 adalah encoding yang dapat dibalik tanpa kunci, bukan enkripsi.

### Bab 5

**21.** Dengan C=1, empat kombinasi A,B: 00→1,01→1,10→0,11→1. Ketika A=0, keluaran C; ketika A=1, keluaran B. Ini fungsi pemilih.

**22.** Hukum De Morgan memberi $\neg(A\lor B)=\neg A\land\neg B$. Gabungkan dengan C dan gunakan asosiativitas $\land$.

**23.** Dua keadaan G (genap) dan J (ganjil). Awal dan penerima G. Input 0 tidak mengubah keadaan. Input 1 menukar G dan J.

**24.** Jejak G→J→J→G→J→G. Diterima karena terdapat empat 1. Invariant: keadaan G tepat ketika jumlah 1 pada prefix yang sudah dibaca genap. Transisi mempertahankan invariant.

**25.** Paling banyak $2^3=8$ konfigurasi. Jika harus menyimpan setiap integer berbeda secara tepat, integer tak hingga banyak akan dipetakan ke keadaan yang sama menurut pigeonhole. Tidak semua nilai dapat dipertahankan tanpa penyimpanan lain atau perubahan model.

### Bab 6

**26.** $6\cdot5\cdot4=120$.

**27.** $\binom94=126$.

**28.** Stars-and-bars memberi $\binom{7+3-1}{3-1}=\binom92=36$.

**29.** $\frac{4!}{2!2!}=6$.

**30.** $\lvert A\cup B\rvert=20+18-8=30$, karena 8 anggota irisan dihitung dua kali dalam penjumlahan awal. Di luar gabungan ada 50−30=20.

### Bab 7

**31.** Koefisien $z^2$ adalah 3. Deret formal memperlakukan koefisien sebagai urutan aljabar; tidak perlu menetapkan nilai z numerik atau konvergensi untuk operasi koefisien hingga.

**32.** Triple yang mungkin adalah permutasi (0,2,2) tiga buah, dan permutasi (1,1,2) tiga buah. Total enam.

**33.** $a_1=3(2)+1=7$, $a_2=22$, $a_3=67$.

**34.** $a_2=1,a_3=2,a_4=3,a_5=5$. Rekurensi menggunakan dua nilai sebelumnya, sehingga dua kondisi awal menentukan urutan secara unik melalui induksi.

**35.** $A(z)=\sum_{n\geq0}2^nz^n=1/(1-2z)$ sebagai deret formal. Kalikan dengan 1−2z; seluruh koefisien derajat positif saling menghilangkan, konstanta tersisa 1. Jika ditafsirkan numerik, deret geometri konvergen untuk $\lvert2z\rvert\lt1$.

### Bab 8

**36.** A,B,C,D adalah satu urutan topologis. Sisi C→D mewajibkan C lebih dahulu dari D.

**37.** Rantai A→C→D panjang tiga tugas, sehingga butuh minimal tiga satuan waktu. Jalankan A,B bersamaan pada waktu 1, C pada waktu 2, D pada waktu 3. Batas tercapai.

**38.** Rantai maksimum 1,2,6 (atau 1,3,6), panjang tiga. Antirantai terbesar $\{2,3\}$, ukuran dua, sebab 2 tidak membagi 3 dan sebaliknya; 1 dan 6 dapat dibandingkan dengan semua anggota.

**39.** Refleksif karena 4 membagi 0. Simetris karena jika 4 membagi a−b maka membagi -(a−b). Transitif karena penjumlahan kelipatan 4 tetap kelipatan 4. Empat kelas unik ditentukan oleh sisa 0,1,2,3.

**40.** Komponen SCC $\{A,B\}$ dan $\{C,D\}$, masing-masing saling terjangkau. Kondensasi mempunyai satu sisi dari komponen AB ke CD; tidak ada jalan balik.

### Bab 9

**41.** Peluang $\{a,c\}$ adalah 0.7; komplemennya $\{b\}$ bermassa 0.3.

**42.** Dua daun pertama masing-masing $(1/4)/2=1/8$. Tiga daun kedua masing-masing $(3/4)/3=1/4$. Jumlah massa satu.

**43.** $(3/4)(2/3)=1/2$.

**44.** Peluang tidak tabrakan adalah $1(9/10)(8/10)(7/10)=0.504$. Komplemennya 0.496.

**45.** Peluang gagal dalam n uji pertama adalah $0.8^n$. Kejadian tidak pernah sukses terkandung di dalam masing-masing kejadian tersebut, sehingga massanya paling banyak $0.8^n$ untuk semua n dan karenanya nol. Ini bukan jaminan sukses sebelum suatu n tertentu.

### Bab 10

**46.** $P(A\mid B)=0.1/0.5=0.2$. $P(B\mid A)=0.1/0.4=0.25$. Hasil kali marginal 0.2, berbeda dari massa irisan 0.1; tidak independen.

**47.** $0.2(0.5)+0.3(0.2)+0.5(0.1)=0.21$.

**48.** Massa cacat dan alarm 0.08. Massa baik dan alarm 0.18. Posterior $0.08/0.26=4/13$.

**49.** Tidak independen; irisan nol, hasil kali marginal 0.24.

**50.** Untuk X=1,Z=1, tepat pasangan X=1,Y=0, massa 1/4. Ketiga bit 1 mustahil, tetapi hasil kali marginal 1/8. Kesetaraan semua pasangan tidak memastikan independensi keluarga bersama.

### Bab 11

**51.** Mean $-0.2+1+0.9=1.7$, CDF di 2 adalah 0.7. Massa X²=9 hanya berasal dari X=3, yaitu 0.3.

**52.** $\binom52(0.4)^2(0.6)^3=0.3456$.

**53.** E[T]=3, $P(T=3)=(2/3)^2(1/3)=4/27$.

**54.** $6(1/4)=3/2$. Linearitas berlaku tanpa independensi.

**55.** $4H_4=4(1+1/2+1/3+1/4)=25/3$.

### Bab 12

**56.** Markov memberi $5/25=1/5$.

**57.** Mean 2. Variansi $\bigl((0-2)^2+(2-2)^2+(4-2)^2\bigr)/3=8/3$.

**58.** Variansi 9. Chebyshev $9/36=1/4$. Cantelli $9/(9+36)=1/5$.

**59.** $n\geq\lceil1/(4(0.02)(0.1)^2)\rceil=1250$.

**60.** Mean 20, faktor c=2. Batas $e^{-20(2\ln2-1)}$. Tidak membuktikan laju fisik; perangkat nyata harus memenuhi asumsi kecocokan model, batas nilai dan independensi serta perlu validasi empiris.

### Bab 13

**61.** $2/7$.

**62.** $2(7-2)=10$.

**63.** Rasio q/p=1/2. Maka $(1-1/2)/(1-1/16)=8/15$.

**64.** Peluang 1. Mean tak hingga, karena mean waktu serap dengan batas atas buatan T adalah $1(T-1)$ dan waktu menuju 0 tak berbatas tidak lebih kecil dari waktu serap itu.

**65.** Tulis π=(a,1−a). Persamaan a=0.6a+0.2(1−a) memberi 0.6a=0.2, jadi π=(1/3,2/3).

### Bab 14

**66.** Panjang 9+3=12 byte, offset checksum 8+3=11.

**67.** 0xFE00=65024. q=65024−65536=−512, v=−2.

**68.** Jumlah 167+1+2=170. Checksum 86=0x56.

**69.** Tepat satu delta kedua meniadakan delta pertama dari 255 pilihan nonnol. Peluang checksum gagal mendeteksi 1/255. Ini mensyaratkan dua delta independen uniform nonnol, dan hanya menyatakan lolos checksum, bukan lolos semua validasi atau integritas adversarial.

**70.** Identitas $D(E(d))=d$ adalah teorema untuk setiap d pada domain encoder dan decoder abstrak. Uji implementasi mengecek apakah program aktual mengikuti definisi itu, pada kasus dan lingkungan tertentu. Uji terbatas tidak sendiri membuktikan semua jalur program benar.

## Pembahasan Bagian II

### Kasus A — Numerik tetap dan floating-point

**A1.** Signed 12-bit memiliki q dari −2048 hingga 2047. Nilai minimum −2048/32=−64, maksimum $2047/32=63.96875$, langkah 1/32.

**A2.** $32x=-33.5$. Dua kandidat −33 dan −34. Pilih −34 (genap); nilai tersimpan $-34/32=-1.0625$. Galat absolut 0.015625, yaitu setengah langkah.

**A3.** Word unsigned 12-bit untuk q negatif adalah $4096-34=4062$. Bagi ke basis 16, $4062=15(256)+13(16)+14$, sehingga 0xFDE.

**A4.** Jumlah q matematis 2200, nilai $2200/32=68.75$. Wrap modulo 4096 memberikan word 2200 yang ditafsirkan signed sebagai 2200−4096=−1896 sehingga nilai −59.25. Saturasi q=2047, nilai 63.96875. Pada kontrak yang ditentukan, hasil ditolak karena di luar rentang, bukan wrap atau saturasi.

**A5.** Input $1.1011_2$ berada di tengah antara $1.101_2$ dan $1.110_2$. Pilih $1.110_2$ karena bit terakhir signifikan genap. Fixed-point memberi grid dengan jarak tetap 1/32. Floating-point biner dengan presisi 4 memiliki jarak $2^{e-3}$ antara nilai ternormalisasi berurutan pada eksponen e yang sama, sehingga jaraknya tumbuh ketika eksponen naik.

### Kasus B — Unicode dan framing

**B1.** U+0041 menjadi 41, U+00E9 menjadi C3 A9. Label 41 C3 A9, L=3 byte, tetapi hanya dua scalar.

**B2.** ID 770=0x0302. q=−640, word $65536-640=64896=0xFD80$. Header:

```text
A7 01 01 03 03 02 FD 80
```

Nilai v=−640/256=−2.5.

**B3.** Prefix termasuk label:

```text
A7 01 01 03 03 02 FD 80 41 C3 A9
```

Jumlah desimal $167+1+1+3+3+2+253+128+65+195+169=987$. Sisa modulo 256 adalah 219. Checksum 37=0x25. Frame lengkap:

```text
A7 01 01 03 03 02 FD 80 41 C3 A9 25
```

Panjang 12 byte, jumlah 1024.

**B4.** C0 80 tidak sah karena overlong. F0 9F 98 80 adalah UTF-8 sah untuk U+1F600, empat byte, diterima sebagai label. 41 F0 9F 98 80 sah sebagai UTF-8 tetapi panjang lima byte di luar R1. ED A0 80 mengodekan surrogate, bukan scalar value; tidak sah UTF-8.

**B5.** Ubah dua byte ID 03 02 menjadi 02 03. Jumlah byte tetap 5; checksum tidak berubah. ID berubah dari 770 menjadi $2(256)+3=515$. Frame baru sah dan jika didekode lalu dienkode lagi, frame baru tetap sama. Jadi roundtrip yang benar tidak membuktikan data transit tidak rusak.

### Kasus C — DAG dan susunan

**C1.** A,B,C,D,E dan B,D,A,C,E keduanya sah.

**C2.** Tugas awal hanya A atau B. Jika A pertama, B harus kedua; setelahnya C,D dapat bertukar, E terakhir. Ada dua urutan. Jika B pertama, tugas kedua A atau D. Bila A kedua, lagi dua urutan. Bila D kedua, A,C,E harus berturut-turut. Total $2+2+1=5$.

**C3.** Rantai A→C→E sepanjang tiga tugas mewajibkan minimal tiga unit waktu. Jadwal A,B pada unit pertama; C,D pada unit kedua; E pada unit ketiga. Makespan 3, tercapai.

**C4.** A dan B tidak sebanding, jadi lebar setidaknya dua. Partisikan menjadi rantai A,C,E dan B,D. Antirantai hanya dapat mengambil paling banyak satu dari tiap rantai, sehingga lebar paling banyak dua. Maka lebar tepat dua.

**C5.** Sisi E→A menutup lintasan A→C→E menjadi siklus A→C→E→A. Urutan topologis mengharuskan A mendahului C, C mendahului E, E mendahului A, kontradiksi. Tidak ada urutan topologis.

### Kasus D — Probabilitas dan audit

**D1.** Untuk setiap prefix tetap hanya satu final byte dari 256 yang memenuhi checksum. Maka r=1/256. Untuk 20 kandidat independen, jumlah sukses memiliki mean $20/256=5/64$, variansi $20(1/256)(255/256)=1275/16384$.

**D2.** Peluang setidaknya satu lolos jika independen $1-(255/256)^{20}$. Tanpa independensi antar kandidat tetapi marginal tetap, union bound memberi paling banyak $20/256=5/64$.

**D3.** Nol: perubahan nontrivial satu byte menghasilkan delta modular nonnol, sehingga jumlah total tidak kongruen nol. D1 memilih byte final uniform dari semua residu untuk prefix tertentu; D3 mensyaratkan frame awal sah dan penggantian berbeda dari byte asal. Modelnya berbeda.

**D4.** Gunakan $n\geq\lceil1/(4\delta\varepsilon^2)\rceil$. Substitusi δ=0.05 dan ε=0.025 menghasilkan n≥8000. Jika asumsi indikator Bernoulli independen terpenuhi, prosedur interval berbasis rerata dengan radius 0.025 mencakup parameter tetap dengan probabilitas minimal 95 persen pada pengulangan sampling. Bukan posterior otomatis atas interval yang sudah teramati.

**D5.** Tidak. Bahkan jika r positif dan percobaan independen, peluang nol lolos selama 100 uji adalah $(1-r)^{100}$, yang positif untuk $r\lt1$. D1–D3 teorema atas model yang dinyatakan; pengamatan perangkat memerlukan desain uji dan bukti kecocokan model. Checksum bukan autentikasi; kecepatan dan biaya memori memerlukan pengukuran implementasi, bukan kesimpulan dari rumus massa.

## Rubrik penguasaan

Jumlah skor maksimum adalah **250 poin**.

- Bagian I: 70 soal × 3 poin = 210. Untuk tiap soal, 1 poin untuk definisi atau pendekatan yang tepat, 1 poin bagi langkah penalaran atau perhitungan yang benar, dan 1 poin bagi hasil atau kesimpulan tepat, termasuk syarat bila ditanyakan.
- Bagian II: empat kasus × 5 subsoal × 2 poin = 40. Pada setiap subsoal, 1 poin untuk model/pembuktian yang tepat dan 1 poin untuk hasil beserta interpretasinya. Pada pertanyaan tanpa angka, kedua poin diberikan untuk dua unsur penalaran yang relevan.

Jawaban benar melalui metode alternatif sah memperoleh skor yang sama. Kesalahan aritmetika kecil sesudah prosedur yang benar tidak otomatis menghapus seluruh poin. Namun jawaban yang mengabaikan asumsi utama (misalnya menganggap semua marginal independen, atau menggunakan wrap sebagai nilai matematis tanpa menyatakan kontrak) kehilangan poin sesuai unsur yang salah.

Gerbang penguasaan yang disarankan:

- Total minimal 200/250 (80 persen).
- Setiap kelompok lima soal per bab minimal 11/15, agar nilai tinggi di satu topik tidak menutupi kelemahan besar di topik lainnya.
- Setiap kasus integrasi minimal 7/10.

Jika gagal pada satu kelompok, baca kembali bab yang berkaitan dan kerjakan latihan dengan nilai berbeda sebelum mengulang evaluasi tanpa melihat kunci. Jika gagal pada kasus integrasi, pelajari setiap subsoal secara terpisah dahulu, lalu jelaskan hubungan antarbagiannya.

Skor merupakan alat diagnosis pembelajaran, bukan sertifikasi formal. Naskah dan peta cakupan yang lengkap tidak membuktikan bahwa setiap pembaca telah menguasai semua unit atau setiap contoh sudah diuji dalam program produksi.

## Sumber dan batas cakupan

Evaluasi ini disusun sebagai soal asli yang menggunakan definisi dan pembuktian dari seluruh 14 bab domain Representation of Information & Discrete Mathematics. Sumber konsep primer yang diterapkan dalam naskah domain meliputi:

- Lehman, Leighton, Meyer, [*Mathematics for Computer Science* (revisi 18 Mei 2015)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), bab tentang poset dan graf, pencacahan, rekurensi dan deret pembangkit, serta Bab 16–20 untuk peluang diskret dan random walk; locator per unit pada peta cakupan RDI.
- [RISC-V Unprivileged ISA, versi 20240411](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), dasar word dan interpretasi integer; [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html) §4, Base64.
- [WG14 N1275 draft TR](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1275.pdf), §4, dan [ARM CMSIS-DSP fixed point](https://arm-software.github.io/CMSIS-DSP/latest/group__FIXED.html), skala dan model fixed-point; [Oracle Numerical Computation Guide](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_math.html), bagian representasi floating-point, sebagai pengantar model pembulatan.
- [RFC 3629](https://www.rfc-editor.org/rfc/rfc3629.html) §§3–4, dan [Unicode 16.0.0 Core Specification Ch.3](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-3/) §§3.6,3.8–3.11, encoding well-formed dan perbedaan scalar/grapheme.

Soal floating-point memakai model mainan yang didefinisikan eksplisit; tidak mengklaim seluruh teks normatif IEEE 754 dibaca atau seluruh perilakunya dicakup. Format frame R1 merupakan rancangan pembelajaran Bab 14.1 A, bukan standar eksternal. Tidak ada klaim pengujian program komputer, pengukuran perangkat, atau cakupan sumber yang belum dibaca hanya karena evaluasi ini tersedia.
