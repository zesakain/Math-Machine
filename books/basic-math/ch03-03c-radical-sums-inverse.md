# Bab 3.3 C — Penjumlahan, hasil kali binomial radikal, dan invers

**Prasyarat:** Bab 3.3 A–B (akar utama, penyederhanaan, hasil kali dan domain); Bab 3.1 B–C (distribusi dan identitas khusus).

**Sumber akademik:** R2 Ellis–Burzynski (2009/PDF 2010), §9.6 hlm. 691–699, jawaban terkait hlm. 721–723; R1 Serge Lang, *Basic Mathematics*, Bab 3 §2 hlm. 64–70 (khusus produk, invers, rasionalisasi pembilang dan penyebut). Semua urutan derivasi, contoh dan soal berikut disusun baru. H34 menjelaskan radikal dan rasionalisasi; H26 menjelaskan konjugat; H24 menjelaskan koefisien dan distribusi.

## 1. Suku sejenis: jangan menjumlahkan di bawah tanda akar

Bayangkan dua pita dengan panjang masing-masing $\sqrt{13}$ meter. Panjang bersama adalah $2\sqrt{13}$, bukan $\sqrt{26}$. Bila dikalikan dengan dirinya, hasil pertama kuadratnya 52, sedangkan hasil kedua 26. Mereka berbeda. Ini bukan kebiasaan notasi: informasi tentang operasi memang berbeda.

Sebuah *suku* adalah bagian yang dihubungkan dengan penjumlahan; koefisien ialah faktor yang mengalikan bentuk yang sedang dibicarakan. Dalam $7\sqrt{13}$, 7 koefisien, 13 radikan. Koefisien bisa berupa bentuk aljabar, misalnya $u^2$. Dengan distributivitas,

```math
a\sqrt d+b\sqrt d=(a+b)\sqrt d,\qquad
a\sqrt d-b\sqrt d=(a-b)\sqrt d
```

untuk $d\ge0$. Hukum ini bukan hukum khusus akar. Ganti $\sqrt d$ dengan huruf $t$; yang terjadi hanyalah $at+bt=(a+b)t$. Kembali ganti huruf $t$ dengan akarnya.

**Contoh 1.** $9\sqrt{11}-13\sqrt{11}+2\sqrt{11}$. Ubah selisih menjadi penjumlahan bertanda: $(9-13+2)\sqrt{11}=-2\sqrt{11}$.

**Contoh 2.** $7\sqrt{15}+5\sqrt7-2\sqrt{15}$. Hanya suku pertama dan terakhir mempunyai faktor radikal identik. Hasil $5\sqrt{15}+5\sqrt7=5(\sqrt{15}+\sqrt7)$. Memfaktorkan 5 tidak sama dengan menggabungkan dua radikan.

**Noncontoh:** $\sqrt{9}+\sqrt{16}=3+4=7$, tetapi $\sqrt{9+16}=5$. Satu counterexample menyangkal identitas yang diklaim berlaku untuk semua input.

Dalam bentuk variabel, $u\sqrt{5v}+3w\sqrt{5v}=(u+3w)\sqrt{5v}$, domain $v\ge0$, $u,w$ real bebas. Dua radikan berbeda sebagai bentuk simbolik mungkin bertepatan pada suatu nilai; misalnya $\sqrt{x}$ dan $\sqrt{2x}$ keduanya nol saat $x=0$. Jangan menyamakan tidak sejenis secara umum dengan tidak pernah sama pada setiap titik.

## 2. Sederhanakan setiap radikal dahulu

Tulis faktor kuadrat sempurna di dalam radikan. Dengan radikan nonnegatif dan faktor nonnegatif, keluarkan akarnya. Baru kumpulkan.

Contoh:

```math
\begin{aligned}
3\sqrt{63}-2\sqrt{28}+\sqrt{175}
&=3(3\sqrt7)-2(2\sqrt7)+5\sqrt7\\
&=(9-4+5)\sqrt7=10\sqrt7.
\end{aligned}
```

Jika $\sqrt{63}$ langsung ditandai tidak sejenis dengan $\sqrt{28}$, peluang pengumpulan tertutup. Kedua radikan ternyata memuat faktor bebas kuadrat 7 yang sama.

Untuk $t\ge0$, $\sqrt{18t^3}=3t\sqrt{2t}$. Jadi

```math
5\sqrt{18t^3}+2t\sqrt{8t}
=15t\sqrt{2t}+4t\sqrt{2t}=19t\sqrt{2t}.
```

Di sini $t^3\ge0$ memaksa $t\ge0$. Bila suatu peubah berdiri hanya pada pangkat genap, jangan menambahkan pembatas yang tidak perlu: $\sqrt{20s^2}=2|s|\sqrt5$ untuk semua real $s$. Sehingga $\sqrt{45s^2}-\sqrt{20s^2}=|s|\sqrt5$. Bila $s<0$, mengganti $|s|$ dengan $s$ akan memberi tanda salah.

Contoh polinomial koefisien, $v\ge0$:

```math
4u^2\sqrt{75v}-3u\sqrt{12v}+u\sqrt{3v}
=(20u^2-5u)\sqrt{3v}=5u(4u-1)\sqrt{3v}.
```

Bentuk penjumlahan maupun bentuk faktor benar; pilih sesuai tujuan. Bila mencari kapan ekspresi nol, bentuk faktor lebih berguna. Untuk mengevaluasi pada $u=2$, bentuk koefisien tunggal lebih mudah. Nilai mutlak tetap diperlukan untuk akar pangkat genap yang tidak dibatasi tanda.

Cara kerja yang dapat digunakan tanpa menebak:

1. Tentukan domain asal, termasuk akar dan penyebut.
2. Pisahkan tanda tiap suku; sederhanakan faktor kuadrat dalam satu suku.
3. Kelompokkan faktor radikal identik.
4. Jumlah koefisien; bila koefisien nol, sukunya hilang, **domain asal tetap berlaku**.
5. Lakukan cek pada beberapa input sah; cek numerik mendeteksi kesalahan, bukti berasal dari identitas distribusi.

## 3. Distribusi monomial dan binomial

Pada Bab 3.1 kita telah membuktikan $a(b+c)=ab+ac$. Akar real adalah bilangan, sehingga distribusi berlaku juga padanya. Satu faktor mesti mengalikan **semua** suku dalam kelompok.

```math
\sqrt{11}(2\sqrt{22}-5)
=2\sqrt{242}-5\sqrt{11}
=22\sqrt2-5\sqrt{11}.
```

Untuk dua binomial, tulis empat kontribusi, termasuk tanda:

```math
(\sqrt3+2\sqrt5)(\sqrt7-\sqrt{12})
=\sqrt{21}-6+2\sqrt{35}-4\sqrt{15}.
```

Perhatikan langkah: $\sqrt3\sqrt{12}=\sqrt{36}=6$, dan $2\sqrt5\sqrt{12}=2\sqrt{60}=4\sqrt{15}$. Tidak semua empat hasil dapat digabungkan.

Contoh lain dengan dua basis sama:

```math
\begin{aligned}
(3\sqrt2-4\sqrt7)(5\sqrt2+2\sqrt7)
&=30+6\sqrt{14}-20\sqrt{14}-56\\
&=-26-14\sqrt{14}.
\end{aligned}
```

Diagram matriks berikut memeriksa empat kontribusi:

| | $5\sqrt2$ | $2\sqrt7$ |
|---|---:|---:|
| $3\sqrt2$ | 30 | $6\sqrt{14}$ |
| $-4\sqrt7$ | $-20\sqrt{14}$ | -56 |

Dengan menjumlah semua sel, kita memperoleh hasil sama. Setiap sel punya alasan: faktor baris dikali faktor kolom. Jangan mengambil hanya sel diagonal karena suku silang tidak otomatis nol.

## 4. Kuadrat binomial dan pasangan konjugat

Identitas $(A+B)^2=A^2+2AB+B^2$ berlaku untuk real $A,B$. Untuk selisih, $(A-B)^2=A^2-2AB+B^2$. Contoh:

```math
(4-\sqrt{19})^2=16-8\sqrt{19}+19=35-8\sqrt{19}.
```

Untuk $x\ge0$, $(3x+\sqrt{7x})^2=9x^2+6x\sqrt{7x}+7x$. Suku tengah menyimpan interaksi kedua bagian; tidak boleh dihapus.

Berbeda dengan kuadrat, pasangan konjugat mempunyai tanda tengah berlawanan:

```math
(3\sqrt{10}+2\sqrt7)(3\sqrt{10}-2\sqrt7)
=90-28=62.
```

Bila $x,y\ge0$, $(\sqrt{3x}+\sqrt{2y})(\sqrt{3x}-\sqrt{2y})=3x-2y$. Nilainya dapat positif, negatif atau nol. Konjugat bukan jaminan hasil positif; ia hanya menghilangkan suku silang dari identitas selisih kuadrat.

## 5. Membagi dua binomial radikal

Untuk membagi, ingat bab sebelumnya: mengalikan pecahan dengan $C/C$ sah hanya bila $C\ne0$. Dalam contoh angka berikut, $3-\sqrt2\ne0$, karena kuadrat keduanya 9 dan 2 berbeda.

```math
\frac{2+\sqrt7}{3-\sqrt2}
=\frac{(2+\sqrt7)(3+\sqrt2)}{9-2}
=\frac{6+2\sqrt2+3\sqrt7+\sqrt{14}}7.
```

Meskipun penyebut hilang radikalnya, pembilang justru mungkin punya lebih banyak jenis radikal. Ini bukan kesalahan. Rasionalisasi penyebut berarti memperoleh penyebut tanpa akar pada bentuk, bukan mengubah nilai ekspresi menjadi bilangan rasional.

Kasus radikan sama:

```math
\frac{4-\sqrt{11}}{5+\sqrt{11}}
=\frac{(4-\sqrt{11})(5-\sqrt{11})}{14}
=\frac{31-9\sqrt{11}}{14}.
```

Kasus pembilang monomial: $\sqrt6/(\sqrt{10}-\sqrt3)=(\sqrt{60}+\sqrt{18})/7=(2\sqrt{15}+3\sqrt2)/7$.

Kasus penyebut sum dengan konjugat nol:

```math
\frac{1}{4+\sqrt{x}}=
\begin{cases}
\dfrac{4-\sqrt{x}}{16-x},&x\ge0,\ x\ne16,\\[4pt]
\dfrac18,&x=16.
\end{cases}
```

Pecahan asli sah untuk semua $x\ge0$. Pecahan hasil rasionalisasi tidak sah saat $x=16$. Sebab pada titik itu faktor pengali $4-\sqrt{x}=0$. Satu formula tidak harus mencakup seluruh domain asal bila kita menyediakan cabang yang hilang. Untuk penyebut selisih, misalnya $4-\sqrt x$, titik $x=16$ sejak awal dilarang. Jangan memberi nilai pada titik yang awalnya tidak terdefinisi.

## 6. Bentuk a + b akar d dan invers (pendalaman R1)

Ambil bilangan rasional $a,b,c,e$, integer positif $d$. Dengan $(\sqrt d)^2=d$,

```math
(a+b\sqrt d)(c+e\sqrt d)=ac+dbe+(ae+bc)\sqrt d.
```

Jadi bentuk ini tertutup terhadap penjumlahan, pengurangan, dan perkalian. *Tertutup* berarti setelah melakukan operasi yang disebut, hasil tetap dapat ditulis dalam keluarga bentuk yang sama, bukan berarti semua bilangan real berada dalam keluarga tersebut.

Misal $(4+2\sqrt7)(3-\sqrt7)=-2+2\sqrt7$. Dari distribusi, konstanta $12-14=-2$, koefisien $-4+6=2$.

Jika $d$ bukan kuadrat integer, $\sqrt d$ irasional. Alasannya: jika $\sqrt d=p/q$ dengan integer positif relatif prima, $p^2=dq^2$. Eksponen setiap prima pada kiri genap, sedangkan pada kanan ada eksponen ganjil dari $d$ (syarat bukan kuadrat), kontradiksi. Faktorisasi prima unik dari Bab 0.2 mendasari bukti ini.

Konsekuensi keunikan: jika $a+b\sqrt d=c+e\sqrt d$, maka $a-c=(e-b)\sqrt d$. Jika $e-b\ne0$, akar menjadi rasional, mustahil. Jadi $b=e$, kemudian $a=c$. Tidak berlaku bila $d$ kuadrat: $1+2\sqrt9=7+0\sqrt9$.

Invers suatu bentuk nonnol adalah bilangan yang bila dikalikan menghasilkan 1. Tulis

```math
\frac1{a+b\sqrt d}=\frac{a-b\sqrt d}{a^2-db^2}.
```

Mengapa penyebut kanan tidak nol saat $d$ nonsquare dan bentuk kiri nonnol? Jika $b=0$, $a\ne0$ sehingga $a^2>0$. Jika $b\ne0$ dan $a^2-db^2=0$, maka $\sqrt d=|a/b|$ rasional, bertentangan dengan bukti sebelumnya. Jadi formula memang selalu berlaku untuk elemen nonnol keluarga itu. Bila $d$ kuadrat, bentuk tersebut rasional; invers dihitung langsung jika nilai tidak nol. Jangan menggunakan formula konjugat dengan penyebut nol.

Contoh:

```math
\frac1{6-2\sqrt5}=\frac{6+2\sqrt5}{36-20}=\frac{3+\sqrt5}8,
```

dan $(6-2\sqrt5)(3+\sqrt5)/8=1$.

Contoh dengan koefisien rasional: $\frac12+\frac13\sqrt5$ mempunyai hasil kali konjugat $\frac14-\frac59=-\frac{11}{36}$. Inversnya $-\frac{18}{11}+\frac{12}{11}\sqrt5$. Hasil kali konjugat dapat negatif; ia bukan kuadrat bilangan real. Untuk bentuk $1-\sqrt7$, invers $-(1+\sqrt7)/6$, suatu nilai negatif seperti yang diharapkan.

Klaim $a+b\sqrt d$ dengan $b\ne0$ irasional berlaku saat $a,b$ rasional dan $d$ bukan kuadrat. Klaim tersebut tidak otomatis diperluas pada setiap jumlah radikal berbeda tanpa pembuktian.

## 7. Rasionalkan pembilang juga, tetapi awasi cabangnya

R1 meminta latihan kedua arah. Untuk pembilang akar dikurangi konstanta, gunakan konjugat pembilang dan kalikan pembilang serta penyebut:

```math
\frac{\sqrt{5u+9}-3}{4}
=\frac{5u}{4(\sqrt{5u+9}+3)},\qquad u\ge-9/5.
```

Konjugat selalu positif. Untuk pembilang sum, konjugat bisa nol:

```math
\frac{\sqrt{4u+9}+3}{2}
=\frac{4u}{2(\sqrt{4u+9}-3)}\quad(u\ge-9/4,\ u\ne0).
```

Pada $u=0$, ekspresi asli 3; rumus kanan menjadi $0/0$. Laporkan cabang 3. Inilah alasan syarat perlu dicatat ketika rasionalisasi pembilang.

Jika $h\ne0$, radikan $x+kh$ dan $x$ berbeda untuk $k\ne0$; domain keduanya tetap nonnegatif. Contoh empat varian:

```math
\begin{aligned}
\frac{\sqrt{x+3h}-\sqrt x}{h}&=\frac3{\sqrt{x+3h}+\sqrt x},\\
\frac{\sqrt{x-2h}-\sqrt x}{h}&=\frac{-2}{\sqrt{x-2h}+\sqrt x},\\
\frac{\sqrt{x+4h}+\sqrt x}{h}&=\frac4{\sqrt{x+4h}-\sqrt x},\\
\frac{\sqrt{x-5h}+\sqrt x}{h}&=\frac{-5}{\sqrt{x-5h}-\sqrt x}.
\end{aligned}
```

Untuk tiap baris, radikan $x$ dan radikan yang digeser wajib nonnegatif; $h\ne0$ menjamin konjugat tak nol. Pada baris pertama, $(x+3h)-x=3h$ membatalkan $h$ yang diketahui nonnol. Ini bukan penghapusan sembarang. Empat bentuk ini akan berguna ketika mempelajari perubahan suatu fungsi, tetapi di sini hanya identitas aljabar.

### Latihan dua arah dengan pasangan akar

Untuk tiap ekspresi, kedua bentuk berikut setara pada domain tertera dan cabang yang ditulis. Ini contoh baru dari keluarga R1 hlm. 70.

| Asal | Penyebut dirasionalkan | Pembilang dirasionalkan | Domain |
|---|---|---|---|
| $\frac{\sqrt{2u}+\sqrt v}{\sqrt{2u}-\sqrt v}$ | $\frac{(\sqrt{2u}+\sqrt v)^2}{2u-v}$ | $\frac{2u-v}{(\sqrt{2u}-\sqrt v)^2}$ | $u,v\ge0,\ 2u\ne v$ |
| $\frac{\sqrt{u+3v}-\sqrt v}{\sqrt{u+3v}+\sqrt v}$ | $\frac{(\sqrt{u+3v}-\sqrt v)^2}{u+2v}$ | $\frac{u+2v}{(\sqrt{u+3v}+\sqrt v)^2}$ | $v\ge0,\ u+3v\ge0$; jumlah penyebut positif; rumus kiri tengah perlu $u+2v\ne0$; jika nol hasil asli 0 |
| $\frac{\sqrt{u+4}+\sqrt{u-4}}{\sqrt{u+4}-\sqrt{u-4}}$ | $\frac{(\sqrt{u+4}+\sqrt{u-4})^2}{8}$ | $\frac8{(\sqrt{u+4}-\sqrt{u-4})^2}$ | $u\ge4$ |
| $\frac{\sqrt{u-6}+\sqrt u}{\sqrt{u-6}-\sqrt u}$ | $-\frac{(\sqrt{u-6}+\sqrt u)^2}{6}$ | $-\frac6{(\sqrt{u-6}-\sqrt u)^2}$ | $u\ge6$ |
| $\frac{\sqrt{u+2v}-2}{5+\sqrt{u+2v}}$ | $\frac{(\sqrt{u+2v}-2)(5-\sqrt{u+2v})}{25-u-2v}$ | $\frac{u+2v-4}{(\sqrt{u+2v}+2)(5+\sqrt{u+2v})}$ | $u+2v\ge0$; rumus tengah kecuali 25, nilai asli $3/10$ saat 25 |
| $\frac{\sqrt{2u+v}+2u}{\sqrt{2u+v}}$ | $\frac{2u+v+2u\sqrt{2u+v}}{2u+v}$ | $\frac{2u+v-4u^2}{\sqrt{2u+v}(\sqrt{2u+v}-2u)}$ | $2u+v>0$; rumus kanan kecuali $u>0,\ 2u+v=4u^2$, nilai asli 2 di sana |

Ekspansi kuadrat pada kolom tengah boleh dilakukan dengan §4; bentuk faktor dipertahankan agar identitas mudah dilihat. Rasionalisasi pembilang tidak selalu lebih pendek, tetapi dapat menunjukkan sebuah selisih kuadrat yang sebelumnya tersembunyi.

## 8. Review sumber dan jembatan

R2 §9.6 meninjau lima keterampilan yang diperlukan kembali. Contoh orisinal:

1. $(3x^2/5y)^3=27x^6/(125y^3)$, $y\ne0$.
2. $(2x^3y)^2(-3xy^2)^3=-108x^9y^8$.
3. $(4u+1)^{-2}=1/(4u+1)^2$, $u\ne-1/4$.
4. $\sqrt{98u^7v^4}=7u^3v^2\sqrt{2u}$ bila $u\ge0$, tetapi domain asal juga membolehkan $u<0,v=0$; pada cabang itu nilai 0. Jika tidak ingin membatasi lebih dari asal, tulis cabang. Kasus $v=0$ membuat radikan nol, tidak berarti akar dari faktor negatif terpisah sah.
5. Penyebut $4+\sqrt x$ perlu perlakuan cabang $x=16$, seperti §5.

R1 menekankan positif, kuadrat, dan jarak. Untuk $a\ne0$, $a^2>0$ (tanda positif atau hasil kali dua negatif). Untuk $a=0$, $a^2=0$; klaim selalu positif untuk semua real salah. Dari definisi nilai mutlak berdasarkan tanda, $|-t|=|t|$, sehingga $|a-b|=|b-a|$: jarak tidak bergantung arah.

Dalam persamaan $|ax+b|=c$, $c<0$ mustahil; $c=0,a\ne0$ memberi satu solusi, $c>0,a\ne0$ memberi dua solusi $x=(c-b)/a$ dan $x=(-c-b)/a$. Jika $a=0$, semua real adalah solusi bila $|b|=c$ dan kosong bila tidak.

**Epistemologi:** penyederhanaan hanya mengubah bentuk berdasarkan identitas yang terbukti dan domain. Contoh numerik bukan bukti umum. Rasionalisasi adalah representasi alternatif, bukan perubahan bilangan. Saat sebuah langkah mempunyai prasyarat, pemeriksaan domain harus dibawa bersama ekspresi.

## 9. Latihan bertingkat (137 soal)

Kerjakan tanpa kunci terlebih dahulu. Nyatakan domain jika ada peubah; bentuk ekuivalen yang berbeda tetap benar apabila domain identik.

### Tingkat 1 — Penyederhanaan sebelum penjumlahan

1. Sederhanakan $2\sqrt{8}-3\sqrt{8}+1\sqrt{2}$.
2. Sederhanakan $3\sqrt{27}-4\sqrt{27}+2\sqrt{3}$.
3. Sederhanakan $4\sqrt{80}-5\sqrt{80}+3\sqrt{5}$.
4. Sederhanakan $5\sqrt{24}-6\sqrt{150}+4\sqrt{6}$.
5. Sederhanakan $6\sqrt{63}-7\sqrt{28}+1\sqrt{7}$.
6. Sederhanakan $7\sqrt{160}-3\sqrt{90}+2\sqrt{10}$.
7. Sederhanakan $8\sqrt{44}-4\sqrt{176}+3\sqrt{11}$.
8. Sederhanakan $2\sqrt{117}-5\sqrt{325}+4\sqrt{13}$.
9. Sederhanakan $3\sqrt{224}-6\sqrt{56}+1\sqrt{14}$.
10. Sederhanakan $4\sqrt{8}-7\sqrt{18}+2\sqrt{2}$.
11. Sederhanakan $5\sqrt{27}-3\sqrt{48}+3\sqrt{3}$.
12. Sederhanakan $6\sqrt{80}-4\sqrt{125}+4\sqrt{5}$.
13. Sederhanakan $7\sqrt{24}-5\sqrt{24}+1\sqrt{6}$.
14. Sederhanakan $8\sqrt{63}-6\sqrt{63}+2\sqrt{7}$.
15. Sederhanakan $2\sqrt{160}-7\sqrt{160}+3\sqrt{10}$.
16. Sederhanakan $3\sqrt{44}-3\sqrt{275}+4\sqrt{11}$.
17. Sederhanakan $4\sqrt{117}-4\sqrt{52}+1\sqrt{13}$.
18. Sederhanakan $5\sqrt{224}-5\sqrt{126}+2\sqrt{14}$.
19. Sederhanakan $2\sqrt{8}+2\sqrt{13}-1\sqrt{2}$.
20. Sederhanakan $3\sqrt{27}+3\sqrt{17}-2\sqrt{3}$.
21. Sederhanakan $4\sqrt{80}+4\sqrt{19}-3\sqrt{5}$.
22. Sederhanakan $5\sqrt{24}+5\sqrt{21}-1\sqrt{6}$.
23. Sederhanakan $6\sqrt{63}+2\sqrt{22}-2\sqrt{7}$.
24. Sederhanakan $7\sqrt{160}+3\sqrt{23}-3\sqrt{10}$.
25. Sederhanakan $8\sqrt{44}+4\sqrt{26}-1\sqrt{11}$.
26. Sederhanakan $9\sqrt{18}+5\sqrt{13}-2\sqrt{2}$.
27. Sederhanakan $10\sqrt{48}+2\sqrt{17}-3\sqrt{3}$.
28. Sederhanakan $11\sqrt{20}+3\sqrt{19}-1\sqrt{5}$.
29. Sederhanakan $12\sqrt{54}+4\sqrt{21}-2\sqrt{6}$.
30. Sederhanakan $13\sqrt{112}+5\sqrt{22}-3\sqrt{7}$.
31. Sederhanakan $14\sqrt{40}+2\sqrt{23}-1\sqrt{10}$.
32. Sederhanakan $15\sqrt{99}+3\sqrt{26}-2\sqrt{11}$.
### Tingkat 2 — Peubah, domain dan nilai mutlak

33. Untuk $x\ge0$, sederhanakan $2\sqrt{8x^3}-2x\sqrt{2x}$.
34. Untuk $x\ge0$, sederhanakan $3\sqrt{27x^3}-3x\sqrt{3x}$.
35. Untuk $x\ge0$, sederhanakan $4\sqrt{80x^3}-4x\sqrt{5x}$.
36. Untuk $x\ge0$, sederhanakan $5\sqrt{150x^3}-5x\sqrt{6x}$.
37. Untuk $x\ge0$, sederhanakan $6\sqrt{28x^3}-6x\sqrt{7x}$.
38. Untuk $x\ge0$, sederhanakan $7\sqrt{99x^3}-2x\sqrt{11x}$.
39. Untuk $x\ge0$, sederhanakan $8\sqrt{32x^3}-3x\sqrt{2x}$.
40. Untuk $x\ge0$, sederhanakan $9\sqrt{75x^3}-4x\sqrt{3x}$.
41. Untuk $x\ge0$, sederhanakan $10\sqrt{20x^3}-5x\sqrt{5x}$.
42. Untuk $x\ge0$, sederhanakan $11\sqrt{54x^3}-6x\sqrt{6x}$.
43. Untuk $x\ge0$, sederhanakan $12\sqrt{112x^3}-2x\sqrt{7x}$.
44. Untuk $x\ge0$, sederhanakan $13\sqrt{275x^3}-3x\sqrt{11x}$.
45. Untuk real $u$, sederhanakan $\sqrt{18u^2}-\sqrt{8u^2}$.
46. Untuk real $u$, sederhanakan $\sqrt{48u^2}-\sqrt{27u^2}$.
47. Untuk real $u$, sederhanakan $\sqrt{125u^2}-\sqrt{80u^2}$.
48. Untuk real $u$, sederhanakan $\sqrt{63u^2}-\sqrt{28u^2}$.
49. Untuk real $u$, sederhanakan $\sqrt{32u^2}-\sqrt{18u^2}$.
50. Untuk real $u$, sederhanakan $\sqrt{75u^2}-\sqrt{48u^2}$.
51. Untuk real $u$, sederhanakan $\sqrt{45u^2}-\sqrt{20u^2}$.
52. Untuk real $u$, sederhanakan $\sqrt{112u^2}-\sqrt{63u^2}$.
### Tingkat 3 — Distribusi produk dan kuadrat

53. Kalikan $\sqrt{2}(2\sqrt{2}-1)$.
54. Kalikan $\sqrt{3}(3\sqrt{3}-2)$.
55. Kalikan $\sqrt{5}(4\sqrt{5}-3)$.
56. Kalikan $\sqrt{6}(5\sqrt{6}-4)$.
57. Kalikan $\sqrt{7}(6\sqrt{7}-1)$.
58. Kalikan $\sqrt{2}(7\sqrt{2}-2)$.
59. Kalikan $\sqrt{3}(8\sqrt{3}-3)$.
60. Kalikan $\sqrt{5}(9\sqrt{5}-4)$.
61. Kalikan $\sqrt{6}(10\sqrt{6}-1)$.
62. Kalikan $\sqrt{7}(11\sqrt{7}-2)$.
63. Kalikan $(2+\sqrt{2})(3-\sqrt{2})$.
64. Kalikan $(3+2\sqrt{3})(4-2\sqrt{3})$.
65. Kalikan $(4+3\sqrt{5})(5-3\sqrt{5})$.
66. Kalikan $(5+4\sqrt{6})(6-\sqrt{6})$.
67. Kalikan $(6+\sqrt{7})(7-2\sqrt{7})$.
68. Kalikan $(7+2\sqrt{10})(3-3\sqrt{10})$.
69. Kalikan $(8+3\sqrt{2})(4-\sqrt{2})$.
70. Kalikan $(9+4\sqrt{3})(5-2\sqrt{3})$.
71. Kalikan $(2+\sqrt{5})(6-3\sqrt{5})$.
72. Kalikan $(3+2\sqrt{6})(7-\sqrt{6})$.
73. Kalikan $(4+3\sqrt{7})(3-2\sqrt{7})$.
74. Kalikan $(5+4\sqrt{10})(4-3\sqrt{10})$.
75. Kalikan $(6+\sqrt{2})(5-\sqrt{2})$.
76. Kalikan $(7+2\sqrt{3})(6-2\sqrt{3})$.
77. Kalikan $(8+3\sqrt{5})(7-3\sqrt{5})$.
78. Kalikan $(9+4\sqrt{6})(3-\sqrt{6})$.
79. Kalikan $(2+\sqrt{7})(4-2\sqrt{7})$.
80. Kalikan $(3+2\sqrt{10})(5-3\sqrt{10})$.
81. Kuadratkan $(2-\sqrt{2})^2$.
82. Kuadratkan $(3+2\sqrt{3})^2$.
83. Kuadratkan $(4-3\sqrt{5})^2$.
84. Kuadratkan $(5+4\sqrt{6})^2$.
85. Kuadratkan $(6-\sqrt{7})^2$.
86. Kuadratkan $(7+2\sqrt{2})^2$.
87. Kuadratkan $(8-3\sqrt{3})^2$.
88. Kuadratkan $(9+4\sqrt{5})^2$.
89. Kuadratkan $(10-\sqrt{6})^2$.
90. Kuadratkan $(11+2\sqrt{7})^2$.
91. Hitung $(3+\sqrt{2})(3-\sqrt{2})$.
92. Hitung $(4+2\sqrt{3})(4-2\sqrt{3})$.
93. Hitung $(5+3\sqrt{5})(5-3\sqrt{5})$.
94. Hitung $(6+4\sqrt{7})(6-4\sqrt{7})$.
95. Hitung $(7+\sqrt{2})(7-\sqrt{2})$.
96. Hitung $(8+2\sqrt{3})(8-2\sqrt{3})$.
97. Hitung $(9+3\sqrt{5})(9-3\sqrt{5})$.
98. Hitung $(10+4\sqrt{7})(10-4\sqrt{7})$.
### Tingkat 4 — Rasionalisasi dan pengayaan

99. Rasionalkan $\frac{2+\sqrt{2}}{4-\sqrt{2}}$.
100. Rasionalkan $\frac{3+2\sqrt{3}}{5+\sqrt{3}}$.
101. Rasionalkan $\frac{4+3\sqrt{5}}{6-\sqrt{5}}$.
102. Rasionalkan $\frac{5+\sqrt{6}}{7+\sqrt{6}}$.
103. Rasionalkan $\frac{6+2\sqrt{7}}{8-\sqrt{7}}$.
104. Rasionalkan $\frac{2+3\sqrt{10}}{9+\sqrt{10}}$.
105. Rasionalkan $\frac{3+\sqrt{11}}{4-\sqrt{11}}$.
106. Rasionalkan $\frac{4+2\sqrt{13}}{5+\sqrt{13}}$.
107. Rasionalkan $\frac{5+3\sqrt{2}}{6-\sqrt{2}}$.
108. Rasionalkan $\frac{6+\sqrt{3}}{7+\sqrt{3}}$.
109. Rasionalkan $\frac{2+2\sqrt{5}}{8-\sqrt{5}}$.
110. Rasionalkan $\frac{3+3\sqrt{6}}{9+\sqrt{6}}$.
111. Rasionalkan $\frac{4+\sqrt{7}}{4-\sqrt{7}}$.
112. Rasionalkan $\frac{5+2\sqrt{10}}{5+\sqrt{10}}$.
113. Rasionalkan $\frac{6+3\sqrt{11}}{6-\sqrt{11}}$.
114. Rasionalkan $\frac{2+\sqrt{13}}{7+\sqrt{13}}$.
115. Gabungkan $\sqrt{12x}+2\sqrt{27x}-\sqrt{48x}+3x$, $x\ge0$.
116. Gabungkan $3a\sqrt{45x}-5b\sqrt{20x}+2\sqrt{5x}$, $x\ge0$.
117. Gabungkan $3\sqrt{24xy}-\sqrt{54xy}+4\sqrt{150xy}$, $xy\ge0$.
118. Tentukan domain dan sederhanakan $\sqrt{7u^2}-\sqrt{7u^2}$.
119. Kalikan $(\sqrt5+3\sqrt7)(2\sqrt3-\sqrt{20})$.
120. Kalikan $(\sqrt3-\sqrt5)(2\sqrt7+3\sqrt{11})$.
121. Kuadratkan $(2u-\sqrt{6u})^2$ dengan $u\ge0$.
122. Kalikan $(\sqrt{3u}+2\sqrt v)(\sqrt{3u}-2\sqrt v)$.
123. Rasionalkan $\sqrt{10}/(\sqrt7+\sqrt3)$.
124. Rasionalkan $(2+\sqrt3)/(4-\sqrt7)$.
125. Rasionalkan $3/(5+\sqrt x)$ dengan seluruh domain asli.
126. Rasionalkan pembilang $(\sqrt{3x+16}-4)/5$.
127. Rasionalkan pembilang $(\sqrt{3x+16}+4)/5$.
128. Rasionalkan pembilang $(\sqrt{x+7h}-\sqrt x)/h$.
129. Rasionalkan pembilang $(\sqrt{x-3h}+\sqrt x)/h$.
130. Hitung $(2u^3/v^2)^4$, $v\ne0$.
131. Hitung $(3u^2v)^3(-2uv^3)^2$.
132. Tuliskan $(2u-3)^{-4}$ dengan eksponen positif.
133. Sederhanakan $\sqrt{72u^8v^5}$ untuk $v\ge0$.
134. Mengapa $\sqrt9+\sqrt{25}$ bukan $\sqrt{34}$?
135. Buktikan $|r-s|=|s-r|$.
136. Selesaikan $|4x-3|=9$.
137. Selesaikan $|0x+3|=3$ dan $|0x+3|=-3$.

## 10. Pembahasan latihan

1. Keluarkan faktor kuadrat: $(2\cdot2-3\cdot2+1)\sqrt{2}=-\sqrt{2}$.
2. Keluarkan faktor kuadrat: $(3\cdot3-4\cdot3+2)\sqrt{3}=-\sqrt{3}$.
3. Keluarkan faktor kuadrat: $(4\cdot4-5\cdot4+3)\sqrt{5}=-\sqrt{5}$.
4. Keluarkan faktor kuadrat: $(5\cdot2-6\cdot5+4)\sqrt{6}=-16\sqrt{6}$.
5. Keluarkan faktor kuadrat: $(6\cdot3-7\cdot2+1)\sqrt{7}=5\sqrt{7}$.
6. Keluarkan faktor kuadrat: $(7\cdot4-3\cdot3+2)\sqrt{10}=21\sqrt{10}$.
7. Keluarkan faktor kuadrat: $(8\cdot2-4\cdot4+3)\sqrt{11}=3\sqrt{11}$.
8. Keluarkan faktor kuadrat: $(2\cdot3-5\cdot5+4)\sqrt{13}=-15\sqrt{13}$.
9. Keluarkan faktor kuadrat: $(3\cdot4-6\cdot2+1)\sqrt{14}=\sqrt{14}$.
10. Keluarkan faktor kuadrat: $(4\cdot2-7\cdot3+2)\sqrt{2}=-11\sqrt{2}$.
11. Keluarkan faktor kuadrat: $(5\cdot3-3\cdot4+3)\sqrt{3}=6\sqrt{3}$.
12. Keluarkan faktor kuadrat: $(6\cdot4-4\cdot5+4)\sqrt{5}=8\sqrt{5}$.
13. Keluarkan faktor kuadrat: $(7\cdot2-5\cdot2+1)\sqrt{6}=5\sqrt{6}$.
14. Keluarkan faktor kuadrat: $(8\cdot3-6\cdot3+2)\sqrt{7}=8\sqrt{7}$.
15. Keluarkan faktor kuadrat: $(2\cdot4-7\cdot4+3)\sqrt{10}=-17\sqrt{10}$.
16. Keluarkan faktor kuadrat: $(3\cdot2-3\cdot5+4)\sqrt{11}=-5\sqrt{11}$.
17. Keluarkan faktor kuadrat: $(4\cdot3-4\cdot2+1)\sqrt{13}=5\sqrt{13}$.
18. Keluarkan faktor kuadrat: $(5\cdot4-5\cdot3+2)\sqrt{14}=7\sqrt{14}$.
19. Kelompok pertama dan terakhir: $3\sqrt{2}+2\sqrt{13}$; radikal lainnya tidak sejenis.
20. Kelompok pertama dan terakhir: $7\sqrt{3}+3\sqrt{17}$; radikal lainnya tidak sejenis.
21. Kelompok pertama dan terakhir: $13\sqrt{5}+4\sqrt{19}$; radikal lainnya tidak sejenis.
22. Kelompok pertama dan terakhir: $9\sqrt{6}+5\sqrt{21}$; radikal lainnya tidak sejenis.
23. Kelompok pertama dan terakhir: $16\sqrt{7}+2\sqrt{22}$; radikal lainnya tidak sejenis.
24. Kelompok pertama dan terakhir: $25\sqrt{10}+3\sqrt{23}$; radikal lainnya tidak sejenis.
25. Kelompok pertama dan terakhir: $15\sqrt{11}+4\sqrt{26}$; radikal lainnya tidak sejenis.
26. Kelompok pertama dan terakhir: $25\sqrt{2}+5\sqrt{13}$; radikal lainnya tidak sejenis.
27. Kelompok pertama dan terakhir: $37\sqrt{3}+2\sqrt{17}$; radikal lainnya tidak sejenis.
28. Kelompok pertama dan terakhir: $21\sqrt{5}+3\sqrt{19}$; radikal lainnya tidak sejenis.
29. Kelompok pertama dan terakhir: $34\sqrt{6}+4\sqrt{21}$; radikal lainnya tidak sejenis.
30. Kelompok pertama dan terakhir: $49\sqrt{7}+5\sqrt{22}$; radikal lainnya tidak sejenis.
31. Kelompok pertama dan terakhir: $27\sqrt{10}+2\sqrt{23}$; radikal lainnya tidak sejenis.
32. Kelompok pertama dan terakhir: $43\sqrt{11}+3\sqrt{26}$; radikal lainnya tidak sejenis.
33. $\sqrt{x^2}=x$ pada domain ini, sehingga $(4-2)x\sqrt{2x}=2x\sqrt{2x}$.
34. $\sqrt{x^2}=x$ pada domain ini, sehingga $(9-3)x\sqrt{3x}=6x\sqrt{3x}$.
35. $\sqrt{x^2}=x$ pada domain ini, sehingga $(16-4)x\sqrt{5x}=12x\sqrt{5x}$.
36. $\sqrt{x^2}=x$ pada domain ini, sehingga $(25-5)x\sqrt{6x}=20x\sqrt{6x}$.
37. $\sqrt{x^2}=x$ pada domain ini, sehingga $(12-6)x\sqrt{7x}=6x\sqrt{7x}$.
38. $\sqrt{x^2}=x$ pada domain ini, sehingga $(21-2)x\sqrt{11x}=19x\sqrt{11x}$.
39. $\sqrt{x^2}=x$ pada domain ini, sehingga $(32-3)x\sqrt{2x}=29x\sqrt{2x}$.
40. $\sqrt{x^2}=x$ pada domain ini, sehingga $(45-4)x\sqrt{3x}=41x\sqrt{3x}$.
41. $\sqrt{x^2}=x$ pada domain ini, sehingga $(20-5)x\sqrt{5x}=15x\sqrt{5x}$.
42. $\sqrt{x^2}=x$ pada domain ini, sehingga $(33-6)x\sqrt{6x}=27x\sqrt{6x}$.
43. $\sqrt{x^2}=x$ pada domain ini, sehingga $(48-2)x\sqrt{7x}=46x\sqrt{7x}$.
44. $\sqrt{x^2}=x$ pada domain ini, sehingga $(65-3)x\sqrt{11x}=62x\sqrt{11x}$.
45. $( 3-2)|u|\sqrt{2}=|u|\sqrt{2}$; nilai mutlak wajib.
46. $( 4-3)|u|\sqrt{3}=|u|\sqrt{3}$; nilai mutlak wajib.
47. $( 5-4)|u|\sqrt{5}=|u|\sqrt{5}$; nilai mutlak wajib.
48. $( 3-2)|u|\sqrt{7}=|u|\sqrt{7}$; nilai mutlak wajib.
49. $( 4-3)|u|\sqrt{2}=|u|\sqrt{2}$; nilai mutlak wajib.
50. $( 5-4)|u|\sqrt{3}=|u|\sqrt{3}$; nilai mutlak wajib.
51. $( 3-2)|u|\sqrt{5}=|u|\sqrt{5}$; nilai mutlak wajib.
52. $( 4-3)|u|\sqrt{7}=|u|\sqrt{7}$; nilai mutlak wajib.
53. Distribusi memberi $4-1\sqrt{2}$.
54. Distribusi memberi $9-2\sqrt{3}$.
55. Distribusi memberi $20-3\sqrt{5}$.
56. Distribusi memberi $30-4\sqrt{6}$.
57. Distribusi memberi $42-1\sqrt{7}$.
58. Distribusi memberi $14-2\sqrt{2}$.
59. Distribusi memberi $24-3\sqrt{3}$.
60. Distribusi memberi $45-4\sqrt{5}$.
61. Distribusi memberi $60-1\sqrt{6}$.
62. Distribusi memberi $77-2\sqrt{7}$.
63. Konstanta $2\cdot3+2\cdot1\cdot(-1)=4$; koefisien akar $2\cdot(-1)+1\cdot3=1$. Hasil $4+\sqrt{2}$.
64. Konstanta $3\cdot4+3\cdot2\cdot(-2)=0$; koefisien akar $3\cdot(-2)+2\cdot4=2$. Hasil $2\sqrt{3}$.
65. Konstanta $4\cdot5+5\cdot3\cdot(-3)=-25$; koefisien akar $4\cdot(-3)+3\cdot5=3$. Hasil $-25+3\sqrt{5}$.
66. Konstanta $5\cdot6+6\cdot4\cdot(-1)=6$; koefisien akar $5\cdot(-1)+4\cdot6=19$. Hasil $6+19\sqrt{6}$.
67. Konstanta $6\cdot7+7\cdot1\cdot(-2)=28$; koefisien akar $6\cdot(-2)+1\cdot7=-5$. Hasil $28-5\sqrt{7}$.
68. Konstanta $7\cdot3+10\cdot2\cdot(-3)=-39$; koefisien akar $7\cdot(-3)+2\cdot3=-15$. Hasil $-39-15\sqrt{10}$.
69. Konstanta $8\cdot4+2\cdot3\cdot(-1)=26$; koefisien akar $8\cdot(-1)+3\cdot4=4$. Hasil $26+4\sqrt{2}$.
70. Konstanta $9\cdot5+3\cdot4\cdot(-2)=21$; koefisien akar $9\cdot(-2)+4\cdot5=2$. Hasil $21+2\sqrt{3}$.
71. Konstanta $2\cdot6+5\cdot1\cdot(-3)=-3$; koefisien akar $2\cdot(-3)+1\cdot6=0$. Hasil $-3$.
72. Konstanta $3\cdot7+6\cdot2\cdot(-1)=9$; koefisien akar $3\cdot(-1)+2\cdot7=11$. Hasil $9+11\sqrt{6}$.
73. Konstanta $4\cdot3+7\cdot3\cdot(-2)=-30$; koefisien akar $4\cdot(-2)+3\cdot3=1$. Hasil $-30+\sqrt{7}$.
74. Konstanta $5\cdot4+10\cdot4\cdot(-3)=-100$; koefisien akar $5\cdot(-3)+4\cdot4=1$. Hasil $-100+\sqrt{10}$.
75. Konstanta $6\cdot5+2\cdot1\cdot(-1)=28$; koefisien akar $6\cdot(-1)+1\cdot5=-1$. Hasil $28-\sqrt{2}$.
76. Konstanta $7\cdot6+3\cdot2\cdot(-2)=30$; koefisien akar $7\cdot(-2)+2\cdot6=-2$. Hasil $30-2\sqrt{3}$.
77. Konstanta $8\cdot7+5\cdot3\cdot(-3)=11$; koefisien akar $8\cdot(-3)+3\cdot7=-3$. Hasil $11-3\sqrt{5}$.
78. Konstanta $9\cdot3+6\cdot4\cdot(-1)=3$; koefisien akar $9\cdot(-1)+4\cdot3=3$. Hasil $3+3\sqrt{6}$.
79. Konstanta $2\cdot4+7\cdot1\cdot(-2)=-6$; koefisien akar $2\cdot(-2)+1\cdot4=0$. Hasil $-6$.
80. Konstanta $3\cdot5+10\cdot2\cdot(-3)=-45$; koefisien akar $3\cdot(-3)+2\cdot5=1$. Hasil $-45+\sqrt{10}$.
81. Gunakan suku silang $2ab$: $6-4\sqrt{2}$.
82. Gunakan suku silang $2ab$: $21+12\sqrt{3}$.
83. Gunakan suku silang $2ab$: $61-24\sqrt{5}$.
84. Gunakan suku silang $2ab$: $121+40\sqrt{6}$.
85. Gunakan suku silang $2ab$: $43-12\sqrt{7}$.
86. Gunakan suku silang $2ab$: $57+28\sqrt{2}$.
87. Gunakan suku silang $2ab$: $91-48\sqrt{3}$.
88. Gunakan suku silang $2ab$: $161+72\sqrt{5}$.
89. Gunakan suku silang $2ab$: $106-20\sqrt{6}$.
90. Gunakan suku silang $2ab$: $149+44\sqrt{7}$.
91. $a^2-(b\sqrt d)^2=9-2=7$.
92. $a^2-(b\sqrt d)^2=16-12=4$.
93. $a^2-(b\sqrt d)^2=25-45=-20$.
94. $a^2-(b\sqrt d)^2=36-112=-76$.
95. $a^2-(b\sqrt d)^2=49-2=47$.
96. $a^2-(b\sqrt d)^2=64-12=52$.
97. $a^2-(b\sqrt d)^2=81-45=36$.
98. $a^2-(b\sqrt d)^2=100-112=-12$.
99. Kalikan konjugat $4+\sqrt{2}$. Hasil $\frac{10+6\sqrt{2}}{14}$ (boleh sederhanakan faktor integer).
100. Kalikan konjugat $5-\sqrt{3}$. Hasil $\frac{9+7\sqrt{3}}{22}$ (boleh sederhanakan faktor integer).
101. Kalikan konjugat $6+\sqrt{5}$. Hasil $\frac{39+22\sqrt{5}}{31}$ (boleh sederhanakan faktor integer).
102. Kalikan konjugat $7-\sqrt{6}$. Hasil $\frac{29+2\sqrt{6}}{43}$ (boleh sederhanakan faktor integer).
103. Kalikan konjugat $8+\sqrt{7}$. Hasil $\frac{62+22\sqrt{7}}{57}$ (boleh sederhanakan faktor integer).
104. Kalikan konjugat $9-\sqrt{10}$. Hasil $\frac{-12+25\sqrt{10}}{71}$ (boleh sederhanakan faktor integer).
105. Kalikan konjugat $4+\sqrt{11}$. Hasil $\frac{23+7\sqrt{11}}{5}$ (boleh sederhanakan faktor integer).
106. Kalikan konjugat $5-\sqrt{13}$. Hasil $\frac{-6+6\sqrt{13}}{12}$ (boleh sederhanakan faktor integer).
107. Kalikan konjugat $6+\sqrt{2}$. Hasil $\frac{36+23\sqrt{2}}{34}$ (boleh sederhanakan faktor integer).
108. Kalikan konjugat $7-\sqrt{3}$. Hasil $\frac{39+\sqrt{3}}{46}$ (boleh sederhanakan faktor integer).
109. Kalikan konjugat $8+\sqrt{5}$. Hasil $\frac{26+18\sqrt{5}}{59}$ (boleh sederhanakan faktor integer).
110. Kalikan konjugat $9-\sqrt{6}$. Hasil $\frac{9+24\sqrt{6}}{75}$ (boleh sederhanakan faktor integer).
111. Kalikan konjugat $4+\sqrt{7}$. Hasil $\frac{23+8\sqrt{7}}{9}$ (boleh sederhanakan faktor integer).
112. Kalikan konjugat $5-\sqrt{10}$. Hasil $\frac{5+5\sqrt{10}}{15}$ (boleh sederhanakan faktor integer).
113. Kalikan konjugat $6+\sqrt{11}$. Hasil $\frac{69+24\sqrt{11}}{25}$ (boleh sederhanakan faktor integer).
114. Kalikan konjugat $7-\sqrt{13}$. Hasil $\frac{1+5\sqrt{13}}{36}$ (boleh sederhanakan faktor integer).
115. $2\sqrt{3x}+6\sqrt{3x}-4\sqrt{3x}+3x=4\sqrt{3x}+3x$.
116. $(9a-10b+2)\sqrt{5x}$.
117. $(6-3+20)\sqrt{6xy}=23\sqrt{6xy}$.
118. Semua real $u$, hasil 0. Domain tetap semua real.
119. $2\sqrt{15}-10+6\sqrt{21}-6\sqrt{35}$.
120. $2\sqrt{21}+3\sqrt{33}-2\sqrt{35}-3\sqrt{55}$.
121. $4u^2-4u\sqrt{6u}+6u$.
122. $3u-4v$ pada domain $u,v\ge0$.
123. $(\sqrt{70}-\sqrt{30})/4$.
124. $(8+4\sqrt3+2\sqrt7+\sqrt{21})/9$.
125. $3(5-\sqrt x)/(25-x)$ untuk $x\ge0,x\ne25$; pada 25 nilainya $3/10$.
126. $3x/[5(\sqrt{3x+16}+4)]$ untuk $x\ge-16/3$.
127. $3x/[5(\sqrt{3x+16}-4)]$ untuk $x\ge-16/3,x\ne0$; pada nol $8/5$.
128. $7/(\sqrt{x+7h}+\sqrt x)$; $h\ne0,x\ge0,x+7h\ge0$.
129. $-3/(\sqrt{x-3h}-\sqrt x)$; $h\ne0,x\ge0,x-3h\ge0$.
130. $16u^{12}/v^8$.
131. $108u^8v^9$.
132. $1/(2u-3)^4$ untuk $u\ne3/2$.
133. $6u^4v^2\sqrt{2v}$.
134. Kiri 8, kuadratnya 64, sedangkan kanan kuadratnya 34. Satu noncontoh cukup menolak identitas umum.
135. $s-r=-(r-s)$ dan $|-t|=|t|$ dari definisi nilai mutlak.
136. $4x-3=\pm9$, sehingga $x=3$ atau $x=-3/2$.
137. Pertama semua real; kedua kosong karena nilai mutlak nonnegatif.

## 11. Evaluasi penguasaan (25 soal)

Kerjakan secara mandiri; syarat lulus yang disarankan 80% serta tanpa kesalahan kritis domain/tanda. Bila perlu ulangi bagian remediasi.

1. Temukan invers dari $6-\sqrt{2}$ dan cek dengan produk.
2. Temukan invers dari $7-2\sqrt{3}$ dan cek dengan produk.
3. Temukan invers dari $8-3\sqrt{5}$ dan cek dengan produk.
4. Temukan invers dari $9-\sqrt{6}$ dan cek dengan produk.
5. Temukan invers dari $10-2\sqrt{7}$ dan cek dengan produk.
6. Temukan invers dari $11-3\sqrt{2}$ dan cek dengan produk.
7. Temukan invers dari $12-\sqrt{3}$ dan cek dengan produk.
8. Temukan invers dari $13-2\sqrt{5}$ dan cek dengan produk.
9. Temukan invers dari $14-3\sqrt{6}$ dan cek dengan produk.
10. Temukan invers dari $15-\sqrt{7}$ dan cek dengan produk.
11. Sederhanakan $3\sqrt{8}-1\sqrt{2}+1$.
12. Sederhanakan $4\sqrt{27}-2\sqrt{3}+1$.
13. Sederhanakan $5\sqrt{80}-3\sqrt{5}+1$.
14. Sederhanakan $6\sqrt{175}-4\sqrt{7}+1$.
15. Sederhanakan $7\sqrt{8}-5\sqrt{2}+1$.
16. Sederhanakan $8\sqrt{27}-1\sqrt{3}+1$.
17. Sederhanakan $9\sqrt{80}-2\sqrt{5}+1$.
18. Sederhanakan $10\sqrt{175}-3\sqrt{7}+1$.
19. Kalikan $(\sqrt6+2\sqrt{11})(3\sqrt5-\sqrt{24})$.
20. Kalikan $(\sqrt2-\sqrt7)(4\sqrt3+2\sqrt{13})$.
21. Kuadratkan $(4u+\sqrt{3u})^2$, $u\ge0$.
22. Kalikan $(2\sqrt{5u}+3\sqrt v)(2\sqrt{5u}-3\sqrt v)$.
23. Rasionalkan $\sqrt{11}/(\sqrt{10}+\sqrt2)$.
24. Rasionalkan $(3+\sqrt5)/(5-\sqrt3)$.
25. Rasionalkan $5/(6+\sqrt x)$ pada seluruh domain asli.

## 12. Pembahasan evaluasi (buka sesudah selesai)

1. $\frac{6+\sqrt{2}}{34}$. Produk pembilang dan bentuk asli adalah $34$, sehingga hasilnya 1.
2. $\frac{7+2\sqrt{3}}{37}$. Produk pembilang dan bentuk asli adalah $37$, sehingga hasilnya 1.
3. $\frac{8+3\sqrt{5}}{19}$. Produk pembilang dan bentuk asli adalah $19$, sehingga hasilnya 1.
4. $\frac{9+\sqrt{6}}{75}$. Produk pembilang dan bentuk asli adalah $75$, sehingga hasilnya 1.
5. $\frac{10+2\sqrt{7}}{72}$. Produk pembilang dan bentuk asli adalah $72$, sehingga hasilnya 1.
6. $\frac{11+3\sqrt{2}}{103}$. Produk pembilang dan bentuk asli adalah $103$, sehingga hasilnya 1.
7. $\frac{12+\sqrt{3}}{141}$. Produk pembilang dan bentuk asli adalah $141$, sehingga hasilnya 1.
8. $\frac{13+2\sqrt{5}}{149}$. Produk pembilang dan bentuk asli adalah $149$, sehingga hasilnya 1.
9. $\frac{14+3\sqrt{6}}{142}$. Produk pembilang dan bentuk asli adalah $142$, sehingga hasilnya 1.
10. $\frac{15+\sqrt{7}}{218}$. Produk pembilang dan bentuk asli adalah $218$, sehingga hasilnya 1.
11. $1+5\sqrt{2}$ dari faktor kuadrat dan distribusi.
12. $1+10\sqrt{3}$ dari faktor kuadrat dan distribusi.
13. $1+17\sqrt{5}$ dari faktor kuadrat dan distribusi.
14. $1+26\sqrt{7}$ dari faktor kuadrat dan distribusi.
15. $1+9\sqrt{2}$ dari faktor kuadrat dan distribusi.
16. $1+23\sqrt{3}$ dari faktor kuadrat dan distribusi.
17. $1+34\sqrt{5}$ dari faktor kuadrat dan distribusi.
18. $1+47\sqrt{7}$ dari faktor kuadrat dan distribusi.
19. $3\sqrt{30}-12+6\sqrt{55}-4\sqrt{66}$.
20. $4\sqrt6+2\sqrt{26}-4\sqrt{21}-2\sqrt{91}$.
21. $16u^2+8u\sqrt{3u}+3u$.
22. $20u-9v$, $u,v\ge0$.
23. $(\sqrt{110}-\sqrt{22})/8$.
24. $(15+5\sqrt5+3\sqrt3+\sqrt{15})/22$.
25. $5(6-\sqrt x)/(36-x)$ untuk $x\ge0,x\ne36$; pada 36 nilainya $5/12$.

## 13. Ringkasan dan remediasi

Jika salah mengumpulkan radikan, kembali ke §§1–2; jika suku silang hilang, §3–4; jika konjugat nol atau domain berubah, §§5–7; jika salah menyimpulkan tanda, §8. Berikutnya [Bab 3.4 A](ch03-04a-radical-equations.md): bagaimana akar menghasilkan persamaan dengan calon semu.
