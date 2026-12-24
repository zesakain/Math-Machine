# Bab 4.2 B — Pemodelan rasional: laju, geometri, dan formula

**Prasyarat:** Bab 1.3 B dan Bab 4.2 A.

## 1. Lima langkah: belajar membedakan dunia dan persamaan

Model adalah representasi yang sengaja membatasi keadaan dunia. Persamaan yang sempurna bisa memberi jawaban tidak masuk akal bila domain dunia tidak diperiksa. Jalur kerja:

1. Definisikan peubah, besaran, satuan dan batas konteks.
2. Ubah relasi verbal menjadi persamaan yang sesuai; identifikasi denominator.
3. Selesaikan dengan langkah ekuivalen pada domain matematika.
4. Substitusikan ke persamaan asal dan periksa batas konteks.
5. Tulis jawaban dengan satuan serta asumsi.

**Rate** (laju), terkait Latin *rata*, bagian/penetapan, adalah perubahan jumlah per satuan waktu. **Reciprocal** (kebalikan perkalian), dari Latin *reciprocus*, kembali bergantian: jika waktu per satu pekerjaan adalah $T$, laju pekerjaan per waktu adalah $1/T$. Bukan $-T$ atau lawan penjumlahan. Epistemologi: definisi satuan menentukan relasi aljabar; hukum penjumlahan laju merupakan asumsi model yang perlu diperiksa pada sistem nyata.

## 2. Menambah atau mengurangi bilangan yang sama pada pecahan

Sebuah pecahan $5/12$ harus menjadi $3/5$ dengan menambah bilangan sama $k$ pada pembilang dan penyebut. 

1. $k$ bilangan real, $k\ne-12$.
2. $(5+k)/(12+k)=3/5$.
3. $25+5k=36+3k$, $k=11/2$.
4. Cek $(21/2)/(35/2)=3/5$; jika masalah menuntut integer, tidak ada solusi integer.
5. Bilangan ditambahkan $11/2$.

Jika diminta mengurangi, tulis $(a-k)/(b-k)=c/d$, bukan mengganti hanya satu tanda. Contoh $3/11$ menjadi $2/3$ dengan pengurangan sama: $9-3k=22-2k$, $k=-13$. Pengurangan bilangan negatif berarti menambahkan 13; jika pengurangan diartikan harus positif, permintaan tak layak. 

Untuk target umum $c/d$ ($d\ne0$), $(a+k)/(b+k)=c/d$ mengarah ke $(d-c)k=bc-da$. Jika $d=c$ (target 1), persamaan menuntut $a=b$; bila benar, semua $k\ne-b$, selain itu kosong. Jika $d\ne c$, ada satu kandidat yang harus dicek terhadap $k=-b$. Menambah numerator dan denominator sama bukan operasi yang biasanya mempertahankan pecahan.

## 3. Bilangan dan kebalikannya

Setengah bilangan ditambah tiga kali kebalikannya sama dengan $7/2$. Definisikan $x\ne0$:

```math
\frac x2+\frac3x=\frac72.
```

Kalikan $2x$: $x^2+6=7x$, $(x-1)(x-6)=0$. Cek $1/2+3=7/2$ dan $6/2+3/6=7/2$. Dua jawaban. Jika model bilangan negatif juga diizinkan, jangan menolak berdasarkan tanda saja. Contoh $\frac{x}{3}+\frac3x=-2$ memberi $(x+3)^2=0$, hanya $-3$. Sebaliknya $x+1/x=0$ tak punya solusi real. Kesalahan umum adalah mengganti kata „kali kebalikan” menjadi $1/(3x)$ alih-alih $3/x$.

Untuk dua integer berurutan, tulis $n,n+1$, bukan dua peubah yang tidak terhubung. Misal dua perlima yang kecil ditambah yang besar adalah 15: $(2/5)n+n+1=15$, $n=10$, pasangannya 11. Cek $4+11=15$. Jika target diganti 14, $n=65/7$ tidak integer, sehingga tak ada solusi dalam konteks.

## 4. Menjumlahkan laju kerja

Satu pekerjaan lengkap dinormalisasi menjadi 1. Teknisi A butuh 8 jam, B 12 jam, bekerja mandiri dengan laju konstan dan dapat membagi pekerjaan tanpa saling menghalangi.

| Pekerja | Waktu sendirian (jam) | Laju (pekerjaan/jam) | Bagian setelah $t$ jam |
|---|---:|---:|---:|
| A | 8 | $1/8$ | $t/8$ |
| B | 12 | $1/12$ | $t/12$ |

Untuk menyelesaikan bersama $t/8+t/12=1$, atau $1/8+1/12=1/t$ dengan $t>0$. Jumlah laju $5/24$, maka $t=24/5$ jam = 4 jam 48 menit. Cek $3/5+2/5=1$. Waktu gabungan harus kurang dari waktu tercepat 8 jam, selama dua laju positif. Jika pekerjaan tidak bisa diparalelkan, rumus tidak berlaku. 

Untuk waktu masing-masing $a,b>0$, waktu bersama $ab/(a+b)$, karena $(1/a+1/b)=(a+b)/(ab)$. Tiga pekerja dengan waktu 6,10,15 jam memberi laju $1/6+1/10+1/15=1/3$, waktu 3 jam; setiap bagian dikerjakan tepat sekali. Pecahan waktu juga sah: dua pekerja masing-masing 5/2 dan 10 jam memberi $2/5+1/10=1/2$, waktu 2 jam.

Jika laju diketahui, waktu salah satu bisa dipulihkan. Untuk total laju $1/t$ dan laju A $1/a$, laju B $1/t-1/a$. Agar B benar-benar pekerja tambahan dengan laju positif, harus $0<t<a$. 

## 5. Aliran masuk dan keluar

Tangki mulai kosong dengan volume akhir 1 tangki. Inlet mampu mengisi sendiri dalam 10 jam; outlet mengosongkan penuh dalam 15 jam. Model laju konstan berarti laju bersih $1/10-1/15=1/30$, jadi 30 jam. Jika outlet memiliki laju lebih besar daripada inlet, hasil formal $t$ negatif bukan „waktu pengisian negatif”; tangki tidak dapat terisi dalam asumsi itu. Jika laju nol, tidak ada waktu hingga untuk mengisi dari kosong. Batas volume 0 menahan pengurangan fisik ketika kosong.

Untuk $a,b>0$ dengan inlet waktu $a$, outlet $b$, waktu pengisian bersih

```math
t=\frac{ab}{b-a}\quad\text{hanya jika }b>a.
```

Jika $b=a$ laju nol. Jika $b<a$ laju negatif. Pembatas ini berasal dari arah aliran dan domain fisik, bukan hanya dari larangan denominator nol. Untuk dua outlet dan satu inlet, jumlahkan semua laju dengan tanda.

Misal inlet 8 jam dan dua outlet 24 serta 48 jam: $1/8-1/24-1/48=1/16$, jadi 16 jam. Jika inlet 6 jam dan dua outlet masing-masing 10 jam, bersih $-1/30$, tak bisa terisi. Tiga outlet juga sama: inlet 3 jam, outlet 12,15,20 jam, bersih $1/3-1/12-1/15-1/20=2/15$, waktu $15/2$ jam.

Dua drain dari tangki penuh berbeda dengan satu inlet satu outlet: keduanya mengurangi isi; waktu kosong memakai jumlah magnitudo laju. Dua drain 9 dan 18 jam memberi 6 jam. Tiga inlet 5,10,20 jam memberi $1/5+1/10+1/20=7/20$, waktu $20/7$ jam.

Catatan fisik: laju aliran asli bisa berubah dengan tinggi air dan tekanan. Ini asumsi laju ideal, bukan petunjuk merancang sistem hidraulik.

## 6. Waktu individu yang belum diketahui

A memerlukan 5 jam lebih lama daripada B; bersama pekerjaan selesai dalam 6 jam. Tetapkan waktu B $x>0$; A $x+5>0$. 

```math
\frac1x+\frac1{x+5}=\frac16.
```

Domain aljabar $x\ne0,-5$, domain model $x>0$. Kalikan $6x(x+5)$:
$6(x+5)+6x=x(x+5)$, jadi $x^2-7x-30=(x-10)(x+3)=0$. Kandidat 10 dan −3. Keduanya memenuhi aljabar, tetapi −3 tidak bermakna sebagai waktu positif. Jawaban B 10 jam, A 15 jam; cek $1/10+1/15=1/6$.

Jika A lebih cepat 5 jam, pilih waktu A $x$ dan B $x+5$ supaya domain mudah. Jika memilih waktu B $y$, maka A $y-5$, syarat $y>5$, bukan sekadar $y\ne5$. Dengan cara apa pun jawaban fisik sama.

## 7. Model geometri: tandai ukuran sebelum menghitung

Untuk persegi panjang dengan panjang $l$, lebar $2l/7$ (rasio), keliling 54 cm. Gambaran: empat sisi berurutan $l,2l/7,l,2l/7$. Maka $2l+4l/7=54$, $18l=378$, $l=21$ dan lebar 6 cm. Cek keliling 54, kedua panjang positif, lebar di bawah panjang. Ini bukan luas, yang memakai hasil kali dan satuan cm².

Segitiga dengan sisi $a,a,2a$ dan keliling 64 cm memberi $a=16$, kandidat 16,16,32. Namun jumlah dua sisi pendek **sama** dengan sisi panjang: tiga titik segaris, tidak membentuk segitiga berluas positif. **Degenerate** (degenerat) dari Latin *degenerare*, menyimpang dari bentuk, di sini berarti bentuk batas yang kehilangan dimensi. Tak ada segitiga nondegenerat yang memenuhi syarat. Ini kelemahan kondisi soal sumber 8.526 yang diperjelas, bukan salah menghitung keliling.

Contoh sah: sisi pertama $x$, kedua $x+4$, ketiga $2(x+4)/3$, keliling 36. Maka $x+x+4+2(x+4)/3=36$, $8x+20=108$, $x=11$. Sisi 11,15,10. Cek 11+10>15 dan jumlah 36. Untuk tiga panjang positif, cukup cek bahwa jumlah dua terpendek lebih besar dari terpanjang; dari situ ketidaksamaan lain otomatis terpenuhi. Pembuktian geometri lengkap menyusul.

## 8. Dua formula sains untuk latihan aljabar

### 8.1 Tegangan permukaan dan gelembung

Model ideal beda tekanan karena permukaan lengkung bola: satu permukaan $P=2T/r$, dua permukaan gelembung tipis $P=4T/r$. $T$ tegangan permukaan (gaya per panjang), $r>0$ radius, $P$ beda tekanan (gaya per luas). Tidak perlu menghafal asal fisika formula di tahap ini; ini hubungan empiris/model, bukan identitas yang mengikuti aksioma bilangan. 

Misal $T=0.03$ N/m dan $r=0.02$ m, gelembung ideal memberi $4(0.03)/0.02=6$ Pa. Untuk $T=0.04$ N/m dan $P=8$ Pa, radius $r=4T/P=0.02$ m. Unit: (N/m)/m = N/m². Jika $P=0$ dan $T>0$, tidak ada radius berhingga yang memenuhi model. Jangan menggabungkan panjang inci dengan satuan meter tanpa konversi.

### 8.2 Persamaan lensa tipis

**Focal** (fokal) dari Latin *focus*, perapian/titik tempat cahaya berkumpul; **focal length** panjang fokus. Model ideal lensa tipis dalam konvensi tanda yang kita batasi ke objek nyata, bayangan nyata dan lensa konvergen:

```math
\frac1p+\frac1q=\frac1f,\quad p,q,f>0.
```

Diagram skematis: objek — jarak $p$ — lensa — jarak $q$ — bayangan. Hubungan ini tidak menyatakan jarak optis lengkap untuk setiap lensa; pilihan tanda lain diperlukan untuk bayangan maya.

Jika $p=12$ cm, $q=8$ cm, $f=pq/(p+q)=96/20=24/5$ cm. Jika $f=5$ cm dan $q=15$ cm, $p=fq/(q-f)=75/10=15/2$ cm. Jika $f=6$ cm dan $p=18$ cm, $q=fp/(p-f)=108/12=9$ cm. Bila $p=f$, persamaan meminta $1/q=0$ sehingga tidak ada $q$ real berhingga; bila $p<f$, solusi bertanda negatif berada di luar konvensi positif kita. Selalu cek satuan dan domain.

## 9. Lima review

- Faktorkan $6x^2+11x-10=(3x-2)(2x+5)$.
- Kemiringan garis melalui $(1,3),(5,11)$: $(11-3)/(5-1)=2$.
- Quotient: $\frac{x^2-9}{x+1}\div\frac{x-3}{x+4}=\frac{(x+3)(x+4)}{x+1}$, $x\ne-1,-4,3$.
- Selisih: $(x+5)/((x+5)(x-1))-(x+2)/((x+2)(x-1))=0$, $x\ne-5,-2,1$.
- Persamaan: $6/(3m-2)=-4$ memberi $m=1/6$ dan denominator $-3/2$, jadi benar.

Kredit: [R2 Ellis–Burzynski §8.8 hlm. 600–610, jawaban hlm. 649–650](../../REFERENCES.md#r2). Seluruh enam kelompok contoh, semua variasi latihan, pemeriksaan dimensi, aliran dengan laju bersih nol/negatif, kasus segitiga degenerat dan formula umum ditangani dengan model orisinal. Dasar laju dan syarat model dipisahkan dari bukti aljabar.

## 10. Latihan bertingkat (128 soal)

Untuk setiap soal, tulis lima langkah dan satuan, cek kelayakan jawaban; untuk review aljabar, pertahankan domain.

1. Bilangan sama tambahkan pada pembilang dan penyebut $3/8$ agar menjadi $\frac{1}{6}$. Cari bilangannya.

2. Bilangan sama tambahkan pada pembilang dan penyebut $4/9$ agar menjadi $\frac{7}{12}$. Cari bilangannya.

3. Bilangan sama kurangkan pada pembilang dan penyebut $5/10$ agar menjadi $\frac{9}{14}$. Cari bilangannya.

4. Bilangan sama tambahkan pada pembilang dan penyebut $6/11$ agar menjadi $\frac{11}{16}$. Cari bilangannya.

5. Bilangan sama tambahkan pada pembilang dan penyebut $7/12$ agar menjadi $\frac{6}{11}$. Cari bilangannya.

6. Bilangan sama kurangkan pada pembilang dan penyebut $8/13$ agar menjadi $\frac{6}{11}$. Cari bilangannya.

7. Bilangan sama tambahkan pada pembilang dan penyebut $9/14$ agar menjadi $\frac{6}{11}$. Cari bilangannya.

8. Bilangan sama tambahkan pada pembilang dan penyebut $10/15$ agar menjadi $\frac{14}{19}$. Cari bilangannya.

9. Bilangan sama kurangkan pada pembilang dan penyebut $11/16$ agar menjadi $\frac{16}{21}$. Cari bilangannya.

10. Bilangan sama tambahkan pada pembilang dan penyebut $12/17$ agar menjadi $\frac{13}{18}$. Cari bilangannya.

11. Bilangan sama tambahkan pada pembilang dan penyebut $13/18$ agar menjadi $\frac{11}{16}$. Cari bilangannya.

12. Bilangan sama kurangkan pada pembilang dan penyebut $14/19$ agar menjadi $\frac{11}{16}$. Cari bilangannya.

13. Bilangan sama tambahkan pada pembilang dan penyebut $15/20$ agar menjadi $\frac{11}{16}$. Cari bilangannya.

14. Bilangan sama tambahkan pada pembilang dan penyebut $16/21$ agar menjadi $\frac{21}{26}$. Cari bilangannya.

15. Bilangan sama kurangkan pada pembilang dan penyebut $17/22$ agar menjadi $\frac{18}{23}$. Cari bilangannya.

16. Bilangan sama tambahkan pada pembilang dan penyebut $18/23$ agar menjadi $\frac{4}{5}$. Cari bilangannya.

17. Cari semua bilangan real nonnol $x$ dengan $\frac{2}{3}x+(4)/x=\frac{-10}{3}$.

18. Cari semua bilangan real nonnol $x$ dengan $\frac{3}{4}x+(9)/x=\frac{21}{4}$.

19. Cari semua bilangan real nonnol $x$ dengan $\frac{4}{5}x+(16)/x=\frac{-36}{5}$.

20. Cari semua bilangan real nonnol $x$ dengan $\frac{5}{2}x+(75)/x=\frac{55}{2}$.

21. Cari semua bilangan real nonnol $x$ dengan $2x+(24)/x=-16$.

22. Cari semua bilangan real nonnol $x$ dengan $\frac{1}{4}x+(\frac{21}{4})/x=\frac{5}{2}$.

23. Cari semua bilangan real nonnol $x$ dengan $\frac{2}{5}x+(\frac{8}{5})/x=-2$.

24. Cari semua bilangan real nonnol $x$ dengan $\frac{3}{2}x+(15)/x=\frac{21}{2}$.

25. Cari semua bilangan real nonnol $x$ dengan $\frac{4}{3}x+(24)/x=-12$.

26. Cari semua bilangan real nonnol $x$ dengan $\frac{5}{4}x+(10)/x=\frac{15}{2}$.

27. Cari semua bilangan real nonnol $x$ dengan $\frac{6}{5}x+(18)/x=\frac{-48}{5}$.

28. Cari semua bilangan real nonnol $x$ dengan $\frac{1}{2}x+(12)/x=5$.

29. Cari semua bilangan real nonnol $x$ dengan $\frac{2}{3}x+(\frac{70}{3})/x=-8$.

30. Cari semua bilangan real nonnol $x$ dengan $\frac{3}{4}x+(\frac{9}{2})/x=\frac{21}{4}$.

31. Cari semua bilangan real nonnol $x$ dengan $\frac{4}{5}x+(\frac{16}{5})/x=\frac{-16}{5}$.

32. Cari semua bilangan real nonnol $x$ dengan $\frac{5}{2}x+(\frac{45}{2})/x=15$.

33. Dua integer berurutan. $\frac{2}{3}$ kali yang kecil ditambah yang besar sama dengan $\frac{-17}{3}$. Tentukan.

34. Dua integer berurutan. $\frac{3}{4}$ kali yang kecil ditambah yang besar sama dengan $\frac{-3}{4}$. Tentukan.

35. Dua integer berurutan. $\frac{4}{5}$ kali yang kecil ditambah yang besar sama dengan $\frac{23}{5}$. Tentukan.

36. Dua integer berurutan. $\frac{1}{6}$ kali yang kecil ditambah yang besar sama dengan $\frac{41}{6}$. Tentukan.

37. Dua integer berurutan. $1$ kali yang kecil ditambah yang besar sama dengan $17$. Tentukan.

38. Dua integer berurutan. $1$ kali yang kecil ditambah yang besar sama dengan $23$. Tentukan.

39. Dua integer berurutan. $1$ kali yang kecil ditambah yang besar sama dengan $29$. Tentukan.

40. Dua integer berurutan. $\frac{1}{5}$ kali yang kecil ditambah yang besar sama dengan $\frac{107}{5}$. Tentukan.

41. Waktu mandiri pekerja adalah $5 dan 8$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

42. Waktu mandiri pekerja adalah $6, 9 dan 12$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

43. Waktu mandiri pekerja adalah $\frac{7}{2} dan 10$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

44. Waktu mandiri pekerja adalah $8, \frac{11}{3} dan 14$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

45. Waktu mandiri pekerja adalah $9 dan 12$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

46. Waktu mandiri pekerja adalah $5, 13 dan 16$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

47. Waktu mandiri pekerja adalah $11 dan 14$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

48. Waktu mandiri pekerja adalah $12, 5 dan 18$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

49. Waktu mandiri pekerja adalah $\frac{13}{2} dan 16$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

50. Waktu mandiri pekerja adalah $14, 17 dan 20$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

51. Waktu mandiri pekerja adalah $15 dan 18$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

52. Waktu mandiri pekerja adalah $8, \frac{19}{3} dan 22$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

53. Waktu mandiri pekerja adalah $17 dan 20$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

54. Waktu mandiri pekerja adalah $18, 21 dan 24$ jam. Berapa waktu bersama (asumsi laju tetap dan independen)?

55. Inlet sendiri isi tangki dalam $4$ jam, outlet kosongkan dalam $3$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

56. Inlet sendiri isi tangki dalam $5$ jam, outlet kosongkan dalam $5$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

57. Inlet sendiri isi tangki dalam $6$ jam, outlet kosongkan dalam $7$ jam, outlet kedua $12$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

58. Inlet sendiri isi tangki dalam $7$ jam, outlet kosongkan dalam $9$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

59. Inlet sendiri isi tangki dalam $8$ jam, outlet kosongkan dalam $6$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

60. Inlet sendiri isi tangki dalam $9$ jam, outlet kosongkan dalam $8$ jam, outlet kedua $15$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

61. Inlet sendiri isi tangki dalam $3$ jam, outlet kosongkan dalam $3$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

62. Inlet sendiri isi tangki dalam $4$ jam, outlet kosongkan dalam $5$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

63. Inlet sendiri isi tangki dalam $5$ jam, outlet kosongkan dalam $7$ jam, outlet kedua $18$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

64. Inlet sendiri isi tangki dalam $6$ jam, outlet kosongkan dalam $4$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

65. Inlet sendiri isi tangki dalam $7$ jam, outlet kosongkan dalam $6$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

66. Inlet sendiri isi tangki dalam $8$ jam, outlet kosongkan dalam $8$ jam, outlet kedua $21$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

67. Inlet sendiri isi tangki dalam $9$ jam, outlet kosongkan dalam $10$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

68. Inlet sendiri isi tangki dalam $3$ jam, outlet kosongkan dalam $5$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

69. Inlet sendiri isi tangki dalam $4$ jam, outlet kosongkan dalam $2$ jam, outlet kedua $24$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

70. Inlet sendiri isi tangki dalam $5$ jam, outlet kosongkan dalam $4$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

71. Inlet sendiri isi tangki dalam $6$ jam, outlet kosongkan dalam $6$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

72. Inlet sendiri isi tangki dalam $7$ jam, outlet kosongkan dalam $8$ jam, outlet kedua $27$ jam. Jika semua terbuka dari tangki kosong, bisakah terisi? Berapa waktu?

73. Pekerja lebih lambat membutuhkan 2 jam tambahan; bersama selesai dalam $\frac{15}{8}$ jam. Waktu masing-masing?

74. Pekerja lebih lambat membutuhkan 3 jam tambahan; bersama selesai dalam $\frac{28}{11}$ jam. Waktu masing-masing?

75. Pekerja lebih lambat membutuhkan 4 jam tambahan; bersama selesai dalam $\frac{45}{14}$ jam. Waktu masing-masing?

76. Pekerja lebih lambat membutuhkan 5 jam tambahan; bersama selesai dalam $\frac{66}{17}$ jam. Waktu masing-masing?

77. Pekerja lebih lambat membutuhkan 6 jam tambahan; bersama selesai dalam $\frac{91}{20}$ jam. Waktu masing-masing?

78. Pekerja lebih lambat membutuhkan 7 jam tambahan; bersama selesai dalam $\frac{120}{23}$ jam. Waktu masing-masing?

79. Pekerja lebih lambat membutuhkan 8 jam tambahan; bersama selesai dalam $\frac{153}{26}$ jam. Waktu masing-masing?

80. Pekerja lebih lambat membutuhkan 9 jam tambahan; bersama selesai dalam $\frac{190}{29}$ jam. Waktu masing-masing?

81. Lebar persegi panjang $\frac{2}{7}$ panjangnya, keliling $\frac{180}{7}$ cm. Cari dimensi.

82. Lebar persegi panjang $\frac{3}{8}$ panjangnya, keliling $\frac{121}{4}$ cm. Cari dimensi.

83. Lebar persegi panjang $\frac{4}{9}$ panjangnya, keliling $\frac{104}{3}$ cm. Cari dimensi.

84. Lebar persegi panjang $\frac{1}{10}$ panjangnya, keliling $\frac{143}{5}$ cm. Cari dimensi.

85. Lebar persegi panjang $\frac{1}{3}$ panjangnya, keliling $\frac{112}{3}$ cm. Cari dimensi.

86. Lebar persegi panjang $\frac{3}{7}$ panjangnya, keliling $\frac{300}{7}$ cm. Cari dimensi.

87. Lebar persegi panjang $\frac{1}{2}$ panjangnya, keliling $48$ cm. Cari dimensi.

88. Lebar persegi panjang $\frac{1}{9}$ panjangnya, keliling $\frac{340}{9}$ cm. Cari dimensi.

89. Sisi kedua segitiga satu cm lebih panjang dari yang pertama; sisi ketiga dua pertiga sisi kedua. Keliling $\frac{37}{3}$ cm; cari panjang dan periksa kelayakan.

90. Sisi kedua segitiga satu cm lebih panjang dari yang pertama; sisi ketiga dua pertiga sisi kedua. Keliling $15$ cm; cari panjang dan periksa kelayakan.

91. Sisi kedua segitiga satu cm lebih panjang dari yang pertama; sisi ketiga dua pertiga sisi kedua. Keliling $\frac{53}{3}$ cm; cari panjang dan periksa kelayakan.

92. Sisi kedua segitiga satu cm lebih panjang dari yang pertama; sisi ketiga dua pertiga sisi kedua. Keliling $\frac{61}{3}$ cm; cari panjang dan periksa kelayakan.

93. Sisi kedua segitiga satu cm lebih panjang dari yang pertama; sisi ketiga dua pertiga sisi kedua. Keliling $23$ cm; cari panjang dan periksa kelayakan.

94. Sisi kedua segitiga satu cm lebih panjang dari yang pertama; sisi ketiga dua pertiga sisi kedua. Keliling $\frac{77}{3}$ cm; cari panjang dan periksa kelayakan.

95. Gelembung ideal: tegangan $\frac{3}{100}$ N/m, radius $\frac{1}{25}$ m. Beda tekanan?

96. Gelembung ideal: tegangan $\frac{1}{25}$ N/m, beda tekanan $\frac{16}{5}$ Pa. Radius?

97. Gelembung ideal: tegangan $\frac{1}{20}$ N/m, radius $\frac{3}{50}$ m. Beda tekanan?

98. Gelembung ideal: tegangan $\frac{3}{50}$ N/m, beda tekanan $\frac{24}{7}$ Pa. Radius?

99. Gelembung ideal: tegangan $\frac{7}{100}$ N/m, radius $\frac{2}{25}$ m. Beda tekanan?

100. Gelembung ideal: tegangan $\frac{2}{25}$ N/m, beda tekanan $\frac{32}{9}$ Pa. Radius?

101. Gelembung ideal: tegangan $\frac{9}{100}$ N/m, radius $\frac{1}{10}$ m. Beda tekanan?

102. Gelembung ideal: tegangan $\frac{1}{10}$ N/m, beda tekanan $\frac{40}{11}$ Pa. Radius?

103. Lensa ideal: $f=\frac{45}{14}$, $q=5$ cm. Cari $p$.

104. Lensa ideal: $f=\frac{15}{4}$, $p=10$ cm. Cari $q$.

105. Lensa ideal: $p=11$, $q=7$ cm. Cari $f$.

106. Lensa ideal: $f=\frac{24}{5}$, $q=8$ cm. Cari $p$.

107. Lensa ideal: $f=\frac{117}{22}$, $p=13$ cm. Cari $q$.

108. Lensa ideal: $p=14$, $q=10$ cm. Cari $f$.

109. Lensa ideal: $f=\frac{165}{26}$, $q=11$ cm. Cari $p$.

110. Lensa ideal: $f=\frac{48}{7}$, $p=16$ cm. Cari $q$.

111. Lensa ideal: $p=17$, $q=13$ cm. Cari $f$.

112. Lensa ideal: $f=\frac{63}{8}$, $q=14$ cm. Cari $p$.

113. Lensa ideal: $f=\frac{285}{34}$, $p=19$ cm. Cari $q$.

114. Lensa ideal: $p=20$, $q=16$ cm. Cari $f$.

115. Dua drain mengosongkan tangki masing-masing 14 dan 21 jam. Hitung waktu bersama.

116. Tiga inlet mengisi tangki masing-masing 9,12,18 jam. Hitung waktu bersama.

117. Inlet 7 jam, tiga outlet 21,28,42 jam. Apakah dapat terisi?

118. Inlet dan outlet masing-masing butuh $a,b$ jam. Turunkan formula dan syarat.

119. Segitiga dengan sisi $a,a,2a$ berkeliling 80 cm. Apakah ada?

120. Faktorkan $8x^2+14x-15$.

121. Hitung kemiringan garis dari $(2,1)$ ke $(8,4)$.

122. Sederhanakan $\frac{x^2-16}{x-1}\div\frac{x-4}{x+2}$.

123. Sederhanakan $(x+6)/((x+6)(x-2))-(x+5)/((x+5)(x-2))$.

124. Selesaikan $5/(2m-1)=-3$.

125. Lensa tipis dengan $f=p=8$ cm. Cari $q$ real hingga.

126. Lensa dengan $f=8$ cm, $p=4$ cm pada konvensi bayangan nyata.

127. Pecahan $3/8$ ditambah bilangan sama agar menjadi 1. Apakah mungkin?

128. Laju kerja bersama 1/6 pekerjaan/jam, A sendirian 6 jam. Dapatkah B punya laju positif?

## 11. Pembahasan latihan

1. $k=-2$, cek $3+k$ dibagi $8+k$ memberi target; denominator nonnol.

2. $k=3$, cek $4+k$ dibagi $9+k$ memberi target; denominator nonnol.

3. $k=-4$, cek $5-k$ dibagi $10-k$ memberi target; denominator nonnol.

4. $k=5$, cek $6+k$ dibagi $11+k$ memberi target; denominator nonnol.

5. $k=-1$, cek $7+k$ dibagi $12+k$ memberi target; denominator nonnol.

6. $k=2$, cek $8-k$ dibagi $13-k$ memberi target; denominator nonnol.

7. $k=-3$, cek $9+k$ dibagi $14+k$ memberi target; denominator nonnol.

8. $k=4$, cek $10+k$ dibagi $15+k$ memberi target; denominator nonnol.

9. $k=-5$, cek $11-k$ dibagi $16-k$ memberi target; denominator nonnol.

10. $k=1$, cek $12+k$ dibagi $17+k$ memberi target; denominator nonnol.

11. $k=-2$, cek $13+k$ dibagi $18+k$ memberi target; denominator nonnol.

12. $k=3$, cek $14-k$ dibagi $19-k$ memberi target; denominator nonnol.

13. $k=-4$, cek $15+k$ dibagi $20+k$ memberi target; denominator nonnol.

14. $k=5$, cek $16+k$ dibagi $21+k$ memberi target; denominator nonnol.

15. $k=-1$, cek $17-k$ dibagi $22-k$ memberi target; denominator nonnol.

16. $k=2$, cek $18+k$ dibagi $23+k$ memberi target; denominator nonnol.

17. $x\ne0$. Kalikan $x$, hasil $\frac{2}{3} x^2-(\frac{-10}{3})x+(4)=0$; akar $-2$ dan $-3$, cek dalam asli.

18. $x\ne0$. Kalikan $x$, hasil $\frac{3}{4} x^2-(\frac{21}{4})x+(9)=0$; akar $3$ dan $4$, cek dalam asli.

19. $x\ne0$. Kalikan $x$, hasil $\frac{4}{5} x^2-(\frac{-36}{5})x+(16)=0$; akar $-4$ dan $-5$, cek dalam asli.

20. $x\ne0$. Kalikan $x$, hasil $\frac{5}{2} x^2-(\frac{55}{2})x+(75)=0$; akar $5$ dan $6$, cek dalam asli.

21. $x\ne0$. Kalikan $x$, hasil $2 x^2-(-16)x+(24)=0$; akar $-6$ dan $-2$, cek dalam asli.

22. $x\ne0$. Kalikan $x$, hasil $\frac{1}{4} x^2-(\frac{5}{2})x+(\frac{21}{4})=0$; akar $7$ dan $3$, cek dalam asli.

23. $x\ne0$. Kalikan $x$, hasil $\frac{2}{5} x^2-(-2)x+(\frac{8}{5})=0$; akar $-1$ dan $-4$, cek dalam asli.

24. $x\ne0$. Kalikan $x$, hasil $\frac{3}{2} x^2-(\frac{21}{2})x+(15)=0$; akar $2$ dan $5$, cek dalam asli.

25. $x\ne0$. Kalikan $x$, hasil $\frac{4}{3} x^2-(-12)x+(24)=0$; akar $-3$ dan $-6$, cek dalam asli.

26. $x\ne0$. Kalikan $x$, hasil $\frac{5}{4} x^2-(\frac{15}{2})x+(10)=0$; akar $4$ dan $2$, cek dalam asli.

27. $x\ne0$. Kalikan $x$, hasil $\frac{6}{5} x^2-(\frac{-48}{5})x+(18)=0$; akar $-5$ dan $-3$, cek dalam asli.

28. $x\ne0$. Kalikan $x$, hasil $\frac{1}{2} x^2-(5)x+(12)=0$; akar $6$ dan $4$, cek dalam asli.

29. $x\ne0$. Kalikan $x$, hasil $\frac{2}{3} x^2-(-8)x+(\frac{70}{3})=0$; akar $-7$ dan $-5$, cek dalam asli.

30. $x\ne0$. Kalikan $x$, hasil $\frac{3}{4} x^2-(\frac{21}{4})x+(\frac{9}{2})=0$; akar $1$ dan $6$, cek dalam asli.

31. $x\ne0$. Kalikan $x$, hasil $\frac{4}{5} x^2-(\frac{-16}{5})x+(\frac{16}{5})=0$; akar $-2$ dan $-2$, cek dalam asli.

32. $x\ne0$. Kalikan $x$, hasil $\frac{5}{2} x^2-(15)x+(\frac{45}{2})=0$; akar $3$ dan $3$, cek dalam asli.

33. $n=-4$, $n+1=-3$; cek keduanya dan sifat integer.

34. $n=-1$, $n+1=0$; cek keduanya dan sifat integer.

35. $n=2$, $n+1=3$; cek keduanya dan sifat integer.

36. $n=5$, $n+1=6$; cek keduanya dan sifat integer.

37. $n=8$, $n+1=9$; cek keduanya dan sifat integer.

38. $n=11$, $n+1=12$; cek keduanya dan sifat integer.

39. $n=14$, $n+1=15$; cek keduanya dan sifat integer.

40. $n=17$, $n+1=18$; cek keduanya dan sifat integer.

41. Laju bersih $\frac{13}{40}$ pekerjaan/jam, waktu $\frac{40}{13}$ jam. Cek hasil kali laju dan waktu 1.

42. Laju bersih $\frac{13}{36}$ pekerjaan/jam, waktu $\frac{36}{13}$ jam. Cek hasil kali laju dan waktu 1.

43. Laju bersih $\frac{27}{70}$ pekerjaan/jam, waktu $\frac{70}{27}$ jam. Cek hasil kali laju dan waktu 1.

44. Laju bersih $\frac{289}{616}$ pekerjaan/jam, waktu $\frac{616}{289}$ jam. Cek hasil kali laju dan waktu 1.

45. Laju bersih $\frac{7}{36}$ pekerjaan/jam, waktu $\frac{36}{7}$ jam. Cek hasil kali laju dan waktu 1.

46. Laju bersih $\frac{353}{1040}$ pekerjaan/jam, waktu $\frac{1040}{353}$ jam. Cek hasil kali laju dan waktu 1.

47. Laju bersih $\frac{25}{154}$ pekerjaan/jam, waktu $\frac{154}{25}$ jam. Cek hasil kali laju dan waktu 1.

48. Laju bersih $\frac{61}{180}$ pekerjaan/jam, waktu $\frac{180}{61}$ jam. Cek hasil kali laju dan waktu 1.

49. Laju bersih $\frac{45}{208}$ pekerjaan/jam, waktu $\frac{208}{45}$ jam. Cek hasil kali laju dan waktu 1.

50. Laju bersih $\frac{429}{2380}$ pekerjaan/jam, waktu $\frac{2380}{429}$ jam. Cek hasil kali laju dan waktu 1.

51. Laju bersih $\frac{11}{90}$ pekerjaan/jam, waktu $\frac{90}{11}$ jam. Cek hasil kali laju dan waktu 1.

52. Laju bersih $\frac{549}{1672}$ pekerjaan/jam, waktu $\frac{1672}{549}$ jam. Cek hasil kali laju dan waktu 1.

53. Laju bersih $\frac{37}{340}$ pekerjaan/jam, waktu $\frac{340}{37}$ jam. Cek hasil kali laju dan waktu 1.

54. Laju bersih $\frac{73}{504}$ pekerjaan/jam, waktu $\frac{504}{73}$ jam. Cek hasil kali laju dan waktu 1.

55. Laju bersih $\frac{-1}{12}$ tangki/jam. Laju negatif, tidak terisi dalam model.

56. Laju bersih $0$ tangki/jam. Laju nol, tidak terisi.

57. Laju bersih $\frac{-5}{84}$ tangki/jam. Laju negatif, tidak terisi dalam model.

58. Laju bersih $\frac{2}{63}$ tangki/jam. Waktu $\frac{63}{2}$ jam; hasil kali laju/waktu 1.

59. Laju bersih $\frac{-1}{24}$ tangki/jam. Laju negatif, tidak terisi dalam model.

60. Laju bersih $\frac{-29}{360}$ tangki/jam. Laju negatif, tidak terisi dalam model.

61. Laju bersih $0$ tangki/jam. Laju nol, tidak terisi.

62. Laju bersih $\frac{1}{20}$ tangki/jam. Waktu $20$ jam; hasil kali laju/waktu 1.

63. Laju bersih $\frac{1}{630}$ tangki/jam. Waktu $630$ jam; hasil kali laju/waktu 1.

64. Laju bersih $\frac{-1}{12}$ tangki/jam. Laju negatif, tidak terisi dalam model.

65. Laju bersih $\frac{-1}{42}$ tangki/jam. Laju negatif, tidak terisi dalam model.

66. Laju bersih $\frac{-1}{21}$ tangki/jam. Laju negatif, tidak terisi dalam model.

67. Laju bersih $\frac{1}{90}$ tangki/jam. Waktu $90$ jam; hasil kali laju/waktu 1.

68. Laju bersih $\frac{2}{15}$ tangki/jam. Waktu $\frac{15}{2}$ jam; hasil kali laju/waktu 1.

69. Laju bersih $\frac{-7}{24}$ tangki/jam. Laju negatif, tidak terisi dalam model.

70. Laju bersih $\frac{-1}{20}$ tangki/jam. Laju negatif, tidak terisi dalam model.

71. Laju bersih $0$ tangki/jam. Laju nol, tidak terisi.

72. Laju bersih $\frac{-29}{1512}$ tangki/jam. Laju negatif, tidak terisi dalam model.

73. $1/x+1/(x+2)=1/(\frac{15}{8})$, domain $x>0$. Akar positif $3$, waktu lambat $5$ jam; akar lain negatif; cek laju.

74. $1/x+1/(x+3)=1/(\frac{28}{11})$, domain $x>0$. Akar positif $4$, waktu lambat $7$ jam; akar lain negatif; cek laju.

75. $1/x+1/(x+4)=1/(\frac{45}{14})$, domain $x>0$. Akar positif $5$, waktu lambat $9$ jam; akar lain negatif; cek laju.

76. $1/x+1/(x+5)=1/(\frac{66}{17})$, domain $x>0$. Akar positif $6$, waktu lambat $11$ jam; akar lain negatif; cek laju.

77. $1/x+1/(x+6)=1/(\frac{91}{20})$, domain $x>0$. Akar positif $7$, waktu lambat $13$ jam; akar lain negatif; cek laju.

78. $1/x+1/(x+7)=1/(\frac{120}{23})$, domain $x>0$. Akar positif $8$, waktu lambat $15$ jam; akar lain negatif; cek laju.

79. $1/x+1/(x+8)=1/(\frac{153}{26})$, domain $x>0$. Akar positif $9$, waktu lambat $17$ jam; akar lain negatif; cek laju.

80. $1/x+1/(x+9)=1/(\frac{190}{29})$, domain $x>0$. Akar positif $10$, waktu lambat $19$ jam; akar lain negatif; cek laju.

81. Panjang $10$, lebar $\frac{20}{7}$ cm; keliling dua kali jumlah.

82. Panjang $11$, lebar $\frac{33}{8}$ cm; keliling dua kali jumlah.

83. Panjang $12$, lebar $\frac{16}{3}$ cm; keliling dua kali jumlah.

84. Panjang $13$, lebar $\frac{13}{10}$ cm; keliling dua kali jumlah.

85. Panjang $14$, lebar $\frac{14}{3}$ cm; keliling dua kali jumlah.

86. Panjang $15$, lebar $\frac{45}{7}$ cm; keliling dua kali jumlah.

87. Panjang $16$, lebar $8$ cm; keliling dua kali jumlah.

88. Panjang $17$, lebar $\frac{17}{9}$ cm; keliling dua kali jumlah.

89. Sisi $4, 5, \frac{10}{3}$ cm; jumlah benar, dua sisi terpendek lebih panjang jika dijumlahkan daripada yang terbesar.

90. Sisi $5, 6, 4$ cm; jumlah benar, dua sisi terpendek lebih panjang jika dijumlahkan daripada yang terbesar.

91. Sisi $6, 7, \frac{14}{3}$ cm; jumlah benar, dua sisi terpendek lebih panjang jika dijumlahkan daripada yang terbesar.

92. Sisi $7, 8, \frac{16}{3}$ cm; jumlah benar, dua sisi terpendek lebih panjang jika dijumlahkan daripada yang terbesar.

93. Sisi $8, 9, 6$ cm; jumlah benar, dua sisi terpendek lebih panjang jika dijumlahkan daripada yang terbesar.

94. Sisi $9, 10, \frac{20}{3}$ cm; jumlah benar, dua sisi terpendek lebih panjang jika dijumlahkan daripada yang terbesar.

95. $P=4T/r=3$ Pa.

96. $r=4T/P=\frac{1}{20}$ m.

97. $P=4T/r=\frac{10}{3}$ Pa.

98. $r=4T/P=\frac{7}{100}$ m.

99. $P=4T/r=\frac{7}{2}$ Pa.

100. $r=4T/P=\frac{9}{100}$ m.

101. $P=4T/r=\frac{18}{5}$ Pa.

102. $r=4T/P=\frac{11}{100}$ m.

103. $p=fq/(q-f)=9$ cm.

104. $q=fp/(p-f)=6$ cm.

105. $f=pq/(p+q)=\frac{77}{18}$ cm.

106. $p=fq/(q-f)=12$ cm.

107. $q=fp/(p-f)=9$ cm.

108. $f=pq/(p+q)=\frac{35}{6}$ cm.

109. $p=fq/(q-f)=15$ cm.

110. $q=fp/(p-f)=12$ cm.

111. $f=pq/(p+q)=\frac{221}{30}$ cm.

112. $p=fq/(q-f)=18$ cm.

113. $q=fp/(p-f)=15$ cm.

114. $f=pq/(p+q)=\frac{80}{9}$ cm.

115. $1/14+1/21=5/42$, waktu $42/5$ jam.

116. $1/9+1/12+1/18=1/4$, waktu 4 jam.

117. $1/7-1/21-1/28-1/42=1/28$, waktu 28 jam.

118. $1/a-1/b=(b-a)/(ab)$, waktu $ab/(b-a)$ hanya jika $b>a>0$. Jika sama laju nol, jika $b<a$ laju negatif.

119. Aljabar $20,20,40$; tidak ada segitiga berluas positif karena 20+20=40.

120. $(4x-3)(2x+5)$.

121. $(4-1)/(8-2)=1/2$.

122. $(x+4)(x+2)/(x-1)$; $x\ne1,4,-2$.

123. 0 pada $x\ne-6,-5,2$.

124. $5=-6m+3$; $m=-1/3$, denominator $-5/3$, sah.

125. Tidak ada karena $1/q=0$.

126. $q=fp/(p-f)=-8$ cm, di luar domain positif model ini.

127. Tidak, $3+k=8+k$ kontradiksi.

128. Laju B nol. Tidak sesuai pekerja tambahan yang menyumbang laju positif.

## 12. Evaluasi penguasaan (15 soal)

Kerjakan sebelum membaca kunci; catat domain dan tunjukkan langkah.

1. Ubah pecahan $4/13$ menjadi $2/5$ dengan penambahan sama.

2. Cari $x$ real nonnol dengan $x+4/x=4$.

3. Jika $x+2/x=0$, berapa solusi real?

4. Pekerja 7 dan 14 jam. Hitung waktu gabungan.

5. Tangki inlet 3 jam, outlet 4 jam. Waktu pengisian?

6. Tangki inlet 8 jam, outlet 6 jam. Waktu pengisian?

7. Pekerja A 6 jam lebih lambat dari B, bersama 9/4 jam. Cari waktu.

8. Inlet 6 jam, dua outlet 12 dan 18 jam. Waktu?

9. Lebar 3/8 panjang, keliling 44 m. Dimensi?

10. Sisi $x,x+2,2x+2$ berkeliling 44. Adakah segitiga?

11. Gelembung $T=0.05$ N/m, radius 0.04 m. Cari beda tekanan.

12. Lensa ideal $p=20,q=30$ cm. Cari $f$.

13. Lensa ideal $p=24,f=8$ cm; cari $q$.

14. Dua integer berurutan, setengah yang kecil ditambah yang besar 19.

15. Apakah laju gabungan selalu jumlah dua laju mandiri di dunia nyata?

## 13. Pembahasan evaluasi (buka sesudah selesai)

1. $5(4+k)=2(13+k)$, $3k=6$, $k=2$; cek $6/15=2/5$.

2. $(x-2)^2=0$, $x=2$.

3. $x^2=-2$, kosong.

4. $1/7+1/14=3/14$, waktu $14/3$ jam.

5. $1/3-1/4=1/12$, waktu 12 jam.

6. Laju negatif, tidak dapat terisi.

7. $1/x+1/(x+6)=4/9$, hasil $4x^2+6x-54=0$; akar 3 dan $-9/2$, hanya 3 fisik. B 3, A 9 jam.

8. $1/6-1/12-1/18=1/36$, waktu 36 jam.

9. $l=16$, lebar 6 m.

10. $4x+4=44$, $x=10$, sisi 10,12,22; degenerat, tidak.

11. $4(0.05)/0.04=5$ Pa.

12. $f=600/50=12$ cm.

13. $q=192/16=12$ cm.

14. $n/2+n+1=19$, $n=12$, berikutnya 13.

15. Tidak; perlu asumsi laju tetap, tidak saling menghalangi, pekerjaan dapat dibagi atau aliran independen.

## 14. Remediasi dan arah berikutnya

Target 13 benar dari 15 dan semua soal tentang laju negatif, model degenerat dan asumsi (6,10,15) benar. Jangan hanya menulis nilai; jelaskan mengapa cocok dalam konteks. Ulangi §4–6 untuk laju, §7 untuk kelayakan bangun dan §8 untuk formula. Berikutnya E8 untuk evaluasi kumulatif Bab 8.
