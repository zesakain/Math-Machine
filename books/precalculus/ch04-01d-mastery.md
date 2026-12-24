# Bab PC 4.1 D — Evaluasi integratif polinomial dan akar

Evaluasi ini menyatukan tiga bagian pokok PC 4: struktur polinomial, bentuk kuadrat, pembagian dan akar, perilaku ujung, serta interpolasi.

Tujuan kita bukan hanya menghitung nilai. Kita akan menguji apakah derajat dan akar memberi informasi yang benar, kapan bentuk grafik dapat diketahui tanpa turunan, dan bagaimana membuktikan interpolasi cocok dengan data.

## 1. Panduan mengerjakan

Sebanyak 24 soal utama bernilai maksimal empat poin per soal. Beri satu poin untuk mengenali struktur yang relevan, satu untuk syarat atau strategi, satu untuk proses perhitungan atau bukti, satu untuk simpulan. Target dasar 77/96 dengan remediasi kesalahan penting. Empat tantangan tambahan tidak menentukan nilai dasar.

Jangan gunakan faktor, bentuk akar, maksimum, atau derajat yang belum dibuktikan. Pada soal interpolasi, selalu nyatakan batas derajat jika mengklaim keunikan.

## 2. Soal 1–6 — Struktur dan fungsi kuadrat

1. Sebutkan derajat dan koefisien terdepan $P(x)=7x^5-3x^2+2$. Apakah rumus $(x^2+1)^2-x^4$ merupakan polinomial derajat empat? Jelaskan.
2. Tentukan derajat dan koefisien terdepan $(3x^4-2x+1)(-2x^3+x^2+5)$. Tidak perlu mengembangkan seluruhnya.
3. Untuk $P(x)=2x^3+x-5$ dan $Q(x)=-2x^3+4x^2+1$, tentukan derajat $P+Q$. Mengapa aturan derajat penjumlahan berbeda dari aturan perkalian?
4. Ubah $f(x)=-3x^2+12x-7$ ke bentuk vertex. Tentukan sumbu simetri, nilai ekstrem dan citra pada seluruh real.
5. Tentukan domain dan citra fungsi $f(x)=2(x-3)^2+1$ bila domain dibatasi menjadi $[1,6]$. Jelaskan mengapa range bukan sekadar $[1,\infty)$.
6. Untuk parameter real $k$, tentukan kondisi banyak akar real berbeda dari $3x^2-2x+k=0$.

## 3. Soal 7–12 — Pembagian, akar dan multiplikitas

7. Bagilah $P(x)=2x^4-3x^3+5x-4$ oleh $x-2$. Tuliskan hasil bagi dan sisa. Verifikasi dengan teorema sisa.
8. Bagilah $x^4+2x^3+3x^2+4x+5$ oleh $x^2+1$. Tunjukkan bentuk $P=DQ+R$ dan syarat derajat sisa.
9. Cari parameter $a$ sehingga $x-3$ membagi $P(x)=2x^3+ax^2-5x+6$ tanpa sisa.
10. Buktikan bahwa jika polinomial taknol berderajat 3 mempunyai akar real berbeda, jumlah akar berbeda tidak melebihi 3. Jelaskan di mana teorema faktor digunakan.
11. Untuk $P(x)=-(x+2)^3(x-1)^2(x-4)$, tentukan derajat, koefisien terdepan, akar dan multiplikitas masing-masing. Tentukan tanda pada selang-selang yang dibentuk oleh akar.
12. Buktikan bahwa akar dengan multiplikitas ganjil mengubah tanda lokal polinomial, sedangkan akar dengan multiplikitas genap tidak, pada kasus faktor sisa bernilai taknol di akar.

## 4. Soal 13–18 — Pertumbuhan dan bentuk ujung

13. Untuk $P(x)=4x^6-100x^4+3$, jelaskan arah perilaku ketika $x$ menjadi positif sangat besar serta negatif sangat besar. Beri batas sederhana yang menjamin tanda positif.
14. Untuk $Q(x)=-2x^5+9x^2-1$, tentukan arah setiap ujung tanpa memakai turunan. Gunakan dominasi suku tertinggi.
15. Buktikan bahwa nonkonstan polinomial berderajat genap dengan koefisien terdepan positif tidak terbatas di atas. Apakah pembuktian bahwa nilai minimum benar-benar tercapai memerlukan argumen tambahan? Jelaskan.
16. Beri polinomial berderajat empat yang tidak mempunyai akar real, dan polinomial berderajat lima yang mempunyai tepat satu akar real berbeda. Buktikan kedua klaim.
17. Jika fungsi $P(x)=(x-1)^2$ dan $Q(x)=x^2-2x+1$ mempunyai domain/kodomain real yang sama, apakah keduanya polinomial berbeda? Bandingkan dengan polinomial $R(x)=x-1$ yang didefinisikan hanya pada $x=2$.
18. Jelaskan mengapa citra, akar dan perilaku ujung saja tidak menentukan seluruh grafik polinomial. Beri dua polinomial berbeda dengan derajat sama, himpunan akar sama, dan arah ujung sama.

## 5. Soal 19–24 — Interpolasi dan beda berhingga

19. Tentukan interpolan polinomial berderajat paling tinggi dua yang melalui $(0,1)$, $(1,4)$ dan $(3,16)$, lalu verifikasi tiga titik.
20. Untuk tiga masukan berbeda $a,b,c$, tuliskan bentuk basis Lagrange yang bernilai 1 pada $b$ dan 0 pada $a,c$. Buktikan nilai pada ketiga titik.
21. Jelaskan mengapa dua polinomial berderajat paling tinggi dua yang sama pada tiga masukan berbeda harus identik.
22. Data pada $x=0,1,2,3$ adalah $2,5,10,17$. Hitung beda pertama dan kedua. Tentukan polinomial kuadrat yang cocok pada data, lalu hitung nilai yang diprediksi pada $x=4$.
23. Untuk $P(x)=3x^3-2x+1$, hitung beda maju $\Delta P(x)=P(x+1)-P(x)$, lalu beda kedua dan ketiga. Jelaskan pola hubungan derajat.
24. Misalkan polinomial $p$ cocok dengan data $(1,2),(4,8),(7,14)$ dan berderajat paling tinggi dua. Apakah mungkin satu polinomial berderajat lebih tinggi cocok dengan tiga data tetapi berbeda di $x=3$? Beri konstruksi dan jelaskan implikasi ekstrapolasi.

## 6. Empat tantangan tambahan

25. Buktikan hasil bagi dan sisa pembagian polinomial unik: jika $P=DQ_1+R_1=DQ_2+R_2$ dengan D taknol dan setiap sisa nol atau berderajat lebih rendah daripada D, tunjukkan $Q_1=Q_2$, $R_1=R_2$.
26. Andaikan $P$ memiliki akar $a$ dengan multiplikitas tepat $m$, serta $Q$ juga mempunyai akar $a$ dengan multiplikitas tepat $n$. Buktikan bahwa $PQ$ memiliki akar $a$ dengan multiplikitas $m+n$. Sebutkan apa yang terjadi bila $P$ atau $Q$ merupakan polinomial nol.
27. Beri polinomial berderajat tepat enam yang memiliki tiga akar real berbeda dengan multiplikitas 1, 2 dan 3, dan koefisien terdepan $-5$. Tentukan salah satu pilihan yang memenuhi semua syarat serta arah ujung.
28. Buktikan bahwa jika $P$ berderajat $n\ge1$ dan $h\ne0$ real, maka $\Delta_hP(x)=P(x+h)-P(x)$ adalah polinomial berderajat $n-1$ dengan koefisien terdepan $nha_n$, bila $a_n$ koefisien terdepan P. Apa akibatnya setelah $n+1$ beda berulang?

## 7. Pembahasan soal 1–6

1. Derajat 5, koefisien terdepan 7. Bentuk lainnya mengembang menjadi $x^4+2x^2+1-x^4=2x^2+1$, yaitu derajat 2. Derajat ditentukan oleh representasi setelah suku sejenis digabungkan, bukan bentuk luar rumus.
2. Suku terdepan unik adalah $(3x^4)(-2x^3)=-6x^7$, karena semua hasil kali lain mempunyai derajat lebih kecil. Maka derajat 7 dan koefisien terdepan $-6$.
3. Suku kubik saling membatalkan, sehingga $P+Q=4x^2+x-4$ berderajat 2. Pada penjumlahan koefisien terdepan dapat saling menghapus. Pada perkalian polinomial taknol, hasil kali kedua suku terdepan taknol dan tidak ada suku lain berderajat sama yang dapat membatalkannya.
4. $-3(x^2-4x)-7=-3[(x-2)^2-4]-7=-3(x-2)^2+5$. Sumbu $x=2$, maksimum 5 tercapai pada 2. Citra $(-\infty,5]$, karena untuk setiap $y\le5$ tersedia $x=2+\sqrt{(5-y)/3}$.
5. Domain ditetapkan $[1,6]$. Jarak masukan dari 3 berada di $[0,3]$; kuadratnya berada di $[0,9]$. Maka citra $[1,19]$, minimum di 3, maksimum di 6. Setiap hasil di selang itu tercapai dengan $x=3+\sqrt{(y-1)/2}$ yang berada di $[3,6]$.
6. Diskriminan $(-2)^2-4(3)k=4-12k$. Bila $k<1/3$ ada dua akar real berbeda, bila $k=1/3$ ada satu akar real ganda, bila $k>1/3$ tidak ada akar real.

## 8. Pembahasan soal 7–12

7. Gunakan pembagian atau Horner dengan koefisien $(2,-3,0,5,-4)$ dan akar pembagi 2. Hasil berikut:

```math
P(x)=(x-2)(2x^3+x^2+2x+9)+14.
```

Sisa teorema adalah $P(2)=2(16)-3(8)+5(2)-4=14$, konsisten.
8. Ambil hasil bagi $Q=x^2+2x+2$. Perkaliannya dengan $x^2+1$ menghasilkan $x^4+2x^3+3x^2+2x+2$. Kurangkan dari P; sisa $R=2x+3$, dengan derajat 1 lebih kecil daripada derajat pembagi 2. Jadi $P=(x^2+1)(x^2+2x+2)+(2x+3)$.
9. Teorema faktor meminta $P(3)=0$. Nilainya $54+9a-15+6=9a+45$. Maka $a=-5$; substitusi kembali memberi nol, sehingga pembagian tanpa sisa sah.
10. Misalkan ada empat akar berbeda. Dari akar pertama, teorema faktor memberi $P=(x-a_1)Q_1$ dengan derajat $Q_1=2$. Setiap akar lain memaksa $Q_1$ nol pada titiknya, sebab $x-a_1\ne0$ di sana. Ulangi: akar kedua memberi faktor tambahan, menyisakan derajat 1; akar ketiga menyisakan konstanta taknol. Akar keempat akan memaksa konstanta itu nol, kontradiksi.
11. Derajat $3+2+1=6$, koefisien terdepan $-1$. Akar $-2$ (3), $1$ (2), $4$ (1). Pada $x>4$, semua faktor positif dan tanda awal negatif. Menyeberang 4 (ganjil) tanda menjadi positif; menyeberang 1 (genap) tetap positif; menyeberang $-2$ (ganjil) menjadi negatif. Jadi tanda negatif pada $(-\infty,-2)$, positif pada $(-2,1)$ serta $(1,4)$, negatif pada $(4,\infty)$, nol di tiga akar.
12. Tulis $P(x)=(x-a)^mR(x)$ dengan $R(a)\ne0$. Karena polinomial dapat dipertahankan tandanya dekat a melalui estimasi langsung (atau kontinuitas polinomial setelah dibuktikan), ada selang kecil tempat $R$ tidak berganti tanda. Faktor $(x-a)^m$ berganti tanda di a bila m ganjil dan mempertahankan tanda positif di kedua sisi bila m genap. Karena tanda faktor sisa tetap, tanda P mengikuti perilaku ini. Di titik a sendiri hasil nol.

## 9. Pembahasan soal 13–18

13. Suku terdepan $4x^6$ positif pada kedua ujung. Untuk $|x|\ge6$, kita dapat memfaktorkan $4x^6-100x^4=x^4(4x^2-100)\ge44x^4>0$. Tambahan 3 tetap positif. Besarnya tumbuh tanpa batas ketika $|x|$ makin besar; kedua ujung menuju positif tak hingga.
14. Untuk $|x|\ge3$,
 
```math
|-2x^5|=2|x|^5,\qquad |9x^2-1|\le9|x|^2+1.
```

Suku pertama melebihi jumlah batas kedua suku lebih rendah untuk $|x|\ge3$. Maka tanda Q sama dengan tanda $-2x^5$: negatif pada ujung kanan, positif pada ujung kiri. Rasio batas suku lebih rendah terhadap $|x|^5$ juga mengecil, sehingga besar nilai tumbuh tak terbatas.
15. Jika $n$ genap dan $a_n>0$, dominasi suku terdepan memungkinkan memilih $|x|$ cukup besar sehingga $P(x)\ge(a_n/2)|x|^n$. Karena ruas kanan tak terbatas, polinomial tak terbatas di atas. Perilaku ujung juga memungkinkan membatasi pencarian minimum ke sebuah selang tertutup dan terbatas, tetapi keberadaan nilai minimum pada selang itu membutuhkan teorema ekstrem atau argumen kelengkapan/kontinuitas. Kita belum membuktikan teorema tersebut di PC 4.
16. Contoh derajat empat $x^4+1>0$ pada seluruh real, tidak mempunyai akar. Contoh derajat lima $(x-2)^5$ mempunyai akar real berbeda hanya 2, karena pangkat ganjil bilangan real nol tepat ketika dasarnya nol.
17. P dan Q merupakan dua rumus untuk fungsi polinomial yang sama pada real melalui ekspansi. R berbeda sebagai pemetaan bertipe dari keduanya karena domain berbeda; R pada domain singleton hanya memuat satu pasangan, $(2,1)$. Restriksi polinomial P ke domain tersebut juga memberi pasangan sama, tetapi kesamaan pada satu titik tidak mengidentifikasi rumus polinomial global.
18. Contoh $P(x)=(x-1)^2$ dan $Q(x)=2(x-1)^2$. Keduanya derajat dua, akar hanya 1, kedua ujung menuju positif tak hingga. Namun $P(0)=1$ dan $Q(0)=2$, sehingga grafik berbeda.

## 10. Pembahasan soal 19–24

19. Gunakan bentuk $p(x)=Ax^2+Bx+C$. Titik nol memberi $C=1$; pada 1, $A+B=3$; pada 3, $9A+3B=15$. Kurangkan tiga kali persamaan pertama dari persamaan kedua: $6A=6$, jadi A=1 dan B=2. Maka $p(x)=x^2+2x+1$. Verifikasi nilai 1,4,16 pada tiga masukan. Derajat tidak melebihi dua, sehingga keunikan mengikuti teorema akar.
20. Basis yang dimaksud
     
```math
L_b(x)=\frac{(x-a)(x-c)}{(b-a)(b-c)}.
```

Penyebut taknol karena titik berbeda. Pada a dan c pembilang nol. Pada b pembilang sama dengan penyebut, sehingga nilainya 1.
21. Jika P dan Q sama pada tiga titik, selisih $P-Q$ memiliki tiga akar berbeda dan derajat paling tinggi dua, kecuali polinomial nol. Teorema akar melarang tiga akar pada polinomial taknol berderajat paling tinggi dua. Jadi $P-Q=0$ sebagai polinomial, sehingga identik.
22. Beda pertama $3,5,7$; beda kedua $2,2$. Polinomial $p(x)=x^2+2x+2$ memberi pada 0 hasil 2, pada 1 hasil 5, pada 2 hasil 10, pada 3 hasil 17. Derajat dua dan cocok semua data. Prediksi pada 4 adalah $16+8+2=26$.
23. Kembangkan:
     
```math
\Delta P(x)=3[(x+1)^3-x^3]-2=9x^2+9x+1.
```

Beda kedua adalah $9[(x+1)^2-x^2]+9=18x+18$. Beda ketiga adalah 18. Beda berikutnya nol. Derajat turun satu di setiap beda sampai konstanta.
24. Interpolan berderajat paling tinggi dua ialah $p(x)=2x$. Bentuk $q(x)=2x+K(x-1)(x-4)(x-7)$ dengan $K\ne0$ adalah polinomial derajat tiga dan cocok pada tiga data. Pada 3, faktor tambahan $K(2)(-1)(-4)=8K$. Jadi nilai pada 3 dapat dirubah tanpa mengubah data. Pemilihan batas derajat atau asumsi model tambahan sangat menentukan evaluasi di antara dan di luar data.

## 11. Pembahasan tantangan

25. Kurangkan kedua representasi untuk mendapatkan $D(Q_1-Q_2)=R_2-R_1$. Jika $Q_1-Q_2\ne0$, derajat ruas kiri setidaknya derajat D karena polinomial taknol hasil kali mempunyai jumlah derajat. Ruas kanan nol atau berderajat kurang dari D. Kedua kondisi tidak mungkin serentak. Maka $Q_1=Q_2$, dan substitusi memberi $R_1=R_2$. Bukti juga mencakup pembagi konstanta nonnol: sisanya harus nol.
26. Tulis $P=(x-a)^mR$ dan $Q=(x-a)^nS$, dengan $R(a),S(a)\ne0$. Maka $PQ=(x-a)^{m+n}RS$. Nilai faktor akhir di a adalah $R(a)S(a)\ne0$. Jadi tidak ada lagi faktor $x-a$ pada RS; multiplikitas tepat $m+n$. Jika salah satu polinomial nol, hasil kalinya nol, yang tidak mempunyai multiplikitas akar hingga tertentu; setiap pangkat $(x-a)$ dapat membagi polinomial nol.
27. Contoh $P(x)=-5(x+1)(x-2)^2(x-3)^3$. Derajat $1+2+3=6$, koefisien terdepan $-5$. Akar real berbeda $-1,2,3$ dengan multiplikitas yang diminta. Karena derajat genap dan koefisien terdepan negatif, kedua ujung menuju negatif tak hingga.
28. Untuk suku terdepan, rumus binomial memberi $(x+h)^n-x^n=nhx^{n-1}$ ditambah suku-suku berderajat paling tinggi $n-2$. Untuk suku awal berderajat kurang dari n, beda berhingga menghapus suku dengan derajat yang sama dan hanya menyisakan derajat paling tinggi $n-2$. Jadi koefisien terdepan beda adalah $nha_n\ne0$. Setiap aplikasi berikutnya menurunkan derajat satu sampai konstanta setelah n beda, dan beda ke-$n+1$ adalah polinomial nol.

## 12. Remediasi dan sumber

Perbaiki soal 1–6 bila masih menilai derajat dari bentuk rumus yang belum direduksi. Ulangi 7–12 jika pembagian, sisa dan multiplikitas masih bercampur. Soal 13–18 membiasakan analisis perilaku ujung tanpa berpura-pura memperoleh seluruh bentuk grafik. Soal 19–24 membedakan kecocokan model pada data dari keunikan matematis.

Kredit: R1 Serge Lang, *Basic Mathematics*, §§13.2–13.3 hlm. 318–333; R4 Michael Spivak, *Calculus*, edisi keempat, Ch3 hlm. 42–43, problem 6–7 hlm. 49–50 dan Ch4 hlm. 60–65; R2 Ellis–Burzynski §§8.10 hlm. 618–628, §§10.2–10.8 hlm. 730–787; R7 Courant–Robbins/Stewart, VI §§2–3 hlm. 289–310 dan Appendix hlm. 525–526.

Soal dan pembahasan dibuat orisinal untuk Math-Machine. Fundamental theorem of algebra, teorema ekstrem dan perhitungan turunan tidak dianggap terbukti di evaluasi ini; sifat yang memerlukan hasil tersebut ditempatkan pada bab yang sesuai.

Setelah menguasai PC 4, lanjutkan ke PC 5, fungsi rasional. Penyebut yang dapat menjadi nol akan mengubah domain dan perilaku fungsi.

[Kembali ke peta Precalculus](README.md).
