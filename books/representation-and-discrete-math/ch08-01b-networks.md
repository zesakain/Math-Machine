# Bab 8.1 B — Jaringan routing dan kongesti

Bayangkan delapan pesan yang masing-masing memiliki alamat tujuan berbeda. Kita ingin menyusun jalur agar pesan-pesan itu dapat melewati jaringan.

Kita tidak sedang membangun perangkat jaringan nyata. Kita mempelajari model diskret ideal: sebuah graf yang memiliki simpul sakelar, terminal masukan, terminal keluaran, serta jalur yang boleh digunakan. Model ini memungkinkan kita membuktikan batas kapasitas tanpa bergantung pada suatu produk.

## RDI08.08 — Routing permutasi dan metrik jaringan

*Routing* berarti pemilihan rute. *Permutation routing* menyatakan bahwa ada $N$ terminal masukan dan $N$ terminal keluaran. Setiap masukan memerlukan tepat satu keluaran, dan semua keluaran muncul tepat sekali.

Kebutuhan rute diwakili permutasi $\pi$ atas $\{0,\ldots,N-1\}$. Masukan $i$ harus menuju keluaran $\pi(i)$.

Contoh $N=4$, dengan permutasi $\pi=(2,0,3,1)$ berarti:

```math
0\mapsto2,\quad1\mapsto0,\quad 2\mapsto3,\quad3\mapsto1.
```

Pernyataan ini menentukan permintaan, belum menentukan lintasan.

Kita memakai tiga ukuran jaringan.

**Ukuran sakelar.** Jumlah simpul sakelar internal; terminal eksternal tidak dihitung sebagai sakelar.

**Diameter masukan-keluaran.** Maksimum jarak minimum antara satu terminal masukan dan satu terminal keluaran, dihitung dalam sisi. Dua sisi sambungan terminal ke jaringan ikut dihitung. Pada jaringan berlapis yang semua rutenya memiliki panjang tetap, ukuran ini langsung sama dengan panjang rute itu.

**Kongesti.** Dari kata Latin *congerere*, menumpuk bersama. Untuk sebuah permutasi dan pilihan satu jalur per permintaan, hitung jumlah jalur yang melewati setiap sakelar. Kongesti routing adalah maksimum hitungan tersebut.

Sebuah permutasi dapat mempunyai banyak pilihan routing. Definisikan $c(\pi)$ sebagai kongesti minimum atas semua routing yang sah. Kongesti jaringan dalam kasus terburuk:

```math
C=\max_{\pi} c(\pi).
```

Urutan maksimum dan minimum penting. Kita mencari permintaan yang paling sulit, tetapi tetap mengizinkan pemilihan routing terbaik untuk permintaan itu.

Jika sebuah jaringan memiliki beberapa jalur opsional, routing buruk yang menumpuk di satu sakelar belum membuktikan $C$ besar. Untuk membuktikan batas bawah $C\ge k$, tunjukkan suatu permutasi yang setiap routingnya memerlukan sekurang-kurangnya $k$. Untuk membuktikan batas atas $C\le k$, berikan konstruksi routing bagi setiap permutasi dengan maksimum $k$.

Dalam bab ini terminal hanya menghubungkan satu masukan dan satu keluaran ke jaringan. Kita menghitung kongesti per sakelar, bukan per sisi. Rute sederhana dipilih tanpa mengulang sakelar; pengulangan tidak membantu menurunkan beban dalam model ini.

**Epistemologi.** Kongesti satu berarti rute-rute dapat disusun saling bebas pada sakelar. Ia tidak sendiri membuktikan perangkat sungguhan menyelesaikan transfer dalam satu siklus, satu mikrodetik, atau suatu waktu tertentu. Penjadwalan fisik, protokol, kapasitas tautan, buffering dan ukuran pesan bukan bagian model.

## RDI08.09 — Jaringan pohon biner dan array

Pertama, jaringan pohon biner lengkap dengan $N=2^n$, $n\ge1$. Ada akar, dua anak setiap sakelar internal, dan $N$ daun. Setiap daun memiliki satu terminal masukan dan satu terminal keluaran eksternal.

Jumlah sakelar per tingkat berturut-turut $1,2,4,\ldots,N$. Jumlahnya:

```math
1+2+\cdots+2^n=2^{n+1}-1=2N-1.
```

Dua daun dari subpohon akar yang berbeda memiliki jarak $2n$ sisi di dalam pohon. Tambah dua sisi terminal. Diameter:

```math
D=2n+2=2\log_2N+2.
```

Untuk setiap permintaan, routing unik karena di pohon terdapat satu lintasan sederhana antar simpul. Ambil permutasi yang menukar seluruh daun pada subpohon kiri dengan seluruh daun pada subpohon kanan, misalnya, tukar indeks $i$ dengan $i+N/2$ modulo $N$. Semua $N$ rute harus melalui akar. Maksimum tidak pernah melebihi $N$ karena jumlah rute memang $N$. Jadi kongesti kasus terburuk ialah $N$.

Contoh $N=8$: 15 sakelar, diameter 8 sisi, kongesti terburuk 8.

Kedua, jaringan array (*susunan*) persegi $N$ baris dan $N$ kolom. Kita memakai model berarah dari kiri ke kanan dan dari atas ke bawah: masukan $i$ terhubung ke sakelar $(i,1)$, keluaran $j$ terhubung dari sakelar $(N,j)$.

Ada $N^2$ sakelar. Routing suatu masukan $i$ menuju keluaran $j$ dapat bergerak horizontal pada baris $i$ sampai kolom $j$, kemudian turun pada kolom $j$.

Jumlah sisi:

```math
1+(j-1)+(N-i)+1=N+j-i+1.
```

Maksimumnya terjadi pada masukan baris 1, keluaran kolom $N$, sehingga diameter $2N$. Jalur terpendek tidak dapat mengurangi jumlah langkah horizontal dan vertikal yang diperlukan.

Untuk permutasi, setiap baris memiliki paling banyak satu segmen horizontal karena hanya ada satu masukan pada baris tersebut. Setiap kolom memiliki paling banyak satu segmen vertikal karena tujuan berbeda. Karena itu sebuah sakelar dilalui oleh paling banyak dua rute (segmen yang sama hanya dihitung sebagai satu rute). Ini membuktikan batas atas $C\le2$.

Untuk $N\ge2$, pilih permutasi yang mengirim baris 1 ke kolom $N$ dan baris 2 ke kolom 1. Rute kedua wajib bergerak di kolom 1 dari baris 2 sampai akhir karena tidak dapat kembali ke kiri. Rute pertama dapat menghindari kolom 1 pada baris 2 bila bergerak ke kanan dahulu; jadi pasangan ini *tidak* langsung memberikan batas bawah.

Pilih sebaliknya baris 1 menuju kolom 1, dan baris 2 menuju kolom 2. Rute pertama wajib melewati $(2,1)$, yang juga merupakan sakelar pertama rute kedua. Perluas dengan identitas untuk baris lain. Maka ada permutasi yang memerlukan kongesti minimal dua. Jadi $C=2$ untuk $N\ge2$. Untuk $N=1$, $C=1$.

Perbandingan: jaringan pohon menggunakan sakelar lebih sedikit dan diameter logaritmik, tetapi kongesti terburuk besar. Array menggunakan banyak sakelar dan diameter linear, tetapi kongesti terburuk tetap dua. Tidak ada satu metrik yang mewakili seluruh trade-off.

## RDI08.10 — Jaringan butterfly dan batas kongesti

Nama *butterfly* (kupu-kupu) berasal dari bentuk persilangan sisi antara dua tingkat. Kita mendefinisikannya tanpa gambar.

Ambil $N=2^n$. Setiap tingkat $k=0,1,\ldots,n$ mempunyai satu sakelar untuk setiap string biner sepanjang $n$ bit. Dari tingkat $k$ ke $k+1$, rute boleh mengganti bit posisi $k+1$, atau mempertahankannya. Bit lain tidak berubah.

Terminal masukan $s$ terhubung ke sakelar tingkat 0 berlabel $s$. Terminal keluaran $t$ terhubung dari sakelar tingkat $n$ berlabel $t$.

Untuk mencapai label $t$ dari label $s$, setiap bit harus dibuat benar saat melewati tingkat yang dapat mengubahnya. Tidak ada kesempatan mengubah bit yang sama kemudian. Karena itu rute antara $s,t$ unik.

Label pada tingkat $k$ terdiri dari prefiks (bagian awal) keluaran $t$ sepanjang $k$ bit, disusul sufiks (bagian akhir) masukan $s$ sepanjang $n-k$ bit.

Contoh $n=3$, masukan 101 menuju keluaran 010. Jejak sakelar:

```math
101\to001\to011\to010.
```

Setiap rute melalui $n+1$ sakelar internal. Ada $n$ sisi antartingkat dan dua sisi terminal. Maka:

```math
S=N(n+1),\qquad D=n+2.
```

Untuk batas kongesti, pilih sakelar tertentu pada tingkat $k$ berlabel $z$. Rute bisa melewatinya hanya jika:

- sufiks masukan cocok dengan $n-k$ bit terakhir $z$: ada $2^k$ masukan yang mungkin;
- prefiks keluaran cocok dengan $k$ bit awal $z$: ada $2^{n-k}$ keluaran yang mungkin.

Karena permutasi tidak mengulangi masukan ataupun keluaran, jumlah rute yang melewati sakelar tersebut paling banyak

```math
\min(2^k,2^{n-k}).
```

Batas itu juga dapat dicapai: pilih $m=\min(2^k,2^{n-k})$ masukan yang cocok dan $m$ keluaran yang cocok, pasangkan secara bijektif, lalu perluas pasangan parsial ke permutasi semua terminal. Setiap pasangan terpilih memiliki lintasan unik melalui sakelar tersebut.

Maksimum atas tingkat terjadi ketika $k$ sedekat mungkin dengan $n/2$:

```math
C=2^{\lfloor n/2\rfloor}.
```

Untuk $n$ genap, $C=\sqrt N$. Untuk $n$ ganjil, $C=\sqrt{N/2}$. Ini bilangan bulat karena pangkat dua; jangan keliru membaca faktor akar.

Contoh $N=8,n=3$. Pada tingkat 1, sakelar 001 menerima masukan 001 atau 101 (sufiks 01). Keluaran yang mungkin memiliki prefiks 0. Pasangkan 001 ke 010 dan 101 ke 011. Kedua lintasan wajib melewati 001 di tingkat 1. Perluas dengan sembarang bijeksi enam masukan tersisa ke enam keluaran tersisa. Kongesti terburuk dua.

Butterfly menggunakan lebih banyak sakelar daripada pohon, tetapi lebih sedikit daripada array untuk $N$ yang cukup besar. Kongesti turun dari $N$ ke kira-kira akar $N$. Apakah kita bisa memperoleh kongesti satu dengan tetap menggunakan jumlah sakelar sekelas $N\log N$?

## RDI08.11 — Jaringan Beneš dan routing bebas kongesti

Jaringan Beneš menjawab pertanyaan sebelumnya dengan susunan dua butterfly yang tersambung secara balik. Kita gunakan konstruksi rekursif setara.

Untuk $N=2$, buat tingkat masukan dua sakelar dan tingkat keluaran dua sakelar. Hubungkan masing-masing sakelar masukan ke kedua sakelar keluaran. Setiap permutasi dua terminal dapat dirutekan tanpa berbagi sakelar.

Untuk $N>2$, buat sepasang subnet Beneš ukuran $N/2$, sebut atas dan bawah. Pasangkan masukan $(0,1),(2,3),\ldots$. Masing-masing sakelar masukan dalam pasangan mempunyai pilihan menuju terminal subnet atas atau bawah dengan indeks pasangan yang sama (sambungan terminal subnet internal diperlakukan sebagai sisi antarsakelar, bukan sakelar tambahan).

Pasangkan keluaran dengan cara serupa. Dari keluaran setiap subnet ada pilihan ke salah satu dari dua keluaran pada pasangan indeks yang sama.

Tujuannya adalah membuktikan setiap permutasi dapat dibagi sehingga dalam setiap pasangan masukan terdapat tepat satu rute atas dan satu bawah; sama untuk setiap pasangan keluaran.

Buat graf konflik yang simpulnya adalah $N$ permintaan (ditandai indeks masukan). Hubungkan dua permintaan jika masukannya berpasangan. Hubungkan dua permintaan jika keluarannya berpasangan. Setiap jenis hubungan sendiri merupakan matching sempurna: setiap permintaan berpasangan tepat sekali pada tiap jenis.

Bila dua matching memilih pasangan yang sama, komponen itu mempunyai dua sisi paralel secara konseptual, tetapi dapat diperlakukan sebagai satu sisi sederhana. Komponen lain adalah siklus genap: berjalan bergantian antara pasangan masukan dan keluaran. Karena setiap simpul mempunyai satu sisi dari masing-masing jenis, berjalan bergantian kembali ke awal setelah jumlah langkah genap. Tidak ada cabang selain dua pilihan tersebut. Dengan demikian setiap komponen bisa diwarna dua warna, misalnya atas dan bawah.

Tetapkan setiap permintaan berwarna atas melewati subnet atas. Karena pasangan masukan berwarna berbeda, setiap masukan subnet atas digunakan tepat sekali. Karena pasangan keluaran juga berbeda, setiap keluaran subnet atas digunakan tepat sekali. Rute-rute atas membentuk permutasi ukuran $N/2$. Argumen yang sama berlaku bagi subnet bawah.

Dengan induksi, setiap subnet dapat merutekan permutasi internal tanpa berbagi sakelar. Kedua subnet tidak berbagi sakelar satu sama lain. Sakelar luar juga hanya digunakan oleh satu permintaan (masukan dan keluaran unik). Maka kongesti seluruh jaringan satu.

Contoh $N=4$, permintaan $\pi=(3,2,0,1)$. Pasangan masukan: $\{0,1\}$, $\{2,3\}$. Pasangan keluaran: permintaan $\{0,1\}$ (tujuan 3,2), $\{2,3\}$ (tujuan 0,1). Warnai permintaan 0,2 atas; 1,3 bawah. Pada masing-masing subnet, indeks pasangan 0 menuju 1, dan 1 menuju 0; itu permutasi dua terminal yang dapat dirutekan bebas kongesti.

Contoh konflik berbeda: $\pi=(0,2,3,1)$. Pasangan masukan $\{0,1\}$, $\{2,3\}$. Pasangan keluaran $\{0,3\}$, $\{1,2\}$. Siklus konflik $0-1-2-3-0$ genap. Warnai $0,2$ atas, $1,3$ bawah. Sekali lagi setiap pasangan berisi satu warna masing-masing.

Jumlah sakelar memenuhi:

```math
S(2)=4,\quad S(N)=2N+2S(N/2).
```

Substitusi $N=2^n$ dan induksi memberikan

```math
S(N)=2Nn=2N\log_2N.
```

Ada $2n$ tingkat sakelar. Rute melewati $2n-1$ sisi antartingkat serta dua sisi terminal. Diameter $2n+1$. Karena setiap permutasi nonkosong memakai paling sedikit satu sakelar, batas bawah kongesti satu otomatis; konstruksi pembagian memberi batas atas satu.

Berikut perbandingan model untuk $N=16$: pohon (31 sakelar, diameter 10, kongesti 16), array (256, 32, 2), butterfly (80, 6, 4), Beneš (128, 9, 1). Pilihan jaringan bergantung pada tujuan, bukan sekadar satu angka.

Beneš tidak mengatakan bahwa setiap rute sembarang bebas kongesti. Pembuktian memberikan keberadaan konfigurasi untuk setiap permutasi dan konstruksi pembagian rekursif. Perubahan permutasi dapat memerlukan rekonfigurasi.

## Latihan bertahap

1. Apakah daftar tujuan $(1,3,1,0)$ merupakan permutasi empat terminal?
2. Beri invers permutasi $(2,0,3,1)$.
3. Berapa jumlah permutasi tiga terminal?
4. Jika 6 rute memakai suatu sakelar, dapatkah kongesti routing tersebut 4?
5. Dua routing satu permutasi memiliki kongesti 3 dan 5; apakah kita tahu $c(\pi)=3$?
6. Jika suatu routing untuk setiap permutasi memiliki kongesti paling banyak 4, simpulkan batas atas jaringan.
7. Jika satu permutasi mewajibkan kongesti sekurang-kurangnya 7, simpulkan batas bawah jaringan.
8. Mengapa jumlah terminal tidak dihitung sebagai jumlah sakelar?
9. Pohon biner lengkap $N=4$: hitung banyak sakelar.
10. Tentukan diameter pohon soal 9.
11. Tentukan kongesti terburuk pohon soal 9.
12. Beri permutasi pohon $N=4$ yang menukar subpohon kiri dan kanan.
13. Pohon $N=32$: hitung ukuran, diameter, kongesti.
14. Jika pohon biner memiliki kedalaman daun 6 sisi, berapa $N$?
15. Pada pohon $N=8$, rute antar terminal pada daun yang sama berapa sisi?
16. Mengapa rute antar daun dalam pohon tidak dapat menghindari akar jika daun berada pada subpohon akar berbeda?
17. Untuk array $N=5$, hitung jumlah sakelar dan diameter.
18. Array $N=4$: panjang rute baris 2 ke kolom 3?
19. Array $N=4$: panjang shortest route dari baris 4 ke kolom 1?
20. Array $N=4$, permutasi identitas: apakah sakelar $(2,1)$ dipakai dua rute?
21. Pada array $N=3$, berikan semua sakelar rute baris 1 ke kolom 2 dengan strategi horizontal dahulu.
22. Mengapa dua segmen horizontal rute berbeda tidak memakai baris yang sama pada strategi tersebut?
23. Mengapa dua segmen vertikal rute berbeda tidak memakai kolom yang sama?
24. Untuk $N=1$, berapa kongesti array?
25. Bandingkan jumlah sakelar pohon dan array untuk $N=16$.
26. Butterfly $n=2$: hitung $N$, ukuran dan diameter.
27. Butterfly $n=4$: hitung ukuran dan kongesti.
28. Butterfly $n=5$: hitung kongesti maksimum.
29. Butterfly $n=3$, dari 110 ke 001: tulis jejak.
30. Butterfly $n=4$, dari 1010 ke 0111: tulis label tingkat 2.
31. Pada tingkat 2 butterfly $n=5$, berapa masukan dan keluaran yang mungkin melewati satu sakelar?
32. Berapa batas kongesti tingkat 2 pada soal 31?
33. Pada butterfly $n=6$, tingkat mana mencapai kongesti maksimum?
34. Jelaskan mengapa suatu rute butterfly tidak dapat memperbaiki bit pertama pada tingkat terakhir jika $n>1$.
35. Butterfly $n=4$, sakelar tingkat 2 berlabel 1001. Beri dua masukan dan dua keluaran yang cocok.
36. Bagaimana mengubah pasangan injektif parsial menjadi permutasi lengkap?
37. Pada Beneš ukuran $N=2$, beri dua permutasi berbeda.
38. Beneš $N=4$: hitung jumlah sakelar melalui rekursi.
39. Beneš $N=8$: hitung diameter.
40. Beneš $N=32$: hitung ukuran.
41. Untuk permutasi $(1,0,2,3)$ pada Beneš $N=4$, tulis pasangan konflik kedua jenis.
42. Untuk permutasi $(2,0,1,3)$, tulis pasangan keluaran berdasarkan indeks permintaan.
43. Warnai graf konflik soal 42 menjadi atas dan bawah.
44. Mengapa pasangan konflik yang muncul dua kali tidak menyebabkan warna ketiga diperlukan?
45. Jika setiap pasangan keluaran memiliki satu rute atas dan satu bawah, apa akibatnya bagi keluaran subnet atas?
46. Buktikan jumlah tingkat Beneš $2n$ menggunakan rekursi.
47. Bandingkan ukuran butterfly dan Beneš pada $N=8$.
48. Bandingkan kongesti terburuk empat jaringan pada $N=64$.
49. Apakah kongesti bebas bentrok dalam model berarti tidak pernah ada antrian pada perangkat nyata? Jelaskan.
50. Untuk $N=16$, jaringan mana paling sedikit sakelar, mana paling rendah diameter, dan mana paling rendah kongesti?

## Pembahasan latihan

**1.** Tidak. Tujuan 1 terulang dan 2 tidak muncul.

**2.** Inversnya $(1,3,0,2)$. Misalnya tujuan 0 dicapai masukan 1.

**3.** $3!=6$.

**4.** Tidak, kongesti setidaknya enam.

**5.** Belum. Kita hanya mengetahui $c(\pi)\le3$. Mungkin ada routing ketiga dengan kongesti lebih kecil.

**6.** $C\le4$, sebab minimum tiap permutasi tidak melebihi konstruksi tersebut.

**7.** $C\ge7$, karena maksimum mencakup permutasi itu.

**8.** Terminal adalah titik sambungan luar, sedangkan metrik ukuran mengukur sakelar internal. Ini konvensi model.

**9.** $2N-1=7$.

**10.** $2\log_2 4+2=6$ sisi.

**11.** $C=4$.

**12.** $(2,3,0,1)$.

**13.** $S=63$, $D=12$, $C=32$.

**14.** $2^6=64$.

**15.** Dua sisi: terminal masukan ke daun, lalu daun ke terminal keluaran.

**16.** Akar memisahkan dua subpohon; tidak ada sisi lain antar keduanya.

**17.** $S=25$, $D=10$.

**18.** $4+3-2+1=6$ sisi.

**19.** $4+1-4+1=2$ sisi.

**20.** Ya: rute masukan 1 wajib turun pada kolom 1 dan rute masukan 2 mulai pada $(2,1)$ (indeks baris dan kolom 1–4).

**21.** $(1,1),(1,2),(2,2),(3,2)$.

**22.** Setiap baris adalah baris milik suatu terminal masukan unik.

**23.** Setiap kolom adalah kolom terminal keluaran unik dalam permutasi.

**24.** Satu.

**25.** Pohon 31, array 256.

**26.** $N=4$, $S=12$, $D=4$.

**27.** $N=16$, $S=80$, $C=4$.

**28.** $C=2^{\lfloor5/2\rfloor}=4$.

**29.** $110\to010\to000\to001$.

**30.** Prefiks tujuan 01 dan sufiks masukan 10, jadi 0110.

**31.** $2^2=4$ masukan dan $2^3=8$ keluaran.

**32.** $\min(4,8)=4$.

**33.** Tingkat 3 saja, karena kedua pangkat seimbang di sana.

**34.** Hanya peralihan tingkat 0 ke tingkat 1 yang mengubah bit pertama.

**35.** Masukan 0001, 0101; keluaran 1000, 1010. Semuanya memiliki sufiks masukan 01 dan prefiks keluaran 10 yang sesuai.

**36.** Hapus masukan dan keluaran yang sudah dipasangkan. Kedua himpunan sisa memiliki ukuran sama, sehingga dapat dipasangkan bijektif.

**37.** Identitas $(0,1)$ dan pertukaran $(1,0)$.

**38.** $2(4)+2(4)=16$.

**39.** $2(3)+1=7$ sisi.

**40.** $2(32)(5)=320$.

**41.** Kedua jenis menghasilkan $\{0,1\}$ dan $\{2,3\}$. Setiap komponen cukup memiliki satu hubungan warna berbeda.

**42.** Keluaran 0 dan 1 dicapai permintaan 1 dan 2. Keluaran 2 dan 3 dicapai 0 dan 3. Jadi $\{1,2\}$, $\{0,3\}$.

**43.** Pasangan masukan $\{0,1\},\{2,3\}$. Siklus $0-1-2-3-0$: atas $\{0,2\}$, bawah $\{1,3\}$.

**44.** Kedua sisi paralel meminta kondisi sama, yaitu dua permintaan memiliki warna berbeda. Dua warna sudah memenuhi keduanya.

**45.** Setiap indeks pasangan keluaran subnet atas dipakai tepat sekali. Begitu pula subnet bawah.

**46.** Basis $n=1$ mempunyai dua tingkat. Setiap rekursi menambah satu tingkat luar di awal dan satu di akhir, sehingga $2(n-1)+2=2n$.

**47.** Butterfly $8(4)=32$, Beneš $2(8)(3)=48$.

**48.** Pohon 64, array 2, butterfly $2^3=8$, Beneš 1.

**49.** Tidak. Model tidak memasukkan waktu tiba, panjang pesan, buffer, protokol atau konflik fisik lain. Ia hanya membuktikan rute tidak berbagi sakelar dalam konfigurasi yang ditemukan.

**50.** Pohon paling sedikit sakelar (31), butterfly paling kecil diameter (6), Beneš paling rendah kongesti (1).

## Evaluasi mandiri

Kerjakan dengan penalaran, bukan hanya menghafal rumus. Empat poin per soal, target 32 dari 40.

1. Untuk $N=32$ hitung semua tiga ukuran dari empat konstruksi. Jelaskan trade-off.
2. Buktikan kongesti pohon $N=2^n$ adalah $N$ menggunakan permutasi eksplisit.
3. Buktikan array $N\ge2$ memiliki kongesti tepat 2, bukan hanya paling banyak 2.
4. Buktikan rute butterfly dari sembarang masukan ke keluaran unik.
5. Pada butterfly $N=32$, level 2, label 11001: beri empat masukan, empat keluaran, dan pemasangan parsial yang memaksa empat rute melewati sakelar itu.
6. Maksimalkan batas kongesti butterfly $\min(2^k,2^{n-k})$ untuk $n$ ganjil.
7. Untuk Beneš $N=8$, permutasi $(2,5,0,7,6,1,4,3)$, tentukan pasangan masukan dan keluaran, lalu dua warna sah.
8. Dari soal 7, tentukan permutasi indeks subnet atas dan bawah.
9. Buktikan rumus sakelar Beneš dengan induksi dan jelaskan diameter berdasarkan tingkat.
10. Bedakan klaim “terdapat routing kongesti satu bagi setiap permutasi” dengan “semua routing selalu kongesti satu”. Jelaskan mengapa hanya klaim pertama terbukti.

## Pembahasan evaluasi

**1.** $N=32,n=5$. Pohon $(S,D,C)=(63,12,32)$; array $(1024,64,2)$; butterfly $(192,7,4)$; Beneš $(320,11,1)$. Pohon paling hemat sakelar, butterfly memiliki diameter terpendek, Beneš kongesti terbaik. Tidak ada metrik tunggal yang menentukan pilihan.

**2.** Permutasi $i\mapsto(i+N/2)\bmod N$ menukar kedua subpohon akar. Semua rute wajib melewati akar. Jadi maksimum minimal sekurang-kurangnya $N$. Jumlah rute seluruhnya $N$, sehingga tidak mungkin melebihi itu.

**3.** Strategi horizontal lalu vertikal memiliki maksimal satu segmen per baris dan satu per kolom; setiap sakelar dilalui paling banyak dua rute. Untuk batas bawah, ambil identitas. Rute masukan baris 1 ke kolom 1 tidak boleh bergerak kanan, sehingga melewati sakelar $(2,1)$. Rute masukan 2 bermula pada sakelar itu juga. Kongesti minimal dua. Maka tepat dua.

**4.** Untuk setiap bit posisi $j$, hanya langkah dari tingkat $j-1$ ke $j$ dapat mengubahnya. Pilihan pada langkah itu dipaksa oleh bit tujuan. Semua langkah ditentukan; seluruh lintasan unik dan mencapai tujuan.

**5.** Sufiks masukan harus 001. Empat masukan: 00001, 01001, 10001, 11001. Prefiks keluaran harus 11. Pilih 11000, 11001, 11010, 11011. Pasangkan sesuai urutan penulisan. Dengan aturan prefiks/sufiks, masing-masing rute melalui label 11001 pada tingkat 2. Sisa 28 masukan dan 28 keluaran dapat dipasangkan sembarang bijektif.

**6.** Tulis $n=2r+1$. Jika $k\le r$, minimum adalah $2^k\le2^r$. Jika $k\ge r+1$, minimum adalah $2^{n-k}\le2^r$. Pada $k=r$ dan $k=r+1$ batas dicapai. Jadi $2^r=\sqrt{N/2}$.

**7.** Pasangan masukan: 01, 23, 45, 67 (setiap dua digit mewakili dua indeks).

Keluaran 0 dan 1 berasal dari permintaan 2 dan 5, keluaran 2 dan 3 dari 0 dan 7, keluaran 4 dan 5 dari 6 dan 1, keluaran 6 dan 7 dari 4 dan 3. Pasangan konflik keluaran $\{2,5\},\{0,7\},\{6,1\},\{4,3\}$.

Ada dua siklus genap: $0-1-6-7-0$ dan $2-3-4-5-2$. Warnai atas $\{0,6,2,4\}$, bawah $\{1,7,3,5\}$.

**8.** Indeks pasangan masukan 0,1,2,3. Atas memilih masukan 0,2,4,6 dengan tujuan 2,0,6,4, sehingga permutasi subnet atas $(1,0,3,2)$. Bawah memilih 1,3,5,7 dengan tujuan 5,7,1,3, sehingga $(2,3,0,1)$. Keduanya permutasi sah.

**9.** Basis $N=2$ memberi $4=2(2)\log_2 2$. Asumsikan $S(N/2)=2(N/2)\log_2(N/2)=N(n-1)$. Maka

```math
S(N)=2N+2N(n-1)=2Nn.
```

Setiap rekursi menambah dua tingkat dari dua subnet paralel, jadi total $2n$ tingkat. Jumlah sisi antartingkat $2n-1$, ditambah dua sisi terminal, memberi diameter $2n+1$.

**10.** Klaim pertama berbentuk “untuk setiap permutasi, terdapat pemilihan jalur yang bebas berbagi sakelar”. Ini konstruksi yang sudah dibuktikan melalui pewarnaan konflik. Klaim kedua menghapus syarat pemilihan: suatu konfigurasi sembarang bisa menempatkan dua anggota pasangan masukan pada subnet yang sama, sehingga berbagi sakelar masuk subnet. Jadi tidak semua konfigurasi sah bagi tujuan bebas kongesti, sekalipun konfigurasi yang baik selalu ada.

## Kredit dan batas cakupan sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, edisi 18 Mei 2015, MIT, Bab 10 §§10.1–10.5, halaman cetak 373–386. [PDF resmi MIT OpenCourseWare](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).

Cakupan sumber: model jaringan routing permutasi, metrik, pohon, array, butterfly, Beneš, konstruksi pewarnaan konflik. Kami menggunakan orientasi array eksplisit, indeks tingkat butterfly konsisten $0$ sampai $n$, dan memperjelas kongesti kasus ganjil. Pasangan konflik ganda tidak disebut siklus sederhana. Penjelasan dan kasus latihan adalah karya orisinal; soal sumber tidak disalin. Model graf bukan pengujian kinerja perangkat keras nyata.
