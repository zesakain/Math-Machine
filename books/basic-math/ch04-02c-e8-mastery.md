# Bab 4.2 C — Paket E8: penguasaan ekspresi dan persamaan rasional

Paket ini menyatukan Bab 4.1 A–F dan 4.2 A–B. Bukan bab pengganti; fungsinya menguji keterampilan setelah seluruh sembilan kelompok isi.

## 1. Peta tujuan yang bisa diuji

| Sasaran | Bukti kemampuan |
|---|---|
| 8.2 | Mengenali quotient polinomial, menetapkan denominator nonnol, membuktikan kesetaraan silang dan aturan tanda |
| 8.3 | Memfaktorkan sebelum mencoret; menyimpan domain bentuk asal |
| 8.4 | Produk dan quotient, termasuk pembagi bernilai nol serta lubang domain |
| 8.5 | Memperluas ekspresi ke denominator target sah; menentukan LCD dengan faktor dan pangkat maksimum |
| 8.6 | Jumlah/selisih denominator sama dan berbeda; menggabungkan numerator tanpa mengubah domain |
| 8.7 | Menyelesaikan persamaan dengan LCD dan memeriksa semua kandidat, literal termasuk cabang nol |
| 8.8 | Memilih peubah, model, penyelesaian, verifikasi fisik dan kesimpulan dalam satuan |
| 8.9 | Membedakan pecahan sederhana dan bertingkat, menerapkan dua metode dengan domain rekursif |
| 8.10 | Membagi tiap suku dengan monomial, serta algoritme polinomial bersusun dengan hasil bagi dan sisa |

Sumber §8.1 memuat sembilan sasaran di atas. Ringkasan sumber §8.11 berhenti pada solusi semu; dua topik terakhir ditambahkan di sini berdasarkan isi lengkap §8.9–8.10.

## 2. Ringkasan hubungan dan alasan

Satu ekspresi rasional $P/Q$ menggunakan polinomial $P,Q$ dengan $Q$ bukan polinomial nol. Nilai tertentu tetap dilarang jika $Q(x)=0$. Misalnya $(x^2-16)/(x-4)$ sama dengan $x+4$ hanya untuk $x\ne4$. Polinomial hasil sendiri boleh dievaluasi pada 4; ekspresi awal tidak.

Kesamaan pecahan pada denominator nonnol diperoleh dengan mengalikan atau membagi $bd$. Tanda negatif tunggal dapat diletakkan di numerator, denominator, atau depan keseluruhan, sedangkan dua negatif meniadakan. Pencoretan memerlukan faktor bersama, bukan suku bersama. Contoh $(x+6)/(x+8)\ne6/8$ sebagai identitas, meskipun tepat pada $x=0$. 

Produk $(P/Q)(R/S)=PR/(QS)$ mengharuskan $Q,S\ne0$. Pembagian $(P/Q)\div(R/S)=PS/(QR)$ mengharuskan $Q,S,R\ne0$. Jika setelah reduksi pembagi $R$ hilang, larangan asal tetap. Contoh $2/(x+1)\div((x-3)/(x+1))=2/(x-3)$ untuk $x\ne-1,3$.

Perluasan $(P/Q)(T/T)$ hanya sah ketika $T$ nonnol. Jika denominator target $D$ tidak merupakan kelipatan $Q$, tidak selalu ada numerator polinomial untuk target; periksa identitas. LCD derajat minimum diperoleh dari pangkat maksimum masing-masing faktor tak teruraikan, dengan koefisien integer dipilih sesuai konvensi Bab 4.1 C. Untuk $2x(x-2)^2$ dan $3x^2(x-2)$, LCD integer $6x^2(x-2)^2$. Bukan perkalian semua faktor mentah. 

Penjumlahan $P/Q+R/S=(PS+RQ)/(QS)$ dan pengurangan dengan tanda minus berasal dari distribusi setelah denominator disamakan; domain gabungan diperlukan walau hasil 0. Denominator bersama memungkinkan operasi hanya pada numerator. 

Untuk persamaan rasional, tulis domain dulu; kalikan setiap suku oleh LCD nonnol pada domain; selesaikan polinomial dan tapis calon. Identitas dapat berlaku di seluruh domain; kontradiksi kosong. Untuk literal, ketika membagi parameter, cabang nol harus dianalisis. Untuk model, calon yang memenuhi aljabar masih mungkin tidak layak sebagai waktu atau ukuran. 

Pecahan kompleks dapat diselesaikan dengan gabungkan masing-masing bagian lalu bagi, atau mengalikan numerator dan denominator utama dengan LCD semua pecahan dalam. Pembagi utama harus nonnol sejak awal. Pembagian polinomial menaati $P=DQ+R$, $R=0$ atau $\deg R<\deg D$; identitas berlaku untuk semua masukan, quotient $P/D$ hanya pada $D\ne0$. Koefisien rasional atau real memungkinkan pembagian koefisien utama nonnol; jangan membandingkan nilai numerik sisa. 

## 3. Celah penalaran yang sering luput

- Domain multipeubah tidak selalu daftar beberapa angka. Jika denominator $(u-v)(2u+v)$, larangan dua garis $u=v$ dan $2u=-v$.
- Kuadrat denominator dapat punya akar irasional: $2/(x^2-7)$ melarang $\pm\sqrt7$. Akar irasional bukan alasan menghapus dari domain real.
- Misal $x+1/x=3$, domain $x\ne0$. Persamaan kuadrat $x^2-3x+1=0$ setara dengan $(x-3/2)^2=5/4$. Solusi $(3\pm\sqrt5)/2$ real namun tidak rasional. Berbeda dari „tidak ada solusi real”. Sumber latihan 8.753 menyatakan tidak ada solusi rasional; karena diskriminannya positif, dua akar irasional masih ada pada domain real. Ini membedakan kelas bilangan, bukan mengganti soal sumber.
- Jika soal meminta menyelesaikan untuk simbol yang sama sekali tak muncul, tidak ada manipulasi yang dapat menentukan simbol itu secara unik. Sumber 8.746 meminta $s$ tetapi formula tidak menampilkannya; dalam latihan baru, kita tulis formula lengkap. Jika relasi bagi simbol lain benar, seluruh $s$ yang diizinkan; jika salah, tidak ada.
- Pada bukti tanda, $-(a\cdot b)$ negatif bila $a,b$ positif. Kunci sumber 8.671 mencetak hasil perkalian silang pertama dengan tanda salah; aturan aljabar menentukan hasil, bukan otoritas kunci.
- Pada persamaan lensa dengan $q=f>0$, tidak ada $p$ real berhingga karena $1/p=0$ (salah satu bagian sumber 8.760). Jangan melaporkan „tak hingga” sebagai nilai real yang bisa disubstitusikan. 
- Pada pembagian pangkat tinggi yang suku tengahnya hilang, letakkan nol pada tempat pangkat atau tulis urutan pangkat jelas. Cek ulang dengan identitas $P=DQ+R$.
- Periksa sumber bukan dengan menyalin soal. Kompetensi yang sama diuji lewat bentuk berbeda, dan solusi merujuk pada bentuk asli soal yang diberikan.

Kredit: Ellis–Burzynski, Elementary Algebra (R2), §8.1 hlm. 545–546, §8.11 hlm. 628–629, §8.12 hlm. 629–635, §8.13 hlm. 636–637, S8 hlm. 638–657 (hlm. 658 tidak memuat materi). Seluruh 115 butir suplementasi sumber mencakup 20 domain/tanda, 22 reduksi, 33 operasi, 15 persamaan/literal, 10 model, 15 pembagian polinomial; 25 butir ujian juga mencakup perluasan/LCD dan pecahan kompleks. Latihan di bawah adalah orisinal, bukan salinan.

## 4. Latihan tambahan (165 soal)

Bekerja bertahap: butir 1–14 domain; 15–42 reduksi; 43–82 produk dan jumlah; 83–98 perluasan dan LCD; 99–113 persamaan; 114–123 pecahan kompleks; 124–138 pembagian polinomial; 139–165 tanda, formula literal, model dan ragam lanjut. Selalu buktikan kesetaraan, tulis domain, dan cek hasil. Untuk pecahan kompleks gunakan kedua metode setidaknya pada lima soal.

1. Domain $\frac{x + 3}{x^{3} - 2 x^{2} - 3 x}$.

2. Domain $\frac{2 x + 3}{x^{2} - 4}$.

3. Domain $\frac{3 x + 3}{2 x^{2} - 2 x - 12}$.

4. Domain $\frac{4 x + 3}{x^{3} - 2 x^{2} - 24 x}$.

5. Domain $\frac{5 x + 3}{x^{2} - 7}$.

6. Domain $\frac{6 x + 3}{2 x^{2} - 5 x - 42}$.

7. Domain $\frac{7 x + 3}{x^{3} - 2 x^{2} - 63 x}$.

8. Domain $\frac{8 x + 3}{x^{2} - 10}$.

9. Domain $\frac{9 x + 3}{2 x^{2} - 8 x - 90}$.

10. Domain $\frac{10 x + 3}{x^{3} - 2 x^{2} - 120 x}$.

11. Domain $\frac{11 x + 3}{x^{2} - 13}$.

12. Domain $\frac{12 x + 3}{2 x^{2} - 11 x - 156}$.

13. Domain $\frac{13 x + 3}{x^{3} - 2 x^{2} - 195 x}$.

14. Domain $\frac{14 x + 3}{x^{2} - 16}$.

15. Reduksi $\frac{3 x^{2} + 3 x - 6}{2 x^{2} + x - 3}$.

16. Reduksi $\frac{3 x^{7} - 6 x^{5}}{9 x^{6} + 18 x^{5} - 18 x^{4} - 36 x^{3}}$.

17. Reduksi $\frac{2 x^{2} + 7 x - 15}{- 6 x^{2} - 7 x + 24}$.

18. Reduksi $\frac{3 x^{6} y^{3} \left(a + b\right)}{6 x^{2} y \left(a + b\right)^{2}}$.

19. Reduksi $\frac{7 x^{2} + 7 x - 210}{2 x^{2} - 3 x - 35}$.

20. Reduksi $\frac{3 x^{5} - 18 x^{3}}{9 x^{6} + 18 x^{5} - 54 x^{4} - 108 x^{3}}$.

21. Reduksi $\frac{2 x^{2} + 11 x - 63}{- 6 x^{2} - 3 x + 84}$.

22. Reduksi $\frac{3 x^{5} y^{3} \left(a + b\right)}{6 x^{2} y \left(a + b\right)^{2}}$.

23. Reduksi $\frac{11 x^{2} + 11 x - 990}{2 x^{2} - 7 x - 99}$.

24. Reduksi $\frac{3 x^{9} - 30 x^{7}}{9 x^{6} + 18 x^{5} - 90 x^{4} - 180 x^{3}}$.

25. Reduksi $\frac{2 x^{2} + 15 x - 143}{- 6 x^{2} + x + 176}$.

26. Reduksi $\frac{3 x^{4} y^{3} \left(a + b\right)}{6 x^{2} y \left(a + b\right)^{2}}$.

27. Reduksi $\frac{15 x^{2} + 15 x - 2730}{2 x^{2} - 11 x - 195}$.

28. Reduksi $\frac{3 x^{7} - 42 x^{5}}{9 x^{6} + 18 x^{5} - 126 x^{4} - 252 x^{3}}$.

29. Reduksi $\frac{2 x^{2} + 19 x - 255}{- 6 x^{2} + 5 x + 300}$.

30. Reduksi $\frac{3 x^{3} y^{3} \left(a + b\right)}{6 x^{2} y \left(a + b\right)^{2}}$.

31. Reduksi $\frac{19 x^{2} + 19 x - 5814}{2 x^{2} - 15 x - 323}$.

32. Reduksi $\frac{3 x^{5} - 54 x^{3}}{9 x^{6} + 18 x^{5} - 162 x^{4} - 324 x^{3}}$.

33. Reduksi $\frac{2 x^{2} + 23 x - 399}{- 6 x^{2} + 9 x + 456}$.

34. Reduksi $\frac{3 x^{2} y^{3} \left(a + b\right)}{6 x^{2} y \left(a + b\right)^{2}}$.

35. Reduksi $\frac{23 x^{2} + 23 x - 10626}{2 x^{2} - 19 x - 483}$.

36. Reduksi $\frac{3 x^{9} - 66 x^{7}}{9 x^{6} + 18 x^{5} - 198 x^{4} - 396 x^{3}}$.

37. Reduksi $\frac{2 x^{2} + 27 x - 575}{- 6 x^{2} + 13 x + 644}$.

38. Reduksi $\frac{3 x^{6} y^{3} \left(a + b\right)}{6 x^{2} y \left(a + b\right)^{2}}$.

39. Reduksi $\frac{27 x^{2} + 27 x - 17550}{2 x^{2} - 23 x - 675}$.

40. Reduksi $\frac{3 x^{7} - 78 x^{5}}{9 x^{6} + 18 x^{5} - 234 x^{4} - 468 x^{3}}$.

41. Reduksi $\frac{2 x^{2} + 31 x - 783}{- 6 x^{2} + 17 x + 864}$.

42. Reduksi $\frac{3 x^{5} y^{3} \left(a + b\right)}{6 x^{2} y \left(a + b\right)^{2}}$.

43. Hitung $\frac{4 x^{2} + 6 x - 4}{x^{2} - x - 6}\div\frac{x^{2} + 3 x + 2}{2 x^{2} - 2 x - 12}$.

44. Hitung $\frac{2 x + 2}{x^{2} - x - 12}+\frac{x - 2}{2 x^{2} + 11 x + 15}$.

45. Hitung $\frac{3 x - 3}{x^{2} - x - 20}-\frac{3 - 2 x}{2 x^{2} - 4 x - 30}$.

46. Hitung $\frac{3 x + 4}{x + 5}-\frac{2 x - 4}{x + 5}$.

47. Hitung $\frac{\left(x + 6\right)^{5}}{1}\div\frac{\left(x + 6\right)^{2}}{\left(x - 2\right)^{3}}$.

48. Hitung $\frac{2 x + 6}{1}+\frac{x^{2} + 1}{x - 3}$.

49. Hitung $\frac{a + b}{\left(a + b\right) \left(2 a - b\right)}-\frac{a - b}{\left(a + b\right) \left(3 a + b\right)}$.

50. Hitung $\frac{3 x^{4} y^{2}}{2 a^{2} b}\cdot\frac{8 a^{3} b^{2}}{9 x y}$.

51. Hitung $\frac{4 x^{2} + 2 x - 12}{x^{2} - 3 x - 18}\div\frac{x^{2} + 4 x + 3}{2 x^{2} - 8 x - 24}$.

52. Hitung $\frac{2 x + 10}{x^{2} + 2 x - 8}+\frac{x - 10}{2 x^{2} + 13 x + 20}$.

53. Hitung $\frac{3 x - 11}{x^{2} + 2 x - 15}-\frac{11 - 2 x}{2 x^{2} - 18}$.

54. Hitung $\frac{3 x + 12}{x + 6}-\frac{2 x - 12}{x + 6}$.

55. Hitung $\frac{\left(x + 7\right)^{5}}{1}\div\frac{\left(x + 7\right)^{2}}{\left(x - 5\right)^{3}}$.

56. Hitung $\frac{2 x + 14}{1}+\frac{x^{2} + 1}{x - 6}$.

57. Hitung $\frac{a + b}{\left(a + b\right) \left(2 a - b\right)}-\frac{a - b}{\left(a + b\right) \left(3 a + b\right)}$.

58. Hitung $\frac{3 x^{4} y^{2}}{2 a^{2} b}\cdot\frac{8 a^{3} b^{2}}{9 x y}$.

59. Hitung $\frac{4 x^{2} + 8 x}{x^{2} - 16}\div\frac{x^{2} + 5 x + 4}{2 x^{2} - 4 x - 16}$.

60. Hitung $\frac{2 x + 18}{x^{2} - 25}+\frac{x - 18}{2 x^{2} + 15 x + 25}$.

61. Hitung $\frac{3 x - 19}{x^{2} - 36}-\frac{19 - 2 x}{2 x^{2} - 6 x - 36}$.

62. Hitung $\frac{3 x + 20}{x + 7}-\frac{2 x - 20}{x + 7}$.

63. Hitung $\frac{\left(x + 1\right)^{5}}{1}\div\frac{\left(x + 1\right)^{2}}{\left(x - 3\right)^{3}}$.

64. Hitung $\frac{2 x + 22}{1}+\frac{x^{2} + 1}{x - 4}$.

65. Hitung $\frac{a + b}{\left(a + b\right) \left(2 a - b\right)}-\frac{a - b}{\left(a + b\right) \left(3 a + b\right)}$.

66. Hitung $\frac{3 x^{4} y^{2}}{2 a^{2} b}\cdot\frac{8 a^{3} b^{2}}{9 x y}$.

67. Hitung $\frac{4 x^{2} + 14 x + 12}{x^{2} + 3 x - 10}\div\frac{x^{2} + 6 x + 5}{2 x^{2} - 8}$.

68. Hitung $\frac{2 x + 26}{x^{2} + 3 x - 18}+\frac{x - 26}{2 x^{2} + 17 x + 30}$.

69. Hitung $\frac{3 x - 27}{x^{2} + 3 x - 28}-\frac{27 - 2 x}{2 x^{2} - 2 x - 24}$.

70. Hitung $\frac{3 x + 28}{x + 1}-\frac{2 x - 28}{x + 1}$.

71. Hitung $\frac{\left(x + 2\right)^{5}}{1}\div\frac{\left(x + 2\right)^{2}}{\left(x - 6\right)^{3}}$.

72. Hitung $\frac{2 x + 30}{1}+\frac{x^{2} + 1}{x - 2}$.

73. Hitung $\frac{a + b}{\left(a + b\right) \left(2 a - b\right)}-\frac{a - b}{\left(a + b\right) \left(3 a + b\right)}$.

74. Hitung $\frac{3 x^{4} y^{2}}{2 a^{2} b}\cdot\frac{8 a^{3} b^{2}}{9 x y}$.

75. Hitung $\frac{2}{\left(x - 3\right) \left(x + 1\right)}+\frac{2 x - 1}{\left(x - 3\right) \left(2 x + 4\right)}-\frac{x + 1}{\left(x + 1\right) \left(2 x + 4\right)}$.

76. Hitung $\frac{3}{\left(a - 3 b\right) \left(2 a + b\right)}+\frac{2 x - 2}{\left(a - 3 b\right) \left(a + b\right)}-\frac{x + 2}{\left(a + b\right) \left(2 a + b\right)}$.

77. Hitung $\frac{4}{\left(x - 5\right) \left(x + 3\right)}+\frac{2 x - 3}{\left(x - 5\right) \left(2 x + 6\right)}-\frac{x + 3}{\left(x + 3\right) \left(2 x + 6\right)}$.

78. Hitung $\frac{5}{\left(a - 3 b\right) \left(2 a + b\right)}+\frac{2 x - 4}{\left(a - 3 b\right) \left(a + b\right)}-\frac{x + 4}{\left(a + b\right) \left(2 a + b\right)}$.

79. Hitung $\frac{6}{\left(x - 7\right) \left(x + 5\right)}+\frac{2 x - 5}{\left(x - 7\right) \left(2 x + 8\right)}-\frac{x + 5}{\left(x + 5\right) \left(2 x + 8\right)}$.

80. Hitung $\frac{7}{\left(a - 3 b\right) \left(2 a + b\right)}+\frac{2 x - 6}{\left(a - 3 b\right) \left(a + b\right)}-\frac{x + 6}{\left(a + b\right) \left(2 a + b\right)}$.

81. Hitung $\frac{8}{\left(x - 9\right) \left(x + 7\right)}+\frac{2 x - 7}{\left(x - 9\right) \left(2 x + 10\right)}-\frac{x + 7}{\left(x + 7\right) \left(2 x + 10\right)}$.

82. Hitung $\frac{9}{\left(a - 3 b\right) \left(2 a + b\right)}+\frac{2 x - 8}{\left(a - 3 b\right) \left(a + b\right)}-\frac{x + 8}{\left(a + b\right) \left(2 a + b\right)}$.

83. Tentukan $N$ dari $\frac{x + 3}{x^{2} - 3 x - 4}=\frac{N}{4 x^{4} + 8 x^{3} - 51 x^{2} - 155 x - 100}$.

84. Cari LCD dari $x^{3} - 2 x^{2} - 7 x - 4, 2 x^{3} - 11 x^{2} - 8 x + 80, 4 x^{3} + 24 x^{2} + 45 x + 25$.

85. Tentukan $N$ dari $\frac{x + 4}{x^{2} - 3 x - 10}=\frac{N}{4 x^{4} + 16 x^{3} - 75 x^{2} - 427 x - 490}$.

86. Cari LCD dari $x^{3} - x^{2} - 16 x - 20, 2 x^{3} - 13 x^{2} - 20 x + 175, 4 x^{3} + 36 x^{2} + 105 x + 98$.

87. Tentukan $N$ dari $\frac{x + 5}{x^{2} - 3 x - 18}=\frac{N}{4 x^{4} + 24 x^{3} - 99 x^{2} - 891 x - 1458}$.

88. Cari LCD dari $x^{3} - 27 x - 54, 2 x^{3} - 15 x^{2} - 36 x + 324, 4 x^{3} + 48 x^{2} + 189 x + 243$.

89. Tentukan $N$ dari $\frac{x + 6}{x^{2} - 3 x - 28}=\frac{N}{4 x^{4} + 32 x^{3} - 123 x^{2} - 1595 x - 3388}$.

90. Cari LCD dari $x^{3} + x^{2} - 40 x - 112, 2 x^{3} - 17 x^{2} - 56 x + 539, 4 x^{3} + 60 x^{2} + 297 x + 484$.

91. Tentukan $N$ dari $\frac{x + 7}{x^{2} - 3 x - 40}=\frac{N}{4 x^{4} + 40 x^{3} - 147 x^{2} - 2587 x - 6760}$.

92. Cari LCD dari $x^{3} + 2 x^{2} - 55 x - 200, 2 x^{3} - 19 x^{2} - 80 x + 832, 4 x^{3} + 72 x^{2} + 429 x + 845$.

93. Tentukan $N$ dari $\frac{x + 8}{x^{2} - 3 x - 54}=\frac{N}{4 x^{4} + 48 x^{3} - 171 x^{2} - 3915 x - 12150}$.

94. Cari LCD dari $x^{3} + 3 x^{2} - 72 x - 324, 2 x^{3} - 21 x^{2} - 108 x + 1215, 4 x^{3} + 84 x^{2} + 585 x + 1350$.

95. Tentukan $N$ dari $\frac{x + 9}{x^{2} - 3 x - 70}=\frac{N}{4 x^{4} + 56 x^{3} - 195 x^{2} - 5627 x - 20230}$.

96. Cari LCD dari $x^{3} + 4 x^{2} - 91 x - 490, 2 x^{3} - 23 x^{2} - 140 x + 1700, 4 x^{3} + 96 x^{2} + 765 x + 2023$.

97. Tentukan $N$ dari $\frac{x + 10}{x^{2} - 3 x - 88}=\frac{N}{4 x^{4} + 64 x^{3} - 219 x^{2} - 7771 x - 31768}$.

98. Cari LCD dari $x^{3} + 5 x^{2} - 112 x - 704, 2 x^{3} - 25 x^{2} - 176 x + 2299, 4 x^{3} + 108 x^{2} + 969 x + 2888$.

99. Selesaikan $\frac{2}{x - 1}=\frac{3}{x + 3}$.

100. Selesaikan $\frac{2}{x - 2}-\frac{3}{x + 4}=\frac{2}{\left(x - 2\right) \left(x + 4\right)}$.

101. Selesaikan $\frac{2 x - 3}{x - 3}=\frac{3}{x - 3}$.

102. Selesaikan $\frac{5}{x - 4}=\frac{6}{x + 6}$.

103. Selesaikan $\frac{2}{x - 5}-\frac{3}{x + 7}=\frac{5}{\left(x - 5\right) \left(x + 7\right)}$.

104. Selesaikan $\frac{2 x - 6}{x - 6}=\frac{6}{x - 6}$.

105. Selesaikan $\frac{8}{x - 7}=\frac{9}{x + 9}$.

106. Selesaikan $\frac{2}{x - 8}-\frac{3}{x + 10}=\frac{8}{\left(x - 8\right) \left(x + 10\right)}$.

107. Selesaikan $\frac{2 x - 9}{x - 9}=\frac{9}{x - 9}$.

108. Selesaikan $\frac{11}{x - 10}=\frac{12}{x + 12}$.

109. Selesaikan $\frac{2}{x - 11}-\frac{3}{x + 13}=\frac{11}{\left(x - 11\right) \left(x + 13\right)}$.

110. Selesaikan $\frac{2 x - 12}{x - 12}=\frac{12}{x - 12}$.

111. Selesaikan $\frac{14}{x - 13}=\frac{15}{x + 15}$.

112. Selesaikan $\frac{2}{x - 14}-\frac{3}{x + 16}=\frac{14}{\left(x - 14\right) \left(x + 16\right)}$.

113. Selesaikan $\frac{2 x - 15}{x - 15}=\frac{15}{x - 15}$.

114. Sederhanakan dengan dua metode $\frac{2 + \frac{1}{x}}{3 - \frac{2}{x}}$.

115. Sederhanakan dengan dua metode $\frac{1 - \frac{3}{x} - \frac{2}{x^{2}}}{1 + \frac{4}{x} + \frac{2}{x^{2}}}$.

116. Sederhanakan dengan dua metode $\frac{2 + \frac{3}{x}}{3 - \frac{4}{x}}$.

117. Sederhanakan dengan dua metode $\frac{1 - \frac{5}{x} - \frac{4}{x^{2}}}{1 + \frac{6}{x} + \frac{4}{x^{2}}}$.

118. Sederhanakan dengan dua metode $\frac{2 + \frac{5}{x}}{3 - \frac{6}{x}}$.

119. Sederhanakan dengan dua metode $\frac{1 - \frac{7}{x} - \frac{6}{x^{2}}}{1 + \frac{8}{x} + \frac{6}{x^{2}}}$.

120. Sederhanakan dengan dua metode $\frac{2 + \frac{7}{x}}{3 - \frac{8}{x}}$.

121. Sederhanakan dengan dua metode $\frac{1 - \frac{9}{x} - \frac{8}{x^{2}}}{1 + \frac{10}{x} + \frac{8}{x^{2}}}$.

122. Sederhanakan dengan dua metode $\frac{2 + \frac{9}{x}}{3 - \frac{10}{x}}$.

123. Sederhanakan dengan dua metode $\frac{1 - \frac{11}{x} - \frac{10}{x^{2}}}{1 + \frac{12}{x} + \frac{10}{x^{2}}}$.

124. Bagilah $- 2 x^{5} - x^{4} + 2 x^{3} - 2 x^{2} + 2 x - 5$ oleh $2 x^{2} + x + 2$.

125. Bagilah $3 x^{7} + x^{5} + 12 x^{4} - 6 x^{3} + 3 x^{2} + 7 x - 6$ oleh $3 x^{3} + x + 3$.

126. Bagilah $- x^{9} - x^{6} - 2 x^{4} + 4 x^{2} + 14 x - 7$ oleh $x^{4} + x + 4$.

127. Bagilah $2 x^{11} + x^{7} + 3 x^{6} - 4 x^{5} + x^{2} - x - 2$ oleh $2 x^{5} + x + 1$.

128. Bagilah $- 4 x^{3} + 6 x^{2} - 4 x - 1$ oleh $4 x + 2$.

129. Bagilah $x^{5} + x^{4} + 6 x^{3} + x^{2} + 7 x - 8$ oleh $x^{2} + x + 3$.

130. Bagilah $- 2 x^{7} - x^{5} + 4 x^{4} - 4 x^{3} + 4 x^{2} + 14 x - 9$ oleh $2 x^{3} + x + 4$.

131. Bagilah $3 x^{9} + x^{6} + 4 x^{5} - 6 x^{4} + x^{2} - x - 2$ oleh $3 x^{4} + x + 1$.

132. Bagilah $- x^{11} - x^{7} - 2 x^{5} + 2 x^{2} + 2 x - 3$ oleh $x^{5} + x + 2$.

133. Bagilah $3 x^{3} + 12 x^{2} + 3 x - 4$ oleh $3 x + 3$.

134. Bagilah $- 3 x^{5} - x^{4} + 8 x^{3} - 2 x^{2} + 14 x - 5$ oleh $3 x^{2} + x + 4$.

135. Bagilah $x^{7} + x^{5} + 2 x^{4} - 2 x^{3} + x^{2} - x - 2$ oleh $x^{3} + x + 1$.

136. Bagilah $- 2 x^{9} - x^{6} + 2 x^{5} - 4 x^{4} + 2 x^{2} + 2 x - 5$ oleh $2 x^{4} + x + 2$.

137. Bagilah $3 x^{11} + x^{7} + 12 x^{6} - 6 x^{5} + 3 x^{2} + 7 x - 6$ oleh $3 x^{5} + x + 3$.

138. Bagilah $- 2 x^{3} + 4 x^{2} + 12 x - 7$ oleh $2 x + 4$.

139. Buktikan $-7/12=7/(-12)=-(7/12)$.

140. Buktikan $(-9)/(-11)=9/11$.

141. Apakah $5/(-6)=(-5)/(-6)$?

142. Isi $N$: $-4/(x-7)=N/(x-7)$.

143. Isi $N$: $(2x-3)/(5-2x)=N/(2x-5)$.

144. Isi $N$: $(-3x-8)/(-x-4)=N/(x+4)$.

145. Isi $N$: $(a+9)/(-a+1)=N/(a-1)$.

146. Isi $D$: $-(7a+1)/(4a-3)=(7a+1)/D$. Pilih bentuk lawan denominator.

147. Isi $D$: $(-5r-2)/(3r-4)=(5r+2)/D$.

148. Isolasi $s$ dari $z=x-x/s$.

149. Isolasi $t$ dari $A=P(1+rt)$.

150. Isolasi $E$ dari $1/R=1/E+1/F$.

151. Isolasi $t$ dari $Q=3mn/(s+t)$.

152. Isolasi $r$ dari $J=V/(R+r)$.

153. Kurangi bilangan sama dari $9/14$ agar menjadi $2/3$.

154. Tambahkan bilangan sama pada $11/17$ agar menjadi $3/4$.

155. Cari bilangan dengan $2x/3+1/x=11/3$.

156. Cari bilangan dengan $x/4+1/x=-5/4$.

157. Dua pekerja sendiri memerlukan 2/3 jam dan 3/2 jam. Waktu bersama?

158. Inlet 9 jam, outlet 15 jam. Pengisian?

159. Dua inlet 11 dan 22 jam. Waktu?

160. Gelembung ideal $r=0.03$ m, $T=0.06$ N/m. Hitung $P$, lalu cari $r$ jika $P=6$ Pa.

161. Lensa ideal: cari $f$ untuk $p=9,q=6$ cm; lalu $p$ bila $f=q=6$ cm; lalu $q$ jika $f=3,p=12$ cm.

162. Bagilah $x^{12}-x^8+2x^4-2$ oleh $x^4-1$.

163. Bagilah $3x^{10}+12x^5+12$ oleh $x^5+2$.

164. Sederhanakan $\frac{6a^7b^3-9a^4b}{3a^3b^2}$.

165. Sederhanakan $\frac{(1+2/x)}{(1-3/x)}$ dengan kedua metode.

## 5. Pembahasan latihan tambahan

1. $\mathbb R\setminus \left\{-1, 0, 3\right\}$; nol pembagi dilarang.

2. $\mathbb R\setminus \left\{-2, 2\right\}$; nol pembagi dilarang.

3. $\mathbb R\setminus \left\{-2, 3\right\}$; nol pembagi dilarang.

4. $\mathbb R\setminus \left\{-4, 0, 6\right\}$; nol pembagi dilarang.

5. $\mathbb R\setminus \left\{- \sqrt{7}, \sqrt{7}\right\}$; nol pembagi dilarang.

6. $\mathbb R\setminus \left\{- \frac{7}{2}, 6\right\}$; nol pembagi dilarang.

7. $\mathbb R\setminus \left\{-7, 0, 9\right\}$; nol pembagi dilarang.

8. $\mathbb R\setminus \left\{- \sqrt{10}, \sqrt{10}\right\}$; nol pembagi dilarang.

9. $\mathbb R\setminus \left\{-5, 9\right\}$; nol pembagi dilarang.

10. $\mathbb R\setminus \left\{-10, 0, 12\right\}$; nol pembagi dilarang.

11. $\mathbb R\setminus \left\{- \sqrt{13}, \sqrt{13}\right\}$; nol pembagi dilarang.

12. $\mathbb R\setminus \left\{- \frac{13}{2}, 12\right\}$; nol pembagi dilarang.

13. $\mathbb R\setminus \left\{-13, 0, 15\right\}$; nol pembagi dilarang.

14. $\mathbb R\setminus \left\{-4, 4\right\}$; nol pembagi dilarang.

15. $\frac{3 \left(x + 2\right)}{2 x + 3}$; domain $\mathbb R\setminus \left\{- \frac{3}{2}, 1\right\}$.

16. $\frac{x^{2}}{3 \left(x + 2\right)}$; domain $\mathbb R\setminus \left\{-2, 0, - \sqrt{2}, \sqrt{2}\right\}$.

17. $- \frac{x + 5}{3 x + 8}$; domain $\mathbb R\setminus \left\{- \frac{8}{3}, \frac{3}{2}\right\}$.

18. $\frac{x^{4} y^{2}}{2 \left(a + b\right)}$; domain $6 x^{2} y \left(a + b\right)^{2}\ne0$.

19. $\frac{7 \left(x + 6\right)}{2 x + 7}$; domain $\mathbb R\setminus \left\{- \frac{7}{2}, 5\right\}$.

20. $\frac{1}{3 \left(x + 2\right)}$; domain $\mathbb R\setminus \left\{-2, 0, - \sqrt{6}, \sqrt{6}\right\}$.

21. $- \frac{x + 9}{3 \left(x + 4\right)}$; domain $\mathbb R\setminus \left\{-4, \frac{7}{2}\right\}$.

22. $\frac{x^{3} y^{2}}{2 \left(a + b\right)}$; domain $6 x^{2} y \left(a + b\right)^{2}\ne0$.

23. $\frac{11 \left(x + 10\right)}{2 x + 11}$; domain $\mathbb R\setminus \left\{- \frac{11}{2}, 9\right\}$.

24. $\frac{x^{4}}{3 \left(x + 2\right)}$; domain $\mathbb R\setminus \left\{-2, 0, - \sqrt{10}, \sqrt{10}\right\}$.

25. $- \frac{x + 13}{3 x + 16}$; domain $\mathbb R\setminus \left\{- \frac{16}{3}, \frac{11}{2}\right\}$.

26. $\frac{x^{2} y^{2}}{2 \left(a + b\right)}$; domain $6 x^{2} y \left(a + b\right)^{2}\ne0$.

27. $\frac{15 \left(x + 14\right)}{2 x + 15}$; domain $\mathbb R\setminus \left\{- \frac{15}{2}, 13\right\}$.

28. $\frac{x^{2}}{3 \left(x + 2\right)}$; domain $\mathbb R\setminus \left\{-2, 0, - \sqrt{14}, \sqrt{14}\right\}$.

29. $- \frac{x + 17}{3 x + 20}$; domain $\mathbb R\setminus \left\{- \frac{20}{3}, \frac{15}{2}\right\}$.

30. $\frac{x y^{2}}{2 \left(a + b\right)}$; domain $6 x^{2} y \left(a + b\right)^{2}\ne0$.

31. $\frac{19 \left(x + 18\right)}{2 x + 19}$; domain $\mathbb R\setminus \left\{- \frac{19}{2}, 17\right\}$.

32. $\frac{1}{3 \left(x + 2\right)}$; domain $\mathbb R\setminus \left\{-2, 0, - 3 \sqrt{2}, 3 \sqrt{2}\right\}$.

33. $- \frac{x + 21}{3 \left(x + 8\right)}$; domain $\mathbb R\setminus \left\{-8, \frac{19}{2}\right\}$.

34. $\frac{y^{2}}{2 \left(a + b\right)}$; domain $6 x^{2} y \left(a + b\right)^{2}\ne0$.

35. $\frac{23 \left(x + 22\right)}{2 x + 23}$; domain $\mathbb R\setminus \left\{- \frac{23}{2}, 21\right\}$.

36. $\frac{x^{4}}{3 \left(x + 2\right)}$; domain $\mathbb R\setminus \left\{-2, 0, - \sqrt{22}, \sqrt{22}\right\}$.

37. $- \frac{x + 25}{3 x + 28}$; domain $\mathbb R\setminus \left\{- \frac{28}{3}, \frac{23}{2}\right\}$.

38. $\frac{x^{4} y^{2}}{2 \left(a + b\right)}$; domain $6 x^{2} y \left(a + b\right)^{2}\ne0$.

39. $\frac{27 \left(x + 26\right)}{2 x + 27}$; domain $\mathbb R\setminus \left\{- \frac{27}{2}, 25\right\}$.

40. $\frac{x^{2}}{3 \left(x + 2\right)}$; domain $\mathbb R\setminus \left\{-2, 0, - \sqrt{26}, \sqrt{26}\right\}$.

41. $- \frac{x + 29}{3 x + 32}$; domain $\mathbb R\setminus \left\{- \frac{32}{3}, \frac{27}{2}\right\}$.

42. $\frac{x^{3} y^{2}}{2 \left(a + b\right)}$; domain $6 x^{2} y \left(a + b\right)^{2}\ne0$.

43. $\frac{4 \left(2 x - 1\right)}{x + 1}$; domain $\mathbb R\setminus \left\{-2, -1, 3\right\}$.

44. $\frac{5 x^{2} + 8 x + 18}{\left(x - 4\right) \left(x + 3\right) \left(2 x + 5\right)}$; domain $\mathbb R\setminus \left\{-3, - \frac{5}{2}, 4\right\}$.

45. $\frac{8 x^{2} + 17 x - 30}{2 \left(x - 5\right) \left(x + 3\right) \left(x + 4\right)}$; domain $\mathbb R\setminus \left\{-4, -3, 5\right\}$.

46. $\frac{x + 8}{x + 5}$; domain $\mathbb R\setminus \left\{-5\right\}$.

47. $\left(x - 2\right)^{3} \left(x + 6\right)^{3}$; domain $\mathbb R\setminus \left\{-6, 2\right\}$.

48. $\frac{3 x^{2} - 17}{x - 3}$; domain $\mathbb R\setminus \left\{3\right\}$.

49. $\frac{a \left(a + 7 b\right)}{\left(a + b\right) \left(2 a - b\right) \left(3 a + b\right)}$; domain $\left(a + b\right) \left(2 a - b\right)\ne0;\ \left(a + b\right) \left(3 a + b\right)\ne0$.

50. $\frac{4 a b x^{3} y}{3}$; domain $2 a^{2} b\ne0;\ 9 x y\ne0$.

51. $\frac{4 \left(x + 2\right)^{2} \left(2 x - 3\right)}{\left(x + 1\right) \left(x + 3\right)^{2}}$; domain $\mathbb R\setminus \left\{-3, -2, -1, 6\right\}$.

52. $\frac{5 x^{2} + 18 x + 70}{\left(x - 2\right) \left(x + 4\right) \left(2 x + 5\right)}$; domain $\mathbb R\setminus \left\{-4, - \frac{5}{2}, 2\right\}$.

53. $\frac{8 x^{2} - 5 x - 121}{2 \left(x - 3\right) \left(x + 3\right) \left(x + 5\right)}$; domain $\mathbb R\setminus \left\{-5, -3, 3\right\}$.

54. $\frac{x + 24}{x + 6}$; domain $\mathbb R\setminus \left\{-6\right\}$.

55. $\left(x - 5\right)^{3} \left(x + 7\right)^{3}$; domain $\mathbb R\setminus \left\{-7, 5\right\}$.

56. $\frac{3 x^{2} + 2 x - 83}{x - 6}$; domain $\mathbb R\setminus \left\{6\right\}$.

57. $\frac{a \left(a + 7 b\right)}{\left(a + b\right) \left(2 a - b\right) \left(3 a + b\right)}$; domain $\left(a + b\right) \left(2 a - b\right)\ne0;\ \left(a + b\right) \left(3 a + b\right)\ne0$.

58. $\frac{4 a b x^{3} y}{3}$; domain $2 a^{2} b\ne0;\ 9 x y\ne0$.

59. $\frac{8 x \left(x + 2\right)^{2}}{\left(x + 1\right) \left(x + 4\right)^{2}}$; domain $\mathbb R\setminus \left\{-4, -2, -1, 4\right\}$.

60. $\frac{5 x^{2} + 23 x + 180}{\left(x - 5\right) \left(x + 5\right) \left(2 x + 5\right)}$; domain $\mathbb R\setminus \left\{-5, - \frac{5}{2}, 5\right\}$.

61. $\frac{8 x^{2} - 27 x - 228}{2 \left(x - 6\right) \left(x + 3\right) \left(x + 6\right)}$; domain $\mathbb R\setminus \left\{-6, -3, 6\right\}$.

62. $\frac{x + 40}{x + 7}$; domain $\mathbb R\setminus \left\{-7\right\}$.

63. $\left(x - 3\right)^{3} \left(x + 1\right)^{3}$; domain $\mathbb R\setminus \left\{-1, 3\right\}$.

64. $\frac{3 x^{2} + 14 x - 87}{x - 4}$; domain $\mathbb R\setminus \left\{4\right\}$.

65. $\frac{a \left(a + 7 b\right)}{\left(a + b\right) \left(2 a - b\right) \left(3 a + b\right)}$; domain $\left(a + b\right) \left(2 a - b\right)\ne0;\ \left(a + b\right) \left(3 a + b\right)\ne0$.

66. $\frac{4 a b x^{3} y}{3}$; domain $2 a^{2} b\ne0;\ 9 x y\ne0$.

67. $\frac{4 \left(x + 2\right)^{2} \left(2 x + 3\right)}{\left(x + 1\right) \left(x + 5\right)^{2}}$; domain $\mathbb R\setminus \left\{-5, -2, -1, 2\right\}$.

68. $\frac{5 x^{2} + 33 x + 208}{\left(x - 3\right) \left(x + 6\right) \left(2 x + 5\right)}$; domain $\mathbb R\setminus \left\{-6, - \frac{5}{2}, 3\right\}$.

69. $\frac{8 x^{2} - 49 x - 351}{2 \left(x - 4\right) \left(x + 3\right) \left(x + 7\right)}$; domain $\mathbb R\setminus \left\{-7, -3, 4\right\}$.

70. $\frac{x + 56}{x + 1}$; domain $\mathbb R\setminus \left\{-1\right\}$.

71. $\left(x - 6\right)^{3} \left(x + 2\right)^{3}$; domain $\mathbb R\setminus \left\{-2, 6\right\}$.

72. $\frac{3 x^{2} + 26 x - 59}{x - 2}$; domain $\mathbb R\setminus \left\{2\right\}$.

73. $\frac{a \left(a + 7 b\right)}{\left(a + b\right) \left(2 a - b\right) \left(3 a + b\right)}$; domain $\left(a + b\right) \left(2 a - b\right)\ne0;\ \left(a + b\right) \left(3 a + b\right)\ne0$.

74. $\frac{4 a b x^{3} y}{3}$; domain $2 a^{2} b\ne0;\ 9 x y\ne0$.

75. $\frac{x + 5}{2 \left(x - 3\right) \left(x + 1\right)}$; domain $\mathbb R\setminus \left\{-2, -1, 3\right\}$.

76. $\frac{3 a x - 3 a + 5 b x + 7 b}{\left(a - 3 b\right) \left(a + b\right) \left(2 a + b\right)}$; domain $\left(a - 3 b\right) \left(2 a + b\right)\ne0;\ \left(a - 3 b\right) \left(a + b\right)\ne0;\ \left(a + b\right) \left(2 a + b\right)\ne0$.

77. $\frac{x + 10}{2 \left(x - 5\right) \left(x + 3\right)}$; domain $\mathbb R\setminus \left\{-3, 5\right\}$.

78. $\frac{3 a x - 7 a + 5 b x + 13 b}{\left(a - 3 b\right) \left(a + b\right) \left(2 a + b\right)}$; domain $\left(a - 3 b\right) \left(2 a + b\right)\ne0;\ \left(a - 3 b\right) \left(a + b\right)\ne0;\ \left(a + b\right) \left(2 a + b\right)\ne0$.

79. $\frac{x^{2} + 19 x + 58}{2 \left(x - 7\right) \left(x + 4\right) \left(x + 5\right)}$; domain $\mathbb R\setminus \left\{-5, -4, 7\right\}$.

80. $\frac{3 a x - 11 a + 5 b x + 19 b}{\left(a - 3 b\right) \left(a + b\right) \left(2 a + b\right)}$; domain $\left(a - 3 b\right) \left(2 a + b\right)\ne0;\ \left(a - 3 b\right) \left(a + b\right)\ne0;\ \left(a + b\right) \left(2 a + b\right)\ne0$.

81. $\frac{x^{2} + 25 x + 94}{2 \left(x - 9\right) \left(x + 5\right) \left(x + 7\right)}$; domain $\mathbb R\setminus \left\{-7, -5, 9\right\}$.

82. $\frac{3 a x - 15 a + 5 b x + 25 b}{\left(a - 3 b\right) \left(a + b\right) \left(2 a + b\right)}$; domain $\left(a - 3 b\right) \left(2 a + b\right)\ne0;\ \left(a - 3 b\right) \left(a + b\right)\ne0;\ \left(a + b\right) \left(2 a + b\right)\ne0$.

83. $N=\left(x + 3\right) \left(2 x + 5\right)^{2}$; domain hasil target $\mathbb R\setminus \left\{- \frac{5}{2}, -1, 4\right\}$, asal $\mathbb R\setminus \left\{-1, 4\right\}$.

84. $\left(x - 4\right)^{2} \left(x + 1\right)^{2} \left(2 x + 5\right)^{2}$; setiap faktor pangkat maksimum 2.

85. $N=\left(x + 4\right) \left(2 x + 7\right)^{2}$; domain hasil target $\mathbb R\setminus \left\{- \frac{7}{2}, -2, 5\right\}$, asal $\mathbb R\setminus \left\{-2, 5\right\}$.

86. $\left(x - 5\right)^{2} \left(x + 2\right)^{2} \left(2 x + 7\right)^{2}$; setiap faktor pangkat maksimum 2.

87. $N=\left(x + 5\right) \left(2 x + 9\right)^{2}$; domain hasil target $\mathbb R\setminus \left\{- \frac{9}{2}, -3, 6\right\}$, asal $\mathbb R\setminus \left\{-3, 6\right\}$.

88. $\left(x - 6\right)^{2} \left(x + 3\right)^{2} \left(2 x + 9\right)^{2}$; setiap faktor pangkat maksimum 2.

89. $N=\left(x + 6\right) \left(2 x + 11\right)^{2}$; domain hasil target $\mathbb R\setminus \left\{- \frac{11}{2}, -4, 7\right\}$, asal $\mathbb R\setminus \left\{-4, 7\right\}$.

90. $\left(x - 7\right)^{2} \left(x + 4\right)^{2} \left(2 x + 11\right)^{2}$; setiap faktor pangkat maksimum 2.

91. $N=\left(x + 7\right) \left(2 x + 13\right)^{2}$; domain hasil target $\mathbb R\setminus \left\{- \frac{13}{2}, -5, 8\right\}$, asal $\mathbb R\setminus \left\{-5, 8\right\}$.

92. $\left(x - 8\right)^{2} \left(x + 5\right)^{2} \left(2 x + 13\right)^{2}$; setiap faktor pangkat maksimum 2.

93. $N=\left(x + 8\right) \left(2 x + 15\right)^{2}$; domain hasil target $\mathbb R\setminus \left\{- \frac{15}{2}, -6, 9\right\}$, asal $\mathbb R\setminus \left\{-6, 9\right\}$.

94. $\left(x - 9\right)^{2} \left(x + 6\right)^{2} \left(2 x + 15\right)^{2}$; setiap faktor pangkat maksimum 2.

95. $N=\left(x + 9\right) \left(2 x + 17\right)^{2}$; domain hasil target $\mathbb R\setminus \left\{- \frac{17}{2}, -7, 10\right\}$, asal $\mathbb R\setminus \left\{-7, 10\right\}$.

96. $\left(x - 10\right)^{2} \left(x + 7\right)^{2} \left(2 x + 17\right)^{2}$; setiap faktor pangkat maksimum 2.

97. $N=\left(x + 10\right) \left(2 x + 19\right)^{2}$; domain hasil target $\mathbb R\setminus \left\{- \frac{19}{2}, -8, 11\right\}$, asal $\mathbb R\setminus \left\{-8, 11\right\}$.

98. $\left(x - 11\right)^{2} \left(x + 8\right)^{2} \left(2 x + 19\right)^{2}$; setiap faktor pangkat maksimum 2.

99. Domain $\mathbb R\setminus \left\{-3, 1\right\}$; bentuk tanpa pecahan $9 - x=0$, kandidat $\left\{9\right\}$, solusi $\left\{9\right\}$.

100. Domain $\mathbb R\setminus \left\{-4, 2\right\}$; bentuk tanpa pecahan $12 - x=0$, kandidat $\left\{12\right\}$, solusi $\left\{12\right\}$.

101. Domain $\mathbb R\setminus \left\{3\right\}$; bentuk tanpa pecahan $2 x - 6=0$, kandidat $\left\{3\right\}$, solusi $\emptyset$.

102. Domain $\mathbb R\setminus \left\{-6, 4\right\}$; bentuk tanpa pecahan $54 - x=0$, kandidat $\left\{54\right\}$, solusi $\left\{54\right\}$.

103. Domain $\mathbb R\setminus \left\{-7, 5\right\}$; bentuk tanpa pecahan $24 - x=0$, kandidat $\left\{24\right\}$, solusi $\left\{24\right\}$.

104. Domain $\mathbb R\setminus \left\{6\right\}$; bentuk tanpa pecahan $2 x - 12=0$, kandidat $\left\{6\right\}$, solusi $\emptyset$.

105. Domain $\mathbb R\setminus \left\{-9, 7\right\}$; bentuk tanpa pecahan $135 - x=0$, kandidat $\left\{135\right\}$, solusi $\left\{135\right\}$.

106. Domain $\mathbb R\setminus \left\{-10, 8\right\}$; bentuk tanpa pecahan $36 - x=0$, kandidat $\left\{36\right\}$, solusi $\left\{36\right\}$.

107. Domain $\mathbb R\setminus \left\{9\right\}$; bentuk tanpa pecahan $2 x - 18=0$, kandidat $\left\{9\right\}$, solusi $\emptyset$.

108. Domain $\mathbb R\setminus \left\{-12, 10\right\}$; bentuk tanpa pecahan $252 - x=0$, kandidat $\left\{252\right\}$, solusi $\left\{252\right\}$.

109. Domain $\mathbb R\setminus \left\{-13, 11\right\}$; bentuk tanpa pecahan $48 - x=0$, kandidat $\left\{48\right\}$, solusi $\left\{48\right\}$.

110. Domain $\mathbb R\setminus \left\{12\right\}$; bentuk tanpa pecahan $2 x - 24=0$, kandidat $\left\{12\right\}$, solusi $\emptyset$.

111. Domain $\mathbb R\setminus \left\{-15, 13\right\}$; bentuk tanpa pecahan $405 - x=0$, kandidat $\left\{405\right\}$, solusi $\left\{405\right\}$.

112. Domain $\mathbb R\setminus \left\{-16, 14\right\}$; bentuk tanpa pecahan $60 - x=0$, kandidat $\left\{60\right\}$, solusi $\left\{60\right\}$.

113. Domain $\mathbb R\setminus \left\{15\right\}$; bentuk tanpa pecahan $2 x - 30=0$, kandidat $\left\{15\right\}$, solusi $\emptyset$.

114. $\frac{2 x + 1}{3 x - 2}$; domain $\mathbb R\setminus \left\{0, \frac{2}{3}\right\}$.

115. $\frac{x^{2} - 3 x - 2}{x^{2} + 4 x + 2}$; domain $\mathbb R\setminus \left\{0, -2 - \sqrt{2}, -2 + \sqrt{2}\right\}$.

116. $\frac{2 x + 3}{3 x - 4}$; domain $\mathbb R\setminus \left\{0, \frac{4}{3}\right\}$.

117. $\frac{x^{2} - 5 x - 4}{x^{2} + 6 x + 4}$; domain $\mathbb R\setminus \left\{0, -3 - \sqrt{5}, -3 + \sqrt{5}\right\}$.

118. $\frac{2 x + 5}{3 \left(x - 2\right)}$; domain $\mathbb R\setminus \left\{0, 2\right\}$.

119. $\frac{x^{2} - 7 x - 6}{x^{2} + 8 x + 6}$; domain $\mathbb R\setminus \left\{0, -4 - \sqrt{10}, -4 + \sqrt{10}\right\}$.

120. $\frac{2 x + 7}{3 x - 8}$; domain $\mathbb R\setminus \left\{0, \frac{8}{3}\right\}$.

121. $\frac{x^{2} - 9 x - 8}{x^{2} + 10 x + 8}$; domain $\mathbb R\setminus \left\{0, -5 - \sqrt{17}, -5 + \sqrt{17}\right\}$.

122. $\frac{2 x + 9}{3 x - 10}$; domain $\mathbb R\setminus \left\{0, \frac{10}{3}\right\}$.

123. $\frac{x^{2} - 11 x - 10}{x^{2} + 12 x + 10}$; domain $\mathbb R\setminus \left\{0, -6 - \sqrt{26}, -6 + \sqrt{26}\right\}$.

124. $Q=- x^{3} + 2 x - 2, R=-1$; cek $P=DQ+R$; domain pecahan $\mathbb R$.

125. $Q=x^{4} + 3 x - 2, R=0$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \left\{- \frac{\sqrt[3]{\frac{27}{2} + \frac{\sqrt{733}}{2}}}{3} + \frac{1}{3 \sqrt[3]{\frac{27}{2} + \frac{\sqrt{733}}{2}}}\right\}$.

126. $Q=- x^{5} + 4 x - 2, R=1$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \mathbb{R} \cap \left\{- \frac{i \sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} - \frac{2}{\sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}}{2} - \frac{\sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}}{2}, - \frac{i \sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + \frac{2}{\sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}}{2} + \frac{\sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}}{2}, - \frac{\sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}}{2} + \frac{i \sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} - \frac{2}{\sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}}{2}, \frac{\sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}}{2} + \frac{i \sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + \frac{2}{\sqrt{\frac{8}{3 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}} + 2 \sqrt[3]{\frac{1}{16} + \frac{\sqrt{49071} i}{144}}}}{2}\right\}$.

127. $Q=x^{6} + x - 2, R=0$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \left\{\operatorname{CRootOf} {\left(2 x^{5} + x + 1, 0\right)}\right\}$.

128. $Q=- x^{2} + 2 x - 2, R=3$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \left\{- \frac{1}{2}\right\}$.

129. $Q=x^{3} + 3 x - 2, R=-2$; cek $P=DQ+R$; domain pecahan $\mathbb R$.

130. $Q=- x^{4} + 4 x - 2, R=-1$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \left\{- \frac{\sqrt[3]{27 + \frac{3 \sqrt{1302}}{4}}}{3} + \frac{1}{2 \sqrt[3]{27 + \frac{3 \sqrt{1302}}{4}}}\right\}$.

131. $Q=x^{5} + x - 2, R=0$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \mathbb{R} \cap \left\{- \frac{i \sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} - \frac{2}{3 \sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}}{2} - \frac{\sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}}{2}, - \frac{i \sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + \frac{2}{3 \sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}}{2} + \frac{\sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}}{2}, - \frac{\sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}}{2} + \frac{i \sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} - \frac{2}{3 \sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}}{2}, \frac{\sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}}{2} + \frac{i \sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + \frac{2}{3 \sqrt{\frac{2}{9 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}} + 2 \sqrt[3]{\frac{1}{144} + \frac{\sqrt{247} i}{432}}}}{2}\right\}$.

132. $Q=- x^{6} + 2 x - 2, R=1$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \mathbb{R} \cap \left\{-1, \frac{1}{4} - \frac{i \sqrt{\frac{5}{6} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} - \frac{5}{4 \sqrt{- \frac{5}{12} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}}{2} + \frac{\sqrt{- \frac{5}{12} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}}{2}, \frac{1}{4} - \frac{i \sqrt{\frac{5}{6} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + \frac{5}{4 \sqrt{- \frac{5}{12} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}}{2} - \frac{\sqrt{- \frac{5}{12} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}}{2}, \frac{1}{4} - \frac{\sqrt{- \frac{5}{12} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}}{2} + \frac{i \sqrt{\frac{5}{6} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + \frac{5}{4 \sqrt{- \frac{5}{12} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}}{2}, \frac{1}{4} + \frac{\sqrt{- \frac{5}{12} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}}{2} + \frac{i \sqrt{\frac{5}{6} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} - \frac{5}{4 \sqrt{- \frac{5}{12} + \frac{11}{9 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}} + 2 \sqrt[3]{- \frac{35}{216} + \frac{\sqrt{1047} i}{72}}}}{2}\right\}$.

133. $Q=x^{2} + 3 x - 2, R=2$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \left\{-1\right\}$.

134. $Q=- x^{3} + 4 x - 2, R=3$; cek $P=DQ+R$; domain pecahan $\mathbb R$.

135. $Q=x^{4} + x - 2, R=0$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \left\{- \frac{\sqrt[3]{\frac{27}{2} + \frac{3 \sqrt{93}}{2}}}{3} + \frac{1}{\sqrt[3]{\frac{27}{2} + \frac{3 \sqrt{93}}{2}}}\right\}$.

136. $Q=- x^{5} + 2 x - 2, R=-1$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \mathbb{R} \cap \left\{- \frac{i \sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} - \frac{1}{\sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}}{2} - \frac{\sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}}{2}, - \frac{i \sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + \frac{1}{\sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}}{2} + \frac{\sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}}{2}, - \frac{\sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}}{2} + \frac{i \sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} - \frac{1}{\sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}}{2}, \frac{\sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}}{2} + \frac{i \sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + \frac{1}{\sqrt{\frac{2}{3 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}} + 2 \sqrt[3]{\frac{1}{64} + \frac{\sqrt{12207} i}{576}}}}{2}\right\}$.

137. $Q=x^{6} + 3 x - 2, R=0$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \left\{\operatorname{CRootOf} {\left(3 x^{5} + x + 3, 0\right)}\right\}$.

138. $Q=- x^{2} + 4 x - 2, R=1$; cek $P=DQ+R$; domain pecahan $\mathbb R\setminus \left\{-2\right\}$.

139. Setiap bentuk adalah lawan dari $7/12$; untuk $(-7)/12=7/(-12)$, perkalian silang memberi 84 pada kedua ruas.

140. Perkalian silang memberi −99 pada kedua ruas; dua denominator nonnol.

141. Tidak: kiri negatif, kanan positif. Perkalian silang berbeda tanda.

142. $N=-4$, $x\ne7$.

143. $N=-2x+3$, $x\ne5/2$.

144. $N=3x+8$, $x\ne-4$.

145. $N=-a-9$, $a\ne1$.

146. $D=3-4a$, domain $a\ne3/4$.

147. $D=4-3r$, $r\ne4/3$.

148. $s\ne0$, $s(z-x)=-x$. Jika $z\ne x$ dan $x\ne0$, $s=x/(x-z)$; jika $x=z=0$, semua $s\ne0$; kasus lain kosong.

149. $t=(A-P)/(Pr)$ untuk $Pr\ne0$; jika $Pr=0$, semua $t$ bila $A=P$, lainnya kosong.

150. $R,E,F\ne0$; $E=RF/(F-R)$ jika $F\ne R$; jika $F=R$, kontradiksi.

151. Domain $s+t\ne0$; bila $Q,mn\ne0$, $t=3mn/Q-s$; keduanya nol: semua $t\ne-s$; tepat satu nol: kosong.

152. Domain $R+r\ne0$; $r=V/J-R$ bila $J,V\ne0$; keduanya nol: semua $r\ne-R$; tepat satu nol: kosong.

153. $(9-k)/(14-k)=2/3$ memberi $27-3k=28-2k$, $k=-1$. Cek $10/15=2/3$. Jika pengurangan mesti positif, tak layak.

154. $44+4k=51+3k$, $k=7$. Cek $18/24=3/4$.

155. $2x^2-11x+3=0$; $x=(11\pm\sqrt{97})/4$. Keduanya nonnol real irasional.

156. $x^2+5x+4=0$, $x=-1,-4$.

157. Laju $3/2+2/3=13/6$, waktu $6/13$ jam.

158. $1/9-1/15=2/45$, $t=45/2$ jam.

159. $1/11+1/22=3/22$, $22/3$ jam.

160. $P=8$ Pa; dengan $P=6$, $r=4(0.06)/6=0.04$ m.

161. $f=18/5$ cm; tak ada $p$ real berhingga bila $f=q$; $q=4$ cm.

162. $Q=x^8+2$, $R=0$; domain pecahan $x\ne\pm1$.

163. $Q=3x^5+6$, $R=0$, domain $x^5\ne-2$.

164. $2a^4b-3a/b$, $a,b\ne0$.

165. Gabungkan: $(x+2)/x$ dibagi $(x-3)/x$; atau kali $x$ atas dan bawah. Hasil $(x+2)/(x-3)$, $x\ne0,3$.

## 6. Ujian kompetensi (25 soal)

Usahakan tanpa catatan. Untuk tiap hasil quotient, cantumkan domain semula. Untuk pembagian polinomial, tulis hasil bagi, sisa dan cek perkalian balik.

1. Domain $(5x+1)/(x^2-7x-18)$.

2. Isi $N$: $-8/(x+6)=N/(x+6)$.

3. Isi $N$: $(3x-2)/(4-x)=N/(x-4)$.

4. Reduksi $42a^7b^4(a+1)^3(a-6)/(7a^2b(a-6))$.

5. Reduksi $(x^2+5x+6)/(x^2-2x-15)$.

6. Reduksi $(6x^2+x-2)/(3x^2+14x+8)$.

7. Tentukan $N$: $(x+4)/(x-2)=N/(x^2-7x+10)$.

8. LCD untuk $x^2+3x-10,x^2-3x-18,x^2+7x+10$.

9. $(4a+3)/(a+8)-(2a-5)/(a+8)$.

10. $(14x^4y^2)/(3a^3)\cdot(9a^4b)/(7x^2y)$.

11. $(y^2-2y-15)/(y^2+3y+2)\cdot(y^2+3y+2)/(y^2-7y+10)$.

12. $2/(x^2-x-6)+3/(x^2+4x+3)$.

13. $5/(3x+2)+7/(2x-1)$.

14. $(18x^4(x^2-4))/(5x-10)\div(6x^2-12x)/7$.

15. $(m-4)\div((3m-12)/(2m+1))$.

16. $(2x+1)/((2x-3)(x+4))-(x-2)/((2x-3)(x+1))$.

17. Selesaikan $2/(x+4)+3/(x-4)=x/(x^2-16)$.

18. Selesaikan $15/(y-5)+2=3y/(y-5)$.

19. Tambahkan bilangan sama ke pembilang/penyebut $7/4$ supaya $4/3$.

20. Dua pekerja 18 dan 27 jam, waktu bersama?

21. Lebar persegi panjang 2 cm lebih panjang daripada sepertiga panjang. Keliling 60 cm.

22. Pecahan kompleks $(5-2/x)/(3+4/x)$.

23. Pecahan kompleks $(1-3/x-4/x^2)/(1+3/x+2/x^2)$.

24. Bagi $x^3+8x^2+13x+6$ oleh $x+3$.

25. Bagi $3x^3+7x-2$ oleh $x-3$.

## 7. Pembahasan ujian (buka sesudah selesai)

1. Faktor $(x-9)(x+2)$; $x\ne9,-2$.

2. $N=-8$, $x\ne-6$.

3. $N=-3x+2$, $x\ne4$.

4. $6a^5b^3(a+1)^3$, $a,b\ne0,a\ne6$.

5. $(x+2)/(x-5)$, $x\ne-3,5$.

6. $(2x-1)/(x+4)$, $x\ne-2/3,-4$.

7. $N=(x+4)(x-5)$, target melarang 2,5; asal hanya 2.

8. Faktor $(x+5)(x-2),(x-6)(x+3),(x+5)(x+2)$; LCD $(x+5)(x-2)(x-6)(x+3)(x+2)$.

9. $(2a+8)/(a+8)$, $a\ne-8$.

10. $6abx^2y$, $a,x,y\ne0$.

11. $(y+3)/(y-2)$; $y\ne-1,-2,2,5$.

12. $(5x^2+5x-12)/((x-3)(x+2)(x+1)(x+3))$, $x\ne3,-2,-1,-3$.

13. $(31x+9)/((3x+2)(2x-1))$, $x\ne-2/3,1/2$.

14. $21x^3(x+2)/(5(x-2))$, $x\ne0,2$.

15. $(2m+1)/3$, $m\ne4,-1/2$.

16. $(x^2+x+9)/((2x-3)(x+4)(x+1))$, $x\ne3/2,-4,-1$.

17. $2(x-4)+3(x+4)=x$ menjadi $4x=-4$, $x=-1$ sah.

18. $15+2y-10=3y$, $y=5$ terlarang, kosong.

19. $21+3k=16+4k$, $k=5$, cek $12/9=4/3$.

20. $1/18+1/27=5/54$, waktu $54/5$ jam.

21. $2l+2(l/3+2)=60$, $l=21$, lebar 9 cm.

22. $(5x-2)/(3x+4)$, $x\ne0,-4/3$.

23. $(x-4)/(x+2)$, $x\ne0,-1,-2$.

24. $Q=x^2+5x-2$, $R=12$.

25. $Q=3x^2+9x+34$, $R=100$.

## 8. Matriks remediasi

Target 22 benar dari 25, dengan semua butir domain dan kandidat terlarang tepat (1,4,7,14,17,18,22,23). Jika salah 1–6: kembali ke 4.1 A. Salah 7–8: 4.1 C. Salah 9–16: 4.1 B dan D. Salah 17–18: 4.2 A. Salah 19–21: 4.2 B (bukan sekadar aljabar, tulis satuan dan kelayakan).

Salah 22–23: 4.1 E. Salah 24–25: 4.1 F. Ulangi paket dengan mengubah bilangan sambil mempertahankan struktur; verifikasi bentuk asli. Setelah itu lanjut ke persamaan kuadrat, bukan melompat ke kalkulus. Kelengkapan paket ini adalah audit materi sumber, bukan bukti seorang pembaca sudah lulus.
