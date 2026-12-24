# Bab 4.1 F — Pembagian polinomial dan identitas jumlah berhingga

**Prasyarat:** operasi polinomial Bab 3.1, faktor Bab 3.2, domain dan pecahan rasional Bab 4.1 A–E.

## 1. Tiga objek yang tidak boleh tertukar

Saat membagi 47 oleh 6, kita dapat menulis $47=6\cdot7+5$. Hasil bagi bulat 7, sisa 5; hasil bagi rasional adalah $47/6=7+5/6$. Ketiganya berbeda. Pada polinomial kita akan mencari pasangan polinomial hasil bagi dan sisa, bukan sekadar angka pendekatan.

- **Dividend** (bilangan atau ekspresi yang dibagi), **divisor** (pembagi), berasal dari keluarga Latin *dividere* (membagi). Keduanya memberi peran, bukan jenis polinomial tertentu.
- **Quotient** (hasil bagi), melalui Latin *quotiens*, berapa kali. Dalam pembagian Euclid polinomial, ini adalah bagian polinomialnya.
- **Remainder** (sisa), dari *remain*, keluarga Latin *remanere*, tertinggal. Bukan galat pendekatan.
- **Long division** (pembagian bersusun): nama prosedur dengan langkah berulang dan pencatatan posisi suku. Algoritme adalah petunjuk efektif yang memiliki alasan penghentian.
- **Leading term** (suku utama): suku berpangkat tertinggi dalam satu peubah setelah bentuk baku dan suku sejenis digabungkan.

Epistemologi: untuk membuktikan pembagian tidak cukup menyebut bahwa proses serupa dengan aritmetika. Kita harus membuktikan aturan sisa, penghentian, dan keunikan yang sesuai dengan derajat polinomial.

## 2. Membagi dengan monomial

Distribusi invers memberi, jika $M\ne0$,

$$\frac{A+B-C}{M}=\frac A M+\frac B M-\frac C M.$$

Pembagi yang sama berlaku pada **semua** suku. Misal

$$\frac{18x^5-12x^3+9x^2}{-6x^2}=-3x^3+2x-\frac32,\qquad x\ne0.$$

Pangkat dikurangi dan koefisien dibagi. Tanda negatif di pembagi mengubah tanda setiap suku, bukan hanya yang pertama. Jika eksponen pembilang lebih kecil, hasil tidak otomatis polinomial:

$$\frac{14x^3+7x-21}{7x^2}=2x+\frac1x-\frac3{x^2},\quad x\ne0.$$

Untuk beberapa peubah, contoh

$$\frac{15a^4b^2-9a^2b^4+6ab}{3a^2b}=5a^2b-3b^3+\frac2a,\quad a,b\ne0.$$

Meskipun pembentuk akhir tak memiliki denominator $b$, larangan $b=0$ tidak hilang. Pembagi konstanta 4 tidak menimbulkan larangan peubah; contoh $(6x^2-3x+7)/4=(3/2)x^2-(3/4)x+7/4$. Pembagi nol tetap tidak diperbolehkan. 

## 3. Menyiapkan susunan

Misalkan kita membagi $3x^3+2x-7$ dengan $x+2$. Susun $3x^3+0x^2+2x-7$. Nol di tengah bukan data tambahan; ia hanya penanda posisi. Jika mengurangkan $3x^3+6x^2$, kita harus mengurangkan semuanya, termasuk $+6x^2$:

$$3x^3+0x^2+2x-7-(3x^3+6x^2)=-6x^2+2x-7.$$

Kesalahan umum: mengubah tanda suku pertama saja, atau mengurangkan suku yang berlainan derajat. Gunakan kolom pangkat yang sejajar.

## 4. Pembagian bersusun langkah demi langkah

Bagilah $P=3x^3+2x-7$ dengan $D=x+2$.

| Sisa berjalan | Bagi suku utama | Kalikan pembagi | Sisa berikutnya |
|---|---|---|---|
| $3x^3+0x^2+2x-7$ | $3x^2$ | $3x^3+6x^2$ | $-6x^2+2x-7$ |
| $-6x^2+2x-7$ | $-6x$ | $-6x^2-12x$ | $14x-7$ |
| $14x-7$ | $14$ | $14x+28$ | $-35$ |

Penulisan bersusun dengan posisi yang sama:

```text
                   3x^2 - 6x + 14
x + 2 ) 3x^3 + 0x^2 + 2x - 7
        -(3x^3 + 6x^2)
               -6x^2 + 2x - 7
             -(-6x^2 -12x)
                       14x - 7
                     -(14x +28)
                            -35
```

Karena derajat −35 adalah 0, kurang dari derajat $D$ yaitu 1, berhenti. Hasil:

$$P=(x+2)(3x^2-6x+14)-35,\qquad
\frac P{x+2}=3x^2-6x+14-\frac{35}{x+2},\quad x\ne-2.$$

Perkalian balik menghasilkan $3x^3+(6-6)x^2+(14-12)x+28-35$. Identitas polinomial berlaku juga ketika $x=-2$; pecahan tidak. Sisa bukan harus positif atau nilai absolutnya kecil. Justru derajat merupakan ukuran penghentian.

Pembagi dengan koefisien utama bukan 1: $(6x^2-5x+8)/(2x-1)$. Bagi $6x^2$ oleh $2x$ mendapat $3x$; kurangi $6x^2-3x$, tersisa $-2x+8$. Bagi $-2x$ oleh $2x$ mendapat $-1$; kurangi $-2x+1$, tersisa 7. Maka $Q=3x-1,\ R=7$, domain $x\ne1/2$. Koefisien pecahan juga sah: membagi $x^2+1$ oleh $2x$ memberi $Q=x/2,\ R=1$.

Jika $P=2x+1$ dan $D=x^2+3$, sejak awal derajat lebih kecil, jadi $Q=0,\ R=P$. Jika $P=0$, $Q=R=0$. Jika $D$ konstanta nonnol, sisa nol karena setiap suku dapat dibagi. Jika derajat sama, hasil bagi konstanta, sisa boleh nonnol. 

Untuk contoh tinggi dengan suku hilang, $(2x^6-3x^5+1)/(2x-3)$ memberi satu suku $x^5$ dan sisa 1. Jangan mengisi pangkat hilang dengan angka selain nol. Untuk pembagi kuadrat, sisa dapat linear. Misal $P=(x^2-4)(2x+3)+5x-1$; lubang domain asal $x=\pm2$ tetap ada jika bagian sisa disederhanakan lebih lanjut.

## 5. Teorema pembagian dan mengapa berhenti

Bekerjalah pada polinomial satu peubah berkoefisien rasional atau real. Untuk setiap polinomial $P$ dan $D\ne0$ terdapat pasangan unik $Q,R$ sehingga

$$P=DQ+R,\qquad R=0\ \text{atau}\ \deg R<\deg D.$$

**Eksistensi.** Mulai $Q=0,R=P$. Jika $\deg R\ge\deg D$, tulis suku utama $R$ sebagai $a x^m$, dan suku utama $D$ sebagai $b x^n$. Tentukan $T=(a/b)x^{m-n}$. Karena $b\ne0$, ini polinomial. Ganti $Q$ oleh $Q+T$ dan $R$ oleh $R-DT$. Identitas tetap berlaku: $D(Q+T)+(R-DT)=DQ+R=P$. Suku tertinggi tepat hilang, sehingga sisa nol atau derajatnya turun. Derajat nonnol adalah bilangan bulat nonnegatif; penurunan tidak dapat berlangsung selamanya.

**Keunikan.** Jika $P=DQ_1+R_1=DQ_2+R_2$, maka $D(Q_1-Q_2)=R_2-R_1$. Bila $Q_1\ne Q_2$, ruas kiri berderajat minimal $\deg D$ oleh hukum derajat produk. Ruas kanan nol atau berderajat kurang dari $\deg D$. Mustahil. Jadi $Q_1=Q_2$ dan $R_1=R_2$.

**Batas kelas:** di bilangan bulat, koefisien $a/b$ tidak harus bulat. Contoh $x/(2x)$ memiliki hasil bagi $1/2$, bukan polinomial koefisien bulat. Teorema ini membutuhkan pembagian koefisien nonnol tersedia. Bentuk $x^{-1}$ bukan polinomial; algoritme ini bukan aturan universal untuk setiap ekspresi.

## 6. Sisa, faktor, dan akar

Untuk $D=x-c$, sisa berupa konstanta atau nol. Substitusi $x=c$ ke identitas $P=(x-c)Q+R$ memberi $P(c)=R$. Ini **teorema sisa**, bukan substitusi ke pecahan yang tak terdefinisi.

Contoh $P=2x^3+x-4$ pada $c=2$ memberi sisa $16+2-4=14$. Jika $P(c)=0$, persis $x-c$ membagi $P$ tanpa sisa. Sebaliknya jika faktor $x-c$ hadir, substitusi menghasilkan nol. Ini **teorema faktor**.

Polinomial nonnol derajat $n$ memiliki paling banyak $n$ akar real berbeda: jika ada satu akar $c$, faktorkan $P=(x-c)Q$, $\deg Q=n-1$. Akar lainnya harus akar $Q$. Induksi dari konstanta nonnol membuktikan klaim. Polinomial nol dikecualikan. 

Konsekuensi: jika dua polinomial bersepakat pada tak hingga titik, selisihnya nol, sehingga identitas dapat dibuktikan dengan argumen polinomial, tetapi beberapa substitusi saja tidak cukup. Inilah alasan simbolik mengapa $\sqrt x$ tidak dapat menjadi pecahan polinomial di seluruh $x>0$: bila $P/Q=\sqrt x$ di sana, $P^2=xQ^2$ sebagai identitas. Derajat kiri genap, kanan ganjil. Kontradiksi.

## 7. Identitas hasil bagi dan jumlah geometri

Dari perhitungan selisih kuadrat, $(u^2-v^2)/(u-v)=u+v$ untuk $u\ne v$. Untuk pangkat tiga, kalikan $(u-v)(u^2+uv+v^2)$. Suku tengah saling meniadakan, menyisakan $u^3-v^3$. Pangkat empat sama caranya: hasil polinomial $u^3+u^2v+uv^2+v^3$. 

Untuk integer $n\ge1$, definisikan $S=u^{n-1}+u^{n-2}v+\cdots+v^{n-1}$. Kalikan $uS$ dan $vS$. Setiap suku selain awal $u^n$ pada $uS$ berpasangan identik dengan suku selain akhir $v^n$ pada $vS$. Ini **peniadaan teleskopik**: istilah yang mengacu pada bagian-bagian yang saling menutup seperti tabung teleskop; yang hilang adalah pasangan penjumlahan berlawanan, bukan pencoretan suku dalam pecahan.

$$u^n-v^n=(u-v)\sum_{j=0}^{n-1}u^{n-1-j}v^j.$$

Identitas berlaku untuk semua real. Setelah membagi, harus $u\ne v$. Pada $u=v$, polinomial hasil bernilai $nu^{n-1}$ (untuk $n=1$ langsung 1), namun pecahan asli tidak memiliki nilai. 

Ambil $u=r,v=1$. Jumlah **geometri berhingga** (masing-masing suku didapat mengalikan rasio tetap) $1+r+\dots+r^{n-1}=(r^n-1)/(r-1)$ untuk $r\ne1$; untuk $r=1$, jumlahnya $n$. Tidak ada klaim konvergensi deret tak berhingga. Jika $n$ ganjil, pilih $v=-1$ sehingga $(r^n+1)/(r+1)=r^{n-1}-r^{n-2}+\cdots-r+1$, $r\ne-1$. Untuk $n$ genap, pembagian $r^n+1$ oleh $r+1$ menyisakan 2 berdasarkan teorema sisa. Contoh $n=3,5$ dapat dibuktikan dengan mengalikan balik masing-masing bentuk $r^2-r+1$ dan $r^4-r^3+r^2-r+1$.

## 8. Identitas rasional dengan dua peubah dan lingkaran

Kombinasi denominator konjugat, misalnya

$$\frac1{3u+2v}-\frac1{3u-2v}=\frac{-4v}{9u^2-4v^2},\qquad 3u\ne\pm2v.$$

Dari penyamaan denominator, numerator adalah $(3u-2v)-(3u+2v)$. Untuk penjumlahan numerator berubah menjadi $6u$. Bentuk dengan koefisien atau peubah berbeda juga tunduk pada aturan yang sama:

$$\frac{4u}{u+3}-\frac{2u+1}{3u-2}=\frac{10u^2-15u-3}{(u+3)(3u-2)},\quad u\ne-3,2/3.$$

$$\frac2{4u-v}+\frac{u}{u+2v}=\frac{4u^2-uv+2u+4v}{(4u-v)(u+2v)},\quad 4u\ne v,\ u\ne-2v.$$

**Parameter** (besaran yang memilih anggota keluarga) di sini adalah bilangan real $t$. Definisikan pasangan

$$X(t)=\frac{1-t^2}{1+t^2},\qquad Y(t)=\frac{2t}{1+t^2}.$$

Penyebut $1+t^2\ge1$ tidak pernah nol untuk real. Kuadratkan dan jumlahkan:

$$X^2+Y^2=\frac{1-2t^2+t^4+4t^2}{(1+t^2)^2}=1.$$

Maka setiap pasangan ini berada di lingkaran satuan (persamaan jarak kuadrat akan diperluas di geometri). Jika $X\ne-1$, $t=Y/(1+X)$ dan substitusi kembali memberi pasangan tersebut. Titik $(-1,0)$ tidak dicapai oleh $t$ real berhingga karena $1+X=2/(1+t^2)>0$. Jadi ini cara memilih pasangan, bukan klaim semua titik terwakili tanpa pengecualian. Untuk $t=2$, hasil $(-3/5,4/5)$; kedua kuadrat berjumlah 1.

## 9. Review sebelum latihan

- Produk: $(x^2-16)/(x-1)\cdot(x-1)/(x+4)=x-4$, $x\ne1,-4$.
- Jumlah: $1/(x+2)+3/(x-2)=(4x+4)/(x^2-4)$, $x\ne\pm2$.
- Persamaan: $1/(x-5)+1/(x+5)=12/(x^2-25)$ memberi $2x=12$, $x=6$ sah.
- Model: bilangan yang sama dikurangi dari pembilang dan penyebut $7/11$ agar menjadi $1/3$. $(7-k)/(11-k)=1/3$ memberi $21-3k=11-k$, $k=5$, cek $2/6=1/3$, $k\ne11$. Bukan selalu operasi yang menjaga nilai.
- Pecahan kompleks: $\frac{1+1/x}{1-1/x}=(x+1)/(x-1)$ pada $x\ne0,1$.

Kredit: R2 Ellis–Burzynski §8.10 hlm. 618–628, jawaban hlm. 652–653; R1 Serge Lang, Basic Mathematics Bab 1 §6 hlm. 42–51 (khusus identitas hlm. 48–50; model dan persamaan sebelumnya di Bab 1.3 A–B). Bukti pembagian, keunikan, akar, parameter dan batas domain merupakan penjelasan orisinal; soal berikut tidak disalin.

## 10. Latihan bertingkat (125 soal)

Butir 1–36: bagilah setiap suku dengan monomial. Butir 37–104: temukan hasil bagi dan sisa menggunakan pembagian bersusun, tulis minimal satu langkah, cek identitas dan domain. Butir 105–125: identitas, persamaan, dan review.

1. $\\dfrac{4 x^{2} - 3 x + 1}{- 3 x}$

2. $\\dfrac{5 x^{3} - 5 x^{2} + 2}{4 x^{2}}$

3. $\\dfrac{6 x^{4} - 4}{- 5 x^{3}}$

4. $\\dfrac{7 x^{5} - 9 x + 4}{6}$

5. $\\dfrac{8 x^{6} - 11 x^{2} + 5}{- 2 x}$

6. $\\dfrac{9 x - 7}{3 x^{2}}$

7. $\\dfrac{10 x^{2} - 15 x + 7}{- 4 x^{3}}$

8. $\\dfrac{11 x^{3} - 17 x^{2} + 8}{5}$

9. $\\dfrac{12 x^{4} - 10}{- 6 x}$

10. $\\dfrac{13 x^{5} - 21 x + 10}{2 x^{2}}$

11. $\\dfrac{14 x^{6} - 23 x^{2} + 11}{- 3 x^{3}}$

12. $\\dfrac{15 x - 13}{4}$

13. $\\dfrac{16 x^{2} - 27 x + 13}{- 5 x}$

14. $\\dfrac{17 x^{3} - 29 x^{2} + 14}{6 x^{2}}$

15. $\\dfrac{18 x^{4} - 16}{- 2 x^{3}}$

16. $\\dfrac{19 x^{5} - 33 x + 16}{3}$

17. $\\dfrac{20 x^{6} - 35 x^{2} + 17}{- 4 x}$

18. $\\dfrac{21 x - 19}{5 x^{2}}$

19. $\\dfrac{22 x^{2} - 39 x + 19}{- 6 x^{3}}$

20. $\\dfrac{23 x^{3} - 41 x^{2} + 20}{2}$

21. $\\dfrac{24 x^{4} - 22}{- 3 x}$

22. $\\dfrac{25 x^{5} - 45 x + 22}{4 x^{2}}$

23. $\\dfrac{26 x^{6} - 47 x^{2} + 23}{- 5 x^{3}}$

24. $\\dfrac{27 x - 25}{6}$

25. $\\dfrac{2 a^{3} b^{2} - 3 a b^{3} + 3 b}{- 3 a^{2} b^{2}}$

26. $\\dfrac{3 a^{4} b^{2} - 4 a b^{4} + 3 b}{4 a^{3} b}$

27. $\\dfrac{4 a^{5} b^{2} - 5 a b^{2} + 3 b}{- 5 a b^{2}}$

28. $\\dfrac{5 a^{2} b^{2} - 6 a b^{3} + 3 b}{2 a^{2} b}$

29. $\\dfrac{6 a^{3} b^{2} - 7 a b^{4} + 3 b}{- 3 a^{3} b^{2}}$

30. $\\dfrac{7 a^{4} b^{2} - 8 a b^{2} + 3 b}{4 a b}$

31. $\\dfrac{8 a^{5} b^{2} - 9 a b^{3} + 3 b}{- 5 a^{2} b^{2}}$

32. $\\dfrac{9 a^{2} b^{2} - 10 a b^{4} + 3 b}{2 a^{3} b}$

33. $\\dfrac{10 a^{3} b^{2} - 11 a b^{2} + 3 b}{- 3 a b^{2}}$

34. $\\dfrac{11 a^{4} b^{2} - 12 a b^{3} + 3 b}{4 a^{2} b}$

35. $\\dfrac{12 a^{5} b^{2} - 13 a b^{4} + 3 b}{- 5 a^{3} b^{2}}$

36. $\\dfrac{13 a^{2} b^{2} - 14 a b^{2} + 3 b}{2 a b}$

37. $\\dfrac{- 2 x^{4} - 2 x^{3} - x^{2} - 6 x - 3}{2 x^{2} - 2 x + 3}$

38. $\\dfrac{3 x^{6} + 4 x^{3} - 4 x^{2} - 4 x + 1}{3 x^{3} + 3 x + 4}$

39. $\\dfrac{- 16 x^{5} + 16 x^{4} + 4 x - 2}{4 x - 4}$

40. $\\dfrac{\frac{5 x^{7}}{2} + \frac{25 x^{6}}{2} + 15 x^{5} + x^{3} + 7 x^{2} + 17 x + 11}{x^{2} + 5 x + 6}$

41. $\\dfrac{- 4 x^{3} + 12 x - 4}{2 x^{3} - 6 x + 2}$

42. $\\dfrac{21 x^{3} + 58 x^{2} + 18 x - 9}{3 x + 7}$

43. $\\dfrac{- 16 x^{5} + 4 x^{4} - 28 x^{3} + 3 x^{2} - 14 x + 2}{4 x^{2} - x + 4}$

44. $\\dfrac{\frac{x^{7}}{3} + \frac{2 x^{5}}{3} - \frac{x^{4}}{3} + x^{3} - 5 x^{2} - 8 x + 4}{x^{3} + 2 x + 5}$

45. $\\dfrac{- 4 x^{6} + 6 x^{5} - 2 x^{2} + 7 x - 6}{2 x - 3}$

46. $\\dfrac{\frac{9 x^{3}}{2} - 5 x - 4}{3 x^{2} + 4 x + 2}$

47. $\\dfrac{- \frac{16 x^{5}}{3} + 4 x^{4} + \frac{8 x^{3}}{3} - 7 x^{2} + 8 x - 1}{4 x^{3} - 5 x + 3}$

48. $\\dfrac{5 x^{4} + 30 x^{3} + 2 x^{2} + 12 x - 4}{x + 6}$

49. $\\dfrac{- 6 x^{6} + 21 x^{5} - 15 x^{4} + 6 x^{3} - 19 x^{2} + 6 x + 5}{2 x^{2} - 7 x + 5}$

50. $\\dfrac{7 x^{8} + \frac{7 x^{6}}{3} + 14 x^{5} - 9 x^{4} + 6 x^{3} - 4 x^{2} - 16 x + 13}{3 x^{3} + x + 6}$

51. $\\dfrac{- 40 x^{2} + 12 x + 4}{4 x - 2}$

52. $\\dfrac{\frac{x^{4}}{2} + \frac{x^{3}}{2} - \frac{5 x^{2}}{2} - 5 x - 4}{x^{2} + 3 x + 3}$

53. $\\dfrac{- \frac{4 x^{6}}{3} + \frac{8 x^{4}}{3} - \frac{8 x^{3}}{3} + 2 x^{2}}{2 x^{3} - 4 x + 4}$

54. $\\dfrac{9 x^{5} + 15 x^{4} + 3 x^{2} + 8 x + 3}{3 x + 5}$

55. $\\dfrac{- 8 x^{7} + 12 x^{6} - 12 x^{5} + 8 x^{3} - 4 x^{2} - 2 x + 14}{4 x^{2} - 6 x + 6}$

56. $\\dfrac{\frac{14 x^{4}}{3} - 2 x^{3} + \frac{98 x^{2}}{3} - \frac{14 x}{3} - 4}{x^{3} + 7 x + 2}$

57. $\\dfrac{- 12 x^{3} + x + 1}{2 x - 1}$

58. $\\dfrac{\frac{21 x^{5}}{2} + 7 x^{4} + 8 x^{3} - 4 x^{2} - 7 x + 1}{3 x^{2} + 2 x + 4}$

59. $\\dfrac{- \frac{32 x^{7}}{3} + 8 x^{5} - \frac{52 x^{4}}{3} + 4 x^{3} + 5 x^{2} - 8 x + 7}{4 x^{3} - 3 x + 5}$

60. $\\dfrac{x^{6} + 4 x^{5} + 2 x + 4}{x + 4}$

61. $\\dfrac{- 4 x^{2} + 10 x - 4}{2 x^{2} - 5 x + 2}$

62. $\\dfrac{3 x^{5} + 6 x^{4} + 3 x^{3} + 14 x^{2} - 2}{3 x^{3} + 6 x + 3}$

63. $\\dfrac{- 16 x^{4} + 28 x^{3} + 12 x^{2} - 21 x + 2}{4 x - 7}$

64. $\\dfrac{\frac{5 x^{6}}{2} + \frac{5 x^{5}}{2} + \frac{25 x^{4}}{2} - 3 x^{3} - 2 x^{2} - 13 x + 4}{x^{2} + x + 5}$

65. $\\dfrac{- 4 x^{8} + 4 x^{6} - 12 x^{5} - 4 x^{4} + 4 x^{3} + 6 x^{2} - 16 x + 12}{2 x^{3} - 2 x + 6}$

66. $\\dfrac{18 x^{2} + 12 x - 6}{3 x + 3}$

67. $\\dfrac{- 16 x^{4} + 16 x^{3} - 16 x^{2} + 2 x - 1}{4 x^{2} - 4 x + 3}$

68. $\\dfrac{\frac{x^{6}}{3} + \frac{8 x^{4}}{3} + \frac{4 x^{3}}{3} + 4 x^{2} + 4 x - 1}{x^{3} + 5 x + 4}$

69. $\\dfrac{- 4 x^{5} + 12 x^{4} + 4 x^{2} - 10 x - 6}{2 x - 6}$

70. $\\dfrac{\frac{9 x^{7}}{2} + \frac{21 x^{6}}{2} + 9 x^{5} + 9 x^{3} + 27 x^{2} + 33 x + 13}{3 x^{2} + 7 x + 6}$

71. $\\dfrac{- \frac{52 x^{4}}{3} - 8 x^{3} + \frac{13 x^{2}}{3} - \frac{20 x}{3} - 4}{4 x^{3} - x + 2}$

72. $\\dfrac{5 x^{3} + 8 x^{2} - 5 x - 6}{x + 2}$

73. $\\dfrac{- 6 x^{5} + 9 x^{4} - 14 x^{3} + 3 x^{2} - 6 x}{2 x^{2} - 3 x + 4}$

74. $\\dfrac{7 x^{7} + \frac{28 x^{5}}{3} + \frac{35 x^{4}}{3} + 3 x^{3} - x^{2} + 4 x + 6}{3 x^{3} + 4 x + 5}$

75. $\\dfrac{- 32 x^{6} + 40 x^{5} + 4 x^{2} + 3 x - 8}{4 x - 5}$

76. $\\dfrac{\frac{5 x^{3}}{2} + 13 x^{2} - 7 x - 4}{x^{2} + 6 x + 2}$

77. $\\dfrac{- \frac{4 x^{5}}{3} + 6 x^{4} + \frac{8 x^{3}}{3} - 21 x^{2} + 16 x - 3}{2 x^{3} - 7 x + 3}$

78. $\\dfrac{9 x^{4} + 3 x^{3} - 9 x^{2} - 3 x - 2}{3 x + 1}$

79. $\\dfrac{- 8 x^{6} + 4 x^{5} - 10 x^{4} - 8 x^{3} + 8 x^{2} - 14 x + 7}{4 x^{2} - 2 x + 5}$

80. $\\dfrac{\frac{5 x^{8}}{3} + 5 x^{6} + 10 x^{5} - x^{4} + 2 x^{3} - 4 x^{2} + 11}{x^{3} + 3 x + 6}$

81. $\\dfrac{- 12 x^{2} + 20 x + 8}{2 x - 4}$

82. $\\dfrac{\frac{21 x^{4}}{2} + \frac{41 x^{3}}{2} + \frac{25 x^{2}}{2} - x - 2}{3 x^{2} + 5 x + 3}$

83. $\\dfrac{- \frac{32 x^{6}}{3} + 24 x^{4} - \frac{32 x^{3}}{3} - 10 x^{2} + 8 x + 2}{4 x^{3} - 6 x + 4}$

84. $\\dfrac{x^{5} + 7 x^{4} + 3 x^{2} + 22 x + 3}{x + 7}$

85. $\\dfrac{- 2 x^{7} + x^{6} - 6 x^{5} - 6 x^{3} + 7 x^{2} - 22 x + 12}{2 x^{2} - x + 6}$

86. $\\dfrac{- 3 x^{4} - 6 x^{3} - 2 x^{2} - 6 x - 4}{3 x^{3} + 2 x + 2}$

87. $\\dfrac{- 16 x^{3} + 8 x^{2} - x + 5}{4 x - 3}$

88. $\\dfrac{\frac{5 x^{5}}{2} + 10 x^{4} + 10 x^{3} + x - 1}{x^{2} + 4 x + 4}$

89. $\\dfrac{2 x - 2}{2 x^{3} + 2}$

90. $\\dfrac{- 6 x^{4} + 3 x - 5}{3 x^{4} + 2}$

91. $\\dfrac{4 x}{4 x^{2} + 2}$

92. $\\dfrac{- 20 x^{3} + 5 x - 7}{5 x^{3} + 2}$

93. $\\dfrac{6 x + 2}{6 x^{4} + 2}$

94. $\\dfrac{- 42 x^{2} + 7 x - 9}{7 x^{2} + 2}$

95. $\\dfrac{8 x + 4}{8 x^{3} + 2}$

96. $\\dfrac{- 72 x^{4} + 9 x - 11}{9 x^{4} + 2}$

97. $\\dfrac{3 x^{7} - 2 x^{6} - 3}{3 x - 2}$

98. $\\dfrac{4 x^{8} + 3 x^{7} - 2}{4 x + 3}$

99. $\\dfrac{2 x^{6} - 4 x^{5} - 1}{2 x - 4}$

100. $\\dfrac{3 x^{7} + 5 x^{6}}{3 x + 5}$

101. $\\dfrac{4 x^{8} - 6 x^{7} + 1}{4 x - 6}$

102. $\\dfrac{2 x^{6} + 7 x^{5} + 2}{2 x + 7}$

103. $\\dfrac{3 x^{7} - 8 x^{6} + 3}{3 x - 8}$

104. $\\dfrac{4 x^{8} + 9 x^{7} + 4}{4 x + 9}$

105. Selesaikan $(4x-3)/(2x+5)=3$.

106. Selesaikan $(5-3x)/(x+4)=-2/3$.

107. Selesaikan $x/(x-6)=7/4$.

108. Selesaikan $3x+7=(5x-1)/4$.

109. Selesaikan $1-5x/(2x+3)=-4$.

110. Selesaikan $(3-4x)/7=(2x+5)/(-3)$.

111. Selesaikan $(8-9x)/5=1+(2-x)/3$.

112. Selesaikan $(4x+3)/(x-5)+2/7=0$.

113. Selesaikan $(3-5x)/4=(x-2)/6+8$.

114. Buktikan $(z^7-1)/(z-1)=1+z+\cdots+z^6$ pada domain asli.

115. Sederhanakan $(u^5-v^5)/(u-v)$ dan tentukan titik terlarang.

116. Cari hasil bagi dan sisa $(w^8+1)$ dibagi $(w+1)$.

117. Hitung $1+3+3^2+\cdots+3^7$.

118. Buktikan $1/(u+4v)+1/(u-4v)=2u/(u^2-16v^2)$.

119. Hitung $(X,Y)$ dari parameter lingkaran pada $t=-3$.

120. Cari parameter untuk titik $(3/5,-4/5)$.

121. Sederhanakan $\frac{x^2-25}{x+3}\frac{x+3}{x-5}$.

122. Sederhanakan $2/(x+4)+3/(x-4)$.

123. Selesaikan $1/(x-7)+1/(x+7)=20/(x^2-49)$.

124. Kurangi bilangan sama dari 9/15 agar menjadi 1/4.

125. Sederhanakan $\frac{2+3/x}{1-4/x}$.

## 11. Pembahasan latihan

1. $- \frac{4 x}{3} + 1 - \frac{1}{3 x}$, domain $- 3 x\\ne0$.

2. $\frac{5 x}{4} - \frac{5}{4} + \frac{1}{2 x^{2}}$, domain $4 x^{2}\\ne0$.

3. $- \frac{6 x}{5} + \frac{4}{5 x^{3}}$, domain $- 5 x^{3}\\ne0$.

4. $\frac{7 x^{5}}{6} - \frac{3 x}{2} + \frac{2}{3}$, domain $6\\ne0$.

5. $- 4 x^{5} + \frac{11 x}{2} - \frac{5}{2 x}$, domain $- 2 x\\ne0$.

6. $\frac{3}{x} - \frac{7}{3 x^{2}}$, domain $3 x^{2}\\ne0$.

7. $- \frac{5}{2 x} + \frac{15}{4 x^{2}} - \frac{7}{4 x^{3}}$, domain $- 4 x^{3}\\ne0$.

8. $\frac{11 x^{3}}{5} - \frac{17 x^{2}}{5} + \frac{8}{5}$, domain $5\\ne0$.

9. $- 2 x^{3} + \frac{5}{3 x}$, domain $- 6 x\\ne0$.

10. $\frac{13 x^{3}}{2} - \frac{21}{2 x} + \frac{5}{x^{2}}$, domain $2 x^{2}\\ne0$.

11. $- \frac{14 x^{3}}{3} + \frac{23}{3 x} - \frac{11}{3 x^{3}}$, domain $- 3 x^{3}\\ne0$.

12. $\frac{15 x}{4} - \frac{13}{4}$, domain $4\\ne0$.

13. $- \frac{16 x}{5} + \frac{27}{5} - \frac{13}{5 x}$, domain $- 5 x\\ne0$.

14. $\frac{17 x}{6} - \frac{29}{6} + \frac{7}{3 x^{2}}$, domain $6 x^{2}\\ne0$.

15. $- 9 x + \frac{8}{x^{3}}$, domain $- 2 x^{3}\\ne0$.

16. $\frac{19 x^{5}}{3} - 11 x + \frac{16}{3}$, domain $3\\ne0$.

17. $- 5 x^{5} + \frac{35 x}{4} - \frac{17}{4 x}$, domain $- 4 x\\ne0$.

18. $\frac{21}{5 x} - \frac{19}{5 x^{2}}$, domain $5 x^{2}\\ne0$.

19. $- \frac{11}{3 x} + \frac{13}{2 x^{2}} - \frac{19}{6 x^{3}}$, domain $- 6 x^{3}\\ne0$.

20. $\frac{23 x^{3}}{2} - \frac{41 x^{2}}{2} + 10$, domain $2\\ne0$.

21. $- 8 x^{3} + \frac{22}{3 x}$, domain $- 3 x\\ne0$.

22. $\frac{25 x^{3}}{4} - \frac{45}{4 x} + \frac{11}{2 x^{2}}$, domain $4 x^{2}\\ne0$.

23. $- \frac{26 x^{3}}{5} + \frac{47}{5 x} - \frac{23}{5 x^{3}}$, domain $- 5 x^{3}\\ne0$.

24. $\frac{9 x}{2} - \frac{25}{6}$, domain $6\\ne0$.

25. $- \frac{2 a}{3} + \frac{b}{a} - \frac{1}{a^{2} b}$, domain $- 3 a^{2} b^{2}\\ne0$.

26. $\frac{3 a b}{4} - \frac{b^{3}}{a^{2}} + \frac{3}{4 a^{3}}$, domain $4 a^{3} b\\ne0$.

27. $- \frac{4 a^{4}}{5} + 1 - \frac{3}{5 a b}$, domain $- 5 a b^{2}\\ne0$.

28. $\frac{5 b}{2} - \frac{3 b^{2}}{a} + \frac{3}{2 a^{2}}$, domain $2 a^{2} b\\ne0$.

29. $-2 + \frac{7 b^{2}}{3 a^{2}} - \frac{1}{a^{3} b}$, domain $- 3 a^{3} b^{2}\\ne0$.

30. $\frac{7 a^{3} b}{4} - 2 b + \frac{3}{4 a}$, domain $4 a b\\ne0$.

31. $- \frac{8 a^{3}}{5} + \frac{9 b}{5 a} - \frac{3}{5 a^{2} b}$, domain $- 5 a^{2} b^{2}\\ne0$.

32. $\frac{9 b}{2 a} - \frac{5 b^{3}}{a^{2}} + \frac{3}{2 a^{3}}$, domain $2 a^{3} b\\ne0$.

33. $- \frac{10 a^{2}}{3} + \frac{11}{3} - \frac{1}{a b}$, domain $- 3 a b^{2}\\ne0$.

34. $\frac{11 a^{2} b}{4} - \frac{3 b^{2}}{a} + \frac{3}{4 a^{2}}$, domain $4 a^{2} b\\ne0$.

35. $- \frac{12 a^{2}}{5} + \frac{13 b^{2}}{5 a^{2}} - \frac{3}{5 a^{3} b}$, domain $- 5 a^{3} b^{2}\\ne0$.

36. $\frac{13 a b}{2} - 7 b + \frac{3}{2 a}$, domain $2 a b\\ne0$.

37. $Q=- x^{2} - 2 x - 1,\ R=- 2 x$. Cek $P=DQ+R$; domain $2 x^{2} - 2 x + 3\\ne0$.

38. $Q=x^{3} - x,\ R=1 - x^{2}$. Cek $P=DQ+R$; domain $3 x^{3} + 3 x + 4\\ne0$.

39. $Q=1 - 4 x^{4},\ R=2$. Cek $P=DQ+R$; domain $4 x - 4\\ne0$.

40. $Q=\frac{5 x^{5}}{2} + x + 2,\ R=x - 1$. Cek $P=DQ+R$; domain $x^{2} + 5 x + 6\\ne0$.

41. $Q=-2,\ R=0$. Cek $P=DQ+R$; domain $2 x^{3} - 6 x + 2\\ne0$.

42. $Q=7 x^{2} + 3 x - 1,\ R=-2$. Cek $P=DQ+R$; domain $3 x + 7\\ne0$.

43. $Q=- 4 x^{3} - 3 x,\ R=2 - 2 x$. Cek $P=DQ+R$; domain $4 x^{2} - x + 4\\ne0$.

44. $Q=\frac{x^{4}}{3} - 2 x + 1,\ R=- x^{2} - 1$. Cek $P=DQ+R$; domain $x^{3} + 2 x + 5\\ne0$.

45. $Q=- 2 x^{5} - x + 2,\ R=0$. Cek $P=DQ+R$; domain $2 x - 3\\ne0$.

46. $Q=\frac{3 x}{2} - 2,\ R=0$. Cek $P=DQ+R$; domain $3 x^{2} + 4 x + 2\\ne0$.

47. $Q=- \frac{4 x^{2}}{3} + x - 1,\ R=2 x^{2} + 2$. Cek $P=DQ+R$; domain $4 x^{3} - 5 x + 3\\ne0$.

48. $Q=5 x^{3} + 2 x,\ R=-4$. Cek $P=DQ+R$; domain $x + 6\\ne0$.

49. $Q=- 3 x^{4} + 3 x + 1,\ R=- 2 x$. Cek $P=DQ+R$; domain $2 x^{2} - 7 x + 5\\ne0$.

50. $Q=\frac{7 x^{5}}{3} - 3 x + 2,\ R=1 - x^{2}$. Cek $P=DQ+R$; domain $3 x^{3} + x + 6\\ne0$.

51. $Q=- 10 x - 2,\ R=0$. Cek $P=DQ+R$; domain $4 x - 2\\ne0$.

52. $Q=\frac{x^{2}}{2} - x - 1,\ R=x - 1$. Cek $P=DQ+R$; domain $x^{2} + 3 x + 3\\ne0$.

53. $Q=- \frac{2 x^{3}}{3},\ R=2 x^{2}$. Cek $P=DQ+R$; domain $2 x^{3} - 4 x + 4\\ne0$.

54. $Q=3 x^{4} + x + 1,\ R=-2$. Cek $P=DQ+R$; domain $3 x + 5\\ne0$.

55. $Q=- 2 x^{5} + 2 x + 2,\ R=2 - 2 x$. Cek $P=DQ+R$; domain $4 x^{2} - 6 x + 6\\ne0$.

56. $Q=\frac{14 x}{3} - 2,\ R=0$. Cek $P=DQ+R$; domain $x^{3} + 7 x + 2\\ne0$.

57. $Q=- 6 x^{2} - 3 x - 1,\ R=0$. Cek $P=DQ+R$; domain $2 x - 1\\ne0$.

58. $Q=\frac{7 x^{3}}{2} - 2 x,\ R=x + 1$. Cek $P=DQ+R$; domain $3 x^{2} + 2 x + 4\\ne0$.

59. $Q=- \frac{8 x^{4}}{3} - x + 1,\ R=2 x^{2} + 2$. Cek $P=DQ+R$; domain $4 x^{3} - 3 x + 5\\ne0$.

60. $Q=x^{5} + 2,\ R=-4$. Cek $P=DQ+R$; domain $x + 4\\ne0$.

61. $Q=-2,\ R=0$. Cek $P=DQ+R$; domain $2 x^{2} - 5 x + 2\\ne0$.

62. $Q=x^{2} + 2 x - 1,\ R=1 - x^{2}$. Cek $P=DQ+R$; domain $3 x^{3} + 6 x + 3\\ne0$.

63. $Q=- 4 x^{3} + 3 x,\ R=2$. Cek $P=DQ+R$; domain $4 x - 7\\ne0$.

64. $Q=\frac{5 x^{4}}{2} - 3 x + 1,\ R=x - 1$. Cek $P=DQ+R$; domain $x^{2} + x + 5\\ne0$.

65. $Q=- 2 x^{5} - 2 x + 2,\ R=2 x^{2}$. Cek $P=DQ+R$; domain $2 x^{3} - 2 x + 6\\ne0$.

66. $Q=6 x - 2,\ R=0$. Cek $P=DQ+R$; domain $3 x + 3\\ne0$.

67. $Q=- 4 x^{2} - 1,\ R=2 - 2 x$. Cek $P=DQ+R$; domain $4 x^{2} - 4 x + 3\\ne0$.

68. $Q=\frac{x^{3}}{3} + x,\ R=- x^{2} - 1$. Cek $P=DQ+R$; domain $x^{3} + 5 x + 4\\ne0$.

69. $Q=- 2 x^{4} + 2 x + 1,\ R=0$. Cek $P=DQ+R$; domain $2 x - 6\\ne0$.

70. $Q=\frac{3 x^{5}}{2} + 3 x + 2,\ R=x + 1$. Cek $P=DQ+R$; domain $3 x^{2} + 7 x + 6\\ne0$.

71. $Q=- \frac{13 x}{3} - 2,\ R=0$. Cek $P=DQ+R$; domain $4 x^{3} - x + 2\\ne0$.

72. $Q=5 x^{2} - 2 x - 1,\ R=-4$. Cek $P=DQ+R$; domain $x + 2\\ne0$.

73. $Q=- 3 x^{3} - x,\ R=- 2 x$. Cek $P=DQ+R$; domain $2 x^{2} - 3 x + 4\\ne0$.

74. $Q=\frac{7 x^{4}}{3} + 1,\ R=1 - x^{2}$. Cek $P=DQ+R$; domain $3 x^{3} + 4 x + 5\\ne0$.

75. $Q=- 8 x^{5} + x + 2,\ R=2$. Cek $P=DQ+R$; domain $4 x - 5\\ne0$.

76. $Q=\frac{5 x}{2} - 2,\ R=0$. Cek $P=DQ+R$; domain $x^{2} + 6 x + 2\\ne0$.

77. $Q=- \frac{2 x^{2}}{3} + 3 x - 1,\ R=2 x^{2}$. Cek $P=DQ+R$; domain $2 x^{3} - 7 x + 3\\ne0$.

78. $Q=3 x^{3} - 3 x,\ R=-2$. Cek $P=DQ+R$; domain $3 x + 1\\ne0$.

79. $Q=- 2 x^{4} - 2 x + 1,\ R=2 - 2 x$. Cek $P=DQ+R$; domain $4 x^{2} - 2 x + 5\\ne0$.

80. $Q=\frac{5 x^{5}}{3} - x + 2,\ R=- x^{2} - 1$. Cek $P=DQ+R$; domain $x^{3} + 3 x + 6\\ne0$.

81. $Q=- 6 x - 2,\ R=0$. Cek $P=DQ+R$; domain $2 x - 4\\ne0$.

82. $Q=\frac{7 x^{2}}{2} + x - 1,\ R=x + 1$. Cek $P=DQ+R$; domain $3 x^{2} + 5 x + 3\\ne0$.

83. $Q=- \frac{8 x^{3}}{3} + 2 x,\ R=2 x^{2} + 2$. Cek $P=DQ+R$; domain $4 x^{3} - 6 x + 4\\ne0$.

84. $Q=x^{4} + 3 x + 1,\ R=-4$. Cek $P=DQ+R$; domain $x + 7\\ne0$.

85. $Q=- x^{5} - 3 x + 2,\ R=- 2 x$. Cek $P=DQ+R$; domain $2 x^{2} - x + 6\\ne0$.

86. $Q=- x - 2,\ R=0$. Cek $P=DQ+R$; domain $3 x^{3} + 2 x + 2\\ne0$.

87. $Q=- 4 x^{2} - x - 1,\ R=2$. Cek $P=DQ+R$; domain $4 x - 3\\ne0$.

88. $Q=\frac{5 x^{3}}{2},\ R=x - 1$. Cek $P=DQ+R$; domain $x^{2} + 4 x + 4\\ne0$.

89. $Q=0,\ R=2 x - 2$. Cek $P=DQ+R$; domain $2 x^{3} + 2\\ne0$.

90. $Q=-2,\ R=3 x - 1$. Cek $P=DQ+R$; domain $3 x^{4} + 2\\ne0$.

91. $Q=0,\ R=4 x$. Cek $P=DQ+R$; domain $4 x^{2} + 2\\ne0$.

92. $Q=-4,\ R=5 x + 1$. Cek $P=DQ+R$; domain $5 x^{3} + 2\\ne0$.

93. $Q=0,\ R=6 x + 2$. Cek $P=DQ+R$; domain $6 x^{4} + 2\\ne0$.

94. $Q=-6,\ R=7 x + 3$. Cek $P=DQ+R$; domain $7 x^{2} + 2\\ne0$.

95. $Q=0,\ R=8 x + 4$. Cek $P=DQ+R$; domain $8 x^{3} + 2\\ne0$.

96. $Q=-8,\ R=9 x + 5$. Cek $P=DQ+R$; domain $9 x^{4} + 2\\ne0$.

97. $Q=x^{6},\ R=-3$. Cek $P=DQ+R$; domain $3 x - 2\\ne0$.

98. $Q=x^{7},\ R=-2$. Cek $P=DQ+R$; domain $4 x + 3\\ne0$.

99. $Q=x^{5},\ R=-1$. Cek $P=DQ+R$; domain $2 x - 4\\ne0$.

100. $Q=x^{6},\ R=0$. Cek $P=DQ+R$; domain $3 x + 5\\ne0$.

101. $Q=x^{7},\ R=1$. Cek $P=DQ+R$; domain $4 x - 6\\ne0$.

102. $Q=x^{5},\ R=2$. Cek $P=DQ+R$; domain $2 x + 7\\ne0$.

103. $Q=x^{6},\ R=3$. Cek $P=DQ+R$; domain $3 x - 8\\ne0$.

104. $Q=x^{7},\ R=4$. Cek $P=DQ+R$; domain $4 x + 9\\ne0$.

105. $4x-3=6x+15$, $x=-9$, sah karena $2x+5=-13\ne0$.

106. $15-9x=-2x-8$, $x=23/7$, sah.

107. $4x=7x-42$, $x=14$, sah.

108. $12x+28=5x-1$, $x=-29/7$.

109. $5=5x/(2x+3)$, $2x+3=x$, $x=-3$, sah.

110. $-9+12x=14x+35$, $x=-22$.

111. $24-27x=25-5x$, $x=-1/22$.

112. $28x+21+2x-10=0$, $x=-11/30$, sah.

113. $9-15x=2x-4+96$, $x=-83/17$.

114. Kalikan $z-1$; semua pasangan tengah gugur, tersisa $z^7-1$. Domain $z\ne1$.

115. $u^4+u^3v+u^2v^2+uv^3+v^4$ untuk $u\ne v$; perkalian balik membuktikan.

116. Sisa 2 dari $P(-1)$; hasil bagi $w^7-w^6+w^5-w^4+w^3-w^2+w-1$. Domain pecahan $w\ne-1$.

117. $(3^8-1)/2=3280$.

118. Gabungkan pembilang $(u-4v)+(u+4v)$; domain $u\ne\pm4v$.

119. $(-4/5,-3/5)$; jumlah kuadrat 1.

120. $t=Y/(1+X)=-1/2$; substitusi memberi titik lagi.

121. $x+5$, $x\ne-3,5$.

122. $(5x+4)/(x^2-16)$, $x\ne\pm4$.

123. $2x=20$, $x=10$ sah.

124. $(9-k)/(15-k)=1/4$ memberi $36-4k=15-k$, $k=7$; cek $2/8=1/4$.

125. $(2x+3)/(x-4)$, $x\ne0,4$.

## 12. Evaluasi penguasaan (25 soal)

Temukan hasil bagi, sisa dan domain untuk 1–18; sisanya sesuai instruksi. Kerjakan tanpa melihat kunci.

1. $\\dfrac{2 x^{4} + x - 1}{2 x^{2} + 2}$

2. $\\dfrac{\frac{9 x^{6}}{2} - \frac{3 x^{3}}{2} + 2 x^{2} - 5}{3 x^{3} + 3}$

3. $\\dfrac{8 x^{5} + 8 x^{4} - 12 x - 8}{4 x + 4}$

4. $\\dfrac{\frac{5 x^{3}}{2} - 4 x^{2} + \frac{25 x}{2} - 19}{x^{2} + 5}$

5. $\\dfrac{6 x^{5} - 10 x^{3} + 19 x^{2} - 29}{2 x^{3} + 6}$

6. $\\dfrac{\frac{21 x^{4}}{2} + \frac{7 x^{3}}{2} - 18 x - 3}{3 x + 1}$

7. $\\dfrac{16 x^{6} + 8 x^{4} - 28 x^{2} + 3 x - 13}{4 x^{2} + 2}$

8. $\\dfrac{\frac{9 x^{4}}{2} - 8 x^{3} + \frac{27 x}{2} - 23}{x^{3} + 3}$

9. $\\dfrac{10 x^{3} + 20 x^{2} - 18 x - 34}{2 x + 4}$

10. $\\dfrac{\frac{33 x^{5}}{2} + \frac{55 x^{3}}{2} - 30 x^{2} + 2 x - 49}{3 x^{2} + 5}$

11. $\\dfrac{24 x^{7} + 36 x^{4} - 44 x^{3} + 3 x^{2} - 65}{4 x^{3} + 6}$

12. $\\dfrac{\frac{13 x^{2}}{2} - \frac{11 x}{2} - 11}{x + 1}$

13. $\\dfrac{14 x^{4} - 12 x^{2} + x - 25}{2 x^{2} + 2}$

14. $\\dfrac{\frac{45 x^{6}}{2} - \frac{39 x^{3}}{2} + 2 x^{2} - 41}{3 x^{3} + 3}$

15. $\\dfrac{32 x^{5} + 32 x^{4} - 60 x - 56}{4 x + 4}$

16. $\\dfrac{\frac{17 x^{3}}{2} - 16 x^{2} + \frac{85 x}{2} - 79}{x^{2} + 5}$

17. $\\dfrac{18 x^{5} - 34 x^{3} + 55 x^{2} - 101}{2 x^{3} + 6}$

18. $\\dfrac{\frac{57 x^{4}}{2} + \frac{19 x^{3}}{2} - 54 x - 15}{3 x + 1}$

19. Buktikan bila dua pembagian mempunyai sisa derajat lebih rendah, pasangan hasilnya sama.

20. Jika $P=3x^4-2x+7$, tentukan sisa dari pembagian oleh $x+2$ tanpa bersusun.

21. Cari sisa $z^9-1$ oleh $z-1$ dan hasil bagi di $z=1$; apakah pecahan asli terdefinisi?

22. Apakah $2x^2+x+1$ bisa menjadi sisa bagi pembagi $x^2+5$?

23. Selesaikan $(2x-1)/(x+3)=4/5$ serta cek domain.

24. Sederhanakan $1/(2u+5v)-1/(2u-5v)$.

25. Buktikan parameter $t=1/3$ memberi titik pada lingkaran satuan.

## 13. Pembahasan evaluasi (buka sesudah selesai)

1. $Q=x^{2} - 1,\ R=x + 1$. Cek $P=DQ+R$; domain $2 x^{2} + 2\\ne0$.

2. $Q=\frac{3 x^{3}}{2} - 2,\ R=2 x^{2} + 1$. Cek $P=DQ+R$; domain $3 x^{3} + 3\\ne0$.

3. $Q=2 x^{4} - 3,\ R=4$. Cek $P=DQ+R$; domain $4 x + 4\\ne0$.

4. $Q=\frac{5 x}{2} - 4,\ R=1$. Cek $P=DQ+R$; domain $x^{2} + 5\\ne0$.

5. $Q=3 x^{2} - 5,\ R=x^{2} + 1$. Cek $P=DQ+R$; domain $2 x^{3} + 6\\ne0$.

6. $Q=\frac{7 x^{3}}{2} - 6,\ R=3$. Cek $P=DQ+R$; domain $3 x + 1\\ne0$.

7. $Q=4 x^{4} - 7,\ R=3 x + 1$. Cek $P=DQ+R$; domain $4 x^{2} + 2\\ne0$.

8. $Q=\frac{9 x}{2} - 8,\ R=1$. Cek $P=DQ+R$; domain $x^{3} + 3\\ne0$.

9. $Q=5 x^{2} - 9,\ R=2$. Cek $P=DQ+R$; domain $2 x + 4\\ne0$.

10. $Q=\frac{11 x^{3}}{2} - 10,\ R=2 x + 1$. Cek $P=DQ+R$; domain $3 x^{2} + 5\\ne0$.

11. $Q=6 x^{4} - 11,\ R=3 x^{2} + 1$. Cek $P=DQ+R$; domain $4 x^{3} + 6\\ne0$.

12. $Q=\frac{13 x}{2} - 12,\ R=1$. Cek $P=DQ+R$; domain $x + 1\\ne0$.

13. $Q=7 x^{2} - 13,\ R=x + 1$. Cek $P=DQ+R$; domain $2 x^{2} + 2\\ne0$.

14. $Q=\frac{15 x^{3}}{2} - 14,\ R=2 x^{2} + 1$. Cek $P=DQ+R$; domain $3 x^{3} + 3\\ne0$.

15. $Q=8 x^{4} - 15,\ R=4$. Cek $P=DQ+R$; domain $4 x + 4\\ne0$.

16. $Q=\frac{17 x}{2} - 16,\ R=1$. Cek $P=DQ+R$; domain $x^{2} + 5\\ne0$.

17. $Q=9 x^{2} - 17,\ R=x^{2} + 1$. Cek $P=DQ+R$; domain $2 x^{3} + 6\\ne0$.

18. $Q=\frac{19 x^{3}}{2} - 18,\ R=3$. Cek $P=DQ+R$; domain $3 x + 1\\ne0$.

19. Kurangkan identitas, $D(Q_1-Q_2)=R_2-R_1$. Jika hasil bagi berbeda, derajat kiri setidaknya $\deg D$ sedangkan kanan lebih kecil atau nol. Kontradiksi.

20. $P(-2)=48+4+7=59$.

21. Sisa 0, hasil bagi jumlah sembilan suku bernilai 9 di 1; pecahan asli tak terdefinisi.

22. Tidak, derajat sama; pembagian harus berlanjut.

23. $10x-5=4x+12$, $x=17/6$ sah.

24. $-10v/(4u^2-25v^2)$, $2u\ne\pm5v$.

25. $X=4/5,Y=3/5$; jumlah kuadrat 1.

## 14. Remediasi dan arah berikutnya

Target setidaknya 22 dari 25, dengan nomor 19, 21, 22 benar karena menguji keunikan, lubang domain dan penghentian. Kesalahan tanda: ulangi §3. Salah menghentikan: ulangi §5. Salah menghapus pembagi: ulangi Bab 4.1 A. Salah persamaan: ulangi Bab 1.3 A. Setelah memahami hasil bagi sebagai identitas dan bukan perluasan domain, kita masuk ke persamaan rasional dan pemodelan Bab 4.2.

Catatan audit sumber: R2 contoh 8.119 memuat hasil akhir dengan eksponen utama 3 meskipun langkah bersusun pada hlm. 624 menunjukkan derajat 2; gunakan identitas perkalian balik dan derajat untuk menentukan bentuk benar. Hlm. 619 dan 652 memastikan kunci 8.585 memuat pecahan 2/a, bukan a kuadrat; ekstraksi teks tidak dipercaya untuk susunan bertingkat. Sumber R1 §6 dibaca ulang bersama Bab 0.3, 1.3 A–B, 2.1 B dan 4.1 A–F; model laju/satuan, tiket, campuran, penggantian/penguapan, kapasitas, bukti invers dan pencoretan serta identitas telah diajarkan. R1 Bab 8 tentang geometri lingkaran tetap mempunyai kewajiban lain dan tidak ditutup oleh identitas parameter ini.
