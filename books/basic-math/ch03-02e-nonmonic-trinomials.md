# Bab 3.2 E — Trinomial nonmonik: dari percobaan terarah ke pembagian yang terbukti

> **Sumber utama:** Ellis–Burzynski (R2), *Elementary Algebra*, §6.8 hlm. 383–393 (PDF hlm. 391–401, sampai sebelum §6.9), jawaban terkait hlm. 407–408 (PDF hlm. 415–416). Seluruh seksi dibaca, hlm. 384–385, 387, 389–390, 392–393 dan 408 diperiksa visual. Kredit istilah H6, H28–H32 di [register referensi](../../REFERENCES.md). Seluruh contoh, penjelasan, pembuktian, latihan dan evaluasi ditulis sendiri.

## 1. Pertanyaan baru: apa yang terjadi bila koefisien utama bukan 1?

Pada Bab 3.2 D, kita dapat menulis kuadrat monik sebagai $(x+r)(x+s)$ dengan $r+s=b$ dan $rs=c$. Kini coba $15x^2+19x-10$. Angka 15 di depan $x^2$ memaksa kita mengubah bentuk calon faktor. Jika menulis dua kurung dengan $x$ pada awalnya, hasil kali suku awal hanya $x^2$, bukan $15x^2$. Maka kita harus mencari empat bilangan, bukan hanya dua:

```math
15x^2+19x-10=(\Box x+\Box)(\Box x+\Box).
```

Misalkan calon $(px+q)(rx+s)$. Ekspansi menghasilkan

```math
(pr)x^2+(ps+qr)x+qs.
```

Untuk contoh tadi, perlu $pr=15$ dan $qs=-10$, tetapi masih ada syarat $ps+qr=19$. Pilih $p=3,r=5$; jika $q=5,s=-2$, hasil silang $-6+25=19$. Jadi $(3x+5)(5x-2)$ benar. Tiga syarat itu adalah alasan, bukan hafalan.

**Tujuan:** menentukan pasangan faktor terdepan/terakhir dengan tanda benar; mencari semua penempatan yang diperlukan dengan percobaan terarah; membuktikan hubungan $mn=ac,m+n=b$; memahami collect–discard sebagai pembagian dengan angka yang tepat; mengeluarkan GCF bertanda dan multi-peubah; menerapkan substitusi struktur dan mengenali bentuk di luar pola; menggunakan empat konteks model dari sumber pada tingkat faktorisasi, tanpa berpura-pura seluruh persamaan fisik telah diselesaikan.

## 2. Bahasa dan dasar bukti

- *Nonmonik*: negasi dari *monic* (unsur mon- berarti satu, H31). Polinomial nonnol satu peubah nonmonik mempunyai koefisien utama selain 1. Bukan berarti ia bukan polinomial. Dalam bab ini kuadrat $ax^2+bx+c$ mempunyai $a\ne0$; bila $a=0$, derajatnya bukan dua.
- *Trial and error*, percobaan dan penolakan hasil yang tidak cocok. *Trial* berasal dari Anglo-French *trier* (mencoba/menguji), *error* dari Latin *error/errare* (menyimpang/keliru), H32. Metode ini tidak memerlukan kesalahan dalam jawaban akhir; ia menolak kandidat yang gagal pemeriksaan aljabar.
- *Collect and discard*: *collect* dari Latin *colligere* (menghimpun, unsur bersama dan memilih/mengumpulkan); *discard* dari awalan *dis-* dan *card*, awalnya tindakan menyingkirkan kartu (H32). Dalam aljabar bab ini istilah sumber diterjemahkan “himpun dan lepaskan pengali berlebih”. Kata *discard* tidak berarti membuang faktor seenaknya. Kita buktikan angka yang dilepas adalah pengali $a$ yang telah ditambahkan oleh konstruksi sementara.
- *Suku silang*: kontribusi luar dan dalam dari dua binomial; istilah telah dijelaskan Bab 3.1 C (H26). Pada $(px+q)(rx+s)$, yang berderajat satu adalah $psx$ dan $qrx$. *Primitif* digunakan di sini hanya sebagai singkatan “koefisien integer mempunyai FPB 1”; secara etimologis dari Latin *primitivus*, berkaitan dengan *primus* (pertama). Kita tidak memerlukan istilah itu untuk menghitung, tetapi ia memudahkan pernyataan syarat pembuktian.

**Epistemologi.** Distribusi membuktikan syarat umum. Percobaan adalah algoritme pencarian, dan bila ruang kandidat lengkap telah dicakup, kegagalan dapat dibuktikan. Heuristik urutan awal mungkin menghemat percobaan, tidak menjamin berhasil. Model cerita memerlukan asumsi dan domain; faktorisasi polinomial ialah operasi formal, bukan validasi model atau solusi persamaan. Definisi nama bukan bukti.

## 3. Teorema tiga syarat dan persiapan GCF

Tuliskan kuadrat tak nol $P=aX^2+bX+c$ dengan $a,b,c$ integer, $a\ne0$. Pertama keluarkan GCF monomial dan bila perlu tanda negatif sehingga sisa utama positif. Sebut sisa terstruktur $Q=aX^2+bX+c$ dengan notasi $a,b,c$ untuk **koefisien sesudah langkah itu**. Kita akan melatih pula bentuk homogen $aX^2+bXY+cY^2$; $Y=1$ mengembalikan bentuk tunggal.

Distribusi memberi

```math
(pX+qY)(rX+sY)=prX^2+(ps+qr)XY+qsY^2.
```

Bila $X,Y$ adalah peubah formal bebas, persamaan dua polinomial ini dengan $Q$ setara tepat dengan

```math
pr=a,\qquad qs=c,\qquad ps+qr=b.
```

Syarat tersebut perlu karena setiap koefisien harus sama, cukup karena ekspansi menghasilkan koefisien yang sama. Jika $X,Y$ diganti ekspresi, tiga syarat tetap cukup menghasilkan identitas; kegagalan pola ini tidak selalu membuktikan ekspresi hasil substitusi tidak dapat diuraikan dengan cara lain.

Contoh GCF: $42m^3-21m^2-63m=21m(2m^2-m-3)$. Pada sisa, $(2m-3)(m+1)=2m^2-m-3$. Produk akhir $21m(2m-3)(m+1)$. Jika Anda menemukan $(2m-3)(21m^2+21m)$, itu sama secara nilai, tetapi faktor monomial belum dipisahkan. Keluarkan $21m$ demi struktur jelas.

Tanda negatif: $-18p^4+6p^3+72p^2=-6p^2(3p^2-p-12)$. Sisa belum tentu mempunyai faktor linear integer; kita tidak boleh memaksa. Contoh yang berhasil: $-20p^4+10p^3+60p^2=-10p^2(2p^2-p-6)=-10p^2(2p+3)(p-2)$. Minus luar mengenai seluruh sisa, bukan hanya suku pertama.

Bila $c=0$, tidak perlu membentuk daftar pembagi nol: $aX^2+bXY=X(aX+bY)$. Jika $b=c=0$ hasil hanya monomial tunggal. Bila $b=0,c\ne0$, pola selisih kuadrat atau pasangan bersign lawan dapat diterapkan bila syaratnya terpenuhi. Jangan mengubah kasus batas menjadi trinomial buatan.

## 4. Metode percobaan terarah: cari ujung, uji silang

Faktorkan $12x^2+23x+10$. Kita ambil pasangan positif karena $a>0,c>0,b>0$.

| Pasangan koefisien awal $p,r$ | Pasangan konstanta $q,s$ |
|---|---|
| $1,12$ | $1,10$ |
| $2,6$ | $2,5$ |
| $3,4$ |  |

Tabel memisahkan dua daftar; baris sejajar tidak berarti pasangan yang harus digabung. Setiap pasangan awal dapat digunakan bersama **setiap** pasangan konstanta, dan kedua penempatan konstanta perlu diperiksa. Uji misalnya $p=3,r=4$, $q=2,s=5$: silang $3\cdot5+4\cdot2=23$ cocok. Maka $(3x+2)(4x+5)$.

Mengapa penempatan sebaliknya belum tentu benar? Bila $q=5,s=2$, silang $3\cdot2+4\cdot5=26$, bukan 23. Hasil kali ujung tetap benar, tetapi tengah salah. Inilah alasan tanda dan posisi tidak boleh diabaikan.

Diagram empat kontribusi:

| | $rx$ | $s$ |
|---|---:|---:|
| $px$ | $prx^2$ | $psx$ |
| $q$ | $qrx$ | $qs$ |

Untuk $a>0$, calon awal $p,r$ dapat dipilih positif tanpa kehilangan faktor integer: jika keduanya negatif, kalikan kedua faktor dengan -1 sehingga produk sama. Dengan kedua positif:
- $c>0$ memerlukan $q,s$ bertanda sama. Bila $b>0$, keduanya positif; bila $b<0$, keduanya negatif; bila $b=0$, tak ada pasangan real tak nol bertanda sama.
- $c<0$ memerlukan $q,s$ berlawanan tanda. Tanda silang sesuai dengan penempatan dan besaran koefisien awal; jangan semata-mata membandingkan $|q|,|s|$ seperti kasus monik, karena $p$ dan $r$ dapat berbeda.
- $c=0$ gunakan ekstraksi $X$.

Contoh negatif: $10x^2-29x+18$. Dengan $p=2,r=5$, pasangan akhir $q=-3,s=-6$ memberi silang -12-15=-27, bukan -29. Coba pasangan awal ekstrem: $p=1,r=10$ dan $q=-2,s=-9$. Silang $1(-9)+10(-2)=-29$, tepat. Maka
$10x^2-29x+18=(x-2)(10x-9).$

Heuristik sumber: mulai dari pasangan “tengah” (misalnya 3 dan 4 sebelum 1 dan 12) sering lebih cepat, tetapi tidak memberi jaminan. Contoh $10x^2-29x+18$ justru menggunakan pasangan 1 dan 10. Gunakan petunjuk hanya untuk mengatur urutan, bukan untuk meninggalkan kandidat yang belum diperiksa.

**Pencarian lengkap.** Untuk $a>0$ pilih setiap pembagi positif $p\le \sqrt a$ dan $r=a/p$. Setiap pasangan awal dapat diurutkan karena pertukaran seluruh faktor tidak mengubah produk. Untuk $c\ne0$, pilih setiap pembagi positif atau negatif $q$ dari $c$ dan $s=c/q$.

Dengan memilih semua $q$ bertanda kita juga menguji kedua penempatan suatu pasangan magnitudo. Jika $p=r$ beberapa kemungkinan duplikat, boleh dilewati. Hitung silang $ps+qr$ untuk setiap kombinasi. Tidak menemukan kandidat setelah enumerasi lengkap adalah bukti tidak ada produk dua binomial integer yang terstruktur demikian.

Contoh kegagalan: $5x^2+3x+7$ mempunyai $p=1,r=5$, $q,s$ positif karena $c,b>0$. Hanya $(1,7)$ dan $(7,1)$; silang masing-masing 12 dan 36, bukan 3. Jadi tidak ada faktor integer linear. Ini lebih kuat daripada “sudah mencoba satu kali”.

## 5. Mengubah masalah menjadi satu pasangan: hubungan AC

Dari tiga syarat pada §3, sebut dua kontribusi silang $m=ps$ dan $n=qr$. Maka

```math
m+n=ps+qr=b,\qquad mn=(ps)(qr)=(pr)(qs)=ac.
```

Sekarang kita cukup mencari dua bilangan dengan jumlah $b$ dan produk $ac$, bukan produk $c$ saja. Inilah metode AC (*a times c*). Huruf $m,n$ bukan koefisien konstan faktor akhir; mereka adalah koefisien kontribusi silang. Kesalahan sering terjadi bila kita langsung menulis $(x+m)(x+n)$; hasil utama 1 dan konstanta $ac$, bukan $a,c$.

Contoh baru: $14x^2+17x-6$. Hitung $ac=-84$. Pasangan $21,-4$ berjumlah 17 dan berproduk -84. Pecah tengah menjadi $21x-4x$, kemudian kelompokkan:

```math
\begin{aligned}
14x^2+17x-6&=14x^2+21x-4x-6\\
&=7x(2x+3)-2(2x+3)\\
&=(7x-2)(2x+3).
\end{aligned}
```

Mengapa pengelompokan selalu berhasil jika pasangan integer cocok? Misal $a>0,m+n=b,mn=ac$, ambil $d=\operatorname{FPB}(a,m)>0$ dan tulis $a=dA,m=dM$ dengan $\operatorname{FPB}(A,M)=1$. Dari $mn=ac$ diperoleh $Mn=Ac$. Karena $A$ dan $M$ koprima, $A$ membagi $n$. Tetapkan $n=AN$. Maka $c=MN$ (bagi persamaan dengan $A\ne0$). Sehingga

```math
\begin{aligned}
aX^2+(m+n)XY+cY^2
 &=dAX^2+dMXY+ANXY+MNY^2\\
 &=dX(AX+MY)+NY(AX+MY)\\
 &=(AX+MY)(dX+NY).
\end{aligned}
```

Di sini $X,Y$ adalah simbol bebas atau substitusi polinomial yang sah. Semua koefisien baru integer. Jadi adanya pasangan AC bukan sekadar petunjuk; ia cukup untuk membangun faktor integer. Sebaliknya, jika faktor integer ada, pasangan AC berasal dari silang. Dengan demikian kondisi ini perlu dan cukup bagi produk dua faktor linear pada bentuk kuadrat satu peubah integer. Untuk $c=0$, lebih praktis keluarkan monomial bersama langsung.

## 6. Collect and discard: bukan membuang angka sembarangan

Sumber R2 menawarkan metode kedua. Kita akan menuliskannya dengan persamaan yang **selalu benar**. Untuk $Q=aX^2+bXY+cY^2$ dan $m+n=b,mn=ac$, hitung:

```math
(aX+mY)(aX+nY)=a^2X^2+a(m+n)XY+mnY^2=aQ.
```

Produk sementara adalah $aQ$, **bukan $Q$**. Oleh karena itu

```math
Q=\frac1a(aX+mY)(aX+nY).
```

Angka $a$ nonnol. Kita tidak membagi dengan peubah, sehingga tidak muncul larangan ketika $X$ atau $Y$ bernilai nol. Inilah dasar kata *discard*.

Sekarang uraikan contoh $21x^2-16x-5$. Hitung $ac=-105$, pasangan $-21,5$ berjumlah -16. Produk sementara $(21x-21)(21x+5)=21Q$. Keluarkan faktor bersama dari kelompok pertama: $21(x-1)(21x+5)$. Karena kita harus membagi produk sementara dengan 21, hasilnya $(x-1)(21x+5)$. Periksa ekspansi: $21x^2+5x-21x-5=21x^2-16x-5$.

Contoh yang lebih seimbang: $30x^2+23x-14$. Di sini $ac=-420$, pasangan $35,-12$ berjumlah 23. Produk sementara

```math
(30x+35)(30x-12)=5(6x+7)\cdot6(5x-2)=30Q.
```

Lepaskan pengali 30 dengan membagi, bukan dengan menghapus suku. Hasil $(6x+7)(5x-2)$.

**Mengapa GCF awal penting?** Misal $Q$ adalah bentuk integer dengan FPB koefisien 1 (primitif) dan $a>0$. Dalam bukti §5, $a=dA,m=dM,n=AN,c=MN$. Maka

```math
aX+mY=d(AX+MY),\quad aX+nY=A(dX+NY).
```

Kelompok dalam pertama sudah mempunyai FPB koefisien 1 karena $A,M$ koprima. Jika kelompok dalam kedua mempunyai pembagi integer $h>1$, maka $h$ membagi semua koefisien $Q=(AX+MY)(dX+NY)$, bertentangan dengan FPB 1. Maka kelompok kedua juga mempunyai FPB 1, dan pengali yang dikeluarkan dari dua kelompok tepat $d$ dan $A$ dengan produk $a$. Ini membuktikan metode sumber dengan syarat yang tepat.

Bila tidak menormalkan GCF, faktor yang terkumpul dapat melebihi $a$. Contoh $Q=12x^2+18x+6$, $ac=72$, pasangan $12,6$ berjumlah 18. Produk sementara $(12x+12)(12x+6)=12(x+1)\cdot6(2x+1)=72(x+1)(2x+1)$. Tetapi produk sementara ialah $12Q$, sehingga bagi dengan **12**, bukan dengan 72. Hasil $6(x+1)(2x+1)$. Jika membuang semua angka luar, faktor 6 hilang. Lebih mudah keluarkan 6 sebelum metode ini.

Dua perbaikan pembacaan sumber: contoh 6.40 hlm. 389 menyebut koefisien konstan dengan huruf $b$ walaupun seharusnya $c$ menurut ekspresi/rumus $ac$. Contoh 6.42 hlm. 390 dalam langkah terakhir menyebut pengali 9 dan 4, padahal dari kurung yang benar terlihat 9 dan 2, produk 18. Edisi PDF diperiksa visual; identitas $aQ$ membuktikan perbaikan ini. Kita tidak menyalin kekeliruan tipografi.

## 7. Batas kelas koefisien: kegagalan integer bukan kegagalan semua kelas

Untuk kuadrat satu peubah integer, jika suatu faktorisasi linear rasional ada, maka ada pula faktorisasi linear integer (boleh menyertakan pengali integer). Ini dapat dibuktikan tanpa memperkenalkan teori lanjut. Misalkan akar rasional $u/v$ dalam bentuk sederhana, $v>0$, $u\ne0$. Dari

```math
a u^2+buv+cv^2=0
```

kita memperoleh $v\mid au^2$ dan $u\mid cv^2$; karena FPB $u,v=1$, $v\mid a$ dan $u\mid c$. Tulis $a=vA,c=-uC$. Substitusi menjadi $uv(Au+b-Cv)=0$, sehingga $b=Cv-Au$. Jadi

```math
aX^2+bX+c=(vX-u)(AX+C).
```

Jika $u=0$, $c=0$ dan ekstraksi monomial langsung berlaku. Setiap faktor linear rasional mempunyai akar rasional; maka pembuktian di atas menunjukkan bahwa tidak adanya pasangan AC integer berarti tidak ada faktor linear rasional. Jangan menyimpulkan hal yang sama untuk koefisien real.

Contoh $3x^2+2x-2$: produk AC -6, jumlah yang mungkin dari pasangan integer bertanda adalah ±5 dan ±1, bukan 2, maka tidak ada faktor linear rasional. Dalam real,

```math
3x^2+2x-2=\frac{(3x+1)^2-7}{3}=\frac{(3x+1+\sqrt7)(3x+1-\sqrt7)}3.
```

Contoh $5x^2+3x+7$ yang gagal tadi juga tidak mempunyai faktor linear real sebab $20Q=(10x+3)^2+131>0$. Dengan sifat derajat hasil kali, dua faktor real nonkonstan dari kuadrat harus linear dan salah satunya mempunyai akar real, suatu kontradiksi. Kita membuktikan hal ini dengan kelengkapan kuadrat, tidak hanya dengan kegagalan enumerasi.

## 8. Banyak peubah, pangkat tinggi dan bentuk di luar pola

Jika $X=x$, $Y=y$, faktorkan $15x^2-19xy+6y^2$. Produk AC 90, pasangan -9 dan -10 berjumlah -19. Gunakan collect–discard:

```math
\frac{(15x-9y)(15x-10y)}{15}
=\frac{3(5x-3y)\cdot5(3x-2y)}{15}
=(5x-3y)(3x-2y).
```

Perhatikan bahwa konstanta relatif $c=6$ mengalikan $Y^2$, bukan menggantikan seluruh suku terakhir dengan angka 6 saja. Untuk pangkat tinggi, $28a^6+23a^3b^2-15b^4$ dapat dipandang dengan $X=a^3,Y=b^2$. Cari $ac=-420$, pasangan $35,-12$ berjumlah 23. Maka metode AC memberi $(7a^3-3b^2)(4a^3+5b^2)$; cek silang $35a^3b^2-12a^3b^2=23a^3b^2$.

Dengan GCF bertanda, $-24m^2n^4+22mn^5+10n^6=-2n^4(12m^2-11mn-5n^2)=-2n^4(3m+n)(4m-5n)$. Cek silang -15+4=-11. Pangkat luar masih dibutuhkan.

Tidak setiap tiga suku yang tampak mempunyai bentuk $aX^2+bXY+cY^2$ dengan $X,Y$ monomial dan koefisien scalar. Jika ujung dibaca sebagai $X=p^2q^2$ dan $Y=r$, maka tengah seharusnya sebanding dengan $p^2q^2r$. Pada

```math
18p^4q^4-6p^2q^2-12r^2=6(3p^4q^4-p^2q^2-2r^2)
```

tengah tidak mengandung $r$. Jadi pola homogen AC yang dipilih tidak cocok. Serupa, pada $30a^2b^2+6abc^3-42a^2c^6$, GCF $6a$ memberi $5ab^2+bc^3-7ac^6$. Sebelum mengeluarkan GCF, calon ujung $X=ab,Y=ac^3$ memerlukan tengah $a^2bc^3$, tetapi tengah nyata hanya $abc^3$. Kita boleh terus mengkaji sebagai polinomial dengan koefisien bergantung peubah, namun metode pasangan angka bab ini tidak memberikan keputusan lengkap.

Sumber latihan 6.380 dan 6.382 hlm. 393 mempunyai ketidakcocokan faktor pola serupa sebagaimana terlihat pada gambar (bukan sekadar kesalahan ekstraksi teks); bentuk dicatat apa adanya tanpa mengganti peubah atau pangkat agar jawaban cocok. Ekstraksi GCF, ketiadaan koefisien scalar yang cocok dan batas metode adalah hasil sah. Tidak perlu menyebut sumber salah jika soal “faktorkan jika mungkin” justru mencakup kasus seperti ini.

## 9. Empat konteks model: faktorkan trinomial tanpa menyamakan faktor dengan solusi

Sumber §6.8 mengaitkan empat trinomial dengan masalah terapan, tetapi meminta **faktorisasi saja**. Kita gunakan empat konteks sendiri agar struktur matematis dipahami. Tahap ini belum menyatakan nilai fisik akhir; untuk itu perlu menyelesaikan persamaan, memeriksa domain, dan menguji model.

### Perjalanan melawan arus dan searah arus

Sebuah perahu bergerak dengan kecepatan sendiri $v$ km/jam, arus 2 km/jam, jarak 21 km tiap arah dan waktu total 10 jam. Asumsi: arus dan gerak relatif konstan; $v>2$ agar kedua arah mungkin. Model
$\frac{21}{v+2}+\frac{21}{v-2}=10.$
Karena penyebut nonnol pada domain itu, kalikan dengan $(v+2)(v-2)$:
$42v=10(v^2-4),\qquad 2(5v^2-21v-20)=0.$
Trinomial sisa mempunyai $ac=-100$; pasangan $-25,4$ berjumlah -21. Faktornya $2(v-5)(5v+4)$. Fokus pada faktor, bukan memilih akar fisik.

### Persegi panjang

Lebar $w>0$ cm, panjang 8 cm lebih panjang daripada lebar, luas 105 cm². $w(w+8)=105$ menjadi $w^2+8w-105=(w+15)(w-7)$. Persamaan faktor sama dengan nol masih harus diperiksa dalam domain $w>0$.

### Dua persegi dengan pusat sama

Persegi interior memiliki sisi 10 cm. Persegi eksterior mempunyai luas 324 cm², pusat dan orientasi sama. Jika $d\ge0$ adalah lebar celah per sisi, sisi luar ialah $10+2d$. Jadi bentuk nol $(10+2d)^2-324=4(d^2+10d-56)=4(d+14)(d-4)$.

Mengapa ada 2? Tambahan terjadi pada **kedua sisi** garis lebar. R2 latihan 6.371 mengaitkan trinomial dengan jarak tepi; persamaan yang dicetak sesuai jika peubah adalah selisih panjang sisi, yaitu dua kali jarak tepi per sisi, bukan jarak itu sendiri.

Kita pisahkan definisi peubah agar model konsisten; jangan menuduh hasil faktorisasi trinomialnya salah, karena faktornya dapat diverifikasi terlepas dari narasi.

### Kotak tanpa tutup

Lebar dasar $w>0$ cm; panjangnya dua kali lebar, tinggi 3 cm. Biaya dasar 3 satuan uang/cm²; biaya sisi 2 satuan uang/cm²; total 96 satuan uang. Dasar berluas $2w^2$, total empat sisi $2(3)(2w)+2(3)(w)=18w$. Tidak ada tutup. Biaya $6w^2+36w=96$ sehingga $6(w^2+6w-16)=6(w+8)(w-2)=0$.

**Epistemologi model:** luas dan waktu ditentukan oleh definisi/model yang dinyatakan. Mengalikan penyebut membutuhkan domain yang sah. Faktorisasi hanya mengubah bentuk ekspresi; memilih akar dan memeriksa ukuran nyata adalah langkah berikutnya yang berbeda.

## 10. Lima review lintas materi

1. Hukum pangkat: $(p^4q^7)^3=p^{12}q^{21}$.
2. Perkalian polinomial: $x^3(x-5)(x+7)=x^3(x^2+2x-35)=x^5+2x^4-35x^3$.
3. Kuadrat binomial: $(7a-4b)^2=49a^2-56ab+16b^2$.
4. Persamaan linear: $7(2x-3)-5(x+4)=0$. Distribusi: $14x-21-5x-20=0$, $9x=41$, $x=41/9$. Cek substitusi kedua kontribusi seimbang.
5. Faktor monik setelah GCF: $y^6-11y^5+24y^4=y^4(y^2-11y+24)=y^4(y-3)(y-8)$.

Semuanya kembali pada hukum yang sama: distribusi, pangkat, keterbagian, kelas koefisien, dan pengecekan balik. Tidak ada satu mantra yang menggantikan semua syarat.

## 11. Latihan bertingkat

Kerjakan dengan menggunakan GCF dan menjaga tanda. Nomor 1–40 melatih percobaan terarah atau collect–discard; 41–72 GCF bertanda, variasi multipeubah, pangkat tinggi dan substitusi, sebagian menggunakan kedua metode; 73–83 menguji kegagalan pasangan; 84–107 adalah bukti, kasus batas, bentuk nonhomogen, konteks model dan review.

Pada collect–discard tulis eksplisit pembagian produk sementara oleh a. Pada percobaan, periksa kedua penempatan dan jangan mengandalkan kecocokan ujung saja. Latihan model meminta faktorisasi, bukan memilih akar fisik.

1. Faktorkan dengan percobaan terarah: $6 x^{2} + 31 x + 35$.
2. Faktorkan dengan percobaan terarah: $12 y^{2} + 29 y + 14$.
3. Faktorkan dengan percobaan terarah: $15 a^{2} + 46 a + 16$.
4. Faktorkan dengan percobaan terarah: $28 b^{2} + 41 b + 15$.
5. Faktorkan dengan percobaan terarah: $14 p^{2} + 71 p + 36$.
6. Faktorkan dengan percobaan terarah: $40 q^{2} + 71 q + 21$.
7. Faktorkan dengan percobaan terarah: $36 m^{2} + 53 m + 10$.
8. Faktorkan dengan percobaan terarah: $22 n^{2} + 61 n + 15$.
9. Faktorkan dengan percobaan terarah: $10 u^{2} - 41 u + 21$.
10. Faktorkan dengan percobaan terarah: $12 v^{2} - 23 v + 10$.
11. Faktorkan dengan percobaan terarah: $21 x^{2} - 41 x + 10$.
12. Faktorkan dengan percobaan terarah: $24 y^{2} - 37 y + 14$.
13. Faktorkan dengan percobaan terarah: $45 a^{2} - 83 a + 28$.
14. Faktorkan dengan percobaan terarah: $30 b^{2} - 73 b + 40$.
15. Faktorkan dengan percobaan terarah: $33 p^{2} - 83 p + 14$.
16. Faktorkan dengan percobaan terarah: $84 q^{2} - 71 q + 15$.
17. Faktorkan dengan percobaan terarah: $15 m^{2} + 29 m - 14$.
18. Faktorkan dengan percobaan terarah: $12 n^{2} - 19 n - 18$.
19. Faktorkan dengan percobaan terarah: $14 u^{2} + 71 u - 33$.
20. Faktorkan dengan percobaan terarah: $30 v^{2} + 13 v - 77$.
21. Faktorkan dengan percobaan terarah: $24 x^{2} - 41 x - 35$.
22. Faktorkan dengan percobaan terarah: $28 y^{2} + 3 y - 40$.
23. Faktorkan dengan percobaan terarah: $18 a^{2} - 53 a - 35$.
24. Faktorkan dengan percobaan terarah: $33 b^{2} + 43 b - 20$.
25. Faktorkan dengan collect–discard (pembagian tepat dengan a): $10 p^{2} - 31 p - 63$.
26. Faktorkan dengan collect–discard (pembagian tepat dengan a): $28 q^{2} - 17 q - 3$.
27. Faktorkan dengan collect–discard (pembagian tepat dengan a): $45 m^{2} - 17 m - 14$.
28. Faktorkan dengan collect–discard (pembagian tepat dengan a): $40 n^{2} - 73 n - 33$.
29. Faktorkan dengan collect–discard (pembagian tepat dengan a): $14 u^{2} + 11 u - 15$.
30. Faktorkan dengan collect–discard (pembagian tepat dengan a): $33 v^{2} - 43 v - 20$.
31. Faktorkan dengan collect–discard (pembagian tepat dengan a): $20 x^{2} + 17 x - 63$.
32. Faktorkan dengan collect–discard (pembagian tepat dengan a): $42 y^{2} + 59 y - 33$.
33. Faktorkan dengan collect–discard (pembagian tepat dengan a): $4 a^{2} - 25$.
34. Faktorkan dengan collect–discard (pembagian tepat dengan a): $9 b^{2} + 42 b + 49$.
35. Faktorkan dengan collect–discard (pembagian tepat dengan a): $25 p^{2} - 30 p + 9$.
36. Faktorkan dengan collect–discard (pembagian tepat dengan a): $q^{2} + 19 q + 78$.
37. Faktorkan dengan collect–discard (pembagian tepat dengan a): $2 m^{2} - 5 m - 63$.
38. Faktorkan dengan collect–discard (pembagian tepat dengan a): $3 n^{2} + n - 24$.
39. Faktorkan dengan collect–discard (pembagian tepat dengan a): $5 u^{2} - 27 u + 28$.
40. Faktorkan dengan collect–discard (pembagian tepat dengan a): $2 v^{2} - v - 55$.
41. Faktorkan dengan kedua metode: $60 x^{2} - 65 x - 70$.
42. Faktorkan dengan collect–discard (pembagian tepat dengan a): $70 y^{2} - 371 y + 252$.
43. Faktorkan dengan collect–discard (pembagian tepat dengan a): $- 36 a^{2} + 39 a + 105$.
44. Faktorkan dengan kedua metode: $- 84 b^{2} - 186 b + 60$.
45. Faktorkan dengan collect–discard (pembagian tepat dengan a): $120 x^{3} - 8 x^{2} - 224 x$.
46. Faktorkan dengan collect–discard (pembagian tepat dengan a): $42 y^{5} - 171 y^{4} + 84 y^{3}$.
47. Faktorkan dengan kedua metode: $- 70 a^{4} - 7 a^{3} + 168 a^{2}$.
48. Faktorkan dengan collect–discard (pembagian tepat dengan a): $308 m n^{2} p^{2} - 253 m n^{2} p - 165 m n^{2}$.
49. Faktorkan dengan collect–discard (pembagian tepat dengan a): $60 n^{2} p^{2} q + 44 n p^{2} q - 56 p^{2} q$.
50. Faktorkan dengan kedua metode: $- 120 a^{2} x^{3} y + 265 a x^{3} y + 35 x^{3} y$.
51. Faktorkan dengan collect–discard (pembagian tepat dengan a): $14 x^{2} + 29 x y - 15 y^{2}$.
52. Faktorkan dengan collect–discard (pembagian tepat dengan a): $15 a^{2} - 31 a b + 14 b^{2}$.
53. Faktorkan dengan kedua metode: $28 p^{2} + 47 p q + 15 q^{2}$.
54. Faktorkan dengan collect–discard (pembagian tepat dengan a): $20 m^{2} - 21 m n - 54 n^{2}$.
55. Faktorkan dengan collect–discard (pembagian tepat dengan a): $63 u^{2} - 22 u v - 8 v^{2}$.
56. Faktorkan dengan kedua metode: $24 w^{2} - 71 w z + 35 z^{2}$.
57. Faktorkan dengan collect–discard (pembagian tepat dengan a): $72 x^{4} y - 42 x^{3} y^{2} - 60 x^{2} y^{3}$.
58. Faktorkan dengan collect–discard (pembagian tepat dengan a): $- 70 a^{5} b - 135 a^{4} b^{2} + 100 a^{3} b^{3}$.
59. Faktorkan dengan kedua metode: $21 x^{4} + 29 x^{2} y^{3} - 10 y^{6}$.
60. Faktorkan dengan collect–discard (pembagian tepat dengan a): $35 a^{6} + 11 a^{3} b^{2} - 72 b^{4}$.
61. Faktorkan dengan collect–discard (pembagian tepat dengan a): $30 m^{6} p^{2} q - 123 m^{3} n p^{2} q + 63 n^{2} p^{2} q$.
62. Faktorkan dengan kedua metode: $- 144 u^{4} x^{3} - 220 u^{2} v^{3} x^{3} + 56 v^{6} x^{3}$.
63. Faktorkan dengan collect–discard (pembagian tepat dengan a): $462 m x^{8} - 510 m x^{4} y^{5} - 108 m y^{10}$.
64. Faktorkan dengan collect–discard (pembagian tepat dengan a): $40 a^{4} b^{2} + 31 a^{2} b c^{3} d^{2} - 33 c^{6} d^{4}$.
65. Faktorkan dengan kedua metode: $210 a^{4} b - 438 a^{3} b^{2} + 216 a^{2} b^{3}$.
66. Faktorkan dengan collect–discard (pembagian tepat dengan a): $15 x^{2} + 30 x y - x + 15 y^{2} - y - 28$.
67. Faktorkan dengan collect–discard (pembagian tepat dengan a): $14 u^{2} + 28 u v + 29 u w + 14 v^{2} + 29 v w - 15 w^{2}$.
68. Faktorkan dengan kedua metode: $105 w^{2} z^{2} - 203 w z^{3} - 98 z^{4}$.
69. Faktorkan dengan collect–discard (pembagian tepat dengan a): $- 252 p^{3} q^{2} - 585 p^{3} q + 297 p^{3}$.
70. Faktorkan dengan collect–discard (pembagian tepat dengan a): $36 t^{4} + 126 t^{3} + 80 t^{2}$.
71. Faktorkan dengan kedua metode: $49 a^{2} - 56 a b + 16 b^{2}$.
72. Faktorkan dengan collect–discard (pembagian tepat dengan a): $25 x^{2} - 4 y^{2}$.
73. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $5 x^{2} + 7 x + 11$.
74. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $7 y^{2} - 8 y + 2$.
75. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $13 a^{2} + 11 a + 3$.
76. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $16 b^{2} - 7 b + 5$.
77. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $17 n^{2} + 2 n - 3$.
78. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $5 p^{2} + 6 p q + 3 q^{2}$.
79. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $11 a^{2} - 8 a b + 7 b^{2}$.
80. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $21 x^{4} + 35 x^{3} + 49 x^{2}$.
81. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $- 20 u^{3} v^{2} + 12 u^{3} v - 44 u^{3}$.
82. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $42 m p^{4} + 54 m p^{2} q - 24 m q^{2}$.
83. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $19 x^{2} + 5 y^{2}$.
84. Sebutkan tiga kondisi koefisien agar $(px+q)(rx+s)=ax^2+bx+c$.
85. Untuk $18x^2+21x+5$ coba penempatan $(3x+1)(6x+5)$ dan $(3x+5)(6x+1)$. Mana yang benar?
86. Daftar seluruh pasangan awal positif untuk koefisien utama 36, tanpa urutan terbalik.
87. Temukan faktor $13x^2-29x+6$. Apakah pilihan pasangan awal ekstrem diperlukan?
88. Untuk $14x^2-6x$, apakah perlu mencari pembagi nol?
89. Faktorkan $45a^2b^2-80a^2c^2$ menggunakan GCF dan pola khusus.
90. Gunakan collect–discard tanpa mengeluarkan GCF terlebih dahulu pada $18x^2+30x+12$; tunjukkan pengali yang tidak boleh dibuang.
91. Untuk $48x^2+2x-35$, cari pasangan AC dan kelompokkan.
92. Tunjukkan bahwa $4x^2-3x-2$ tidak mempunyai faktor integer linear, tetapi mempunyai faktor real.
93. Apakah $11u^2+2u+9$ dapat mempunyai faktor real linear?
94. Tentukan GCF dan alasan pola homogen AC biasa tidak cocok untuk $24p^4q^4+8p^2q^2-16r^2$.
95. Tentukan GCF dan periksa pola calon ujung $X=ab,Y=ac^2$ dalam $14a^2b^2-4abc^2-12a^2c^4$.
96. Perahu berarus 2 km/jam, jarak 12 km tiap arah dan total waktu 6 jam. Bentuk polinomial lalu faktorkan dalam real, tanpa memilih akar fisik.
97. Perahu berarus 1 km/jam, jarak 15 km tiap arah dan waktu total 8 jam. Faktorkan bentuk hasil pembersihan penyebut.
98. Lebar persegi panjang $x$, panjang $x+9$, luas 90. Bentuk dan faktorkan trinomial.
99. Persegi dalam bersisi 14 cm, luar luas 484 cm², pusat dan orientasi sama. Dengan celah per sisi $h$, faktorkan bentuk nol.
100. Kotak tanpa tutup: dasar $w$ kali $3w$, tinggi 2 cm, biaya dasar 4 per cm², biaya sisi 3 per cm², anggaran 144. Faktorkan bentuk biaya dikurangi anggaran.
101. Review: sederhanakan $(7a^3b^2)^4$.
102. Review: temukan hasil kali $y^2(y-7)(y+2)$.
103. Review: kembangkan $(9m-2n)^2$.
104. Review: selesaikan $6(3x-1)-5(x+4)=0$.
105. Review: faktorkan $x^7-13x^6+40x^5$.
106. Faktorkan $6x^2+5x-6$ dengan menulis produk sementara, nilai pengali a dan ekspansi balik.
107. Faktorkan $\frac{5}{6}x^2+\frac{7}{12}x-\frac14$ dengan membersihkan penyebut dahulu.

## 12. Pembahasan latihan

Urutan faktor dapat bertukar; ekspansi harus sama. Dalam jawaban, $Q$ adalah polinomial sisa setelah GCF luar dikeluarkan (atau polinomial asli bila GCF 1). Pada collect–discard produk sementara sama dengan $aQ$, bukan $Q$, dan GCF awal tidak termasuk pengali berlebih yang boleh dilepas. Bila bentuk sisa monik, metode umum masih sah dan kembali menjadi pasangan jumlah/produk biasa.

1. Gunakan $X=x,Y=1$; $(a,b,c)=(6,31,35)$. Produk ujung: $2\cdot 3=6$ dan $(7)(5)=35$. Penempatan silang $(2)(5)+(7)(3)=31$. Hasil $\left(2 x + 7\right)\left(3 x + 5\right)$.
2. Gunakan $X=y,Y=1$; $(a,b,c)=(12,29,14)$. Produk ujung: $3\cdot 4=12$ dan $(2)(7)=14$. Penempatan silang $(3)(7)+(2)(4)=29$. Hasil $\left(3 y + 2\right)\left(4 y + 7\right)$.
3. Gunakan $X=a,Y=1$; $(a,b,c)=(15,46,16)$. Produk ujung: $3\cdot 5=15$ dan $(8)(2)=16$. Penempatan silang $(3)(2)+(8)(5)=46$. Hasil $\left(3 a + 8\right)\left(5 a + 2\right)$.
4. Gunakan $X=b,Y=1$; $(a,b,c)=(28,41,15)$. Produk ujung: $4\cdot 7=28$ dan $(3)(5)=15$. Penempatan silang $(4)(5)+(3)(7)=41$. Hasil $\left(4 b + 3\right)\left(7 b + 5\right)$.
5. Gunakan $X=p,Y=1$; $(a,b,c)=(14,71,36)$. Produk ujung: $2\cdot 7=14$ dan $(9)(4)=36$. Penempatan silang $(2)(4)+(9)(7)=71$. Hasil $\left(2 p + 9\right)\left(7 p + 4\right)$.
6. Gunakan $X=q,Y=1$; $(a,b,c)=(40,71,21)$. Produk ujung: $5\cdot 8=40$ dan $(7)(3)=21$. Penempatan silang $(5)(3)+(7)(8)=71$. Hasil $\left(5 q + 7\right)\left(8 q + 3\right)$.
7. Gunakan $X=m,Y=1$; $(a,b,c)=(36,53,10)$. Produk ujung: $4\cdot 9=36$ dan $(5)(2)=10$. Penempatan silang $(4)(2)+(5)(9)=53$. Hasil $\left(4 m + 5\right)\left(9 m + 2\right)$.
8. Gunakan $X=n,Y=1$; $(a,b,c)=(22,61,15)$. Produk ujung: $2\cdot 11=22$ dan $(5)(3)=15$. Penempatan silang $(2)(3)+(5)(11)=61$. Hasil $\left(2 n + 5\right)\left(11 n + 3\right)$.
9. Gunakan $X=u,Y=1$; $(a,b,c)=(10,-41,21)$. Produk ujung: $2\cdot 5=10$ dan $(-7)(-3)=21$. Penempatan silang $(2)(-3)+(-7)(5)=-41$. Hasil $\left(2 u - 7\right)\left(5 u - 3\right)$.
10. Gunakan $X=v,Y=1$; $(a,b,c)=(12,-23,10)$. Produk ujung: $3\cdot 4=12$ dan $(-2)(-5)=10$. Penempatan silang $(3)(-5)+(-2)(4)=-23$. Hasil $\left(3 v - 2\right)\left(4 v - 5\right)$.
11. Gunakan $X=x,Y=1$; $(a,b,c)=(21,-41,10)$. Produk ujung: $3\cdot 7=21$ dan $(-5)(-2)=10$. Penempatan silang $(3)(-2)+(-5)(7)=-41$. Hasil $\left(3 x - 5\right)\left(7 x - 2\right)$.
12. Gunakan $X=y,Y=1$; $(a,b,c)=(24,-37,14)$. Produk ujung: $3\cdot 8=24$ dan $(-2)(-7)=14$. Penempatan silang $(3)(-7)+(-2)(8)=-37$. Hasil $\left(3 y - 2\right)\left(8 y - 7\right)$.
13. Gunakan $X=a,Y=1$; $(a,b,c)=(45,-83,28)$. Produk ujung: $5\cdot 9=45$ dan $(-7)(-4)=28$. Penempatan silang $(5)(-4)+(-7)(9)=-83$. Hasil $\left(5 a - 7\right)\left(9 a - 4\right)$.
14. Gunakan $X=b,Y=1$; $(a,b,c)=(30,-73,40)$. Produk ujung: $5\cdot 6=30$ dan $(-8)(-5)=40$. Penempatan silang $(5)(-5)+(-8)(6)=-73$. Hasil $\left(5 b - 8\right)\left(6 b - 5\right)$.
15. Gunakan $X=p,Y=1$; $(a,b,c)=(33,-83,14)$. Produk ujung: $3\cdot 11=33$ dan $(-7)(-2)=14$. Penempatan silang $(3)(-2)+(-7)(11)=-83$. Hasil $\left(3 p - 7\right)\left(11 p - 2\right)$.
16. Gunakan $X=q,Y=1$; $(a,b,c)=(84,-71,15)$. Produk ujung: $7\cdot 12=84$ dan $(-3)(-5)=15$. Penempatan silang $(7)(-5)+(-3)(12)=-71$. Hasil $\left(7 q - 3\right)\left(12 q - 5\right)$.
17. Gunakan $X=m,Y=1$; $(a,b,c)=(15,29,-14)$. Produk ujung: $3\cdot 5=15$ dan $(7)(-2)=-14$. Penempatan silang $(3)(-2)+(7)(5)=29$. Hasil $\left(3 m + 7\right)\left(5 m - 2\right)$.
18. Gunakan $X=n,Y=1$; $(a,b,c)=(12,-19,-18)$. Produk ujung: $3\cdot 4=12$ dan $(2)(-9)=-18$. Penempatan silang $(3)(-9)+(2)(4)=-19$. Hasil $\left(3 n + 2\right)\left(4 n - 9\right)$.
19. Gunakan $X=u,Y=1$; $(a,b,c)=(14,71,-33)$. Produk ujung: $2\cdot 7=14$ dan $(11)(-3)=-33$. Penempatan silang $(2)(-3)+(11)(7)=71$. Hasil $\left(2 u + 11\right)\left(7 u - 3\right)$.
20. Gunakan $X=v,Y=1$; $(a,b,c)=(30,13,-77)$. Produk ujung: $5\cdot 6=30$ dan $(-7)(11)=-77$. Penempatan silang $(5)(11)+(-7)(6)=13$. Hasil $\left(5 v - 7\right)\left(6 v + 11\right)$.
21. Gunakan $X=x,Y=1$; $(a,b,c)=(24,-41,-35)$. Produk ujung: $3\cdot 8=24$ dan $(-7)(5)=-35$. Penempatan silang $(3)(5)+(-7)(8)=-41$. Hasil $\left(3 x - 7\right)\left(8 x + 5\right)$.
22. Gunakan $X=y,Y=1$; $(a,b,c)=(28,3,-40)$. Produk ujung: $4\cdot 7=28$ dan $(5)(-8)=-40$. Penempatan silang $(4)(-8)+(5)(7)=3$. Hasil $\left(4 y + 5\right)\left(7 y - 8\right)$.
23. Gunakan $X=a,Y=1$; $(a,b,c)=(18,-53,-35)$. Produk ujung: $2\cdot 9=18$ dan $(-7)(5)=-35$. Penempatan silang $(2)(5)+(-7)(9)=-53$. Hasil $\left(2 a - 7\right)\left(9 a + 5\right)$.
24. Gunakan $X=b,Y=1$; $(a,b,c)=(33,43,-20)$. Produk ujung: $3\cdot 11=33$ dan $(5)(-4)=-20$. Penempatan silang $(3)(-4)+(5)(11)=43$. Hasil $\left(3 b + 5\right)\left(11 b - 4\right)$.
25. Gunakan $X=p,Y=1$; $(a,b,c)=(10,-31,-63)$. $ac=-630$, pasangan $(-45,14)$ berjumlah -31. Produk sementara $(10 p - 45)(10 p + 14)=10Q$. FPB kelompok 5 dan 2 mempunyai produk 10. Bagi produk sementara dengan 10, sehingga hasil akhir $\left(2 p - 9\right)\left(5 p + 7\right)$.
26. Gunakan $X=q,Y=1$; $(a,b,c)=(28,-17,-3)$. $ac=-84$, pasangan $(-21,4)$ berjumlah -17. Produk sementara $(28 q - 21)(28 q + 4)=28Q$. FPB kelompok 7 dan 4 mempunyai produk 28. Bagi produk sementara dengan 28, sehingga hasil akhir $\left(4 q - 3\right)\left(7 q + 1\right)$.
27. Gunakan $X=m,Y=1$; $(a,b,c)=(45,-17,-14)$. $ac=-630$, pasangan $(-35,18)$ berjumlah -17. Produk sementara $(45 m - 35)(45 m + 18)=45Q$. FPB kelompok 5 dan 9 mempunyai produk 45. Bagi produk sementara dengan 45, sehingga hasil akhir $\left(9 m - 7\right)\left(5 m + 2\right)$.
28. Gunakan $X=n,Y=1$; $(a,b,c)=(40,-73,-33)$. $ac=-1320$, pasangan $(-88,15)$ berjumlah -73. Produk sementara $(40 n - 88)(40 n + 15)=40Q$. FPB kelompok 8 dan 5 mempunyai produk 40. Bagi produk sementara dengan 40, sehingga hasil akhir $\left(5 n - 11\right)\left(8 n + 3\right)$.
29. Gunakan $X=u,Y=1$; $(a,b,c)=(14,11,-15)$. $ac=-210$, pasangan $(-10,21)$ berjumlah 11. Produk sementara $(14 u - 10)(14 u + 21)=14Q$. FPB kelompok 2 dan 7 mempunyai produk 14. Bagi produk sementara dengan 14, sehingga hasil akhir $\left(7 u - 5\right)\left(2 u + 3\right)$.
30. Gunakan $X=v,Y=1$; $(a,b,c)=(33,-43,-20)$. $ac=-660$, pasangan $(-55,12)$ berjumlah -43. Produk sementara $(33 v - 55)(33 v + 12)=33Q$. FPB kelompok 11 dan 3 mempunyai produk 33. Bagi produk sementara dengan 33, sehingga hasil akhir $\left(3 v - 5\right)\left(11 v + 4\right)$.
31. Gunakan $X=x,Y=1$; $(a,b,c)=(20,17,-63)$. $ac=-1260$, pasangan $(-28,45)$ berjumlah 17. Produk sementara $(20 x - 28)(20 x + 45)=20Q$. FPB kelompok 4 dan 5 mempunyai produk 20. Bagi produk sementara dengan 20, sehingga hasil akhir $\left(5 x - 7\right)\left(4 x + 9\right)$.
32. Gunakan $X=y,Y=1$; $(a,b,c)=(42,59,-33)$. $ac=-1386$, pasangan $(-18,77)$ berjumlah 59. Produk sementara $(42 y - 18)(42 y + 77)=42Q$. FPB kelompok 6 dan 7 mempunyai produk 42. Bagi produk sementara dengan 42, sehingga hasil akhir $\left(7 y - 3\right)\left(6 y + 11\right)$.
33. Gunakan $X=a,Y=1$; $(a,b,c)=(4,0,-25)$. $ac=-100$, pasangan $(-10,10)$ berjumlah 0. Produk sementara $(4 a - 10)(4 a + 10)=4Q$. FPB kelompok 2 dan 2 mempunyai produk 4. Bagi produk sementara dengan 4, sehingga hasil akhir $\left(2 a - 5\right)\left(2 a + 5\right)$.
34. Gunakan $X=b,Y=1$; $(a,b,c)=(9,42,49)$. $ac=441$, pasangan $(21,21)$ berjumlah 42. Produk sementara $(9 b + 21)(9 b + 21)=9Q$. FPB kelompok 3 dan 3 mempunyai produk 9. Bagi produk sementara dengan 9, sehingga hasil akhir $\left(3 b + 7\right)\left(3 b + 7\right)$.
35. Gunakan $X=p,Y=1$; $(a,b,c)=(25,-30,9)$. $ac=225$, pasangan $(-15,-15)$ berjumlah -30. Produk sementara $(25 p - 15)(25 p - 15)=25Q$. FPB kelompok 5 dan 5 mempunyai produk 25. Bagi produk sementara dengan 25, sehingga hasil akhir $\left(5 p - 3\right)\left(5 p - 3\right)$.
36. Gunakan $X=q,Y=1$; $(a,b,c)=(1,19,78)$. $ac=78$, pasangan $(6,13)$ berjumlah 19. Produk sementara $(q + 6)(q + 13)=1Q$. FPB kelompok 1 dan 1 mempunyai produk 1. Bagi produk sementara dengan 1, sehingga hasil akhir $\left(q + 6\right)\left(q + 13\right)$.
37. Gunakan $X=m,Y=1$; $(a,b,c)=(2,-5,-63)$. $ac=-126$, pasangan $(-14,9)$ berjumlah -5. Produk sementara $(2 m - 14)(2 m + 9)=2Q$. FPB kelompok 2 dan 1 mempunyai produk 2. Bagi produk sementara dengan 2, sehingga hasil akhir $\left(m - 7\right)\left(2 m + 9\right)$.
38. Gunakan $X=n,Y=1$; $(a,b,c)=(3,1,-24)$. $ac=-72$, pasangan $(-8,9)$ berjumlah 1. Produk sementara $(3 n - 8)(3 n + 9)=3Q$. FPB kelompok 1 dan 3 mempunyai produk 3. Bagi produk sementara dengan 3, sehingga hasil akhir $\left(3 n - 8\right)\left(n + 3\right)$.
39. Gunakan $X=u,Y=1$; $(a,b,c)=(5,-27,28)$. $ac=140$, pasangan $(-20,-7)$ berjumlah -27. Produk sementara $(5 u - 20)(5 u - 7)=5Q$. FPB kelompok 5 dan 1 mempunyai produk 5. Bagi produk sementara dengan 5, sehingga hasil akhir $\left(u - 4\right)\left(5 u - 7\right)$.
40. Gunakan $X=v,Y=1$; $(a,b,c)=(2,-1,-55)$. $ac=-110$, pasangan $(-11,10)$ berjumlah -1. Produk sementara $(2 v - 11)(2 v + 10)=2Q$. FPB kelompok 1 dan 2 mempunyai produk 2. Bagi produk sementara dengan 2, sehingga hasil akhir $\left(2 v - 11\right)\left(v + 5\right)$.
41. GCF bertanda $D=5$; sisa $12 x^{2} - 13 x - 14$. Gunakan $X=x,Y=1$; $(a,b,c)=(12,-13,-14)$. Produk ujung: $3\cdot 4=12$ dan $(2)(-7)=-14$. Penempatan silang $(3)(-7)+(2)(4)=-13$. Hasil $5\left(3 x + 2\right)\left(4 x - 7\right)$. $ac=-168$, pasangan $(-21,8)$ berjumlah -13. Produk sementara $(12 x - 21)(12 x + 8)=12Q$. FPB kelompok 3 dan 4 mempunyai produk 12. Bagi produk sementara dengan 12, sehingga hasil akhir $5\left(4 x - 7\right)\left(3 x + 2\right)$.
42. GCF bertanda $D=7$; sisa $10 y^{2} - 53 y + 36$. Gunakan $X=y,Y=1$; $(a,b,c)=(10,-53,36)$. $ac=360$, pasangan $(-45,-8)$ berjumlah -53. Produk sementara $(10 y - 45)(10 y - 8)=10Q$. FPB kelompok 5 dan 2 mempunyai produk 10. Bagi produk sementara dengan 10, sehingga hasil akhir $7\left(2 y - 9\right)\left(5 y - 4\right)$.
43. GCF bertanda $D=-3$; sisa $12 a^{2} - 13 a - 35$. Gunakan $X=a,Y=1$; $(a,b,c)=(12,-13,-35)$. $ac=-420$, pasangan $(-28,15)$ berjumlah -13. Produk sementara $(12 a - 28)(12 a + 15)=12Q$. FPB kelompok 4 dan 3 mempunyai produk 12. Bagi produk sementara dengan 12, sehingga hasil akhir $-3\left(3 a - 7\right)\left(4 a + 5\right)$.
44. GCF bertanda $D=-6$; sisa $14 b^{2} + 31 b - 10$. Gunakan $X=b,Y=1$; $(a,b,c)=(14,31,-10)$. Produk ujung: $2\cdot 7=14$ dan $(5)(-2)=-10$. Penempatan silang $(2)(-2)+(5)(7)=31$. Hasil $-6\left(2 b + 5\right)\left(7 b - 2\right)$. $ac=-140$, pasangan $(-4,35)$ berjumlah 31. Produk sementara $(14 b - 4)(14 b + 35)=14Q$. FPB kelompok 2 dan 7 mempunyai produk 14. Bagi produk sementara dengan 14, sehingga hasil akhir $-6\left(7 b - 2\right)\left(2 b + 5\right)$.
45. GCF bertanda $D=8 x$; sisa $15 x^{2} - x - 28$. Gunakan $X=x,Y=1$; $(a,b,c)=(15,-1,-28)$. $ac=-420$, pasangan $(-21,20)$ berjumlah -1. Produk sementara $(15 x - 21)(15 x + 20)=15Q$. FPB kelompok 3 dan 5 mempunyai produk 15. Bagi produk sementara dengan 15, sehingga hasil akhir $8 x\left(5 x - 7\right)\left(3 x + 4\right)$.
46. GCF bertanda $D=3 y^{3}$; sisa $14 y^{2} - 57 y + 28$. Gunakan $X=y,Y=1$; $(a,b,c)=(14,-57,28)$. $ac=392$, pasangan $(-49,-8)$ berjumlah -57. Produk sementara $(14 y - 49)(14 y - 8)=14Q$. FPB kelompok 7 dan 2 mempunyai produk 14. Bagi produk sementara dengan 14, sehingga hasil akhir $3 y^{3}\left(2 y - 7\right)\left(7 y - 4\right)$.
47. GCF bertanda $D=- 7 a^{2}$; sisa $10 a^{2} + a - 24$. Gunakan $X=a,Y=1$; $(a,b,c)=(10,1,-24)$. Produk ujung: $2\cdot 5=10$ dan $(-3)(8)=-24$. Penempatan silang $(2)(8)+(-3)(5)=1$. Hasil $- 7 a^{2}\left(2 a - 3\right)\left(5 a + 8\right)$. $ac=-240$, pasangan $(-15,16)$ berjumlah 1. Produk sementara $(10 a - 15)(10 a + 16)=10Q$. FPB kelompok 5 dan 2 mempunyai produk 10. Bagi produk sementara dengan 10, sehingga hasil akhir $- 7 a^{2}\left(2 a - 3\right)\left(5 a + 8\right)$.
48. GCF bertanda $D=11 m n^{2}$; sisa $28 p^{2} - 23 p - 15$. Gunakan $X=p,Y=1$; $(a,b,c)=(28,-23,-15)$. $ac=-420$, pasangan $(-35,12)$ berjumlah -23. Produk sementara $(28 p - 35)(28 p + 12)=28Q$. FPB kelompok 7 dan 4 mempunyai produk 28. Bagi produk sementara dengan 28, sehingga hasil akhir $11 m n^{2}\left(4 p - 5\right)\left(7 p + 3\right)$.
49. GCF bertanda $D=4 p^{2} q$; sisa $15 n^{2} + 11 n - 14$. Gunakan $X=n,Y=1$; $(a,b,c)=(15,11,-14)$. $ac=-210$, pasangan $(-10,21)$ berjumlah 11. Produk sementara $(15 n - 10)(15 n + 21)=15Q$. FPB kelompok 5 dan 3 mempunyai produk 15. Bagi produk sementara dengan 15, sehingga hasil akhir $4 p^{2} q\left(3 n - 2\right)\left(5 n + 7\right)$.
50. GCF bertanda $D=- 5 x^{3} y$; sisa $24 a^{2} - 53 a - 7$. Gunakan $X=a,Y=1$; $(a,b,c)=(24,-53,-7)$. Produk ujung: $3\cdot 8=24$ dan $(-7)(1)=-7$. Penempatan silang $(3)(1)+(-7)(8)=-53$. Hasil $- 5 x^{3} y\left(3 a - 7\right)\left(8 a + 1\right)$. $ac=-168$, pasangan $(-56,3)$ berjumlah -53. Produk sementara $(24 a - 56)(24 a + 3)=24Q$. FPB kelompok 8 dan 3 mempunyai produk 24. Bagi produk sementara dengan 24, sehingga hasil akhir $- 5 x^{3} y\left(3 a - 7\right)\left(8 a + 1\right)$.
51. Gunakan $X=x,Y=y$; $(a,b,c)=(14,29,-15)$. $ac=-210$, pasangan $(-6,35)$ berjumlah 29. Produk sementara $(14 x - 6 y)(14 x + 35 y)=14Q$. FPB kelompok 2 dan 7 mempunyai produk 14. Bagi produk sementara dengan 14, sehingga hasil akhir $\left(7 x - 3 y\right)\left(2 x + 5 y\right)$.
52. Gunakan $X=a,Y=b$; $(a,b,c)=(15,-31,14)$. $ac=210$, pasangan $(-21,-10)$ berjumlah -31. Produk sementara $(15 a - 21 b)(15 a - 10 b)=15Q$. FPB kelompok 3 dan 5 mempunyai produk 15. Bagi produk sementara dengan 15, sehingga hasil akhir $\left(5 a - 7 b\right)\left(3 a - 2 b\right)$.
53. Gunakan $X=p,Y=q$; $(a,b,c)=(28,47,15)$. Produk ujung: $4\cdot 7=28$ dan $(5)(3)=15$. Penempatan silang $(4)(3)+(5)(7)=47$. Hasil $\left(4 p + 5 q\right)\left(7 p + 3 q\right)$. $ac=420$, pasangan $(12,35)$ berjumlah 47. Produk sementara $(28 p + 12 q)(28 p + 35 q)=28Q$. FPB kelompok 4 dan 7 mempunyai produk 28. Bagi produk sementara dengan 28, sehingga hasil akhir $\left(7 p + 3 q\right)\left(4 p + 5 q\right)$.
54. Gunakan $X=m,Y=n$; $(a,b,c)=(20,-21,-54)$. $ac=-1080$, pasangan $(-45,24)$ berjumlah -21. Produk sementara $(20 m - 45 n)(20 m + 24 n)=20Q$. FPB kelompok 5 dan 4 mempunyai produk 20. Bagi produk sementara dengan 20, sehingga hasil akhir $\left(4 m - 9 n\right)\left(5 m + 6 n\right)$.
55. Gunakan $X=u,Y=v$; $(a,b,c)=(63,-22,-8)$. $ac=-504$, pasangan $(-36,14)$ berjumlah -22. Produk sementara $(63 u - 36 v)(63 u + 14 v)=63Q$. FPB kelompok 9 dan 7 mempunyai produk 63. Bagi produk sementara dengan 63, sehingga hasil akhir $\left(7 u - 4 v\right)\left(9 u + 2 v\right)$.
56. Gunakan $X=w,Y=z$; $(a,b,c)=(24,-71,35)$. Produk ujung: $3\cdot 8=24$ dan $(-7)(-5)=35$. Penempatan silang $(3)(-5)+(-7)(8)=-71$. Hasil $\left(3 w - 7 z\right)\left(8 w - 5 z\right)$. $ac=840$, pasangan $(-56,-15)$ berjumlah -71. Produk sementara $(24 w - 56 z)(24 w - 15 z)=24Q$. FPB kelompok 8 dan 3 mempunyai produk 24. Bagi produk sementara dengan 24, sehingga hasil akhir $\left(3 w - 7 z\right)\left(8 w - 5 z\right)$.
57. GCF bertanda $D=6 x^{2} y$; sisa $12 x^{2} - 7 x y - 10 y^{2}$. Gunakan $X=x,Y=y$; $(a,b,c)=(12,-7,-10)$. $ac=-120$, pasangan $(-15,8)$ berjumlah -7. Produk sementara $(12 x - 15 y)(12 x + 8 y)=12Q$. FPB kelompok 3 dan 4 mempunyai produk 12. Bagi produk sementara dengan 12, sehingga hasil akhir $6 x^{2} y\left(4 x - 5 y\right)\left(3 x + 2 y\right)$.
58. GCF bertanda $D=- 5 a^{3} b$; sisa $14 a^{2} + 27 a b - 20 b^{2}$. Gunakan $X=a,Y=b$; $(a,b,c)=(14,27,-20)$. $ac=-280$, pasangan $(-8,35)$ berjumlah 27. Produk sementara $(14 a - 8 b)(14 a + 35 b)=14Q$. FPB kelompok 2 dan 7 mempunyai produk 14. Bagi produk sementara dengan 14, sehingga hasil akhir $- 5 a^{3} b\left(7 a - 4 b\right)\left(2 a + 5 b\right)$.
59. Gunakan $X=x^{2},Y=y^{3}$; $(a,b,c)=(21,29,-10)$. Produk ujung: $3\cdot 7=21$ dan $(5)(-2)=-10$. Penempatan silang $(3)(-2)+(5)(7)=29$. Hasil $\left(3 x^{2} + 5 y^{3}\right)\left(7 x^{2} - 2 y^{3}\right)$. $ac=-210$, pasangan $(-6,35)$ berjumlah 29. Produk sementara $(21 x^{2} - 6 y^{3})(21 x^{2} + 35 y^{3})=21Q$. FPB kelompok 3 dan 7 mempunyai produk 21. Bagi produk sementara dengan 21, sehingga hasil akhir $\left(7 x^{2} - 2 y^{3}\right)\left(3 x^{2} + 5 y^{3}\right)$.
60. Gunakan $X=a^{3},Y=b^{2}$; $(a,b,c)=(35,11,-72)$. $ac=-2520$, pasangan $(-45,56)$ berjumlah 11. Produk sementara $(35 a^{3} - 45 b^{2})(35 a^{3} + 56 b^{2})=35Q$. FPB kelompok 5 dan 7 mempunyai produk 35. Bagi produk sementara dengan 35, sehingga hasil akhir $\left(7 a^{3} - 9 b^{2}\right)\left(5 a^{3} + 8 b^{2}\right)$.
61. GCF bertanda $D=3 p^{2} q$; sisa $10 m^{6} - 41 m^{3} n + 21 n^{2}$. Gunakan $X=m^{3},Y=n$; $(a,b,c)=(10,-41,21)$. $ac=210$, pasangan $(-35,-6)$ berjumlah -41. Produk sementara $(10 m^{3} - 35 n)(10 m^{3} - 6 n)=10Q$. FPB kelompok 5 dan 2 mempunyai produk 10. Bagi produk sementara dengan 10, sehingga hasil akhir $3 p^{2} q\left(2 m^{3} - 7 n\right)\left(5 m^{3} - 3 n\right)$.
62. GCF bertanda $D=- 4 x^{3}$; sisa $36 u^{4} + 55 u^{2} v^{3} - 14 v^{6}$. Gunakan $X=u^{2},Y=v^{3}$; $(a,b,c)=(36,55,-14)$. Produk ujung: $4\cdot 9=36$ dan $(7)(-2)=-14$. Penempatan silang $(4)(-2)+(7)(9)=55$. Hasil $- 4 x^{3}\left(4 u^{2} + 7 v^{3}\right)\left(9 u^{2} - 2 v^{3}\right)$. $ac=-504$, pasangan $(-8,63)$ berjumlah 55. Produk sementara $(36 u^{2} - 8 v^{3})(36 u^{2} + 63 v^{3})=36Q$. FPB kelompok 4 dan 9 mempunyai produk 36. Bagi produk sementara dengan 36, sehingga hasil akhir $- 4 x^{3}\left(9 u^{2} - 2 v^{3}\right)\left(4 u^{2} + 7 v^{3}\right)$.
63. GCF bertanda $D=6 m$; sisa $77 x^{8} - 85 x^{4} y^{5} - 18 y^{10}$. Gunakan $X=x^{4},Y=y^{5}$; $(a,b,c)=(77,-85,-18)$. $ac=-1386$, pasangan $(-99,14)$ berjumlah -85. Produk sementara $(77 x^{4} - 99 y^{5})(77 x^{4} + 14 y^{5})=77Q$. FPB kelompok 11 dan 7 mempunyai produk 77. Bagi produk sementara dengan 77, sehingga hasil akhir $6 m\left(7 x^{4} - 9 y^{5}\right)\left(11 x^{4} + 2 y^{5}\right)$.
64. Gunakan $X=a^{2} b,Y=c^{3} d^{2}$; $(a,b,c)=(40,31,-33)$. $ac=-1320$, pasangan $(-24,55)$ berjumlah 31. Produk sementara $(40 a^{2} b - 24 c^{3} d^{2})(40 a^{2} b + 55 c^{3} d^{2})=40Q$. FPB kelompok 8 dan 5 mempunyai produk 40. Bagi produk sementara dengan 40, sehingga hasil akhir $\left(5 a^{2} b - 3 c^{3} d^{2}\right)\left(8 a^{2} b + 11 c^{3} d^{2}\right)$.
65. GCF bertanda $D=6 a^{2} b$; sisa $35 a^{2} - 73 a b + 36 b^{2}$. Gunakan $X=a,Y=b$; $(a,b,c)=(35,-73,36)$. Produk ujung: $5\cdot 7=35$ dan $(-4)(-9)=36$. Penempatan silang $(5)(-9)+(-4)(7)=-73$. Hasil $6 a^{2} b\left(5 a - 4 b\right)\left(7 a - 9 b\right)$. $ac=1260$, pasangan $(-45,-28)$ berjumlah -73. Produk sementara $(35 a - 45 b)(35 a - 28 b)=35Q$. FPB kelompok 5 dan 7 mempunyai produk 35. Bagi produk sementara dengan 35, sehingga hasil akhir $6 a^{2} b\left(7 a - 9 b\right)\left(5 a - 4 b\right)$.
66. Gunakan $X=x + y,Y=1$; $(a,b,c)=(15,-1,-28)$. $ac=-420$, pasangan $(-21,20)$ berjumlah -1. Produk sementara $(15 x + 15 y - 21)(15 x + 15 y + 20)=15Q$. FPB kelompok 3 dan 5 mempunyai produk 15. Bagi produk sementara dengan 15, sehingga hasil akhir $\left(5 x + 5 y - 7\right)\left(3 x + 3 y + 4\right)$.
67. Gunakan $X=u + v,Y=w$; $(a,b,c)=(14,29,-15)$. $ac=-210$, pasangan $(-6,35)$ berjumlah 29. Produk sementara $(14 u + 14 v - 6 w)(14 u + 14 v + 35 w)=14Q$. FPB kelompok 2 dan 7 mempunyai produk 14. Bagi produk sementara dengan 14, sehingga hasil akhir $\left(7 u + 7 v - 3 w\right)\left(2 u + 2 v + 5 w\right)$.
68. GCF bertanda $D=7 z^{2}$; sisa $15 w^{2} - 29 w z - 14 z^{2}$. Gunakan $X=w,Y=z$; $(a,b,c)=(15,-29,-14)$. Produk ujung: $3\cdot 5=15$ dan $(-7)(2)=-14$. Penempatan silang $(3)(2)+(-7)(5)=-29$. Hasil $7 z^{2}\left(3 w - 7 z\right)\left(5 w + 2 z\right)$. $ac=-210$, pasangan $(-35,6)$ berjumlah -29. Produk sementara $(15 w - 35 z)(15 w + 6 z)=15Q$. FPB kelompok 5 dan 3 mempunyai produk 15. Bagi produk sementara dengan 15, sehingga hasil akhir $7 z^{2}\left(3 w - 7 z\right)\left(5 w + 2 z\right)$.
69. GCF bertanda $D=- 9 p^{3}$; sisa $28 q^{2} + 65 q - 33$. Gunakan $X=q,Y=1$; $(a,b,c)=(28,65,-33)$. $ac=-924$, pasangan $(-12,77)$ berjumlah 65. Produk sementara $(28 q - 12)(28 q + 77)=28Q$. FPB kelompok 4 dan 7 mempunyai produk 28. Bagi produk sementara dengan 28, sehingga hasil akhir $- 9 p^{3}\left(7 q - 3\right)\left(4 q + 11\right)$.
70. GCF bertanda $D=2 t^{2}$; sisa $18 t^{2} + 63 t + 40$. Gunakan $X=t,Y=1$; $(a,b,c)=(18,63,40)$. $ac=720$, pasangan $(15,48)$ berjumlah 63. Produk sementara $(18 t + 15)(18 t + 48)=18Q$. FPB kelompok 3 dan 6 mempunyai produk 18. Bagi produk sementara dengan 18, sehingga hasil akhir $2 t^{2}\left(6 t + 5\right)\left(3 t + 8\right)$.
71. Gunakan $X=a,Y=b$; $(a,b,c)=(49,-56,16)$. Produk ujung: $7\cdot 7=49$ dan $(-4)(-4)=16$. Penempatan silang $(7)(-4)+(-4)(7)=-56$. Hasil $\left(7 a - 4 b\right)\left(7 a - 4 b\right)$. $ac=784$, pasangan $(-28,-28)$ berjumlah -56. Produk sementara $(49 a - 28 b)(49 a - 28 b)=49Q$. FPB kelompok 7 dan 7 mempunyai produk 49. Bagi produk sementara dengan 49, sehingga hasil akhir $\left(7 a - 4 b\right)\left(7 a - 4 b\right)$.
72. Gunakan $X=x,Y=y$; $(a,b,c)=(25,0,-4)$. $ac=-100$, pasangan $(-10,10)$ berjumlah 0. Produk sementara $(25 x - 10 y)(25 x + 10 y)=25Q$. FPB kelompok 5 dan 5 mempunyai produk 25. Bagi produk sementara dengan 25, sehingga hasil akhir $\left(5 x - 2 y\right)\left(5 x + 2 y\right)$.
73. GCF $D=1$; sisa pola $(5,7,11)$. Hasil kali $ac=55$ memiliki daftar jumlah kandidat $\{-56,-16,16,56\}$, tidak memuat 7. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
74. GCF $D=1$; sisa pola $(7,-8,2)$. Hasil kali $ac=14$ memiliki daftar jumlah kandidat $\{-15,-9,9,15\}$, tidak memuat -8. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
75. GCF $D=1$; sisa pola $(13,11,3)$. Hasil kali $ac=39$ memiliki daftar jumlah kandidat $\{-40,-16,16,40\}$, tidak memuat 11. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
76. GCF $D=1$; sisa pola $(16,-7,5)$. Hasil kali $ac=80$ memiliki daftar jumlah kandidat $\{-81,-42,-24,-21,-18,18,21,24,42,81\}$, tidak memuat -7. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
77. GCF $D=1$; sisa pola $(17,2,-3)$. Hasil kali $ac=-51$ memiliki daftar jumlah kandidat $\{-50,-14,14,50\}$, tidak memuat 2. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
78. GCF $D=1$; sisa pola $(5,6,3)$. Hasil kali $ac=15$ memiliki daftar jumlah kandidat $\{-16,-8,8,16\}$, tidak memuat 6. Tidak ada pasangan atau penempatan silang yang cocok. Kesimpulan ini terbatas pada pola setelah substitusi.
79. GCF $D=1$; sisa pola $(11,-8,7)$. Hasil kali $ac=77$ memiliki daftar jumlah kandidat $\{-78,-18,18,78\}$, tidak memuat -8. Tidak ada pasangan atau penempatan silang yang cocok. Kesimpulan ini terbatas pada pola setelah substitusi.
80. GCF $D=7 x^{2}$; sisa pola $(3,5,7)$. Hasil kali $ac=21$ memiliki daftar jumlah kandidat $\{-22,-10,10,22\}$, tidak memuat 5. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
81. GCF $D=- 4 u^{3}$; sisa pola $(5,-3,11)$. Hasil kali $ac=55$ memiliki daftar jumlah kandidat $\{-56,-16,16,56\}$, tidak memuat -3. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
82. GCF $D=6 m$; sisa pola $(7,9,-4)$. Hasil kali $ac=-28$ memiliki daftar jumlah kandidat $\{-27,-12,-3,3,12,27\}$, tidak memuat 9. Tidak ada pasangan atau penempatan silang yang cocok. Kesimpulan ini terbatas pada pola setelah substitusi.
83. GCF $D=1$; sisa pola $(19,0,5)$. Hasil kali $ac=95$ memiliki daftar jumlah kandidat $\{-96,-24,24,96\}$, tidak memuat 0. Tidak ada pasangan atau penempatan silang yang cocok. Kesimpulan ini terbatas pada pola setelah substitusi.
84. $pr=a$, $ps+qr=b$, $qs=c$. Peroleh ketiganya dengan distribusi.
85. Yang pertama: silang $15+6=21$. Yang kedua: silang $3+30=33$, salah meskipun ujung sama.
86. $(1,36),(2,18),(3,12),(4,9),(6,6)$. Cukup periksa pembagi sampai $\sqrt{36}=6$.
87. $13$ prima, jadi calon awal hanya $(1,13)$. Pasangan konstanta $(-2,-3)$ dengan penempatan $q=-2,s=-3$ memberi silang $-3-26=-29$. Hasil $(x-2)(13x-3)$.
88. Tidak; GCF $2x$ memberi $2x(7x-3)$.
89. $5a^2(9b^2-16c^2)=5a^2(3b+4c)(3b-4c)$.
90. $ac=216$, pasangan 18 dan 12 berjumlah 30. Produk sementara $(18x+18)(18x+12)=18(x+1)\cdot6(3x+2)=18Q$. Bagi 18, bukan 108, sehingga $Q=6(x+1)(3x+2)$.
91. $ac=-1680$, pasangan 42 dan −40 berjumlah 2. $48x^2+42x-40x-35=6x(8x+7)-5(8x+7)=(6x-5)(8x+7)$.
92. $ac=-8$: seluruh jumlah kandidat adalah $\pm7,\pm2$, bukan −3. Dalam real $16Q=(8x-3)^2-41$, jadi $Q=(8x-3+\sqrt{41})(8x-3-\sqrt{41})/16$.
93. $44Q=(22u+2)^2+392>0$; faktor linear real tak konstan mempunyai akar, sehingga tidak mungkin.
94. $8(3p^4q^4+p^2q^2-2r^2)$; untuk $X=p^2q^2,Y=r$ tengah harus sebanding dengan $p^2q^2r$. Tengah nyata tidak mengandung $r$. Jangan klaim tidak ada bentuk faktor lainnya.
95. $2a(7ab^2-2bc^2-6ac^4)$. Ujung asal mengandung $a^2b^2,a^2c^4$ tetapi tengah tidak mengandung pangkat $a^2$ yang diperlukan. Metode AC integer pada calon ini tidak berlaku.
96. $24v=6(v^2-4)$, sehingga $6(v^2-4v-4)=6[(v-2)^2-8]=6(v-2+2\sqrt2)(v-2-2\sqrt2)=0$, dengan domain $v>2$.
97. $30v=8(v^2-1)$ memberi $2(4v^2-15v-4)=2(4v+1)(v-4)=0$, $v>1$.
98. $x(x+9)-90=x^2+9x-90=(x+15)(x-6)$. Domain $x>0$.
99. Sisi luar $14+2h$, jadi $(14+2h)^2-484=4(h^2+14h-72)=4(h+18)(h-4)$. $h\ge0$.
100. Biaya dasar $12w^2$, sisi $3[2(2)(3w)+2(2)w]=48w$, jadi $12w^2+48w-144=12(w+6)(w-2)$. Domain $w>0$.
101. $2401a^{12}b^8$; pangkat berlaku pada koefisien serta kedua peubah.
102. $y^2(y^2-5y-14)=y^4-5y^3-14y^2$.
103. $81m^2-36mn+4n^2$.
104. $18x-6-5x-20=0$, jadi $13x=26$ dan $x=2$.
105. $x^5(x^2-13x+40)=x^5(x-5)(x-8)$.
106. $ac=-36$, pasangan $9,-4$ berjumlah 5. $(6x+9)(6x-4)=3(2x+3)2(3x-2)=6Q$. Bagi 6, hasil $(2x+3)(3x-2)$. Cek $6x^2+9x-4x-6$.
107. $P=(10x^2+7x-3)/12=(10x-3)(x+1)/12$. Faktor luar $1/12$ tidak boleh hilang.

## 13. Evaluasi penguasaan

Selesaikan 25 soal tanpa melihat pembahasan. Nomor 1–12 metode dan variasi bentuk, 13–15 kegagalan pola, 16–25 bukti, kasus batas, konteks serta review. Target minimal 21/25, tanpa kesalahan pada 16–17 (dasar koefisien dan pembagi tepat), 20 (batas pola), 24 (kelas rasional). Ulangi bagian terkait jika keliru, bukan hanya menyalin hasil.

1. Faktorkan dengan percobaan terarah: $35 x^{2} - 13 x - 12$.
2. Faktorkan dengan collect–discard (pembagian tepat dengan a): $36 y^{2} - 55 y + 21$.
3. Faktorkan dengan kedua metode: $24 a^{2} + 71 a + 35$.
4. Faktorkan dengan percobaan terarah: $22 b^{2} + 93 b - 27$.
5. Faktorkan dengan collect–discard (pembagian tepat dengan a): $140 x^{4} + 5 x^{3} - 225 x^{2}$.
6. Faktorkan dengan kedua metode: $- 96 a^{5} b - 164 a^{4} b^{2} + 140 a^{3} b^{3}$.
7. Faktorkan dengan percobaan terarah: $63 m^{2} + 17 m n - 20 n^{2}$.
8. Faktorkan dengan collect–discard (pembagian tepat dengan a): $55 p^{6} + 73 p^{3} q^{2} - 24 q^{4}$.
9. Faktorkan dengan kedua metode: $49 u^{2} - 84 u v + 36 v^{2}$.
10. Faktorkan dengan percobaan terarah: $12 x^{2} + 24 x y + x z + 12 y^{2} + y z - 35 z^{2}$.
11. Faktorkan dengan collect–discard (pembagian tepat dengan a): $3 p^{2} + 11 p + 10$.
12. Faktorkan dengan kedua metode: $18 q^{2} + 87 q + 77$.
13. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $17 p^{2} + 3 p + 11$.
14. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $20 a^{4} - 28 a^{3} + 52 a^{2}$.
15. Uji apakah pola nonmonik dapat difaktorkan dalam integer (keluarkan GCF): $7 m^{2} + 4 m n + 5 n^{2}$.
16. Buktikan mengapa $m=ps,n=qr$ harus memenuhi $mn=ac,m+n=b$.
17. Jelaskan produk sementara dalam collect–discard untuk $Q=aX^2+bXY+cY^2$, dan alasan angka $a$ tidak boleh diganti angka lain.
18. Faktorkan $22x^2-11x$ tanpa pembagi nol.
19. Faktorkan $4y^2+20y+21$ dengan pemisahan suku tengah.
20. Review bentuk tidak homogen: $30p^4-6p^2-24q^2$. Tarik GCF dan jelaskan batas pola dengan $X=p^2,Y=q$.
21. Bentuk faktorisasi dari model persegi panjang lebar $w>0$, panjang $w+11$, luas 126.
22. Review: sederhanakan $(3a^5b)^3$ dan kembangkan $(8x-3y)^2$.
23. Review: selesaikan $4(3x-5)-7(x+1)=0$, dan faktorkan $y^5+2y^4-35y^3$.
24. Terangkan mengapa kegagalan daftar pasangan AC menolak faktor linear rasional pada kuadrat integer satu peubah.
25. Tanpa menebak faktor, buktikan $6x^2-7x+10$ tidak mempunyai akar real.

## 14. Pembahasan evaluasi (buka sesudah selesai)

1. Gunakan $X=x,Y=1$; $(a,b,c)=(35,-13,-12)$. Produk ujung: $5\cdot 7=35$ dan $(-4)(3)=-12$. Penempatan silang $(5)(3)+(-4)(7)=-13$. Hasil $\left(5 x - 4\right)\left(7 x + 3\right)$.
2. Gunakan $X=y,Y=1$; $(a,b,c)=(36,-55,21)$. $ac=756$, pasangan $(-28,-27)$ berjumlah -55. Produk sementara $(36 y - 28)(36 y - 27)=36Q$. FPB kelompok 4 dan 9 mempunyai produk 36. Bagi produk sementara dengan 36, sehingga hasil akhir $\left(9 y - 7\right)\left(4 y - 3\right)$.
3. Gunakan $X=a,Y=1$; $(a,b,c)=(24,71,35)$. Produk ujung: $3\cdot 8=24$ dan $(7)(5)=35$. Penempatan silang $(3)(5)+(7)(8)=71$. Hasil $\left(3 a + 7\right)\left(8 a + 5\right)$. $ac=840$, pasangan $(15,56)$ berjumlah 71. Produk sementara $(24 a + 15)(24 a + 56)=24Q$. FPB kelompok 3 dan 8 mempunyai produk 24. Bagi produk sementara dengan 24, sehingga hasil akhir $\left(8 a + 5\right)\left(3 a + 7\right)$.
4. Gunakan $X=b,Y=1$; $(a,b,c)=(22,93,-27)$. Produk ujung: $2\cdot 11=22$ dan $(9)(-3)=-27$. Penempatan silang $(2)(-3)+(9)(11)=93$. Hasil $\left(2 b + 9\right)\left(11 b - 3\right)$.
5. GCF bertanda $D=5 x^{2}$; sisa $28 x^{2} + x - 45$. Gunakan $X=x,Y=1$; $(a,b,c)=(28,1,-45)$. $ac=-1260$, pasangan $(-35,36)$ berjumlah 1. Produk sementara $(28 x - 35)(28 x + 36)=28Q$. FPB kelompok 7 dan 4 mempunyai produk 28. Bagi produk sementara dengan 28, sehingga hasil akhir $5 x^{2}\left(4 x - 5\right)\left(7 x + 9\right)$.
6. GCF bertanda $D=- 4 a^{3} b$; sisa $24 a^{2} + 41 a b - 35 b^{2}$. Gunakan $X=a,Y=b$; $(a,b,c)=(24,41,-35)$. Produk ujung: $3\cdot 8=24$ dan $(7)(-5)=-35$. Penempatan silang $(3)(-5)+(7)(8)=41$. Hasil $- 4 a^{3} b\left(3 a + 7 b\right)\left(8 a - 5 b\right)$. $ac=-840$, pasangan $(-15,56)$ berjumlah 41. Produk sementara $(24 a - 15 b)(24 a + 56 b)=24Q$. FPB kelompok 3 dan 8 mempunyai produk 24. Bagi produk sementara dengan 24, sehingga hasil akhir $- 4 a^{3} b\left(8 a - 5 b\right)\left(3 a + 7 b\right)$.
7. Gunakan $X=m,Y=n$; $(a,b,c)=(63,17,-20)$. Produk ujung: $7\cdot 9=63$ dan $(5)(-4)=-20$. Penempatan silang $(7)(-4)+(5)(9)=17$. Hasil $\left(7 m + 5 n\right)\left(9 m - 4 n\right)$.
8. Gunakan $X=p^{3},Y=q^{2}$; $(a,b,c)=(55,73,-24)$. $ac=-1320$, pasangan $(-15,88)$ berjumlah 73. Produk sementara $(55 p^{3} - 15 q^{2})(55 p^{3} + 88 q^{2})=55Q$. FPB kelompok 5 dan 11 mempunyai produk 55. Bagi produk sementara dengan 55, sehingga hasil akhir $\left(11 p^{3} - 3 q^{2}\right)\left(5 p^{3} + 8 q^{2}\right)$.
9. Gunakan $X=u,Y=v$; $(a,b,c)=(49,-84,36)$. Produk ujung: $7\cdot 7=49$ dan $(-6)(-6)=36$. Penempatan silang $(7)(-6)+(-6)(7)=-84$. Hasil $\left(7 u - 6 v\right)\left(7 u - 6 v\right)$. $ac=1764$, pasangan $(-42,-42)$ berjumlah -84. Produk sementara $(49 u - 42 v)(49 u - 42 v)=49Q$. FPB kelompok 7 dan 7 mempunyai produk 49. Bagi produk sementara dengan 49, sehingga hasil akhir $\left(7 u - 6 v\right)\left(7 u - 6 v\right)$.
10. Gunakan $X=x + y,Y=z$; $(a,b,c)=(12,1,-35)$. Produk ujung: $3\cdot 4=12$ dan $(-5)(7)=-35$. Penempatan silang $(3)(7)+(-5)(4)=1$. Hasil $\left(3 x + 3 y - 5 z\right)\left(4 x + 4 y + 7 z\right)$.
11. Gunakan $X=p,Y=1$; $(a,b,c)=(3,11,10)$. $ac=30$, pasangan $(5,6)$ berjumlah 11. Produk sementara $(3 p + 5)(3 p + 6)=3Q$. FPB kelompok 1 dan 3 mempunyai produk 3. Bagi produk sementara dengan 3, sehingga hasil akhir $\left(3 p + 5\right)\left(p + 2\right)$.
12. Gunakan $X=q,Y=1$; $(a,b,c)=(18,87,77)$. Produk ujung: $3\cdot 6=18$ dan $(11)(7)=77$. Penempatan silang $(3)(7)+(11)(6)=87$. Hasil $\left(3 q + 11\right)\left(6 q + 7\right)$. $ac=1386$, pasangan $(21,66)$ berjumlah 87. Produk sementara $(18 q + 21)(18 q + 66)=18Q$. FPB kelompok 3 dan 6 mempunyai produk 18. Bagi produk sementara dengan 18, sehingga hasil akhir $\left(6 q + 7\right)\left(3 q + 11\right)$.
13. GCF $D=1$; sisa pola $(17,3,11)$. Hasil kali $ac=187$ memiliki daftar jumlah kandidat $\{-188,-28,28,188\}$, tidak memuat 3. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
14. GCF $D=4 a^{2}$; sisa pola $(5,-7,13)$. Hasil kali $ac=65$ memiliki daftar jumlah kandidat $\{-66,-18,18,66\}$, tidak memuat -7. Tidak ada pasangan atau penempatan silang yang cocok. Sisa kuadrat satu peubah berkoefisien integer tidak memiliki faktor linear rasional.
15. GCF $D=1$; sisa pola $(7,4,5)$. Hasil kali $ac=35$ memiliki daftar jumlah kandidat $\{-36,-12,12,36\}$, tidak memuat 4. Tidak ada pasangan atau penempatan silang yang cocok. Kesimpulan ini terbatas pada pola setelah substitusi.
16. Distribusi memberi $b=ps+qr$; produk silang $(ps)(qr)=(pr)(qs)=ac$.
17. $(aX+mY)(aX+nY)=a^2X^2+a(m+n)XY+mnY^2=aQ$; pembagian formal dengan konstanta tak nol $a$ adalah satu-satunya pengali yang mengembalikan Q secara umum.
18. $11x(2x-1)$.
19. $ac=84$, pasangan $14,6$; $4y^2+14y+6y+21=2y(2y+7)+3(2y+7)=(2y+3)(2y+7)$.
20. $6(5p^4-p^2-4q^2)$; suku tengah tidak mengandung $q$, jadi bukan $bXY$ dengan angka tetap b. Tidak menyimpulkan ketakteruraian umum.
21. $w^2+11w-126=(w+18)(w-7)$.
22. $27a^{15}b^3$; $64x^2-48xy+9y^2$.
23. $12x-20-7x-7=0$ memberi $x=27/5$; $y^3(y^2+2y-35)=y^3(y+7)(y-5)$.
24. Akar rasional $u/v$ sederhana memaksa $v\mid a,u\mid c$ (jika u≠0). Tulis $a=vA,c=-uC$, substitusi memberi $b=Cv-Au$. Faktor integer $(vX-u)(AX+C)$ akan memberikan pasangan AC. Jika tidak ada pasangan setelah enumerasi lengkap, faktor linear rasional juga tidak ada. Jika u=0, c=0 ditangani ekstraksi X.
25. $24(6x^2-7x+10)=(12x-7)^2+191>0$; tidak mungkin nol.

## 15. Ringkasan dan arah berikutnya

- Produk dua binomial membutuhkan kecocokan tiga koefisien: $pr=a$, $qs=c$, $ps+qr=b$. Keluarkan GCF bertanda lebih dulu, lalu periksa semua penempatan bila perlu. Heuristik pasangan tengah bukan jaminan.
- Pasangan silang $m,n$ memenuhi $m+n=b$ dan $mn=ac$; keberadaannya cukup karena bukti keterbagian dan distribusi §5. Pemisahan tengah dan pengelompokan adalah metode yang sah.
- Collect–discard berawal dari identitas $(aX+mY)(aX+nY)=aQ$. Pembagian konstanta $a$ memulihkan $Q$ persis. Jika sisa primitif, produk GCF kedua kurung tepat $a$; bila tidak, pembagi tetap $a$, bukan seluruh pengali luar.
- Pada kuadrat integer satu peubah, ketiadaan pasangan AC lengkap menolak faktor linear rasional; kelas real harus diperiksa tersendiri. Pada bentuk substitusi nonhomogen, kegagalan pola bukan bukti tak teruraikan.
- Model memerlukan variabel dan domain yang jujur. Faktorisasi bukan memilih solusi fisik.

**Jejak cakupan.** §6.8.1–6.8.4: pengantar, dua metode, diagram silang, pencarian penempatan, tanda, GCF sebelum/ sesudah, dua peubah dan kasus gagal; §6.8.5–6.8.6: heuristik faktor tengah, uji lengkap dan collect–discard; §6.8.7–6.8.8: pembagian pengali tepat, contoh satu/multipeubah, seluruh praktik; §6.8.9: semua keluarga latihan monik/nonmonik dan tanda, GCF/pangkat tinggi, dua peubah, bentuk nonhomogen 6.380/6.382, empat konteks model dan batas domain; §6.8.10: lima review (pangkat majemuk, produk, kuadrat, persamaan linear, faktorisasi monik/GCF).

Sumber hlm. 389–390 diperjelas pada dua kekeliruan label/pengali; konteks persegi hlm. 392 membedakan celah per sisi dari selisih panjang sisi. Bukti perlu/cukup AC, pembagian dan primitivitas, kelas rasional/real, enumerasi lengkap dan konteks orisinal merupakan pendalaman. 107 latihan, 25 evaluasi, 132 pembahasan terpisah, 434 pemeriksaan simbolik melalui aritmetika koefisien/eksponen dan ekspansi SymPy, 1.302 substitusi eksak, 208 pemeriksaan enumerasi, 57 rumus manual, serta tinjauan konseptual terpisah.

Berikutnya: Bab 3.2 F (paket E6) membaca utuh tujuan §6.1, ringkasan §6.9, suplementasi §6.10, uji kompetensi §6.11 serta S6. Barulah seluruh komponen Bab 6 sumber ditutup setelah audit. Belum diklaim tuntas pada bab ini.
