# Bab 9.2 A — Vektor, operasi koordinat, produk skalar, dan proyeksi

**Sumber:** R8 Bab 10 §§1–4 hlm. 295–312 sampai heading §5; R1 Bab 9 §2 hlm. 218–228 sampai sebelum §3. Konsep posisi dan perpindahan dipisahkan, termasuk koreksi bangun parallelogram subtraction dan contoh kecepatan angin. Persamaan garis/bidang 3D menjadi tahap berikut; pengenalan dot product nD di sini tidak menutup R8 §10.6 sebelum latihan lengkapnya.

## 1. Titik, arah, dan vektor

Titik $P$ menyatakan posisi pada sistem koordinat. Vektor terletak $\overrightarrow{PQ}$ mempunyai pangkal $P$ dan ujung $Q$. Vektor perpindahannya adalah $Q-P$.

Jika $P=(2,1)$ dan $Q=(5,3)$, perpindahannya $(3,2)$. Jika $M=(-1,7)$ dan $N=(2,9)$, perpindahannya juga $(3,2)$. Kedua panah terletak pada tempat berbeda, tetapi vektor bebas yang diwakilinya sama.

Panjang atau norma vektor itu ialah

```math
\sqrt{3^2+2^2}=\sqrt{13}.
```

Dalam R1 dan R8, titik yang dinyatakan dengan koordinat sering disebut vektor dari titik asal. Kita juga memakai notasi komponen, tetapi ingat bahwa penjumlahan dua posisi bergantung pada pilihan titik asal.
     
| Istilah | Asal | Makna/status |
|---|---|---|
| Vektor | Latin *vector*, pembawa. | Pada tahap ini, susunan bilangan real yang menyatakan perpindahan, besaran berarah, atau posisi relatif terhadap titik asal. |
| Magnitudo | Latin *magnitudo*, kebesaran. | Panjang/norma tak negatif, bukan komponen bertanda. |
| Resultan | Latin *resultare*, menghasilkan/mantul. | Jumlah vektor dalam model yang mengizinkan superposisi. |
| Skalar | Latin *scala*, tangga/skala. | Satu bilangan real yang mengalikan komponen, atau menjadi hasil dari perkalian titik. |
| Norma | Latin *norma*, aturan/siku. | Panjang vektor dalam model Euclidean. |
| Hasil kali titik | Nama dari tanda titik di antara vektor. | Jumlah perkalian setiap pasangan komponen bersesuaian. Hasilnya satu skalar. |
| Ortogonal | Yunani *orthos*, tegak/lurus dan *gōnia*, sudut. | Dalam aljabar hasil kali titik nol; untuk vektor tak nol, tegak lurus geometris. |
| Proyeksi | Latin *proicere*, melempar ke depan. | Komponen vektor sepanjang suatu garis arah, diperoleh melalui kaki tegak lurus. |
| Komponen | Latin *componere*, menyusun. | R1/R8 menyebut koefisien c terhadap vektor acuan B sebagai komponen. Panjang komponen bertanda berbeda jika B bukan vektor satuan. |
| Vektor satuan (*unit vector*) | Latin *unitas*, kesatuan. | Vektor dengan norma 1. |
| Isometri | Yunani *isos*, sama, *metron*, ukuran. | Pemetaan yang mempertahankan jarak setiap pasangan. |
| Invers | Latin *invertere*, membalik. | Pemetaan G yang memenuhi F∘G=G∘F=id. |

## 2. Operasi vektor dan hukum parallelogram

![Jumlah, selisih, serta parallelogram yang sesuai](assets/vector-sums.svg)

Untuk A=(a₁,a₂), B=(b₁,b₂):

```math
A+B=(a_1+b_1,a_2+b_2),\quad -A=(-a_1,-a_2),\quad A-B=(a_1-b_1,a_2-b_2),\quad cA=(ca_1,ca_2).
```

Semua operasi tersebut menghasilkan vektor. Sebagai contoh, jika $A=(3,-1)$ dan $B=(-2,5)$, maka

```math
A+B=(1,4),\qquad A-B=(5,-6).
```

Untuk tiga atau lebih dimensi, kita menerapkan aturan yang sama pada setiap komponen. Misalnya

```math
(1,4,-2)+(3,-1,5)=(4,3,3).
```

Selisih kedua vektor adalah $(-2,5,-7)$.
     
**Hukum penjumlahan.** Penjumlahan vektor komutatif: $A+B=B+A$. Penjumlahan juga asosiatif: $A+(B+C)=(A+B)+C$. Vektor nol $O=(0,0)$ adalah unsur identitas, sedangkan $-A$ adalah invers penjumlahan $A$.

Mengapa sifat asosiatif berlaku? Periksa komponen ke-$i$:

```math
a_i+(b_i+c_i)=(a_i+b_i)+c_i.
```

Karena hukum bilangan itu berlaku untuk setiap komponen, persamaan kedua vektor juga berlaku.

**Hukum perkalian skalar.** Untuk bilangan real $b,c$,

```math
b(cA)=(bc)A,\qquad (b+c)A=bA+cA,
```

```math
c(A+B)=cA+cB,\qquad 1A=A,\qquad 0A=O.
```

Sebagai contoh, komponen ke-$i$ dari $c(A+B)$ adalah $c(a_i+b_i)=ca_i+cb_i$. Ini membuktikan distributivitas perkalian skalar terhadap penjumlahan vektor. Dengan menggunakan distributivitas dan invers penjumlahan, diperoleh pula $cA-cB=c(A-B)$.
     
**Interpretasi geometris.** Berangkat dari $O$ menuju $A$, kemudian bergerak sebesar vektor $B$. Titik akhir adalah $A+B$. Jika urutannya dibalik, kita mencapai titik yang sama.

Apabila $A,B$ tidak segaris, empat titik $O,A,A+B,B$ membentuk keliling jajargenjang. Jika salah satu vektor nol atau keduanya segaris, jajargenjang menjadi degenerat, tetapi identitas aljabarnya masih berlaku.

Untuk selisih $A-B$, kita dapat bergerak dari $O$ sebesar $-B$, lalu sebesar $A$. Jajargenjangnya memiliki urutan titik $O,A,A-B,-B$. Alternatifnya, karena $(A-B)+B=A$, urutan $O,B,A,A-B$ juga sah.

Catatan sumber: R1 hlm. 220–221 dan latihan R8 hlm. 300 menyebut empat titik $O,A,B,A-B$ tanpa urutan keliling yang konsisten. Urutan yang sesuai untuk konstruksi terakhir adalah $O,B,A,A-B$.

Vektor bebas $A-B$ juga merupakan perpindahan dari $B$ ke $A$. Misalnya $A=(1,4),B=(3,2)$ memberi $A-B=(-2,2)$, bukan perpindahan dari $A$ ke $B$ (yang bernilai $B-A$).
     
Dengan B≠0, $A+tB$ untuk semua t real adalah garis melalui A dengan arah B. Pilihan t=1,2,3,...,−1,−2,±1/2 hanya sebagian titik di garis. Jika B=0, semua A+tB=A, bukan garis. 
     
**Model angin.** Gunakan sumbu $x$ untuk arah timur dan sumbu $y$ untuk arah utara. Misalkan kecepatan pesawat relatif terhadap udara adalah $P=(60,80)$ km/jam, sedangkan kecepatan angin relatif terhadap tanah adalah $W=(20,0)$ km/jam.

Dalam model penjumlahan kecepatan Galilea, kecepatan terhadap tanah adalah

```math
P+W=(80,80).
```

Kelajuannya $80\sqrt2$ km/jam, dengan arah $45^\circ$ ke timur dari utara.

R8 hlm. 299 menyebut besaran ini sebagai gaya. Kita membedakannya: satuan km/jam adalah satuan kecepatan, bukan gaya (newton). Resultan gaya menentukan percepatan, bukan langsung kecepatan terhadap tanah. Jika kecepatan terhadap tanah sudah diketahui, jangan menambahkan kecepatan angin sekali lagi.

Angin barat (*westerly*) biasanya berarti angin yang datang dari barat, yaitu bergerak ke timur. Karena itu, nyatakan tanda komponen dan arah angin dengan jelas.
     
Contoh lain: pesawat bergerak $30^\circ$ ke timur dari utara dengan kelajuan 100 km/jam. Angin bergerak ke timur dengan kelajuan 15 km/jam.

```math
P=(50,50\sqrt3),\quad W=(15,0),\quad P+W=(65,50\sqrt3).
```

Kelajuan terhadap tanah adalah

```math
\sqrt{65^2+(50\sqrt3)^2}=\sqrt{11725}=5\sqrt{469}\ \text{km/jam}.
```

Arah dapat dicari menggunakan trigonometri, bukan hanya menebaknya dari gambar. Ini model pedagogis operasi vektor, bukan perhitungan navigasi empiris.

## 3. Translasi, refleksi dan hukum pemetaan (R1 §9.2)

Translasi dengan perpindahan tetap $A$ didefinisikan melalui $T_A(P)=P+A$. Untuk dua titik $P,Q$,

```math
T_A(P)-T_A(Q)=P-Q.
```

Norma selisihnya tetap, sehingga translasi adalah isometri. Inversnya $T_A^{-1}=T_{-A}$, karena menerapkan kedua translasi dalam urutan mana pun mengembalikan titik awal.

Komposisi dua translasi:

```math
(T_A\circ T_B)(P)=(P+B)+A=P+(A+B).
```

Jadi $T_A\circ T_B=T_{A+B}$.

Translasi dengan vektor nol adalah identitas. Jika $A\ne O$, tidak ada titik tetap, sebab $P+A=P$ akan mengharuskan $A=0$.
     
Norma sebuah vektor $A=(a_1,\ldots,a_n)$ adalah

```math
\|A\|=d(O,A)=\sqrt{\sum_{i=1}^{n}a_i^2}.
```

Penskalaan memberikan $\|cA\|=|c|\|A\|$ dan $\|-A\|=\|A\|$. Jarak antara dua vektor posisi adalah

```math
d(A,B)=\|A-B\|=\|B-A\|.
```

Vektor satuan yang searah dengan $A\ne0$ adalah $\widehat A=A/\|A\|$. Normanya 1 menurut sifat penskalaan. Tanda dua garis vertikal membedakan norma vektor dari nilai mutlak skalar.

Lingkaran berjari-jari $r$ dengan pusat $A$ merupakan citra lingkaran berpusat $O$ melalui translasi $T_A$.

Jika $\|X\|=r$, citra $Y=X+A$ memenuhi $\|Y-A\|=r$. Sebaliknya, jika $\|Y-A\|=r$, ambil $X=Y-A$; maka $\|X\|=r$ dan $T_A(X)=Y$. Jadi kedua himpunan titik tepat sama, bukan hanya satu himpunan termuat di dalam yang lain.

Untuk cakram, ganti persamaan jarak dengan ketaksamaan $\le r$. Dalam ruang tiga dimensi, berlaku argumen yang sama bagi permukaan bola dan bola padat.

Refleksi terhadap pusat $Q$ didefinisikan oleh

```math
R_Q(P)=Q-(P-Q)=2Q-P.
```

Pusat $Q$ merupakan titik tengah antara $P$ dan $R_Q(P)$. Jika $Q=O$, hasilnya $R_O(P)=-P$.

Selisih dua titik citra merupakan negatif dari selisih awal, sehingga normanya tetap. Ini membuktikan bahwa refleksi pusat adalah isometri. Selain itu,

```math
R_Q^2(P)=2Q-(2Q-P)=P.
```

Maka refleksi pusat adalah invers dirinya sendiri. Titik tetapnya hanya $Q$, karena persamaan $2Q-P=P$ menghasilkan $P=Q$.

Komposisi translasi setelah refleksi terhadap titik asal memberikan $T_A\circ R_O(P)=A-P=R_{A/2}(P)$. Dengan demikian $R_Q=T_{2Q}\circ R_O$.
     
Dilatasi dengan faktor positif $r$ dan pusat $Q$ memenuhi

```math
F_{r,Q}(P)=Q+r(P-Q)=rP+(1-r)Q.
```

Jadi $F_{r,Q}=T_{(1-r)Q}\circ F_{r,O}$. Invers $F_{r,O}$ adalah $F_{1/r,O}$.

Kita dapat mengaplikasikan invers dilatasi, lalu translasi, lalu dilatasi semula. Proses ini disebut konjugasi dan menghasilkan

```math
F_{r,O}\circ T_A\circ F_{r,O}^{-1}(P)=r(P/r+A)=P+rA=T_{rA}(P).
```

Dengan cara yang sama,

```math
R_O\circ T_A\circ R_O^{-1}(P)=-(-P+A)=P-A=T_{-A}(P).
```

Faktor dilatasi $r=0$ tidak mempunyai invers sehingga tidak boleh digunakan dalam konjugasi yang membutuhkan invers.

Refleksi terhadap sumbu $x$, yakni $S_x(x,y)=(x,-y)$, mempertahankan kuadrat jarak karena tanda selisih koordinat $y$ hanya dibalik. Himpunan titik tetapnya $y=0$. Refleksi terhadap sumbu $y$ adalah $S_y(x,y)=(-x,y)$ dengan titik-titik tetap $x=0$. Keduanya merupakan invers diri sendiri.

Citra lingkaran berpusat $P$ oleh $R_Q$ mempunyai pusat $2Q-P$ dan jari-jari sama. Untuk cakram berlaku ketaksamaan jarak terhadap pusat. Arah sebaliknya mengikuti keberadaan invers.
     
Dalam tiga dimensi, translasi $T_A$, refleksi pusat $R_Q$, dilatasi $F_r$, dan komposisinya mengikuti aturan yang sama pada setiap komponen.

Refleksi terhadap bidang $xy$ adalah $S_{xy}(x,y,z)=(x,y,-z)$, dengan himpunan titik tetap $z=0$. Refleksi pada bidang $xz$ dan $yz$ diperoleh dengan membalik komponen yang tegak lurus masing-masing bidang.

Suatu pemetaan $\mathbb R^3$ disebut isometri jika dan hanya jika semua jarak pasangan titik dipertahankan. Bukti translasi dan refleksi pusat tidak berubah dari dua dimensi. Lingkaran di ruang tiga dimensi berada pada suatu bidang, sedangkan permukaan bola dapat ditranslasi sesuai aturan sebelumnya.

Teori abstrak isometri dan transformasi dibahas lebih lengkap di Bab 10. Di sini kita telah memahami operasi koordinat yang diminta R1 §9.2.

Vektor satuan dasar dalam bidang adalah $E_1=(1,0)$ dan $E_2=(0,1)$. Setiap vektor $A=(a_1,a_2)$ dapat dituliskan $A=a_1E_1+a_2E_2$. Perkalian skalar memberi $cE_1=(c,0)$ dan $cE_2=(0,c)$.

Sebuah persegi sejajar sumbu dengan titik sudut kiri bawah $A$ dan sisi $s>0$ memiliki empat titik sudut:

```math
A,\quad A+sE_1,\quad A+sE_1+sE_2,\quad A+sE_2.
```

Dilatasi positif $r$ memindahkan titik sudut tersebut ke posisi yang diperoleh dengan mengalikan masing-masing vektor dengan $r$. Panjang sisi baru $rs$, dan luasnya $r^2s^2$.

Untuk persegi panjang dengan lebar $w$ dan tinggi $h$, gunakan perpindahan $wE_1$ serta $hE_2$. Luas baru $r^2wh$. Jika $r<0$, posisi kiri-bawah dapat berubah; hanya panjang sisi yang pasti dikalikan $|r|$.

Dalam tiga dimensi gunakan tiga vektor satuan dasar $E_1,E_2,E_3$. Rumus untuk balok mengikuti gagasan yang sama.
     
**Proyek penulisan R1:** jelaskan dalam kalimat lengkap operasi vektor, translasi permukaan bola dan bola, refleksi pusat, invers, komposisi, dan perluasan per komponen ke dimensi n. Latihan R1 nomor 34 merujuk ke volume dan dilatasi campuran pada R1 §7.1 yang telah diaudit di Bab 8.3 A; pembuktian volume dan luas permukaan bola diberikan pada Bab 9.1. Latihan berikut menghubungkan topik-topik itu.

## 4. Dot product

Untuk dua vektor $A,B$ berdimensi sama, definisikan

```math
A\cdot B=\sum_i a_i b_i.
```

Contoh: $A=(3,-2)$ dan $B=(4,5)$ memberikan

```math
A\cdot B=3(4)+(-2)(5)=2.
```

Hasil kali titik menghasilkan satu skalar, bukan pasangan $(12,-10)$ dan bukan sebuah titik. Nilainya dapat positif, nol, atau negatif. Namun, untuk vektor tak nol, hasil kali titik vektor dengan dirinya sendiri selalu positif.

Sifat-sifat utama:

- SP1: komutatif, $A\cdot B=B\cdot A$.
- SP2: distributif terhadap penjumlahan pada kedua argumen.
- SP3: faktor skalar dapat dikeluarkan dari hasil kali titik.
- SP4: $A\cdot A\ge0$, dan bernilai nol tepat jika $A=0$.

Kita membuktikannya langsung dari hukum bilangan real.

```math
A\cdot(B+C)=\sum a_i(b_i+c_i)=\sum a_ib_i+\sum a_ic_i,
```

```math
(tA)\cdot B=\sum(ta_i)b_i=t\sum a_ib_i=A\cdot(tB).
```

SP1 mengikuti sifat komutatif perkalian pada setiap komponen. SP4 diperoleh karena jumlah kuadrat komponen tidak negatif, dan jumlah itu nol hanya jika seluruh komponennya nol. Bukti ini berlaku untuk dua, tiga, atau n dimensi. Teori hasil kali dalam yang lebih abstrak akan dibahas kemudian.
     
Karena $\|A\|^2=A\cdot A$, beberapa buku memakai $A^2$ sebagai singkatan jika didefinisikan sebelumnya. Namun, jangan memperluas notasi itu seenaknya menjadi $A^3$ atau $A\cdot B\cdot C$. Hasil kali titik membutuhkan dua vektor, sedangkan $A\cdot B$ sudah menjadi skalar.

Sebaliknya, $(A\cdot B)C$ sah karena merupakan perkalian sebuah skalar dengan vektor $C$.
     
Gunakan SP1–SP3 untuk memperoleh tiga identitas berikut:

```math
(A+B)\cdot(A+B)=\|A\|^{2}+2A\cdot B+\|B\|^{2},
```

```math
(A-B)\cdot(A-B)=\|A\|^{2}-2A\cdot B+\|B\|^{2},
```

```math
(A+B)\cdot(A-B)=\|A\|^{2}-\|B\|^{2}.
```

Untuk identitas pertama, distribusikan kedua suku di masing-masing vektor. Dua suku silang sama karena komutativitas. Pada identitas kedua, kedua suku silang bertanda negatif. Pada identitas ketiga, suku silang saling menghapus. Menjumlahkan dua identitas pertama menghasilkan

```math
\|A+B\|^{2}+\|A-B\|^{2}=2\|A\|^{2}+2\|B\|^{2}.
```

Inilah hukum jajargenjang untuk kuadrat panjang. Kedua diagonal dinyatakan oleh $A+B$ dan $A-B$, sedangkan dua pasang sisi mempunyai panjang $\|A\|$ dan $\|B\|$.

Mengurangkan dua identitas pertama juga memberikan

```math
\|A+B\|^2-\|A-B\|^2=4A\cdot B.
```

     
**Hati-hati: hukum pembatalan tidak selalu berlaku.** Persamaan $A\cdot B=A\cdot C$ tidak mengharuskan $B=C$. Ambil $A=(1,0)$, $B=(3,2)$, dan $C=(3,-5)$. Kedua hasil kali titik adalah 3 walaupun vektornya berbeda.

Jika $X\cdot A=0$, maka $A\cdot(B+X)=A\cdot B$. Untuk vektor tak nol pada bidang, terdapat tak terhingga contoh dengan memilih kelipatan vektor tegak lurusnya.

## 5. Orthogonality and geometrical meaning

![Dot product zero, equal diagonals and perpendicular directions](assets/vector-orthogonal.svg)

Untuk dua vektor tak nol $A,B$, sinar $OA$ dan $OB$ tegak lurus jika dan hanya jika titik $A$ terletak pada mediatriks ruas dengan ujung $B$ dan $-B$.

Mediatriks itu melalui $O$ dan tegak lurus terhadap arah $B$. Karena setiap titik mediatriks berjarak sama dari kedua ujung ruas,

```math
d(A,B)=d(A,-B)\quad\Longleftrightarrow\quad \|A-B\|=\|A+B\|.
```

Kuadratkan kedua panjang yang tidak negatif. Identitas selisih kuadrat norma pada bagian sebelumnya memberikan

```math
4A\cdot B=0\quad\Longleftrightarrow\quad A\cdot B=0.
```

Jadi dua vektor tak nol tegak lurus secara geometris tepat ketika hasil kali titiknya nol. Kedua arah pembuktian menggunakan kesetaraan yang sama.

Dalam aljabar, vektor nol ortogonal terhadap semua vektor karena $0\cdot A=0$. Namun, vektor nol tidak menentukan arah atau sinar, sehingga tidak membentuk sudut siku-siku secara geometris.
     
Jika $A=(a,b)\ne0$, vektor $B_0=(-b,a)$ tegak lurus terhadapnya karena $-ab+ba=0$. Normanya sama dengan norma $A$.

Semua vektor ortogonal terhadap $A$ berbentuk $tB_0$ dengan $t$ real. Untuk membuktikan bahwa tidak ada bentuk lain, ambil $B=(u,v)$ yang memenuhi $au+bv=0$.

- Jika $a\ne0$, maka $u=-bv/a$. Pilih $t=v/a$, sehingga $B=tB_0$.
- Jika $a=0$, maka $b\ne0$ dan $v=0$. Pilih $t=-u/b$.

Nilai $t=0$ menghasilkan vektor nol; hanya $t\ne0$ yang menentukan arah tegak lurus geometris.
     
Dua vektor yang berpangkal pada titik berbeda, yaitu $Q-P$ dan $N-M$, mempunyai arah tegak lurus jika kedua vektor tak nol dan hasil kali titiknya nol. Membalik urutan kedua ujung suatu vektor mengubah tandanya, tetapi tidak mengubah kesimpulan bahwa hasil kali titik nol.

Contoh: $P=(1,2)$, $Q=(4,6)$, $M=(-2,0)$, $N=(2,-3)$. Vektor perpindahannya:

```math
Q-P=(3,4),\qquad N-M=(4,-3).
```

Keduanya bernorma 5, dan hasil kali titiknya

```math
(3,4)\cdot(4,-3)=12-12=0.
```

Untuk mencari semua titik $N$ dengan pangkal tetap $M$, panjang perpindahan sama dengan $D=(d_x,d_y)\ne0$, dan arah tegak lurus $D$, gunakan $M\pm(-d_y,d_x)$. Ada dua kemungkinan. Jika $D=(3,4)$ dan $M=(2,3)$, titik ujungnya $(-2,6)$ dan $(6,0)$. Jika panjang yang diminta adalah $k>0$, kalikan arah satuan tegak lurus dengan $k$.
     
Sifat-sifat aljabar berikut mengikuti distributivitas hasil kali titik.

Jika $A\cdot B=A\cdot C=0$, maka $A\cdot(B+C)=0$. Jika $A\cdot B=0$, maka $A\cdot(tB)=0$ untuk semua skalar $t$. Namun, secara geometris kita tidak mendefinisikan sudut antara sinar dengan vektor nol. Jadi kasus $t=0$ atau $B+C=0$ memerlukan pembedaan.

Pythagoras secara analitik:

```math
\|A+B\|^2=\|A\|^2+\|B\|^2\quad\Longleftrightarrow\quad A\cdot B=0,
```

yang diperoleh melalui ekspansi kuadrat norma.

Sepasang vektor tak nol yang ortogonal juga bebas linear. Artinya, jika $xA+yB=0$, hasil kali titik persamaan itu dengan $A$ memberi $x\|A\|^2=0$, sehingga $x=0$. Dengan $B$, diperoleh $y=0$. Argumen yang sama berlaku untuk sejumlah berhingga vektor tak nol yang saling ortogonal dalam dimensi berapa pun. Teori bebas linear akan diperluas di aljabar linear.

## 6. Projection onto direction

![Projection along line and residual](assets/vector-projection.svg)

Diberikan $A$ dan vektor acuan $B\ne0$. Kita mencari titik $P=cB$ pada garis yang melalui titik asal dan searah dengan $B$, dengan syarat $A-P$ tegak lurus terhadap $B$.

Syarat aljabarnya:

```math
(A-cB)\cdot B=0.
```

Distribusikan hasil kali titik sehingga $A\cdot B=c(B\cdot B)$. Karena SP4 menjamin $B\cdot B>0$, ada tepat satu nilai $c$:

```math
c=\frac{A\cdot B}{B\cdot B},\qquad \operatorname{proj}_B A=cB.
```

Untuk memeriksa hasil, substitusikan nilai $c$ ke persamaan sebelumnya. Vektor sisa $E=A-cB$ ortogonal terhadap $B$. Kita memperoleh penguraian $A=P+E$.

**Contoh 1:** $A=(3,4)$ dan $B=(2,1)$.

```math
A\cdot B=10,\quad B\cdot B=5,\quad c=2.
```

```math
P=(4,2),\qquad E=(-1,2).
```

Periksa $E\cdot B=-2+2=0$.

**Contoh 2:** $A=(-3,1)$, $B=(2,0)$. Maka $c=-3/2$, $P=(-3,0)$, dan $E=(0,1)$. Koefisien negatif menunjukkan proyeksi menuju arah berlawanan dari $B$.

Koefisien $c$ adalah pengali relatif terhadap vektor acuan $B$. R1 dan R8 menyebutnya komponen. Panjang proyeksi bertanda adalah $c\|B\|=A\cdot B/\|B\|$, sedangkan magnitudonya $|c|\|B\|$. Kedua besaran itu tidak selalu sama dengan $c$.

Jika $B$ merupakan vektor satuan, koefisien $c$ sama dengan panjang proyeksi bertanda dan sama dengan $A\cdot B$. Jika $B=0$, penyebut rumus nol dan tidak ada arah acuan. Proyeksi ke ruang nol dapat didefinisikan tersendiri, tetapi rumus di atas tidak sah.
     
Untuk vektor satuan dasar $E_1,E_2$, berlaku $A\cdot E_1=a_1$ dan $A\cdot E_2=a_2$. Proyeksi vektornya berturut-turut $a_1E_1$ dan $a_2E_2$. Dalam tiga dimensi, tambahkan $E_3$.

Contoh ruang tiga dimensi: $A=(-2,5,1)$ dan $B=(1,2,-1)$.

```math
A\cdot B=7,\qquad B\cdot B=6,\qquad c=7/6.
```

```math
P=(7/6,7/3,-7/6),\qquad E=(-19/6,8/3,13/6).
```

Pemeriksaan: $E\cdot B=-19/6+16/3-13/6=0$.

Mengapa proyeksi merupakan titik terdekat? Bandingkan jarak ke $P=cB$ dengan jarak ke sembarang titik $tB$ pada garis.

```math
A-tB=E+(c-t)B,\quad \|A-tB\|^{2}=\|E\|^{2}+(c-t)^2\|B\|^{2}.
```

Suku kedua selalu tak negatif dan bernilai nol tepat ketika $t=c$. Karena itu, $P$ adalah satu-satunya titik pada seluruh garis yang berjarak paling dekat dari $A$.

Jika kendala yang diberikan adalah sinar $t\ge0$ tetapi $c<0$, titik terdekat pada sinar adalah titik asal. Untuk ruas dengan $0\le t\le1$, pilih $t=c$ jika berada dalam interval; jika tidak, pilih ujung interval yang terdekat dengan $c$. Bedakan proyeksi pada garis lengkap dari masalah titik terdekat yang mempunyai kendala.
     
Mengganti arah acuan $B$ dengan $kB$, untuk $k\ne0$, tidak mengubah vektor proyeksi. Koefisien baru menjadi $c/k$, sehingga $(c/k)(kB)=cB$. Panjang proyeksi bertanda berubah tanda jika $k<0$, tetapi magnitudonya tetap.

**Contoh penguraian kecepatan angin.** Arah perjalanan $B=(1,0)$ dan angin $W=(-3,4)$. Proyeksi ke arah perjalanan adalah $(-3,0)$; komponen tegak lurusnya $(0,4)$. Jadi komponen angin yang berlawanan dengan arah perjalanan bermagnitudo 3, dan komponen melintangnya bermagnitudo 4.

Komponen sepanjang arah perjalanan tidak selalu mendorong ke depan. Ini adalah penguraian vektor berdasarkan model kecepatan, bukan bukti tentang besarnya gaya dorong.

## 7. Latihan

Tuliskan tiap komponen dan periksa penyebut; jika istilah "tegak lurus" digunakan untuk arah, pastikan vektor bukan nol.
1. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(1,3),B=(4,2).

2. Hitung hasil kali titik untuk A=(1,3),B=(4,2), apakah ortogonal secara aljabar?

3. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(-2,5),B=(3,1).

4. Hitung hasil kali titik untuk A=(-2,5),B=(3,1), apakah ortogonal secara aljabar?

5. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(3,-2),B=(-4,-3).

6. Hitung hasil kali titik untuk A=(3,-2),B=(-4,-3), apakah ortogonal secara aljabar?

7. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(-3,-4),B=(2,5).

8. Hitung hasil kali titik untuk A=(-3,-4),B=(2,5), apakah ortogonal secara aljabar?

9. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(2,7),B=(2,1).

10. Hitung hasil kali titik untuk A=(2,7),B=(2,1), apakah ortogonal secara aljabar?

11. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(1,2),B=(2,4).

12. Hitung hasil kali titik untuk A=(1,2),B=(2,4), apakah ortogonal secara aljabar?

13. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(0,0),B=(3,2).

14. Hitung hasil kali titik untuk A=(0,0),B=(3,2), apakah ortogonal secara aljabar?

15. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(5,-1),B=(-3,6).

16. Hitung hasil kali titik untuk A=(5,-1),B=(-3,6), apakah ortogonal secara aljabar?

17. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(2,-5),B=(-2,-5).

18. Hitung hasil kali titik untuk A=(2,-5),B=(-2,-5), apakah ortogonal secara aljabar?

19. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(-6,3),B=(-1,-2).

20. Hitung hasil kali titik untuk A=(-6,3),B=(-1,-2), apakah ortogonal secara aljabar?

21. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(3,1,4),B=(2,-1,5).

22. Hitung hasil kali titik untuk A=(3,1,4),B=(2,-1,5), apakah ortogonal secara aljabar?

23. Gambarkan jika vektornya dua dimensi. Hitung A+B dan A−B untuk A=(0,2,-3),B=(4,1,1).

24. Hitung hasil kali titik untuk A=(0,2,-3),B=(4,1,1), apakah ortogonal secara aljabar?

25. A=(2,3),B=(-1,5), c=3. Hitung cA−cB dan c(A−B).

26. A=(4,-2),B=(2,7), $c=\frac{1}{2}$. Hitung cA−cB dan c(A−B).

27. A=(-3,4),B=(1,-2), c=-2. Hitung cA−cB dan c(A−B).

28. A=(3,4,5),B=(1,2,3), $c=\frac{2}{3}$. Hitung cA−cB dan c(A−B).

29. A=(-2,-5),B=(1,1), c=0. Hitung cA−cB dan c(A−B).

30. Gambarkan A=(1,3), B=(4,2), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

31. Gambarkan A=(-2,5), B=(3,1), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

32. Gambarkan A=(3,-2), B=(-4,-3), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

33. Gambarkan A=(-3,-4), B=(2,5), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

34. Gambarkan A=(2,7), B=(2,1), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

35. T_A(P) untuk P=(1,3), A=(4,2). Invers?

36. Refleksi P=(1,3) terhadap Q=(4,2). Titik tetap?

37. T_A(P) untuk P=(-2,5), A=(3,1). Invers?

38. Refleksi P=(-2,5) terhadap Q=(3,1). Titik tetap?

39. T_A(P) untuk P=(3,-2), A=(-4,-3). Invers?

40. Refleksi P=(3,-2) terhadap Q=(-4,-3). Titik tetap?

41. T_A(P) untuk P=(-3,-4), A=(2,5). Invers?

42. Refleksi P=(-3,-4) terhadap Q=(2,5). Titik tetap?

43. T_A(P) untuk P=(2,7), A=(2,1). Invers?

44. Refleksi P=(2,7) terhadap Q=(2,1). Titik tetap?

45. T_A(P) untuk P=(1,2), A=(2,4). Invers?

46. Refleksi P=(1,2) terhadap Q=(2,4). Titik tetap?

47. T_A(P) untuk P=(0,0), A=(3,2). Invers?

48. Refleksi P=(0,0) terhadap Q=(3,2). Titik tetap?

49. Konjugasi translasi A=(3,-5) dengan dilatasi r=2 (r≠0; perkalian bila negatif). Translasi akhir?

50. Konjugasi translasi A=(4,2) dengan dilatasi r=-1 (r≠0; perkalian bila negatif). Translasi akhir?

51. Konjugasi translasi A=(-3,1) dengan dilatasi r=0.5 (r≠0; perkalian bila negatif). Translasi akhir?

52. Konjugasi translasi A=(1,2,3) dengan dilatasi r=4 (r≠0; perkalian bila negatif). Translasi akhir?

53. Lingkaran pusat P=(1,3), radius4; translasi oleh A=(4,2), juga refleksi titik asal. Pusat?

54. Lingkaran pusat P=(-2,5), radius4; translasi oleh A=(3,1), juga refleksi titik asal. Pusat?

55. Lingkaran pusat P=(3,-2), radius4; translasi oleh A=(-4,-3), juga refleksi titik asal. Pusat?

56. Lingkaran pusat P=(-3,-4), radius4; translasi oleh A=(2,5), juga refleksi titik asal. Pusat?

57. Cari norma A=(3,5) dan norma −A.

58. Cari norma A=(-3,5) dan norma −A.

59. Cari norma A=(3,-5) dan norma −A.

60. Cari norma A=(-3,-5) dan norma −A.

61. Cari norma A=(0,4) dan norma −A.

62. Cari norma A=(5,12) dan norma −A.

63. Cari norma A=(4,6) dan norma −A.

64. Cari norma A=(-7,-2) dan norma −A.

65. Cari norma A=(1,2,3) dan norma −A.

66. Cari norma A=(-4,0,2) dan norma −A.

67. Untuk A=(1,3),B=(4,2), cari norma(A+B)², norma(A−B)² dan verifikasi identitas selisih.

68. Untuk A=(-2,5),B=(3,1), cari norma(A+B)², norma(A−B)² dan verifikasi identitas selisih.

69. Untuk A=(3,-2),B=(-4,-3), cari norma(A+B)², norma(A−B)² dan verifikasi identitas selisih.

70. Untuk A=(-3,-4),B=(2,5), cari norma(A+B)², norma(A−B)² dan verifikasi identitas selisih.

71. Untuk A=(2,7),B=(2,1), cari norma(A+B)², norma(A−B)² dan verifikasi identitas selisih.

72. A=(3,4); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

73. A=(-2,5); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

74. A=(0,8); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

75. A=(6,0); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

76. A=(-4,-3); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

77. A=(1,2); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

78. P=(1,3),Q=(4,7),M=(5,1). Cari dua N sehingga MN⊥PQ dan panjang sama.

79. P=(2,1),Q=(6,2),M=(-3,4). Cari dua N sehingga MN⊥PQ dan panjang sama.

80. P=(-2,7),Q=(1,2),M=(3,-1). Cari dua N sehingga MN⊥PQ dan panjang sama.

81. P=(4,4),Q=(4,8),M=(2,5). Cari dua N sehingga MN⊥PQ dan panjang sama.

82. P=(1,2),Q=(5,2),M=(0,0). Cari dua N sehingga MN⊥PQ dan panjang sama.

83. Uji PQ⊥MN: P=(1,2),Q=(4,6),M=(0,0),N=(4,-3).

84. Uji PQ⊥MN: P=(2,5),Q=(3,7),M=(3,1),N=(4,4).

85. Uji PQ⊥MN: P=(-2,1),Q=(1,1),M=(2,3),N=(2,8).

86. Uji PQ⊥MN: P=(0,0),Q=(1,4),M=(4,5),N=(8,4).

87. A=(3,4),B=(2,1). Hitung c, proyeksi, vektor sisa.

88. A=(5,-4),B=(2,-3). Hitung c, proyeksi, vektor sisa.

89. A=(1,7),B=(3,2). Hitung c, proyeksi, vektor sisa.

90. A=(-3,2),B=(2,5). Hitung c, proyeksi, vektor sisa.

91. A=(3,2),B=(-2,4). Hitung c, proyeksi, vektor sisa.

92. A=(3,4),B=(1,0). Hitung c, proyeksi, vektor sisa.

93. A=(1,5),B=(0,2). Hitung c, proyeksi, vektor sisa.

94. A=(0,0),B=(2,3). Hitung c, proyeksi, vektor sisa.

95. A=(1,7),B=(0,0). Hitung c, proyeksi, vektor sisa.

96. A=(1,2,3),B=(2,1,-1). Hitung c, proyeksi, vektor sisa.

97. Buktikan empat hukum penjumlahan vektor di R² dan R³.

98. Buktikan distributivitas (r+s)A dan r(A+B), skalar associativity.

99. Buktikan cA−cB=c(A−B).

100. Mengapa semua A+tB segaris? Kapan tidak?

101. Vektor A,B segaris. Apakah hukum jajargenjang gagal?

102. Apa beda A−B dan B−A?

103. Vektor velocity relatif medium (60,80) dan medium ground (20,0). Resultan speed?

104. Buktikan translasi isometri dan invers.

105. Buktikan T_A∘T_B=T_{A+B}.

106. Buktikan R_Q=2Q−P dan invers.

107. Buktikan T_A∘R_O=R_{A/2}.

108. Buktikan F_{r,Q}=T_{(1−r)Q}∘F_r.

109. Buktikan F_r∘T_A∘F_r^{-1}=T_{rA}.

110. Buktikan R_O∘T_A∘R_O^{-1}=T_{−A}.

111. Gambarkan refleksi Sx and Sy of (−2,7),(5,−3).

112. Buktikan Sx dan Sy isometri serta tetap sets.

113. Translasi T_A titik-titik tetap? Refleksi R_Q?

114. Buktikan translasi lingkaran/cakram dari titik asal ke A dua arah.

115. Buktikan refleksi R_Q of lingkaran pusat P has pusat 2Q−P and tidak berubah jari-jari.

116. Dalam 3D tunjukkan T_A dan R_Q isometri, komposisi sama.

117. Permukaan bola pusat C=(1,−2,3) radius4 reflected through Q=(−1,1,2). New pusat?

118. Tuliskan A=(−3,5) via basis E1,E2 and gambarkan A+2E1,A+3E2,A+2E1+3E2.

119. Axis-terselaraskan persegi bawah-left A=(2,−1), side3, dilate2. Corners?

120. Persegi panjang bawah-left (−2,5), width4 height3, dilate3. Corners?

121. Buktikan normalized A/||A|| norm1.

122. Mixed skala 2D (ax,by), 3D (ax,by,cz), factors?

123. Buktikan SP1–4 in 2D and nD.

124. Buktikan (A+B)² and (A+B)·(A−B).

125. Buktikan hasil kali titik hukum pembatalan tak berlaku dengan A tak nol.

126. Jika A·X=0, apa A·(B+X)?

127. Buktikan A·B=0 jika dan hanya jika ||A+B||=||A−B||.

128. Buktikan geometris tegak lurus jika dan hanya jika aljabar for tak nol A,B.

129. Vektor nol hasil kali titik every vektor=0. Geometris tegak lurus sinar?

130. A⊥B and A⊥C, maka A⊥B+C?

131. A⊥B and c skalar. Buktikan A⊥cB.

132. Buktikan analytic Pythagoras.

133. Buktikan jajargenjang identitas.

134. Ortogonal A,B tak nol, xA+yB=0 implies?

135. Derive semua perpendiculars to (a,b)≠0.

136. Buktikan proyeksi rumus.

137. Why c not selalu bertanda projected panjang?

138. Show proyeksi onto kB tidak berubah vektor k≠0.

139. Buktikan proyeksi titik terdekat.

140. A projects garis to c<0, nearest on sinar t≥0?

141. Wind W=(5,−3), desired B=(0,1). Sepanjang/silang komponen?

## 8. Evaluasi mandiri

1. A=(1,3),B=(4,2); jumlah and hasil kali titik?

2. A=(-2,5),B=(3,1); jumlah and hasil kali titik?

3. A=(3,-2),B=(-4,-3); jumlah and hasil kali titik?

4. A=(-3,-4),B=(2,5); jumlah and hasil kali titik?

5. Cari tegak lurus A=(4,7) panjang sama.

6. Cari tegak lurus A=(-3,5) panjang sama.

7. Cari tegak lurus A=(0,4) panjang sama.

8. A=(2,5),B=(3,1), proyeksi?

9. A=(4,-2),B=(0,3), proyeksi?

10. A=(1,2),B=(0,0), proyeksi?

11. Buktikan distributivitas skalar terhadap jumlah.

12. Vektor A+B jajargenjang degenerat kapan?

13. Buktikan translasi preserves d.

14. Refleksi Q=(1,2), P=(5,−1), citra dan titik tetap?

15. Conjugate translasi A=(2,−3) by skala factor3.

16. R_O∘T_A∘R_O^-1 dengan A=(2,4).

17. Lingkaran pusat (4,−1), reflect titik asal.

18. A tak nol, normalize A/||A||; norma?

19. Buktikan SP3.

20. Buktikan jika dan hanya jika hasil kali titik nol dan norma(A+B)=norma(A−B).

21. Dot nol bila salah satu vektor nol; tegak lurus sinar-sinar?

22. Buktikan jajargenjang kuadrat identitas.

23. Jika A⊥B tak nol dan xA+yB=0, apa x,y?

24. Bedakan coefficient proyeksi c dan bertanda projected panjang.

25. Buktikan proyeksi vektor sisa ortogonal.

## 9. Pembahasan latihan

1. $(5,5)$, $(-3,1)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

2. $A\cdot B=10$. Tidak secara aljabar.

3. $(1,6)$, $(-5,4)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

4. $A\cdot B=-1$. Tidak secara aljabar.

5. $(-1,-5)$, $(7,1)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

6. $A\cdot B=-6$. Tidak secara aljabar.

7. $(-1,1)$, $(-5,-9)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

8. $A\cdot B=-26$. Tidak secara aljabar.

9. $(4,8)$, $(0,6)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

10. $A\cdot B=11$. Tidak secara aljabar.

11. $(3,6)$, $(-1,-2)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

12. $A\cdot B=10$. Tidak secara aljabar.

13. $(3,2)$, $(-3,-2)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

14. $A\cdot B=0$. Ortogonal secara aljabar.

15. $(2,5)$, $(8,-7)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

16. $A\cdot B=-21$. Tidak secara aljabar.

17. $(0,-10)$, $(4,0)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

18. $A\cdot B=21$. Tidak secara aljabar.

19. $(-7,1)$, $(-5,5)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

20. $A\cdot B=0$. Ortogonal secara aljabar.

21. $(5,0,9)$, $(1,2,-1)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

22. $A\cdot B=25$. Tidak secara aljabar.

23. $(4,3,-2)$, $(-4,1,-4)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

24. $A\cdot B=-1$. Tidak secara aljabar.

25. Keduanya $(9,-6)$.

26. Keduanya $(1,\frac{-9}{2})$.

27. Keduanya $(8,-12)$.

28. Keduanya $(\frac{4}{3},\frac{4}{3},\frac{4}{3})$.

29. Keduanya $(0,0)$.

30. $(-7,-1)$; $(-3,1)$; $(3,4)$; $(9,7)$. Segaris dengan arah B≠0.

31. $(-8,3)$; $(-5,4)$; $(-0.5,5.5)$; $(4,7)$. Segaris dengan arah B≠0.

32. $(11,4)$; $(7,1)$; $(1,-3.5)$; $(-5,-8)$. Segaris dengan arah B≠0.

33. $(-7,-14)$; $(-5,-9)$; $(-2,-1.5)$; $(1,6)$. Segaris dengan arah B≠0.

34. $(-2,5)$; $(0,6)$; $(3,7.5)$; $(6,9)$. Segaris dengan arah B≠0.

35. $(5,5)$; invers $T_{(-4,-2)}$.

36. $2Q-P=(7,1)$, tetap hanya Q.

37. $(1,6)$; invers $T_{(-3,-1)}$.

38. $2Q-P=(8,-3)$, tetap hanya Q.

39. $(-1,-5)$; invers $T_{(4,3)}$.

40. $2Q-P=(-11,-4)$, tetap hanya Q.

41. $(-1,1)$; invers $T_{(-2,-5)}$.

42. $2Q-P=(7,14)$, tetap hanya Q.

43. $(4,8)$; invers $T_{(-2,-1)}$.

44. $2Q-P=(2,-5)$, tetap hanya Q.

45. $(3,6)$; invers $T_{(-2,-4)}$.

46. $2Q-P=(3,6)$, tetap hanya Q.

47. $(3,2)$; invers $T_{(-3,-2)}$.

48. $2Q-P=(6,4)$, tetap hanya Q.

49. $T_{rA}=T_{(6,-10)}$.

50. $T_{rA}=T_{(-4,-2)}$.

51. $T_{rA}=T_{(-1.5,0.5)}$.

52. $T_{rA}=T_{(4,8,12)}$.

53. Translasi pusat $(5,5)$, refleksi pusat $(-1,-3)$, radius4 tetap.

54. Translasi pusat $(1,6)$, refleksi pusat $(2,-5)$, radius4 tetap.

55. Translasi pusat $(-1,-5)$, refleksi pusat $(-3,2)$, radius4 tetap.

56. Translasi pusat $(-1,1)$, refleksi pusat $(3,4)$, radius4 tetap.

57. $\|A\|=\|-A\|=\sqrt{34}$.

58. $\|A\|=\|-A\|=\sqrt{34}$.

59. $\|A\|=\|-A\|=\sqrt{34}$.

60. $\|A\|=\|-A\|=\sqrt{34}$.

61. $\|A\|=\|-A\|=4$.

62. $\|A\|=\|-A\|=13$.

63. $\|A\|=\|-A\|=2\sqrt{13}$.

64. $\|A\|=\|-A\|=\sqrt{53}$.

65. $\|A\|=\|-A\|=\sqrt{14}$.

66. $\|A\|=\|-A\|=2\sqrt{5}$.

67. $50$, $10$; selisih $40=4(10)$.

68. $37$, $41$; selisih $-4=4(-1)$.

69. $26$, $50$; selisih $-24=4(-6)$.

70. $2$, $106$; selisih $-104=4(-26)$.

71. $80$, $36$; selisih $44=4(11)$.

72. $(-4,3)$ dan $(4,-3)$, norma sama, hasil kali titik0. Yes, hasil kali titik terhadap 2A=2dot(A,B)=0.

73. $(-5,-2)$ dan $(5,2)$, norma sama, hasil kali titik0. Yes, hasil kali titik terhadap 2A=2dot(A,B)=0.

74. $(-8,0)$ dan $(8,0)$, norma sama, hasil kali titik0. Yes, hasil kali titik terhadap 2A=2dot(A,B)=0.

75. $(0,6)$ dan $(0,-6)$, norma sama, hasil kali titik0. Yes, hasil kali titik terhadap 2A=2dot(A,B)=0.

76. $(3,-4)$ dan $(-3,4)$, norma sama, hasil kali titik0. Yes, hasil kali titik terhadap 2A=2dot(A,B)=0.

77. $(-2,1)$ dan $(2,-1)$, norma sama, hasil kali titik0. Yes, hasil kali titik terhadap 2A=2dot(A,B)=0.

78. $(1,4)$ dan $(9,-2)$; perpindahan ±(-4,3).

79. $(-4,8)$ dan $(-2,0)$; perpindahan ±(-1,4).

80. $(8,2)$ dan $(-2,-4)$; perpindahan ±(5,3).

81. $(-2,5)$ dan $(6,5)$; perpindahan ±(-4,0).

82. $(0,4)$ dan $(0,-4)$; perpindahan ±(0,4).

83. Vektor perpindahan (3,4) dan (4,-3), hasil kali titik0; ya.

84. Vektor perpindahan (1,2) dan (1,3), hasil kali titik7; tidak.

85. Vektor perpindahan (3,0) dan (0,5), hasil kali titik0; ya.

86. Vektor perpindahan (1,4) dan (4,-1), hasil kali titik0; ya.

87. $c=2, P=(4,2), E=(-1,2)$; $E\cdot B=0$.

88. $c=\frac{22}{13}, P=(\frac{44}{13},\frac{-66}{13}), E=(\frac{21}{13},\frac{14}{13})$; $E\cdot B=0$.

89. $c=\frac{17}{13}, P=(\frac{51}{13},\frac{34}{13}), E=(\frac{-38}{13},\frac{57}{13})$; $E\cdot B=0$.

90. $c=\frac{4}{29}, P=(\frac{8}{29},\frac{20}{29}), E=(\frac{-95}{29},\frac{38}{29})$; $E\cdot B=0$.

91. $c=\frac{1}{10}, P=(\frac{-1}{5},\frac{2}{5}), E=(\frac{16}{5},\frac{8}{5})$; $E\cdot B=0$.

92. $c=3, P=(3,0), E=(0,4)$; $E\cdot B=0$.

93. $c=\frac{5}{2}, P=(0,5), E=(1,0)$; $E\cdot B=0$.

94. $c=0, P=(0,0), E=(0,0)$; $E\cdot B=0$.

95. B=0, rumus undefined.

96. $c=\frac{1}{6}, P=(\frac{1}{3},\frac{1}{6},\frac{-1}{6}), E=(\frac{2}{3},\frac{11}{6},\frac{19}{6})$; $E\cdot B=0$.

97. Setiap komponen diwarisi dari associative/commutative addition, 0, dan invers bilangan real; misal aᵢ+(bᵢ+cᵢ)=(aᵢ+bᵢ)+cᵢ.

98. Per komponen gunakan (r+s)aᵢ=raᵢ+saᵢ; r(aᵢ+bᵢ)=raᵢ+rbᵢ; r(saᵢ)=(rs)aᵢ.

99. Setiap komponen caᵢ−cbᵢ=c(aᵢ−bᵢ).

100. B≠0: parameter garis. Jika B=0 semua A, bukan garis.

101. Identitas A+B sah, hanya bangun degenerat.

102. Perpindahan B ke A vs A ke B, negatif satu sama lain.

103. (80,80), norm80√2; satuan speed bukan force.

104. Selisih (P+A)−(Q+A)=P−Q. Invers T_{−A} dua arah.

105. P→P+B→P+B+A.

106. P=Q+A; refleksi Q−A=2Q−P; apply twice →P.

107. P→−P→A−P=2(A/2)−P.

108. rP+(1−r)Q=Q+r(P−Q).

109. P→P/r→P/r+A→P+rA; r≠0.

110. P→−P→−P+A→P−A.

111. Sx: (−2,−7),(5,3). Sy: (2,7),(−5,−3).

112. Kuadrat differences tidak berubah. Sx tetap jika dan hanya jika y=0; Sy jika dan hanya jika x=0.

113. T_A semua jika A=0, none jika A≠0. R_Q hanya Q.

114. Y=X+A, norma(Y−A)=normX. Kebalikan X=Y−A. Equality r lingkaran, inequality ≤r cakram.

115. R_Q preserves jarak; invers itself menghasilkan keduanya inklusi.

116. Sama selisih algebra with three coordinates; sama invers and komposisi.

117. 2Q−C=(−3,4,1), radius4; bola sama.

118. A=−3E1+5E2; (−1,5),(−3,8),(−1,8).

119. (4,−2),(10,−2),(10,4),(4,4), area36.

120. (−6,15),(6,15),(6,24),(−6,24). Area108.

121. Absolute factor1/||A||, product1, A≠0.

122. ab,abc untuk positif factors, bukti grid in 8.3 A and 9.1.

123. Per komponen komutativitas/distributivitas/skalar factoring. Jumlah kuadrat tak negatif, nol jika dan hanya jika each0.

124. Distribute four suku-suku and use SP1; suku-suku silang add for first, saling menghapus for second.

125. A=(1,0),B=(2,1),C=(2,−8), keduanya hasil kali titiks2 while B≠C.

126. A·B+A·X=A·B.

127. Kuadrat difference4A·B; norma tak negatif.

128. A lies on mediator of B,−B jika dan hanya jika berjarak sama; norma sama jumlah/selisih; expansion menghasilkan hasil kali titik0.

129. No sinar defined; ortogonal algebraically hanya.

130. Dot linear, sama dengan nol; resultan nol hanya aljabar relasi.

131. A·cB=c A·B=0, geometris hanya jika cB tak nol.

132. Ekspansikan norma(A+B)²=S+2dot, hasil kali titik0 menghasilkan jumlah kuadrat.

133. Jumlahkan dua hasil ekspansi kuadrat; suku-suku silang saling menghapus, diagonal kuadrat dua kali jumlah kuadrat sisi.

134. Ambil hasil kali titik dengan A lalu B: x||A||²=0,y||B||²=0, sehingga x=y=0.

135. Dari syarat au+bv=0, selesaikan satu koordinat; solusinya t(−b,a).

136. (A−cB)·B=0, selesaikan c=A·B/(B·B), penyebut positif jika dan hanya jika B≠0, substitusikan.

137. Jika B bukan vektor satuan, c multiplies B; bertanda panjang c||B||. Jika B vektor satuan, keduanya sama.

138. Koefisien menjadi c/k; keluaran sama cB.

139. Vektor sisa E ortogonal B, norma(A−tB)²=||E||²+(c−t)²||B||², minimum saat t=c.

140. Titik asal karena kuadrat jarak minimum dicapai di sana; kendala sinar membatasi hasil proyeksi.

141. (0,−3), (5,0), bertanda panjang−3, angin berlawanan arah perjalanan.

## 10. Pembahasan evaluasi

1. $(5,5)$, hasil kali titik 10.

2. $(1,6)$, hasil kali titik -1.

3. $(-1,-5)$, hasil kali titik -6.

4. $(-1,1)$, hasil kali titik -26.

5. $(-7,4)$.

6. $(-5,-3)$.

7. $(-4,0)$.

8. $c=\frac{11}{10}$, $P=(\frac{33}{10},\frac{11}{10})$.

9. $c=\frac{-2}{3}$, $P=(0,-2)$.

10. Tidak terdefinisi karena B=0.

11. Pada setiap komponen r(aᵢ+bᵢ)=raᵢ+rbᵢ.

12. A,B segaris atau salah satu nol.

13. Selisih sesudah penambahan vektor yang sama tidak berubah.

14. (−3,5), tetap Q.

15. T_{(6,−9)}.

16. T_{(−2,−4)}.

17. Pusat (−4,1), jari-jari tidak berubah.

18. 1.

19. (cA)·B=∑caᵢbᵢ=c∑aᵢbᵢ.

20. Selisih kuadrat 4dot; tak negatif norma.

21. Tidak ada sudut geometris: vektor nol tidak menentukan sinar.

22. Ekspansikan norma jumlah dan selisih; suku-suku silang saling menghapus.

23. Keduanya 0 dengan hasil kali titik terhadap A dan B.

24. c=(A·B)/||B||²; bertanda panjang c||B||.

25. Substitusikan c ke (A−cB)·B, hasilnya A·B−A·B=0.

## 11. Gerbang penguasaan

Sasaran 20/25, benar soal arah, vektor nol, hukum pembatalan, invers dan proyeksi. R8 §§10.1–10.4 dan R1 §9.2 seluruh halaman dan latihan dibaca, termasuk latihan akhir tiga dimensi. R8 §§10.5–10.7 dan R1 §§10.3–10.4 tetap terbuka sampai naskah garis/bidang dan latihan lengkap tersedia.
