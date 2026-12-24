# Bab 4.3 E — Menggambar dan membaca grafik parabola

**Prasyarat:** persamaan kuadrat Bab 4.3 A–D, pasangan koordinat (pengenalan sebelumnya di Basic Math). Geometri koordinat penuh tetap akan dipelajari tersendiri.

## 1. Perbedaan akar dan grafik

Persamaan $ax^2+bx+c=0$ meminta nilai $x$. Persamaan dua peubah 

```math
y=ax^2+bx+c,\quad a\ne0,
```

menetapkan seluruh pasangan $(x,y)$ yang memenuhi relasi. **Graph** (grafik) terkait Yunani *graphein*, menulis atau menggambar. Grafik matematis adalah kumpulan titik, bukan hanya kurva yang tinta atau pikselnya terlihat.

**Parabola** dari Yunani *parabolē*, pembandingan atau penerapan; sekarang nama kurva keluarga kuadrat ini. Definisi geometri fokus dan direktriks menyusul di geometri analitik. **Vertex** (titik puncak), dari Latin *vertex*, puncak atau putaran; titik minimum untuk bukaan atas atau maksimum untuk bukaan bawah. **Axis** (sumbu), dari Latin *axis*, poros.

Pernyataan tentang grafik ini berlaku untuk seluruh real bila tidak ada domain tambahan. Grafik model fisik dapat dibatasi ke interval, seperti tinggi bola dari awal hingga tumbukan. Dua nilai akar real adalah dua titik potong sumbu horizontal $(x,0)$, bukan dua titik puncak.

## 2. Mulai dari tabel $y=x^2$

| $x$ | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $y$ | 9 | 4 | 1 | 0 | 1 | 4 | 9 |

Langkah menggambar:

1. Gunakan sumbu horizontal $x$, vertikal $y$, skala yang jelas.
2. Tandai titik $(0,0),(\pm1,1),(\pm2,4),(\pm3,9)$.
3. Hubungkan dengan kurva halus yang menanjak ke sisi kiri dan kanan, bukan garis potong-potong seperti huruf V.
4. Periksa simetri: $(-x)^2=x^2$.
5. Perpanjang secara kualitatif dengan arah bukaan yang benar; kertas hanya menampilkan sebagian grafik.

Titik terendah $(0,0)$ karena $x^2\ge0$ untuk setiap real. $y=-x^2$ adalah pencerminan terhadap sumbu $x$: setiap $(x,y)$ menjadi $(x,-y)$; titik tertinggi 0. Jangan menyebut titik maksimum hanya karena gambar terlihat berakhir di tepi halaman.

## 3. Translasi dan perubahan skala

**Translation** (translasi) dari Latin *translatio*, membawa melintasi, ialah pergeseran posisi tanpa mengubah bentuk. **Reflection** (refleksi), dari Latin *reflectere*, membelokkan kembali, ialah pencerminan. 

Untuk $f(x)=x^2$:

- $f(x)+k=x^2+k$ memindahkan setiap titik vertikal sejauh $k$. Positif ke atas, negatif ke bawah. Misal $x^2-4$ memiliki vertex $(0,-4)$, titik $(\pm1,-3)$ dan $(\pm2,0)$.
- $f(x-h)=(x-h)^2$ memindahkan setiap titik horizontal sejauh $h$. Positif ke kanan, negatif ke kiri. Mengapa tanda tampak berlawanan? Titik dasar $x=0$ harus diperoleh dari argumen $x-h=0$, yaitu $x=h$. Bentuk $(x+3)^2$ berpuncak pada $x=-3$, bukan 3.
- $a f(x)$ mengubah nilai vertikal dengan faktor $a$. Jika $a<0$, refleksi; jika $|a|>1$, tampak lebih sempit pada skala sumbu sama (pada setiap jarak horizontal dari vertex, perubahan vertikal lebih besar); jika $0<|a|<1$, tampak lebih lebar. Ini skala vertikal, bukan perubahan satuan koordinat.

![Empat grafik dengan titik simetris dan puncak, menunjukkan kuadrat dasar, translasi, refleksi dan skala.](assets/parabola-transformations.svg)

Untuk $y=(x-2)^2+1$, puncak $(2,1)$, titik pada jarak $d=1$: $(1,2),(3,2)$, jarak 2: $(0,5),(4,5)$. Untuk $y=-(x+1)^2+2$, puncak maksimum $(-1,2)$, titik $(-2,1),(0,1)$ dan $(-3,-2),(1,-2)$. Untuk $y=\frac12x^2$, pada $x=\pm2$ nilai $y=2$, bukan 4. Bandingkan $y=2x^2$ pada $\pm2$ memberi 8. 

Pergeseran fraksi juga sama, misal $x^2+3/2$ memberi puncak $(0,3/2)$, bukan $x=3/2$. Jika $a$ negatif dan $k$ negatif, pembukaan tetap ke bawah, puncak turun; tanda $k$ tidak menentukan arah bukaan.

## 4. Semua bentuk kuadrat memiliki bentuk puncak

Dari identitas melengkapkan kuadrat:

```math
ax^2+bx+c=a\left(x+\frac b{2a}\right)^2+c-\frac{b^2}{4a}
=a(x-h)^2+k,
```

dengan

```math
h=-\frac b{2a},\qquad k=c-\frac{b^2}{4a}=-\frac{\Delta}{4a}.
```

Bukti: perluas $a(x-h)^2+k=ax^2-2ahx+ah^2+k$, cocokkan $-2ah=b$ dan $ah^2+k=c$.

Karena kuadrat $(x-h)^2\ge0$, untuk $a>0$ nilai terkecil $k$, dan untuk $a<0$ nilai terbesar $k$. Simetri: nilai pada $h+d$ dan $h-d$ sama yaitu $ad^2+k$. Domain seluruh real; range (himpunan keluaran) $[k,\infty)$ bila bukaan ke atas dan $(-\infty,k]$ bila ke bawah. Jika model membatasi domain, range juga dapat berubah. 

Contoh $y=2x^2-8x+3=2(x-2)^2-5$. Vertex $(2,-5)$, sumbu simetri $x=2$, bukaan ke atas. Titik $x=0$ memberi 3, jadi potong vertikal $(0,3)$. Untuk titik potong horizontal selesaikan $2(x-2)^2=5$, $x=2\pm\sqrt{5/2}$. Tabel simetris:

| $x$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $y$ | 3 | −3 | −5 | −3 | 3 |

Perhatikan baik bentuk puncak maupun diskriminan memberi informasi sama: $\Delta=64-24=40>0$, dua akar. 

Contoh $y=-3x^2+6x-5=-3(x-1)^2-2$. Seluruh nilai $\le-2$, sehingga tidak memotong sumbu $x$. $\Delta=36-60=-24$; tidak ada akar real. Jika $y=-(x-2)^2$, puncak tepat di sumbu horizontal; hanya satu titik potong.

## 5. Membaca grafik balik menjadi persamaan

Jika diketahui puncak $(h,k)$, tulis $y=a(x-h)^2+k$. Diperlukan setidaknya satu titik selain puncak untuk menentukan $a$, kecuali skala sudah diketahui. 

Contoh puncak $(1,-3)$ dan titik $(3,5)$: $5=4a-3$, $a=2$. Persamaan $y=2(x-1)^2-3$. Jika titik lain tertera $(-1,5)$, ia memperkuat simetri. Jika data ternyata tidak cocok, jangan memaksa bentuk; periksa skala dan label.

Soal balik asli berikut menampilkan titik puncak merah dan titik simetris biru. Baca kisi dengan sumbu dan angka, bukan menebak dari posisi piksel.

![Empat grafik untuk menentukan persamaan; koordinat puncak dan dua titik simetris tertera pada kisi.](assets/parabola-inverse-practice.svg)

1. Grafik I: puncak $(0,-2)$ dan titik $(1,-1)$. Cari $a$.
2. Grafik II: puncak $(-2,1)$ dan $(-1,2)$.
3. Grafik III: puncak $(1,0)$ dan $(2,-1)$.
4. Grafik IV: puncak $(2,3)$ dan $(3,2)$.

Kunci: I $y=x^2-2$; II $y=(x+2)^2+1$; III $y=-(x-1)^2$; IV $y=-(x-2)^2+3$. Dalam setiap kasus, selisih $y-k$ pada jarak 1 tepat $a$.

Sumber 10.396 menunjukkan kurva menurun dengan titik simetris sekitar $x=-2$ dan puncak pada sumbu $x$, tetapi label puncaknya terbaca $(0,-2)$; konsistensi titik yang diplot mengharuskan $(-2,0)$. Pelajaran: koordinat berurutan tidak dapat ditukar, dan gambar harus dicek melalui relasi simetri.

## 6. Lima review sumber

- $(x^{-3}y^4)^{-2}(x^{-2}y^3)^3=y$ dengan $x,y\ne0$; eksponen $x$ menjadi $6-6=0$, $y$ menjadi $-8+9=1$.
- $u^2-u-56=(u-8)(u+7)$.
- $\frac2{x-4}+\frac3{x+4}+\frac{20}{x^2-16}=\frac{5x+16}{x^2-16}$, $x\ne\pm4$.
- Rasionalisasi $3/(5+\sqrt2)=3(5-\sqrt2)/23$.
- „Lima ditambahkan pada integer, jumlah dikali 2, lalu dikali integer semula menghasilkan −12.” Persamaan $2n(n+5)=-12$, $n^2+5n+6=(n+2)(n+3)=0$, akar −2 dan −3. Keduanya integer dan memenuhi.

Kredit: R2 Ellis–Burzynski §10.8 hlm. 774–787, jawaban 806–811. Tabel, dua arah bukaan, translasi vertikal/horizontal/invers, pergeseran pecahan, skala, tebakan persamaan dari grafik, kelima review. Ilustrasi vektor dan semua soal baru; generalisasi bentuk vertex dan diskriminan diturunkan dari Bab 4.3 C (R1 Bab 4), bukan klaim seluruh geometri parabola telah ditulis.

## 7. Latihan bertingkat (59 soal)

Untuk 1–32, buat tabel lima titik simetris dan gambar kurva dengan skala jelas. 33–48, cari persamaan dari puncak dan titik lain, lalu gambar ulang. 49–52, baca empat panel pada ilustrasi grafik balik. Sisanya uji konsep dan review. Kunci mencantumkan cukup titik untuk merekonstruksi kurva; gambar tidak harus sama ukuran dengan ilustrasi selama skala dan relasi benar.

1. Gambarkan $y=2 - \left(x + 2\right)^{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

2. Gambarkan $y=2 \left(x - 3\right)^{2} - 3$. Tentukan puncak, arah, sumbu, range dan titik potong.

3. Gambarkan $y=- 2 x^{2} - 16 x - 34$. Tentukan puncak, arah, sumbu, range dan titik potong.

4. Gambarkan $y=\frac{x^{2}}{2} + 5$. Tentukan puncak, arah, sumbu, range dan titik potong.

5. Gambarkan $y=\frac{\left(x + 1\right)^{2}}{3}$. Tentukan puncak, arah, sumbu, range dan titik potong.

6. Gambarkan $y=- \frac{x^{2}}{2} + 2 x - \frac{5}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

7. Gambarkan $y=\left(x + 3\right)^{2} - 2$. Tentukan puncak, arah, sumbu, range dan titik potong.

8. Gambarkan $y=3 - x^{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

9. Gambarkan $y=2 x^{2} + 20 x + 52$. Tentukan puncak, arah, sumbu, range dan titik potong.

10. Gambarkan $y=- 2 \left(x - 1\right)^{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

11. Gambarkan $y=\frac{\left(x + 2\right)^{2}}{2} - 6$. Tentukan puncak, arah, sumbu, range dan titik potong.

12. Gambarkan $y=\frac{x^{2}}{3} + \frac{1}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

13. Gambarkan $y=2 - \frac{\left(x + 4\right)^{2}}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

14. Gambarkan $y=\left(x - 5\right)^{2} - 3$. Tentukan puncak, arah, sumbu, range dan titik potong.

15. Gambarkan $y=- x^{2} - 2 x - 1$. Tentukan puncak, arah, sumbu, range dan titik potong.

16. Gambarkan $y=2 x^{2} + 5$. Tentukan puncak, arah, sumbu, range dan titik potong.

17. Gambarkan $y=6 - 2 \left(x + 3\right)^{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

18. Gambarkan $y=\frac{x^{2}}{2} - 4 x + \frac{15}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

19. Gambarkan $y=\frac{\left(x + 5\right)^{2}}{3} - 2$. Tentukan puncak, arah, sumbu, range dan titik potong.

20. Gambarkan $y=- \frac{x^{2}}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

21. Gambarkan $y=x^{2} + 4 x + 6$. Tentukan puncak, arah, sumbu, range dan titik potong.

22. Gambarkan $y=- \left(x - 3\right)^{2} - 5$. Tentukan puncak, arah, sumbu, range dan titik potong.

23. Gambarkan $y=2 \left(x + 4\right)^{2} - 6$. Tentukan puncak, arah, sumbu, range dan titik potong.

24. Gambarkan $y=\frac{1}{2} - 2 x^{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

25. Gambarkan $y=\frac{\left(x + 1\right)^{2}}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

26. Gambarkan $y=\frac{\left(x - 2\right)^{2}}{3} - 3$. Tentukan puncak, arah, sumbu, range dan titik potong.

27. Gambarkan $y=- \frac{x^{2}}{2} - 3 x - \frac{13}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

28. Gambarkan $y=x^{2} + 5$. Tentukan puncak, arah, sumbu, range dan titik potong.

29. Gambarkan $y=6 - \left(x + 5\right)^{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

30. Gambarkan $y=2 x^{2} - 4 x + 2$. Tentukan puncak, arah, sumbu, range dan titik potong.

31. Gambarkan $y=- 2 \left(x + 2\right)^{2} - 2$. Tentukan puncak, arah, sumbu, range dan titik potong.

32. Gambarkan $y=\frac{x^{2}}{2} + 3$. Tentukan puncak, arah, sumbu, range dan titik potong.

33. Grafik berpuncak $(-2,-1)$ dan melalui $(0,-13)$. Tentukan persamaan.

34. Grafik berpuncak $(-1,0)$ dan melalui $(2,\frac{9}{2})$. Tentukan persamaan.

35. Grafik berpuncak $(0,1)$ dan melalui $(1,\frac{2}{3})$. Tentukan persamaan.

36. Grafik berpuncak $(1,2)$ dan melalui $(3,6)$. Tentukan persamaan.

37. Grafik berpuncak $(2,-2)$ dan melalui $(5,-11)$. Tentukan persamaan.

38. Grafik berpuncak $(3,-1)$ dan melalui $(4,1)$. Tentukan persamaan.

39. Grafik berpuncak $(-3,0)$ dan melalui $(-1,-12)$. Tentukan persamaan.

40. Grafik berpuncak $(-2,1)$ dan melalui $(1,\frac{11}{2})$. Tentukan persamaan.

41. Grafik berpuncak $(-1,2)$ dan melalui $(0,\frac{5}{3})$. Tentukan persamaan.

42. Grafik berpuncak $(0,-2)$ dan melalui $(2,2)$. Tentukan persamaan.

43. Grafik berpuncak $(1,-1)$ dan melalui $(4,-10)$. Tentukan persamaan.

44. Grafik berpuncak $(2,0)$ dan melalui $(3,2)$. Tentukan persamaan.

45. Grafik berpuncak $(3,1)$ dan melalui $(5,-11)$. Tentukan persamaan.

46. Grafik berpuncak $(-3,2)$ dan melalui $(0,\frac{13}{2})$. Tentukan persamaan.

47. Grafik berpuncak $(-2,-2)$ dan melalui $(-1,- \frac{7}{3})$. Tentukan persamaan.

48. Grafik berpuncak $(-1,-1)$ dan melalui $(1,3)$. Tentukan persamaan.

49. Pada gambar latihan balik, tentukan persamaan Grafik I dari puncak dan titik lain.

50. Pada gambar latihan balik, tentukan persamaan Grafik II.

51. Pada gambar latihan balik, tentukan persamaan Grafik III.

52. Pada gambar latihan balik, tentukan persamaan Grafik IV.

53. Mana lebih lebar pada skala sama: $y=4x^2$ atau $y=x^2/4$? Jelaskan.

54. Apakah puncak saja cukup untuk menentukan setiap parabola?

55. Sederhanakan $(x^{-5}y^2)^{-2}(x^{-3}y^3)^3$.

56. Faktorkan $u^2-3u-40$.

57. Hitung $2/(x-5)+4/(x+5)+22/(x^2-25)$.

58. Rasionalisasi $5/(6+\sqrt3)$.

59. Tambahkan 6 pada integer, hasilnya dikali 2 dan dikali integer awal sama dengan −16.

## 8. Pembahasan latihan

1. Bentuk puncak $2 - \left(x + 2\right)^{2}$, puncak $(-2,2)$, sumbu $x=-2$, buka bawah, range $\left(-\infty, 2\right]$. Titik simetris $(-4,-2), (-3,1), (-2,2), (-1,1), (0,-2)$. Potong vertikal $(0,-2)$, akar $\left\{-2 - \sqrt{2}, -2 + \sqrt{2}\right\}$.

2. Bentuk puncak $2 \left(x - 3\right)^{2} - 3$, puncak $(3,-3)$, sumbu $x=3$, buka atas, range $\left[-3, \infty\right)$. Titik simetris $(1,5), (2,-1), (3,-3), (4,-1), (5,5)$. Potong vertikal $(0,15)$, akar $\left\{3 - \frac{\sqrt{6}}{2}, \frac{\sqrt{6}}{2} + 3\right\}$.

3. Bentuk puncak $- 2 \left(x + 4\right)^{2} - 2$, puncak $(-4,-2)$, sumbu $x=-4$, buka bawah, range $\left(-\infty, -2\right]$. Titik simetris $(-6,-10), (-5,-4), (-4,-2), (-3,-4), (-2,-10)$. Potong vertikal $(0,-34)$, akar $\emptyset$.

4. Bentuk puncak $\frac{x^{2}}{2} + 5$, puncak $(0,5)$, sumbu $x=0$, buka atas, range $\left[5, \infty\right)$. Titik simetris $(-2,7), (-1,\frac{11}{2}), (0,5), (1,\frac{11}{2}), (2,7)$. Potong vertikal $(0,5)$, akar $\emptyset$.

5. Bentuk puncak $\frac{\left(x + 1\right)^{2}}{3}$, puncak $(-1,0)$, sumbu $x=-1$, buka atas, range $\left[0, \infty\right)$. Titik simetris $(-3,\frac{4}{3}), (-2,\frac{1}{3}), (-1,0), (0,\frac{1}{3}), (1,\frac{4}{3})$. Potong vertikal $(0,\frac{1}{3})$, akar $\left\{-1\right\}$.

6. Bentuk puncak $- \frac{\left(x - 2\right)^{2}}{2} - \frac{1}{2}$, puncak $(2,- \frac{1}{2})$, sumbu $x=2$, buka bawah, range $\left(-\infty, - \frac{1}{2}\right]$. Titik simetris $(0,- \frac{5}{2}), (1,-1), (2,- \frac{1}{2}), (3,-1), (4,- \frac{5}{2})$. Potong vertikal $(0,- \frac{5}{2})$, akar $\emptyset$.

7. Bentuk puncak $\left(x + 3\right)^{2} - 2$, puncak $(-3,-2)$, sumbu $x=-3$, buka atas, range $\left[-2, \infty\right)$. Titik simetris $(-5,2), (-4,-1), (-3,-2), (-2,-1), (-1,2)$. Potong vertikal $(0,7)$, akar $\left\{-3 - \sqrt{2}, -3 + \sqrt{2}\right\}$.

8. Bentuk puncak $3 - x^{2}$, puncak $(0,3)$, sumbu $x=0$, buka bawah, range $\left(-\infty, 3\right]$. Titik simetris $(-2,-1), (-1,2), (0,3), (1,2), (2,-1)$. Potong vertikal $(0,3)$, akar $\left\{- \sqrt{3}, \sqrt{3}\right\}$.

9. Bentuk puncak $2 \left(x + 5\right)^{2} + 2$, puncak $(-5,2)$, sumbu $x=-5$, buka atas, range $\left[2, \infty\right)$. Titik simetris $(-7,10), (-6,4), (-5,2), (-4,4), (-3,10)$. Potong vertikal $(0,52)$, akar $\emptyset$.

10. Bentuk puncak $- 2 \left(x - 1\right)^{2}$, puncak $(1,0)$, sumbu $x=1$, buka bawah, range $\left(-\infty, 0\right]$. Titik simetris $(-1,-8), (0,-2), (1,0), (2,-2), (3,-8)$. Potong vertikal $(0,-2)$, akar $\left\{1\right\}$.

11. Bentuk puncak $\frac{\left(x + 2\right)^{2}}{2} - 6$, puncak $(-2,-6)$, sumbu $x=-2$, buka atas, range $\left[-6, \infty\right)$. Titik simetris $(-4,-4), (-3,- \frac{11}{2}), (-2,-6), (-1,- \frac{11}{2}), (0,-4)$. Potong vertikal $(0,-4)$, akar $\left\{-2 + 2 \sqrt{3}, - 2 \sqrt{3} - 2\right\}$.

12. Bentuk puncak $\frac{x^{2}}{3} + \frac{1}{2}$, puncak $(0,\frac{1}{2})$, sumbu $x=0$, buka atas, range $\left[\frac{1}{2}, \infty\right)$. Titik simetris $(-2,\frac{11}{6}), (-1,\frac{5}{6}), (0,\frac{1}{2}), (1,\frac{5}{6}), (2,\frac{11}{6})$. Potong vertikal $(0,\frac{1}{2})$, akar $\emptyset$.

13. Bentuk puncak $2 - \frac{\left(x + 4\right)^{2}}{2}$, puncak $(-4,2)$, sumbu $x=-4$, buka bawah, range $\left(-\infty, 2\right]$. Titik simetris $(-6,0), (-5,\frac{3}{2}), (-4,2), (-3,\frac{3}{2}), (-2,0)$. Potong vertikal $(0,-6)$, akar $\left\{-6, -2\right\}$.

14. Bentuk puncak $\left(x - 5\right)^{2} - 3$, puncak $(5,-3)$, sumbu $x=5$, buka atas, range $\left[-3, \infty\right)$. Titik simetris $(3,1), (4,-2), (5,-3), (6,-2), (7,1)$. Potong vertikal $(0,22)$, akar $\left\{5 - \sqrt{3}, \sqrt{3} + 5\right\}$.

15. Bentuk puncak $- \left(x + 1\right)^{2}$, puncak $(-1,0)$, sumbu $x=-1$, buka bawah, range $\left(-\infty, 0\right]$. Titik simetris $(-3,-4), (-2,-1), (-1,0), (0,-1), (1,-4)$. Potong vertikal $(0,-1)$, akar $\left\{-1\right\}$.

16. Bentuk puncak $2 x^{2} + 5$, puncak $(0,5)$, sumbu $x=0$, buka atas, range $\left[5, \infty\right)$. Titik simetris $(-2,13), (-1,7), (0,5), (1,7), (2,13)$. Potong vertikal $(0,5)$, akar $\emptyset$.

17. Bentuk puncak $6 - 2 \left(x + 3\right)^{2}$, puncak $(-3,6)$, sumbu $x=-3$, buka bawah, range $\left(-\infty, 6\right]$. Titik simetris $(-5,-2), (-4,4), (-3,6), (-2,4), (-1,-2)$. Potong vertikal $(0,-12)$, akar $\left\{-3 - \sqrt{3}, -3 + \sqrt{3}\right\}$.

18. Bentuk puncak $\frac{\left(x - 4\right)^{2}}{2} - \frac{1}{2}$, puncak $(4,- \frac{1}{2})$, sumbu $x=4$, buka atas, range $\left[- \frac{1}{2}, \infty\right)$. Titik simetris $(2,\frac{3}{2}), (3,0), (4,- \frac{1}{2}), (5,0), (6,\frac{3}{2})$. Potong vertikal $(0,\frac{15}{2})$, akar $\left\{3, 5\right\}$.

19. Bentuk puncak $\frac{\left(x + 5\right)^{2}}{3} - 2$, puncak $(-5,-2)$, sumbu $x=-5$, buka atas, range $\left[-2, \infty\right)$. Titik simetris $(-7,- \frac{2}{3}), (-6,- \frac{5}{3}), (-5,-2), (-4,- \frac{5}{3}), (-3,- \frac{2}{3})$. Potong vertikal $(0,\frac{19}{3})$, akar $\left\{-5 - \sqrt{6}, -5 + \sqrt{6}\right\}$.

20. Bentuk puncak $- \frac{x^{2}}{2}$, puncak $(0,0)$, sumbu $x=0$, buka bawah, range $\left(-\infty, 0\right]$. Titik simetris $(-2,-2), (-1,- \frac{1}{2}), (0,0), (1,- \frac{1}{2}), (2,-2)$. Potong vertikal $(0,0)$, akar $\left\{0\right\}$.

21. Bentuk puncak $\left(x + 2\right)^{2} + 2$, puncak $(-2,2)$, sumbu $x=-2$, buka atas, range $\left[2, \infty\right)$. Titik simetris $(-4,6), (-3,3), (-2,2), (-1,3), (0,6)$. Potong vertikal $(0,6)$, akar $\emptyset$.

22. Bentuk puncak $- \left(x - 3\right)^{2} - 5$, puncak $(3,-5)$, sumbu $x=3$, buka bawah, range $\left(-\infty, -5\right]$. Titik simetris $(1,-9), (2,-6), (3,-5), (4,-6), (5,-9)$. Potong vertikal $(0,-14)$, akar $\emptyset$.

23. Bentuk puncak $2 \left(x + 4\right)^{2} - 6$, puncak $(-4,-6)$, sumbu $x=-4$, buka atas, range $\left[-6, \infty\right)$. Titik simetris $(-6,2), (-5,-4), (-4,-6), (-3,-4), (-2,2)$. Potong vertikal $(0,26)$, akar $\left\{-4 - \sqrt{3}, -4 + \sqrt{3}\right\}$.

24. Bentuk puncak $\frac{1}{2} - 2 x^{2}$, puncak $(0,\frac{1}{2})$, sumbu $x=0$, buka bawah, range $\left(-\infty, \frac{1}{2}\right]$. Titik simetris $(-2,- \frac{15}{2}), (-1,- \frac{3}{2}), (0,\frac{1}{2}), (1,- \frac{3}{2}), (2,- \frac{15}{2})$. Potong vertikal $(0,\frac{1}{2})$, akar $\left\{- \frac{1}{2}, \frac{1}{2}\right\}$.

25. Bentuk puncak $\frac{\left(x + 1\right)^{2}}{2}$, puncak $(-1,0)$, sumbu $x=-1$, buka atas, range $\left[0, \infty\right)$. Titik simetris $(-3,2), (-2,\frac{1}{2}), (-1,0), (0,\frac{1}{2}), (1,2)$. Potong vertikal $(0,\frac{1}{2})$, akar $\left\{-1\right\}$.

26. Bentuk puncak $\frac{\left(x - 2\right)^{2}}{3} - 3$, puncak $(2,-3)$, sumbu $x=2$, buka atas, range $\left[-3, \infty\right)$. Titik simetris $(0,- \frac{5}{3}), (1,- \frac{8}{3}), (2,-3), (3,- \frac{8}{3}), (4,- \frac{5}{3})$. Potong vertikal $(0,- \frac{5}{3})$, akar $\left\{-1, 5\right\}$.

27. Bentuk puncak $- \frac{\left(x + 3\right)^{2}}{2} - 2$, puncak $(-3,-2)$, sumbu $x=-3$, buka bawah, range $\left(-\infty, -2\right]$. Titik simetris $(-5,-4), (-4,- \frac{5}{2}), (-3,-2), (-2,- \frac{5}{2}), (-1,-4)$. Potong vertikal $(0,- \frac{13}{2})$, akar $\emptyset$.

28. Bentuk puncak $x^{2} + 5$, puncak $(0,5)$, sumbu $x=0$, buka atas, range $\left[5, \infty\right)$. Titik simetris $(-2,9), (-1,6), (0,5), (1,6), (2,9)$. Potong vertikal $(0,5)$, akar $\emptyset$.

29. Bentuk puncak $6 - \left(x + 5\right)^{2}$, puncak $(-5,6)$, sumbu $x=-5$, buka bawah, range $\left(-\infty, 6\right]$. Titik simetris $(-7,2), (-6,5), (-5,6), (-4,5), (-3,2)$. Potong vertikal $(0,-19)$, akar $\left\{-5 - \sqrt{6}, -5 + \sqrt{6}\right\}$.

30. Bentuk puncak $2 \left(x - 1\right)^{2}$, puncak $(1,0)$, sumbu $x=1$, buka atas, range $\left[0, \infty\right)$. Titik simetris $(-1,8), (0,2), (1,0), (2,2), (3,8)$. Potong vertikal $(0,2)$, akar $\left\{1\right\}$.

31. Bentuk puncak $- 2 \left(x + 2\right)^{2} - 2$, puncak $(-2,-2)$, sumbu $x=-2$, buka bawah, range $\left(-\infty, -2\right]$. Titik simetris $(-4,-10), (-3,-4), (-2,-2), (-1,-4), (0,-10)$. Potong vertikal $(0,-10)$, akar $\emptyset$.

32. Bentuk puncak $\frac{x^{2}}{2} + 3$, puncak $(0,3)$, sumbu $x=0$, buka atas, range $\left[3, \infty\right)$. Titik simetris $(-2,5), (-1,\frac{7}{2}), (0,3), (1,\frac{7}{2}), (2,5)$. Potong vertikal $(0,3)$, akar $\emptyset$.

33. $a=(-13-(-1))/(0-(-2))^2=-3$, jadi $y=- 3 \left(x + 2\right)^{2} - 1$.

34. $a=(\frac{9}{2}-(0))/(2-(-1))^2=\frac{1}{2}$, jadi $y=\frac{\left(x + 1\right)^{2}}{2}$.

35. $a=(\frac{2}{3}-(1))/(1-(0))^2=- \frac{1}{3}$, jadi $y=1 - \frac{x^{2}}{3}$.

36. $a=(6-(2))/(3-(1))^2=1$, jadi $y=\left(x - 1\right)^{2} + 2$.

37. $a=(-11-(-2))/(5-(2))^2=-1$, jadi $y=- \left(x - 2\right)^{2} - 2$.

38. $a=(1-(-1))/(4-(3))^2=2$, jadi $y=2 \left(x - 3\right)^{2} - 1$.

39. $a=(-12-(0))/(-1-(-3))^2=-3$, jadi $y=- 3 \left(x + 3\right)^{2}$.

40. $a=(\frac{11}{2}-(1))/(1-(-2))^2=\frac{1}{2}$, jadi $y=\frac{\left(x + 2\right)^{2}}{2} + 1$.

41. $a=(\frac{5}{3}-(2))/(0-(-1))^2=- \frac{1}{3}$, jadi $y=2 - \frac{\left(x + 1\right)^{2}}{3}$.

42. $a=(2-(-2))/(2-(0))^2=1$, jadi $y=x^{2} - 2$.

43. $a=(-10-(-1))/(4-(1))^2=-1$, jadi $y=- \left(x - 1\right)^{2} - 1$.

44. $a=(2-(0))/(3-(2))^2=2$, jadi $y=2 \left(x - 2\right)^{2}$.

45. $a=(-11-(1))/(5-(3))^2=-3$, jadi $y=1 - 3 \left(x - 3\right)^{2}$.

46. $a=(\frac{13}{2}-(2))/(0-(-3))^2=\frac{1}{2}$, jadi $y=\frac{\left(x + 3\right)^{2}}{2} + 2$.

47. $a=(- \frac{7}{3}-(-2))/(-1-(-2))^2=- \frac{1}{3}$, jadi $y=- \frac{\left(x + 2\right)^{2}}{3} - 2$.

48. $a=(3-(-1))/(1-(-1))^2=1$, jadi $y=\left(x + 1\right)^{2} - 1$.

49. $y=x^2-2$ karena $h=0,k=-2,a=1$.

50. $y=(x+2)^2+1$, puncak $(-2,1)$ dan $a=1$.

51. $y=-(x-1)^2$, puncak $(1,0)$ dan $a=-1$.

52. $y=-(x-2)^2+3$, puncak $(2,3)$, $a=-1$.

53. $y=x^2/4$ lebih lebar; saat $x=2$, nilai 1 dibanding 16. Untuk tinggi yang sama, jarak horizontal lebih besar.

54. Tidak, $y=a(x-h)^2+k$ masih punya parameter $a\ne0$. Butuh titik lain atau skala yang ditetapkan.

55. $xy^5$, $x,y\ne0$ karena pangkat negatif dan invers pada bentuk asal.

56. $(u-8)(u+5)$.

57. $(6x+12)/(x^2-25)$, $x\ne\pm5$.

58. $5(6-\sqrt3)/33$.

59. $2n(n+6)=-16$ memberi $(n+2)(n+4)=0$, $n=-2,-4$.

## 9. Evaluasi penguasaan (25 soal)

1. Gambarkan $y=- 2 x^{2} - 4 x - \frac{7}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

2. Gambarkan $y=\frac{x^{2}}{3} - 1$. Tentukan puncak, arah, sumbu, range dan titik potong.

3. Gambarkan $y=- x^{2} + 2 x - \frac{3}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

4. Gambarkan $y=x^{2} - 4 x + 4$. Tentukan puncak, arah, sumbu, range dan titik potong.

5. Gambarkan $y=- 2 x^{2} + 12 x - \frac{35}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

6. Gambarkan $y=\frac{x^{2}}{3} + \frac{4 x}{3} + \frac{7}{3}$. Tentukan puncak, arah, sumbu, range dan titik potong.

7. Gambarkan $y=- x^{2} - 2 x + \frac{1}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

8. Gambarkan $y=x^{2} + 2$. Tentukan puncak, arah, sumbu, range dan titik potong.

9. Gambarkan $y=- 2 x^{2} + 4 x - 4$. Tentukan puncak, arah, sumbu, range dan titik potong.

10. Gambarkan $y=\frac{x^{2}}{3} - \frac{4 x}{3} - \frac{1}{6}$. Tentukan puncak, arah, sumbu, range dan titik potong.

11. Gambarkan $y=- x^{2} + 6 x - 10$. Tentukan puncak, arah, sumbu, range dan titik potong.

12. Gambarkan $y=x^{2} + 4 x + \frac{7}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

13. Gambarkan $y=- 2 x^{2} - 4 x - 2$. Tentukan puncak, arah, sumbu, range dan titik potong.

14. Gambarkan $y=\frac{x^{2}}{3} + \frac{1}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

15. Gambarkan $y=- x^{2} + 2 x$. Tentukan puncak, arah, sumbu, range dan titik potong.

16. Gambarkan $y=x^{2} - 4 x + \frac{11}{2}$. Tentukan puncak, arah, sumbu, range dan titik potong.

17. Gambarkan $y=- 2 x^{2} + 12 x - 16$. Tentukan puncak, arah, sumbu, range dan titik potong.

18. Gambarkan $y=\frac{x^{2}}{3} + \frac{4 x}{3} - \frac{2}{3}$. Tentukan puncak, arah, sumbu, range dan titik potong.

19. Buktikan rumus puncak $h=-b/(2a)$.

20. Dari Grafik II pada gambar, ubah agar puncak berada 3 satuan lebih atas. Persamaan baru?

21. Dari Grafik III pada gambar, pindah dua satuan ke kiri. Persamaan baru?

22. Diketahui vertex $(2,-3)$ dan titik $(4,5)$. Persamaan?

23. Apakah $y=(x-3)^2+2$ memotong sumbu $x$?

24. Apakah $y=-2(x+1)^2$ memiliki dua akar real berbeda?

25. Mengapa kurva model tinggi bola dibatasi, walaupun fungsi kuadrat terdefinisi untuk semua real?

## 10. Pembahasan evaluasi (buka sesudah selesai)

1. Bentuk puncak $- 2 \left(x + 1\right)^{2} - \frac{3}{2}$, puncak $(-1,- \frac{3}{2})$, sumbu $x=-1$, buka bawah, range $\left(-\infty, - \frac{3}{2}\right]$. Titik simetris $(-3,- \frac{19}{2}), (-2,- \frac{7}{2}), (-1,- \frac{3}{2}), (0,- \frac{7}{2}), (1,- \frac{19}{2})$. Potong vertikal $(0,- \frac{7}{2})$, akar $\emptyset$.

2. Bentuk puncak $\frac{x^{2}}{3} - 1$, puncak $(0,-1)$, sumbu $x=0$, buka atas, range $\left[-1, \infty\right)$. Titik simetris $(-2,\frac{1}{3}), (-1,- \frac{2}{3}), (0,-1), (1,- \frac{2}{3}), (2,\frac{1}{3})$. Potong vertikal $(0,-1)$, akar $\left\{- \sqrt{3}, \sqrt{3}\right\}$.

3. Bentuk puncak $- \left(x - 1\right)^{2} - \frac{1}{2}$, puncak $(1,- \frac{1}{2})$, sumbu $x=1$, buka bawah, range $\left(-\infty, - \frac{1}{2}\right]$. Titik simetris $(-1,- \frac{9}{2}), (0,- \frac{3}{2}), (1,- \frac{1}{2}), (2,- \frac{3}{2}), (3,- \frac{9}{2})$. Potong vertikal $(0,- \frac{3}{2})$, akar $\emptyset$.

4. Bentuk puncak $\left(x - 2\right)^{2}$, puncak $(2,0)$, sumbu $x=2$, buka atas, range $\left[0, \infty\right)$. Titik simetris $(0,4), (1,1), (2,0), (3,1), (4,4)$. Potong vertikal $(0,4)$, akar $\left\{2\right\}$.

5. Bentuk puncak $\frac{1}{2} - 2 \left(x - 3\right)^{2}$, puncak $(3,\frac{1}{2})$, sumbu $x=3$, buka bawah, range $\left(-\infty, \frac{1}{2}\right]$. Titik simetris $(1,- \frac{15}{2}), (2,- \frac{3}{2}), (3,\frac{1}{2}), (4,- \frac{3}{2}), (5,- \frac{15}{2})$. Potong vertikal $(0,- \frac{35}{2})$, akar $\left\{\frac{5}{2}, \frac{7}{2}\right\}$.

6. Bentuk puncak $\frac{\left(x + 2\right)^{2}}{3} + 1$, puncak $(-2,1)$, sumbu $x=-2$, buka atas, range $\left[1, \infty\right)$. Titik simetris $(-4,\frac{7}{3}), (-3,\frac{4}{3}), (-2,1), (-1,\frac{4}{3}), (0,\frac{7}{3})$. Potong vertikal $(0,\frac{7}{3})$, akar $\emptyset$.

7. Bentuk puncak $\frac{3}{2} - \left(x + 1\right)^{2}$, puncak $(-1,\frac{3}{2})$, sumbu $x=-1$, buka bawah, range $\left(-\infty, \frac{3}{2}\right]$. Titik simetris $(-3,- \frac{5}{2}), (-2,\frac{1}{2}), (-1,\frac{3}{2}), (0,\frac{1}{2}), (1,- \frac{5}{2})$. Potong vertikal $(0,\frac{1}{2})$, akar $\left\{-1 + \frac{\sqrt{6}}{2}, - \frac{\sqrt{6}}{2} - 1\right\}$.

8. Bentuk puncak $x^{2} + 2$, puncak $(0,2)$, sumbu $x=0$, buka atas, range $\left[2, \infty\right)$. Titik simetris $(-2,6), (-1,3), (0,2), (1,3), (2,6)$. Potong vertikal $(0,2)$, akar $\emptyset$.

9. Bentuk puncak $- 2 \left(x - 1\right)^{2} - 2$, puncak $(1,-2)$, sumbu $x=1$, buka bawah, range $\left(-\infty, -2\right]$. Titik simetris $(-1,-10), (0,-4), (1,-2), (2,-4), (3,-10)$. Potong vertikal $(0,-4)$, akar $\emptyset$.

10. Bentuk puncak $\frac{\left(x - 2\right)^{2}}{3} - \frac{3}{2}$, puncak $(2,- \frac{3}{2})$, sumbu $x=2$, buka atas, range $\left[- \frac{3}{2}, \infty\right)$. Titik simetris $(0,- \frac{1}{6}), (1,- \frac{7}{6}), (2,- \frac{3}{2}), (3,- \frac{7}{6}), (4,- \frac{1}{6})$. Potong vertikal $(0,- \frac{1}{6})$, akar $\left\{2 - \frac{3 \sqrt{2}}{2}, 2 + \frac{3 \sqrt{2}}{2}\right\}$.

11. Bentuk puncak $- \left(x - 3\right)^{2} - 1$, puncak $(3,-1)$, sumbu $x=3$, buka bawah, range $\left(-\infty, -1\right]$. Titik simetris $(1,-5), (2,-2), (3,-1), (4,-2), (5,-5)$. Potong vertikal $(0,-10)$, akar $\emptyset$.

12. Bentuk puncak $\left(x + 2\right)^{2} - \frac{1}{2}$, puncak $(-2,- \frac{1}{2})$, sumbu $x=-2$, buka atas, range $\left[- \frac{1}{2}, \infty\right)$. Titik simetris $(-4,\frac{7}{2}), (-3,\frac{1}{2}), (-2,- \frac{1}{2}), (-1,\frac{1}{2}), (0,\frac{7}{2})$. Potong vertikal $(0,\frac{7}{2})$, akar $\left\{-2 - \frac{\sqrt{2}}{2}, -2 + \frac{\sqrt{2}}{2}\right\}$.

13. Bentuk puncak $- 2 \left(x + 1\right)^{2}$, puncak $(-1,0)$, sumbu $x=-1$, buka bawah, range $\left(-\infty, 0\right]$. Titik simetris $(-3,-8), (-2,-2), (-1,0), (0,-2), (1,-8)$. Potong vertikal $(0,-2)$, akar $\left\{-1\right\}$.

14. Bentuk puncak $\frac{x^{2}}{3} + \frac{1}{2}$, puncak $(0,\frac{1}{2})$, sumbu $x=0$, buka atas, range $\left[\frac{1}{2}, \infty\right)$. Titik simetris $(-2,\frac{11}{6}), (-1,\frac{5}{6}), (0,\frac{1}{2}), (1,\frac{5}{6}), (2,\frac{11}{6})$. Potong vertikal $(0,\frac{1}{2})$, akar $\emptyset$.

15. Bentuk puncak $1 - \left(x - 1\right)^{2}$, puncak $(1,1)$, sumbu $x=1$, buka bawah, range $\left(-\infty, 1\right]$. Titik simetris $(-1,-3), (0,0), (1,1), (2,0), (3,-3)$. Potong vertikal $(0,0)$, akar $\left\{0, 2\right\}$.

16. Bentuk puncak $\left(x - 2\right)^{2} + \frac{3}{2}$, puncak $(2,\frac{3}{2})$, sumbu $x=2$, buka atas, range $\left[\frac{3}{2}, \infty\right)$. Titik simetris $(0,\frac{11}{2}), (1,\frac{5}{2}), (2,\frac{3}{2}), (3,\frac{5}{2}), (4,\frac{11}{2})$. Potong vertikal $(0,\frac{11}{2})$, akar $\emptyset$.

17. Bentuk puncak $2 - 2 \left(x - 3\right)^{2}$, puncak $(3,2)$, sumbu $x=3$, buka bawah, range $\left(-\infty, 2\right]$. Titik simetris $(1,-6), (2,0), (3,2), (4,0), (5,-6)$. Potong vertikal $(0,-16)$, akar $\left\{2, 4\right\}$.

18. Bentuk puncak $\frac{\left(x + 2\right)^{2}}{3} - 2$, puncak $(-2,-2)$, sumbu $x=-2$, buka atas, range $\left[-2, \infty\right)$. Titik simetris $(-4,- \frac{2}{3}), (-3,- \frac{5}{3}), (-2,-2), (-1,- \frac{5}{3}), (0,- \frac{2}{3})$. Potong vertikal $(0,- \frac{2}{3})$, akar $\left\{-2 + \sqrt{6}, - \sqrt{6} - 2\right\}$.

19. Ekspansi $a(x-h)^2+k$ mempunyai koefisien linear $-2ah=b$. Karena $a\ne0$, $h=-b/(2a)$.

20. $y=(x+2)^2+4$.

21. $y=-(x+1)^2$.

22. $a=(5+3)/(4-2)^2=2$, $y=2(x-2)^2-3$.

23. Tidak, $y\ge2$.

24. Tidak, hanya $x=-1$, titik puncak menyinggung sumbu horizontal.

25. Asumsi fisik hanya berlaku sejak awal hingga tumbukan; domain matematika lebih luas daripada konteks.

## 11. Remediasi dan arah berikutnya

Target 22 dari 25 termasuk tujuh pertanyaan konsep terakhir. Jika tanda pergeseran mendatar terbalik, ulangi §3 dengan substitusi argumen nol. Jika salah arah bukaan, periksa tanda $a$. Jika salah titik puncak, ulangi melengkapkan kuadrat. Berikutnya paket E10 untuk menguji keseluruhan Bab 10; grafik fungsi/geometri parabola analitik tetap mempunyai bagian lebih lanjut.
