# Bab 5.1 — Titik, garis, ruas, jarak, dan bidang

*Basic Math · High School Geometry · Bagian pertama*

[Daftar isi Geometri sekolah](README.md) · [Kembali ke Basic Math](../README.md)

## 1. Mengapa geometri memerlukan objek yang tidak bisa kita gambar secara sempurna?

Ambil lembar kertas dan sebuah pensil. Buat tiga titik; beri nama A, B, dan C. Letakkan penggaris sehingga salah satu sisinya melewati A dan B, lalu tarik suatu garis. Coba pindahkan penggaris itu sedikit sambil tetap mengharuskannya melewati A dan B. Kamu akan menemukan bahwa arah penggaris tidak lagi bebas.

Pengalaman itu memunculkan suatu ide mendasar: dua titik berbeda menentukan satu garis lurus. Tetapi gambar pada kertas belum merupakan garis matematis. Pensil menghasilkan goresan dengan tebal tertentu; garis yang digambar berhenti di tepi kertas. Dalam geometri, kita mengabaikan sifat-sifat fisik yang tidak dibutuhkan: garis ideal tidak memiliki ketebalan dan tidak berhenti di ujung kertas.

Serge Lang dan Gene Murrow menyusun geometri sekolah dengan menghubungkan fakta geometris, aljabar, dan representasi koordinat. Mereka juga menekankan alasan logis tanpa menjadikan formalitas penulisan bukti sebagai hambatan awal. Di sini kita memakai pendekatan serupa, tetapi mengembangkan penjelasan, diagram, contoh, dan latihan baru dengan tempo yang lebih bertahap.

*Kredit pedagogis:* [R8, Lang–Murrow, edisi kedua 1988, Introduction hlm. ix–xii](../../../REFERENCES.md#r8). Bagian pendahuluan dan Bab 1 §1–§2 telah dibaca dari edisi yang tersedia. Naskah ini bukan terjemahan atau pengganti buku tersebut.

### Dua cara berpikir yang saling melengkapi

R1 membedakan bukti geometris yang memakai sifat bidang dan bentuk, serta bukti analitik yang menggunakan definisi numerik dan aturan bilangan real. Istilah *analitik* berkaitan dengan analisis: mengurai masalah menjadi struktur yang dapat dihitung dan diuji.

Dalam geometri, kita dapat mengatakan bahwa jarak terpendek dari titik di luar garis adalah ruas yang tegak lurus garis. Nanti teorema Pythagoras menjelaskan alasannya.

Dengan koordinat, contoh ini dapat dihitung. Misalkan titik P=(3,2), dan garis yang dituju adalah sumbu x. Jarak kuadrat dari P ke titik $(t,0)$ adalah

```math
(t-3)^2+4.
```

Kuadrat pertama tidak negatif, sehingga jarak minimum diperoleh saat t=3. Titiknya (3,0), dan jaraknya 2. Gambar dan aljabar menjelaskan hal yang sama dengan alat yang berbeda.

Hal serupa berlaku pada refleksi titik. Refleksi melalui P dapat dinyatakan sebagai refleksi melalui titik asal, kemudian translasi oleh 2P. Secara koordinat, $-X+2P$ memiliki P sebagai titik tengah X dan hasil refleksinya. Bukti ini akan ditelusuri secara bertahap pada bagian transformasi.

Kita akan menggunakan sudut pandang yang sesuai dengan masalah, tidak memaksa semua pembuktian memakai satu cara. R1 mengutamakan Pythagoras dan isometri sebagai pengantar koordinat, ortogonalitas dan pemetaan. R8 mempertahankan kekuatan pembuktian Euclid sambil mengintegrasikan vektor, hasil kali titik dan transformasi. Latihan mencakup perhitungan, konstruksi, eksperimen dan pembuktian.

*Kredit:* R1, pengantar Bagian II hlm. 105–106 dan Bagian III hlm. 189; R8, Introduction hlm. ix–xii. Bagian pengantar tersebut tidak menambah locator bernomor.


### Prasyarat

Kamu perlu mengerti bilangan, kesetaraan, penjumlahan, pengurangan, koordinat garis bilangan dan unit pengukuran. Baca [Bab 0.1](../ch00-01-numbers.md) bila perlu. Istilah domain dan himpunan telah diperkenalkan pada [Bab 1.1](../ch01-01-language.md). Tidak diperlukan Pythagoras, trigonometri, kalkulus, atau komputasi.

### Target penguasaan

Pada akhir bagian ini kamu dapat:

1. Membedakan titik, garis, ruas garis, sinar garis, dan bidang.
2. Menjelaskan perbedaan objek geometri ideal dengan representasi fisiknya.
3. Menggunakan aturan keberadaan dan keunikan garis dengan syarat yang tepat.
4. Menjelaskan arti garis berpotongan, sejajar, dan berimpit, termasuk konvensi Lang–Murrow.
5. Mendefinisikan segitiga secara tepat, termasuk kasus tiga titik segaris.
6. Membedakan kesamaan ruas dengan kesamaan panjang.
7. Memahami jarak, sifat dasarnya, ketaksamaan segitiga, dan kasus persamaan.
8. Memberi alasan mengapa eksperimen dengan penggaris tidak dengan sendirinya merupakan bukti geometris.

## 2. Kamus pertama: apa sebenarnya geometri?

| Istilah | Asal leksikal / pembentukan | Makna dalam materi ini |
|---|---|---|
| Geometri (*geometry*) | Yunani geōmetria: gē, bumi; metria, pengukuran | Kajian matematis mengenai bangun, posisi, jarak, ukuran, dan transformasi ruang. |
| Euclidean | Nama Euclid, matematikawan yang menyusun tradisi pembuktian geometri dalam *Elements* | Model geometri bidang yang memakai sifat garis dan paralel sebagaimana akan dinyatakan. |
| Titik (*point*) | Keluarga kata Latin punctum, tanda tusukan | Objek geometris yang menyatakan lokasi; tidak mempunyai panjang atau luas. |
| Garis (*line*) | Keluarga Latin linea, benang atau garis | Objek lurus satu dimensi yang dalam model bidang Euclidean memanjang tanpa batas ke kedua arah. |
| Bidang (*plane*) | Latin planus, datar | Ruang datar dua dimensi ideal. |
| Ruas garis (*line segment*) | Latin segmentum, bagian yang dipotong, berkaitan dengan secare, memotong | Bagian garis di antara dua titik, termasuk kedua ujungnya. |
| Sinar garis (*ray*) | Keluarga kata yang berkaitan dengan Latin radius dan pancaran | Bagian garis berawal pada satu titik dan memanjang tanpa batas ke satu arah. |
| Insidensi (*incidence*) | Berhubungan dengan Latin incidere, jatuh atau terjadi pada sesuatu | Hubungan suatu titik berada pada suatu garis atau bangun. |

Catatan etimologi: kartu di atas memberikan akar leksikal untuk mendorong pemahaman, bukan menyatakan tahun pertama pemakaian matematis jika tidak terverifikasi. Riwayat istilah *geometry* dibahas di [H5, MacTutor](../../../REFERENCES.md#h5). Istilah teknis ditentukan oleh definisinya, bukan oleh arti harfiah kata Yunani atau Latin.

### 2.1 Mengapa tidak semua geometri mempunyai aturan yang sama?

Dalam bidang datar, garis-garis yang memiliki arah sejajar dapat tetap tak saling bertemu. Pada permukaan bola, dua lingkaran besar yang kita jadikan analog garis geodesik dapat bertemu meskipun dari gambar lokal tampak hampir sejajar. Jadi gagasan “garis” harus ditempatkan di dalam suatu model.

Bab ini terlebih dahulu memilih **bidang Euclidean ideal**. Kita tidak akan mendalilkan sifat bidang datar sebagai kebenaran universal untuk semua jenis ruang. Geometri permukaan lengkung akan ditemukan jauh kemudian, bila diperlukan.

### 2.2 Posisi versus ukuran

Titik A dan titik B adalah dua nama bagi lokasi. Jika jarak antara kedua lokasi adalah 5 cm, bilangan 5 bukan titik; ia merupakan hasil pengukuran. Demikian pula, gambar titik dengan pensil mungkin memiliki diameter 1 mm, tetapi titik matematis bukan lingkaran berdiameter 1 mm.

Konsep ini mengulang pelajaran aljabar: objek berbeda dari representasinya. Sebuah simbol tidak mengandung seluruh sifat yang diwakilinya.

*Kredit konsep:* [R8, Bab 1 §1, hlm. 1–2](../../../REFERENCES.md#r8), mengenai titik, garis dan bidang. Ilustrasi pensil dan batas model dikembangkan secara orisinal di sini.

## 3. Satu garis melalui dua titik

### 3.1 Aksioma sebagai landasan

Ingat **aksioma** dari hukum operasi dalam [Bab 1.2](../ch01-02-operation-laws.md): pernyataan dasar yang diterima dalam model yang sedang dibangun. Kita memilih sifat berikut pada bidang Euclidean:

> Untuk setiap dua titik berbeda, ada tepat satu garis lurus yang memuat keduanya.

Ini membuat dua klaim sekaligus:

- **Keberadaan:** sekurang-kurangnya satu garis melewati dua titik tersebut.
- **Keunikan:** tidak mungkin ada dua garis berbeda yang sama-sama melewati keduanya.

Kata “berbeda” tidak boleh diabaikan. Jika A dan B sebenarnya titik yang sama, ada banyak garis yang dapat melewati satu lokasi tersebut. Kamu dapat memutar penggaris mengelilingi titik itu tanpa batasan arah. Jadi dua nama tidak selalu memberikan dua titik berbeda.

Kita tulis garis melalui A dan B sebagai garis AB:

```math
\overleftrightarrow{AB}.
```

Tanda panah di kedua sisi menyatakan garis yang berlanjut ke dua arah, bukan ruas di antara A dan B. Bila dua titik menentukan garis yang sama, penamaan lain diperbolehkan.

### 3.2 Bukti menggunakan keunikan

Misalkan A dan B merupakan titik berbeda. Garis g memuat A dan B. Garis h juga memuat A dan B. Apa yang dapat kita simpulkan?

Langkahnya:

1. Hipotesis menjamin bahwa A dan B berbeda.
2. Aksioma menyatakan hanya ada satu garis melalui pasangan titik berbeda ini.
3. Karena g dan h sama-sama memuat pasangan tersebut, keduanya bukan dua garis berbeda.
4. Jadi g = h.

Kita tidak mengandalkan suatu gambar yang terlihat bertumpuk. Kita menggunakan sifat keunikan yang dinyatakan.

**Hipotesis (*hypothesis*)** berasal dari Yunani, gagasan meletakkan suatu asumsi sebagai dasar pembahasan. Dalam bukti, hipotesis ialah syarat yang kita anggap terpenuhi. Kesimpulan hanya dijamin dalam syarat itu. Bila salah satu syarat hilang, bukti perlu diperiksa ulang.

**Kesimpulan (*conclusion*)** adalah pernyataan yang diperoleh pada akhir penalaran. Ia harus mengikuti hipotesis dan aturan yang sah, bukan sekadar tampak masuk akal.

Pada teorema tadi, jika A dan B tidak berbeda, langkah 2 tidak berlaku untuk pasangan tersebut. Ini contoh konkret mengapa membaca hipotesis sama pentingnya dengan membaca hasil.

*Kredit:* [R8, Bab 1 §1, hlm. 1, aksioma LIN](../../../REFERENCES.md#r8). Bukti di sini menggunakan rumusan ulang, dengan struktur keberadaan dan keunikan dieksplisitkan.

## 4. Garis, ruas dan sinar garis

Perhatikan gambar orisinal berikut.

![Tiga objek yang berbeda: garis AB meluas dua arah, ruas AB memiliki dua ujung, sinar dari A melalui B memanjang ke kanan.](assets/line-segment-ray.svg)

Garis AB, ruas AB, dan sinar AB dapat berangkat dari dua lokasi yang sama. Tetapi ketiga objek tidak sama.

### 4.1 Ruas garis

Kita tulis ruas garis antara A dan B dengan:

```math
\overline{AB}.
```

Ruas ini memuat:

- titik A;
- titik B;
- seluruh titik pada garis AB yang berada di antara A dan B.

Tidak memuat titik-titik pada garis yang berada di luar kedua ujung tersebut. Karena definisi “di antara” simetris dalam A dan B, ruas AB dan BA memuat titik-titik yang sama:

```math
\overline{AB}=\overline{BA}.
```

Kedua penulisan mewakili satu objek. Tidak ada arah khusus pada ruas garis tanpa konvensi tambahan.

### 4.2 Sinar garis

Sinar AB berawal pada A, melewati B, dan terus ke arah yang sama tanpa batas. Kita menulis:

```math
\overrightarrow{AB}.
```

A adalah titik awal. B bukan titik akhir. Ia hanya menentukan arah yang dipilih.

Sinar BA berawal pada B dan melewati A. Bila A dan B berbeda, kedua sinar tersebut tidak sama karena memiliki titik awal dan arah yang berbeda. Masing-masing memuat A dan B, dan kedua sinar bersama-sama mencakup seluruh garis AB.

Mari buktikan bagian terakhir dengan meninjau posisi pada garis:

- Titik di luar A, pada arah menjauhi B, termasuk sinar BA.
- Titik di antara A dan B termasuk kedua sinar.
- Titik di luar B, pada arah menjauhi A, termasuk sinar AB.
- Tidak ada titik yang tidak termasuk salah satu dari ketiga kategori tadi, jika titik itu berada pada garis AB.

Maka setiap titik pada garis tersebut termuat dalam gabungan dua sinar. Kita telah memberi alasan berdasarkan definisi, bukan hanya memandangi gambar.

### 4.3 Mengapa panjang garis tidak sama dengan jarak A–B?

Jarak A–B mengukur panjang ruas AB. Garis AB tetap memanjang tanpa batas. Karena itu jika A dan B berjarak 6 cm, bukan berarti garis AB “panjangnya 6 cm”.

Sinar AB juga tidak habis di B. Gambar yang berhenti setelah beberapa sentimeter hanya representasi yang terbatas oleh media.

| Objek | Ujung yang dimiliki | Apakah memiliki panjang berhingga pada model ini? |
|---|---|---|
| Garis | Tidak ada ujung | Tidak |
| Ruas AB | A dan B | Ya |
| Sinar AB | A; arah melalui B | Tidak |
| Titik | Bukan ruas; hanya posisi | Tidak mempunyai panjang sebagai titik |

*Kredit:* [R8, Bab 1 §1, hlm. 1–2](../../../REFERENCES.md#r8). Definisi garis, ruas, sinar, dan notasi dipelajari dari bagian tersebut; diagram dan uraian kasus disusun sendiri. [H5](../../../REFERENCES.md#h5) juga mencatat sejarah notasi geometri. Kita menggunakan notasi panah lazim untuk membedakan objek dengan jelas.

## 5. Garis berpotongan, sejajar, dan berimpit

### 5.1 Kamus istilah

**Berpotongan (*intersection*).** Latin inter, di antara, dan keluarga kata secare, memotong; dalam teori himpunan, intersection adalah objek yang terdiri dari anggota yang sama-sama berada dalam dua himpunan. Dua garis berpotongan ketika memiliki titik bersama.

**Sejajar (*parallel*).** Unsur Yunani para, di samping, dan allēlōn, satu sama lain. Dua garis sejajar dalam arti intuitif memiliki arah sama dan tidak saling melintas. Kita perlu menentukan konvensi mengenai garis yang identik.

**Berimpit (*coincident*).** Co- menyatakan bersama; dalam geometri, dua garis berimpit apabila kedua nama garis mewakili himpunan titik yang sama. Mereka bukan dua garis berbeda.

**Refleksif, simetris, transitif** adalah sifat hubungan, dipelajari sebelumnya dalam aljabar. Ketiganya menjelaskan apakah hubungan berlaku terhadap objek sendiri, dapat dibalik, dan dapat dirangkai.

### 5.2 Konvensi yang kita pilih

Banyak buku sekolah mendefinisikan garis sejajar sebagai *dua garis berbeda* di bidang yang tidak pernah bertemu. Lang–Murrow menggunakan konvensi yang lebih luas: sebuah garis dianggap sejajar dengan dirinya sendiri. Konvensi tersebut berguna ketika menyatakan garis unik melalui titik P yang sejajar dengan g, termasuk saat P sebenarnya berada pada g.

Math-Machine mengikuti konvensi Lang–Murrow untuk hubungan paralel umum:

- g ∥ h jika g = h, atau jika g dan h berbeda dan tidak mempunyai titik bersama.
- Jika ingin mengatakan dua garis sejajar tanpa berimpit, tuliskan **sejajar berbeda**.

Dalam soal yang mengikuti buku lain dengan syarat “dua garis berbeda”, syarat itu harus dipertahankan. Dengan menyatakan konvensi, kita menghindari pertentangan yang hanya disebabkan penggunaan istilah.

### 5.3 Tiga kemungkinan

Ambil dua garis berbeda pada bidang Euclidean.

1. Bila tidak memiliki titik bersama, mereka sejajar berbeda.
2. Bila memiliki satu titik bersama, mereka berpotongan.
3. Bila sebenarnya memiliki dua titik bersama, aksioma keunikan garis mengatakan mereka harus merupakan satu garis yang sama. Ini bertentangan dengan asumsi “berbeda”.

Jadi dua garis berbeda tidak mungkin berpotongan dalam dua titik berbeda.

Jika kedua garis sama, semua titiknya merupakan titik bersama. Kita menyebutnya berimpit, bukan perpotongan tunggal.

### 5.4 Sifat paralel yang digunakan

Kita memilih sifat dasar Euclidean berikut: untuk sebuah garis g dan sembarang titik P, ada tepat satu garis yang melewati P dan sejajar dengan g dalam konvensi kita.

Jika P berada di luar g, garis sejajar tersebut merupakan garis berbeda. Jika P berada pada g, garis unik itu adalah g sendiri.

Sifat berikut juga berlaku pada bidang datar dalam konvensi ini: jika g sejajar h dan h sejajar k, maka g sejajar k. Dalam materi awal ini kita menerima sifat keunikan paralel dan transitivitas sebagai landasan, sebagaimana struktur Lang–Murrow, bukan sebagai kesimpulan dari gambar yang kelihatan paralel.

### 5.5 Contoh penalaran: garis ketiga

Misalkan g dan h merupakan dua garis sejajar berbeda. Garis k berpotongan dengan g pada satu titik P, dengan k berbeda dari g.

Bisakah k sejajar h?

Anggap k sejajar h. Karena h sejajar g, transitivitas paralel memberi k sejajar g. Namun k berbeda dari g dan berpotongan dengan g di P. Berdasarkan definisi, dua garis berbeda yang sejajar tidak memiliki titik bersama. Terjadi kontradiksi.

Maka k tidak sejajar dengan h. Dalam bidang Euclidean, dua garis yang tidak sejajar pasti berpotongan pada tepat satu titik.

Jenis penalaran yang barusan digunakan disebut argumen melalui **kontradiksi** (*contradiction*). Contra berarti berlawanan; kita menunjukkan dugaan menghasilkan pertentangan terhadap fakta atau hipotesis. Kita menggunakan bentuk sederhana agar pembaca terbiasa. Teknik bukti akan dibahas khusus pada bagian berikutnya.

*Kredit:* [R8, Bab 1 §1, hlm. 2–3](../../../REFERENCES.md#r8), definisi paralel inklusif serta sifat PAR 1–3; contoh penalaran di atas merupakan pengembangan orisinal dengan syarat dituliskan eksplisit.

## 6. Segitiga: tiga titik belum tentu cukup

### 6.1 Istilah

**Segitiga (*triangle*).** Terkait Latin triangulum, tri- berarti tiga dan angulus berarti sudut. Bangun datar dengan tiga titik sudut tidak segaris yang dihubungkan tiga ruas.

**Kollinear (*collinear*).** Co- berarti bersama dan linear berkaitan dengan garis. Titik-titik kollinear terletak pada garis lurus yang sama.

**Vertex atau titik sudut.** Latin vertex berhubungan dengan puncak atau titik tempat arah berputar. Pada suatu poligon, vertex adalah titik pertemuan dua sisi. Bentuk jamaknya dalam Inggris adalah vertices.

**Sisi (*side*).** Dalam segitiga, ruas garis yang menghubungkan dua vertex bertetangga. Sisi merupakan objek geometris, panjang sisi merupakan bilangan.

**Daerah segitiga (*triangular region*).** Daerah yang dibatasi oleh tiga sisi segitiga, termasuk batas bila konvensinya tertutup. Bedakan daerah tersebut dari batas tiga ruas.

Diberikan tiga titik A, B dan C yang berbeda dan **tidak segaris**, definisikan segitiga ABC sebagai gabungan ruas AB, BC, dan CA. Kita menuliskannya ΔABC.

```text
            C
           / \
          /   \
         /     \
        A-------B
```

Tiga titik berbeda yang terletak pada satu garis tidak menghasilkan segitiga dengan interior dua dimensi. Gabungan ruasnya hanya bagian satu garis.

```text
        A-------C-------B
```

Mengapa syarat tidak kollinear diperlukan? Karena definisi segitiga menuntut sebuah bangun tertutup yang memiliki tiga sisi sebagai batas daerah. Tiga ruas kollinear tidak membatasi daerah dua dimensi. Kita akan menyebut kasus yang runtuh seperti ini **degenerat**; istilahnya berkaitan dengan degenerate, kehilangan bentuk atau karakter biasa. Dalam bab pertama, kasus tersebut bukan segitiga nondegenerat yang akan kita pelajari.

### 6.2 Segitiga berdasarkan panjang sisi

Setelah memahami sisi sebagai ruas dan panjangnya sebagai bilangan, kita dapat mengklasifikasi segitiga:

- **Sama sisi (*equilateral*)**, dari aequalis (sama) dan latus (sisi): ketiga sisi memiliki panjang sama.
- **Sama kaki (*isosceles*)**, dari unsur bahasa Yunani yang berarti sama dan kaki: setidaknya dua sisi memiliki panjang sama.
- **Sembarang (*scalene*)**, istilah matematika untuk tiga panjang sisi yang berbeda.

Dengan konvensi “setidaknya dua sisi sama panjang”, segitiga sama sisi juga memenuhi definisi segitiga sama kaki. Bila sebuah soal memakai “tepat dua sisi sama”, ia menggunakan klasifikasi yang berbeda untuk kata sama kaki. Kita akan menyatakan definisi yang dipakai.

Belum semua pasangan atau tiga panjang angka bisa membentuk segitiga. Mengapa? Kita perlu memahami jarak dan syarat tiga sisi dahulu.

*Kredit:* [R8, Bab 1 §1, hlm. 4–5](../../../REFERENCES.md#r8), definisi segitiga, kollinear, dan klasifikasi sisi; kita menekankan syarat nondegenerat dan konvensi inklusif.

## 7. Jarak adalah bilangan, panjang, dan kesamaan objek

### 7.1 Definisi jarak

**Jarak (*distance*)** berakar pada keluarga Latin distare, berdiri terpisah. Dalam bidang Euclidean, jarak dua titik P dan Q adalah panjang ruas lurus yang menghubungkan keduanya. Jika P dan Q sama, kita tetapkan jaraknya nol.

Kita tulis

```math
d(P,Q).
```

Huruf d merupakan singkatan notasi distance. P dan Q adalah dua posisi. Hasil d(P,Q) adalah besaran panjang, bukan sebuah titik atau ruas baru.

Dalam pembahasan ini kita memilih satu unit panjang untuk membandingkan nilai. Misalnya jarak 7 cm dan 70 mm adalah ukuran yang sama walaupun angka representasinya berbeda ketika satuan diubah.

### 7.2 Dua bentuk kesamaan

Misalkan ada ruas AB dengan panjang 4 cm dan ruas CD, di tempat lain, yang juga panjangnya 4 cm.

```math
d(A,B)=d(C,D)=4\ \text{cm}.
```

Apakah kita boleh langsung menyatakan ruas AB = ruas CD?

Tidak. Kesamaan panjang tidak menunjukkan kedua ruas terdiri dari titik-titik yang sama. Satu ruas dapat berada di kiri kertas, dan satu lagi di kanan.

**Kesamaan (*equality*)** menyatakan objek yang sama dalam konteks yang sudah ditetapkan. Dua ruas dengan panjang sama tidak otomatis merupakan ruas yang sama. Nanti kita memperkenalkan **kongruensi** (*congruence*, berkaitan dengan Latin congruere, bersesuaian) untuk membahas bangun yang mempunyai ukuran dan bentuk yang sama sesuai suatu pemetaan yang menjaga jarak. Definisi formal kongruensi belum diperlukan untuk menyamakan angka panjang.

Kita bisa mengatakan “kedua panjang sama” tanpa mengatakan “kedua objek sama”.

Lang–Murrow menekankan perbedaan ini pada bagian mengenai kesamaan; [R8, Bab 1 §1, hlm. 5](../../../REFERENCES.md#r8). Ini salah satu ide yang sangat penting untuk seluruh geometri: nilai ukur yang sama bukan identitas objek.

### 7.3 Dua sifat dasar jarak

Kita mengasumsikan sifat berikut dalam geometri Euclidean.

1. Jarak tidak negatif:

```math
d(P,Q)\ge 0.
```

2. Jarak nol tepat ketika titik-titik sama:

```math
d(P,Q)=0\quad\Longleftrightarrow\quad P=Q.
```

Tanda ⇔ dibaca “jika dan hanya jika”. Kalimat itu memuat dua implikasi:

- Jika P=Q, maka d(P,Q)=0.
- Jika d(P,Q)=0, maka P=Q.

Keduanya harus benar agar pernyataan dua arah sah. Contoh berbeda: “jika bilangan bulat habis dibagi 10, maka ia genap” benar, tetapi kebalikannya salah. Angka 6 genap tetapi tidak habis dibagi 10.

**Implikasi (*implication*)** dari keluarga Latin implicare, mengaitkan atau melibatkan. Dalam logika, implikasi “jika A maka B” tidak otomatis berarti “jika B maka A”. **Bikondisional (*biconditional*)** memiliki unsur bi-, dua, sehingga menyatakan dua implikasi.

3. Jarak simetris:

```math
d(P,Q)=d(Q,P).
```

Dengan jarak lurus, bergerak dari P menuju Q maupun dari Q menuju P menghasilkan panjang yang sama. Arah perpindahan dapat berlawanan, tetapi jarak tidak memiliki tanda arah.

*Kredit:* [R8, Bab 1 §2, hlm. 8–10](../../../REFERENCES.md#r8), sifat dasar jarak dan penjelasan implikasi dua arah. Contoh genap/habis dibagi sepuluh dikembangkan untuk pembaca Math-Machine.

## 8. Ketaksamaan segitiga: membandingkan jalan lurus dan jalan memutar

### 8.1 Rumus dan arti

**Ketaksamaan segitiga (*triangle inequality*)** adalah hubungan yang menyatakan jarak langsung antara dua titik tidak lebih besar daripada jumlah jarak melalui titik ketiga. Dalam bidang Euclidean:

```math
d(A,C)\le d(A,B)+d(B,C).
```

Misalnya kamu ingin pergi dari A ke C. Jalur melalui B mempunyai dua ruas, yaitu AB dan BC. Jarak lurus AC tidak pernah lebih panjang daripada total kedua ruas itu.

Tanda ≤ adalah kurang dari atau sama dengan. Penting: tidak selalu kurang dari. Ada kasus kesamaan.

![Lintasan lurus dengan B berada di antara A dan C menghasilkan persamaan jarak, sedangkan lintasan memutar melalui titik D menghasilkan jumlah jarak lebih besar.](assets/triangle-inequality.svg)

Pada kasus B berada di ruas AC:

```math
d(A,B)+d(B,C)=d(A,C).
```

Jika B tidak berada di ruas AC, maka dalam bidang Euclidean:

```math
d(A,B)+d(B,C)>d(A,C).
```

Kasus B di luar ruas AC dapat terjadi meskipun B, A, C segaris. Bayangkan pada garis bilangan, A di 0, C di 6, dan B di 9. Jarak AB=9, BC=3, total 12 padahal AC=6. Ketiganya kollinear, tetapi lintasan melalui B harus melewati C dahulu lalu kembali.

Jadi **tidak kollinear cukup untuk menyebabkan ketaksamaan ketat, tetapi tidak diperlukan**. Yang menentukan kasus kesamaan adalah B terletak pada ruas AC, termasuk ujungnya.

### 8.2 Bukti dan batas asumsi pada tahap ini

Lang–Murrow memakai ketaksamaan segitiga serta karakterisasi titik pada ruas sebagai sifat dasar yang sesuai intuisi jarak, lalu memperkuat pemahaman melalui konstruksi. Kita mengikuti posisi epistemologis itu pada tahap ini.

Mengukur beberapa segitiga menggunakan penggaris memberi bukti empiris terbatas bahwa intuisi tersebut cocok dengan realitas yang diukur. Pengukuran itu tidak membuktikan ketaksamaan berlaku untuk tak terbatas banyak titik dalam model ideal. Untuk pembuktian analitik yang lebih maju, kita akan membutuhkan rumus jarak dan hubungan aljabar, serta sifat produk dalam. Kita belum mengklaim telah membuktikannya dari definisi titik saja.

Kita dapat menurunkan mahkota konsekuensi dari sifat dasar tersebut. Misalnya batas jarak AC jika d(A,B)=8 cm dan d(B,C)=5 cm.

Dari ketaksamaan segitiga langsung:

```math
d(A,C)\le 8+5=13\ \text{cm}.
```

Untuk batas bawah, gunakan ketaksamaan segitiga dengan urutan titik berbeda:

```math
d(A,B)\le d(A,C)+d(C,B).
```

Dengan simetri jarak d(C,B)=5 cm. Masukkan angka:

```math
8\le d(A,C)+5.
```

Kurangi 5 dari kedua sisi, operasi yang menjaga urutan:

```math
3\le d(A,C).
```

Kedua batas digabungkan:

```math
3\ \text{cm}\le d(A,C)\le13\ \text{cm}.
```

Kita tidak dapat menentukan satu jarak langsung AC tanpa informasi lain, misalnya arah atau sudut di antara ruas. Ini contoh bagaimana suatu teorema dapat memberikan batas meskipun tidak menentukan nilai tunggal.

Jika A,B,C tidak kollinear sehingga benar-benar membentuk segitiga, kedua batasnya ketat:

```math
3\ \text{cm}<d(A,C)<13\ \text{cm}.
```

### 8.3 Tiga panjang yang diusulkan menjadi sisi segitiga

Diberikan panjang positif 4, 6, dan 12 cm. Bisakah ketiganya membentuk segitiga nondegenerat?

Periksa sisi terpanjang, yaitu 12 cm. Jika dua sisi lain digabungkan, totalnya 10 cm. Ketaksamaan segitiga untuk segitiga nondegenerat mensyaratkan

```math
12<4+6.
```

Tetapi 12 tidak lebih kecil dari 10. Jadi mustahil.

Jika panjang-panjang yang diusulkan 4, 6, dan 10 cm, jumlah dua sisi pendek sama dengan sisi panjang. Ketiga ruas hanya dapat terentang segaris jika tepat memenuhi kesamaan; kita tidak memperoleh segitiga nondegenerat.

Jika panjangnya 4, 6, dan 8 cm, syarat ketaksamaan ketat terpanjang terpenuhi. Dalam geometri Euclidean, tiga panjang positif yang memenuhi semua ketaksamaan segitiga dapat digunakan untuk membangun segitiga. Sufficiency atau kecukupan syarat ini melibatkan fakta mengenai perpotongan dua lingkaran (akan dibangun lebih lanjut). Jangan menyamakan pembuktian bahwa suatu syarat **perlu** dengan pembuktian bahwa ia juga **cukup**.

*Kredit:* [R8, Bab 1 §2, hlm. 8–10](../../../REFERENCES.md#r8), ketaksamaan segitiga, karakterisasi persamaan untuk ruas, dan hubungan panjang. Contoh angka, derivasi batas bawah dan atas, dan penjelasan keperluan/kecukupan disusun orisinal.

## 9. Lingkaran bukan cakram

**Lingkaran (*circle*)** berhubungan dengan Latin circulus, bentuk cincin kecil. Kita definisikan lingkaran berpusat di O dan berjari-jari r>0 sebagai himpunan semua titik P pada bidang dengan

```math
d(O,P)=r.
```

**Jari-jari (*radius*)** berasal dari Latin radius, jari-jari roda, tongkat atau pancaran. Nilai r menyatakan panjang yang tetap dalam definisi ini.

**Cakram (*disk*)** berhubungan dengan Yunani diskos, benda datar bulat. Cakram tertutup dengan pusat O dan jari-jari r adalah himpunan titik dengan

```math
d(O,P)\le r.
```

Jika radius 4 cm, titik yang berjarak tepat 4 cm berada pada lingkaran dan juga pada batas cakram. Titik berjarak 2 cm berada di dalam cakram tetapi bukan anggota lingkaran. Titik berjarak 5 cm berada di luar keduanya.

![Perbedaan batas lingkaran dan interior cakram.](assets/circle-disc.svg)

Dari definisi kita dapat membuktikan sebuah batas jarak yang berguna. Jika P dan Q berada di dalam atau pada batas cakram radius r dengan pusat O, maka d(P,O)≤r dan d(O,Q)≤r. Ketaksamaan segitiga memberi:

```math
d(P,Q)\le d(P,O)+d(O,Q)\le2r.
```

Batas 2r tercapai jika P dan Q berada pada kedua ujung sebuah diameter (ruas melalui pusat yang ujung-ujungnya pada lingkaran). Kita belum menggunakan rumus keliling atau rumus luas lingkaran; hanya definisi dan ketaksamaan.

**Diameter** berakar pada bahasa Yunani, dia- yang berkaitan dengan “melalui” dan metron, ukuran; yang dimaksud di sini ruas melintasi pusat dan panjangnya dua kali radius. Keliling lingkaran membahas panjang batas penuh; luas cakram membahas ukuran daerah. Keduanya konsep berbeda, dipelajari pada bagian selanjutnya.

*Kredit:* [R8, Bab 1 §2, hlm. 10–11](../../../REFERENCES.md#r8), definisi circle/disc dari jarak; pembuktian batas dan ilustrasi disusun sebagai penjelasan tersendiri.

## 10. Laboratorium pengamatan tanpa komputasi

Alat: kertas, pensil, penggaris, jangka bila tersedia.

### Eksperimen A — keunikan garis

1. Buat dua tanda kecil berjauhan dan beri label A dan B.
2. Tarik garis lurus dengan penggaris melewati keduanya.
3. Coba gambar garis lain yang berbeda tetapi tetap melewati kedua titik. Apakah bisa dilakukan tanpa melengkung atau menggeser salah satu titik?
4. Sekarang gunakan satu titik saja. Gambarkan tiga garis dengan arah berbeda melalui titik tersebut.
5. Tulis dalam satu kalimat perbedaan satu titik dan dua titik berbeda sebagai syarat menentukan garis.

Catat: hasil pengamatan dapat dipengaruhi ketebalan pensil. Garis matematis tidak mempunyai ketebalan. Eksperimen membentuk intuisi, sedangkan aksioma yang dinyatakan menentukan model ideal.

### Eksperimen B — ketaksamaan dan kesamaan

Gambar ruas AC sepanjang 9 cm. Pilih tiga kemungkinan B:

- B₁ pada ruas tersebut, 3 cm dari A;
- B₂ di luar ruas searah dari A ke C, 2 cm setelah C;
- B₃ di atas kertas dan tidak berada pada garis AC.

Ukur d(A,B)+d(B,C) pada tiap kasus. Prediksi sebelum mengukur:

- B₁: total 9 cm, kesamaan;
- B₂: total 13 cm, lebih panjang;
- B₃: total lebih dari 9 cm jika ketiga titik tidak kollinear.

Kamu tidak perlu mendapatkan angka desimal yang persis karena pengukuran fisik mempunyai toleransi. “Toleransi” berarti batas penyimpangan yang diterima dari suatu ukuran; nanti verifikasi eksperimental akan memperjelasnya.

*Jangan mengganti teorema dengan hasil penggaris.* Tulis prediksi matematis, angka yang diamati, dan penyebab selisih sebagai tiga hal terpisah.

### Eksperimen C — batas segitiga dengan jangka

Gambar ruas dasar sepanjang 7 unit. Dengan jangka, coba dua radius dari ujung kiri dan kanan masing-masing 4 unit dan 5 unit. Di mana dua lingkaran berpotongan, kita memperoleh lokasi calon vertex ketiga. Ulangi dengan 2 unit dan 3 unit.

Pada contoh kedua, jumlah radius 5 lebih kecil dari jarak pusat 7, sehingga tidak ada titik bersama. Mengapa? Jika C merupakan titik bersama, ketaksamaan segitiga memberi 7 ≤ 2+3=5, suatu kontradiksi.

Untuk kasus pertama, konstruksi aktual memberi intuisi tentang keberadaan vertex; pembuktian kecukupan ketaksamaan segitiga akan memerlukan fakta perpotongan lingkaran yang dibahas kemudian.

*Kredit metode pedagogis:* [R8, Bab 1 §1 hlm. 6–8 dan Introduction hlm. xi–xii](../../../REFERENCES.md#r8), penggunaan konstruksi untuk menemukan dugaan geometris; seluruh ukuran, prosedur refleksi dan susunan latihan di sini merupakan desain pembelajaran baru.

## 11. Latihan berjenjang

### A. Definisi dan notasi

1. Mengapa garis yang panjangnya 5 cm adalah deskripsi yang tidak tepat dalam model bidang Euclidean?
2. Gambarkan garis melalui A dan B, ruas yang menghubungkan A dan B, dan sinar dari B melalui A. Jelaskan titik ujung yang dimiliki setiap objek.
3. Dua nama U dan V ternyata menamai satu titik. Bisakah pasangan nama itu menentukan satu garis unik? Jelaskan.
4. Sebuah titik P terletak pada garis g, dan Q tidak terletak padanya. Manakah klaim insidensi yang benar?
5. Apakah ruas AB=BA? Apakah sinar AB=BA untuk A≠B? Berikan alasan berdasarkan definisi.
6. Jelaskan garis sejajar berbeda dan berimpit. Apakah Lang–Murrow memperbolehkan sebuah garis dianggap sejajar dengan dirinya sendiri?
7. Mengapa tiga titik berbeda yang kollinear tidak menghasilkan segitiga nondegenerat?

### B. Penalaran

8. Garis g dan h melewati dua titik berbeda R dan S. Jelaskan mengapa g=h.
9. Jika g≠h tetapi memiliki satu titik bersama, dapatkah keduanya memiliki titik bersama lain yang berbeda? Jelaskan.
10. Tulis kedua arah pernyataan d(P,Q)=0 jika dan hanya jika P=Q.
11. Dua ruas terpisah masing-masing mempunyai panjang 8 cm. Apakah kesamaan angka itu membuktikan ruasnya merupakan objek yang sama?
12. Pada garis bilangan A=−2 dan C=5, titik B=1 berada di mana? Hitung tiga jarak dan periksa persamaan.
13. Pada garis bilangan A=−2 dan C=5, titik B=7. Apakah B masih berada pada ruas AC? Hitung total lintasan via B dan bandingkan jarak langsung.
14. Benar atau salah: jika tiga titik kollinear, pasti d(A,B)+d(B,C)=d(A,C). Beri alasan atau contoh penyangkal.

### C. Jarak dan aplikasi

15. Jarak dari X ke Y adalah 11 m, dan dari Y ke Z adalah 4 m. Tentukan batas bawah dan atas jarak langsung XZ.
16. Bisakah sisi 3,5,6 cm membentuk segitiga nondegenerat? Uji ketiga ketaksamaan.
17. Ulangi untuk sisi 5,6,12 cm.
18. Ulangi untuk sisi 4,9,13 cm, lalu sebutkan peran kasus persamaan.
19. Dua titik P dan Q berada dalam cakram beradius 7 cm. Buktikan batas maksimum jarak P–Q dengan ketaksamaan segitiga.
20. Titik T berjarak 3 cm dari pusat O lingkaran radius 5 cm. Apakah T termasuk lingkaran? Apakah termasuk cakram tertutupnya?
21. Apakah jarak 2 m dan 200 cm sama? Jelaskan beda nilai numerik dan satuan.
22. Suatu model menyatakan jalan antara dua titik melalui lokasi ketiga berjarak 6+9 km. Apakah jarak lurus pasti 15 km? Tulis batas yang dapat dibuktikan dan kondisi kesamaan.
23. Jelaskan perbedaan antara bukti matematis ketaksamaan dan lima pengukuran segitiga yang terlihat cocok.
24. Gambarkan pasangan titik yang menunjukkan selisih antara posisi yang sama dan jarak dari origin yang sama.

## 12. Pembahasan latihan

1. Garis matematika memanjang tanpa batas pada dua arah. Ruas yang dipilih pada garis dapat memiliki panjang 5 cm; garis itu sendiri bukan ruas berhingga.
2. Garis tidak memiliki ujung, ruas memiliki A dan B, sinar dari B berawal di B dan melewati A tanpa berhenti di A.
3. Tidak; satu lokasi dapat dilalui banyak garis. Syarat aksioma adalah dua titik berbeda.
4. P berada pada g; Q tidak berada pada g.
5. Ruas AB=BA karena anggota titiknya sama. Sinar berbeda bila A dan B berbeda, karena titik awal dan arah berbeda.
6. Sejajar berbeda berarti tidak berimpit dan tidak memiliki titik bersama; berimpit berarti satu objek garis yang sama. Ya, Lang–Murrow memasukkan garis identik dalam konvensi paralel.
7. Bila kollinear, ketiga ruas berada pada garis yang sama sehingga tidak membatasi sebuah daerah segitiga nondegenerat.
8. Aksioma keunikan menyatakan satu garis melalui R dan S yang berbeda; kedua nama merujuk garis yang sama.
9. Tidak. Jika mempunyai titik bersama kedua yang berbeda, aksioma memaksa g=h, bertentangan dengan hipotesis.
10. Jika P=Q maka jarak nol; jika jarak nol maka P=Q.
11. Tidak. Panjang ialah besaran, sedangkan ruas adalah himpunan titik. Dua ruas terpisah bisa sama panjang.
12. B berada di antara A dan C. AB=3, BC=4, AC=7; 3+4=7.
13. Tidak. AB=9, BC=2, AC=7; lintasan via B total 11>7.
14. Salah; A=0, C=4, B=6 kollinear tetapi AB+BC=6+2=8>4. Persamaan memerlukan B pada ruas AC.
15. Dengan ketaksamaan segitiga dan bentuk kebalikannya, 7≤d(X,Z)≤15 m. Jika ketiga titik membentuk segitiga nondegenerat, batasnya ketat.
16. Ya dalam bidang Euclidean: 3+5>6, 3+6>5, 5+6>3.
17. Tidak. 5+6=11<12.
18. Tidak sebagai segitiga nondegenerat; 4+9=13, berarti titik tengah berada pada ruas kedua ujung.
19. d(P,Q)≤d(P,O)+d(O,Q)≤7+7=14 cm. Batas tercapai oleh dua titik ujung diameter.
20. Tidak pada lingkaran karena jaraknya tidak sama dengan 5 cm; ya berada pada cakram karena 3≤5.
21. Sama panjang karena 1 m=100 cm. Angka representasinya berubah bersama satuan.
22. Tidak. Batas bawah 9−6=3 km, batas atas 9+6=15 km. Nilai 15 tepat jika lokasi antara terletak pada ruas lurus kedua ujung.
23. Pengukuran memberikan observasi terbatas dengan ketidakpastian. Bukti matematis memerlukan alasan yang berlaku untuk seluruh objek yang memenuhi hipotesis dalam model yang ditetapkan.
24. Ambil koordinat −3 dan +3. Keduanya berjarak 3 dari origin tetapi posisi berbeda.

## 13. Evaluasi penguasaan

Kerjakan tanpa melihat pembahasan. Kunci terpisah tersedia pada [Bab 5.1 B §8](ch05-01b-distance-constructions.md#8-kunci-evaluasi-bab-51-buka-sesudah-kerjakan).

1. Buat diagram baru yang membedakan garis PQ, ruas PQ, sinar PQ, dan sinar QP. Beri alasan mengapa dua sinar terakhir berbeda.
2. Nyatakan aksioma garis melalui dua titik, uraikan keberadaan dan keunikan, lalu jelaskan kasus satu titik.
3. Berikan satu contoh dua ruas yang mempunyai panjang sama tetapi bukan objek yang sama. Bedakan kesetaraan ukuran dari kesamaan objek.
4. Nyatakan perbedaan konvensi paralel inklusif Lang–Murrow dan konvensi paralel dua garis berbeda.
5. Jika A=−5, C=4 dan B=−1 pada satu garis bilangan, buktikan persamaan jarak untuk ruas AC. Ulangi dengan B=6.
6. Jika tiga panjang sisi yang diusulkan 8, 11, dan 20 cm, tentukan kelayakan segitiga dan jelaskan hipotesis yang dilanggar.
7. Diberikan d(A,B)=9 dan d(B,C)=14, turunkan batas bawah dan atas d(A,C) dalam dua langkah terpisah.
8. Jelaskan mengapa tiga titik kollinear mungkin memenuhi ketaksamaan ketat pada sebuah urutan titik.
9. Jika dua titik M,N termasuk cakram radius r, buktikan batas d(M,N)≤2r. Apakah semua pasang titik mempunyai jarak 2r?
10. Pilih satu klaim dari materi ini. Tuliskan apakah ia definisi, aksioma yang dipilih, atau konsekuensi yang diturunkan, kemudian jelaskan bagaimana kita mengetahuinya.

Target minimal 8 dari 10 jawaban tepat, termasuk soal 2, 5, 7, dan 10. Jika gagal pada perbedaan kesetaraan objek dan ukuran, ulangi bagian 7. Jika gagal pada posisi titik antara dan kasus kesamaan, gambar garis bilangan sebelum menulis persamaan.

## 14. Ringkasan dan jembatan

Geometri tidak dimulai dengan hafalan luas bangun. Kita terlebih dahulu memerlukan objek, hubungan, ukuran, syarat, dan dasar pembuktian yang jelas. Setelah mengetahui bagaimana titik membentuk garis dan ruas, serta bagaimana jarak bekerja, kita siap membahas sudut.

**Lengkapi [Bab 5.1 B](ch05-01b-distance-constructions.md)** terlebih dahulu. **Bagian berikutnya: Bab 5.2 — Sudut, ukuran sudut, garis tegak lurus, dan penalaran pembuktian.** Baru setelah itu kita menyusun teorema tentang sudut dalam segitiga dan refleksi, serta membawa koordinat dan Pythagoras ke dalam model yang sama.

## Referensi

- **R8:** Serge Lang dan Gene Murrow, *Geometry: A High School Course*, edisi kedua, Springer, 1988. PDF yang diperiksa: Introduction hlm. ix–xii dan Bab 1 §1–§2 hlm. 1–12 (halaman PDF 9–24). Kredit: ide pedagogis, definisi garis/ruas/sinar, konvensi paralel, definisi segitiga, sifat jarak dan ketaksamaan, lingkaran/cakram, serta konstruksi. [Register lengkap](../../../REFERENCES.md#r8).
- **R1:** Serge Lang, *Basic Mathematics*, Bab 1 §1–§2 hlm. 5–11, sebagai jembatan garis bilangan, unit, serta pembuktian operasi bilangan. [R1](../../../REFERENCES.md#r1).
- **H5:** MacTutor History of Mathematics, [Earliest Known Uses of Some of the Words of Mathematics (G)](https://mathshistory.st-andrews.ac.uk/Miller/mathword/g/) dan [Earliest Uses of Symbols from Geometry](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/geometry/). Kredit sejarah istilah dan notasi.

Seluruh penjelasan naratif, gambar SVG, contoh numerik, lab pengamatan, soal dan pembahasan merupakan karya orisinal untuk Math-Machine, bukan salinan atau terjemahan dari buku R8.