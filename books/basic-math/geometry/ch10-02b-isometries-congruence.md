# Bab 10.2 B — Karakterisasi isometri dan fondasi deduktif kongruensi

**Sumber:** R8 Bab 12 §§4–6 hlm. 377–389 (hingga indeks); R1 Bab 6 §§5–6 hlm. 163–172 (hingga Bab 7). R8 membangun klasifikasi semua isometri sebagai paling banyak tiga refleksi; R1 memberikan dekomposisi translasi, rotasi, refleksi dan hubungan kongruensi. Bab ini menyatukan kedua pembuktian, menyelesaikan semua 55 seksi R8, bukan semua Basic Math.

## 1. Apa yang harus dibuktikan, dan apa yang belum boleh diasumsikan?

| Istilah | Etimologi | Arti |
|---|---|---|
| Karakterisasi | Yunani *charaktēr*, tanda/ciri. | Syarat yang ekuivalen dengan properti, bukan hanya kumpulan contoh. |
| Klasifikasi | Latin *classis*, golongan. | Mengelompokkan semua objek berdasarkan ciri yang dibuktikan. |
| Dekomposisi | Latin *de-* dan *componere*, mengurai yang tersusun. | Menulis objek sebagai hasil operasi pada bagian sederhana. |
| Kongruensi | Latin *congruere*, bersesuaian/bertemu. | Dua himpunan yang satu merupakan citra lainnya oleh suatu isometri. |
| Ekuivalensi | Latin *aequus* (sama), *valere* (bernilai). | Relasi refleksif, simetris, transitif. |
| Refleksi geser (*refleksi geser*) | Inggris *glide*, meluncur. | Refleksi terhadap garis diikuti translasi sejajar garis tersebut. |
| Orientasi | Latin *oriens*, arah timur/asal. | Pilihan urutan arah positif dalam bidang; refleksi membalikkannya, rotasi dan translasi mempertahankannya. |

Kita sudah mendefinisikan isometri sebagai pemetaan $F$ yang memenuhi persamaan berikut untuk setiap pasangan titik $P$ dan $Q$:

```math
d(F(P),F(Q))=d(P,Q).
```

Refleksi, rotasi, dan translasi merupakan isometri. Ketiganya mempunyai invers. Komposisi dua isometri juga merupakan isometri.

Namun, kita belum boleh menggunakan $F^{-1}$ untuk sembarang isometri $F$ sebelum membuktikan keberadaannya. Dalam bab ini kita akan membuktikan bahwa setiap pemetaan bidang yang mempertahankan jarak dapat dibentuk dari refleksi, rotasi, dan translasi. Dari bentuk ini, inversnya dapat dibangun secara langsung. Injektivitas saja belum cukup untuk menyimpulkan bahwa invers tersebut ada.

Kita akan menggunakan teorema mediatriks dari Bab 7.1, norma dan proyeksi dari Bab 9.2, transformasi dari Bab 10.1, serta teorema ruas dan titik tetap dari Bab 10.2 A.

Hindari pembuktian melingkar. Misalnya, jangan memakai kriteria SAS untuk membuktikan bahwa rotasi adalah isometri, kemudian memakai rotasi untuk membuktikan kriteria SAS itu sendiri. Dalam pembuktian di bawah, pelestarian jarak dari transformasi dasar diperoleh melalui koordinat dan geometri Euclidean yang sudah diterangkan.

**Kunci metode:** Kita akan memilih beberapa titik dan membuat komposisi yang mempertahankan titik-titik tersebut.

Untuk membuktikan bahwa suatu isometri adalah identitas di bidang, kita membutuhkan tiga titik yang tidak segaris. Tiga titik sembarang tidak cukup: sebuah refleksi terhadap garis mempertahankan tak terhingga titik pada garis tersebut, tetapi bukan identitas.

Catatan sumber: R8 hlm. 386 mempunyai kalimat pengantar yang tidak mengulangi syarat ketidaksegarisan, sedangkan teoremanya menyebutkan syarat tersebut. Dalam konstruksi berikut, memperoleh satu atau dua titik tetap berarti memperoleh sedikitnya satu atau dua titik yang diperlukan, bukan menyatakan jumlah seluruh titik tetap.

## 2. Lemma fixed-point dan prosedur paling banyak tiga refleksi

**Lemma 1.** Jika dua titik berbeda $P$ dan $Q$ dipertahankan oleh isometri $F$, seluruh garis yang melalui keduanya juga dipertahankan.

Bukti lengkap diberikan dalam Bab 10.2 A §4. Untuk titik $X$ di ruas $[P,Q]$, pelestarian jarak menjamin bahwa citra $X$ berada di ruas yang sama dan mempunyai jarak yang sama dari $P$. Posisi tersebut tunggal.

Untuk titik di luar ruas melalui $Q$, sifat jarak pada garis menunjukkan bahwa $Q$ terletak di antara $P$ dan citra $X$. Jarak citra $X$ dari $P$ juga sama seperti sebelum dipetakan. Karena posisi pada sinar tersebut tunggal, citra $X$ adalah $X$. Kasus di luar ruas melalui $P$ dibuktikan dengan menukar peran $P$ dan $Q$.

**Lemma 2.** Jika suatu isometri mempertahankan tiga titik yang tidak segaris, isometri itu adalah identitas.

Bukti: misalkan tiga titik tersebut adalah $P,Q,M$. Berdasarkan Lemma 1, seluruh garis $PQ$ dan $PM$ dipertahankan.

- Jika titik $X$ terletak pada salah satunya, maka $X$ sudah merupakan titik tetap.
- Jika tidak, pilih garis melalui $X$ yang tidak sejajar dengan kedua garis dan tidak melalui $P$.
- Garis pilihan ini memotong garis $PQ$ di $Y$ dan garis $PM$ di $Z$. Karena tidak melalui $P$, kedua titik potongnya berbeda.
- Karena $Y$ dan $Z$ tetap, Lemma 1 menyatakan seluruh garis $YZ$ tetap. Khususnya, $X$ tetap.

Hanya sejumlah berhingga arah yang harus dihindari saat memilih garis melalui $X$, sehingga garis yang dibutuhkan memang ada. Karena $X$ sembarang, berlaku $F(X)=X$ untuk seluruh bidang.

Catatan: R8 hlm. 386–387 berganti antara garis $QM$ dan $PM$ dalam penjelasannya. Salah satu pilihan dapat dipakai secara konsisten selama titik perpotongan bersama dihindari.

**Lemma 3.** Suatu isometri dapat dikomposisikan dengan paling banyak satu refleksi untuk memperoleh sebuah titik tetap.

Jika $F$ bukan identitas, pilih $P$ dengan $P'=F(P)$ yang berbeda dari $P$. Misalkan $L_1$ adalah mediatriks ruas $PP'$. Refleksi $R_1$ pada $L_1$ mengirim $P'$ tepat ke $P$.

Maka $H_1=R_1\circ F$ merupakan isometri yang mempunyai titik tetap $P$. Jika sejak awal $F$ sudah memiliki titik tetap, kita dapat langsung menggunakan titik tersebut tanpa menambah refleksi.

**Lemma 4.** Jika isometri $H$ mempunyai satu titik tetap $P$, paling banyak satu refleksi tambahan menghasilkan dua titik tetap.

Pilih $Q\ne P$. Jika $H(Q)=Q$, kita sudah selesai. Jika tidak, tulis $Q'=H(Q)$.

Karena $P$ tetap dan $H$ mempertahankan jarak, berlaku

```math
d(P,Q')=d(P,Q).
```

Maka $P$ berada pada mediatriks $L_2$ dari ruas $QQ'$. Refleksi $R_2$ pada garis ini mempertahankan $P$ serta mengirim $Q'$ ke $Q$. Dengan demikian $H_2=R_2\circ H$ mempertahankan $P$ dan $Q$. Langkah kedua tidak merusak hasil langkah pertama.

**Lemma 5.** Isometri $H$ yang mempertahankan dua titik berbeda $P,Q$ adalah identitas atau refleksi pada garis $PQ$.

Berdasarkan Lemma 1, seluruh garis $PQ$ dipertahankan. Andaikan $H$ bukan identitas. Berarti ada $X$ dengan $X'=H(X)\ne X$, dan $X$ harus berada di luar garis itu.

Karena $H$ mempertahankan jarak, $P$ dan $Q$ masing-masing berjarak sama dari $X$ dan $X'$. Jadi keduanya terletak di mediatriks $XX'$. Mediatriks itu pasti merupakan garis $PQ$.

Misalkan $R_3$ adalah refleksi terhadap garis $PQ$. Komposisi $R_3\circ H$ mempertahankan ketiga titik $P,Q,X$ yang tidak segaris. Menurut Lemma 2, komposisi tersebut adalah identitas. Karena $R_3\circ R_3=I$,

```math
R_3\circ R_3\circ H=R_3,\qquad H=R_3.
```

Perhatikan bahwa kita tidak menggunakan invers $H$, yang keberadaannya belum dibuktikan.

**Pembuktian alternatif (R1 §6.5).** Pilih $M$ pada mediatriks $PQ$, di luar garis $PQ$. Jika $H(M)=M$, Lemma 2 memberi identitas. Jika tidak, tuliskan $M'=H(M)$.

Karena $P$ dan $Q$ tetap, $M'$ juga berada pada mediatriks tersebut. Titik tengah $O$ dari $PQ$ tetap, sehingga $d(O,M)=d(O,M')$. Kedua titik yang berbeda itu terletak di sisi berlawanan pada mediatriks dengan jarak yang sama dari $O$. Refleksi pada garis $PQ$ membawa $M'$ kembali ke $M$.

Sekarang komposisi refleksi dengan $H$ mempertahankan tiga titik tidak segaris, sehingga merupakan identitas. Maka $H$ adalah refleksi pada garis $PQ$.

![Penaikan titik tetap melalui refleksi](assets/isometry-three-reflections.svg)

**Teorema klasifikasi refleksi.** F isometri bidang ⇒ F=I atau F=R1∘…∘Rk dengan k≤3, setiap Ri refleksi melalui garis. Bukti:
- Bila F=I, k=0 selesai.
- Bila F≠I tanpa titik tetap yang dipilih, bentuk H1=R1∘F seperti Lemma3; H1 punya P tetap. Jika H1=I, F=R1.
- Jika H1 bukan identitas, gunakan Lemma4. Jika sudah ada Q tetap, jangan menambahkan refleksi tak perlu; jika belum, bentuk H2=R2∘H1. Kini dua titik tetap. Jika H2=I, F=R1∘R2 (perhatikan urutan invers, R2 dikerjakan sebelum R1 dalam rekonstruksi).
- Jika H2≠I, Lemma5 memberi H2=R3. Maka R2∘R1∘F=R3 dan komposisikan R1∘R2 dari kiri: F=R1∘R2∘R3. Jika langkah sebelumnya tidak memerlukan refleksi, hilangkan faktor itu. Semua faktor yang dipakai refleksi dengan invers dirinya sendiri.

Batas "paling banyak tiga" tidak berarti tiga refleksi selalu diperlukan.

- Identitas dapat dianggap sebagai komposisi kosong, atau ditulis $R\circ R$.
- Translasi bukan nol memerlukan sedikitnya dua refleksi karena refleksi tunggal mempunyai garis titik tetap.
- Rotasi yang bukan identitas dapat dibentuk dari dua refleksi.
- Refleksi geser bukan nol tidak mempunyai titik tetap dan membalik orientasi. Bagian 4 akan menjelaskan mengapa jenis ini membutuhkan tepat tiga refleksi.

**Akibat: setiap isometri bidang memiliki invers.** Jika $F=R_1\circ R_2\circ R_3$, maka

```math
F^{-1}=R_3\circ R_2\circ R_1.
```

Urutannya dibalik karena tiap refleksi adalah invers dirinya sendiri. Jika jumlah faktor lebih sedikit, aturan yang sama berlaku.

Jadi $F$ juga surjektif: setiap titik $Y$ merupakan citra $F^{-1}(Y)$. Dengan ini, kita telah membuktikan keberadaan invers yang sebelumnya belum boleh diasumsikan pada Bab 10.2 A.

Sekarang kita dapat membuktikan bahwa citra lingkaran atau cakram adalah lingkaran atau cakram yang bersesuaian secara tepat. Dua isometri yang sama pada tiga titik tidak segaris juga pasti sama di seluruh bidang.

Jika $F(P)=P$, maka $F^{-1}(P)=P$. Kebalikannya diperoleh dengan menerapkan $F$. Jadi himpunan titik tetap $F$ sama dengan himpunan titik tetap inversnya.

## 3. Klasifikasi alternatif: translasi, rotasi, refleksi

R1 membangun alternatif berikut, dan soal akhir R8 juga memintanya. 

Jika $F$ mempertahankan titik $O$, pilih sembarang $P\ne O$. Karena jarak $O$ ke $F(P)$ sama dengan jarak $O$ ke $P$, terdapat rotasi $G$ berpusat di $O$ yang mengirim $P$ ke $F(P)$. Jika $F(P)=P$, pilih $G=I$.

Komposisi $H=G^{-1}\circ F$ mempertahankan $O$ dan $P$. Berdasarkan Lemma 5, $H$ adalah identitas atau refleksi terhadap garis $OP$. Dengan demikian $F=G$ atau $F=G\circ R$.

Jika F tidak diketahui mempunyai titik tetap, pilih O sembarang, O'=F(O); translasi T_v dengan v=O'−O membawa O→O'. H=T_v^{-1}∘F menetapkan O, sebab T_v^{-1}(F(O))=O. H=G atau G∘R menurut kasus pertama. Maka

```math
F=T_v\circ G \quad\text{atau}\quad F=T_v\circ G\circ R.
```

Jika G atau T_v identitas, bentuk lebih singkat; refleksi murni adalah kasus G=I,T=I, rotasi murni kasus T=I, translasi murni G=I, identitas keduanya I. Bentuk R1 §6.5 (T, G, T∘G, T∘G∘R) tidak mengklaim semua parameterisasi unik atau bahwa T∘G selalu tidak punya titik tetap; parameter dapat redundan. Pilih O=titik asal untuk koordinat.

**Contoh 1.** Tentukan jenis isometri $F(x,y)=(-y+4,x-2)$.

Kita dapat menulis $F=T_{(4,-2)}\circ G_{90^\circ}$. Untuk mencari titik tetap, selesaikan:

```math
x=-y+4,\qquad y=x-2.
```

Hasilnya $C=(3,1)$. Karena $F(P)=C+G_{90^\circ}(P-C)$, maka $F$ adalah rotasi $90^\circ$ berpusat di $C$, bukan translasi murni.

**Contoh 2.** Misalkan $F(x,y)=(x+3,-y+4)$. Titik tetap tidak mungkin ada karena persamaan $x=x+3$ tidak mempunyai solusi.

Refleksi pada garis $y=2$ mengubah $(x,y)$ menjadi $(x,4-y)$. Translasi sebesar $(3,0)$ kemudian menghasilkan $F$. Jadi $F=T_{(3,0)}\circ R_{y=2}$ merupakan refleksi geser.

## 4. Dua refleksi, rotasi, translasi dan glide reflection

Ini pendalaman dari teorema klasifikasi. Dua garis L,K berpotongan di C. Definisikan sudut berarah α dari L ke K, modulo180° (garis tak berorientasi memiliki dua arah berhadapan). Dalam koordinat polar relatif C, arah θ dipantulkan ke 2ℓ−θ oleh refleksi pada garis bersudut ℓ, lalu pada K bersudut k menjadi 2k−(2ℓ−θ)=θ+2(k−ℓ). Radius tetap. Jadi

```math
R_K\circ R_L=G_{C,2\alpha}.
```

Urutan terbalik menghasilkan −2α. Untuk L=K, α=0 ⇒identitas. Untuk tegak lurus, 2α=180 mod360, refleksi pusat. Ini bukti dari definisi sudut arah, tidak bergantung gambar. 

Jika L,K paralel, gunakan koordinat dengan normal unit N dan L:N·X=a, K:N·X=b. Refleksi R_L(X)=X−2(N·X−a)N. Komposisi:
N·R_L(X)=2a−N·X, 

```math
R_K(R_L(X))=X+2(b-a)N.
```

Translasi dua kali jarak bertanda antara garis, tegak lurus. Contoh y=1 kemudian y=4 memberi T_{(0,6)}, urutan terbalik T_{(0,−6)}. Translasi setiap v bisa ditulis dua refleksi paralel dengan normal searah v dan selisih |v|/2 (v=0 ambil garis sama). Rotasi θ bisa ditulis dua refleksi garis berpotongan di pusat dengan sudut θ/2.

![Komposisi refleksi paralel dan berpotongan](assets/reflection-products.svg)

Setiap isometri bidang mempunyai bentuk afin $F(X)=QX+v$, dengan $Q$ sebuah matriks ortogonal berukuran $2\times 2$.

Alasannya: dari bentuk $T_v\circ G\circ R$, bagian rotasi $G$ dan refleksi $R$ yang melalui titik asal bersifat linear. Translasi hanya menambahkan vektor $v$. Karena bagian linear mempertahankan perkalian titik dan norma, berlaku $Q^TQ=I$.

Untuk matriks $2\times2$, identitas perkalian determinan dapat diperiksa melalui ekspansi langsung. Maka

```math
(\det Q)^2=\det(Q^TQ)=1.
```

Rotasi mempunyai determinan $+1$, sedangkan refleksi garis mempunyai determinan $-1$. Bagian linear translasi adalah identitas. Komposisi mengalikan determinan, sehingga banyaknya refleksi modulo dua menentukan apakah orientasi dipertahankan atau dibalik. Ini pengantar aljabar linear, bukan klaim bahwa semua pemetaan afin adalah isometri.

Klasifikasi lebih tajam:
- det+1: Q rotasi. Jika Q=I, F=T_v (termasuk I). Jika Q≠I, satu titik tetap C memenuhi (I−Q)C=v, karena det(I−Q)=2−2cosθ>0 untuk θ tidak kelipatan360. Jadi F rotasi about C.
- det−1: Q refleksi garis melalui titik asal (rotasi G∘R melalui titik asal hasil refleksi melalui garis berarah setengah sudut sintetis; pada sudut polar θ↦2ℓ−θ+φ =2(ℓ+φ/2)−θ). Pecah v=v_parallel+v_perp terhadap garis L. Refleksi pada garis L yang dipindah v_perp/2 adalah R'=T_{v_perp}∘R_L; lalu F=T_{v_parallel}∘R'. Jika v_parallel=0, F refleksi murni pada garis baru. Jika tak nol, F refleksi geser (komponen sejajar tidak bisa dibatalkan oleh refleksi). 
- Glide mempunyai no titik tetap; jika X=F(X), proyeksi sepanjang L harus bertambah v_parallel padahal tetap, kontradiksi. Ia membalik orientasi, sehingga tidak mungkin dua refleksi (dua membalik memberi mempertahankan) atau satu refleksi (punya garis titik tetap). Oleh batas≤3, tepat tiga dibutuhkan. 
- Himpunan titik tetap lengkap: identitas semua, translasi tak nol kosong, rotasi bukan identitas satu pusat, refleksi satu garis, glide kosong. Tidak ada kasus “tepat dua” titik tetap dalam bidang. Klaim ini adalah karakterisasi global, tidak sekadar daftar contoh.

Contoh F(x,y)=(x−5,−y+8), glide sumbu y=4 dan translasi sejajar (−5,0). Bentuk tiga refleksi: R_{x=−2.5}∘R_{x=0}∘R_{y=4}, karena dua garis vertikal menghasilkan T_{(−5,0)}. Urutan kanan dulu. F^{-1}(x,y)=(x+5,−y+8). Cek komposisi kedua arah identitas. F²=T_{(−10,0)}, sebab refleksi y-axis tidak digunakan, sumbu horizontal y=4 komutatif translasi horizontal. Periksa secara rumus (x−5,−y+8) diterapkan dua kali ⇒(x−10,y).

## 5. Kongruensi sebagai relasi ekuivalensi

**Definisi.** Himpunan titik $U$ dan $V$ kongruen, ditulis $U\cong V$, jika dan hanya jika ada isometri bidang $F$ dengan $F(U)=V$.

Kesetaraan himpunan citra berarti dua hal: setiap titik $U$ dipetakan ke titik $V$, dan setiap titik $V$ tercapai dari suatu titik $U$. Letak kedua himpunan tidak harus sama.

Contoh: dua cakram yang berjari-jari sama, tetapi berpusat berbeda, adalah kongruen. Sebaliknya, persegi panjang $3\times5$ dan $3\times6$ tidak kongruen karena diagonalnya berbeda.

Kesamaan luas saja tidak cukup untuk menyimpulkan kongruensi. Persegi panjang $1\times12$ dan $3\times4$ mempunyai luas yang sama, yaitu 12. Namun, diagonalnya masing-masing $\sqrt{145}$ dan 5, sehingga keduanya tidak kongruen.

Bukti refleksif: I(U)=U. Simetris: jika F(U)=V, invers yang telah dibuktikan memberi F^{-1}(V)=U. Transitif: F(U)=V dan G(V)=W ⇒ (G∘F)(U)=W; komposisi isometri. Jadi kongruensi relasi ekuivalensi. Bukan kesamaan literal U=V; jika U=V memang kongruen lewat I.

Segmen: [P,Q] dan [M,N] sama panjang. Translasi T dengan M→P membawa N ke N' dengan d(P,N')=d(M,N)=d(P,Q). Jika panjang positif, rotasi G pusat P membawa N'→Q. Komposisi G∘T membawa seluruh segmen tepat [P,Q] melalui pelestarian ruas. Jika panjang0 masing-masing singleton, translasi cukup. Pilihan korespondensi boleh titik ujung terbalik, untuk kongruensi sebagai himpunan satu isometri cukup. Dua segmen kongruen ⇒ panjang sama (jarak diameter maksimum ujung), syarat lengkap.

Lingkaran dan cakram radius r sama: translasi T_{C'−C} membawa pusat C→C'; jarak ke pusat tetap. Untuk setiap Y di sasaran, X=T^{-1}(Y) pada awal, jadi dua inklusi. Untuk r=0 singleton, cocok. Dua lingkaran radius berbeda tidak kongruen karena diameter 2r berbeda.

Untuk dua garis bebas berarah L,M, pilih P,Q pada L dengan jarak1; P',Q' pada M jarak1. Ada isometri pasangan dua titik (Bab 10.2 A), citra garis tepat M. Jadi setiap garis tak berhingga kongruen dengan garis lain, tetapi segmen tidak kongruen dengan garis tak terbatas.

**Persegi panjang.** Jika dua persegi panjang mempunyai panjang dan lebar yang sesuai, kita dapat mencocokkan dua titik sudut bersebelahan melalui translasi dan rotasi. Titik sudut ketiga harus terletak pada salah satu dari dua sinar tegak lurus dari titik sudut yang sesuai, dengan jarak yang sama. Jika berada pada sisi yang salah, lakukan refleksi terhadap garis yang sudah cocok. Titik sudut keempat ditentukan oleh kesejajaran sisi-sisi berhadapan.

Karena keempat titik sudut telah cocok dan ruas dipertahankan, batas kedua persegi panjang tepat saling bersesuaian. Untuk daerah interior, tuliskan himpunannya sebagai

```math
\{P+t(Q-P)+s(S-P):0\le t,s\le1\}.
```

Daerah ini adalah gabungan ruas yang menghubungkan titik-titik pada dua sisi berhadapan dengan rasio yang sama. Isometri membawa setiap ruas dan parameter tersebut ke pasangannya, sehingga seluruh daerah juga kongruen. Persegi adalah kasus khusus ketika panjang dan lebar sama.

Kite ABCD dengan AB=BC dan AD=DC, A≠C dan B≠D. B,D ekuadistan dari A,C, maka garis BD mediatriks AC. R_BD(A)=C,R_BD(C)=A,B dan D tetap. Citra empat sisi kembali ke empat sisi; ∠A=∠C oleh pelestarian sudut. **Catatan sumber:** R8 hlm.381, exercise4 tercetak F(A)=F(C); untuk A≠C itu mustahil karena isometri injektif, sebagaimana diperiksa visual.

Maksud yang konsisten dengan geometri adalah F(A)=C (dan F(C)=A). Kita membuktikan klaim yang dikoreksi, tidak menyalin kontradiksi. Kite degenerat A=C tidak masuk bentuk quadrilateral sederhana.

## 6. SSS, SAS, ASA/AAS tanpa circular reasoning

Misalkan dua segitiga tidak degenerat $ABC$ dan $XYZ$, dengan pasangan titik sudut $A\leftrightarrow X$, $B\leftrightarrow Y$, dan $C\leftrightarrow Z$.

Jika $AB=XY$, lakukan dua langkah:

1. Translasi agar $A$ berimpit dengan $X$.
2. Rotasi berpusat di $X$ agar citra $B$ berimpit dengan $Y$.

Misalkan $C'$ adalah citra titik $C$ setelah kedua langkah tersebut. Kita perlu membuktikan bahwa $C'=Z$, atau bahwa refleksi terhadap garis $XY$ dapat memindahkan $C'$ ke $Z$ tanpa mengubah $X$ maupun $Y$.

### SSS

**SSS (sisi-sisi-sisi).** Anggap $AB=XY$, $AC=XZ$, dan $BC=YZ$. Setelah kedua sisi dasar diselaraskan, berlaku

```math
d(X,C')=d(X,Z),\qquad d(Y,C')=d(Y,Z).
```

Jika $C'=Z$, ketiga titik sudah cocok. Jika $C'\ne Z$, kedua persamaan menunjukkan bahwa $X$ dan $Y$ terletak pada mediatriks $C'Z$. Maka mediatriksnya tepat garis $XY$. Refleksi terhadap garis tersebut mengirim $C'$ ke $Z$ sekaligus mempertahankan $X$ dan $Y$.

Karena isometri mempertahankan ruas, batas kedua segitiga berimpit. Untuk daerah segitiga, gunakan definisi

```math
\operatorname{Tri}(A,B,C)=\bigcup_{W\in[B,C]}[A,W].
```

Karena $F([B,C])$ mencakup seluruh sisi sasaran dan F([A,W])=[F(A),F(W)], kedua inklusi langsung, jadi daerah kongruen. Ini tidak menggunakan SSS untuk membuktikan underlying mediatriks; bukti mediatriks berasal dari kuadrat jarak/kebalikan Pythagoras.  

### SAS

AB=XY, AC=XZ dan sudut ∠BAC=∠YXZ di antara sisi yang diketahui. Setelah selaraskan AB, sinar XC' mempunyai sudut geometris dengan XY yang sama seperti XZ, dan panjang XC'=XZ. Jika sinar pada sisi XY sama, arah unik →C'=Z.

Jika sisi berbeda, refleksi pada XY mengubah ke sinar yang tepat; jarak sama menjadikan titik tunggal. Jadi kedua segitiga kongruen. Jika diberi dua sisi dan sudut **bukan included**, langkah ini tidak memaksa sinar/panjang sekaligus; SSA dapat ambigu (lihat 8.2).

### ASA dan AAS

**ASA (sudut-sisi-sudut).** Anggap $AB=XY$, $\angle A=\angle X$, dan $\angle B=\angle Y$. Setelah menyelaraskan sisi dasar, $C'$ dan $Z$ mungkin berada pada sisi berlawanan dari garis $XY$. Jika demikian, refleksikan terhadap garis tersebut.

Karena sudut di $X$ sama, sinar $XC'$ dan $XZ$ berimpit. Karena sudut di $Y$ juga sama, sinar $YC'$ dan $YZ$ berimpit. Kedua garis tersebut mempunyai satu titik perpotongan karena segitiga tidak degenerat. Jadi $C'=Z$.

**AAS (sudut-sudut-sisi).** Jika sisi yang diketahui bukan sisi di antara dua sudut, jumlah sudut dalam segitiga Euclidean adalah $180^\circ$. Ini menentukan sudut ketiga. Pilih pasangan sudut di kedua ujung sisi yang diketahui, lalu gunakan ASA.

AAA (sudut-sudut-sudut) saja tidak menentukan ukuran: segitiga dan hasil dilatasinya dengan faktor berbeda dari 1 mempunyai sudut sama tetapi panjang sisi berbeda.

### Triangle kanan dan RT

Untuk segitiga siku-siku P-Q-M dan P'-Q'-M', siku di Q,Q', dua kaki sesuai PQ=P'Q', QM=Q'M'. Tanpa SSS: translasi Q→Q', rotasi selaraskan sinar QP dengan Q'P'; sinar QM harus tegak lurus, hanya dua arah, refleksi garis Q'P' jika orientasi salah, dan sama panjang memastikan M→M'.

Maka kongruen. Alternatif menggunakan SSS **setelah** terbukti: Pythagoras memberi hipotenusa yang sama, sehingga ketiga sisi sesuai. Ini mengaitkan postulat RT dari awal pembelajaran dengan teorema kongruensi dalam fondasi koordinat; jangan menggunakannya sebagai pembuktian melingkar.

### Triangle equiangular

Jika ketiga sudut 60°, buktikan sisi-sisi sama tanpa mengasumsikan kebalikan yang belum dibuktikan: dari titik sudut A tarik tegak lurus ke BC, kaki H berada di dalam BC karena dua sudut alas akut. Segitiga ABH, ACH siku di H. ∠BAH=180−90−60=30 dan ∠HAC=30; refleksi garis AH menukar sinar AB dan AC, serta meninggalkan garis BC sebagai himpunan karena tegak lurus AH.

Oleh perpotongan unik, B→C; maka AB=AC. Ulangi dari B untuk AB=BC, semua sama. Ini pembuktian geometri dari isometri, bukan kesimpulan dari gambar.

### Bisektor tiga sudut bertemu

Pada segitiga yang tidak degenerat, dua garis bagi sudut dalam dari $A$ dan $B$ bertemu di satu titik $O$ di dalam segitiga. Keberadaan dan letaknya telah dibuktikan dalam Bab 8.2.

Garis bagi sudut $A$ menjadi sumbu refleksi yang menukar kedua garis sisi $AB$ dan $AC$. Karena $O$ terletak pada sumbu refleksi, jaraknya ke kedua garis sisi sama. Demikian juga garis bagi sudut $B$ memberikan jarak yang sama ke $BA$ dan $BC$.

Dengan demikian, $O$ berjarak sama dari garis $AC$ dan $BC$. Himpunan titik yang berjarak sama dari dua garis berpotongan terdiri atas dua garis bagi: sudut dalam dan sudut luar. Karena $O$ berada di dalam sudut $C$, ia terletak pada garis bagi sudut dalam.

Jadi ketiga garis bagi sudut dalam bertemu di titik yang sama. Ketiga kaki proyeksi tegak lurus berada pada ruas sisi, karena sudut antara garis bagi dalam dan sinar sisi terkait kurang dari $90^\circ$ pada kedua ujungnya. Jarak bersama itu adalah jari-jari lingkaran dalam.

## 7. Region sudut, area, orientasi dan batas fondasi

Daerah sudut cembung dengan titik sudut $P$ dan dua sinar $R_{PQ}$ serta $R_{PM}$ yang membentuk sudut kurang dari $180^\circ$ dapat didefinisikan sebagai gabungan seluruh ruas $[X,Y]$, dengan $X$ pada sinar pertama dan $Y$ pada sinar kedua.

Dalam bentuk vektor, jika $D,E$ adalah arah kedua sinar, tiap titik di daerah sudut adalah $P+aD+bE$ untuk $a,b\ge0$. Titik tersebut merupakan titik tengah dari $P+2aD$ dan $P+2bE$. Sebaliknya, kombinasi cembung dari dua titik pada sinar menghasilkan koefisien tak negatif.

Karena isometri membawa setiap sinar dan ruas secara tepat, citra daerah sudut adalah daerah sudut yang dibatasi kedua sinar citra. Sudut lurus perlu ditangani tersendiri. Daerah sudut refleks bukan daerah cembung yang baru saja didefinisikan.

Contoh sinar arah 20° dan 75° relatif titik asal, sudut kecil55°:
- rotasi 60° → arah80°,135°;
- rotasi90° →110°,165°;
- rotasi120° →140°,195°;
- refleksi pusat →200°,255°;
- refleksi garis arah 40° →60°,5°; urutan terbalik.
- refleksi terhadap sisi pertama arah20° →20°,−35°≡325°; kecil tetap55°.
Derivasi arah refleksi 2ℓ−θ, dan sudut tak berarah tetap. Ini tidak mengatakan ukuran berorientasi tetap; selisih bertanda membalik setelah refleksi. Jika pusat/garis bukan titik asal, geser koordinat sesuai aturan Bab 10.1.

R1 hlm. 170 mengambil pelestarian luas daerah terukur oleh isometri sebagai aksioma yang wajar. Kita perlu membedakan aksioma ini dari teorema yang telah dibuktikan.

Untuk persegi panjang dan segitiga, pelestarian luas telah kita buktikan melalui panjang alas dan tinggi. Untuk poligon yang dapat dibagi menjadi segitiga dengan interior tidak tumpang tindih, pelestarian luas mengikuti sifat penjumlahan luas.

Untuk daerah yang terukur Jordan dan dapat didekati dari dalam dan luar oleh poligon dengan selisih luas sekecil apa pun, hasilnya mengikuti apitan yang sama setelah menerapkan isometri. Argumen ini memakai asumsi definisi luas yang sesuai dengan pendekatan poligon.

Teori ukuran umum tidak dapat disimpulkan hanya dari pengamatan visual bahwa bentuk tidak berubah. Daerah yang tidak terukur tidak kita anggap memiliki luas berhingga biasa.

Definisi sudut dari sektor lingkaran satuan: isometri mengirim cakram ke cakram dan sinar ke sinar, sehingga mengirim sektor konveks ke sektor dengan luas sama, dan rasio bagian cakram tetap menurut asumsi invarian luas. Itu memberi pembuktian pelestarian ukuran sudut sebagai alternatif R1; kita juga telah membuktikan melalui hasil kali titik di 10.2 A. Jarak, luas, sudut mempunyai jalur epistemik berbeda; pilih satu sistem dasar dan sebutkan asumsi.

**Gerbang geometri:** dari titik, garis, SEG dan Pythagoras, kita membangun koordinat, lingkaran, poligon, kesebangunan, volume dan vectors, kemudian mengklasifikasi isometri dan mendasari kongruensi. Penguasaan pembaca diuji tidak dengan hafalan teorema saja, melainkan dengan mampu menghasilkan isometri yang diminta, menunjukkan dua inklusi daerah, mengenali syarat tidak segaris, membedakan kongruensi dan kesebangunan, serta memeriksa contoh penyangkal.
    
## 8. Latihan bertingkat

1. P=(-4, -2), Q=P+(1,1). Transformasi R_x lalu T_(-2, 4). Cari dua citra dan buktikan panjang sama.
2. P=(-3, -1), Q=P+(1,1). Transformasi G90 lalu T_(-1, 3). Cari dua citra dan buktikan panjang sama.
3. P=(-2, 0), Q=P+(1,1). Transformasi R_y lalu T_(0, 2). Cari dua citra dan buktikan panjang sama.
4. P=(-1, 1), Q=P+(1,1). Transformasi R_{y=x} lalu T_(-2, 1). Cari dua citra dan buktikan panjang sama.
5. P=(0, 2), Q=P+(1,1). Transformasi S_O lalu T_(-1, 0). Cari dua citra dan buktikan panjang sama.
6. P=(1, -2), Q=P+(1,1). Transformasi G270 lalu T_(0, -1). Cari dua citra dan buktikan panjang sama.
7. P=(2, -1), Q=P+(1,1). Transformasi R_x lalu T_(-2, -2). Cari dua citra dan buktikan panjang sama.
8. P=(3, 0), Q=P+(1,1). Transformasi G90 lalu T_(-1, 4). Cari dua citra dan buktikan panjang sama.
9. P=(4, 1), Q=P+(1,1). Transformasi R_y lalu T_(0, 3). Cari dua citra dan buktikan panjang sama.
10. P=(5, 2), Q=P+(1,1). Transformasi R_{y=x} lalu T_(-2, 2). Cari dua citra dan buktikan panjang sama.
11. P=(6, -2), Q=P+(1,1). Transformasi S_O lalu T_(-1, 1). Cari dua citra dan buktikan panjang sama.
12. P=(7, -1), Q=P+(1,1). Transformasi G270 lalu T_(0, 0). Cari dua citra dan buktikan panjang sama.
13. Refleksi pada y=-4, kemudian y=2. Deskripsikan isometri dan citra (3, 0).
14. Refleksi pada x=-3, kemudian x=3. Deskripsikan isometri dan citra (2, 1).
15. Refleksi pada y=-2, kemudian y=4. Deskripsikan isometri dan citra (1, 2).
16. Refleksi pada x=-1, kemudian x=5. Deskripsikan isometri dan citra (0, 3).
17. Refleksi pada y=0, kemudian y=6. Deskripsikan isometri dan citra (-1, 4).
18. Refleksi pada x=1, kemudian x=7. Deskripsikan isometri dan citra (-2, 0).
19. Refleksi pada y=2, kemudian y=8. Deskripsikan isometri dan citra (-3, 1).
20. Refleksi pada x=3, kemudian x=2. Deskripsikan isometri dan citra (-4, 2).
21. Refleksi pada y=4, kemudian y=3. Deskripsikan isometri dan citra (-5, 3).
22. Refleksi pada x=5, kemudian x=4. Deskripsikan isometri dan citra (-6, 4).
23. Refleksi pada y=6, kemudian y=5. Deskripsikan isometri dan citra (-7, 0).
24. Refleksi pada x=7, kemudian x=6. Deskripsikan isometri dan citra (-8, 1).
25. Refleksi melalui garis arah 0° kemudian 45° yang bertemu di C. Rotasi tunggal apa?
26. Refleksi melalui garis arah 20° kemudian 70° yang bertemu di C. Rotasi tunggal apa?
27. Refleksi melalui garis arah 90° kemudian 0° yang bertemu di C. Rotasi tunggal apa?
28. Refleksi melalui garis arah 135° kemudian 45° yang bertemu di C. Rotasi tunggal apa?
29. Refleksi melalui garis arah -15° kemudian 45° yang bertemu di C. Rotasi tunggal apa?
30. Refleksi melalui garis arah 75° kemudian 15° yang bertemu di C. Rotasi tunggal apa?
31. Refleksi melalui garis arah 180° kemudian 0° yang bertemu di C. Rotasi tunggal apa?
32. Refleksi melalui garis arah 240° kemudian 330° yang bertemu di C. Rotasi tunggal apa?
33. Refleksi melalui garis arah -45° kemudian 15° yang bertemu di C. Rotasi tunggal apa?
34. Refleksi melalui garis arah 60° kemudian 60° yang bertemu di C. Rotasi tunggal apa?
35. Refleksi melalui garis arah 25° kemudian 115° yang bertemu di C. Rotasi tunggal apa?
36. Refleksi melalui garis arah 110° kemudian 5° yang bertemu di C. Rotasi tunggal apa?
37. Klasifikasikan F(x,y)=(x+(-4), −y+(-2)); himpunan titik tetap dan invers.
38. Klasifikasikan F(x,y)=(x+(-3), −y+(-1)); himpunan titik tetap dan invers.
39. Klasifikasikan F(x,y)=(x+(-2), −y+(0)); himpunan titik tetap dan invers.
40. Klasifikasikan F(x,y)=(x+(-1), −y+(1)); himpunan titik tetap dan invers.
41. Klasifikasikan F(x,y)=(x+(0), −y+(2)); himpunan titik tetap dan invers.
42. Klasifikasikan F(x,y)=(x+(1), −y+(-2)); himpunan titik tetap dan invers.
43. Klasifikasikan F(x,y)=(x+(2), −y+(-1)); himpunan titik tetap dan invers.
44. Klasifikasikan F(x,y)=(x+(3), −y+(0)); himpunan titik tetap dan invers.
45. Klasifikasikan F(x,y)=(x+(4), −y+(1)); himpunan titik tetap dan invers.
46. Klasifikasikan F(x,y)=(x+(5), −y+(2)); himpunan titik tetap dan invers.
47. F=T_(-7, 1)∘G_90 (titik asal). Cari himpunan titik tetap dan F((2, 0)).
48. F=T_(-6, -4)∘G_180 (titik asal). Cari himpunan titik tetap dan F((1, 1)).
49. F=T_(-1, -3)∘G_270 (titik asal). Cari himpunan titik tetap dan F((0, 2)).
50. F=T_(0, 0)∘G_0 (titik asal). Cari himpunan titik tetap dan F((-1, 0)).
51. F=T_(1, 1)∘G_90 (titik asal). Cari himpunan titik tetap dan F((-2, 1)).
52. F=T_(2, 4)∘G_180 (titik asal). Cari himpunan titik tetap dan F((-3, 2)).
53. F=T_(5, -1)∘G_270 (titik asal). Cari himpunan titik tetap dan F((-4, 0)).
54. F=T_(0, 0)∘G_0 (titik asal). Cari himpunan titik tetap dan F((-5, 1)).
55. F=T_(3, -5)∘G_90 (titik asal). Cari himpunan titik tetap dan F((-6, 2)).
56. F=T_(10, 0)∘G_180 (titik asal). Cari himpunan titik tetap dan F((-7, 0)).
57. Persegi panjang titik sudut (1, 0), (3, 0), (3, 1), (1, 1). Apakah sasaran (-1, 5), (1, 5), (1, 4), (-1, 4) kongruen? Beri isometri.
58. Persegi panjang titik sudut (0, 1), (3, 1), (3, 3), (0, 3). Apakah sasaran (-2, 4), (-2, 7), (-4, 7), (-4, 4) kongruen? Beri isometri.
59. Persegi panjang titik sudut (-1, 2), (3, 2), (3, 5), (-1, 5). Apakah sasaran (1, 5), (-3, 5), (-3, 8), (1, 8) kongruen? Beri isometri.
60. Persegi panjang titik sudut (-2, 3), (3, 3), (3, 7), (-2, 7). Apakah sasaran (1, 0), (1, 5), (5, 5), (5, 0) kongruen? Beri isometri.
61. Persegi panjang titik sudut (-3, 4), (3, 4), (3, 5), (-3, 5). Apakah sasaran (2, 1), (-4, 1), (-4, 0), (2, 0) kongruen? Beri isometri.
62. Persegi panjang titik sudut (-4, 0), (3, 0), (3, 2), (-4, 2). Apakah sasaran (0, 8), (0, 1), (2, 1), (2, 8) kongruen? Beri isometri.
63. Persegi panjang titik sudut (-5, 1), (3, 1), (3, 4), (-5, 4). Apakah sasaran (-7, 2), (1, 2), (1, -1), (-7, -1) kongruen? Beri isometri.
64. Persegi panjang titik sudut (-6, 2), (3, 2), (3, 6), (-6, 6). Apakah sasaran (-3, -4), (-3, 5), (-7, 5), (-7, -4) kongruen? Beri isometri.
65. Persegi panjang titik sudut (-7, 3), (3, 3), (3, 4), (-7, 4). Apakah sasaran (7, 8), (-3, 8), (-3, 9), (7, 9) kongruen? Beri isometri.
66. Persegi panjang titik sudut (-8, 4), (3, 4), (3, 6), (-8, 6). Apakah sasaran (2, -4), (2, 7), (4, 7), (4, -4) kongruen? Beri isometri.
67. Segitiga A,B,C=(-1, -5), (1, -5), (0, -4) dan X,Y,Z=(-2, 5), (0, 5), (-1, 4). Tunjukkan SSS dan konstruksi isometri.
68. Segitiga A,B,C=(0, -4), (3, -4), (1, -2) dan X,Y,Z=(4, -1), (4, 2), (2, 0). Tunjukkan SSS dan konstruksi isometri.
69. Segitiga A,B,C=(1, -3), (5, -3), (2, 0) dan X,Y,Z=(0, -5), (-4, -5), (-1, -2). Tunjukkan SSS dan konstruksi isometri.
70. Segitiga A,B,C=(-1, -2), (4, -2), (0, 2) dan X,Y,Z=(0, -4), (0, 1), (4, -3). Tunjukkan SSS dan konstruksi isometri.
71. Segitiga A,B,C=(0, -1), (6, -1), (1, 4) dan X,Y,Z=(-1, -3), (-7, -3), (-2, -8). Tunjukkan SSS dan konstruksi isometri.
72. Segitiga A,B,C=(1, 0), (8, 0), (2, 1) dan X,Y,Z=(0, -6), (0, -13), (1, -7). Tunjukkan SSS dan konstruksi isometri.
73. Segitiga A,B,C=(-1, 1), (7, 1), (0, 3) dan X,Y,Z=(0, -7), (8, -7), (1, -9). Tunjukkan SSS dan konstruksi isometri.
74. Segitiga A,B,C=(0, 2), (9, 2), (1, 5) dan X,Y,Z=(0, 0), (0, 9), (-3, 1). Tunjukkan SSS dan konstruksi isometri.
75. Segitiga A,B,C=(1, 3), (11, 3), (2, 7) dan X,Y,Z=(-2, 2), (-12, 2), (-3, 6). Tunjukkan SSS dan konstruksi isometri.
76. Segitiga A,B,C=(-1, 4), (10, 4), (0, 9) dan X,Y,Z=(4, -3), (4, 8), (9, -2). Tunjukkan SSS dan konstruksi isometri.
77. Buktikan segmen (-3, 2)→(0, 6) kongruen (3, 3)→(-1, 6) dengan isometri eksplisit.
78. Buktikan segmen (-2, 1)→(1, 5) kongruen (2, 2)→(-2, 5) dengan isometri eksplisit.
79. Buktikan segmen (-1, 0)→(2, 4) kongruen (1, 1)→(-3, 4) dengan isometri eksplisit.
80. Buktikan segmen (0, -1)→(3, 3) kongruen (0, 0)→(-4, 3) dengan isometri eksplisit.
81. Buktikan segmen (1, 2)→(4, 6) kongruen (-1, 3)→(-5, 6) dengan isometri eksplisit.
82. Buktikan segmen (2, 1)→(5, 5) kongruen (-2, 2)→(-6, 5) dengan isometri eksplisit.
83. Buktikan segmen (3, 0)→(6, 4) kongruen (-3, 1)→(-7, 4) dengan isometri eksplisit.
84. Buktikan segmen (4, -1)→(7, 3) kongruen (-4, 0)→(-8, 3) dengan isometri eksplisit.
85. Lingkaran dan cakram radius 2, pusat (-4, -3) serta pusat (0, 3). Beri isometri dan invers.
86. Lingkaran dan cakram radius 3, pusat (-3, -2) serta pusat (-1, 2). Beri isometri dan invers.
87. Lingkaran dan cakram radius 4, pusat (-2, -1) serta pusat (-2, 1). Beri isometri dan invers.
88. Lingkaran dan cakram radius 5, pusat (-1, 0) serta pusat (-3, 0). Beri isometri dan invers.
89. Lingkaran dan cakram radius 2, pusat (0, 1) serta pusat (-4, -1). Beri isometri dan invers.
90. Lingkaran dan cakram radius 3, pusat (1, 2) serta pusat (0, -2). Beri isometri dan invers.
91. Lingkaran dan cakram radius 4, pusat (2, 3) serta pusat (-1, -3). Beri isometri dan invers.
92. Lingkaran dan cakram radius 5, pusat (3, -3) serta pusat (-2, -4). Beri isometri dan invers.
93. Sudut wedge dengan arah sinar 5°,40°. Cari citra rotasi 0°, refleksi sumbu arah 0° melalui titik sudut.
94. Sudut wedge dengan arah sinar 15°,55°. Cari citra rotasi 60°, refleksi sumbu arah 20° melalui titik sudut.
95. Sudut wedge dengan arah sinar 25°,70°. Cari citra rotasi 90°, refleksi sumbu arah 50° melalui titik sudut.
96. Sudut wedge dengan arah sinar 35°,70°. Cari citra rotasi 120°, refleksi sumbu arah 60° melalui titik sudut.
97. Sudut wedge dengan arah sinar 45°,85°. Cari citra rotasi 180°, refleksi sumbu arah 80° melalui titik sudut.
98. Sudut wedge dengan arah sinar 55°,100°. Cari citra rotasi 30°, refleksi sumbu arah -30° melalui titik sudut.
99. Sudut wedge dengan arah sinar 65°,100°. Cari citra rotasi 150°, refleksi sumbu arah 90° melalui titik sudut.
100. Sudut wedge dengan arah sinar 75°,115°. Cari citra rotasi -45°, refleksi sumbu arah 45° melalui titik sudut.
101. Buktikan isometri F yang mempertahankan tiga titik segaris belum tentu identitas.
102. Bukti dua titik tetap ⇒ semua garis termasuk di luar ruas fixed.
103. Bukti tiga tidak segaris fixed ⇒ identitas melalui garis.
104. Jika F(P)≠P, bagaimana membuat komposisi baru yang menetapkan P?
105. Bila H menetapkan P, Q'≠Q, mengapa mediatriks QQ' melalui P?
106. Bila H menetapkan P,Q dan X'≠X, mengapa R_LPQ∘H=I?
107. Buktikan setiap F isometri memiliki bentuk paling banyak tiga refleksi.
108. Mengapa invers otomatis setelah klasifikasi?
109. Apa hasil himpunan titik tetap F^{-1} jika F memiliki titik-titik tetap?
110. Bentuk isometri dengan fixed O sebagai G atau G∘R.
111. Bentuk isometri F tanpa titik-titik tetap menjadi T∘G atau T∘G∘R.
112. Buktikan dua refleksi garis sejajar hasil translasi melalui koordinat normal unit.
113. Buktikan dua refleksi berpotongan menjadi rotasi dua kali sudut.
114. Glide tak nol mengapa memerlukan 3 refleksi?
115. Apakah F=T_v∘Gθ dengan θ bukan 0 modulo360 dapat tidak punya titik tetap?
116. Klasifikasi himpunan titik tetap isometri bidang tanpa membuktikan satu per satu lagi.
117. T menunjukkan S≅U, G menunjukkan U≅V. Beri bukti S≅V.
118. Dua persegi panjang luas sama tetapi tidak kongruen: contoh.
119. Buktikan symmetry relasi kongruensi.
120. Buktikan dua garis tak berhingga kongruen.
121. Buktikan dua persegi sisi sama kongruen.
122. Kite AB=BC,AD=DC. Apakah F(A)=F(C) mungkin untuk A≠C? Koreksi.
123. SSS: mengapa C' harus Z atau refleksi Z terhadap XY?
124. SAS: setelah selaraskan AB, apa dua kemungkinan sinar AC'?
125. ASA: mengapa perpotongan dua sinar-sinar memberi C'?
126. AAS dapat diturunkan menjadi ASA dengan apa?
127. Jika AAA tanpa sisi, apakah kongruen?
128. Buktikan RT (dua kaki) tanpa SSS.
129. Buktikan RT hanya dengan SSS setelah Pythagoras.
130. Segitiga 60°,60°,60° berikan bukti equilateral melalui tinggi.
131. Bukti daerah segitiga citra tepat segitiga daerah.
132. Berikan definisi daerah persegi panjang sebagai gabungan ruas.
133. Sudut daerah cembung dapat ditulis gabungan ruas dua sinar-sinar. Apakah sudut mayor juga?
134. Kapan luas invarian dapat dibuktikan lewat berhingga triangulation?
135. Untuk daerah umum, apakah intuition luas sama adalah bukti formal?
136. Mengapa refleksi membalik bertanda sudut tetapi bukan unsigned?
137. Buktikan ketiga bisektor interior concurrent dari dua bisektor.
138. Bagaimana membedakan lingkaran vs cakram kongruensi?
139. Tiga titik tidak segaris F,T citra sama, bukti tanpa asumsi baru.
140. Mengapa p381 R8 rumus F(A)=F(C) tidak sah untuk kite umum?
141. Apakah kalimat tiga titik atau lebih yang ditinggalkan tetap ⇒ I benar tanpa syarat?
142. Berikan pola bentuk yang kongruen setelah translasi, rotasi, refleksi dan satu yang bukan.
143. Gambar shape L dengan titik sudut (0,0),(3,0),(3,1),(1,1),(1,2),(0,2); sasaran translate (2,4), rotate90, reflect y, scale2. Klasifikasikan.
144. T kanan2, U atas3. Plot P=(1,2) pada T^{-1},T^{-2},T^{-3}, U^{-1},U^{-2},U^{-3},T^{-1}∘U^{-1}.
145. Pada persegi panjang 3×7 dan 7×3, apakah sisi korespondensi cocok?
146. Untuk dua lingkaran radius sama, apakah hanya translasi yang bisa memetakan?
147. Bagaimana menunjukkan dua segitiga dengan corresponding sudut-sudut semua sama dan satu sisi sama kongruen?
148. Dalam step classifier H2=R2∘R1∘F=R3, rekonstruksi F apa?
149. Apakah refleksi melalui titik orientasi reversing di bidang?
150. F(x,y)=(x+6,−y−2). Tulis tepat tiga refleksi dan F².
151. Bila F sama dua titik tetap, apa pernyataan paling tepat?

## 9. Pembahasan latihan

1. (-6, 6), (-5, 5); jarak √2, karena kedua operasi isometri.
2. (0, 0), (-1, 1); jarak √2, karena kedua operasi isometri.
3. (2, 2), (1, 3); jarak √2, karena kedua operasi isometri.
4. (-1, 0), (0, 1); jarak √2, karena kedua operasi isometri.
5. (-1, -2), (-2, -3); jarak √2, karena kedua operasi isometri.
6. (-2, -2), (-1, -3); jarak √2, karena kedua operasi isometri.
7. (0, -1), (1, -2); jarak √2, karena kedua operasi isometri.
8. (-1, 7), (-2, 8); jarak √2, karena kedua operasi isometri.
9. (-4, 4), (-5, 5); jarak √2, karena kedua operasi isometri.
10. (0, 7), (1, 8); jarak √2, karena kedua operasi isometri.
11. (-7, 3), (-8, 2); jarak √2, karena kedua operasi isometri.
12. (-1, -7), (0, -8); jarak √2, karena kedua operasi isometri.
13. Translasi (0, 12); citra (3, 12).
14. Translasi (12, 0); citra (14, 1).
15. Translasi (0, 12); citra (1, 14).
16. Translasi (12, 0); citra (12, 3).
17. Translasi (0, 12); citra (-1, 16).
18. Translasi (12, 0); citra (10, 0).
19. Translasi (0, 12); citra (-3, 13).
20. Translasi (-2, 0); citra (-6, 2).
21. Translasi (0, -2); citra (-5, 1).
22. Translasi (-2, 0); citra (-8, 4).
23. Translasi (0, -2); citra (-7, -2).
24. Translasi (-2, 0); citra (-10, 1).
25. G_{C,90}; radius ke C tetap.
26. G_{C,100}; radius ke C tetap.
27. G_{C,180}; radius ke C tetap.
28. G_{C,180}; radius ke C tetap.
29. G_{C,120}; radius ke C tetap.
30. G_{C,240}; radius ke C tetap.
31. G_{C,0}; radius ke C tetap, dalam kasus ini identitas.
32. G_{C,180}; radius ke C tetap.
33. G_{C,120}; radius ke C tetap.
34. G_{C,0}; radius ke C tetap, dalam kasus ini identitas.
35. G_{C,180}; radius ke C tetap.
36. G_{C,150}; radius ke C tetap.
37. refleksi geser sumbu y=-1, geser (-4,0), tidak ada titik tetap; invers (x−(-4),−y+(-2)).
38. refleksi geser sumbu y=-0.5, geser (-3,0), tidak ada titik tetap; invers (x−(-3),−y+(-1)).
39. refleksi geser sumbu y=0, geser (-2,0), tidak ada titik tetap; invers (x−(-2),−y+(0)).
40. refleksi geser sumbu y=0.5, geser (-1,0), tidak ada titik tetap; invers (x−(-1),−y+(1)).
41. refleksi sumbu y=1, himpunan titik tetap garis tersebut; invers (x−(0),−y+(2)).
42. refleksi geser sumbu y=-1, geser (1,0), tidak ada titik tetap; invers (x−(1),−y+(-2)).
43. refleksi geser sumbu y=-0.5, geser (2,0), tidak ada titik tetap; invers (x−(2),−y+(-1)).
44. refleksi geser sumbu y=0, geser (3,0), tidak ada titik tetap; invers (x−(3),−y+(0)).
45. refleksi geser sumbu y=0.5, geser (4,0), tidak ada titik tetap; invers (x−(4),−y+(1)).
46. refleksi geser sumbu y=1, geser (5,0), tidak ada titik tetap; invers (x−(5),−y+(2)).
47. pusat (-4, -3); rotasi 90°; F(P)=(-7, 3).
48. pusat (-3, -2); rotasi 180°; F(P)=(-7, -5).
49. pusat (-2, -1); rotasi 270°; F(P)=(1, -3).
50. semua titik (identitas); F(P)=(-1, 0).
51. pusat (0, 1); rotasi 90°; F(P)=(0, -1).
52. pusat (1, 2); rotasi 180°; F(P)=(5, 2).
53. pusat (2, -3); rotasi 270°; F(P)=(5, 3).
54. semua titik (identitas); F(P)=(-5, 1).
55. pusat (4, -1); rotasi 90°; F(P)=(1, -11).
56. pusat (5, 0); rotasi 180°; F(P)=(17, 0).
57. Ya, lakukan R_x kemudian T_(-2, 5); sisi 2,1; luas 2.
58. Ya, lakukan G90 kemudian T_(-1, 4); sisi 3,2; luas 6.
59. Ya, lakukan R_y kemudian T_(0, 3); sisi 4,3; luas 12.
60. Ya, lakukan R_{y=x} kemudian T_(-2, 2); sisi 5,4; luas 20.
61. Ya, lakukan S_O kemudian T_(-1, 5); sisi 6,1; luas 6.
62. Ya, lakukan G270 kemudian T_(0, 4); sisi 7,2; luas 14.
63. Ya, lakukan R_x kemudian T_(-2, 3); sisi 8,3; luas 24.
64. Ya, lakukan G90 kemudian T_(-1, 2); sisi 9,4; luas 36.
65. Ya, lakukan R_y kemudian T_(0, 5); sisi 10,1; luas 10.
66. Ya, lakukan R_{y=x} kemudian T_(-2, 4); sisi 11,2; luas 22.
67. Kuadrat sisi AB=4, BC=2, AC=2, sama dengan sasaran; R_x lalu T_(-1, 0) juga memetakan tiga titik sudut.
68. Kuadrat sisi AB=9, BC=8, AC=5, sama dengan sasaran; G90 lalu T_(0, -1) juga memetakan tiga titik sudut.
69. Kuadrat sisi AB=16, BC=18, AC=10, sama dengan sasaran; R_y lalu T_(1, -2) juga memetakan tiga titik sudut.
70. Kuadrat sisi AB=25, BC=32, AC=17, sama dengan sasaran; R_{y=x} lalu T_(2, -3) juga memetakan tiga titik sudut.
71. Kuadrat sisi AB=36, BC=50, AC=26, sama dengan sasaran; S_O lalu T_(-1, -4) juga memetakan tiga titik sudut.
72. Kuadrat sisi AB=49, BC=37, AC=2, sama dengan sasaran; G270 lalu T_(0, -5) juga memetakan tiga titik sudut.
73. Kuadrat sisi AB=64, BC=53, AC=5, sama dengan sasaran; R_x lalu T_(1, -6) juga memetakan tiga titik sudut.
74. Kuadrat sisi AB=81, BC=73, AC=10, sama dengan sasaran; G90 lalu T_(2, 0) juga memetakan tiga titik sudut.
75. Kuadrat sisi AB=100, BC=97, AC=17, sama dengan sasaran; R_y lalu T_(-1, -1) juga memetakan tiga titik sudut.
76. Kuadrat sisi AB=121, BC=125, AC=26, sama dengan sasaran; R_{y=x} lalu T_(0, -2) juga memetakan tiga titik sudut.
77. Translasi (6, 1) membawa pangkal; rotasi90° sekitar (3, 3) membawa arah (3,4)→(−4,3); panjang5.
78. Translasi (4, 1) membawa pangkal; rotasi90° sekitar (2, 2) membawa arah (3,4)→(−4,3); panjang5.
79. Translasi (2, 1) membawa pangkal; rotasi90° sekitar (1, 1) membawa arah (3,4)→(−4,3); panjang5.
80. Translasi (0, 1) membawa pangkal; rotasi90° sekitar (0, 0) membawa arah (3,4)→(−4,3); panjang5.
81. Translasi (-2, 1) membawa pangkal; rotasi90° sekitar (-1, 3) membawa arah (3,4)→(−4,3); panjang5.
82. Translasi (-4, 1) membawa pangkal; rotasi90° sekitar (-2, 2) membawa arah (3,4)→(−4,3); panjang5.
83. Translasi (-6, 1) membawa pangkal; rotasi90° sekitar (-3, 1) membawa arah (3,4)→(−4,3); panjang5.
84. Translasi (-8, 1) membawa pangkal; rotasi90° sekitar (-4, 0) membawa arah (3,4)→(−4,3); panjang5.
85. T_(4, 6) dan invers T_(-4, -6). Jarak ke pusat tetap, invers memberi cakupan dua arah.
86. T_(2, 4) dan invers T_(-2, -4). Jarak ke pusat tetap, invers memberi cakupan dua arah.
87. T_(0, 2) dan invers T_(0, -2). Jarak ke pusat tetap, invers memberi cakupan dua arah.
88. T_(-2, 0) dan invers T_(2, 0). Jarak ke pusat tetap, invers memberi cakupan dua arah.
89. T_(-4, -2) dan invers T_(4, 2). Jarak ke pusat tetap, invers memberi cakupan dua arah.
90. T_(-1, -4) dan invers T_(1, 4). Jarak ke pusat tetap, invers memberi cakupan dua arah.
91. T_(-3, -6) dan invers T_(3, 6). Jarak ke pusat tetap, invers memberi cakupan dua arah.
92. T_(-5, -1) dan invers T_(5, 1). Jarak ke pusat tetap, invers memberi cakupan dua arah.
93. Rotasi arah 5°,40°; refleksi 355°,320°; sudut kecil tetap 35°, orientasi berbalik pada refleksi.
94. Rotasi arah 75°,115°; refleksi 25°,345°; sudut kecil tetap 40°, orientasi berbalik pada refleksi.
95. Rotasi arah 115°,160°; refleksi 75°,30°; sudut kecil tetap 45°, orientasi berbalik pada refleksi.
96. Rotasi arah 155°,190°; refleksi 85°,50°; sudut kecil tetap 35°, orientasi berbalik pada refleksi.
97. Rotasi arah 225°,265°; refleksi 115°,75°; sudut kecil tetap 40°, orientasi berbalik pada refleksi.
98. Rotasi arah 85°,130°; refleksi 245°,200°; sudut kecil tetap 45°, orientasi berbalik pada refleksi.
99. Rotasi arah 215°,250°; refleksi 115°,80°; sudut kecil tetap 35°, orientasi berbalik pada refleksi.
100. Rotasi arah 30°,70°; refleksi 15°,335°; sudut kecil tetap 40°, orientasi berbalik pada refleksi.
101. Contoh penyangkal R_L menetapkan seluruh titik garis L termasuk tiga titik, tetapi titik luar terpindah.
102. SEG memberi posisi dan jarak unik pada ruas dan dua sinar; isometri mempertahankan kedua jarak ke P,Q.
103. Garis PQ dan PM fixed; X di luar, pilih garis bukan sejajar keduanya dan bukan melalui P; dua titik potong berbeda fixed, maka X fixed.
104. R mediatriks P,F(P); H=R∘F, H(P)=P.
105. d(P,Q')=d(H(P),H(Q))=d(P,Q).
106. P,Q berjarak sama X,X', mediator XX'=garis PQ; R membawa X'→X, P,Q tetap; 3 tidak segaris fixed.
107. Prosedur titik-titik tetap 0→1→2→3; jika intermediate identitas berhenti; kalau dua fixed bukan I, lemma memberi refleksi; balik urutan komposisi yang dipasang kiri.
108. Refleksi invers sendiri; untuk F=R1∘R2∘R3, invers R3∘R2∘R1.
109. Sama; F(P)=P jika dan hanya jika F^{-1}(P)=P.
110. Pilih P≠O, G pusat O membawa P ke F(P); G^{-1}F memiliki O,P fixed ⇒ I atau R.
111. T membawa O→F(O); T^{-1}F fixes O, terapkan bentuk sebelumnya.
112. N·R_a(X)=2a−N·X; substitusi R_b∘R_a=X+2(b−a)N.
113. Arah θ→2ℓ−θ→2k−(2ℓ−θ)=θ+2(k−ℓ); radius tetap.
114. Tidak punya titik tetap sehingga bukan satu refleksi; det−1 tidak dapat dibuat dua refleksi, batas ≤3 memberi tepat3.
115. Tidak; (I−Q)C=v invertible karena det=2−2cosθ>0, satu pusat.
116. I: seluruh bidang; T tak nol kosong; rotasi bukan identitas satu; refleksi garis; glide kosong.
117. G∘T isometri, memetakan S→V.
118. 1×18 dan3×6, area18, diagonal√325 vs√45.
119. F(U)=V dan invers tersedia, sehingga F^{-1}(V)=U.
120. Pilih pasangan titik berjarak1 pada masing-masing; selaraskan dengan translasi/rotasi, citra seluruh garis.
121. Selaraskan salah satu sisi, gunakan refleksi sumbu sisi jika orientation berhadapan, titik sudut sisa determined oleh right sudut-sudut dan sisi.
122. Mustahil injective. Refleksi pada BD menukar A,C karena BD mediatriks AC, fixed B,D.
123. X,Y sama jarak dari C',Z; jika berbeda, XY mediatriksnya.
124. Sinar sama sudut di satu dari dua sisi garis XY; refleksi menyelaraskan sisi jika perlu, panjang sama menentukan titik sudut.
125. Masing-masing arah dari X,Y diketahui pada sisi yang sama; segitiga tidak degenerat, kedua garis bukan sama/sejajar, perpotongan tunggal.
126. Jumlah tiga sudut Euclidean180 menentukan yang ketiga; sisi diketahui menjadi di antara dua sudut yang telah diketahui.
127. Tidak, dilatasi faktor2 mengubah semua sisi lengths.
128. Selaraskan titik sudut siku dan satu sinar; sinar lain tegak lurus punya dua arah, refleksi jika perlu, kaki sama panjang.
129. Dua kaki sama memberi hipotenusa sama dari sqrt(jumlah squares), semua sisi-sisi sama.
130. Tinggi dari A memberi segitiga siku-siku, sudut di A masing-masing30, refleksi tinggi menukar sinar-sinar, alas garis tetap ⇒ B↔C dan AB=AC; siklus.
131. Definisikan gabungan A→W seluruh W∈[B,C]; F memetakan sisi onto sisi dan tiap segment onto segment; semua sasaran diperoleh.
132. Untuk titik P+t(Q−P) dan S+t(R−S) pada dua sisi sejajar, ambil seluruh connecting segment t∈[0,1].
133. Tidak; gabungan dua sinar-sinar selubung cembung menghasilkan wedge kecil, bukan reflex sudut mayor.
134. Untuk poligon sederhana yang dapat ditriangulasi, interior tidak tumpang tindih dan luas sifat penjumlahan; setiap segitiga luas invarian.
135. Tidak; R1 mengambil aksioma. Pendekatan Jordan poligon dapat memberi bukti dengan asumsi measurability.
136. θ↦2ℓ−θ, sehingga selisih sudut-sudut negated, magnitude kecil tetap.
137. O pada keduanya ⇒ d ke AB=AC=BC; berjarak sama AC,BC pada salah satu bisector C, interior memilih internal.
138. Keduanya oleh translasi equal radius; lingkaran batas, cakram daerah closed; dua inklusi sesuai =r atau ≤r.
139. Invers semua isometri tersedia dari klasifikasi; F^{-1}T fixes three ⇒ I.
140. Isometri injective; A≠C; maksud yang benar F(A)=C.
141. Tidak, harus ada tiga tidak segaris; refleksi garis punya garis titik tetap.
142. Poligon P=(0,0),(2,0),(2,1),(0,1) digeser/putar/cermin kongruen; dilatasi2 tidak karena sisi-sisi/diagonal dikalikan dua.
143. 3 pertama kongruen (isometri eksplisit); scale2 bukan, diameter berubah. Plot tiap titik sudut dan sambung citra ruas.
144. (−1,2),(−3,2),(−5,2),(1,−1),(1,−4),(1,−7),(−1,−1).
145. Ya, selaraskan sisi panjang7 ke sisi panjang7 dengan rotasi; sisi-sisi 3 juga cocok.
146. Tidak, setelah pusat selaraskan bisa tambah rotasi atau refleksi melalui pusat; keberadaan satu cukup.
147. Gunakan ASA/AAS dengan sisi itu dan pasangan sudutnya.
148. F=R1∘R2∘R3, kalikan kiri R1∘R2 dan gunakan Ri²=I.
149. Tidak, S_C=G180 det+1, berbeda dari refleksi garis det−1.
150. R_{x=3}∘R_{x=0}∘R_{y=−1}; F²=T_{(12,0)}.
151. Identitas atau refleksi pada garis melalui kedua titik-titik tetap (mungkin kedua titik saja dalam data, himpunan titik tetap sebenarnya seluruh garis).

## 10. Evaluasi mandiri

Sasaran 20/25; bukti harus menyebut syarat, langkah, kesimpulan. Jika sebuah statement salah, berikan contoh penyangkal jelas.

1. Isometri F meninggalkan dua titik berbeda; sebut dua kemungkinan keseluruhan.
2. Apakah tiga titik-titik tetap segaris membuat F=I?
3. F(P)=P'≠P. Buat refleksi sehingga composite fixes P.
4. H fixes P dan H(Q)=Q'≠Q. Mengapa refleksi mediatriks QQ' tidak memindah P?
5. Buktikan invers dari F=R1∘R2∘R3.
6. Refleksi y=−1 lalu y=5 setara?
7. Refleksi garis arah 15° lalu 70° (berpotongan C).
8. Tulis F(x,y)=(x+3,−y−6) sebagai glide dan himpunan titik tetap.
9. Tulis F(x,y)=(−y+6,x+2) sebagai rotasi pusat apa?
10. Tulis invers glide (x+3,−y−6).
11. Kongruensi reflexive, symmetric, transitive: isometri pembuktian?
12. Lingkaran r=4 pusat (−2,3) dan pusat (5,−1), beri isometri.
13. Segmen (1,1)→(5,4), (2,−2)→(−1,2). Isometri eksplisit?
14. Dua persegi panjang 2×6,3×4 luas sama, kongruen?
15. Kite A=(−2,0),C=(2,0),B=(0,3),D=(0,−4); isometri menukar A,C?
16. SSS: setelah selaraskan dua titik sudut, alasan cukup refleksi untuk yang ketiga?
17. SAS: apa peran sudut apit?
18. ASA: mengapa dua sudut dan sisi di antara cukup?
19. RT dua kaki tanpa SSS?
20. Segitiga AAA dengan sisi belum diketahui kongruen?
21. Bukti daerah segitiga tetap daerah segitiga.
22. Bagaimana membuktikan equiangular segitiga equilateral lewat refleksi?
23. Sinar arah 10°,80° direfleksi garis 30°; arah dan besar sudut?
24. Kenapa C bisector internal pada concurrency tidak otomatis hanya dari equal jarak ke garis-garis?
25. Apakah F=T∘G∘R selalu membutuhkan 3 refleksi minimal?

## 11. Pembahasan evaluasi dan gerbang akhir geometri

1. I atau refleksi pada garis yang melalui keduanya.
2. Tidak, refleksi garis itu contoh penyangkal. Harus tiga tidak segaris.
3. Refleksi mediatriks PP'; R∘F(P)=P.
4. d(P,Q)=d(P,Q') oleh isometri, jadi P di mediatriks.
5. R3∘R2∘R1, komposisi kedua arah menghapus Ri².
6. Translasi (0,12).
7. Rotasi C +110°.
8. R_{y=−3} lalu T_(3,0); tidak ada titik tetap.
9. Titik tetap (2,4) karena x=−y+6, y=x+2; rotation90 sekitar (2,4).
10. (x−3,−y−6).
11. I; invers F^{-1}; comp G∘F.
12. T_(7,−4), invers T_(−7,4).
13. Translasi (1,−3), lalu rotasi90 sekitar (2,−2), arah(4,3)→(−3,4).
14. Tidak, diagonal √40 vs5 berbeda.
15. Refleksi pada x=0, B,D tetap.
16. Mediatriks dari C'Z adalah garis dua titik sudut yang di-selaraskan karena keduanya berjarak sama.
17. Menentukan sinar titik sudut ketiga terhadap alas hingga refleksi, dan sisi menentukan posisi.
18. Setelah mencocokkan sisi, pilih sisi yang sama dan sinar-sinar di kedua ujung; perpotongan tunggal.
19. Selaraskan titik sudut siku-siku dan satu kaki, tegak lurus arah untuk kaki lain, refleksi jika diperlukan, panjang memberi titik ujung.
20. Tidak, bisa sebangun melalui dilatasi r≠1.
21. Gabungan ruas dari titik sudut ke setiap titik sisi di hadapan; isometri membawa seluruh sisi dan seluruh tiap ruas.
22. Tinggi dari titik sudut ke sisi, dua sudut di titik sudut terbagi30+30 dari segitiga siku-siku; refleksi menukar sinar-sinar dan menetapkan alas garis, menukar titik-titik ujung, memberi sisi equal; ulangi.
23. 50°,−20°≡340°, sudut kecil70° tetap.
24. Ada dua bisector internal/external; O interior memastikan cabang internal.
25. Tidak, mungkin identitas/rotasi/translasi/refleksi karena parameter bisa redup; glide tak nol det−1 dan no titik tetap memerlukan 3.

**Audit:** R8 §§12.4–12.6 sampai p389 dan R1 §§6.5–6.6 sampai p172 meliputi relasi kongruensi, pasangan lingkaran/cakram/segment/garis/persegi/persegi panjang, kite, semua kriteria Euclid (dan RT), daerah, equiangular dan pusat lingkaran dalam, sudut/luas epistemik, titik tetap lemmas dan klasifikasi ≤3 refleksi plus alternatif T/G/R, invers, dan seluruh keluarga latihan.

Koreksi p381 F(A)=F(C) dan p386 tidak segaris dipastikan visual secara kontekstual; komposisi p389 urutan benar. Semua contoh, latihan, solusi, ilustrasi dihasilkan orisinal, bukan menyalin soal sumber. R8 lengkap secara cakupan semantik; materi R1 dan domain Basic Math lainnya masih dilanjutkan.
