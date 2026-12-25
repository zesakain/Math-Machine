# Bab 9.1 A — Dari aturan abstrak menuju mekanisme fisik

Sebuah aturan matematika tidak memiliki berat, suhu, atau volume. Sebuah komputer nyata memiliki semua itu.

Lalu bagaimana keduanya dapat berhubungan? Bagaimana kita memastikan bahwa perubahan suatu benda benar-benar menjalankan aturan, bukan kebetulan menyerupai satu contoh perhitungan?

Di bab ini kita akan memisahkan tiga hal:

- **Spesifikasi:** apa yang harus dihitung.
- **Realisasi:** keadaan fisik mana yang mewakili keadaan abstrak.
- **Mekanisme:** sebab fisik yang menjamin perpindahan keadaan sesuai aturan.

Tidak ada pekerjaan merakit perangkat di sini. Semua contoh mekanisme merupakan model ideal untuk menguji hubungan antara logika dan fisika.

## PCO09.01 — Implementasi fisik dan uji kontrafaktual

Jargon *implementasi* berasal dari keluarga kata Latin *implere*, memenuhi. Dalam komputasi, implementasi adalah realisasi suatu spesifikasi melalui mekanisme yang dapat menjalankan aturan spesifikasi itu.

### Dari tabel abstrak ke perubahan benda

Bayangkan sebuah mesin abstrak yang menyimpan satu bit. Kita beri nama keadaan internalnya $q$, masukan $u$, dan keluaran $v$. Semua bernilai 0 atau 1.

Aturannya: jika $u=0$, pertahankan keadaan; jika $u=1$, balik keadaan. Keluaran adalah keadaan baru.

```math
q' = q\oplus u,\qquad v=q'.
```

Simbol $\oplus$ berarti XOR, bernilai satu ketika dua bit berbeda.

| Keadaan awal | Masukan | Keadaan akhir | Keluaran |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

Tabel di atas belum menyebut benda apa pun. Ia dapat ditulis tanpa membangun mesin.

Sekarang bayangkan perangkat dengan penanda yang dapat berada pada posisi kiri atau kanan. Ada masukan berupa dua perintah: diam atau berpindah.

Tetapkan pengkodean:

```math
\begin{aligned}
\alpha(\text{kiri})&=0,\\
\alpha(\text{kanan})&=1,\\
\beta(\text{diam})&=0,\\
\beta(\text{pindah})&=1.
\end{aligned}
```

Jika perintah pindah memang menyebabkan penanda berpindah ke sisi lawan dan perintah diam mempertahankan posisinya, perangkat merealisasikan tabel tadi.

Namun penetapan kode saja belum cukup. Mekanisme harus menjamin bagaimana posisi berubah untuk masing-masing perintah.

### Membedakan keadaan konkret dan keadaan logis

Huruf $s$ akan kita pakai untuk keadaan fisik. Keadaan tersebut dapat mencakup posisi, bentuk, suhu, dan banyak rincian lain.

Huruf $q$ akan kita pakai untuk keadaan logis.

Pemetaan $\alpha$ mengubah deskripsi fisik menjadi keadaan logis. Kita tidak harus mempunyai satu keadaan fisik untuk tiap keadaan logis.

Misalnya, dalam model posisi ideal:

```math
\alpha(x)=
\begin{cases}
0,&0\le x\le 1,\\
1,&3\le x\le 4.
\end{cases}
```

Nilai $x=0.3$ dan $x=0.8$ berbeda secara fisik. Keduanya bernilai 0 secara logis.

Nilai $x=2$ sengaja tidak diberi kode. Ia merupakan keadaan di luar dua wilayah keadaan yang sah. Kita akan membedakan keadaan stabil dan keadaan sementara. Jika penanda bergerak melewati wilayah ini, kita mungkin baru membaca keluarannya setelah gerakan selesai.

Pemetaan seperti ini disebut **abstraksi**. Ia mengabaikan rincian yang tidak diperlukan oleh aturan yang sedang dibahas.

Yang penting: mengabaikan rincian tidak berarti meniadakan rincian tersebut. Suhu atau getaran yang terlalu besar dapat menyebabkan perangkat keluar dari wilayah keadaan sah.

### Persamaan kesesuaian

Tuliskan perubahan fisik dalam satu langkah dengan fungsi $F$. Untuk keadaan fisik $s$ dan perintah fisik $a$, keadaan baru adalah:

```math
s'=F(s,a).
```

Aturan abstrak mesin dituliskan dengan fungsi $\delta$.

```math
q'=\delta(q,u).
```

Jika masukan fisik didekode oleh $\beta$ dan keadaan fisik didekode oleh $\alpha$, kesesuaian memerlukan:

```math
\alpha(F(s,a))=\delta(\alpha(s),\beta(a)).
```

Kita dapat membaca persamaan ini melalui dua jalan.

1. Jalankan perubahan fisik dahulu, lalu baca nilai logis hasilnya.
2. Baca keadaan dan masukan awal sebagai simbol dahulu, lalu jalankan aturan abstraknya.

Kedua jalan harus menghasilkan keadaan logis yang sama.

Jika terdapat keluaran fisik $G(s,a)$ dan fungsi baca keluaran $\gamma$, kita juga memeriksa:

```math
\gamma(G(s,a))=\lambda(\alpha(s),\beta(a)).
```

Fungsi $\lambda$ menentukan keluaran yang diminta spesifikasi. Tidak selalu sama dengan $\delta$.

Kesesuaian ini dinilai pada seluruh keadaan dan masukan sah yang relevan. Jika domain sah terbatas, batas tersebut harus diumumkan.

### Dari satu langkah ke satu rangkaian

Andaikan perangkat merealisasikan perpindahan abstrak pada semua pasangan keadaan dan masukan sah.

Kita ingin membuktikan bahwa seluruh rangkaian perintah juga sesuai, selama semua keadaan perantara tetap sah.

Pada awal rangkaian, definisikan $q_0=\alpha(s_0)$. Misalkan sesudah langkah ke-$k$ kita sudah mempunyai kesesuaian:

```math
q_k=\alpha(s_k).
```

Terapkan masukan fisik $a_k$. Definisikan $u_k=\beta(a_k)$.

```math
\begin{aligned}
\alpha(s_{k+1})
&=\alpha(F(s_k,a_k))\\
&=\delta(\alpha(s_k),\beta(a_k))\\
&=\delta(q_k,u_k)\\
&=q_{k+1}.
\end{aligned}
```

Kesesuaian untuk rangkaian mengikuti induksi matematika.

Bukti ini juga memperlihatkan batasnya. Jika perangkat berhenti sebelum langkah berikutnya, atau masuk keadaan fisik yang tidak dapat didekode, asumsi induksi tidak lagi tersedia.

### Satu jejak bukan bukti implementasi

Kita menonton penanda selama empat langkah. Ia kebetulan berada di posisi:

```math
0,\quad 1,\quad 0,\quad 1,\quad 0.
```

Kita telah memasukkan perintah 1 setiap kali. Jejak itu cocok dengan mesin XOR tadi.

Tetapi bandingkan dua perangkat:

- Perangkat A berpindah hanya jika masukan bernilai 1.
- Perangkat B selalu berpindah, tanpa memperhatikan masukan.

Keduanya menghasilkan jejak sama untuk rangkaian masukan $1,1,1,1$.

Berikan masukan 0 dari keadaan awal 0.

```math
\begin{aligned}
\delta_A(0,0)&=0,\\
\delta_B(0,0)&=1.
\end{aligned}
```

Kedua perangkat kini berbeda.

Ini adalah uji **kontrafaktual**: pertanyaan tentang apa yang akan terjadi bila keadaan atau masukan yang berbeda diberikan. Awalan *kontra-* berasal dari Latin *contra*, melawan atau berlawanan. Dalam konteks ini, kita menguji alternatif terhadap kejadian yang sedang kita amati.

Tentu, kita tidak perlu menganggap setiap alternatif pasti dapat dipersiapkan. Perangkat yang mempunyai keadaan tak terjangkau dari keadaan awal tertentu harus dianalisis dengan asumsi domain yang jelas.

### Bukti dan pengujian nyata

Kita harus membedakan tiga tingkat klaim.

- **Satu pengamatan:** mesin berperilaku benar pada satu pelaksanaan.
- **Uji lengkap model terbatas:** seluruh kombinasi keadaan dan masukan yang tercantum telah diperiksa.
- **Jaminan mekanisme:** ada argumentasi yang menjelaskan mengapa perpindahan tersebut terjadi secara andal dalam batas operasi yang ditentukan.

Bahkan pemeriksaan empat baris tabel XOR tidak membuktikan bahwa seluruh keadaan mikroskopis perangkat selalu memenuhi aturan. Untuk mesin nyata, kita perlu mengetahui rentang fisik yang sah, waktu pembacaan, toleransi, dan kondisi lingkungan.

Epistemologi, yakni studi tentang dasar pengetahuan, memberi pertanyaan penting: apa yang membuat kita berhak mengatakan benda ini menjalankan komputasi?

Dalam kerangka Chalmers, jawabannya bukan sekadar kecocokan label. Hubungan sebab-akibat fisik perlu mencerminkan hubungan antar-keadaan yang ditentukan spesifikasi.

### Komputasi yang dipaksakan melalui label

Ambil sebuah jam yang jarumnya bergerak terus. Setelah kejadian selesai, kita pilih enam foto dan beri label:

```math
A,\quad B,\quad C,\quad A,\quad B,\quad C.
```

Dengan pelabelan ini, foto terlihat mengikuti mesin tiga keadaan yang berpindah $A\to B\to C\to A$.

Apakah ini membuktikan bahwa jam merealisasikan setiap mesin tiga keadaan yang kita inginkan? Tidak.

Kita baru menunjukkan kesesuaian satu rangkaian pengamatan. Belum ada alasan bahwa keadaan jam yang kita kelompokkan mempunyai hubungan kausal yang diperlukan untuk semua perpindahan mesin yang diklaim.

Seseorang bisa memberi label foto dengan cara berbeda setelah melihat hasil. Kebebasan ini tidak membuktikan bahwa jam dapat merespons masukan untuk menjalankan aturan yang baru.

Chalmers mengakui bahwa sistem dapat memenuhi spesifikasi yang sangat sederhana, misalnya model satu keadaan. Ia juga mengakui bahwa satu sistem dapat mempunyai beberapa deskripsi komputasi yang sah. Tetapi ia menolak kesimpulan bahwa setiap sistem fisik dengan demikian merealisasikan setiap komputasi tertentu.

Perbedaan ini penting. Pernyataan bahwa suatu benda memiliki keadaan fisik tidak sama dengan pernyataan bahwa benda itu mampu melakukan tugas komputasi arbitrer.

## PCO09.02 — Medium pembawa keadaan dan kemandirian material

Istilah *medium* berasal dari Latin *medium*, sesuatu yang berada di tengah. Dalam bahasan ini, medium adalah pembawa fisik bagi keadaan atau sinyal.

Bit tidak harus berupa tegangan listrik. Ia dapat diwujudkan melalui posisi mekanik, kontak elektromekanik, kondisi optik, atau keadaan tekanan dalam model ideal.

Namun kita tidak boleh menyimpulkan bahwa semua medium memiliki kecepatan, ketahanan, energi, atau biaya yang sama.

### Lima model ideal pembawa keadaan

Pertimbangkan contoh berikut. Ini bukan klaim bahwa seluruh perangkat dengan medium tersebut adalah komputer.

| Medium | Keadaan logis 0 | Keadaan logis 1 | Contoh mekanisme perubahan |
|---|---|---|---|
| Mekanik | penanda di kiri | penanda di kanan | perpindahan posisi |
| Elektromekanik | kontak terbuka | kontak tertutup | gerak kontak yang dikendalikan |
| Elektrik | tegangan dalam rentang rendah | tegangan dalam rentang tinggi | perubahan tegangan |
| Optik | intensitas dalam rentang rendah | intensitas dalam rentang tinggi | perubahan atau pengalihan cahaya |
| Fluida | tekanan dalam rentang rendah | tekanan dalam rentang tinggi | perubahan tekanan terkontrol |

Untuk masing-masing medium, kita masih perlu spesifikasi bagaimana keadaan berubah ketika menerima masukan.

Semua pembawa mungkin dapat mewakili dua nilai. Tidak otomatis semua dapat langsung melaksanakan seluruh operasi yang dibutuhkan.

Sebuah lampu menyala atau padam adalah pembawa dua keadaan yang mungkin. Kita tidak dapat menyebutnya sebagai implementasi mesin XOR sebelum ada mekanisme untuk menghasilkan dua keadaan berdasarkan masukan dan keadaan awal.

### Satu aturan, beberapa realisasi

Ambil aturan pembalik tanpa memori dengan satu masukan.

```math
y=\neg x.
```

Untuk model posisi, kita dapat mengartikan kiri sebagai 0 dan kanan sebagai 1. Suatu mekanisme pemindah posisi yang selalu mengeluarkan sisi lawan akan memenuhi aturan.

Untuk model cahaya, misalnya, logika 0 dan 1 didefinisikan oleh dua rentang intensitas. Model ideal pemroses sinyal dapat menghasilkan intensitas tinggi untuk masukan rendah, dan intensitas rendah untuk masukan tinggi.

Kita belum mengatakan bahwa kedua perangkat sama secara fisik. Kita hanya mengatakan bahwa kedua perangkat memenuhi spesifikasi logis yang sama melalui pengkodean masing-masing.

Istilah **kemandirian medium** atau *medium independence* menyatakan kemungkinan mempertahankan struktur komputasi ketika medium pelaksananya berubah.

Kemandirian ini bersyarat. Ia membutuhkan mekanisme dan pengkodean yang tepat.

### Pemisahan wilayah logis

Bayangkan sebuah pengukuran yang mempunyai satuan volt. Tentukan wilayah sah:

```math
\begin{aligned}
V_0&=[0,0.8]\ {\rm V},\\
V_1&=[2.2,3.0]\ {\rm V}.
\end{aligned}
```

Kita boleh membaca salah satu wilayah sebagai bit 0 dan yang lain sebagai bit 1.

Jika hasil pengukuran berada di $1.5$ V, ia tidak memenuhi syarat untuk salah satu wilayah sah. Kita tidak boleh memaksa pembacaan itu menjadi benar hanya untuk membuat uji lulus.

Angka di atas merupakan contoh matematika fiktif, bukan spesifikasi komponen elektronik sungguhan.

Pemisahan wilayah logis adalah salah satu alasan bahwa sebuah keadaan digital tidak harus merupakan satu nilai fisik yang persis. Medium dapat berubah secara kontinu, sedangkan pembacaan logis memilih salah satu kelas diskret.

### Batas ketelitian dan gangguan

Andaikan suatu keadaan logis 0 dipersiapkan pada $0.4$ V dan perubahan tak diinginkan dibatasi secara ideal oleh $\lvert e\rvert\le0.3$ V.

Setelah perubahan, nilai terletak dalam:

```math
0.1\le0.4+e\le0.7.
```

Seluruh rentang itu berada dalam $V_0$. Pembacaan 0 tetap sah berdasarkan asumsi model.

Sekarang misalkan gangguan dapat mencapai $0.6$ V. Salah satu nilai yang mungkin adalah $0.4+0.6=1.0$ V, di luar rentang sah.

Jadi kita kehilangan jaminan sebelumnya.

Ini bukan bukti peluang kesalahan tertentu. Batas absolut gangguan dan probabilitas gangguan merupakan model yang berbeda. Pembahasan peluang dan reliabilitas akan dilanjutkan pada Bab 10.

### Kode tidak selalu inheren

Dua posisi penanda dapat kita kodekan dengan dua cara.

```math
\begin{array}{c|cc}
&\text{kiri}&\text{kanan}\\
\alpha&0&1\\
\widetilde\alpha&1&0
\end{array}
```

Kedua kode di atas sah sebagai pemetaan, tetapi kita harus menguji ulang makna masukan dan keluaran sebagaimana didefinisikan.

Pertimbangkan mekanisme yang selalu memindah penanda ke kiri.

Dengan $\alpha$, hasil logis selalu 0. Dengan $\widetilde\alpha$, hasil logis selalu 1.

Mekanisme yang sama dapat memenuhi dua spesifikasi berdasarkan apa yang dimaksud kode. Tetapi tidak semua fungsi dapat diperoleh hanya dengan mengubah label.

Misalnya fungsi yang selalu menghasilkan satu nilai tidak dapat diubah menjadi fungsi identitas dua nilai melalui pertukaran kode bijektif. Kedua masukan tetap berakhir pada hasil fisik yang sama.

### Identitas abstrak bukan kesamaan biaya

Bayangkan dua realisasi pembalik.

Pada model pertama, operasi selesai dalam 2 satuan waktu. Pada model kedua, operasi selesai dalam 20 satuan waktu.

Jika keduanya direalisasikan dengan benar, hasil logisnya sama. Namun waktu penyelesaiannya berbeda.

Demikian pula penggunaan energi, ukuran perangkat, risiko gangguan, dan cara membaca keluaran dapat berbeda.

Karena itu, pilihlah tingkat penjelasan yang sesuai dengan pertanyaan:

- Untuk membuktikan identitas logika, pakai aturan abstrak.
- Untuk menilai kemampuan fisik, pakai model perangkat.
- Untuk menjelaskan kemungkinan media lain, tentukan kembali pengkodean dan hubungan kausal.

Piccinini menekankan bahwa digit pada suatu mesin dibedakan melalui peran yang dimainkan dalam mekanismenya. Bentuk fisik digit dapat berbeda, sedangkan mesin harus mampu membedakan jenis digit yang relevan dan menjalankan operasi yang sesuai.

Ini memberi alasan untuk menggunakan deskripsi abstrak. Tetapi kapasitas mesin tetap ditentukan oleh bagaimana komponen fisiknya bekerja sama.

## PCO09.03 — Struktur kombinatorial dan intervensi kausal

Istilah kombinatorial berhubungan dengan kata Latin *combinare*, menggabungkan. Sebuah keadaan kombinatorial tersusun dari beberapa keadaan komponen.

Mesin satu bit tadi dapat dideskripsikan cukup dengan satu label. Mesin yang lebih kompleks memerlukan lebih banyak bagian yang dapat dibedakan.

### Keadaan sebagai vektor

Bayangkan dua tempat penyimpanan bit. Kita tulis keadaan keseluruhan sebagai:

```math
\mathbf q=(a,b),\qquad a,b\in\{0,1\}.
```

Terdapat empat keadaan yang mungkin.

```math
(0,0),\quad (0,1),\quad (1,0),\quad (1,1).
```

Kita dapat menamai empat keadaan tersebut $A,B,C,D$. Tetapi nama itu menyembunyikan struktur dua komponen.

Sebagai contoh, ambil aturan:

```math
F(a,b,u)=(a\oplus u,b\oplus a).
```

Kedua komponen baru memakai nilai lama. Perhatikan bahwa komponen kedua menggunakan $a$ lama, bukan $a$ yang baru diubah.

Dari $(a,b)=(0,1)$ dengan $u=1$:

```math
\begin{aligned}
a'&=0\oplus1=1,\\
b'&=1\oplus0=1.
\end{aligned}
```

Keadaan berikutnya adalah $(1,1)$.

Jika kita salah memakai $a'$ dalam persamaan kedua, kita akan mendapatkan $(1,0)$. Ini aturan yang berbeda.

### Tabel perpindahan untuk semua masukan

| $a$ | $b$ | $u$ | $a'$ | $b'$ |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 |

Kita bisa mengganti pasangan bit dengan label tunggal dan membuat automata empat keadaan dari tabel ini.

Pada tingkat perilaku eksternal, kedua deskripsi dapat setara.

Akan tetapi, deskripsi berbentuk vektor memberi tahu kita lebih banyak: komponen pertama bergantung pada $a,u$, dan komponen kedua bergantung pada $a,b$.

Chalmers menyebut model dengan struktur seperti ini *combinatorial-state automaton* (CSA). Keadaan internal dinyatakan dalam komponen-komponen yang menyusun seluruh keadaan.

### Realisasi komponen

Bayangkan posisi dua penanda fisik $x,y$. Dekode masing-masing dengan $\alpha_1,\alpha_2$.

```math
\alpha(x,y)=(\alpha_1(x),\alpha_2(y)).
```

Suatu mekanisme yang hendak merealisasikan tabel perlu memenuhi perpindahan komponen dalam semua kondisi sah.

Jika perubahan posisi ditulis sebagai $x',y'$, syaratnya:

```math
\begin{aligned}
\alpha_1(x')&=\alpha_1(x)\oplus\beta(u_{\rm fisik}),\\
\alpha_2(y')&=\alpha_2(y)\oplus\alpha_1(x).
\end{aligned}
```

Salah satu cara untuk memperoleh deskripsi fisik berkomponen adalah menggunakan bagian-bagian perangkat yang dapat dibedakan dan memiliki keadaan sendiri. Tetapi sekadar memberi nama beberapa komponen tidak membuktikan bahwa struktur sebab-akibatnya sudah benar.

Perlu diperhatikan bahwa sistem tidak harus terpisah total antar-komponen. Interaksi kausal justru diperlukan untuk operasi seperti $b'=b\oplus a$.

### Intervensi kausal

Kata *intervensi* berasal dari Latin *intervenire*, datang di antara. Dalam studi kausalitas, intervensi berarti secara terkontrol mengubah suatu faktor untuk menilai akibatnya pada faktor lain.

Misalkan kita ingin menguji apakah komponen kedua benar-benar bergantung pada komponen pertama.

Persiapkan keadaan yang hanya berbeda pada $a$ dan pertahankan $b=0,u=0$.

```math
\begin{aligned}
F(0,0,0)&=(0,0),\\
F(1,0,0)&=(1,1).
\end{aligned}
```

Perubahan $a$ mengubah $b'$. Untuk spesifikasi ini, perbedaan tersebut memang harus ada.

Sekarang uji apakah $u$ langsung memengaruhi $b'$ pada satu langkah. Pertahankan $a=0,b=1$.

```math
\begin{aligned}
F(0,1,0)&=(0,1),\\
F(0,1,1)&=(1,1).
\end{aligned}
```

Masukan mengubah $a'$, tetapi tidak mengubah $b'$.

Apakah $u$ sama sekali tidak pernah memengaruhi komponen kedua? Jangan terburu-buru. Pada langkah berikutnya, $a'$ dapat menjadi masukan bagi $b''$. Jadi pengaruh tidak langsung dapat terjadi sepanjang rangkaian.

### Jejak identik, struktur berbeda

Pertimbangkan dua sistem berikut.

- Sistem A mempunyai dua komponen fisik dan mengubah keduanya menurut aturan vektor.
- Sistem B menyimpan satu label dari empat kemungkinan dan memindahkan label itu dengan tabel yang sama.

Jika pengkodean dan keluaran sama, kedua sistem dapat menunjukkan perilaku masukan-keluaran yang sama.

Apakah sistem B pasti merealisasikan struktur fisik dua komponen independen yang sama dengan sistem A? Tidak. Kesetaraan perilaku pada tingkat keadaan keseluruhan tidak otomatis membuktikan pemisahan fisik atau mekanisme yang sama.

Mengapa perbedaan ini penting? Kadang tujuan kita hanya memperoleh fungsi. Dalam hal itu, perilaku yang sama mungkin sudah mencukupi.

Namun jika tujuan kita menjelaskan bagaimana komponen bekerja atau apakah suatu gangguan lokal dapat dipulihkan secara terpisah, kita memerlukan struktur fisik yang lebih rinci.

Di sini kita membedakan **kesetaraan spesifikasi**, **kesetaraan perilaku**, dan **kesetaraan organisasi kausal**.

Ketiganya bukan sinonim.

### Banyak keadaan dan batas sumber daya

Jika ada $n$ komponen dengan masing-masing dua keadaan, jumlah kombinasi maksimum adalah:

```math
2^n.
```

Untuk delapan komponen, jumlahnya 256.

Jika terdapat satu bit masukan, tabel perpindahan penuh hingga 512 pasangan keadaan-masukan.

Kata maksimum penting. Beberapa kombinasi mungkin terlarang karena syarat fisik, invariant, atau kondisi awal. Invariant adalah sifat yang tetap benar sepanjang evolusi yang sah.

Misalnya, pada mesin dua bit dengan syarat $a=b$ yang dipertahankan oleh aturan, kombinasi yang sah hanya $(0,0)$ dan $(1,1)$.

Chalmers mengingatkan bahwa model keadaan kombinatorial dapat dinyatakan dengan vektor berhingga atau tak berhingga. Untuk membahas perangkat nyata, kita tidak dapat bebas menyulap penyimpanan tak berhingga. Perlu batas fisik dan aturan yang dapat ditentukan secara terbatas.

Secara khusus, kemampuan meniru setiap langkah dari suatu model matematis dalam jangkauan yang ditentukan tidak berarti perangkat tersebut memiliki memori tak berhingga.

### Menilai sebuah klaim implementasi

Gunakan lima pertanyaan ini ketika menemukan klaim bahwa suatu sistem fisik menjalankan komputasi:

1. Apakah spesifikasi abstraknya tertulis jelas?
2. Bagaimana keadaan dan masukan konkret didekode?
3. Apakah seluruh perpindahan yang diperlukan sesuai dengan spesifikasi, bukan hanya sebuah jejak?
4. Apakah organisasi komponen yang diklaim benar-benar didukung oleh mekanisme?
5. Apa batas sumber daya, kondisi operasi, serta kegagalan yang mungkin terjadi?

Jawaban untuk pertanyaan terakhir bisa mengubah validitas klaim. Sebuah perangkat mungkin benar dalam satu rentang kondisi namun gagal di luarnya.

Ini adalah cara untuk menjaga agar deskripsi komputasi dapat diuji, bukan sekadar diberi label.

## Latihan bertahap

### A. Mengenali aturan dan implementasi

1. Jelaskan perbedaan spesifikasi, medium, dan implementasi dengan satu contoh penanda kiri-kanan.
2. Untuk mesin XOR pada bagian pertama, hitung keadaan akhir bila keadaan awal 1 dan masukan 0.
3. Hitung keadaan dari awal 0 untuk rangkaian masukan $1,0,1,1$.
4. Hitung keadaan dari awal 1 untuk rangkaian masukan $0,0,1$.
5. Jika masukan selalu 0, apakah mesin XOR harus berpindah?
6. Jika masukan selalu 1 selama lima langkah, apakah keadaan akhir dari awal 0 sama dengan awal?
7. Mengapa satu jejak $0,1,0,1$ tidak menentukan apakah mesin membaca masukan?
8. Buat satu masukan yang membedakan mesin XOR dan mesin yang selalu berpindah.
9. Buat satu masukan yang membedakan mesin identitas keadaan dan mesin yang selalu menghasilkan 0, jika keadaan awal dapat dipilih.
10. Mengapa istilah kontrafaktual tidak berarti kita mengabaikan observasi nyata?

### B. Pemetaan dan konsistensi

11. Jika $\alpha(x)=0$ pada $[0,1]$ dan $\alpha(x)=1$ pada $[3,4]$, dekode $x=0.7$.
12. Dalam model sama, dekode $x=3.4$.
13. Apakah $x=2.1$ mempunyai kode sah?
14. Jika $F(0.7,a)=3.6$ dan masukan didekode sebagai 1, apakah perpindahan cocok dengan XOR?
15. Jika $F(3.4,a)=3.8$ dengan masukan 1, apakah perpindahan cocok dengan XOR?
16. Andaikan keadaan fisik $s$ berubah ke $s'$ dengan $\alpha(s)=0,\alpha(s')=0$ dan $\beta(a)=0$. Apakah aturan XOR dilaksanakan pada pasangan itu?
17. Beri contoh dua keadaan fisik yang berbeda tetapi mempunyai kode sama pada pemetaan interval soal 11.
18. Mengapa persamaan kesesuaian perlu mempunyai domain?
19. Jika persamaan kesesuaian terbukti untuk setiap pasangan sah dan keadaan selalu berada dalam domain, metode pembuktian apa yang memberi kesesuaian untuk setiap rangkaian berhingga?
20. Jika keluaran fisik salah meskipun keadaan berikutnya benar, apakah implementasi mesin dengan spesifikasi keluaran telah lulus?

### C. Medium dan batas operasi

21. Sebutkan lima jenis pembawa keadaan yang dibahas.
22. Mengapa sakelar yang memiliki dua posisi belum tentu mengimplementasikan mesin XOR?
23. Dalam model tegangan, apakah nilai $0.8$ V sah sebagai 0?
24. Apakah $2.2$ V sah sebagai 1?
25. Apakah $2.0$ V berada dalam wilayah logis sah?
26. Jika keadaan nominal 0.4 V dengan gangguan absolut maksimum 0.2 V, hitung interval hasil.
27. Untuk keadaan nominal 2.6 V dengan gangguan absolut maksimum 0.3 V, hitung interval hasil dan kode.
28. Dengan keadaan nominal 2.6 V, apakah gangguan maksimum 0.5 V menjamin kode 1?
29. Jika suatu benda selalu berakhir di kiri, hasil logis apa yang diberikan kode $\alpha$ (kiri=0) dan $\widetilde\alpha$ (kiri=1)?
30. Dapatkah pertukaran nama dua keadaan menjadikan mekanisme konstan sebagai identitas pada dua input berbeda?
31. Mesin A memerlukan 3 satuan waktu dan mesin B 12 satuan waktu untuk satu operasi yang sama. Berapa rasio waktu B terhadap A?
32. Apakah kesamaan hasil logis membuktikan kedua mesin mengonsumsi energi sama?
33. Jelaskan mengapa rentang keadaan digital dapat diwakili besaran fisik kontinu.
34. Jika dua pengukuran memiliki nilai sama tetapi terjadi pada suhu berbeda, apakah suhu boleh diabaikan dalam semua klaim implementasi?

### D. Struktur kombinatorial

Gunakan aturan $F(a,b,u)=(a\oplus u,b\oplus a)$ untuk soal 35–44.

35. Hitung $F(0,0,1)$.
36. Hitung $F(1,0,0)$.
37. Hitung $F(1,1,1)$.
38. Hitung $F(0,1,1)$.
39. Dari keadaan awal $(1,0)$, jalankan masukan 1, lalu 0.
40. Dari keadaan awal $(0,0)$, jalankan masukan 1, lalu 0.
41. Bandingkan $F(0,1,0)$ dan $F(1,1,0)$. Komponen kedua berubah atau tidak?
42. Bandingkan $F(1,0,0)$ dan $F(1,0,1)$. Apakah $u$ langsung mengubah komponen kedua?
43. Dengan keadaan awal $(0,0)$ dan masukan 1, apa hasil salah jika komponen kedua memakai $a'$ dan bukan $a$?
44. Jika $u=0$ terus dan keadaan awal $(1,0)$, bagaimana keadaan pada dua langkah berikutnya?
45. Berapa jumlah kombinasi maksimum tiga bit?
46. Berapa jumlah kombinasi maksimum tujuh bit dan dua masukan bit bebas?
47. Jika ada empat komponen dengan masing-masing tiga, dua, empat, dan lima keadaan, berapa jumlah kombinasi maksimum?
48. Pada mesin dua bit yang mempertahankan syarat $a=b$, berapa keadaan sah?
49. Apakah daftar empat label keadaan dapat membuktikan perangkat memiliki dua pembawa fisik independen?
50. Jelaskan hubungan antara pola komponen dan intervensi kausal.

## Pembahasan latihan

1. Spesifikasi menetapkan kapan posisi logis berubah; medium berupa penanda fisik; implementasi menyatukan pemetaan posisi dengan mekanisme yang mengikuti aturan.
2. $1\oplus0=1$.
3. $0\to1\to1\to0\to1$. Keadaan akhir 1.
4. $1\to1\to1\to0$. Keadaan akhir 0.
5. Tidak. Karena $q\oplus0=q$.
6. Tidak. Lima pembalikan memberi keadaan akhir 1.
7. Mesin yang selalu berpindah menghasilkan jejak sama ketika semua masukan 1. Alternatif masukan belum diuji.
8. Masukan 0 dari keadaan awal 0. XOR bertahan pada 0; mesin selalu berpindah menuju 1.
9. Pilih keadaan awal 1. Mesin identitas memberi 1, mesin konstan memberi 0.
10. Kontrafaktual melengkapi pengamatan: kita menilai apa yang akan terjadi bila kondisi lain yang sah diberikan, bukan mengabaikan apa yang sudah terjadi.
11. $0.7\in[0,1]$, maka kode 0.
12. $3.4\in[3,4]$, maka kode 1.
13. Tidak. Ia berada di luar kedua wilayah.
14. Ya. Keadaan logis berubah dari 0 menjadi 1 ketika masukan 1.
15. Tidak. XOR memerlukan $1\oplus1=0$, tetapi hasil fisik masih didekode sebagai 1.
16. Ya, untuk pasangan itu: $\delta(0,0)=0$.
17. Misalnya 0.2 dan 0.9. Keduanya berada dalam wilayah kode 0.
18. Tanpa domain tidak jelas keadaan fisik mana yang dapat dipersiapkan, diproses, atau didekode. Persamaan mungkin menyebut nilai di luar definisinya sendiri.
19. Induksi matematika terhadap panjang rangkaian.
20. Tidak. Spesifikasi mencakup kedua syarat: keadaan berikutnya dan keluaran.
21. Mekanik, elektromekanik, elektrik, optik, dan fluida.
22. Dua posisi menyediakan pembawa satu bit. XOR juga memerlukan hubungan perpindahan berdasarkan keadaan awal serta masukan.
23. Ya, batas interval termasuk.
24. Ya, batas bawah wilayah 1 termasuk.
25. Tidak. Nilai itu berada di antara kedua wilayah sah.
26. $[0.2,0.6]$ V, seluruhnya kode 0.
27. $[2.3,2.9]$ V, seluruhnya kode 1.
28. Tidak. Interval $[2.1,3.1]$ V melampaui wilayah 1.
29. Kode $\alpha$ menghasilkan 0; kode $\widetilde\alpha$ menghasilkan 1.
30. Tidak. Fungsi konstan tetap mempunyai hanya satu hasil meski hasil diberi nama baru. Identitas dua nilai mempunyai dua hasil.
31. $12/3=4$.
32. Tidak. Energi merupakan sifat realisasi fisik, bukan konsekuensi kesetaraan tabel logis.
33. Wilayah fisik dapat terdiri dari banyak nilai kontinu. Pemetaan seluruh nilai dalam satu wilayah ke simbol yang sama menghasilkan klasifikasi diskret.
34. Tidak selalu. Suhu dapat mengubah mekanisme, toleransi, atau laju perpindahan. Ia boleh diabaikan hanya bila pengabaiannya dibenarkan dalam rentang yang dinyatakan.
35. $(1,0)$.
36. $(1,1)$.
37. $(0,0)$.
38. $(1,1)$.
39. $(1,0)\to(0,1)\to(0,1)$.
40. $(0,0)\to(1,0)\to(1,1)$.
41. Hasil $(0,1)$ dan $(1,0)$. Ya, komponen kedua berubah dari 1 ke 0.
42. Hasil $(1,1)$ dan $(0,1)$. Komponen kedua tetap 1.
43. $a'=1$; penggunaan salah memberi $b'=0\oplus1=1$, sehingga hasil salah $(1,1)$. Hasil benar $(1,0)$.
44. $(1,0)\to(1,1)\to(1,0)$.
45. $2^3=8$.
46. Ada $2^7=128$ keadaan dan $2^2=4$ masukan, sehingga $128\cdot4=512$ pasangan.
47. $3\cdot2\cdot4\cdot5=120$.
48. Dua: $(0,0),(1,1)$.
49. Tidak. Empat label hanya menunjukkan jumlah keadaan dalam suatu deskripsi. Pemisahan komponen fisik memerlukan bukti tersendiri.
50. Deskripsi komponen menyatakan variabel mana yang memengaruhi perpindahan masing-masing komponen. Intervensi terkontrol memungkinkan kita membandingkan akibat perubahan satu variabel ketika yang lain tetap.

## Evaluasi mandiri

Kerjakan tanpa melihat pembahasan. Setiap soal bernilai 4 jika alasan atau langkahnya lengkap. Target awal ialah 32 dari 40, dengan soal 1, 5, 7, dan 9 tidak kosong. Jika belum mencapai target, kembali ke bagian yang sesuai.

1. Dua mesin memiliki jejak keluaran yang sama pada masukan $1,1,1$. Mesin A mengikuti $q'=q\oplus u$, B mengikuti $q'=\neg q$. Berikan uji yang membedakan keduanya dan jelaskan mengapa jejak awal tidak cukup.
2. Tuliskan persamaan kesesuaian fisik ke abstrak bagi perubahan keadaan, dan jelaskan setiap fungsi dalam persamaan.
3. Jika keadaan awal XOR 1, hitung seluruh jejak untuk masukan $1,1,0,1,0$.
4. Sebuah kode posisi menetapkan $[-2,-1]$ sebagai 0, $[1,2]$ sebagai 1. Perangkat bergerak dari $-1.3$ ke $-1.7$ ketika perintahnya dikode sebagai 1. Evaluasi spesifikasi XOR pada kejadian itu.
5. Buktikan bahwa kesesuaian satu langkah memperpanjang kesesuaian ke rangkaian masukan berhingga bila domain sah tetap terjaga.
6. Untuk model dua wilayah fisik $[0,2]$ dan $[6,8]$, berapa batas gangguan simetris terbesar dari nominal 7 yang menjamin tetap pada wilayah kedua? Jelaskan.
7. Jelaskan dengan contoh mengapa dua keadaan logis tidak selalu berarti perangkat memenuhi setiap aturan dua keadaan. Gunakan model mekanik dan optik ideal.
8. Untuk $F(a,b,u)=(a\oplus u,b\oplus a)$, hitung rangkaian masukan $1,0,1$ dari $(1,1)$.
9. Tunjukkan melalui dua perbandingan intervensi bahwa $a$ memengaruhi $b'$ pada fungsi soal 8, tetapi $u$ tidak memengaruhi $b'$ langsung. Jelaskan kemungkinan pengaruh tidak langsung.
10. Suatu sistem memiliki lima komponen biner dan satu komponen dengan tiga nilai; terdapat dua bit masukan bebas. Hitung jumlah maksimum keadaan dan pasangan keadaan-masukan. Apakah angka tersebut membuktikan sistem mampu mempersiapkan semuanya secara fisik?

## Pembahasan evaluasi

**1.** Dari keadaan awal 0, berikan 0. A menghasilkan $0\oplus0=0$, sedangkan B menghasilkan $\neg0=1$. Jejak awal tidak cukup karena pada masukan 1, kedua fungsi selalu sama. Uji alternatif menyingkap perbedaan.

**2.** Perubahan fisik dinyatakan dengan $F$, perpindahan abstrak dengan $\delta$, pembacaan keadaan fisik dengan $\alpha$, dan kode masukan dengan $\beta$.

```math
\alpha(F(s,a))=\delta(\alpha(s),\beta(a)).
```

Jalan fisik lalu abstraksi harus cocok dengan jalan abstraksi lalu perubahan menurut spesifikasi. Keadaan awal dan masukan mesti sah.

**3.** Jejaknya:

```math
1\to0\to1\to1\to0\to0.
```

Setiap masukan 1 membalik keadaan. Masukan 0 mempertahankannya.

**4.** Kedua posisi berada dalam wilayah kode 0. Masukan 1 seharusnya mengubah kode menjadi 1. Hasil fisik justru tetap kode 0, sehingga kejadian tersebut bertentangan dengan spesifikasi.

**5.** Pada awal rangkaian tentukan $q_0=\alpha(s_0)$. Misalkan $q_k=\alpha(s_k)$. Kesesuaian satu langkah memberi:

```math
\begin{aligned}
q_{k+1}
&=\delta(q_k,\beta(a_k))\\
&=\delta(\alpha(s_k),\beta(a_k))\\
&=\alpha(F(s_k,a_k))\\
&=\alpha(s_{k+1}).
\end{aligned}
```

Induksi memberi hasil untuk setiap panjang berhingga. Asumsi bahwa semua keadaan dan masukan berada dalam domain sah mutlak diperlukan.

**6.** Wilayah kedua mempunyai batas 6 dan 8. Jarak dari nominal 7 ke setiap batas adalah 1.

```math
[7-1,7+1]=[6,8].
```

Jadi batas terbesar ialah 1. Setiap batas yang lebih besar memungkinkan nilai di luar wilayah kedua.

**7.** Penanda mekanik kiri/kanan dapat membawa dua simbol; model optik rendah/tinggi juga dapat membawa dua simbol. Tetapi mekanisme yang hanya pernah memindahkan penanda ke kiri atau selalu mengurangi intensitas optik ke wilayah rendah menghasilkan fungsi konstan. Ia bukan pembalik dua keadaan. Kemampuan membawa simbol harus dibedakan dari kemampuan mentransformasinya.

**8.** Hitung dengan membaca kedua komponen lama pada tiap langkah.

```math
\begin{aligned}
F(1,1,1)&=(0,0),\\
F(0,0,0)&=(0,0),\\
F(0,0,1)&=(1,0).
\end{aligned}
```

Keadaan akhir $(1,0)$.

**9.** Pertahankan $b=0,u=0$; kemudian variasikan $a$.

```math
F(0,0,0)=(0,0),\qquad F(1,0,0)=(1,1).
```

Komponen kedua berubah.

Pertahankan $a=1,b=0$; variasikan $u$.

```math
F(1,0,0)=(1,1),\qquad F(1,0,1)=(0,1).
```

Komponen kedua sama pada langkah ini. Akan tetapi, masukan mengubah $a'$ dan itu dapat mengubah $b''$ pada langkah berikutnya.

**10.** Jumlah kombinasi maksimum keadaan internal:

```math
2^5\cdot3=96.
```

Ada empat kombinasi masukan. Maka maksimum jumlah pasangan:

```math
96\cdot4=384.
```

Ini hanya batas kombinatorial. Invariant, keterjangkauan, dan kemampuan menyiapkan keadaan fisik harus diuji terpisah.

## Rujukan dan batas cakupan

- K2 David J. Chalmers, *On Implementing a Computation*, Minds and Machines 4, hlm. 391–402, DOI [10.1007/BF00974166](https://doi.org/10.1007/BF00974166). Halaman 391–402 ditinjau melalui [naskah jurnal](https://zoo.cs.yale.edu/classes/cs471/13s/13s-papers/chalmers-computation.pdf#page=1). Bagian 2–3 (hlm. 392–396) mendasari pemetaan, perpindahan, dan model kombinatorial; Bagian 4–5 (hlm. 396–402) mendasari batas pembacaan jejak, relasi kausal, serta perbedaan komputasi dengan deskripsi semantik.
- K3 Gualtiero Piccinini, *Computers*, Pacific Philosophical Quarterly 89 (2008), hlm. 32–73, DOI [10.1111/j.1468-0114.2008.00309.x](https://doi.org/10.1111/j.1468-0114.2008.00309.x). Hlm. 32–36, khususnya Bagian 1, mendasari identitas digit melalui peran fungsional dan pembedaan mekanisme; lihat [PDF institusi penulis](https://profiles.umsl.edu/files/39808593/Computers.pdf). Bagian 3.5, hlm. 46–52, ditinjau pula melalui [salinan lengkap yang diunggah penulis](https://www.researchgate.net/publication/279265687_COMPUTERS); perbedaan komputasi analog dan digital akan dikembangkan pada bagian berikutnya.

Contoh XOR, posisi dan rentang tegangan fiktif, model optik dan fluida, aturan dua komponen, latihan dan pembahasan merupakan konstruksi pedagogis orisinal. Model medium tidak menyatakan bahwa semua benda dari medium tersebut adalah perangkat komputasi.

Bab ini belum menurunkan rangkaian transistor, organisasi prosesor, atau rancangan perangkat elektronik. Pemodelan analog dan hibrida, klasifikasi fungsi mekanistik, gangguan, serta biaya termodinamika mendapat bagian tersendiri.
