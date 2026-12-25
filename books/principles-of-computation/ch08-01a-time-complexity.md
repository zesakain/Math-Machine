# Bab 8.1 A — Mengukur biaya komputasi

Sebuah prosedur mungkin benar untuk semua masukan, tetapi terlalu lambat ketika ukuran masukan bertambah. Di bagian ini kita belajar menyatakan perbedaan itu secara matematis. Kita tidak akan menggunakan hasil pengukuran perangkat tertentu sebagai pengganti pembuktian.

Prasyaratnya adalah mesin Turing, pengodean bahasa, induksi, logaritma, dan graf dasar. Tujuannya: memahami mengapa suatu batas biaya berlaku, bukan sekadar menghafal nama kelas kompleksitas.

## PCO08.01 — Model biaya, ukuran masukan dan sumber daya

### Dari jawaban benar menuju biaya

Sebuah keputusan adalah jawaban ya atau tidak. Sebuah algoritme keputusan harus berhenti dengan jawaban tepat pada setiap masukan yang sah. Pernyataan tersebut belum mengatakan berapa banyak langkah yang diperlukan.

Istilah *kompleksitas* berakar pada bahasa Latin *complexus*, sesuatu yang terjalin. Dalam teori komputasi, kita memberi istilah itu makna khusus: kebutuhan sumber daya sebagai fungsi ukuran masukan.

Tetapkan dahulu model. Pada mesin Turing deterministik, satu langkah berarti satu transisi sesuai definisi mesin. Pada model RAM (random-access machine), satu langkah dapat berarti membaca, menulis, atau mengoperasikan kata mesin dengan ukuran yang telah ditetapkan. Tidak ada alasan untuk menghitung dua model itu sebagai satu perangkat yang sama.

Jika $M$ berhenti pada semua kata $w$, tulis $t_M(w)$ untuk jumlah langkah. Untuk setiap panjang dengan paling sedikit satu masukan yang sedang dipertimbangkan, definisikan waktu terburuk:

```math
T_M(n)=\max_{|w|=n}t_M(w).
```

Kata *terburuk* berarti maksimum, bukan perkiraan pesimistis. Untuk alfabet berhingga, ada paling banyak $|\Sigma|^n$ kata panjang $n$, sehingga maksimum tersebut ada bagi mesin pemutus.

Biaya terbaik mengganti maksimum dengan minimum. Biaya rata-rata memerlukan distribusi probabilitas yang dinyatakan eksplisit. Tanpa distribusi, kita tidak boleh menyatakan suatu rata-rata.

Ruang $S_M(n)$ mengukur jumlah maksimum sel kerja yang digunakan, bukan jumlah langkah. Sebuah mesin dapat berulang kali memakai kembali sel yang sama. Apakah pita masukan dibaca saja dan dikecualikan dari ruang kerja harus dicantumkan dalam model; pembahasan lanjut ada pada bagian ruang.

### Contoh: pemindaian dengan berhenti dini

Ambil bahasa kata biner yang mengandung simbol $1$. Mesin memeriksa setiap simbol dari kiri ke kanan. Saat menemukan $1$, ia menerima. Jika sampai penanda akhir tanpa menemukannya, ia menolak.

Gunakan model yang memerlukan satu langkah membaca tiap simbol serta satu langkah membaca penanda akhir bagi masukan tanpa $1$. Pada kata $1000$, biaya satu. Pada $0000$, biaya lima.

Untuk panjang $n\ge 1$, biaya terbaik satu dan terburuk $n+1$. Jika setiap kata sama mungkin, peluang membaca sedikitnya simbol ke-$j$ adalah $2^{-(j-1)}$ untuk $1\le j\le n+1$. Biaya rata-rata adalah jumlah peluang tersebut:

```math
\mathbb E[t_M]=\sum_{j=1}^{n+1}2^{-(j-1)}
=2-2^{-n}.
```

Kita memperoleh fungsi terburuk yang tumbuh linear dan rata-rata yang kurang dari dua pada distribusi itu. Distribusi yang memberi peluang satu pada kata semua nol menghasilkan rata-rata $n+1$.

### Nilai numerik tidak sama dengan panjang representasi

Untuk bilangan asli positif $N$, representasi biner tanpa nol awal memiliki panjang

```math
n=\lfloor\log_2N\rfloor+1.
```

Sebagai contoh, $N=128$ memerlukan delapan bit. Representasi unary dengan satu simbol per satuan memerlukan 128 simbol.

Jika algoritme menjalankan satu iterasi per satuan $N$, biaya berdasarkan panjang unary adalah linear. Berdasarkan panjang biner, nilai $N$ dapat mendekati $2^n$; waktu terburuk untuk prosedur itu eksponensial.

Jangan menyimpulkan bahwa masalahnya sendiri selalu memerlukan eksponensial. Prosedur menghitung bit paritas bilangan biner, misalnya, dapat langsung melihat bit terakhir (atau memindai sampai akhir jika akses pita hanya berurutan). Tidak perlu melakukan $N$ iterasi.

Dua representasi yang dapat diterjemahkan bolak-balik dalam waktu polinomial dan panjang polinomial memungkinkan perbandingan kelas waktu polinomial. Unary ke biner mudah dipadatkan, tetapi biner ke unary bisa menuntut keluaran eksponensial. Karena itu, perbandingan tersebut tidak berlaku begitu saja.

### Berapa biaya satu operasi?

Kita tidak menganggap penambahan atau perkalian dua bilangan bulat yang panjangnya tak terbatas sebagai satu langkah gratis. Jika kata mesin dibatasi $b$ bit, penjumlahan kata dapat diberikan biaya satu pada model RAM kata. Bilangan $k b$ bit membutuhkan beberapa kata, dan pengoperasiannya perlu dihitung.

Pada model bit dengan prosedur penjumlahan sekolah, dua bilangan panjang paling banyak $n$ bit dapat dijumlahkan dalam $O(n)$ operasi bit. Perkalian sekolah memerlukan $O(n^2)$ operasi bit. Ini adalah batas algoritme tertentu, bukan batas bawah bagi semua algoritme perkalian.

Dengan demikian, tuliskan tiga hal sebelum membandingkan: masalah dan representasi, model langkah, serta apakah yang diukur kasus terburuk, rata-rata, atau terbaik.

## PCO08.02 — Notasi asimtotik dan pembuktian batas

### Definisi dengan kuantor

Istilah *asimtotik* bersumber dari bahasa Yunani yang menunjuk pada gagasan mendekati. Di sini kita membandingkan laju pertumbuhan fungsi ketika $n$ menjadi besar. Tidak berarti bahwa dua fungsi harus berdekatan secara numerik.

Misalkan $f,g:\mathbb N\to\mathbb R_{\ge 0}$ dan $g(n)>0$ untuk semua $n$ yang cukup besar.

```math
f\in O(g)\iff
\exists c>0\ \exists n_0\ \forall n\ge n_0:\quad f(n)\le c g(n).
```

```math
f\in\Omega(g)\iff
\exists c>0\ \exists n_0\ \forall n\ge n_0:\quad f(n)\ge c g(n).
```

```math
\begin{aligned}
f\in\Theta(g)\iff{}&
\exists c_1,c_2>0\ \exists n_0\ \forall n\ge n_0:\\
&c_1g(n)\le f(n)\le c_2g(n).
\end{aligned}
```

Huruf besar $O$ adalah batas atas, bukan persamaan angka; $\Omega$ batas bawah, dan $\Theta$ batas dua sisi. Ungkapan informal $f=O(g)$ lazim dipakai, tetapi secara logis $O(g)$ adalah himpunan fungsi.

Batas ketat dalam arti rasio mempunyai kuantor berbeda:

```math
\begin{aligned}
f\in o(g)&\iff
\forall \varepsilon>0\ \exists n_0\ \forall n\ge n_0:
 f(n)\le\varepsilon g(n),\\
f\in\omega(g)&\iff
\forall c>0\ \exists n_0\ \forall n\ge n_0:
 f(n)\ge cg(n).
\end{aligned}
```

Karena $g$ akhirnya positif, dua kondisi terakhir setara dengan rasio $f/g$ masing-masing menuju nol dan menuju tak hingga.

### Menunjukkan konstanta nyata

Ambil $f(n)=7n^2+3n+4$. Untuk $n\ge1$, kita mempunyai $n\le n^2$ dan $1\le n^2$. Maka

```math
7n^2\le f(n)\le14n^2.
```

Ambil $c_1=7,c_2=14,n_0=1$. Ini merupakan pembuktian penuh bahwa $f\in\Theta(n^2)$.

Sebaliknya, untuk membuktikan $n^2\notin O(n)$, andaikan ada $c,n_0$ yang memenuhi definisi. Pilih bilangan bulat $n>\max(c,n_0)$. Maka $n^2>cn$, kontradiksi.

Perhatikan perbedaan metode. Untuk membuktikan batas atas kita memberikan saksi konstanta. Untuk menyangkalnya kita harus dapat melawan setiap pilihan konstanta.

### Pertumbuhan, jumlah dan komposisi

Mengganti basis logaritma dari $a$ ke $b$ ($a,b>1$) hanya mengalikan faktor positif yang tetap:

```math
\log_a n=\frac{\log_b n}{\log_b a}.
```

Akibatnya $\log_a n\in\Theta(\log_b n)$.

Untuk fungsi nonnegatif $f,g$, jumlahnya berada di antara maksimum dan dua kali maksimum:

```math
\max(f(n),g(n))\le f(n)+g(n)
\le 2\max(f(n),g(n)).
```

Jadi $f+g\in\Theta(\max(f,g))$. Tidak perlu mengasumsikan salah satu fungsi selalu lebih besar.

Dua blok berurutan dengan biaya paling banyak $a(n)$ dan $b(n)$ memberikan biaya paling banyak jumlahnya. Jika satu blok berulang $m(n)$ kali dan setiap iterasi memerlukan paling banyak $a(n)$, biaya total paling banyak $m(n)a(n)$. Batas bawah produk memerlukan jaminan tambahan bahwa cukup banyak iterasi benar-benar mahal pada masukan yang sama.

Untuk pengelompokan menjadi dua bagian, biaya $T(n)=2T(n/2)+n$, dengan $n=2^k,T(1)=1$, menghasilkan $n$ biaya kerja di tiap tingkat pohon. Ada $k$ tingkat internal dan $n$ daun berbiaya satu, sehingga

```math
T(n)=n\log_2 n+n.
```

Tidak semua pengulangan bertingkat berbiaya kuadrat. Jika panjang jangkauan iterasi dalam adalah $i$ pada iterasi luar ke-$i$, jumlahnya $\sum_{i=1}^n i=n(n+1)/2$; jika iterasi dalam selalu menggandakan pencacah sampai $n$, jumlahnya $O(\log n)$ per iterasi.

### Mengurutkan laju pertumbuhan

Sebagai contoh, $n\log n\in o(n^2)$ sebab $\log n/n\to0$. Setiap pangkat tetap $n^k$ lebih lambat daripada $a^n$ untuk $a>1$. Salah satu bukti: rasio suku berturut-turut dari $u_n=n^k/a^n$ mendekati $1/a<1$; akhirnya $u_{n+1}\le q u_n$ dengan $q<1$, sehingga $u_n\to0$.

Pertumbuhan faktorial bahkan mengalahkan eksponensial tetap: rasio $a^{n+1}/(n+1)!$ terhadap $a^n/n!$ adalah $a/(n+1)$, akhirnya kurang dari $1/2$.

Jangan mengurutkan fungsi yang tidak diketahui hanya dari grafik beberapa titik. Sebuah fungsi yang adalah $n$ pada bilangan genap dan $n^2$ pada bilangan ganjil berada di $O(n^2)\cap\Omega(n)$, tetapi bukan $\Theta(n)$ ataupun $\Theta(n^2)$.

## PCO08.03 — Waktu mesin Turing dan simulasi model

### Satu masalah, beberapa prosedur

Pertimbangkan bahasa $L=\{a^m b^m:m\ge0\}$, yang berbeda dari bahasa dengan jumlah $a$ dan $b$ sama tetapi urutannya bebas.

Prosedur satu pita pertama memeriksa bahwa semua $a$ mendahului semua $b$. Kemudian ia menandai satu $a$ yang belum ditandai, berjalan menuju satu $b$ yang belum ditandai, menandainya dan kembali ke awal. Bila satu sisi habis terlalu awal, tolak. Bila keduanya habis, terima.

Invariannya setelah $j$ putaran: tepat $j$ simbol pada masing-masing blok ditandai dan urutan awal telah diperiksa. Invarian adalah pernyataan yang tetap benar tiap putaran; ia menjadi alasan kebenaran, bukan hanya nama teknik.

Untuk panjang $n=2m$, paling banyak $m$ putaran penuh, masing-masing $O(n)$ langkah pada model satu pita. Maka $O(n^2)$. Pada kata seimbang dengan blok panjang, prosedur tetap kembali dan menyilang blok untuk setiap pasangan, sehingga $\Omega(n^2)$ bagi prosedur tersebut. Ini tidak membuktikan semua mesin untuk bahasa $L$ memerlukan waktu kuadrat.

Prosedur satu pita lain memakai pemeriksaan paritas dan pembagian dua berulang. Setelah uji urutan, tiap sapuan menghitung paritas jumlah simbol aktif di kedua blok melalui keadaan berhingga. Hapus atau tandai setiap simbol aktif bernomor genap, sehingga tersisa kira-kira separuh; kita dapat memilih mempertahankan simbol genap agar tepat $\lfloor m/2\rfloor$ tersisa.

Jika paritas dua blok berbeda, tolak. Jika keduanya sama, jumlah awal sama tepat ketika jumlah setengahnya sama. Berhenti menerima jika kedua blok tidak menyisakan simbol aktif.

Bukti kebenaran memakai identitas:

```math
p=2\lfloor p/2\rfloor+(p\bmod2).
```

Dua bilangan sama jika dan hanya jika paritas dan hasil bagi bulatnya sama. Setiap sapuan menempuh rentang paling banyak $n$, dan jumlah sapuan paling banyak $1+\lfloor\log_2 n\rfloor$ untuk $n\ge1$. Diperoleh $O(n\log n)$.

Kata kosong diterima pada uji awal. Urutan seperti $abab$ tetap ditolak walaupun hitungannya sama. Catatan sumber MIT menyebut batas bawah satu pita tertentu untuk bahasa ini, tetapi bab ini tidak membuktikan teorema batas bawah itu.

### Mesin dua pita

Pada mesin dua pita, salin satu penanda ke pita kerja setiap membaca $a$. Ketika mulai membaca $b$, gerakkan kepala kerja ke kiri dan konsumsi satu penanda per $b$. Pastikan urutan $a^*b^*$ dan eksaknya jumlah penanda.

Langkah kerja hanya maju sepanjang masukan dan bolak arah sekali pada pita penanda. Waktunya $O(n)$, bahkan $\Theta(n)$ untuk prosedur ini pada kata seimbang. Ruang pita kerja $O(n)$.

Jadi angka langkah mentah memang bergantung model. Yang masih bisa dipertahankan adalah hubungan matematis antara model.

### Simulasi sebagai pembuktian biaya

Istilah simulasi berasal dari Latin *simulare*, menggambarkan atau meniru. Simulasi tidak hanya mengeluarkan hasil yang sama; kita perlu menunjukkan hubungan konfigurasi yang membuat setiap langkah mesin sumber dapat ditirukan.

Sebuah mesin satu pita bisa merepresentasikan pita-pita mesin $k$-pita dengan blok atau jalur yang dipisahkan, menyertakan penanda posisi masing-masing kepala. Nilai $k$ tetap karena mesin sumber tetap.

Untuk menyimulasikan satu transisi:

1. Sapukan daerah representasi untuk mengumpulkan simbol di semua posisi kepala.
2. Hitung transisi sesuai aturan mesin sumber dalam kendali berhingga.
3. Sapukan lagi untuk menulis simbol dan memindahkan penanda kepala. Jika perlu memperpanjang satu blok, geser representasi dengan biaya sebesar panjangnya.

Jika mesin sumber memakai paling banyak $t(n)$ langkah, daerah yang perlu direpresentasikan panjangnya $O(n+t(n))$. Alasan: dalam satu langkah setiap kepala bergerak paling jauh satu sel; jumlah pita adalah konstanta.

Satu langkah simulasi menghabiskan $O(n+t(n))$ langkah. Inisialisasi dapat dikerjakan dalam $O(n^2)$ dengan representasi sederhana. Maka total batas:

```math
O(n^2+t(n)(n+t(n))).
```

Jika $t(n)\ge n$, batasnya menjadi $O(t(n)^2)$. Mesin satu pita sendiri merupakan kasus khusus mesin banyak pita. Dengan demikian waktu polinomial dipertahankan oleh simulasi dua arah tersebut. Waktu linear mentah tidak selalu dipertahankan.

Model RAM yang wajar juga perlu aturan tentang ukuran kata, alamat, dan biaya melakukan operasi. Pernyataan bahwa suatu model dapat disimulasikan dengan overhead polinomial memerlukan pengodean serta konstruksi yang memenuhi aturan tersebut. Mesin yang boleh mengolah bilangan arbitrer atau menjawab pertanyaan tak terhitung dalam satu langkah bukan otomatis model biaya yang wajar.

## PCO08.04 — Kelas P, keterjangkauan dan pemrograman dinamis

### Mendefinisikan kelas

Huruf $P$ berasal dari *polynomial time*, waktu polinomial. Secara formal,

```math
P=\bigcup_{k\ge1}\mathrm{TIME}(n^k).
```

Di sini $\mathrm{TIME}(h(n))$ berarti bahasa yang diputuskan oleh mesin Turing deterministik dengan waktu terburuk $O(h(n))$. Gabungan mencakup semua derajat tetap, bukan derajat yang boleh bertambah sesuai masukan.

Dua akibat berguna:

- Untuk menunjukkan bahasa berada di $P$, cukup membangun satu mesin pemutus benar dan membuktikan batas polinomial.
- Menunjukkan satu algoritme lambat tidak menunjukkan bahasa berada di luar $P$. Bahkan gagal menemukan algoritme cepat belum membuktikan ketidakadaannya.

Contoh dengan batas $O(n^{100})$ tetap termasuk polinomial, meski tidak otomatis layak dipakai. Jadi kelas $P$ bukan jaminan latensi praktis.

### Masalah keterjangkauan

Pada graf berarah berhingga, pertanyaan keterjangkauan (*reachability*) adalah apakah ada lintasan dari simpul $s$ ke $t$. Gunakan representasi daftar simpul dan matriks ketetanggaan $v\times v$. Ini adalah representasi eksplisit; graf tersirat yang jauh lebih besar membutuhkan analisis lain.

Algoritme penandaan:

1. Tandai $s$.
2. Periksa semua pasangan $(u,w)$; jika $u$ sudah ditandai dan ada busur $u\to w$, tandai $w$.
3. Ulangi sampai satu sapuan tidak membuat tanda baru.
4. Terima tepat bila $t$ ditandai.

Buktikan dua arah. Pertama, setiap simpul bertanda terjangkau dari $s$: mula-mula hanya $s$ (lintasan panjang nol); setiap tanda berikutnya menambah satu busur pada lintasan yang telah diketahui. Kedua, jika algoritme berhenti, tidak ada busur dari simpul bertanda ke yang belum ditandai. Induksi sepanjang setiap lintasan dari $s$ membuktikan ujungnya bertanda.

Pada model akses kata yang dapat menangani indeks $O(\log v)$ bit, satu sapuan $O(v^2)$ pemeriksaan. Setiap sapuan yang mengubah tanda menambah paling sedikit satu simpul, sehingga paling banyak $v$ sapuan termasuk yang terakhir: $O(v^3)$ pemeriksaan dan $O(v)$ tanda. Dengan representasi matriks eksplisit panjangnya sedikitnya $v^2$, waktu itu polinomial dalam panjang masukan. Bahkan jika pembacaan matriks di mesin Turing perlu dicari dengan pemindaian, overhead yang terbatas polinomial masih menghasilkan anggota $P$.

Sebagai contoh, graf mempunyai busur $s\to b,b\to c,a\to t,c\to a$. Urutan penandaan bisa berbeda tergantung urutan sapuan; keadaan akhir selalu $\{s,b,c,a,t\}$.

Berbeda dengan lintasan biasa, lintasan Hamilton meminta mengunjungi setiap simpul tepat sekali. Algoritme mencoba semua urutan simpul memberi batas atas faktorial kali biaya pemeriksaan polinomial. Kita belum menyimpulkan batas bawah faktorial, maupun menyatakan bahwa masalah itu tidak berada di $P$.

### Pemrograman dinamis: menggunakan kembali hasil bagian kecil

Pemrograman dinamis (*dynamic programming*) adalah cara menyimpan solusi submasalah yang saling bertumpang tindih. Historisnya istilah *programming* merujuk pada penyusunan rencana, bukan khusus menulis kode.

Contoh penting adalah keputusan keanggotaan tata bahasa bebas konteks. Misalkan tata bahasa sudah dalam bentuk normal Chomsky (CNF): aturan untuk kata tidak kosong berbentuk $A\to BC$ atau $A\to a$. Untuk kata kosong, periksa secara terpisah apakah simbol awal boleh menghasilkan $\epsilon$.

Untuk kata $w=w_1\cdots w_n$, definisikan nilai Boolean

```math
D(A,i,j)=[A\Rightarrow^*w_i\cdots w_j].
```

Nilai satu berarti derivasi tersebut ada. Untuk $i=j$, langsung periksa aturan $A\to w_i$.

Untuk $i<j$, akar pohon derivasi harus memakai suatu aturan $A\to BC$. Terdapat titik pemisah $k$ sehingga bagian kiri dihasilkan $B$ dan bagian kanan dihasilkan $C$.

```math
D(A,i,j)=
\bigvee_{A\to BC}
\bigvee_{k=i}^{j-1}
\left(D(B,i,k)\land D(C,k+1,j)\right).
```

Isi tabel berdasarkan panjang interval yang meningkat. Kedua interval yang dirujuk selalu lebih pendek. Kebenaran dibuktikan dengan induksi atas panjang: aturan terminal menangani satu simbol; aturan biner membagi setiap derivasi panjang lebih dari satu, dan sebaliknya dua derivasi yang ditemukan dapat digabungkan memakai aturan $A\to BC$.

Contoh CNF buatan kita sendiri: $S\to XY,\ X\to a,\ Y\to ZW,\ Z\to b,\ W\to c$. Untuk $abc$, tabel satu simbol memberi $X$ pada posisi 1, $Z$ pada posisi 2, $W$ pada posisi 3. Interval $[2,3]$ memberi $Y$, lalu interval $[1,3]$ memberi $S$. Untuk $acb$, pasangan terminal pada interval terakhir tidak mengikuti aturan $Y\to ZW$, sehingga $S$ tidak muncul.

Jika ada $r$ aturan biner dan $q$ variabel, tabel mempunyai $O(qn^2)$ entri. Menguji setiap titik pemisah dan aturan biner memerlukan $O(r n^3)$ pemeriksaan; pengisian terminal tambahkan biaya $O(r_1 n)$ dengan $r_1$ aturan terminal. Untuk tata bahasa tetap, batas waktu $O(n^3)$ pada model akses tabel; jika tata bahasa juga masukan dalam CNF, jumlah aturan dan variabel ikut diperhitungkan secara polinomial. Konversi dari tata bahasa umum memerlukan argumen tersendiri; algoritme ini tidak mengasumsikan semua representasi tata bahasa langsung memiliki aturan CNF.

Keterjangkauan dan tabel ini sama-sama menyimpan fakta baru yang sah. Kita dapat membuktikan bahwa semua fakta yang diperlukan akan ditemukan. Itulah dasar epistemik dari klaim keanggotaan $P$.

## Kredit dan batas sumber

- MIT OpenCourseWare, 18.404J Theory of Computation, Fall 2020, [Lecture 12](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/7278be637b3ba371d16c9dd574705e23_MIT18_404f20_lec12.pdf), PDF pp. 2–9, 10–11: ukuran masukan, notasi asimtotik, tiga prosedur bahasa seimbang, simulasi polinomial dan keterjangkauan.
- MIT OpenCourseWare, 18.404J, [Lecture 14](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/45e2fd621349cfd7c9faf93a6ba134a3_MIT18_404f20_lec14.pdf), PDF pp. 3–6 dan 7–10: pentingnya pengodean biner/unary, keanggotaan CFG dalam waktu polinomial melalui tabel. Pembahasan nondeterminisme dan reduksi disediakan pada bagian berikutnya.
- Definisi, pembuktian, contoh dan latihan di bab ini disusun ulang secara mandiri; bukan salinan teks kuliah. Batas bawah khusus mesin satu pita, biaya perangkat keras nyata, serta teorema kelas NP tidak diklaim terbukti di bagian ini.

## Latihan bertingkat

Kerjakan tanpa membuka kunci. Gunakan definisi dan pembuktian, bukan semata tabel pertumbuhan. Untuk soal waktu, sebutkan apakah hasil merupakan batas suatu prosedur atau batas masalah.

### Tingkat 1 — Model dan ukuran

1. Berapa panjang biner tanpa nol awal dari 63?
2. Berapa panjang unary dan biner dari 65?
3. Untuk biner panjang enam, berapa nilai terbesar yang mungkin?
4. Prosedur melakukan $3N+2$ langkah pada bilangan bernilai $N$. Nyatakan batas terburuk terhadap panjang unary.
5. Ulangi soal 4 untuk panjang biner.
6. Untuk kata biner panjang tiga, mesin berhenti pada $1$ pertama atau membaca penanda akhir. Tuliskan biaya untuk masing-masing kata secara leksikografis.
7. Hitung biaya terburuk dan terbaik pada soal 6.
8. Hitung rata-rata jika kedelapan kata sama mungkin.
9. Hitung rata-rata jika $000$ memiliki peluang $1/2$ dan $100$ memiliki peluang $1/2$.
10. Sebuah mesin menulis ulang sel kerja yang sama sebanyak $n^3$ kali. Apakah perlu ruang $\Theta(n^3)$? Jelaskan.
11. Apakah penjumlahan dua bilangan masing-masing satu juta bit otomatis berbiaya satu pada RAM kata 64 bit?
12. Prosedur menerjemahkan biner $N$ menjadi $N$ simbol unary. Beri batas bawah jumlah simbol keluaran berdasarkan panjang $n$.

### Tingkat 2 — Membuktikan pertumbuhan

13. Berikan saksi $c,n_0$ untuk $9n+6\in O(n)$.
14. Berikan saksi dua sisi untuk $2n^3+5n+1\in\Theta(n^3)$.
15. Buktikan $8n^2\notin O(n)$ dengan kuantor, tanpa rasio.
16. Buktikan $4n+1\in o(n^2)$ dengan rasio.
17. Apakah $3n\in o(n)$? Jelaskan.
18. Buktikan $n^4\in\omega(n^2)$.
19. Apakah $n\in O(n^2)$ dan $n^2\in\Omega(n)$?
20. Bandingkan $\log_3 n$ dan $\log_9 n$ menggunakan $\Theta$.
21. Klasifikasikan $n^2+5n\log_2 n$.
22. Klasifikasikan jumlah $\sum_{i=1}^{n}2i$.
23. Sebuah pencacah dimulai dari 1 dan dikalikan 3 hingga melampaui $n$. Berapa kali perkalian untuk $n=30$?
24. Nyatakan laju jumlah perkalian pada soal 23 untuk $n\to\infty$.
25. Untuk $n=2^k$, selesaikan $T(n)=2T(n/2)+2n,\ T(1)=3$.
26. Definisikan $f(n)=n^3$ untuk genap dan $n$ untuk ganjil. Apakah $f\in \Theta(n^3)$?
27. Berturut-turut ada blok $O(n^2)$ dan $O(n^4)$. Beri batas atas gabungan; apakah pasti $\Theta(n^4)$?
28. Buktikan $n^5\in o(3^n)$ dengan rasio berurutan.
29. Buktikan $5^n\in o(n!)$.
30. Prosedur mempunyai dua cabang biaya $n$ dan $n^3$; cabang kedua hanya bisa dipilih pada panjang genap. Beri batas atas umum dan jelaskan mengapa bukan $\Theta(n^3)$ untuk semua panjang jika waktu tepat tersebut.

### Tingkat 3 — Mesin dan simulasi

31. Dari kata $\epsilon, aabb, abb, ba, aaabbb, abab$, pilih anggota $\{a^m b^m:m\ge0\}$.
32. Untuk $aaaabbbb$, berapa putaran pasangan prosedur pertama?
33. Tunjukkan invarian penandaan pasangan setelah tiga putaran pada kata tersebut.
34. Berapa hasil bagi dan paritas 13 dan 11 setelah satu tahap pembagian dua?
35. Perlihatkan tahap pembagian dua yang akhirnya membedakan 10 dan 6.
36. Apa yang terjadi pada uji paritas untuk jumlah 8 dan 8 sampai keduanya nol?
37. Mengapa kata $abba$ tidak boleh diterima hanya karena hitungan sama?
38. Sebuah prosedur satu pita melakukan paling banyak $n/2$ sapuan berbiaya $4n+3$. Beri batas atas.
39. Prosedur kedua melakukan paling banyak $1+\lfloor\log_2 n\rfloor$ sapuan berbiaya $5n$. Beri batas atas.
40. Mengapa prosedur dua pita dapat memakai waktu linear, tetapi ini bukan kontradiksi terhadap biaya kuadrat prosedur satu pita?
41. Untuk $t(n)=\Theta(n^3)$, beri batas atas yang dihasilkan simulasi satu pita kuadrat.
42. Untuk $t(n)=\Theta(n)$, apakah simulasi kuadrat menjamin waktu linear? Jelaskan.
43. Mengapa konstanta jumlah pita dalam pembuktian simulasi penting?
44. Apakah algoritme $O(2^n)$ untuk suatu masalah membuktikan bahwa masalah itu tidak berada di $P$?

### Tingkat 4 — Keterjangkauan dan tabel

45. Graf memiliki busur $1\to2,2\to4,4\to2,3\to1$. Dari 1, simpul mana yang dapat dicapai?
46. Pada graf soal 45, dapatkah 1 mencapai dirinya? Mengapa?
47. Graf $v=8$ diperiksa dengan sapuan semua 64 pasangan dan paling banyak delapan sapuan. Berapa batas pemeriksaan?
48. Beri alasan aturan penandaan tidak pernah menandai simpul yang tidak terjangkau.
49. Jika simbol awal tidak menghasilkan kata kosong dan tata bahasa tidak mempunyai aturan kosong, apakah tabel CNF menerima $\epsilon$?
50. Untuk CNF $S\to AA,\ A\to x$, tentukan keanggotaan $x,xx,xxx$.
51. Untuk CNF $S\to AB,\ A\to x,\ B\to y$, isi entri yang benar pada kata $xy$.
52. Dengan kata panjang empat, berapa banyak interval tidak kosong $[i,j]$?
53. Untuk interval $[2,5]$, sebutkan semua titik pemisah $k$ yang sah.
54. CNF tetap memiliki 12 aturan biner. Untuk $n=5$, berapa pasangan interval dan titik pisah yang diperiksa jika semua aturan diuji pada setiap kemungkinan pemisah? Hitung termasuk faktor 12.
55. Jelaskan mengapa tabel derivasi harus diisi menurut panjang interval, bukan sekadar urutan posisi awal.

## Evaluasi mandiri

Nilai empat poin per soal: satu poin untuk membaca asumsi dengan benar, dua poin untuk penalaran dan satu poin untuk kesimpulan. Target awal 32/40; ulangi bagian yang belum dikuasai sebelum melanjutkan.

E1. Prosedur memproses bilangan $N$ dengan $N^2$ iterasi. Masukan unary panjang $n$ atau biner panjang $n$ tanpa nol awal. Tentukan waktu terburuk dengan dua pengodean dan jelaskan apakah masalah terbukti sulit.

E2. Tunjukkan $3n^3+10n^2+7\in\Theta(n^3)$ dengan saksi eksplisit. Lalu sangkal keanggotaan dalam $O(n^2)$.

E3. Dua fungsi biaya $n^2$ dan $n^2\log_2n$. Beri relasi $O,\Omega,o,\omega$ yang sesuai dari fungsi pertama terhadap kedua.

E4. Untuk kata seimbang dengan panjang $2m$, prosedur A memindai seluruh pita $m$ kali, prosedur B memindai pita $\lfloor\log_2m\rfloor+1$ kali. Nyatakan laju masing-masing dan jelaskan ruang lingkup klaim.

E5. Simulasikan secara konseptual satu transisi dua pita: pita pertama membaca $a$, pita kedua membaca $0$; tulis $b$ pada pita pertama, $1$ pada kedua, gerakkan kepala pertama ke kanan, kedua ke kiri. Jelaskan data simulasi dan tiga tahapnya.

E6. Mesin tiga pita memutus bahasa dalam $O(n^2+n)$ langkah. Buktikan adanya pemutus satu pita polinomial dari teorema simulasi dengan syarat yang tepat.

E7. Graf mempunyai busur $s\to p,p\to q,r\to s,q\to t$. Buktikan hasil penandaan dari $s$ dan mengapa $r$ tidak bertanda. Berikan batas waktu matriks untuk graf dengan $v$ simpul.

E8. Untuk CNF $S\to AC,\ C\to BB,\ A\to x,\ B\to y$, isilah fakta derivasi relevan untuk $xyy$ dan $yxy$. Jelaskan mengapa cukup memakai subinterval.

E9. Tunjukkan banyak pasangan interval dan pemisah dalam algoritme tabel untuk panjang $n$ adalah $\binom{n+1}{3}$. Gunakan pemilihan tiga batas yang berbeda; jelaskan biaya dengan $r$ aturan.

E10. Seorang rekan menyatakan: "Perkalian bilangan biner sebarang bernilai satu langkah. Algoritme lain menjalankan $n^{80}$ langkah, jadi bukan $P$. Karena mencoba semua lintasan Hamilton menghabiskan faktorial, tidak mungkin ada algoritme polinomial." Perbaiki ketiga klaim dan jelaskan cara sah membuktikan keanggotaan $P$.

## Kunci latihan

### Tingkat 1

1. Enam, sebab $32\le63<64$.
2. Unary 65; biner tujuh, sebab $64\le65<128$.
3. $2^6-1=63$.
4. $3n+2\in\Theta(n)$.
5. Nilai terbesar $2^n-1$. Biaya terburuk $3(2^n-1)+2=3\cdot2^n-1\in\Theta(2^n)$.
6. Urutan $000,001,010,011,100,101,110,111$: biaya $4,3,2,2,1,1,1,1$.
7. Terburuk empat, terbaik satu.
8. $(4+3+2+2+1+1+1+1)/8=15/8$.
9. $(4+1)/2=5/2$.
10. Tidak; jika satu-satunya sel kerja yang dipakai adalah sel itu, ruang satu. Waktu penulisan tetap $n^3$. Jika perlu pencacah untuk menghitung pengulangan, ruang pencacah ikut dihitung; pertanyaan tidak mengasumsikan pencacah gratis.
11. Tidak. Masing-masing bilangan memerlukan sedikitnya $\lceil10^6/64\rceil=15625$ kata 64 bit. Aturan biaya satu berlaku per operasi kata, bukan pada seluruh bilangan.
12. Sedikitnya $2^{n-1}$ simbol; biaya menulis keluaran eksplisit satu simbol per langkah juga $\Omega(2^n)$.

### Tingkat 2

13. Ambil $n_0=1,c=15$: $9n+6\le15n$.
14. Untuk $n\ge1$, $2n^3\le2n^3+5n+1\le8n^3$. Ambil $c_1=2,c_2=8,n_0=1$.
15. Andaikan $8n^2\le cn$ untuk semua $n\ge n_0$. Pilih $n>\max(n_0,c/8)$, sehingga $8n>c$; kontradiksi.
16. $(4n+1)/n^2=4/n+1/n^2\to0$.
17. Tidak, rasionya konstan tiga, bukan nol.
18. Rasio $n^4/n^2=n^2\to\infty$.
19. Ya dan ya; untuk $n\ge1$ berlaku $n\le n^2$.
20. $\log_3 n=2\log_9 n$, sehingga keduanya satu kelas $\Theta$.
21. $\Theta(n^2)$; karena $\log_2n\le n$ untuk bilangan bulat $n\ge1$, jumlah berada di antara $n^2$ dan $6n^2$.
22. $2n(n+1)/2=n(n+1)\in\Theta(n^2)$.
23. Empat perkalian: $1\to3\to9\to27\to81$.
24. Untuk $n\ge1$, $\lfloor\log_3n\rfloor+1\in\Theta(\log n)$.
25. Setiap tingkat internal mempunyai biaya $2n$, ada $\log_2 n$ tingkat; daun berjumlah $n$, masing-masing biaya tiga. Jadi $T(n)=2n\log_2n+3n$.
26. Tidak. Pada subsekuens ganjil, $f/n^3=1/n^2\to0$, sehingga batas bawah positif tetap mustahil.
27. $O(n^4)$, tetapi tidak pasti $\Theta(n^4)$; keduanya mungkin berbiaya aktual linear.
28. Untuk $u_n=n^5/3^n$, $u_{n+1}/u_n=(1+1/n)^5/3\to1/3$. Akhirnya rasio paling besar $1/2$, maka $u_n\to0$.
29. Untuk $v_n=5^n/n!$, $v_{n+1}/v_n=5/(n+1)$, akhirnya paling besar $1/2$. Maka $v_n\to0$.
30. $O(n^3)$; pada panjang ganjil hanya biaya $n$ sehingga rasio terhadap $n^3$ mendekati nol pada subsekuens ganjil.

### Tingkat 3

31. $\epsilon,aabb,aaabbb$.
32. Empat putaran berhasil menandai pasangan, diikuti pemeriksaan akhir.
33. Tepat tiga $a$ dan tiga $b$ telah ditandai; tersisa satu simbol masing-masing, urutan blok semula sah.
34. $13=2(6)+1$ dan $11=2(5)+1$. Paritas sama, hasil bagi berbeda.
35. $10,6$ sama-sama genap, hasil bagi $5,3$ sama-sama ganjil, hasil bagi berikutnya $2,1$ paritas berbeda. Tolak.
36. $8\to4\to2\to1\to0$ untuk kedua sisi. Paritas pada tiap tahap sama; terima.
37. Bahasa mengharuskan semua $a$ mendahului semua $b$. Simbol $a$ terakhir melanggar itu.
38. Paling banyak $(n/2)(4n+3)=2n^2+3n/2\in O(n^2)$.
39. $5n(1+\lfloor\log_2n\rfloor)\in O(n\log n)$ untuk $n\ge2$.
40. Mesin dua pita mempertahankan penanda kerja terpisah dan tidak perlu menyilang seluruh masukan untuk setiap pasangan. Prosedur satu pita yang telah ditulis tetap berbiaya kuadrat; model dan prosedur berbeda.
41. $O(t(n)^2)=O(n^6)$.
42. Tidak. Batas yang dijamin $O(n^2)$; mungkin ada simulasi atau algoritme lain yang lebih cepat.
43. Data simbol yang dibaca dari semua kepala dapat disimpan dalam kendali berhingga jika jumlah pita tetap. Faktor $k$ tidak tumbuh bersama $n$. Jika $k$ ikut tumbuh, model dan analisis overhead harus diubah.
44. Tidak. Ini hanya batas atas dari suatu prosedur; algoritme lain bisa polinomial.

### Tingkat 4

45. $\{1,2,4\}$. Tidak ada busur keluar dari himpunan ini menuju 3.
46. Ya, lintasan panjang nol dari 1 ke dirinya sendiri. Definisi keterjangkauan mengizinkannya.
47. $64\cdot8=512$ pemeriksaan.
48. Tanda pertama adalah $s$. Setiap tanda berikutnya mengikuti busur dari simpul yang sudah terjangkau; menyambung lintasan memberi bukti keterjangkauan.
49. Tidak; uji kata kosong menolak.
50. Hanya $xx$ diterima. $S$ harus menghasilkan dua $A$; setiap $A$ menghasilkan tepat satu $x$.
51. $D(A,1,1)$, $D(B,2,2)$, $D(S,1,2)$ benar; entri lain salah.
52. $4+3+2+1=10$.
53. $k=2,3,4$.
54. Banyak pemisah untuk panjang 2,3,4,5 berturut-turut $4\cdot1,3\cdot2,2\cdot3,1\cdot4$. Jumlah 20, maka $12\cdot20=240$ pemeriksaan aturan dan pemisah.
55. Setiap aturan biner bergantung pada dua interval yang lebih pendek. Jika urutan hanya posisi awal, interval panjang bisa dihitung sebelum interval kanan yang diperlukan. Urutan panjang memastikan semua prasyarat tersedia.

## Kunci evaluasi

E1. Unary: $N=n$, sehingga waktu $\Theta(n^2)$. Biner: nilai terbesar $2^n-1$, sehingga biaya terburuk $(2^n-1)^2\in\Theta(4^n)$. Kedua hasil mengukur prosedur, bukan ketidakadaan algoritme lain.

E2. Untuk $n\ge1$,

```math
3n^3\le3n^3+10n^2+7\le20n^3.
```

Pilih $c_1=3,c_2=20,n_0=1$. Jika fungsi berada di $O(n^2)$, ada $c$ sedemikian sehingga $3n^3\le cn^2$ akhirnya; pilih $n>c/3$ yang juga melewati ambang, kontradiksi.

E3. Untuk $n\ge2$, $n^2/(n^2\log_2n)=1/\log_2n\to0$. Jadi fungsi pertama berada di $o$ dan $O$ fungsi kedua, bukan $\Omega$ dan bukan $\omega$ fungsi kedua. Sebaliknya fungsi kedua berada di $\omega$ dan $\Omega$ fungsi pertama.

E4. Dengan model yang menyatakan setiap pemindaian penuh berbiaya $\Theta(m)$, A berbiaya $\Theta(m^2)$ dan B $\Theta(m\log m)$ untuk $m\ge2$. Panjang masukan $n=2m$, sehingga laju sama dalam $n$. Ini bukan batas bawah atas semua algoritme bahasa tersebut.

E5. Representasi memuat dua blok beserta posisi kepala masing-masing. Sapuan baca mengumpulkan pasangan simbol $(a,0)$. Kendali berhingga menentukan tulisan $(b,1)$ dan arah $(R,L)$. Sapuan tulis mengganti simbol dan memindahkan penanda; jika penanda harus melampaui batas representasi, perluas blok dan rekam sel kosong. Dengan demikian representasi baru cocok dengan konfigurasi setelah satu transisi asli.

E6. Ambil batas polinomial $\tau(n)=C(n^2+n+1)\ge n$ yang membatasi waktu aktual. Konstruksi simulasi berbiaya $O(\tau(n)^2)=O(n^4)$ untuk $n\ge1$; tetap memutus bahasa yang sama karena simulasi cocok per konfigurasi. Konstanta jumlah pita dan alfabet tetap. Ini menunjukkan adanya pemutus satu pita polinomial.

E7. Dari $s$, urutan lintasan $s,p,q,t$ menandai empat simpul tersebut. Busur $r\to s$ tidak membantu bergerak dari $s$ ke $r$, dan tidak ada busur masuk ke $r$. Penandaan akhir adalah $\{s,p,q,t\}$. Pemeriksaan semua pasangan paling banyak $v^2$ per sapuan dan paling banyak $v$ sapuan, sehingga $O(v^3)$ pemeriksaan.

E8. Untuk $xyy$, $A$ benar pada posisi 1, $B$ pada posisi 2 dan 3. Aturan $C\to BB$ memberi $D(C,2,3)$, kemudian $S\to AC$ memberi $D(S,1,3)$. Untuk $yxy$, $A$ hanya benar pada posisi 2, $B$ pada posisi 1 dan 3; tidak ada dua $B$ bersebelahan, sehingga $C$ tidak diperoleh dan $S$ tidak diperoleh. Akar aturan biner selalu membagi interval menjadi dua bagian berurutan, jadi semua pilihan derivasi dicakup oleh tabel subinterval.

E9. Pada kata panjang $n$, gunakan batas antarsimbol bernomor $0,\ldots,n$. Interval $[i,j]$ dengan pemisah $k$ bersesuaian satu-satu dengan tiga batas $i-1<k<j$. Ada $\binom{n+1}{3}=(n+1)n(n-1)/6$ pilihan. Menguji $r$ aturan pada tiap tripel memberi $O(rn^3)$ pemeriksaan. Untuk $n<2$ tidak ada pemisah; aturan terminal diurus terpisah.

E10. (1) Operasi pada bilangan tak terbatas tidak boleh diberikan biaya satu tanpa mendefinisikan model yang dapat dipertanggungjawabkan; ukuran kata dan biaya bit harus disebut. (2) Derajat $80$ tetap konstanta, sehingga $O(n^{80})$ polinomial, meski mungkin tidak praktis. (3) Pencarian faktorial hanya batas atas suatu algoritme, bukan bukti tidak adanya algoritme lebih cepat. Keanggotaan $P$ dibuktikan dengan pemutus deterministik yang benar untuk semua masukan sah, berhenti, dan mempunyai batas waktu polinomial dalam panjang pengodean pada model yang sesuai.

