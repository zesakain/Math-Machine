# Bab 5.3 — Sudut segitiga, transversal, dan refleksi

**Sumber:** R8 (Serge Lang & Gene Murrow, *Geometry: A High School Course*, ed. 2, 1988), Bab 1 §§6–7, hlm. 46–64; latihan tambahan Bab 1, hlm. 60–62. Seluruh uraian, gambar, latihan dan pembahasan di bawah dibuat baru. Bagian refleksi tiga dimensi memisahkan model yang benar dari generalisasi sumber yang tidak berlaku untuk sembarang arah.

## 1. Mulai dari pertanyaan

Gambarlah tiga titik yang tidak segaris; sambungkan menjadi segitiga. Berapa jumlah ketiga sudutnya? Kita dapat menggunting ketiga sudut dan mendekatkan pangkalnya. Sudut-sudut tampak membentuk garis lurus. Hasil percobaan ini membantu menemukan dugaan, tetapi bukan alasan yang cukup untuk semua segitiga. Kita harus berangkat dari postulat dan teorema yang telah diperoleh, bukan dari presisi gunting.

| Istilah | Asal kata dan makna | Definisi dan dasar pengetahuan |
|---|---|---|
| Kaki (*leg*) | Metafora anggota tubuh yang menyangga; *leg* berasal dari Norse Kuno *leggr*. | Dua sisi yang mengapit sudut siku-siku pada segitiga kanan; penamaan. |
| Hipotenusa | Yunani *hypoteinousa*, membentang di bawah/menyangga. | Sisi di hadapan sudut siku-siku. Definisi; panjangnya dibandingkan kemudian. |
| Diagonal | Yunani *dia* (melalui) dan *gōnia* (sudut). | Ruas antara dua vertex yang tidak bertetangga pada poligon sederhana. |
| Transversal | Latin *transversus*, melintang. | Garis yang memotong dua garis pada dua titik berbeda; bukan otomatis tegak lurus. |
| Sehadap (*corresponding*) | Latin *correspondere*, saling berpadanan. | Sudut dengan posisi relatif sama di dua perpotongan, tanpa mengasumsikan besarnya sama. |
| Alternat (*alternate*) | Latin *alternare*, bergantian. | Dalam berseberangan: di antara kedua garis, di sisi berbeda transversal. |
| Eksterior | Latin *exterior*, lebih luar. | Sudut bersebelahan dengan sudut dalam ketika satu sisi diperpanjang. |
| Insidensi | Latin *incidere*, jatuh/mengenai. | Sudut datang pada model pantulan, diukur antara arah balik sinar datang dan normal. |
| Refleksi | Latin *reflectere*, membengkokkan kembali. | Pantulan ideal pada permukaan; kesamaan sudut datang/pantul merupakan hukum model fisika, tidak diturunkan dari aksioma geometri. |
| Normal | Latin *norma*, siku tukang. | Garis atau arah tegak lurus permukaan pada titik tumbukan. |
| Retrorefleksi | Latin *retro*, kembali ke belakang, dan *reflectere*. | Pantulan yang menghasilkan arah berlawanan dengan arah datang, tidak harus menelusuri garis yang sama. |

## 2. Postulat RT dan dua sudut lancip

Pada segitiga siku-siku $ABC$ dengan siku di $C$, kaki-kakinya $AC$ dan $BC$, hipotenusanya $AB$. Misalnya kaki 5 dan 12 merupakan data panjang yang belum kita gunakan untuk menghitung hipotenusa.

**Postulat RT (R8).** Bila dua segitiga kanan mempunyai pasangan kaki sama panjang, hipotenusa, sudut-sudut bersesuaian, dan luasnya sama. Korespondensi berarti kaki pertama dipasangkan ke kaki pertama, kedua ke kedua, vertex kanan ke vertex kanan. Ini postulat dalam sistem pengajaran sumber; bukan hasil yang akan kita buktikan dengan Pythagoras di sini.

**Teorema.** Dua sudut selain siku dalam segitiga kanan berjumlah $90^\circ$.

Bukti. Buat persegi panjang $PQRS$ dengan urutan vertex mengelilingi kelilingnya, $PS=AC$ dan $SR=BC$. Tarik diagonal $PR$. Di segitiga $PSR$, sudut $PSR$ siku-siku; RT membuat sudut $SPR$ sama dengan sudut $CAB$. Di sisi lain, $PQ=SR$ dan $QR=PS$ dari sifat persegi panjang, sehingga segitiga $PQR$ juga kanan dengan kaki yang sama pasangan. RT memberikan $\angle QPR=\angle CBA$. Kedua sudut di $P$ membagi siku persegi panjang. Maka

```math
m(\angle CAB)+m(\angle CBA)=m(\angle SPR)+m(\angle QPR)=90^\circ.
```

Karena segitiga tidak degenerat, tiap sudut itu positif; karenanya keduanya lebih kecil dari $90^\circ$.

Jika satu sudut $37^\circ$, sudut lainnya $90-37=53^\circ$. Nilai $95^\circ$ untuk salah satu sudut bukan data sah bagi segitiga kanan.

Diagonal persegi panjang sama panjang: segitiga $PQR$ dan $QPS$ masing-masing siku pada $Q$ dan $P$, berbagi kaki $PQ$ dan $QR=PS$. RT memberikan hipotenusa $PR=QS$. Ini tidak memerlukan teorema jumlah sudut umum.

Untuk jajargenjang miring, diagonal tidak mesti sama. Contoh sebagai preview koordinat: $A=(0,0),B=(4,0),C=(5,2),D=(1,2)$. Diagonal pertama memiliki perpindahan horizontal 5 dan vertikal 2, kedua horizontal 3 dan vertikal 2; dengan formula jarak yang akan dibuktikan di Bab 6, panjangnya $\sqrt{29}$ dan $\sqrt{13}$. Konstruksi fisik dapat mengusulkan counterexample; bukti analitik lengkap menggunakan hasil Bab 6.

## 3. Dua garis dan transversal

![Posisi sudut pada transversal dan segitiga](assets/triangle-transversal.svg)

Nomori sudut di setiap titik potong dengan posisi kiri atas, kanan atas, kanan bawah, kiri bawah; di perpotongan atas gunakan $1,2,3,4$, di bawah $5,6,7,8$. Untuk gambar di atas, kedua garis mendatar dinyatakan sejajar.

Sudut sehadap: $(1,5),(2,6),(3,7),(4,8)$. Alternat dalam: $(3,5),(4,6)$. Alternat luar: $(1,7),(2,8)$. Sepihak dalam: $(3,6),(4,5)$. Sudut bertolak belakang: $(1,3),(2,4),(5,7),(6,8)$. Tetap ingat: nama pasangan tergantung posisi, bukan angka yang kebetulan sama.

**Teorema.** Dua garis sejajar yang dipotong transversal mempunyai sudut sehadap sama besar dan sudut alternat dalam sama besar.

Bukti. Jika transversal tegak lurus salah satu, PERP2 menjadikannya tegak lurus yang lain, semua sudut $90^\circ$. Jika tidak, pilih $Q$ pada transversal di luar pita kedua garis, dan tarik garis dari $Q$ yang tegak lurus garis pertama. PERP2 membuat garis baru tegak lurus garis kedua juga.

Dua segitiga kanan yang terbentuk memiliki sudut lancip yang sama di $Q$: kedua sinar dari $Q$ menuju pita sama arah masing-masing. Sudut lancip pada perpotongan transversal dan masing-masing garis adalah pelengkap dari sudut di $Q$.

Jadi kedua sudut lancip sehadap sama besar. Apabila transversal miring ke arah lain, label kiri/kanan ditukar; kesimpulan tidak berubah. Sudut tumpul sehadap juga sama karena masing-masing merupakan suplementer sudut lancip tersebut.

Sudut bertolak belakang sudah dibuktikan sama; mengganti salah satu sudut sehadap dengan lawannya menghasilkan alternat dalam sama. Demikian pula alternat luar. Sepihak dalam saling suplementer, sebab satu sudutnya suplementer sudut alternat yang sama besar dengan yang lain.

Contoh: $m_2=68^\circ$. Maka $m_6=m_4=m_8=68^\circ$; $m_1=m_3=m_5=m_7=112^\circ$. Sudut 3 dan 6 berjumlah 180, bukan keduanya sama kecuali semuanya siku.

### 3.1 Arah sebaliknya

Jika dua garis dipotong transversal di titik berbeda dan satu pasangan sudut sehadap tepat sama, maka keduanya sejajar. Bukti: melalui titik potong kedua buat satu-satunya garis sejajar garis pertama (PAR2). Garis baru menghasilkan sudut sehadap yang sama dengan garis pertama menurut teorema sebelumnya.

Karena sudut awal di titik kedua juga sama dan posisi sinar yang dimaksud sudah ditentukan pada sisi transversal yang sama, sinar garis baru dan sinar garis kedua berimpit. Dengan keunikan garis melalui dua titik, kedua garis tersebut sama. Maka garis kedua sejajar garis pertama.

Alternat dalam sama juga cukup, lewat sudut bertolak belakang. Sepihak dalam berjumlah $180^\circ$ juga cukup, dengan mengambil suplementer. Namun sembarang dua sudut pada dua garis berbeda yang sama bukan kriteria: posisi relatif terhadap transversal wajib terpenuhi.

Lebih jauh, jangan membuat garis tegak lurus terhadap dua garis sembarang lalu menggunakannya untuk membuktikan kesamaan sudut: keberadaan garis tegak lurus bersama justru memerlukan kesejajaran yang sedang dipersoalkan.

**Konstruksi.** Untuk membuat garis melalui $P$ sejajar garis $L$: bila $P\in L$, garis itu adalah $L$ (konvensi kesejajaran inklusif R8). Bila tidak, tarik $K$ melalui $P$ dan suatu $O\in L$. Salin sudut yang dibentuk oleh $K,L$ di $O$ ke $P$, pada posisi sehadap. Tarik garis melalui $P$ dan titik baru pada sinar salinan. Teorema converse menjamin kesejajaran dalam geometri ideal. Kesalahan busur jangka merupakan isu pengukuran, bukan kontra terhadap teorema.

## 4. Seluruh segitiga

**Teorema.** Untuk segitiga nondegenerat $ABC$ dalam bidang Euclidean,

```math
m(\angle A)+m(\angle B)+m(\angle C)=180^\circ.
```

Bukti. Tarik garis $XY$ melalui $B$ sejajar $AC$, letakkan $X$ di sisi kiri gambar dan $Y$ di kanan. Untuk konfigurasi pada ilustrasi, $A$ berada di bawah kiri $B$, $C$ di bawah kanan. Putar atau cerminkan seluruh gambar bila diperlukan.

Karena $AB$ transversal, $\angle XBA=\angle BAC$ (alternat dalam); karena $BC$ transversal, $\angle CBY=\angle BCA$. Ketiga sektor $XBA,ABC,CBY$ mengisi sudut lurus tanpa saling tumpang tindih interior. Jumlahnya $180^\circ$. Substitusi menghasilkan klaim.

Ini fakta deduktif dalam geometri Euclidean: pada permukaan bola lintasan lingkaran besar dapat memiliki tiga sudut siku. Jangan memperlakukan bukti paralel bidang sebagai hukum semua permukaan.

Contoh: $A=56^\circ,B=83^\circ$ memberi $C=41^\circ$. Jika sudut-sudut $2x,3x,4x$, maka $9x=180$, $x=20$; sudutnya $40,60,80$. Jika dua sudut masing-masing lebih dari 90, jumlahnya sudah lebih dari 180; kontradiksi. Tiga sudut lancip tentu mungkin (misalnya segitiga sama sisi, ketiganya 60, konstruksi dan bukti kesamaan sudut akan diperdalam). Sudut siku pun paling banyak satu.

### 4.1 Sudut luar dan diagonal

Perpanjang $AC$ melewati $C$ ke $D$. Sudut dalam $\angle ACB$ dan sudut luar $\angle BCD$ membentuk sudut lurus. Maka

```math
m(\angle BCD)=180^\circ-C=A+B.
```

Ini tidak berarti sudut luar sama dengan salah satu sudut jauh. Jika $A=49,B=72$, sudut luar $121^\circ$.

Untuk segiempat cembung, satu diagonal membagi interior menjadi dua segitiga; jumlah empat sudutnya $360^\circ$. Untuk segiempat sederhana cekung, gunakan diagonal yang berada di interior dari vertex refleks ke vertex nonbertetangga; sudut refleks adalah jumlah dua bagian sudut. Jadi jumlahnya tetap $360^\circ$. Bangun bersilangan sendiri tidak mengikuti konsep interior sederhana ini. Persegi dan persegi panjang adalah kasus khusus $4(90^\circ)=360^\circ$.

Pada jajargenjang, dua sudut bersebelahan saling suplementer (sepihak dalam di garis sisi sejajar), dan sudut berhadapan sama: jika $A+B=180$ dan $B+C=180$, maka $A=C$; demikian juga $B=D$. Misalnya $A=124$ memberikan $B=D=56,C=124$. Persegi panjang memberi semua 90, relasi tetap berlaku.

### 4.2 Jalur zigzag

Misalkan dua garis mendatar sejajar. Titik $P$ di antara keduanya; sinar $PU$ menuju kanan atas membentuk sudut $28^\circ$ dari arah kanan mendatar; $PV$ menuju kanan bawah membentuk $39^\circ$ dari arah kanan mendatar.

Sudut $UPV=28+39=67^\circ$. Untuk memperoleh nilai ini dari sudut di titik $U,V$ saja, gambar garis bantu melalui $P$ sejajar kedua garis semula. Pindahkan sudut via sehadap atau alternat, lalu gunakan penjumlahan.

Jika kedua sinar di atas arah kanan, sudutnya selisih, bukan jumlah. Jika arah satu sinar dibalik, sektor yang diminta berubah menjadi suplementer. Tentukan sektor sebelum menghitung.

### 4.3 Bisektor, tinggi, dan pasangan sudut

Dalam segitiga $ABC$, bisektor dalam dari $A$ dan $B$ bertemu di titik interior $P$. $\angle PAB=A/2$ serta $\angle PBA=B/2$. Jadi

```math
\angle APB=180^\circ-(A+B)/2=90^\circ+C/2.
```

Coba konstruksi tiga bisektor dengan jangka: biasanya berpotongan di satu titik. Kejadian ini menjadi dugaan yang akan dibuktikan melalui jarak ke sisi pada bab terkait; satu gambar tidak membuktikan konkruensi. 

Dalam segitiga $ABC$ siku di $C$, tinggi dari $C$ pada hipotenusa $AB$ bertemu di $H$. Maka $\angle AHC=\angle CHB=90^\circ$, $\angle CAH=\angle CAB=A$, dan $\angle CBH=B$. Pada segitiga $AHC$, $\angle ACH=90-A=B$; pada $CHB$, $\angle HCB=90-B=A$.

Jadi kedua segitiga kecil dan segitiga besar memiliki tiga sudut yang bersesuaian sama; panjang mungkin berbeda dan teorema kesebangunan menyusul. Titik $H$ berada di antara $A$ dan $B$: jika $H$ di luar atau berimpit ujung, segitiga besar akan memiliki sudut di $A$ atau $B$ setidaknya $90^\circ$, bertentangan dengan hasil §2.

### 4.4 Membandingkan sudut dari garis-garis tegak lurus

Jika $L\parallel K$ dan $M\perp L$, maka $M\perp K$. Jika sinar pertama membentuk sudut lancip $x$ terhadap $M$ dan sinar kedua membentuk $y=x$ terhadap arah $M$ yang sesuai, sudut lancipnya terhadap $L,K$ adalah $90-x$ dan $90-y$, sama.

Apabila dua garis $AB$ dan $XY$ tegak lurus dua garis sejajar $L_1,L_2$, masing-masing juga tegak lurus garis lainnya; teorema common perpendicular memberi $AB\parallel XY$ (dalam konvensi inklusif). Setiap transversal yang memotong keduanya memberi pasangan sudut sehadap sama besar.

Untuk dua sinar membentuk sudut $a$ di $O$, ambil titik $P,Q$ pada masing-masing sinar dan normal bertemu di $T$ sehingga $OPTQ$ segiempat sederhana cembung. Sudut di $P,Q$ adalah 90; maka $a+\angle PTQ=180$. Ini menjelaskan mengapa sudut yang dibentuk dua normal dapat berupa suplementer, bukan selalu salinan $a$.

Jika salah satu sinar normal dibalik, sudut baru menjadi $180-(180-a)=a$. Untuk konstruksi silang, perhatikan bahwa rotasi kedua arah oleh $90^\circ$ yang sama menjaga selisih arah, sedangkan rotasi dengan pilihan arah berlawanan membalik satu sinar dan menghasilkan suplementer. Ini penalaran sudut, bukan klaim posisi titik tanpa syarat.

## 5. Sudut datang dan pantul

![Pantulan dua kali pada cermin tegak lurus](assets/reflection-corner.svg)

Cermin ideal dalam bidang direpresentasikan oleh garis; normal ialah garis yang tegak lurus cermin di titik sentuh. Sudut datang $i$ diukur dari sinar yang menunjuk kembali ke asal terhadap normal pada sisi datang; sudut pantul $r$ dari sinar keluar terhadap normal yang sama.

**Hukum model pantulan spekular: $i=r$.** Sudut terhadap garis cermin adalah $90-i$ dan $90-r$, sehingga sama pula. Bukan berarti sinar selalu berbalik ke asal: hanya pada datang tegak lurus ($i=0$). Sinar tepat menyinggung permukaan ($i=90$) adalah batas, bukan tumbukan pantulan yang terdefinisi seperti kasus interior.

Model analog pada bola biliar ideal tanpa putaran dan dinding datar: komponen kecepatan tegak lurus dinding berubah arah, komponen sejajar tetap. Dalam contoh ini abaikan gesekan, deformasi, kehilangan energi, putaran dan detail kontak. Hukum yang dimodelkan menjadi asumsi, bukan deduksi dari RT. Realitas harus diukur jika ingin klaim eksperimental.

### 5.1 Dua sisi siku

Anggap cermin mendatar dan vertikal saling tegak lurus. Sinar menyentuh keduanya, bukan vertex bersama; lintasan berada pada bidang. Jika arah awal diwakili pasangan komponen $(u,v)$, pantulan terhadap cermin mendatar mempertahankan komponen mendatar dan membalik komponen vertikal: $(u,-v)$.

Pantulan terhadap cermin vertikal berikutnya memberi $(-u,-v)$. Kedua pantulan bersama membalik arah. Penjelasan tanpa koordinat: bila lintasan antara dua sentuhan membentuk sudut lancip $\alpha$ terhadap cermin pertama, ia membentuk $90-\alpha$ terhadap cermin kedua.

Hukum pantulan membuat sinar sebelum pantulan pertama dan lintasan penghubung memiliki sudut $\alpha$ terhadap cermin pertama, serta lintasan keluar membentuk $90-\alpha$ terhadap cermin kedua. Karena kedua cermin tegak lurus, garis masuk dan keluar mempunyai sudut sehadap sama terhadap penyangga cermin pertama (perhatikan sisi yang bersesuaian pada gambar).

Converse transversal memberi kedua garis sejajar; arah tempuhnya berlawanan akibat kedua komponen berganti tanda. Komponen pasangan hanya representasi perpindahan pada dua sumbu tegak lurus; teori vektor formal datang nanti.

Contoh arah $(-3,-2)$ menuju cermin mendatar lebih dahulu: setelah sentuhan pertama $(-3,2)$; setelah cermin vertikal $(3,2)$. Garis masuk dan keluar tidak harus berimpit. Jika satu komponen nol, lintasan ideal biasanya tidak mengenai dua cermin yang berbeda; jika sentuhan terjadi tepat pada vertex, model dua tumbukan berurutan tidak berlaku tanpa aturan tambahan.

### 5.2 Batas tiga dimensi

R8 hlm. 63–64 memperluas dua pantulan ke ruang tanpa membatasi arah dengan cukup. Secara umum klaim itu salah. Ambil dua bidang cermin tegak lurus dengan normal masing-masing sumbu $x$ dan $y$. Arah $(u,v,w)$ berubah menjadi $(-u,v,w)$ lalu $(-u,-v,w)$.

Bila $w=0$, hasil adalah tepat arah balik. Bila $w\ne0$ serta ada komponen melintang bukan nol, hasil bukan kelipatan arah awal: misalnya $(1,2,3)\mapsto(-1,-2,3)$, bukan $(-1,-2,-3)$. Arah sejajar garis pertemuan dua cermin adalah kasus yang tidak memberikan dua tumbukan normal.

**Tiga** cermin yang saling tegak lurus, masing-masing membalik satu komponen, memberikan $(-u,-v,-w)$ setelah satu tumbukan di masing-masing. Itu geometri ideal *corner cube* atau reflektor sudut kubus; syarat ketiga tumbukan dan bidang ideal penting.

Tidak membuktikan tiap sinar di setiap orientasi akan mengenai semua permukaan. Sumber menghubungkan topik dengan pengukuran jarak bulan; di sini tidak mengulang generalisasi dua pantulan yang keliru dan tidak mengajukan hasil pengukuran astronomi.

## 6. Kesalahan yang perlu dihentikan

- Menjumlahkan tiga sudut ke $180$ ketika teorema Euclidean tidak berlaku.
- Mengambil sudut sepihak dalam sama besar tanpa memeriksa bahwa jumlahnya seharusnya $180$.
- Menyamakan arah berlawanan dengan dua garis yang saling tegak lurus.
- Mengubah sudut yang tampak siku pada gambar menjadi asumsi tanpa label atau bukti.
- Mencoba membuktikan garis sejajar dengan mengasumsikan common perpendicular yang belum diketahui ada.
- Menganggap pengukuran dengan busur derajat membuktikan kesamaan eksak; pada gambar latihan pengukuran justru toleransi alat wajar.
- Menggunakan dua pantulan 3D untuk mengklaim retrorefleksi umum tanpa komponen sejajar perpotongan diperiksa.

## 7. Latihan

Selesaikan dengan menuliskan teorema yang dipakai setiap kali, jangan mengandalkan penampilan gambar. Unit sudut derajat kecuali dinyatakan lain.
1. Segitiga kanan mempunyai satu sudut lancip 13°. Tentukan lainnya.

2. Segitiga kanan mempunyai satu sudut lancip 26°. Tentukan lainnya.

3. Segitiga kanan mempunyai satu sudut lancip 38°. Tentukan lainnya.

4. Segitiga kanan mempunyai satu sudut lancip 42°. Tentukan lainnya.

5. Segitiga kanan mempunyai satu sudut lancip 57°. Tentukan lainnya.

6. Segitiga kanan mempunyai satu sudut lancip 68°. Tentukan lainnya.

7. Segitiga kanan mempunyai satu sudut lancip 76°. Tentukan lainnya.

8. Segitiga kanan mempunyai satu sudut lancip 83°. Tentukan lainnya.

9. Dua sudut segitiga adalah 29° dan 76°. Cari ketiganya.

10. Dua sudut segitiga adalah 104° dan 31°. Cari ketiganya.

11. Dua sudut segitiga adalah 63° dan 52°. Cari ketiganya.

12. Dua sudut segitiga adalah 90° dan 27°. Cari ketiganya.

13. Dua sudut segitiga adalah 17° dan 148°. Cari ketiganya.

14. Dua sudut segitiga adalah 40° dan 40°. Cari ketiganya.

15. Dua sudut segitiga adalah 75° dan 86°. Cari ketiganya.

16. Dua sudut segitiga adalah 52° dan 93°. Cari ketiganya.

17. Gunakan penomoran transversal §3. Jika $m_2=19^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

18. Gunakan penomoran transversal §3. Jika $m_2=32^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

19. Gunakan penomoran transversal §3. Jika $m_2=48^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

20. Gunakan penomoran transversal §3. Jika $m_2=59^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

21. Gunakan penomoran transversal §3. Jika $m_2=71^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

22. Gunakan penomoran transversal §3. Jika $m_2=77^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

23. Gunakan penomoran transversal §3. Jika $m_2=89^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

24. Gunakan penomoran transversal §3. Jika $m_2=101^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

25. Gunakan penomoran transversal §3. Jika $m_2=138^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

26. Gunakan penomoran transversal §3. Jika $m_2=157^\circ$ dan garis sejajar, carilah tujuh sudut lain. Jelaskan 3 dan 6.

27. Sudut segitiga berbanding 1:3:6. Cari ketiganya.

28. Sudut segitiga berbanding 2:3:5. Cari ketiganya.

29. Sudut segitiga berbanding 3:4:5. Cari ketiganya.

30. Sudut segitiga berbanding 1:2:2. Cari ketiganya.

31. Sudut segitiga berbanding 1:1:4. Cari ketiganya.

32. Sudut segitiga berbanding 3:5:7. Cari ketiganya.

33. Dua garis mendatar sejajar, P di antaranya; sinar PU ke kanan atas membentuk 23° terhadap garis sejajar melalui P, PV ke kanan bawah 51° terhadapnya. Tentukan sudut UPV dan suplementernya.

34. Dua garis mendatar sejajar, P di antaranya; sinar PU ke kanan atas membentuk 34° terhadap garis sejajar melalui P, PV ke kanan bawah 42° terhadapnya. Tentukan sudut UPV dan suplementernya.

35. Dua garis mendatar sejajar, P di antaranya; sinar PU ke kanan atas membentuk 42° terhadap garis sejajar melalui P, PV ke kanan bawah 66° terhadapnya. Tentukan sudut UPV dan suplementernya.

36. Dua garis mendatar sejajar, P di antaranya; sinar PU ke kanan atas membentuk 63° terhadap garis sejajar melalui P, PV ke kanan bawah 18° terhadapnya. Tentukan sudut UPV dan suplementernya.

37. Dua garis mendatar sejajar, P di antaranya; sinar PU ke kanan atas membentuk 24° terhadap garis sejajar melalui P, PV ke kanan bawah 85° terhadapnya. Tentukan sudut UPV dan suplementernya.

38. Dua garis mendatar sejajar, P di antaranya; sinar PU ke kanan atas membentuk 13° terhadap garis sejajar melalui P, PV ke kanan bawah 83° terhadapnya. Tentukan sudut UPV dan suplementernya.

39. Sudut A jajargenjang 27°. Tentukan B,C,D.

40. Sudut A jajargenjang 61°. Tentukan B,C,D.

41. Sudut A jajargenjang 83°. Tentukan B,C,D.

42. Sudut A jajargenjang 119°. Tentukan B,C,D.

43. Sudut A jajargenjang 134°. Tentukan B,C,D.

44. Sudut A jajargenjang 153°. Tentukan B,C,D.

45. Bisektor dalam A dan B bertemu di P di dalam segitiga ABC. Jika C=26°, cari APB.

46. Bisektor dalam A dan B bertemu di P di dalam segitiga ABC. Jika C=44°, cari APB.

47. Bisektor dalam A dan B bertemu di P di dalam segitiga ABC. Jika C=61°, cari APB.

48. Bisektor dalam A dan B bertemu di P di dalam segitiga ABC. Jika C=82°, cari APB.

49. Bisektor dalam A dan B bertemu di P di dalam segitiga ABC. Jika C=106°, cari APB.

50. Bisektor dalam A dan B bertemu di P di dalam segitiga ABC. Jika C=132°, cari APB.

51. Segiempat sederhana mempunyai tiga sudut 87°, 102°, 91°. Cari sudut keempat, tentukan refleks atau tidak.

52. Segiempat sederhana mempunyai tiga sudut 45°, 96°, 121°. Cari sudut keempat, tentukan refleks atau tidak.

53. Segiempat sederhana mempunyai tiga sudut 100°, 100°, 100°. Cari sudut keempat, tentukan refleks atau tidak.

54. Segiempat sederhana mempunyai tiga sudut 25°, 30°, 70°. Cari sudut keempat, tentukan refleks atau tidak.

55. Segiempat sederhana mempunyai tiga sudut 43°, 83°, 90°. Cari sudut keempat, tentukan refleks atau tidak.

56. Sudut A dan B masing-masing 31° dan 47°. Perpanjang AC lewat C. Tentukan sudut luar.

57. Sudut A dan B masing-masing 41° dan 89°. Perpanjang AC lewat C. Tentukan sudut luar.

58. Sudut A dan B masing-masing 76° dan 58°. Perpanjang AC lewat C. Tentukan sudut luar.

59. Sudut A dan B masing-masing 102° dan 29°. Perpanjang AC lewat C. Tentukan sudut luar.

60. Sudut A dan B masing-masing 27° dan 123°. Perpanjang AC lewat C. Tentukan sudut luar.

61. ABC kanan di C, $A=15^\circ$. Turunkan tinggi CH pada AB. Tentukan ACH dan HCB.

62. ABC kanan di C, $A=38^\circ$. Turunkan tinggi CH pada AB. Tentukan ACH dan HCB.

63. ABC kanan di C, $A=56^\circ$. Turunkan tinggi CH pada AB. Tentukan ACH dan HCB.

64. ABC kanan di C, $A=77^\circ$. Turunkan tinggi CH pada AB. Tentukan ACH dan HCB.

65. Dapatkah 4, 4, 5 menjadi panjang sisi segitiga nondegenerat?

66. Dapatkah 8, 11, 17 menjadi panjang sisi segitiga nondegenerat?

67. Dapatkah 2, 6, 8 menjadi panjang sisi segitiga nondegenerat?

68. Dapatkah 7, 12, 21 menjadi panjang sisi segitiga nondegenerat?

69. Dapatkah 12, 12, 12 menjadi panjang sisi segitiga nondegenerat?

70. Dapatkah 4, 9, 8 menjadi panjang sisi segitiga nondegenerat?

71. Arah awal $(-2,-3)$. Pantul mendatar lalu vertikal; tuliskan arah setiap tahap.

72. Arah awal $(-5,-4)$. Pantul mendatar lalu vertikal; tuliskan arah setiap tahap.

73. Arah awal $(-1,-6)$. Pantul mendatar lalu vertikal; tuliskan arah setiap tahap.

74. Arah awal $(-8,-3)$. Pantul mendatar lalu vertikal; tuliskan arah setiap tahap.

75. Buktikan dua sudut kanan selain siku berjumlah 90°, tanpa jumlah sudut umum.

76. Buktikan diagonal persegi panjang sama; apakah semua jajargenjang harus demikian?

77. Pada garis sejajar, buktikan pasangan sehadap dengan common perpendicular yang sah.

78. Buktikan jumlah sudut segitiga melalui garis bantu, tanpa memotong kertas.

79. Dua sudut sehadap 72°, garis belum diketahui sejajar. Apa kesimpulan bila titik potong berbeda?

80. Terangkan mengapa argumen dua garis sembarang dengan common perpendicular tidak sah.

81. Buktikan pasangan sudut berhadapan jajargenjang sama besar.

82. Buktikan dua garis tegak lurus pada dua garis sejajar juga sejajar.

83. L∥K dan M⊥L. Dua sinar membentuk sudut yang sama 46° dengan arah vertikal M yang sesuai. Sudut lancipnya terhadap garis horizontal?

84. Segiempat OPTQ memiliki siku di P,Q dan sudut O=67°. Cari T dan sudut setelah salah satu sinar di T dibalik.

85. Buktikan sudut exterior sama dengan dua sudut jauh.

86. Gunakan dua sinar yang membentuk 0° dari P; apa relasi titik ujungnya?

87. Jika d(X,Z)=d(X,Y)+d(Y,Z), apa kesimpulan?

88. Beri contoh dua titik berjarak ≤2r tetapi keduanya di luar cakram pusat P.

89. Konstruksi tiga bisektor dalam sebuah segitiga sembarang. Apa yang terlihat?

90. Gunakan busur derajat pada gambar transversal. Ukur sudut lancip, bandingkan dengan suplementer.

91. Dua sudut dalam segitiga tumpul, mungkin? Beri contoh tiga lancip.

92. Garis normal pada dua cermin saling tegak lurus; arah 3D (2,3,4). Apakah dua pantulan membalik arah?

93. Sudut datang 36° dari normal, cari sudut terhadap cermin sebelum dan sesudah.

94. Buktikan dua pantulan bidang di cermin siku membalik arah.

## 8. Evaluasi mandiri

Kerjakan tanpa melihat kunci. Kesalahan asumsi posisi atau konteks fisika dihitung sama seriusnya dengan kesalahan aritmetika.

1. Segitiga ABC, A=34°, B=49°. Cari C dan sudut luar pada C.

2. Segitiga ABC, A=71°, B=23°. Cari C dan sudut luar pada C.

3. Segitiga ABC, A=84°, B=31°. Cari C dan sudut luar pada C.

4. Segitiga ABC, A=15°, B=60°. Cari C dan sudut luar pada C.

5. Segitiga ABC, A=49°, B=49°. Cari C dan sudut luar pada C.

6. Transversal memotong L,K sejajar. Sudut 3=28°. Cari sudut 5,6,8.

7. Transversal memotong L,K sejajar. Sudut 3=67°. Cari sudut 5,6,8.

8. Transversal memotong L,K sejajar. Sudut 3=99°. Cari sudut 5,6,8.

9. Transversal memotong L,K sejajar. Sudut 3=132°. Cari sudut 5,6,8.

10. C=38°; bisektor A,B bertemu di P. Cari APB.

11. C=72°; bisektor A,B bertemu di P. Cari APB.

12. C=114°; bisektor A,B bertemu di P. Cari APB.

13. Buktikan jumlah sudut umum tanpa RT secara langsung, dengan teorema alternat yang sudah terbukti.

14. Buktikan tinggi dari sudut kanan menghasilkan dua segitiga dengan himpunan ukuran sudut sama.

15. Jika satu pasangan dalam sepihak jumlah 180, tetapi garis belum diketahui sejajar, buktikan sejajar.

16. Segiempat sederhana memiliki sudut 40°,55°,65°. Cari keempat; bisa cembung?

17. Jika garis tegak lurus L,K keduanya, dengan L,K berbeda, apa simpulan? Jelaskan.

18. Buktikan sudut antara dua garis normal yang membentuk segiempat cembung bersama dua sinar adalah suplementer sudut pangkal.

19. Buat satu garis paralel melalui titik luar dengan jangka lewat salin sudut.

20. Jika sudut luar segitiga 130° dan salah satu sudut jauh 61°, cari sudut jauh lain dan sudut interior di vertex luar.

21. Beri contoh ketika dua sudut sehadap sama tetapi pembuktian kesejajaran tidak dapat digunakan karena prasyarat gagal.

22. Arah 3D (−2,−4,5) setelah pantul normal x,y,z masing-masing sekali? Dua pertama?

23. Gambarlah satu segitiga lain, ukur tiap sudut dengan busur, dan pisahkan observasi dari bukti.

24. Dalam segitiga kanan, apakah sudut $0^\circ$ diperbolehkan sebagai salah satu sudut lainnya?

25. Sudut datang dihitung 25° terhadap permukaan. Berapa terhadap normal, dan apa status hukum yang menghubungkan arah pantul?

## 9. Pembahasan latihan

1. $90-13=77^\circ$.

2. $90-26=64^\circ$.

3. $90-38=52^\circ$.

4. $90-42=48^\circ$.

5. $90-57=33^\circ$.

6. $90-68=22^\circ$.

7. $90-76=14^\circ$.

8. $90-83=7^\circ$.

9. $180-29-76=75^\circ$ untuk sudut ketiga.

10. $180-104-31=45^\circ$ untuk sudut ketiga.

11. $180-63-52=65^\circ$ untuk sudut ketiga.

12. $180-90-27=63^\circ$ untuk sudut ketiga.

13. $180-17-148=15^\circ$ untuk sudut ketiga.

14. $180-40-40=100^\circ$ untuk sudut ketiga.

15. $180-75-86=19^\circ$ untuk sudut ketiga.

16. $180-52-93=35^\circ$ untuk sudut ketiga.

17. $m_4=m_6=m_8=19^\circ$, $m_1=m_3=m_5=m_7=161^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 19+161=180.

18. $m_4=m_6=m_8=32^\circ$, $m_1=m_3=m_5=m_7=148^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 32+148=180.

19. $m_4=m_6=m_8=48^\circ$, $m_1=m_3=m_5=m_7=132^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 48+132=180.

20. $m_4=m_6=m_8=59^\circ$, $m_1=m_3=m_5=m_7=121^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 59+121=180.

21. $m_4=m_6=m_8=71^\circ$, $m_1=m_3=m_5=m_7=109^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 71+109=180.

22. $m_4=m_6=m_8=77^\circ$, $m_1=m_3=m_5=m_7=103^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 77+103=180.

23. $m_4=m_6=m_8=89^\circ$, $m_1=m_3=m_5=m_7=91^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 89+91=180.

24. $m_4=m_6=m_8=101^\circ$, $m_1=m_3=m_5=m_7=79^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 101+79=180.

25. $m_4=m_6=m_8=138^\circ$, $m_1=m_3=m_5=m_7=42^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 138+42=180.

26. $m_4=m_6=m_8=157^\circ$, $m_1=m_3=m_5=m_7=23^\circ$. Sudut 3 dan 6 merupakan sepihak dalam; 157+23=180.

27. $x=180/(1+3+6)=18$; sudut 18°, 54°, 108°.

28. $x=180/(2+3+5)=18$; sudut 36°, 54°, 90°.

29. $x=180/(3+4+5)=15$; sudut 45°, 60°, 75°.

30. $x=180/(1+2+2)=36$; sudut 36°, 72°, 72°.

31. $x=180/(1+1+4)=30$; sudut 30°, 30°, 120°.

32. $x=180/(3+5+7)=12$; sudut 36°, 60°, 84°.

33. $23+51=74^\circ$; suplementer $180-74=106^\circ$. Garis bantu sejajar memindahkan sudut dari titik potong.

34. $34+42=76^\circ$; suplementer $180-76=104^\circ$. Garis bantu sejajar memindahkan sudut dari titik potong.

35. $42+66=108^\circ$; suplementer $180-108=72^\circ$. Garis bantu sejajar memindahkan sudut dari titik potong.

36. $63+18=81^\circ$; suplementer $180-81=99^\circ$. Garis bantu sejajar memindahkan sudut dari titik potong.

37. $24+85=109^\circ$; suplementer $180-109=71^\circ$. Garis bantu sejajar memindahkan sudut dari titik potong.

38. $13+83=96^\circ$; suplementer $180-96=84^\circ$. Garis bantu sejajar memindahkan sudut dari titik potong.

39. $B=D=180-27=153^\circ$, $C=27^\circ$.

40. $B=D=180-61=119^\circ$, $C=61^\circ$.

41. $B=D=180-83=97^\circ$, $C=83^\circ$.

42. $B=D=180-119=61^\circ$, $C=119^\circ$.

43. $B=D=180-134=46^\circ$, $C=134^\circ$.

44. $B=D=180-153=27^\circ$, $C=153^\circ$.

45. $90+26/2=103^\circ$.

46. $90+44/2=112^\circ$.

47. $90+61/2=120.5^\circ$.

48. $90+82/2=131^\circ$.

49. $90+106/2=143^\circ$.

50. $90+132/2=156^\circ$.

51. $360-87-102-91=80^\circ$; bukan refleks.

52. $360-45-96-121=98^\circ$; bukan refleks.

53. $360-100-100-100=60^\circ$; bukan refleks.

54. $360-25-30-70=235^\circ$; refleks.

55. $360-43-83-90=144^\circ$; bukan refleks.

56. $A+B=78^\circ$.

57. $A+B=130^\circ$.

58. $A+B=134^\circ$.

59. $A+B=131^\circ$.

60. $A+B=150^\circ$.

61. $ACH=90-15=75^\circ=B$ dan $HCB=A=15^\circ$.

62. $ACH=90-38=52^\circ=B$ dan $HCB=A=38^\circ$.

63. $ACH=90-56=34^\circ=B$ dan $HCB=A=56^\circ$.

64. $ACH=90-77=13^\circ=B$ dan $HCB=A=77^\circ$.

65. $4+4>5$; memenuhi ketaksamaan ketat, dapat.

66. $8+11>17$; memenuhi ketaksamaan ketat, dapat.

67. $2+6=8$; tidak.

68. $7+12<21$; tidak.

69. $12+12>12$; memenuhi ketaksamaan ketat, dapat.

70. $4+8>9$; memenuhi ketaksamaan ketat, dapat.

71. $(-2,3)\to(2,3)$, akhir berlawanan arah.

72. $(-5,4)\to(5,4)$, akhir berlawanan arah.

73. $(-1,6)\to(1,6)$, akhir berlawanan arah.

74. $(-8,3)\to(8,3)$, akhir berlawanan arah.

75. Susun persegi panjang dari dua kaki; diagonal membuat dua segitiga kanan. RT memadankan dua sudut di pangkal diagonal dengan dua sudut lancip semula; keduanya membagi siku.

76. Dua segitiga kanan pada dua diagonal memiliki kaki yang sama panjang (sisi berhadapan sama, satu kaki bersama); RT menyamakan hipotenusa. Jajargenjang miring pada §2 memberi counterexample.

77. PERP2 menjamin sebuah garis yang tegak lurus satu sejajar juga tegak lurus lainnya. Dua segitiga kanan dari titik luar memiliki sudut yang sama pada titik itu; komplemennya sama.

78. Garis melalui satu vertex sejajar sisi lawan; dua sudut alternat dalam memindahkan sudut ujung ke vertex ini; tiga sektor membentuk lurus.

79. Sejajar; konstruksi paralel unik dan salin sektor yang sama menunjukkan garis kedua berimpit dengan paralel.

80. Common perpendicular tidak dijamin ada. Jika dua garis berbeda tidak sejajar, asumsi tersebut bertentangan dengan teorema dua garis tegak lurus terhadap satu garis berarti sejajar.

81. Dua pasangan berdekatan mempunyai jumlah 180 melalui relasi sepihak dalam; kurangkan sudut bersama untuk mendapatkan kesamaan.

82. PERP2 menunjukkan keduanya tegak lurus garis pertama; teorema garis tegak lurus pada satu garis memberi kesejajaran.

83. $90-46=44^\circ$ masing-masing, karena PERP2.

84. $T=360-180-67=113^\circ$; pembalikan memberi $67^\circ$.

85. Jumlah sudut triangle 180 dan pasangan linear di vertex 180; kurangkan sudut interior vertex itu.

86. P dan dua ujung segaris; bila ujung berbeda dari P, sinar keduanya sama. Ujung boleh berimpit.

87. Dengan SEG, Y terletak pada ruas XZ, termasuk kemungkinan berimpit ujung.

88. Pada garis bilangan P=0,r=3,X=10,Y=11. XY=1≤6, tetapi jarak dari P masing-masing 10,11 >3.

89. Gambarkan tiga busur salin bisektor memakai jangka. Biasanya satu titik perpotongan, dalam toleransi alat; eksperimen saja belum bukti.

90. Gambar memakai arah horizontal dan kemiringan 1/2 sehingga sudut sekitar 27°, pelengkap lurus sekitar 153°; hasil alat bergantung skala cetak dan perspektif.

91. Tidak, jumlah dua tumpul >180; tiga lancip mungkin, misalnya 50°,60°,70°.

92. (-2,-3,4), bukan (-2,-3,-4); komponen sepanjang tepi tidak berubah.

93. Sudut datang/pantul sama 36° pada model; terhadap cermin masing-masing 54°.

94. Komponen mendatar dan vertikal masing-masing dibalik sekali; (u,v)→(u,−v)→(−u,−v).

## 10. Pembahasan evaluasi

1. $C=97^\circ$; luar=83° karena suplementer.

2. $C=86^\circ$; luar=94° karena suplementer.

3. $C=65^\circ$; luar=115° karena suplementer.

4. $C=105^\circ$; luar=75° karena suplementer.

5. $C=82^\circ$; luar=98° karena suplementer.

6. 5=28°, 6=8=152°.

7. 5=67°, 6=8=113°.

8. 5=99°, 6=8=81°.

9. 5=132°, 6=8=48°.

10. $90+38/2=109^\circ$.

11. $90+72/2=126^\circ$.

12. $90+114/2=147^\circ$.

13. Paralel melalui vertex; dua sudut alternat dan sudut di vertex membuat lurus. RT digunakan sebelumnya sebagai dasar teorema alternat.

14. Keduanya mempunyai satu siku; satu sudut asli dipertahankan di masing-masing, sedangkan komplemen menjadi sudut asli lain.

15. Sudut suplementer pada titik kedua memberi pasangan alternat dalam sama. Ubah ke sehadap via vertikal, lalu converse.

16. $360-160=200^\circ$; refleks, bukan cembung.

17. Keduanya sejajar menurut teorema common perpendicular. Jangan asumsikan adanya garis itu pada L,K sembarang.

18. Dua normal menghasilkan dua siku; jumlah segiempat 360, dua sudut sisanya 180.

19. Tarik transversal, ukur/salin sudut sehadap pada posisi yang sesuai, kemudian tarik garis baru; converse menjamin paralel.

20. Jauh lain 69°, interior 50°.

21. Dua garis dan transversal bertemu hanya di satu titik; tidak ada dua perpotongan berbeda. Atau dua sudut ditandai sembarang bukan pasangan sehadap.

22. Dua pertama (2,4,5), tiga (2,4,−5); hanya ketiga membalik semua komponen.

23. Angka kira-kira 180° setelah dijumlah; teorema berlaku persis melalui garis sejajar, bukan karena satu pengukuran.

24. Tidak untuk segitiga nondegenerat; tiga titik tidak segaris.

25. 65° terhadap normal, sama dengan sudut pantul menurut hukum fisika spekular yang diasumsikan, bukan aksioma bidang.

## 11. Gerbang penguasaan dan kredit

Target: minimal 20/25 evaluasi, benar semua butir tentang prasyarat paralel dan batas model tiga dimensi. Bila belum, kembali ke §§3.1, 4 dan 5.2. Jelaskan ulang satu bukti tanpa membaca, kemudian selesaikan contoh angka baru.

Pembacaan R8 §§1.6–1.7 mencakup seluruh keluarga soal dan latihan tambahan pada hlm. 54–62; ilustrasi hlm. 55–64 diperiksa. Kesesuaian pedagogis bukan reproduksi teks asli. Bukti Pythagoras, formula jarak dan kongruensi umum serta pertemuan tiga bisektor dipelajari sesuai urutan bab berikutnya; tidak diklaim dituntaskan oleh eksperimen ini.
