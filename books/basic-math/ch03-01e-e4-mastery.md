# Bab 3.1 E — Paket E4: konsolidasi ekspresi dan persamaan aljabar

Ini bukan bab yang memperkenalkan jenis operasi baru. Kita akan **mengintegrasikan kemampuan** yang sebelumnya dipelajari terpisah. Sebuah persoalan aljabar jarang memberitahumu, “sekarang gunakan aturan nomor tiga”. Kamu perlu membaca struktur, memilih hukum yang sah, menghitung, dan memeriksa makna hasilnya. Itulah kemampuan yang diuji dalam paket E4.

**Prasyarat:** [1.1](ch01-01-language.md), [1.2](ch01-02-operation-laws.md), [1.3 A](ch01-03-equations.md), [2.3 A–B](ch02-03-exponents.md), [3.1 A](ch03-01-polynomials.md), [3.1 B](ch03-01b-polynomial-products.md), [3.1 C](ch03-01c-special-products.md), dan [3.1 D](ch03-01d-structure-evaluation.md).

**Kredit dan batas:** R2 Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010: tujuan §4.1 hlm. 197–198 hingga heading berikutnya, ringkasan §4.9 hlm. 249–250, suplementasi §4.10 hlm. 250–257, ujian §4.11 hlm. 257–258 dan bagian jawaban S4 hlm. 259–275 (hlm. 276 kosong dari materi ajar, Bab 5 mulai hlm. 277).

Semua dibaca sampai batas heading. Gambar halaman 197, 249–250, 252–258, 272–275 diperiksa untuk notasi, termasuk rumus rasional majemuk dan bentuk berpangkat nol. Paket ini menyusun tujuan terukur, ringkasan, latihan, ujian, kunci dan remediasi **orisinal**, tidak mereproduksi kumpulan soal sumber.

Kredit rincian isi §§4.2–4.8 tetap diberikan di Bab 3.1 A–D dan [register akademik](../../REFERENCES.md#r2).

## 1. Tujuan penguasaan terukur

Bukan sekadar “pernah melihat aljabar”. Saat kamu menyelesaikan paket ini, kamu harus mampu menunjukkan bukti penguasaan berikut.

| Sasaran | Tindakan yang dapat diperiksa | Sumber dan tempat belajar |
|---|---|---|
| Membaca ekspresi | Menunjuk suku pada tingkat kelompok tertentu, mengenali faktor di dalamnya, menemukan faktor bersama, menyatakan koefisien relatif terhadap bagian tertentu. | R2 §4.2; 1.1 dan 3.1 D |
| Membaca persamaan | Menjelaskan hubungan yang dinyatakan tanda sama dengan dan mengganti setiap peubah dengan nilai yang diberikan, termasuk yang negatif. | R2 §4.3; 1.3 dan 3.1 D |
| Mengenali polinomial | Membedakan bentuk polinomial dari bentuk rasional/noninteger, mengklasifikasikan jumlah suku, derajat suku/polinomial/persamaan dan setiap koefisien numerik. | R2 §4.4; 3.1 A |
| Menjumlah dan mengurang | Menjelaskan kesamaan bagian peubah, menggabungkan hanya suku sejenis, membuka kurung berikut tanda di depannya. | R2 §4.5; 3.1 A |
| Mengalikan | Mendistribusikan monomial, menangani tanda plus/minus di depan satu ekspresi, dan mendistribusikan setiap suku pada seluruh suku faktor lain. | R2 §4.6; 3.1 B |
| Mengembangkan pola khusus | Membuktikan kuadrat jumlah, kuadrat selisih, dan hasil kali jumlah-selisih; memakai pola hanya ketika strukturnya cocok. | R2 §4.7; 3.1 C |
| Menetapkan peran dan domain | Mengidentifikasi masukan/output, menentukan himpunan input real yang sah, menyatakan syarat tambahan model. | R2 §4.8; 3.1 C–D |

R2 §4.1 hlm. 197 mencantumkan sasaran identitas khusus terakhir dengan pengulangan $(a+b)(a+b)$. Kita tidak menafsirkan pengulangan itu sebagai identitas keempat; isi §4.7.3 dan ringkasan hlm. 250 dengan jelas mengajarkan pasangan $(a+b)(a-b)=a^2-b^2$. Pemahaman diukur dari teks pengajaran dan pembuktian matematika, bukan dari menyalin kekeliruan cetak.

## 2. Ringkasan yang menghubungkan konsep

### A. Struktur sebelum nilai

Ekspresi adalah notasi untuk menyatakan suatu kuantitas melalui bilangan, peubah dan operasi bermakna. Bilangan $17$ sendiri adalah ekspresi; $17=17$ adalah pernyataan kesetaraan, bukan ekspresi tunggal. Ekspresi $1/0$ terlihat seperti pembagian tetapi tidak mempunyai nilai real. Karena itu pembacaan notasi tidak boleh dipisahkan dari domain.

Suku adalah bagian suatu jumlah/pengurangan. Faktor adalah bagian suatu hasil kali. Koefisien adalah pengali relatif terhadap bagian yang dinyatakan. Jika kita meminta koefisien **numerik** suatu monomial, yang dimaksud adalah bilangan pengali seluruh bagian peubah; jika kita meminta koefisien relatif terhadap suatu subkelompok dalam hasil kali, sisa faktor mungkin mengandung huruf.

Contoh:

```math
E=-8p^2q(3r+1)+5p^2q.
```

Pada tingkat luar, ada dua suku tertulis: $-8p^2q(3r+1)$ dan $5p^2q$. Di dalam $(3r+1)$ terdapat dua suku lain, tetapi bukan dua suku tambahan di tingkat luar. Kedua suku luar berbagi faktor $p^2q$. Pada suku pertama koefisien relatif terhadap $p^2q$ adalah $-8(3r+1)$, sedangkan pengali numerik yang secara eksplisit terlihat sebelum kelompok adalah $-8$. Setelah ekspansi, koefisien numerik perlu dibaca dari bentuk polinomial baru.

Jangan tertukar antara koefisien dan eksponen. $7t$ berarti tujuh kali $t$; $t^7$ berarti tujuh faktor $t$. Kedua bentuk itu berbeda, misalnya saat $t=2$.

### B. Persamaan, evaluasi, domain

Sebuah persamaan $L=R$ menyatakan bahwa nilai kedua ruas sama untuk penugasan yang sedang dipertimbangkan. Ia bukan selalu identitas terhadap semua input. Pada suatu aturan $w=7r+4$, nilai $r$ dapat dipilih dan $w$ ditentukan. Bila $r=-2$ maka $w=7(-2)+4=-10$. Penggantian tanda harus masuk ke dalam kurung.

Domain alami real adalah himpunan masukan yang membuat semua operasi asal terdefinisi. Domain model adalah pembatasan yang dipilih sesuai konteks, misalnya waktu tidak negatif. Dua bentuk yang sama nilainya di domain bersama belum otomatis merupakan aturan dengan domain sama.

Misalkan sebuah alat menghasilkan skor tak berdimensi dari tiga masukan, dengan aturan matematika hipotetis

```math
J=\frac{18U}{V(k+2)}.
```

Jika $U=7$, $V=21$, $k=4$, maka $18U=126$, penyebut $21(6)=126$, sehingga $J=1$. Menghitung $126/21+2$ atau $126/21\cdot6$ tidak sama dengan membagi pembilang oleh **seluruh** penyebut. Untuk pilihan bebas $(U,V,k)$ real, domain menuntut $V\ne0$ dan $k\ne-2$.

Kedua kondisi itu harus terpenuhi secara bersamaan. Domain bukan satu himpunan nilai untuk $J$, tetapi himpunan tiga masukan. Notasi $\mathbb R^2$ (dipakai pada latihan) berarti himpunan seluruh pasangan terurut bilangan real, dan $\mathbb R^3$ seluruh kelompok terurut tiga bilangan real. Dalam kasus indeks ini, domain ialah himpunan $\{(U,V,k)\in\mathbb R^3:V\ne0,\ k\ne-2\}$.

### C. Polinomial dan derajat

Bentuk baku polinomial merupakan jumlah berhingga monomial dengan koefisien real dan pangkat peubah bilangan bulat tidak negatif. Satu, dua dan tiga suku tak nol berbeda berturut-turut disebut monomial, binomial dan trinomial. Konstanta nonnol merupakan polinomial derajat nol. Polinomial nol memiliki derajat tak terdefinisi dalam konvensi buku ini.

Derajat suku multipeubah adalah jumlah pangkat pada bagian peubah, bukan pangkat terbesar salah satu peubah. Derajat total polinomial adalah derajat tertinggi setelah menggabung suku sejenis dan membuang koefisien nol.

Pada persamaan polinomial, kita dapat melaporkan jenis menurut bentuk tertulis seperti yang diminta sumber R2, tetapi derajat efektif untuk penyelesaian adalah derajat $L-R$ setelah disederhanakan. Contoh $z^3+5z=z^3+2$ tertulis kubik, namun setelah mengurangkan kedua ruas menjadi $5z-2=0$, suatu persamaan linear.

Ekspresi $(5x^2y)^0$, dengan $x^2y\ne0$, memiliki nilai 1, derajat 0 setelah disederhanakan dan koefisien 1. Domain awal masih mengecualikan $x=0$ atau $y=0$. Kita mengikuti konvensi pangkat angka dalam bab sebelumnya; $0^0$ tidak diberi nilai universal. Dalam notasi polinomial formal, pangkat nol adalah faktor 1. Dua penggunaan itu perlu dibedakan agar tidak memperluas domain secara diam-diam.

### D. Hukum operasi dan urutan keputusan

Sebelum menghitung, tanyakan operasi apa yang berada paling luar. Jika operasi luar adalah penjumlahan, gabungkan koefisien hanya untuk bagian peubah yang identik. Jika operasi luar adalah hasil kali, distribusikan. Jika tanda luar negatif, kalikan seluruh kelompok dengan $-1$.

| Struktur | Operasi yang sah |
|---|---|
| $7x^2-4x^2$ | $(7-4)x^2$ |
| $7x^2-4x$ | Tidak sejenis, biarkan keduanya |
| $3(m-n+p)$ | $3m-3n+3p$ |
| $-(m-n+p)$ | $-m+n-p$ |
| $+(m-n+p)$ | $m-n+p$ |
| $(p+q)(u-v)$ | $pu-pv+qu-qv$ |
| $(u+v)^2$ | $u^2+2uv+v^2$ |
| $(u-v)^2$ | $u^2-2uv+v^2$ |
| $(u+v)(u-v)$ | $u^2-v^2$ |

Hasil kali dua polinomial tak nol dalam koefisien real memiliki derajat total yang merupakan jumlah derajat masing-masing. Ini telah dibuktikan di 3.1 B; tetapi penjumlahan dapat menurunkan derajat melalui pembatalan suku tertinggi. Penulisan suku dari derajat terbesar ke yang lebih kecil adalah konvensi keterbacaan, bukan perubahan nilai. Untuk multipeubah dengan derajat sama, urutan tambahan dipilih secara konsisten.

**Cek yang bernilai ganda.** Setelah ekspansi, uji satu input sederhana yang tidak membuat seluruh suku hilang. Misalnya hitung kembali pada $(x,y)=(2,-1)$ atau pasangan pecahan. Ini bisa menangkap banyak kesalahan tanda. Tetapi uji angka tidak membuktikan identitas real: pembuktian identitas memerlukan distribusi atau hukum operasi yang berlaku umum, atau argumen lain yang sah.

**Kredit:** R2 §4.9 hlm. 249–250 menegaskan ruang lingkup ringkasan ini. Pembedaan dua bentuk derajat persamaan, domain awal, hubungan antarkonsep dan algoritme pemeriksaan merupakan penjelasan Math-Machine berdasarkan bab terdahulu.

## 3. Studi kasus terpadu sebelum latihan

### Kasus I: bahasa struktur dan faktor bersama

Tinjau $6r(r+2)^2-9r^2(r+2)$.

1. Suku luar ada dua: $6r(r+2)^2$ dan $-9r^2(r+2)$.
2. Bagian $3r(r+2)$ adalah faktor bersama karena masing-masing suku dapat ditulis sebagai produk faktor tersebut dengan sisa faktor.
3. Untuk suku pertama sisa faktornya $2(r+2)$, untuk suku kedua $-3r$.
4. Distribusi balik memberi
   $3r(r+2)\big[2(r+2)-3r\big]=3r(r+2)(4-r)$.
5. Jika pilihan selanjutnya ekspansi, hasilnya $-3r^3+6r^2+24r$.

Pilihan bentuk faktor atau bentuk ekspansi bergantung pada tujuan. Pada tahap ini kita telah memiliki hukum untuk berpindah di antara dua representasi tersebut. Strategi faktorisasi sistematis dipelajari di Bab 3.2.

### Kasus II: kurung panjang dan pembatalan

Sederhanakan ekspresi
$2\{3[x^2+2(x-4)]-(x^2+1)\}+4x-7$.

```math
\begin{aligned}
2\{3[x^2+2x-8]-(x^2+1)\}+4x-7
&=2\{3x^2+6x-24-x^2-1\}+4x-7\\
&=2(2x^2+6x-25)+4x-7\\
&=4x^2+12x-50+4x-7\\
&=4x^2+16x-57.
\end{aligned}
```

Pada setiap baris, kelompok tertentu telah diproses lengkap. Cara ini mencegahmu membuka tiga lapis tanda sekaligus dan kehilangan satu tanda negatif.

### Kasus III: produk lebih dari dua faktor dan pembatasan

Untuk $-2m^2(m+3)(m-3)$, kenali konjugat di dua faktor terakhir. Maka
$-2m^2(m^2-9)=-2m^4+18m^2$.
Pada setiap real $m$, kedua bentuk sama. Namun jika ekspresi awal adalah
$\frac{-2m^2(m+3)(m-3)}{m-3}$,
faktor $m-3$ boleh dicoret hanya untuk $m\ne3$. Hasil $-2m^2(m+3)$ tidak dengan sendirinya mengembalikan nilai di $m=3$.

### Kasus IV: membaca keluaran yang diminta

Diberikan $Z^2=14a^3$ saat $a=2$. Pertanyaan "tentukan $Z^2$" memiliki jawaban $14(2^3)=112$. Pertanyaan "tentukan $Z$" adalah pertanyaan berbeda; jika $Z$ real tanpa syarat tanda maka $Z=\pm\sqrt{112}$. Dalam soal evaluasi, perhatikan persis objek apa yang harus dicari sebelum menarik akar atau memanipulasi persamaan.

**Epistemologi:** apabila sebuah jawaban cocok dengan kunci, itu merupakan bukti tambahan bahwa prosedur mungkin benar, bukan definisi kebenaran. Bukti formal mengandalkan hukum; evaluasi numerik mengandalkan substitusi sah; hasil untuk model mengandalkan asumsi dan satuan.

Kunci di bawah tidak boleh digunakan untuk menutupi langkah yang tidak terdefinisi. Sumber S4 menggunakan pembahasan beragam panjang: jawaban singkat untuk perhitungan rutin, label/penjelasan untuk pengenalan, dan langkah aljabar untuk bukti. Kita memberikan alasan orisinal sesuai tingkat keterampilan.


## 4. Latihan tambahan E4 (125 soal)

Kerjakan berdasarkan kelompok kemampuan terlebih dahulu. Setelah itu pilih soal dari kelompok berbeda secara acak dan latih memilih metode tanpa diberi tahu jenis operasinya.

### A. Struktur ekspresi dan koefisien (1–24)

Baca bentuk tertulis sebelum menyederhanakan. Faktor bersama berarti faktor nontrivial pada semua suku; untuk soal yang meminta faktor monomial bersama terbesar, gunakan FPB koefisien integer dan pangkat minimum.

1. Berapa suku luar dalam $7u^3-4u+19$? Daftar sukunya.

2. Berapa suku luar dari $-13a^5b^2$? Sebutkan susunan faktor utamanya.

3. Bandingkan jumlah suku luar $r+9$ dan $12(r+9)$; jangan kembangkan.

4. Apakah $-27$ ekspresi satu suku atau persamaan?

5. Pada $-4v(v+3)^2+2(v-9)$, daftar suku di tingkat luar dan faktor suku pertama.

6. Mengapa $8m$ dan $m^8$ bukan bentuk yang sama? Beri penyangkal.

7. Apakah $12x-7=9$ satu ekspresi?

8. Pada $t+(t+6)$, berapa suku jika kurung dipertahankan dan berapa suku setelah digabung?

9. Carilah faktor monomial bersama terbesar $14q^4-21q^4+35q^4$.

10. Carilah faktor monomial bersama terbesar $24x^3y^4+36xy^6$.

11. Ambil FPB numerik dan pangkat kelompok bersama pada $10(p-6)+15(p-6)^4$.

12. Faktor bersama terbesar menurut faktor terlihat: $12a^3(2b-5)+18a(2b-5)^2$.

13. Temukan faktor bersama menggunakan FPB koefisien dan kelompok: $8r^2(u+3)+20r(u+3)$.

14. Keluarkan faktor $0{,}06pq$ dari $0{,}18pq^3+0{,}12p^2q$ untuk membuktikan bahwa faktor tersebut bersama.

15. Carilah faktor kelompok bersama setelah memperhatikan tanda $3(s-t)+7(t-s)$.

16. Apakah $11a^2b+7pq^3$ memiliki faktor monomial bersama nontrivial dengan koefisien integer positif?

17. Koefisien relatif terhadap $h^5$ pada $16h^5$?

18. Berapa kali kelompok $b^2c^3$ terdapat sebagai faktor di $15a^4b^2c^3$?

19. Koefisien relatif terhadap $-3p$ pada $-9p^3(q+8)$?

20. Koefisien relatif terhadap $x-4$ pada $11x(x-4)^3$?

21. Koefisien relatif terhadap $7r(2s+1)^2$ pada $14r^2(2s+1)^4$?

22. Koefisien relatif terhadap faktor numerik $6$ pada $6b^5c^2$?

23. Tentukan pengali kelompok $(u+v)^2$ dalam produk $5(u-v)^2(u+v)^3$.

24. Berapa kali $xy^2$ sebagai kelompok faktor di $-20x^3y^4$?

### B. Hubungan dan evaluasi rumus (25–38)

Pada soal hubungan, nyatakan dengan bahasa sendiri. Pada soal evaluasi, gunakan pecahan tepat dan pertahankan unit serta batas yang diberikan.

25. Jelaskan hubungan $H=7M+12$.

26. Jelaskan $J=\frac{3}{5}z^2-8b$ tanpa menetapkan angka.

27. Jelaskan $p^2=ka^3$; apakah langsung berarti $p=ka^3$?

28. Jelaskan hubungan $L=4q^3+9q-7$.

29. Jelaskan $5d=12c$ dan jika $c$ dipilih berikan rumus $d$.

30. Untuk latihan lingkaran, gunakan $L=2\pi r$, $\pi\approx3{,}1416$ dan $r=13$ cm; tentukan pendekatan keliling.

31. Model rangkaian $I=V/R$: $V=63$ volt, $R=14$ ohm. Tentukan $I$ dalam ampere pada model ini.

32. Model matematika bunga sederhana $B=Prt$: $P=2400$, $r=0{,}035$, $t=5$. Hitung bunga dalam unit uang (asumsi tarif tetap dan tanpa biaya).

33. Diberi model $E=mc^2$ dengan $m=0{,}002$ kg dan $c$ didekati $3\cdot10^8$ m/s. Hitung angka energi dalam joule dan bentuk notasi ilmiah.

34. Skor terstandar hipotetis $z=(x-u)/s$ dengan $x=17,u=21,s=2{,}5$, tentukan $z$.

35. Untuk indeks buatan $R=\frac{24C}{P(n+1)}$, hitung $R$ saat $C=27,P=72,n=11$; nyatakan syarat domain jika tiga masukan bebas.

36. Hitung $u=2r^2-5r+4$ saat $r=-3$.

37. Model periode $P^2=ka^3$, $k=2{,}5,a=4$. Hitung hanya $P^2$.

38. Indeks $S=18u/[v(t+2)]$ ketika $u=5,v=9,t=3$. Hitung nilai dan tunjukkan letak kurung penyebut.

### C. Klasifikasi bentuk dan persamaan (39–54)

Tentukan bentuk baku, jumlah suku tak nol, derajat total dan koefisien numerik. Untuk persamaan, gunakan bentuk efektif L−R; jelaskan pula derajat tertulis jika berbeda.

39. Klasifikasikan $13\cdot a^{3}-7$.

40. Klasifikasikan $4\cdot w^{4}-9\cdot w+11$.

41. Klasifikasikan $-17\cdot m^{6}$.

42. Klasifikasikan $-128$.

43. Klasifikasikan $5\cdot p\cdot q^{2}+19\cdot q\cdot r^{4}-6\cdot p$.

44. Klasifikasikan $7\cdot a\cdot b^{3}\cdot c^{2}-11\cdot a^{4}\cdot b^{2}\cdot c^{5}$.

45. Klasifikasikan $3\cdot x^{2}-3\cdot x^{2}+4\cdot x$.

46. Klasifikasikan $-2\cdot x^{3}\cdot y+6\cdot x\cdot y^{4}-9\cdot x^{2}\cdot y^{2}\cdot z^{0}\cdot w$. Syarat asal: $z\ne0$.

47. Klasifikasikan $(7ab^2)^0$ dengan $ab^2\ne0$.

48. Apakah $\frac{7r+2}{r-11}$ polinomial real dalam $r$? Mengapa?

49. Apakah $9t^{2/3}+5$ merupakan polinomial dalam $t$?

50. Klasifikasikan persamaan $7\cdot x-3\cdot y=16$.

51. Klasifikasikan persamaan $8\cdot a^{2}-5\cdot a+2=-3$.

52. Klasifikasikan persamaan $3\cdot w-2\cdot x+y+9\cdot z=11$.

53. Klasifikasikan persamaan $5\cdot p^{2}+9\cdot p-7=2\cdot p^{2}+10$.

54. Klasifikasikan persamaan $\left(9\cdot x^{2}\right)^{0}+7\cdot x^{2}=4$. Syarat asal $x\ne0$.

### D. Kendali operasi campuran (55–119)

Ekspansikan/ sederhanakan ke bentuk baku. Gunakan satu tingkat distribusi per baris untuk soal panjang; kunci memberi operasi penting dan hasil untuk membandingkan penalaranmu.

55. Sederhanakan $7\cdot a^{2}\cdot b-13\cdot a^{2}\cdot b+4\cdot a^{2}\cdot b$.

56. Sederhanakan $13\cdot x^{2}\cdot y^{4}+5\cdot x\cdot y-4\cdot x^{2}\cdot y^{4}+17$.

57. Sederhanakan $9\cdot \left(x-2\right)+3\cdot x-11$.

58. Sederhanakan $3\cdot \left(4\cdot y^{2}-2\cdot y+5\right)+7\cdot y^{2}-2\cdot \left(9\cdot y-4\right)$.

59. Sederhanakan $4\cdot \left(2\cdot x+5\cdot \left(3\cdot x^{2}-x+8\right)-7\right)-13\cdot x^{2}+3\cdot \left(4\cdot x^{2}+2\cdot x\right)$.

60. Sederhanakan $7\cdot \left(2\cdot \left(5\cdot y^{3}-2\cdot y+3\right)+4\cdot \left(y^{3}-y^{2}\right)\right)-16\cdot y^{3}+7\cdot y^{2}-9$.

61. Sederhanakan $8\cdot a^{2}\cdot b\cdot c^{4}+3\cdot a\cdot b\cdot c^{4}-9\cdot a\cdot b\cdot c^{4}+5\cdot a^{2}\cdot b\cdot c^{3}$.

62. Sederhanakan $x\cdot \left(7\cdot x-6\right)+4\cdot x^{2}+9\cdot x-8$.

63. Sederhanakan $3\cdot 2\cdot 7\cdot \left(b+3\cdot a-d^{2}\right)$.

64. Sederhanakan $7\cdot x^{2}\cdot y\cdot \left(4\cdot x\cdot y-3\cdot x\right)+11\cdot x^{3}\cdot y^{2}-2\cdot y\cdot \left(2\cdot x^{3}\cdot y+7\cdot x\right)$.

65. Sederhanakan $4\cdot m\cdot \left(3+5\cdot m\cdot \left(2\cdot m-7\cdot m^{2}\right)\right)+2\cdot m\cdot \left(m^{2}-3\cdot m+4\right)$.

66. Sederhanakan $5\cdot r\cdot \left(3\cdot \left(r+9\right)-r-27\right)-4\cdot r\cdot \left(r+2\right)$.

67. Sederhanakan $a\cdot b\cdot c\cdot \left(4\cdot a\cdot b\cdot c-2\cdot c+b\right)-7\cdot a\cdot \left(3\cdot b\cdot c-b\cdot c^{2}\right)$.

68. Sederhanakan $t^{8}\cdot \left(3\cdot t^{7}-2\cdot t^{6}+5\cdot t^{5}-8\cdot t^{3}+4\cdot t+9\right)-3\cdot t^{15}+7\cdot t^{14}+2\cdot t\cdot \left(t^{12}+3\cdot t^{9}\right)-9\cdot t^{8}$.

69. Sederhanakan $8\cdot a^{5}\cdot \left(2\cdot a^{3}+7\right)$.

70. Sederhanakan $-3\cdot x^{3}\cdot y^{2}\cdot \left(4\cdot x^{2}\cdot y-5\cdot x\cdot y+6\right)$.

71. Sederhanakan $7\cdot m^{4}\cdot \left(2\cdot m^{7}-3\cdot m^{4}+m^{2}-8\cdot m+11\right)$.

72. Sederhanakan $2\cdot a^{2}\cdot b^{4}\cdot c^{3}\cdot \left(5\cdot a-3\cdot b+2\cdot c+a\cdot b-a\cdot c+b\cdot c^{2}\right)$.

73. Sederhanakan $\left(x+11\right)\cdot \left(x+7\right)$.

74. Sederhanakan $\left(y-9\right)\cdot \left(y-4\right)$.

75. Sederhanakan $\left(3\cdot a+5\right)\cdot \left(7\cdot a+4\right)$.

76. Sederhanakan $8\cdot x\cdot y-13\cdot x\cdot y$.

77. Sederhanakan $9\cdot a\cdot b^{2}-5\cdot \left(3\cdot a\cdot b^{2}-7\right)$.

78. Sederhanakan $11\cdot x^{6}-17\cdot x^{6}$.

79. Sederhanakan $8\cdot x^{2}-9\cdot x+4-7\cdot x^{2}+2\cdot x-13-4\cdot x^{2}+6$.

80. Sederhanakan $-9\cdot a\cdot \left(2\cdot a-13\right)$.

81. Sederhanakan $5\cdot q\cdot \left(3\cdot q^{2}-4\cdot q+7\right)$.

82. Sederhanakan $6\cdot x^{3}\cdot y^{2}\cdot \left(x-2\cdot y-3\right)-9\cdot x^{4}\cdot y^{2}+7\cdot x^{3}\cdot y^{3}$.

83. Sederhanakan $-4\cdot y\cdot \left(y^{2}+5\cdot y-3\right)+7\cdot y\cdot \left(2\cdot y^{2}-9\right)+\left(-3\cdot \left(-8\right)\right)$.

84. Sederhanakan $-\left(-\left(-7\right)\right)$.

85. Sederhanakan $-\left(-\left(-\left(-\left(-\left(-11\right)\right)\right)\right)\right)$.

86. Sederhanakan $7\cdot a^{3}\cdot b-2\cdot b^{2}-11\cdot a^{3}\cdot b+6\cdot q^{2}\cdot b-5\cdot b^{2}$.

87. Sederhanakan $9\cdot x^{2}-7\cdot x-\left(5\cdot x^{2}-3\cdot x+13\right)$.

88. Sederhanakan $6\cdot \left(a-2\right)-9\cdot \left(a+5\right)$.

89. Sederhanakan $-8\cdot \left(a+3\right)+5\cdot \left(a-7\right)-2\cdot \left(a-11\right)$.

90. Sederhanakan $\left(x+6\right)\cdot \left(x-13\right)$.

91. Sederhanakan $\left(4\cdot a-9\right)\cdot \left(3\cdot a-2\right)$.

92. Sederhanakan $\left(5\cdot b+7\cdot c\right)\cdot \left(3\cdot b-4\cdot c\right)$.

93. Sederhanakan $\left(p-11\right)^{2}$.

94. Sederhanakan $\left(8-p\right)^{2}$.

95. Sederhanakan $\left(r-s\right)^{2}$.

96. Sederhanakan $\left(7\cdot x-9\right)^{2}$.

97. Sederhanakan $\left(4\cdot a-9\cdot b\right)^{2}$.

98. Sederhanakan $\left(-u-3\cdot v\right)^{2}$.

99. Sederhanakan $\left(m+13\right)\cdot \left(m-13\right)$.

100. Sederhanakan $\left(w-9\right)\cdot \left(w+9\right)$.

101. Sederhanakan $\left(8\cdot c-7\right)\cdot \left(8\cdot c+7\right)$.

102. Sederhanakan $\left(6\cdot a+11\cdot b\right)\cdot \left(6\cdot a-11\cdot b\right)$.

103. Sederhanakan $\left(13+4\cdot b\right)\cdot \left(13-4\cdot b\right)$.

104. Sederhanakan $\left(3\cdot y+8\right)\cdot \left(7\cdot y+8\right)$.

105. Sederhanakan $\left(p+4\cdot a\right)\cdot \left(5\cdot p+3\cdot a\right)$.

106. Sederhanakan $\left(9+b\right)\cdot \left(9-4\cdot b\right)$.

107. Sederhanakan $\left(x^{3}+7\right)\cdot \left(x^{3}-2\right)$.

108. Sederhanakan $7\cdot \left(a-4\right)\cdot \left(a+9\right)$.

109. Sederhanakan $-6\cdot \left(3\cdot y-5\right)\cdot \left(4\cdot y+11\right)$.

110. Sederhanakan $x^{2}\cdot \left(x-9\right)\cdot \left(x+7\right)$.

111. Sederhanakan $r^{2}\cdot s\cdot \left(r+3\cdot s\right)\cdot \left(2\cdot r+s\right)$.

112. Sederhanakan $\left(b+4\right)\cdot \left(b^{2}-3\cdot b+7\right)$.

113. Sederhanakan $2\cdot p\cdot \left(p^{2}-3\cdot p+8\right)\cdot \left(2\cdot p^{2}+7\cdot p-1\right)$.

114. Sederhanakan $\left(x^{2}+3\cdot y\right)^{2}$.

115. Sederhanakan $\left(5\cdot x^{2}\cdot y^{3}-2\cdot x^{4}\cdot y\right)^{2}$.

116. Sederhanakan $\left(a-5\right)^{4}$.

117. Tambahkan $-7x+13$ kepada $11x-4$.

118. Kurangkan lima kali $(x^2+2x-3)$ dari tiga kali $(2x^2-7x+4)$.

119. Jumlahkan empat kali $(a^2-3a+6)$ dan negatif tujuh kali $(2a^2-5)$.

### E. Domain real (120–125)

Nyatakan masukan bebas; ketika ada dua atau lebih, jawab sebagai kumpulan pasangan/kelompok yang sah, bukan daftar keluaran.

120. Domain alami $v=13x-17$ ketika $x$ bebas?

121. Domain alami $z=5t^2+9t-3$?

122. Domain $w=\frac{11}{r+12}$, dengan $r$ bebas?

123. Domain $m=-7x/h$ dengan $x,h$ bebas?

124. Domain $J=(8p+7)/(q-13)$ dengan $p,q$ bebas?

125. Domain asli $f=\frac{(u+7)(u-8)}{u+7}$?

## 5. Pembahasan latihan tambahan

Periksa jawaban setelah benar-benar mencoba. Untuk soal rutin, kunci menyebut operasi penting dan hasil; tulis kalkulasi antara di buku catatan. Untuk soal konseptual, alasan dan kondisi merupakan bagian jawaban. Semua perhitungan eksak disajikan sebagai pecahan atau integer; satuan pendekatan dinyatakan jika perlu.

### A. Struktur ekspresi dan koefisien (1–24)

1. Tiga: $7u^3,-4u,19$. Minus merupakan bagian tanda suku kedua.

2. Satu suku; misalnya faktor $-13,a^5,b^2$.

3. Yang pertama dua, $r,9$; yang kedua satu produk dengan dua suku internal pada $(r+9)$.

4. Ekspresi satu suku konstanta; tidak menyatakan kesetaraan.

5. Dua suku luar $-4v(v+3)^2$, $2(v-9)$; faktor pertama dapat ditulis $-4,v,v+3,v+3$.

6. $m=2$: yang pertama 16, kedua 256. Koefisien mengukur pengali suku, eksponen menghitung faktor berulang.

7. Tidak: persamaan dua ruas; ruas kiri dan kanan sendiri adalah ekspresi.

8. Dua suku luar $t$ serta $(t+6)$; setelah $2t+6$ tetap dua suku baku.

9. $7\cdot q^{4}$; saat dikeluarkan, bentuknya $7\cdot q^{4}\cdot \left(2-3+5\right)$.

10. $12\cdot x\cdot y^{4}$; saat dikeluarkan, bentuknya $12\cdot x\cdot y^{4}\cdot \left(2\cdot x^{2}+3\cdot y^{2}\right)$.

11. $5\cdot \left(p-6\right)$; saat dikeluarkan, bentuknya $5\cdot \left(p-6\right)\cdot \left(2+3\cdot \left(p-6\right)^{3}\right)$.

12. $6\cdot a\cdot \left(2\cdot b-5\right)$; saat dikeluarkan, bentuknya $6\cdot a\cdot \left(2\cdot b-5\right)\cdot \left(2\cdot a^{2}+3\cdot \left(2\cdot b-5\right)\right)$.

13. $4\cdot r\cdot \left(u+3\right)$; saat dikeluarkan, bentuknya $4\cdot r\cdot \left(u+3\right)\cdot \left(2\cdot r+5\right)$.

14. $0{,}06\cdot p\cdot q$; saat dikeluarkan, bentuknya $0{,}06\cdot p\cdot q\cdot \left(3\cdot q^{2}+2\cdot p\right)$.

15. $s-t$; saat dikeluarkan, bentuknya $\left(s-t\right)\cdot \left(3-7\right)$.

16. Tidak; FPB dari 11 dan 7 adalah 1 dan tidak ada peubah yang muncul dalam keduanya.

17. $16$, sebab $16\cdot h^{5}=h^{5}\cdot 16$.

18. $15\cdot a^{4}$, sebab $15\cdot a^{4}\cdot b^{2}\cdot c^{3}=b^{2}\cdot c^{3}\cdot 15\cdot a^{4}$.

19. $3\cdot p^{2}\cdot \left(q+8\right)$, sebab $-9\cdot p^{3}\cdot \left(q+8\right)=-3\cdot p\cdot 3\cdot p^{2}\cdot \left(q+8\right)$.

20. $11\cdot x\cdot \left(x-4\right)^{2}$, sebab $11\cdot x\cdot \left(x-4\right)^{3}=\left(x-4\right)\cdot 11\cdot x\cdot \left(x-4\right)^{2}$.

21. $2\cdot r\cdot \left(2\cdot s+1\right)^{2}$, sebab $14\cdot r^{2}\cdot \left(2\cdot s+1\right)^{4}=7\cdot r\cdot \left(2\cdot s+1\right)^{2}\cdot 2\cdot r\cdot \left(2\cdot s+1\right)^{2}$.

22. $b^{5}\cdot c^{2}$, sebab $6\cdot b^{5}\cdot c^{2}=6\cdot b^{5}\cdot c^{2}$.

23. $5\cdot \left(u-v\right)^{2}\cdot \left(u+v\right)$, sebab $5\cdot \left(u-v\right)^{2}\cdot \left(u+v\right)^{3}=\left(u+v\right)^{2}\cdot 5\cdot \left(u-v\right)^{2}\cdot \left(u+v\right)$.

24. $-20\cdot x^{2}\cdot y^{2}$, sebab $-20\cdot x^{3}\cdot y^{4}=x\cdot y^{2}\cdot \left(-20\cdot x^{2}\cdot y^{2}\right)$.

### B. Hubungan dan evaluasi rumus (25–38)

25. Nilai $H$ sama dengan dua belas ditambah tujuh kali $M$.

26. $J$ ialah selisih tiga perlima kuadrat $z$ dengan delapan kali $b$.

27. Tidak. Yang disamakan dengan $ka^3$ ialah kuadrat $p$, bukan $p$ sendiri.

28. Jumlah empat kali kubik $q$ dan sembilan kali $q$, dikurangi tujuh.

29. Lima kali $d$ sama dengan dua belas kali $c$. Maka $d=\frac{12}{5}c$.

30. Setelah mengganti $\pi$ dengan pembulatan, hitung $2\cdot3{,}1416\cdot13$. Unit cm; pecahan ini nilai tepat dari angka pendekatan, bukan keliling eksak. Hasil tepat: $\frac{51051}{625}$.

31. $63/14$ ampere. Hasil tepat: $\frac{9}{2}$.

32. $2400\cdot0{,}035\cdot5$. Hasil tepat: $420$.

33. Kuadratkan $3\cdot10^8$ menjadi $9\cdot10^{16}$ dan kalikan $2\cdot10^{-3}$: $1{,}8\cdot10^{14}$ J. Hasil tepat: $180000000000000$.

34. Pembilang $17-21=-4$, penyebut bukan nol. Hasil tepat: $-\frac{8}{5}$.

35. Pembilang 648, penyebut $72(11+1)=864$; secara umum $P\ne0,n\ne-1$. Hasil tepat: $\frac{3}{4}$.

36. $2(-3)^2-5(-3)+4=18+15+4$. Hasil tepat: $37$.

37. $2{,}5\cdot4^3$ menghasilkan kuadrat periode; tidak perlu mengambil akar. Hasil tepat: $160$.

38. $90/[9\cdot5]$, bukan $(90/9)\cdot5$. Hasil tepat: $2$.

### C. Klasifikasi bentuk dan persamaan (39–54)

39. Bentuk baku $13a^{3}-7$, binomial, derajat 3. Koefisien numerik dalam urutan asal suku yang bertahan: $13, -7$.

40. Bentuk baku $4w^{4}-9w+11$, trinomial, derajat 4. Koefisien numerik dalam urutan asal suku yang bertahan: $4, -9, 11$.

41. Bentuk baku $-17m^{6}$, monomial, derajat 6. Koefisien numerik dalam urutan asal suku yang bertahan: $-17$.

42. Bentuk baku $-128$, monomial, derajat 0. Koefisien numerik dalam urutan asal suku yang bertahan: $-128$.

43. Bentuk baku $19qr^{4}+5pq^{2}-6p$, trinomial, derajat 5. Koefisien numerik dalam urutan asal suku yang bertahan: $5, 19, -6$.

44. Bentuk baku $-11a^{4}b^{2}c^{5}+7ab^{3}c^{2}$, binomial, derajat 11. Koefisien numerik dalam urutan asal suku yang bertahan: $7, -11$.

45. Bentuk baku $4x$, monomial, derajat 1. Koefisien numerik dalam urutan asal suku yang bertahan: $4$.

46. Bentuk baku $-9wx^{2}y^{2}+6xy^{4}-2x^{3}y$, trinomial, derajat 5. Koefisien numerik dalam urutan asal suku yang bertahan: $-2, 6, -9$. Syarat asal: $z\ne0$.

47. Bentuk baku $1$, monomial, derajat 0. Koefisien numerik dalam urutan asal suku yang bertahan: $1$. Domain asal $a\ne0,b\ne0$.

48. Bukan; penyebut peubah memberi larangan $r=11$ dan tidak ada faktor yang menghapusnya.

49. Tidak: eksponen $2/3$ bukan bilangan bulat nonnegatif.

50. Bentuk efektif $7x-3y-16=0$, derajat 1 (linear).

51. Bentuk efektif $8a^{2}-5a+5=0$, derajat 2 (kuadrat).

52. Bentuk efektif $3w-2x+y+9z-11=0$, derajat 1 (linear).

53. Bentuk efektif $3p^{2}+9p-17=0$, derajat 2 (kuadrat).

54. Bentuk efektif $7x^{2}-3=0$, derajat 2 (kuadrat). Syarat asal $x\ne0$.

### D. Kendali operasi campuran (55–119)

55. Gabungkan koefisien bagian $a^2b$. Hasil: $-2a^{2}b$.

56. Pisahkan bagian $x^2y^4$ dari $xy$ dan konstanta. Hasil: $9x^{2}y^{4}+5xy+17$.

57. Distribusikan 9, lalu gabungkan. Setelah membuka masing-masing suku luar: $\left(9x-18\right)+\left(3x\right)+\left(-11\right)$. Gabungkan suku sejenis. Hasil: $12x-29$.

58. Distribusikan kedua kelompok: setiap suku terkena pengali dan tanda. Setelah membuka masing-masing suku luar: $\left(12y^{2}-6y+15\right)+\left(7y^{2}\right)+\left(-18y+8\right)$. Gabungkan suku sejenis. Hasil: $19y^{2}-24y+23$.

59. Selesaikan kurung paling dalam, lalu setiap pengali luar. Setelah membuka masing-masing suku luar: $\left(60x^{2}-12x+132\right)+\left(-13x^{2}\right)+\left(12x^{2}+6x\right)$. Gabungkan suku sejenis. Hasil: $59x^{2}-6x+132$.

60. Setelah distribusi dua lapis, kelompokkan pangkat 3,2,1,0. Setelah membuka masing-masing suku luar: $\left(98y^{3}-28y^{2}-28y+42\right)+\left(-16y^{3}\right)+\left(7y^{2}\right)+\left(-9\right)$. Gabungkan suku sejenis. Hasil: $82y^{3}-21y^{2}-28y+33$.

61. Suku sejenis memerlukan semua eksponen identik. Hasil: $8a^{2}bc^{4}+5a^{2}bc^{3}-6abc^{4}$.

62. Distribusikan $x$, gabungkan suku kuadrat/linear. Setelah membuka masing-masing suku luar: $\left(7x^{2}-6x\right)+\left(4x^{2}\right)+\left(9x\right)+\left(-8\right)$. Gabungkan suku sejenis. Hasil: $11x^{2}+3x-8$.

63. Pengali konstan luar dapat dikalikan dulu. Hasil: $-42d^{2}+126a+42b$.

64. Distribusi sebelum menggabung monomial multipeubah. Setelah membuka masing-masing suku luar: $\left(28x^{3}y^{2}-21x^{3}y\right)+\left(11x^{3}y^{2}\right)+\left(-4x^{3}y^{2}-14xy\right)$. Gabungkan suku sejenis. Hasil: $35x^{3}y^{2}-21x^{3}y-14xy$.

65. Perhatikan produk bersarang yang menaikkan derajat. Setelah membuka masing-masing suku luar: $\left(-140m^{4}+40m^{3}+12m\right)+\left(2m^{3}-6m^{2}+8m\right)$. Gabungkan suku sejenis. Hasil: $-140m^{4}+42m^{3}-6m^{2}+20m$.

66. Kurung $3(r+9)-r-27$ menyisakan $2r$. Setelah membuka masing-masing suku luar: $\left(10r^{2}\right)+\left(-4r^{2}-8r\right)$. Gabungkan suku sejenis. Hasil: $6r^{2}-8r$.

67. Setiap faktor $a,b,c$ ikut masuk distribusi. Setelah membuka masing-masing suku luar: $\left(4a^{2}b^{2}c^{2}+ab^{2}c-2abc^{2}\right)+\left(7abc^{2}-21abc\right)$. Gabungkan suku sejenis. Hasil: $4a^{2}b^{2}c^{2}+ab^{2}c+5abc^{2}-21abc$.

68. Pangkat tinggi: kelompokkan dengan tabel eksponen; suku pangkat 15 membatalkan sesamanya; suku dari konstanta di dalam kelompok menghasilkan pangkat 8 yang juga dibatalkan suku terakhir. Setelah membuka masing-masing suku luar: $\left(3t^{15}-2t^{14}+5t^{13}-8t^{11}+4t^{9}+9t^{8}\right)+\left(-3t^{15}\right)+\left(7t^{14}\right)+\left(2t^{13}+6t^{10}\right)+\left(-9t^{8}\right)$. Gabungkan suku sejenis. Hasil: $5t^{14}+7t^{13}-8t^{11}+6t^{10}+4t^{9}$.

69. Kali koefisien, tambahkan eksponen peubah sama. Hasil: $16a^{8}+56a^{5}$.

70. Tanda negatif menyertai setiap hasil kali. Hasil: $-12x^{5}y^{3}+15x^{4}y^{3}-18x^{3}y^{2}$.

71. Jumlahkan pangkat basis yang sama. Hasil: $14m^{11}-21m^{8}+7m^{6}-56m^{5}+77m^{4}$.

72. Enam produk; jangan mengubah eksponen peubah yang tidak dikalikan. Hasil: $2a^{2}b^{5}c^{5}+2a^{3}b^{5}c^{3}-2a^{3}b^{4}c^{4}+10a^{3}b^{4}c^{3}-6a^{2}b^{5}c^{3}+4a^{2}b^{4}c^{4}$.

73. Empat produk; suku silang searah. Hasil distribusi per suku faktor pertama: $\left(x^{2}+7x\right)+\left(11x+77\right)$. Hasil: $x^{2}+18x+77$.

74. Dua hasil kali silang negatif; konstanta positif. Hasil distribusi per suku faktor pertama: $\left(y^{2}-4y\right)+\left(-9y+36\right)$. Hasil: $y^{2}-13y+36$.

75. Kedua koefisien utama ikut dikalikan. Hasil distribusi per suku faktor pertama: $\left(21a^{2}+12a\right)+\left(35a+20\right)$. Hasil: $21a^{2}+47a+20$.

76. Hanya satu bagian peubah identik. Hasil: $-5xy$.

77. Distribusi tanda negatif ke kedua suku kurung. Setelah membuka masing-masing suku luar: $\left(9ab^{2}\right)+\left(-15ab^{2}+35\right)$. Gabungkan suku sejenis. Hasil: $-6ab^{2}+35$.

78. Kurangi koefisien saja. Hasil: $-6x^{6}$.

79. Suku tanpa kurung tidak mengubah tanda saat dipindah urutan. Hasil: $-3x^{2}-7x-3$.

80. Distribusi negatif. Hasil: $-18a^{2}+117a$.

81. Tiga produk monomial. Hasil: $15q^{3}-20q^{2}+35q$.

82. Perhatikan suku pembatalan sebagian. Setelah membuka masing-masing suku luar: $\left(6x^{4}y^{2}-12x^{3}y^{3}-18x^{3}y^{2}\right)+\left(-9x^{4}y^{2}\right)+\left(7x^{3}y^{3}\right)$. Gabungkan suku sejenis. Hasil: $-3x^{4}y^{2}-5x^{3}y^{3}-18x^{3}y^{2}$.

83. Gabungkan kedua produk monomial dan konstanta positif 24. Setelah membuka masing-masing suku luar: $\left(-4y^{3}-20y^{2}+12y\right)+\left(14y^{3}-63y\right)+\left(24\right)$. Gabungkan suku sejenis. Hasil: $10y^{3}-20y^{2}-51y+24$.

84. Tiga tanda lawan berurutan memberi negatif. Hasil: $-7$.

85. Enam tanda lawan kembali ke nilai awal. Hasil: $11$.

86. Kelompokkan tiga bagian peubah berbeda. Hasil: $-4a^{3}b+6bq^{2}-7b^{2}$.

87. Balik semua tanda dalam kelompok yang dikurangkan. Hasil: $4x^{2}-4x-13$.

88. Distribusikan kedua pengali termasuk lawannya. Setelah membuka masing-masing suku luar: $\left(6a-12\right)+\left(-9a-45\right)$. Gabungkan suku sejenis. Hasil: $-3a-57$.

89. Tiga kali distribusi dengan tanda. Setelah membuka masing-masing suku luar: $\left(-8a-24\right)+\left(5a-35\right)+\left(-2a+22\right)$. Gabungkan suku sejenis. Hasil: $-5a-37$.

90. Empat produk; bukan konjugat karena 6 dan 13 berbeda. Hasil distribusi per suku faktor pertama: $\left(x^{2}-13x\right)+\left(6x-78\right)$. Hasil: $x^{2}-7x-78$.

91. Kedua silang negatif. Hasil distribusi per suku faktor pertama: $\left(12a^{2}-8a\right)+\left(-27a+18\right)$. Hasil: $12a^{2}-35a+18$.

92. Hitung empat hasil kali dalam dua peubah. Hasil distribusi per suku faktor pertama: $\left(15b^{2}-20bc\right)+\left(21bc-28c^{2}\right)$. Hasil: $15b^{2}+bc-28c^{2}$.

93. Kuadrat selisih mempunyai suku silang dua kali. Tiga kontribusi: $\left(p^{2}\right)+\left(-22p\right)+\left(121\right)$. Hasil: $p^{2}-22p+121$.

94. Kuadrat konstanta dikurangi peubah; boleh tukar tanda keseluruhan. Tiga kontribusi: $\left(64\right)+\left(-16p\right)+\left(p^{2}\right)$. Hasil: $p^{2}-16p+64$.

95. Tiga kontribusi; suku silang negatif. Tiga kontribusi: $\left(r^{2}\right)+\left(-2rs\right)+\left(s^{2}\right)$. Hasil: $r^{2}-2rs+s^{2}$.

96. Kuadratkan pula koefisien 7. Tiga kontribusi: $\left(49x^{2}\right)+\left(-126x\right)+\left(81\right)$. Hasil: $49x^{2}-126x+81$.

97. Kuadrat masing-masing monomial, dua kali interaksi. Tiga kontribusi: $\left(16a^{2}\right)+\left(-72ab\right)+\left(81b^{2}\right)$. Hasil: $16a^{2}-72ab+81b^{2}$.

98. Minus kedua bagian hilang sebagai lawan seluruh kuadrat. Tiga kontribusi: $\left(u^{2}\right)+\left(6uv\right)+\left(9v^{2}\right)$. Hasil: $u^{2}+6uv+9v^{2}$.

99. Konjugat; silang saling meniadakan. Hasil distribusi per suku faktor pertama: $\left(m^{2}-13m\right)+\left(13m-169\right)$. Hasil: $m^{2}-169$.

100. Urutan faktor dibalik tanpa mengubah hasil. Hasil distribusi per suku faktor pertama: $\left(w^{2}+9w\right)+\left(-9w-81\right)$. Hasil: $w^{2}-81$.

101. Pola selisih kuadrat. Hasil distribusi per suku faktor pertama: $\left(64c^{2}+56c\right)+\left(-56c-49\right)$. Hasil: $64c^{2}-49$.

102. Konjugat multipeubah. Hasil distribusi per suku faktor pertama: $\left(36a^{2}-66ab\right)+\left(66ab-121b^{2}\right)$. Hasil: $36a^{2}-121b^{2}$.

103. Kuadrat pertama konstanta; kedua dikurangi. Hasil distribusi per suku faktor pertama: $\left(-52b+169\right)+\left(-16b^{2}+52b\right)$. Hasil: $-16b^{2}+169$.

104. Bukan kuadrat binomial: faktor pertama berbeda. Hasil distribusi per suku faktor pertama: $\left(21y^{2}+24y\right)+\left(56y+64\right)$. Hasil: $21y^{2}+80y+64$.

105. Dua peubah, empat produk. Hasil distribusi per suku faktor pertama: $\left(3ap+5p^{2}\right)+\left(12a^{2}+20ap\right)$. Hasil: $12a^{2}+23ap+5p^{2}$.

106. Konstanta sama belum menjadikan pasangan konjugat. Hasil distribusi per suku faktor pertama: $\left(-36b+81\right)+\left(-4b^{2}+9b\right)$. Hasil: $-4b^{2}-27b+81$.

107. Pangkat tinggi bertambah pada hasil kali. Hasil distribusi per suku faktor pertama: $\left(x^{6}-2x^{3}\right)+\left(7x^{3}-14\right)$. Hasil: $x^{6}+5x^{3}-14$.

108. Kalikan kedua binomial sebelum pengali luar. Dua faktor utama memberi $\left(a^{2}+9a\right)+\left(-4a-36\right)=a^{2}+5a-36$; kalikan dengan faktor tersisa. Hasil: $7a^{2}+35a-252$.

109. Tanda luar memengaruhi seluruh hasil. Dua faktor utama memberi $\left(12y^{2}+33y\right)+\left(-20y-55\right)=12y^{2}+13y-55$; kalikan dengan faktor tersisa. Hasil: $-72y^{2}-78y+330$.

110. Dua binomial dahulu, kemudian monomial. Dua faktor utama memberi $\left(x^{2}+7x\right)+\left(-9x-63\right)=x^{2}-2x-63$; kalikan dengan faktor tersisa. Hasil: $x^{4}-2x^{3}-63x^{2}$.

111. Tiga faktor multipeubah. Dua faktor utama memberi $\left(2r^{2}+rs\right)+\left(6rs+3s^{2}\right)=2r^{2}+7rs+3s^{2}$; kalikan dengan faktor tersisa. Hasil: $2r^{4}s+7r^{3}s^{2}+3r^{2}s^{3}$.

112. Enam distribusi; gabungkan suku silang. Hasil distribusi per suku faktor pertama: $\left(b^{3}+4b^{2}\right)+\left(-3b^{2}-12b\right)+\left(7b+28\right)$. Hasil: $b^{3}+b^{2}-5b+28$.

113. Sembilan pasangan dari dua trinomial, kemudian monomial. Dua faktor utama memberi $\left(2p^{4}+7p^{3}-p^{2}\right)+\left(-6p^{3}-21p^{2}+3p\right)+\left(16p^{2}+56p-8\right)=2p^{4}+p^{3}-6p^{2}+59p-8$; kalikan dengan faktor tersisa. Hasil: $4p^{5}+2p^{4}-12p^{3}+118p^{2}-16p$.

114. Kuadrat bagian berlainan derajat. Tiga kontribusi: $\left(x^{4}\right)+\left(6x^{2}y\right)+\left(9y^{2}\right)$. Hasil: $x^{4}+6x^{2}y+9y^{2}$.

115. Suku silang mengalikan semua koefisien/pangkat. Tiga kontribusi: $\left(25x^{4}y^{6}\right)+\left(-20x^{6}y^{4}\right)+\left(4x^{8}y^{2}\right)$. Hasil: $4x^{8}y^{2}-20x^{6}y^{4}+25x^{4}y^{6}$.

116. Kuadratkan $(a-5)^2$, lalu kuadratkan hasil sebagai tiga suku; atau distribusi empat kali. Kuadrat tahap pertama: $a^{2}-10a+25$. Kuadratkan polinomial itu sekali lagi. Hasil: $a^{4}-20a^{3}+150a^{2}-500a+625$.

117. Tuliskan jumlah dua kelompok; gabungkan koefisien. Hasil: $4x+9$.

118. Urutan pengurangan: kelompok tiga kali dikurangi kelompok lima kali. Setelah membuka masing-masing suku luar: $\left(6x^{2}-21x+12\right)+\left(-5x^{2}-10x+15\right)$. Gabungkan suku sejenis. Hasil: $x^{2}-31x+27$.

119. Ubah kedua instruksi menjadi jumlah produk dahulu. Setelah membuka masing-masing suku luar: $\left(4a^{2}-12a+24\right)+\left(-14a^{2}+35\right)$. Gabungkan suku sejenis. Hasil: $-10a^{2}-12a+59$.

### E. Domain real (120–125)

120. $\mathbb R$, karena semua operasi polinomial terdefinisi.

121. $\mathbb R$.

122. $\mathbb R\setminus\{-12\}$ karena penyebut tidak boleh nol.

123. $\{(x,h)\in\mathbb R^2:h\ne0\}$; semua $x$ diizinkan, tetapi bukan semua $h$.

124. $\{(p,q)\in\mathbb R^2:q\ne13\}$, pembilang boleh nol.

125. $\mathbb R\setminus\{-7\}$; penyederhanaan menjadi $u-8$ tidak memperluas domain.

## 6. Ujian penguasaan E4 (25 soal)

Kerjakan tanpa melihat pembahasan bagian berikut. Tulis langkah dan alasan; tujuan bukan menyalin rumus. Boleh gunakan kalkulator untuk evaluasi angka, tetapi tidak untuk menentukan identitas atau menggantikan distribusi. Beri satu skor tiap soal bila kesimpulan dan syaratnya benar; perbaiki kesalahan konseptual meskipun skor total tinggi. Soal disusun sebagai pemeriksaan lintas §§4.2–4.8 R2. Waktu tidak menjadi kriteria kebenaran.

1. Tentukan jumlah suku luar $8r(r-4)+5(r+7)(r-11)$ dan daftar suku.

2. Faktor monomial bersama terbesar pada $28a^4b^2+42a^4b^2c^3-14a^4c^3$?

3. Berapa pengali kelompok $y^3(b-5)$ dalam $12xy^3(b-5)(b+7)$?

4. Koefisien relatif terhadap $x^4$ dalam $-13x^4y^2z^3$?

5. Jika $P^2=ka^3$, $k=7$, $a=5$, tentukan $P^2$.

6. Klasifikasikan $7x^4y-3xy^5+11x^2y^3z^0w$, $z\ne0$, termasuk derajat, banyak suku dan koefisien.

7. Sederhanakan $8\cdot x^{2}-3\cdot x+11\cdot x-5\cdot x^{2}+17$.

8. Sederhanakan $4\cdot a\cdot \left(3\cdot \left(a-2\right)+6\right)-7\cdot a^{2}$.

9. Sederhanakan $\left(p+13\right)\cdot \left(p+8\right)$.

10. Sederhanakan $\left(5\cdot t-9\right)\cdot \left(4\cdot t+3\right)$.

11. Sederhanakan $\left(w+11\right)^{2}$.

12. Sederhanakan $\left(8\cdot a+5\cdot y\right)^{2}$.

13. Sederhanakan $\left(7\cdot x-4\cdot y\right)^{2}$.

14. Sederhanakan $5\cdot x^{3}\cdot \left(3\cdot x-7\right)\cdot \left(2\cdot x+9\right)$.

15. Sederhanakan $\left(6\cdot a-2\cdot b\right)\cdot \left(5\cdot a-7\cdot b\right)$.

16. Sederhanakan $-8\cdot y^{3}\cdot \left(4\cdot y+5\cdot y^{2}-9\right)$.

17. Sederhanakan $-3\cdot b^{4}\cdot \left(b^{2}-7\right)^{2}$.

18. Sederhanakan $\left(5\cdot a^{4}-7\cdot b^{3}\right)^{2}$.

19. Sederhanakan $8\cdot a\cdot \left(a-5\right)-\left(4\cdot a^{2}-3\cdot a+19\right)$.

20. Sederhanakan $\left(9\cdot h-4\cdot k\right)\cdot \left(9\cdot h+4\cdot k\right)$.

21. Kurangkan $9a^2-17$ dari $7a^2-11a+4$.

22. Tambahkan tiga kali $(8x-7)$ kepada dua kali $(-5x+13)$.

23. Evaluasi $7k^2-3k-8$ jika $k=-2$.

24. Evaluasi $-3m(m+2)^2$ saat $m=-5$.

25. Domain alami $y=(7x+1)/(x-14)$?

## 7. Pembahasan ujian penguasaan

**Buka bagian ini setelah ujian selesai.** Untuk setiap kesalahan, buat catatan tentang operasi atau definisi yang membuat jawabannya salah sebelum melihat langkah akhir. Kunci sengaja dipisahkan dari soal.

1. Dua suku: $8r(r-4)$ dan $5(r+7)(r-11)$; isi kelompok bukan suku pada tingkat luar.

2. $14\cdot a^{4}$; saat dikeluarkan, bentuknya $14\cdot a^{4}\cdot \left(2\cdot b^{2}+3\cdot b^{2}\cdot c^{3}-c^{3}\right)$.

3. $12\cdot x\cdot \left(b+7\right)$, sebab $12\cdot x\cdot y^{3}\cdot \left(b-5\right)\cdot \left(b+7\right)=y^{3}\cdot \left(b-5\right)\cdot 12\cdot x\cdot \left(b+7\right)$.

4. $-13\cdot y^{2}\cdot z^{3}$, sebab $-13\cdot x^{4}\cdot y^{2}\cdot z^{3}=x^{4}\cdot \left(-13\cdot y^{2}\cdot z^{3}\right)$.

5. $7\cdot5^3$. Hasil tepat: $875$.

6. Bentuk baku $11wx^{2}y^{3}-3xy^{5}+7x^{4}y$, trinomial, derajat 6. Koefisien numerik dalam urutan asal suku yang bertahan: $7, -3, 11$. Syarat asal $z\ne0$.

7. Gabungkan suku sejenis. Hasil: $3x^{2}+8x+17$.

8. Di dalam kurung $3(a-2)+6=3a$. Hasil: $5a^{2}$.

9. Empat hasil kali. Hasil distribusi per suku faktor pertama: $\left(p^{2}+8p\right)+\left(13p+104\right)$. Hasil: $p^{2}+21p+104$.

10. Dua silang tidak sama besar. Hasil distribusi per suku faktor pertama: $\left(20t^{2}+15t\right)+\left(-36t-27\right)$. Hasil: $20t^{2}-21t-27$.

11. Kuadratkan kedua bagian dan tambahkan dua kali silang. Tiga kontribusi: $\left(w^{2}\right)+\left(22w\right)+\left(121\right)$. Hasil: $w^{2}+22w+121$.

12. Kuadrat jumlah dua monomial. Tiga kontribusi: $\left(64a^{2}\right)+\left(80ay\right)+\left(25y^{2}\right)$. Hasil: $64a^{2}+80ay+25y^{2}$.

13. Kuadrat selisih dua monomial. Tiga kontribusi: $\left(49x^{2}\right)+\left(-56xy\right)+\left(16y^{2}\right)$. Hasil: $49x^{2}-56xy+16y^{2}$.

14. Dua faktor binomial dahulu; monomial luar menaikkan pangkat. Dua faktor utama memberi $\left(6x^{2}+27x\right)+\left(-14x-63\right)=6x^{2}+13x-63$; kalikan dengan faktor tersisa. Hasil: $30x^{5}+65x^{4}-315x^{3}$.

15. Empat produk dengan tanda. Hasil distribusi per suku faktor pertama: $\left(30a^{2}-42ab\right)+\left(-10ab+14b^{2}\right)$. Hasil: $30a^{2}-52ab+14b^{2}$.

16. Tanda minus berlaku ke semua produk. Hasil: $-40y^{5}-32y^{4}+72y^{3}$.

17. Ekspansi kuadrat selisih, lalu distribusi. Hasil: $-3b^{8}+42b^{6}-147b^{4}$.

18. Kuadrat kedua monomial dan hitung silang. Tiga kontribusi: $\left(25a^{8}\right)+\left(-70a^{4}b^{3}\right)+\left(49b^{6}\right)$. Hasil: $25a^{8}-70a^{4}b^{3}+49b^{6}$.

19. Seluruh tanda kelompok kedua berbalik. Setelah membuka masing-masing suku luar: $\left(8a^{2}-40a\right)+\left(-4a^{2}\right)+\left(3a\right)+\left(-19\right)$. Gabungkan suku sejenis. Hasil: $4a^{2}-37a-19$.

20. Konjugat, silang nol. Hasil distribusi per suku faktor pertama: $\left(81h^{2}+36hk\right)+\left(-36hk-16k^{2}\right)$. Hasil: $81h^{2}-16k^{2}$.

21. Kelompok pertama dikurangi seluruh kelompok kedua. Hasil: $-2a^{2}-11a+21$.

22. Kalikan masing-masing kelompok dahulu. Setelah membuka masing-masing suku luar: $\left(24x-21\right)+\left(-10x+26\right)$. Gabungkan suku sejenis. Hasil: $14x+5$.

23. $7(-2)^2-3(-2)-8$. Hasil tepat: $26$.

24. $-3(-5)(-5+2)^2$. Hasil tepat: $135$.

25. $\mathbb R\setminus\{14\}$; hanya nilai yang membuat penyebut nol dilarang.

## 8. Diagnosis dan rute remediasi

Target umum: 20 dari 25 (80%). Tetapi rata-rata itu tidak cukup apabila salah satu kemampuan kritis tidak dikuasai. Ulangi materi dan buat soal variasi baru bila ada salah satu dari kondisi berikut.

| Soal ujian | Jika keliru, diagnosis yang perlu diuji | Kembali ke |
|---|---|---|
| 1–4 | Menyamakan suku dengan faktor; tidak melihat tingkat kurung; salah memilih faktor relatif atau koefisien. | [3.1 D](ch03-01d-structure-evaluation.md) |
| 5, 23–24 | Menghitung keluaran yang berbeda dari yang diminta; tidak memberi kurung pada nilai negatif. | [3.1 D](ch03-01d-structure-evaluation.md), [2.3 A](ch02-03-exponents.md) |
| 6 | Derajat total dihitung salah; pangkat nol ditinggalkan tanpa syarat; koefisien bertanda hilang. | [3.1 A](ch03-01-polynomials.md), [2.3 A](ch02-03-exponents.md) |
| 7–8, 19, 21–22 | Menjumlah suku tak sejenis, melewatkan tanda minus terhadap seluruh kurung atau salah menerjemahkan instruksi verbal. | [3.1 A](ch03-01-polynomials.md), [3.1 D](ch03-01d-structure-evaluation.md) |
| 9–10, 14–16 | Distribusi ganda tidak lengkap, mengalikan pangkat, bukan menjumlah pangkat pada basis sama. | [3.1 B](ch03-01b-polynomial-products.md) |
| 11–13, 17–18, 20 | Membuang suku silang ketika kuadrat; memakai konjugat pada pasangan yang tidak cocok. | [3.1 C](ch03-01c-special-products.md) |
| 25 | Melarang pembilang nol, membolehkan penyebut nol, atau tidak menyatakan domain. | [3.1 C](ch03-01c-special-products.md) |

Setelah menemukan sebab kesalahan, tulis satu kontra-contoh untuk prosedur salah, satu bukti pendek untuk prosedur benar dan dua soal baru yang dapat kamu kerjakan sendiri. Contoh jika kamu menghilangkan suku silang: pilih dua input tidak nol, perluas produk tanpa rumus, lalu jelaskan mengapa kedua suku silang harus diproses. Setelah itu ujilah ulang dengan koefisien negatif dan pecahan.

Akhir paket E4 menandai bahwa sasaran, ringkasan, materi, latihan tambahan, ujian dan pembahasan Bab 4 R2 telah memiliki padanan orisinal yang bisa ditelusuri. Ini adalah checkpoint isi dan penguasaan, **bukan** jaminan bahwa seluruh Basic Math atau seluruh matematika telah selesai; bukan pula klaim bahwa pembaca telah lulus tanpa mengerjakan ujian.

**Arah berikutnya (Bab 3.2):** selidiki distribusi balik sebagai metode faktorisasi. Kita akan membaca R2 §6.1 (tujuan Bab 6) dan §§6.2–6.8 secara berurutan, mengembangkan strategi faktor bersama terbesar sebelum mencoba bentuk khusus, pengelompokan dan trinomial.

**Kredit:** [R2](../../REFERENCES.md#r2), §4.1 hlm. 197–198, §4.9 hlm. 249–250, §§4.10–4.11 hlm. 250–258, S4 hlm. 259–275, batas hlm. 276–277. Kartu istilah dan etimologi sebelumnya terdapat di [H10](../../REFERENCES.md#h10), [H24](../../REFERENCES.md#h24), [H25](../../REFERENCES.md#h25), [H26](../../REFERENCES.md#h26) dan [H27](../../REFERENCES.md#h27); rujuk bab yang ditunjuk pada bagian remediasi untuk definisi, derivasi, dan asal istilah. Paket E4 menggunakan konsep yang telah diperkenalkan; tidak menambah teori matematika baru.
