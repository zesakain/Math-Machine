# Bab 5.1 B — Konstruksi, hubungan ruas, dan audit definisi dasar

> Lanjutan [Bab 5.1](ch05-01-points-lines-distance.md). Bagian ini melengkapi keluarga model, konstruksi jangka, dan eksperimen logika dari dua seksi pertama Lang–Murrow. Jangan masuk sudut sebelum latihan ini jelas.

## 1. Sinar: titik pangkal memegang peran khusus

Sinar \(\overrightarrow{PQ}\) ditentukan oleh titik pangkal \(P\) dan satu titik lain \(Q\ne P\) yang menunjukkan arah. Jika \(M\ne P\) berada pada sinar tersebut, maka \(\overrightarrow{PM}=\overrightarrow{PQ}\). Alasan: keduanya berada pada garis yang sama dan di sisi \(P\) yang sama, sehingga seluruh himpunan titiknya sama. Ini berbeda dari dua sinar dengan pangkal berlainan, yang tidak otomatis sama meskipun searah. Dalam istilah sumber, pangkal sinar juga disebut vertex.

Kapan gabungan dua sinar dengan pangkal sama membentuk seluruh garis? Misalkan \(M,P,Q\) tiga titik berbeda. Jika keduanya berada pada satu garis dan \(P\) berada **di antara** \(M,Q\), sinar \(\overrightarrow{PM}\) dan \(\overrightarrow{PQ}\) mengisi masing-masing sisi \(P\), sehingga gabungannya satu garis dan irisannya hanya \(P\). Jika \(M,Q\) berada di sisi yang sama, kedua sinar berimpit; gabungannya hanya setengah garis. Jika tidak kollinear, terbentuk dua cabang dengan arah berbeda, bukan satu garis lurus.

Contoh pada garis bilangan: \(P=3,M=1,Q=8\). Sinar pertama memuat semua koordinat \(\le3\), kedua semua \(\ge3\). Sebaliknya \(M=1,Q=-2\) dari \(P=3\) menghasilkan sinar sama ke arah kiri. Pada \((0,0),(1,0),(0,1)\) dua sinar tegak lurus, gabungannya seperti huruf L.

## 2. Paralel untuk ruas dan sinar, bukan hanya garis

*Garis penyangga* (supporting line) sebuah ruas nondegenerat atau sinar adalah garis utuh pada yang memuatnya. Dalam konvensi inklusif Lang–Murrow, dua ruas atau sinar disebut paralel ketika garis penyangganya paralel, termasuk jika kedua garis sama. Dengan demikian dua ruas yang terpisah pada satu garis tetap paralel menurut definisi itu. Dua sinar pada garis sama yang menghadap arah berlawanan juga paralel sebagai objek geometri, meskipun vektor arahnya berlawanan. Kata paralel di sini tidak menyatakan orientasi atau panjang sama.

Contoh: ruas dari \((0,0)\) ke \((2,0)\), dan ruas dari \((4,0)\) ke \((7,0)\) mempunyai garis penyangga \(y=0\), sehingga paralel. Ruas dari \((0,1)\) ke \((2,2)\) dan ruas dari \((2,4)\) ke \((4,2)\) tidak bersentuhan sebagai ruas, tetapi garis penyangganya berpotongan, sehingga tidak paralel. Jangan memakai ketidakbersentuhan ruas saja sebagai uji paralel.

Bila satu ruas runtuh menjadi satu titik, garis penyangga tidak unik, sehingga definisi ini tidak diterapkan tanpa informasi tambahan. Notasi sumber \(L_{PQ},R_{PQ}\), dan \(PQ\) untuk garis, sinar, ruas adalah padanan notasi panah dan garis atas yang telah kita gunakan. Ketika membaca dua buku, perbedaan simbol tidak mengubah objek.

## 3. Ruas sebagai interval: jarak unik dari titik awal

Misalkan \(P\ne M\) dan \(D=d(P,M)>0\). Lang–Murrow menerima fakta bahwa untuk setiap \(c\) pada interval \(0\le c\le D\) ada tepat satu titik \(Q\) pada ruas \(PM\) dengan \(d(P,Q)=c\). Dengan orientasi P ke M kita dapat mengidentifikasi ruas dengan interval tertutup \([0,D]\); \(P\) berada pada 0 dan \(M\) pada D. Ini analog penggaris ideal.

*Parameterisasi* adalah penggunaan satu bilangan (parameter) untuk menunjuk objek. Bila kita memilih \(c=0\), titik \(P\); bila \(c=D\), titik \(M\); bila \(c=D/2\), satu titik tengah unik. Jika \(c>D\), titik seperti itu tidak berada pada ruas, meskipun pada sinar menuju \(M\) mungkin ada. Bila \(P=M\), interval \([0,0]\) hanya satu titik. Jangan mengasumsikan dua titik pada lingkaran berjarak \(c\) dari \(P\) sama; keunikan hanya berlaku **pada ruas orientasi ini**.

Contoh \(D=12\) cm. Titik \(Q\) dengan \(d(P,Q)=7.25\) cm berada 4.75 cm dari \(M\), karena \(Q\) pada ruas dan SEG memberi \(d(Q,M)=D-c\). Titik \(R\) yang berjarak \(3/2\) cm dari \(P\) berada pada interval pertama 1–2 cm; dengan skala 1 cm per unit, letakkan di setengah antara 1 dan 2. Jarak \(QR\) adalah \(7.25-1.5=5.75\) cm sebab R di antara P dan Q.

## 4. Konstruksi segitiga dengan penggaris dan jangka

*Konstruksi* (Latin *construere*, menyusun) berarti prosedur menghasilkan bangun yang memenuhi syarat. Jangka menyalin jarak, bukan mengukur sudut. Untuk panjang positif \(a,b,c\):

1. Buat garis bantu. Pilih P dan dengan jangka terbuka sepanjang \(a\), potong garis pada Q sehingga \(d(P,Q)=a\).
2. Buka jangka sepanjang \(b\); pusatkan di P, gambar busur.
3. Buka sepanjang \(c\); pusatkan di Q, gambar busur sehingga memotong busur pertama bila mungkin.
4. Setiap titik R bersama kedua busur memenuhi \(d(P,R)=b,d(Q,R)=c\). Tarik ruas PR dan QR.
5. Jika R pada garis PQ, bangunnya degenerat; jika tidak ada perpotongan, data tidak memberi konstruksi yang diminta.

![Konstruksi dari dua lingkaran dengan pusat P dan Q.](assets/compass-construction.svg)

**Praktik orisinal:** dasar 6 cm, radius 5 dan 7 cm memberi dua calon puncak di sisi berlawanan garis PQ. Pilih salah satu. Untuk segitiga sama sisi, dasar 4 cm, kedua radius 4 cm. Untuk sama kaki, dasar 6 cm, radius sama 5 cm. Untuk panjang 5,6,11 cm, kedua radius bersentuhan di titik pada garis (jumlah = dasar); tidak menghasilkan segitiga nondegenerat. Untuk panjang 4,5,12 cm, busur tidak bertemu.

Kriteria dua lingkaran dengan pusat berbeda, radius positif \(b,c\), dan jarak pusat \(a\): jika berpotongan di dua titik, mesti berlaku \(|b-c|<a<b+c\). Mengapa ketat? Bila \(a=b+c\), SEG memaksa setiap titik bersama berada pada ruas pusat; keunikan titik pada ruas menunjukkan paling banyak satu. Bila \(a=|b-c|\), gunakan SEG pada urutan lain, sehingga titik bersama pada garis pusat di luar ruas; dengan posisi dan panjang tetap, paling banyak satu. Jika \(a>b+c\) atau \(a<|b-c|\), ketaksamaan segitiga dan batas bawah menolak titik bersama. Untuk dua titik bersama nonkollinear, ketiga ketaksamaan ketat.

Pernyataan arah balik bahwa setiap tiga panjang positif yang memenuhi ketaksamaan ketat menghasilkan dua perpotongan memerlukan keberadaan yang lebih kuat dari sifat jarak dasar. Kita dapat memakai konstruksi sebagai intuisi, tetapi pembuktian analitik lengkap setelah rumus koordinat dan lingkaran. Jika pusat sama, \(b=c\) memberi lingkaran identik dan \(b\ne c\) memberi lingkaran tanpa titik bersama; kasus ini dikecualikan dari kriteria dua pusat berbeda.

## 5. Aplikasi batas jarak dan iff

Dalam model jangkauan berbentuk cakram, dua penerima berjarak paling banyak 12 km dari pusat antena (model ideal, bukan klaim jangkauan perangkat). Maka lintasan lewat pusat paling panjang 24 km, dan jarak lurus \(\le24\) km. Batas tercapai saat dua penerima di ujung diameter. Jika satu penerima berjarak 8 km dan yang lain 11 km, jarak lurus antara keduanya ada pada interval 3–19 km; arah tambahan diperlukan untuk nilai pasti. Jika data arah barat laut dan barat daya diketahui, ketaksamaan tetap berlaku; nilai eksak memerlukan makna arah dan sudut, bukan sekadar menambah jarak.

**Jika dan hanya jika** (iff, *if and only if*) menyatakan dua implikasi. *Konvers* dari Latin *convertere*, membalik, adalah menukar hipotesis dan kesimpulan. Kebenaran "jika A maka B" tidak memaksa konvers benar.

- "Bilangan bulat genap iff habis dibagi 2" benar menurut definisi.
- "Bilangan real memenuhi \(5x=20\) iff \(x=4\)" benar karena kedua arah operasi dapat dibalik.
- "Bilangan bulat habis dibagi 6 iff habis dibagi 3" salah: arah habis 6 → habis 3 benar; arah balik gagal pada 9.
- "\(x^2=16\) iff \(x=4\)" salah: \(x=-4\) memenuhi kiri.
- "\(a=b\) iff \(a^2=b^2\)" salah untuk real: \(a=3,b=-3\) menyangkal arah balik. Bila \(a,b\ge0\), arah balik menjadi benar.
- "Titik berada dalam cakram radius 4 iff jarak ke pusat \(\le4\)" benar dari definisi.
- "Dua garis berbeda paralel iff tidak berpotongan" benar dari konvensi dan syarat berbeda.
- "Tiga integer berurutan \(x,y,z\) dengan urutan meningkat iff \(x+y+z=3y\)" salah: \((1,4,7)\) memenuhi jumlah tetapi bukan berturut-turut. Dari urutan berturut-turut, tulis \(x=y-1,z=y+1\), jumlah \(3y\).
- "Dua sudut segitiga sama ukurannya iff sisi di hadapannya sama panjang" adalah teorema yang akan dibuktikan (jangan menganggap benar hanya dari maksud kata iff). Kita akan membedakan definisi dari teorema.
- "Sebuah kendaraan mempunyai tanda tertentu iff terdaftar di suatu wilayah" bergantung pada aturan fakta yang ditetapkan dan tidak dapat dianggap aksioma matematika. Pengganti orisinal: dalam model kelas, setiap anggota diberi kartu biru dan hanya anggota menerimanya, maka kartu biru iff anggota; kondisi kedua tidak dapat dihapus.

## 6. Latihan tambahan

Kerjakan dengan alat dan alasan. Untuk konstruksi, jelaskan apakah kesimpulan berasal dari definisi, aksioma jarak, atau pengamatan.

1. Pada garis bilangan P=2, Q=7, M=9. Apakah sinar PQ=PM?
2. P=0, Q=2, M=-3. Jelaskan gabungan dan irisan sinar PQ dan PM.
3. P=0, Q=2, M=4. Jelaskan gabungannya.
4. Tiga titik \((0,0),(1,0),(1,1)\) dengan pangkal pertama. Apakah gabungan dua sinar satu garis?
5. Ruas (0,1)–(3,1) dan (0,2)–(5,2) paralel?
6. Ruas (0,0)–(1,1) dan (2,0)–(3,-1) tidak bersentuhan. Paralel?
7. Dua sinar pada sumbu-\(x\), satu menghadap kiri, lain kanan. Paralel menurut Lang–Murrow?
8. Apakah ruas degenerat memiliki garis penyangga unik?
9. \(d(P,M)=14\). Q pada PM berjarak 5 dari P, berapa QM?
10. Q pada PM berjarak 6, R berjarak 2 dari P. Berapa QR?
11. D=9, c=0 dan c=D. Sebut titiknya.
12. D=9, c=10. Ada titik pada ruas?
13. Buat segitiga jangka dengan panjang 6,7,8 cm.
14. Buat sama sisi dengan panjang 3 cm.
15. Buat sama kaki dengan dasar 5 cm, radius 4 cm.
16. Coba dasar 10 cm, radius 3 dan 7. Apa hasil?
17. Coba dasar 11 cm, radius 4 dan 5. Apa hasil?
18. Dua lingkaran beradius 7 dan 3, jarak pusat 4. Dapatkah berpotongan dua titik?
19. Radius 7 dan 3, jarak pusat 11. Dapatkah bertemu?
20. Radius 4 dan 5, jarak pusat 7. Uji kriteria perlu perpotongan dua titik.
21. Dua penerima dalam cakram radius 15 km. Batas maksimum jarak?
22. Dua penerima berjarak 8 dan 20 km dari pusat. Batas jarak?
23. Tiga panjang 2½, 3½, 5 cm. Uji segitiga nondegenerat.
24. Tiga panjang 2½, 3½, 6 cm. Uji.
25. Jika dua sisi panjang 17 dan 9, batas ketat sisi ketiga?
26. Pernyataan "habis dibagi 12 iff habis dibagi 4" benar?
27. Pernyataan "\(a^2=25\) iff \(a=5\)" benar pada real?
28. Pernyataan "\(a=b\) iff \(a^2=b^2\)" benar pada nonnegatif?
29. Jika tiga integer berurutan, buktikan jumlahnya tiga kali yang tengah. Apakah konvers benar?
30. Buat lima pernyataan if–then, tentukan yang benar dan uji masing-masing konversnya.

## 7. Pembahasan latihan tambahan

1. Ya; Q dan M berada di sisi kanan P.
2. Gabungan seluruh garis, irisan tepat \(\{P\}\).
3. Satu sinar sama ke kanan, bukan seluruh garis.
4. Tidak; arah tidak kollinear.
5. Ya; garis penyangga \(y=1,y=2\) paralel berbeda.
6. Tidak; slope penyangga +1 dan -1.
7. Ya, karena garis penyangga sama, arah tidak relevan untuk definisi ini.
8. Tidak; banyak garis melalui satu titik.
9. \(14-5=9\).
10. \(6-2=4\).
11. P dan M.
12. Tidak, 10 di luar interval \([0,9]\).
13. Buat dasar 6, busur beradius 7 dan 8 dari masing-masing ujung; hubungkan titik perpotongan ke kedua ujung. Ketaksamaan perlu terpenuhi.
14. Dasar 3, kedua busur radius 3.
15. Dasar 5, kedua busur radius 4.
16. Busur bersentuhan pada garis pusat karena \(3+7=10\); degenerat.
17. Tidak bertemu, \(4+5<11\).
18. Tidak dua titik karena \(4=7-3\); tangensi internal dalam gambar ideal.
19. Tidak karena \(11>7+3\).
20. \(|4-5|=1<7<9\); kriteria perlu terpenuhi, konstruksi dapat dicoba.
21. 30 km, melalui ketaksamaan segitiga dan batas jari-jari.
22. \(12\le d\le28\) km.
23. \(2.5+3.5=6>5\), sisi terpanjang 5; syarat ketat semua terpenuhi.
24. Jumlah dua pendek sama dengan panjang terbesar, degenerat.
25. \(8<c<26\).
26. Salah, 8 habis 4 tetapi tidak habis 12.
27. Salah, \(a=-5\) menyangkal.
28. Ya, akar utama dari kedua kuadrat sama memberi \(a=b\); arah maju lewat kuadrat.
29. \(y-1+y+y+1=3y\); konvers salah misalnya \((0,3,6)\).
30. Contoh: genap→habis 2 (konvers benar); habis 4→genap (konvers salah pada 6); \(x=2\to x^2=4\) (konvers gagal pada -2); titik dalam cakram → jarak ≤ radius (konvers benar); dua ruas sama → panjang sama (konvers gagal untuk dua ruas terpisah).

## 8. Kunci evaluasi Bab 5.1 (buka sesudah kerjakan)

1. Garis panah dua arah, ruas kedua ujung, sinar PQ pangkal P ke Q dan QP sebaliknya; kedua pangkal berbeda.
2. Untuk dua titik berbeda, ada tepat satu garis; satu titik tidak menentukan arah.
3. Dua ruas horizontal terpisah panjang 3 cm memiliki himpunan titik berbeda.
4. Konvensi inklusif mengizinkan garis sama; konvensi ketat mensyaratkan dua garis berbeda tidak bertemu.
5. \(AB=4,BC=5,AC=9\); untuk B=6, \(AB=11,BC=2\), jumlah 13>9.
6. Tidak, \(8+11=19<20\).
7. \(d(A,C)\le9+14=23\); \(14\le9+d(A,C)\Rightarrow d(A,C)\ge5\).
8. B berada di luar ruas AC, misalnya A=0,C=3,B=5; \(5+2>3\).
9. \(d(M,N)\le d(M,O)+d(O,N)\le2r\); hanya pasangan antipodal pada batas mencapai maksimum.
10. Contoh: definisi cakram menentukan maknanya; LIN merupakan aksioma; batas 2r adalah konsekuensi ketaksamaan segitiga. Pilihan lain yang beralasan sah.

## 9. Evaluasi tambahan

1. P=-4, Q=2, M=7: sinar dari P ke Q dan M sama?
2. Dua ruas terpisah pada satu garis: paralel inklusif?
3. D=18, c=7½ cm: sisa?
4. Lingkaran radius 9 dan 4, jarak pusat 15: bertemu?
5. Radius 9 dan 4, jarak pusat 5: dua titik bersama?
6. Buat segitiga sama kaki dasar 8, dua sisi 5.
7. Pusat cakram radius r, dua titik: apakah jaraknya selalu 2r?
8. Uji "jika dan hanya jika x²=1 maka x=1" pada real.
9. Apa beda kesamaan objek dan kesamaan hasil pengukuran?
10. Jika A=0,C=7,B=-2, apa total jalur via B?

## 10. Pembahasan evaluasi tambahan (buka sesudah selesai)

1. **Ya**, keduanya ke kanan.
2. **Ya**, karena garis penyangga identik.
3. **10½ cm**.
4. **Tidak**, 15>13.
5. **Tidak**, kesamaan batas bawah.
6. **Busur dua radius 5 dari ujung dasar**; konstruksi nondegenerat.
7. **Tidak**, misalnya keduanya sama.
8. **Salah**, x=−1 memberi kontra.
9. **Objek identik vs angka panjang yang sama; pengukuran punya toleransi.**
10. **2+9=11**, tidak memenuhi SEG.

**Kredit:** R8 Serge Lang dan Gene Murrow, *Geometry: A High School Course*, ed. 2, 1988, Introduction ix–xii dan Bab 1 §§1–2 hlm. 1–12, termasuk kelanjutan refleksi eksperimen §2 di awal hlm. 13. Seluruh angka, diagram dan soal ditulis orisinal. Pengamatan dan bukti analitik dibedakan. Cakupan §§1–2 diperiksa bersama Bab 5.1 sebelumnya; bab sudut belum diklaim selesai.
