# Bab 4.1 A — Rangkaian penjumlah, pembawa dan pembanding

Prasyarat: representasi komplemen dua, operasi modulo $2^N$, dan MUX dari bab sebelumnya. Tujuan kita bukan mengulang aritmetika biner, melainkan membangun rangkaian yang mengerjakannya.

## TCA04.01 — Half-adder dan full-adder sebagai rangkaian

Penjumlah satu kolom harus menghasilkan dua informasi: bit hasil pada posisi sekarang dan bit carry yang dikirim ke posisi dengan bobot dua kali lipat. *Carry* berarti bawaan atau pembawa.

**Half-adder** menerima dua bit $a,b$. Ia memenuhi persamaan bilangan bulat $a+b=s+2c$:

| a | b | c | s |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

Dari tabel itu, $s=a\oplus b$ dan $c=a\land b$. Jadi rangkaiannya satu XOR dan satu AND. Keduanya berjalan paralel. Nama half (setengah) karena belum menerima carry dari kolom sebelumnya.

**Full-adder** menerima $a,b,c_{\rm in}$. Hasilnya $s,c_{\rm out}$ dengan:

```math
a+b+c_{\rm in}=s+2c_{\rm out}.
```

Gunakan dua half-adder. HA pertama menjumlahkan a dan b, menghasilkan $p=a\oplus b$, $g=ab$. HA kedua menjumlahkan p dan carry masuk, menghasilkan $s=p\oplus c_{\rm in}$ dan $h=p c_{\rm in}$.

```math
c_{\rm out}=g\lor h.
```

Mengapa OR, bukan adder ketiga? $g=1$ menyiratkan a=b=1, maka $p=0$, sehingga $h=0$. Jadi g dan h tidak pernah keduanya 1 pada keadaan stabil. Dalam bilangan bulat $g+h$ sama dengan OR-nya.

Bukti matematika: $a+b=p+2g$ dan $p+c_{\rm in}=s+2h$. Substitusi memberi $a+b+c_{\rm in}=s+2(g+h)$. Karena g,h eksklusif, persamaan kontrak terpenuhi.

| a | b | cin | cout | s |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

Carry juga adalah fungsi majority dari tiga input. Identitas alternatif $c_{\rm out}=ab\lor ac_{\rm in}\lor bc_{\rm in}$. Kedua implementasi memenuhi fungsi sama; satu bentuk mungkin lebih sesuai dengan sel fisik tertentu karena jumlah gerbang, fan-out, dan timing.

Rangkaian ini belum menerima satu bilangan tiga bit! Ketiga bit mewakili tiga kontribusi pada bobot posisi yang sama, bukan angka biner dengan bobot 4,2,1.

## TCA04.02 — Ripple-carry dan waktu tunda

*Ripple* adalah riak yang bergerak berpindah. Ripple-carry adder merangkai full-adder dari posisi 0 (LSB) hingga posisi $N-1$ (MSB).

Setiap posisi:

```math
\begin{aligned}
a_i+b_i+c_i&=s_i+2c_{i+1},\\
c_0&=C_{\rm in}.
\end{aligned}
```

Kalikan persamaan posisi i dengan $2^i$ lalu jumlahkan. Semua carry di tengah muncul sekali di kedua sisi dan saling meniadakan.

```math
A+B+C_{\rm in}=S+2^N c_N.
```

Ini membuktikan hasil N bit adalah penjumlahan modulo $2^N$, sedangkan $c_N$ adalah carry keluar unsigned. Tidak ada kebutuhan mesin signed khusus untuk bit hasil; interpretasi dan flag berbeda.

Contoh 5 bit: $A=10111_2=23$, $B=01101_2=13$, $c_0=0$.

| i | ai | bi | ci | si | c(i+1) |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 0 | 1 | 0 | 1 |
| 2 | 1 | 1 | 1 | 1 | 1 |
| 3 | 0 | 1 | 1 | 0 | 1 |
| 4 | 1 | 0 | 1 | 0 | 1 |

S=00100 (4), carry 1. Pemeriksaan $23+13=36=32+4$. Untuk interpretasi signed 5 bit, A=-9, B=13, hasil 4, tidak overflow.

Jika $c_0$ selalu nol, posisi 0 dapat memakai half-adder. Jika perlu menerima carry-in untuk menyambung beberapa blok, posisi itu tetap full-adder.

Incrementer adalah rangkaian penambah 1. Untuk N bit:

```math
c_0=1,\quad s_i=a_i\oplus c_i,\quad
c_{i+1}=a_i c_i.
```

Karena carry hanya lewat posisi yang berisi 1, incrementer dapat dibangun dengan jaringan AND/XOR, bukan selalu full-adder umum.

### Waktu tunda

Asumsikan p dan g semua siap pada $t_0$, jalur carry-in ke carry-out tiap posisi memerlukan waktu maksimum $d_c$, dan sum setelah carry masuk memerlukan $d_s$. C0 siap no later than $t_0$.

```math
t(S_{N-1})\le t_0+(N-1)d_c+d_s,\qquad
t(c_N)\le t_0+Nd_c.
```

Contoh $N=16$, $t_0=2$ ns, $d_c=1$ ns, $d_s=2$ ns, maka high sum 19 ns, carry-out 18 ns. Batas seluruh hasil 19 ns. Perhitungan contoh bukan spesifikasi perangkat tertentu.

Pola A=semua 1, B=0 selain bit0=1, membuat carry menyebar dari kolom paling rendah hingga paling tinggi. Perambatan panjang tersebut bukan sekadar akibat gambar, tetapi ada vektor masukan yang membutuhkannya. Dengan biaya delay lokal konstan positif, pertumbuhan waktu terburuk linear terhadap N. Jumlah rangkaian juga $\Theta(N)$.

## TCA04.03 — Carry lookahead dan prefix

*Lookahead* berarti melihat ke depan. Kita dapat menghitung carry suatu blok tanpa menunggu tiap sum. Definisikan:

```math
g_i=a_i b_i,\qquad p_i=a_i\oplus b_i,\qquad
c_{i+1}=g_i\lor(p_i c_i).
```

$g_i$ disebut generate (menghasilkan carry), $p_i$ propagate (meneruskan). Jika kedua operand 0, carry masuk dibunuh; jika satu operand 1, carry diteruskan; jika keduanya 1, carry keluar pasti 1. Definisi alternatif $p_i=a_i\lor b_i$ juga memberi rumus carry benar karena g=1 saat perbedaan definisi muncul, tetapi tidak boleh dipakai menggantikan XOR dalam rumus sum.

Untuk dua blok bersebelahan L (lebih rendah) dan H (lebih tinggi):

```math
\begin{aligned}
G_{HL}&=G_H\lor(P_H G_L),\\
P_{HL}&=P_H P_L.
\end{aligned}
```

Pembuktiannya dengan komposisi fungsi $c\mapsto G\lor Pc$. Pertama keluar blok L, lalu masuk H. Hasilnya $G_H\lor P_H(G_L\lor P_L c)$, yang terurai tepat ke rumus tadi.

Operasi pasangan $(G,P)$ asosiatif: kedua cara mengelompokkan tiga blok menghasilkan

```math
G_3\lor P_3G_2\lor P_3P_2G_1,\qquad P_3P_2P_1.
```

Urutan penting, tidak komutatif. Contoh pasangan generate $(1,0)$ berdampingan dengan kill $(0,0)$: jika kill di posisi tinggi, carry keluar 0; jika generate tinggi, carry keluar 1.

Panjang empat bit, carry tertinggi langsung:

```math
\begin{aligned}
c_4={}&g_3\lor p_3g_2\lor p_3p_2g_1\\
 &\lor p_3p_2p_1g_0\lor p_3p_2p_1p_0c_0 .
\end{aligned}
```

Mengembangkan semua suku untuk setiap posisi dapat menjadi mahal. Struktur pohon menghitung pasangan blok kemudian membagikan carry ke anak-anak.

```text
          [3:0]
         /     \
      [3:2]   [1:0]
       / \     / \
      3   2   1   0
```

Langkah naik: hitung G,P untuk blok kecil, lalu blok besar. Langkah turun: jika carry masuk suatu blok diketahui, kirim carry sama ke anak rendah; hitung carry masuk anak tinggi dari pasangan anak rendah. Setiap anak dapat dipecah lagi. Untuk N berupa pangkat dua, $N-1$ penggabung GP pada pohon naik, paling banyak $N-1$ penggabung carry pada pohon turun. Kedalaman kedua fase masing-masing $\log_2N$ pada model delay lokal seragam; sum final satu XOR tambahan.

**Prefix** berarti awalan: untuk setiap posisi i, kita membutuhkan ringkasan blok bit 0 hingga i agar carry berikutnya diketahui. Sebuah jaringan prefix dapat pula dibuat dengan level stride 1,2,4,...; pada level j setiap posisi menggabungkan ringkasan saat ini dengan ringkasan yang berakhir $2^j$ posisi sebelumnya, jika ada. Gunakan array dari level lama; jangan menulis hasil baru ke tempat lama lalu menganggap semuanya paralel. Induksi menunjukkan setelah level j, ringkasan mencakup sampai $2^{j+1}$ posisi terakhir. Akhirnya tiap posisi punya prefix penuh.

Pohon naik-turun dan jaringan semua-prefix memiliki trade-off berbeda dalam jumlah sel, panjang kawat, fan-out, dan kedalaman. Jaringan stride padat memiliki $O(N\log N)$ penggabung, sementara pohon naik-turun $O(N)$ dalam model ini. Jangan menyatakan satu sebagai selalu paling cepat di silikon tanpa implementasi.

Contoh $A=1011$, $B=0101$, $c_0=0$. Dari bit0 ke bit3:

- $g=(1,0,0,0)$.
- $p=(0,1,1,1)$.
- Semua carry c1,c2,c3,c4=1.
- Sum low-to-high: $(0,0,0,0)$, carry keluar 1.

Ini menghasilkan 16 dari 11+5. Prefix blok tinggi meneruskan generate posisi 0, bukan menunggu hasil sum tiga bit sebelumnya.

### Carry-select

*Carry-select* menghitung dua hasil suatu blok tinggi lebih dahulu: satu dengan carry-in 0 dan satu dengan 1. Ketika carry sebenarnya datang dari blok rendah, pilih hasil yang sesuai memakai MUX.

Untuk N=16, dua blok delapan bit; tiga adder delapan bit (satu blok rendah dan dua blok tinggi), plus MUX tinggi dan carry-out. Dibanding ripple 16 bit, kerja blok tinggi berlangsung bersamaan, tetapi biaya duplikasi dan beban select bertambah. Model kasar latency adder 8 bit + MUX, bukan dua kali adder 8 bit. Optimalisasi recursive/block-size dan timing nyata berbeda dari kesimpulan asimtotik.

## TCA04.04 — Adder/subtractor, pemilihan operasi dan flag

Satu rangkaian dapat dipakai menambah atau mengurangkan. Port kontrol $m$ (mode) memilih:

```math
b'_i=b_i\oplus m,\quad c_0=m.
```

Jika m=0, b'=b dan c0=0. Jika m=1, setiap b dibalik dan c0=1. Hasilnya $A+\neg B+1\equiv A-B\pmod{2^N}$.

Untuk unsigned subtraction, carry keluar 1 berarti tidak meminjam (no borrow), 0 berarti borrow. Alasannya nilai total yang dijumlahkan ialah $A+(2^N-1-B)+1=2^N+A-B$. Jika $A\ge B$, total sekurangnya $2^N$; jika lebih kecil, total di bawahnya. Definisi flag antar-ISA tidak seragam: sebagian memakai C=no-borrow, sebagian memakai borrow. Kontrak harus eksplisit.

**Flag** adalah bit penanda kondisi hasil. Gunakan model umum:

- Z, zero: seluruh bit hasil nol.
- Nf, negative: bit tanda hasil, bukan tanda hasil matematis apabila overflow.
- C: carry out dari adder ini.
- V: signed overflow.

Dalam adder dengan operand yang benar-benar masuk ($A,B'$), overflow signed:

```math
V=c_{N-1}\oplus c_N.
```

Bukti pada posisi tanda: jika dua tanda input berbeda, p=1,g=0, maka carry keluar sama dengan carry masuk, V=0. Jika kedua tanda 0, carry keluar 0, sum tanda sama dengan carry masuk; V=1 tepat jika sum tanda 1. Jika kedua tanda 1, carry keluar 1, sum tanda sama carry masuk; V=1 tepat jika sum tanda 0. Kondisi dua input tanda sama menghasilkan tanda berlawanan adalah overflow untuk penambahan signed (termasuk carry-in 0 atau 1). Dengan B' sebagai operand internal dan c0=m, rumus tetap sah untuk subtraction; pada operand asli:

```math
V_{\rm sub}=(a_{N-1}\oplus b_{N-1})
            \land(a_{N-1}\oplus s_{N-1}).
```

Contoh N=4, 7+1: 0111+0001=1000. Carry keluar 0, V=1. Hasil bit -8, bukan jumlah signed matematis 8.

Contoh 15+1 unsigned: 1111+0001=0000, C=1, V=0 karena signed -1+1=0. C dan V berbeda.

Contoh signed -8 minus 1: 1000-0001=0111; no-borrow unsigned 1, V=1. Matematis -9 tak dapat ditampung dalam rentang -8 hingga 7.

Contoh 3 minus 6: 0011-0110=1101; C=0, V=0. Borrow ada, signed hasil -3 valid.

Jika menyediakan flag bagi operasi selain aritmetika, kontrak harus mendefinisikan: nol, nilai khusus, atau tak berlaku. Jangan membiarkan flag sisa unit aritmetika disalahanggap bermakna pada AND.

## TCA04.05 — Shifter, comparator dan zero detection

*Shifter* adalah rangkaian penggeser. Pergeseran dengan jarak tetap adalah koneksi ulang bit ke posisi lain dan pengisian bit yang terbuka, bukan rangkaian aritmetika wajib.

Misal N=8, logical right shift 3:

```math
y_i=\begin{cases}a_{i+3},&i+3<8,\\0,&i+3\ge8.\end{cases}
```

Dalam arithmetic right shift, bit isian adalah bit tanda asli. Left shift mengisi nol dari arah LSB. Rotate menggunakan indeks modulo N dan tidak membuang bit. Bedakan fungsi-fungsi ini dari register geser yang menyimpan keadaan dan bergeser per siklus.

**Barrel shifter** adalah jaringan kombinasi yang dapat menggeser beberapa posisi sekaligus. Untuk N=8, k tiga bit, buat tahap MUX berturut-turut untuk geser 1,2,4. Tahap j memilih antara input sebelumnya dan versi tergeser $2^j$ posisi menurut bit k_j.

Contoh $x=10110001$, shift kanan logis 5 (101):

- Tahap 1: 01011000.
- Tahap 2: tidak menggeser.
- Tahap 4: 00000101.

Total 5. Arithmetic right menghasilkan 11111101 (signed -79 dibagi 32 dibulatkan ke bawah = -3). Logical result 5. Jika N bukan pangkat dua, ada pola k yang melebihi N-1. Definisikan saturasi ke 0/tanda, modulo, atau illegal; jangan biarkan tak jelas. Untuk N=1 perlu kontrak khusus; nol bit select dapat berarti hanya shift 0.

Untuk N pangkat dua, jaringan satu arah mempunyai paling banyak $N\log_2N$ MUX bit dan kedalaman $\log_2N$ tahap sebelum logika kontrol tambahan. Gerbang bisa disederhanakan pada jalur isian konstan.

**Comparator** membandingkan dua kata. Equality:

```math
EQ=\neg\bigvee_{i=0}^{N-1}(a_i\oplus b_i).
```

Zero detection (deteksi nol) adalah kasus B=0, sehingga $Z=\neg\bigvee_i y_i$. Gunakan pohon OR seimbang lalu inverter (atau sel NOR); kedalaman logaritmik pada model dua-input.

Untuk unsigned less-than, gunakan carry subtraction: $LT_u=\neg C$. Untuk signed less-than:

```math
LT_s=Nf\oplus V.
```

Pembuktian: jika selisih signed representable, V=0 dan bit tanda memang benar. Jika selisih overflow positif, bit tanda hasil terpotong 1 padahal selisih sebenarnya positif; jika overflow negatif, bit tanda terpotong 0 padahal selisih sebenarnya negatif. XOR dengan V memperbaikinya. Equality tetap menggunakan Z karena A−B modulo $2^N$ sama dengan 0 hanya bila pola A dan B sama.

Contoh 4 bit A=0111 (+7), B=1111 (−1). A−B=1000; Nf=1,V=1, maka LT_s=0. Unsigned $7<15$, C=0 sehingga LT_u=1. Menguji tanda hasil saja memberi perbandingan signed salah.

Alternatif comparator tanpa subtractor: telusuri bit dari MSB ke LSB. Pada bit berbeda pertama, unsigned A lebih kecil tepat jika bit A=0 dan B=1. Bentuk jaringan prefix equality dan less-than. Ini dapat berbagi beberapa ide lookahead tetapi bukan adder. Untuk signed, jika tanda berbeda, tanda 1 lebih kecil; bila tanda sama, aturan unsigned pada kata-kata itu cocok.

### Kredit sumber

K29 MIT 6.004 S17 [L04](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c4/c4s1/) slide 25–26; [L08](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c8/c8s1/) slide 7–15, actual annotated text. K30 [Project 2](https://www.nand2tetris.org/project02) dan PDF resmi [Chapter 2, Boolean Arithmetic](https://www.nand2tetris.org/_files/ugd/44046b_89c60703ebfc4bf39acef13bdc050f5d.pdf), §§2.2.1, 2.3–2.4, pp32–39. Tambahan [MIT 6.004 S09 Lab 3](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2009/3c6bca5f331b2a89e120e8ca0b2c48d9_MIT6_004s09_lab03.pdf), bagian aritmetika, comparator dan shifter. Hack tidak mendeteksi overflow pada ALU aslinya; C dan V di sini merupakan rancangan generik dengan kontrak yang dinyatakan. Pembuktian carry, subtraction dan biaya jaringan adalah formulasi asli. Tidak mengklaim perangkat keras tertentu telah dibuat.

## Latihan bertahap

1. HA a=1,b=0: sum, carry?
2. HA a=b=1?
3. FA a=b=cin=1?
4. FA a=0,b=1,cin=1?
5. Mengapa OR dua carry HA sah dalam FA?
6. Tuliskan fungsi carry sebagai majority.
7. FA input 101. Apakah dijumlahkan sebagai angka biner lima?
8. Adder 8 bit dengan carry-in selalu 0. Berapa HA dan FA minimal dalam ripple biasa?
9. Jumlahkan 0101+0011 4 bit. Carry keluar?
10. 1110+0110, N=4, hasil?
11. N=4, A=0110,B=0010, cin=1. Hasil?
12. Increment 1111 lebar4. Hasil dan carry?
13. Increment 0101 lebar4. Hasil?
14. N=8, t0=2, dc=3, ds=1 ns. Bound sum tinggi dan carry?
15. N=32, t0=1, dc=2, ds=3 ns. Bound keseluruhan?
16. Mengapa menjumlah persamaan kolom menghilangkan carry internal?
17. a=1,b=1: nilai g,p XOR?
18. a=0,b=1: g,p?
19. a=b=0: g,p?
20. Blok L=(G,P)=(1,0), H=(0,1). Ringkasan HL?
21. Balik urutan: L=(0,1),H=(1,0). Ringkasan?
22. Blok kill H=(0,0), L=(1,0). Ringkasan?
23. N=16 pohon GP naik. Jumlah penggabung dan level?
24. N=32 jaringan prefix stride. Jumlah level?
25. N=4 m=1,B=0011. B' dan cin?
26. Dalam adder/subtractor N=4, 2−9 unsigned: S,C,borrow?
27. 5−2 N=4: S dan C?
28. −4 + −5, N=4: pola hasil dan V?
29. 6+1 N=4 signed: S,C,V?
30. −8−(−1) N=4 signed: S,V?
31. −1−7 N=4 signed: S,V?
32. 7−(−2) N=4 signed: S,V?
33. Logical right shift 2 pada 10010110, N=8.
34. Arithmetic right shift 2 pada 10010110, N=8.
35. Left shift 3 pada 00110011, N=8.
36. Rotate right 2 pada 00010111, N=8.
37. N=16 barrel shifter, tahap geser dan batas MUX bit?
38. EQ melalui XOR+OR: A=1100,B=1010.
39. Compare 4 bit A=1110,B=0011. LT_unsigned dan LT_signed?
40. Compare 4 bit A=1000,B=0001 dengan subtraction. S,Nf,V,LTsigned?

## Evaluasi mandiri

1. Rancang FA dari dua HA dan OR, buktikan persamaan 1+1+0 dan 1+1+1.
2. Ripple N=5 A=01111,B=00001,C0=0. Tulis urutan carry c1..c5 dan S.
3. Adder 64 bit dengan t0=3, dc=1, ds=2 ns. Bound sum/carry; bandingkan GP pohon dengan 6 level naik, 6 turun, tiap level 2 ns, XOR akhir 2 ns setelah t0.
4. Buktikan komposisi GP asosiatif melalui ekspansi ketiga blok.
5. A=1100,B=0100,c0=0, lebar4. G,P low-to-high dan carry akhir.
6. N=5, 01111−11111. Hitung S,C,V dan interpretasi unsigned/signed.
7. N=5, 10000−00001. Hitung S,C,Nf,V,LTsigned.
8. Shifter 8 bit x=11000101, count=6. Jalur logical right per tahap dan hasil arithmetic right.
9. Buat kontrak shifter N=6 dengan 3 bit k yang saturasi; tentukan hasil logical right k=6/7 dan arithmetic right k=6/7.
10. Buktikan EQ lewat subtraction modulo 2^N dan unsigned LT lewat no-borrow.

## Pembahasan latihan

1. s=1,c=0.

2. s=0,c=1 karena 2=0+2.

3. s=1,cout=1 karena 3=1+2.

4. s=0,cout=1.

5. Carry pertama 1 memaksa p=0, sehingga carry kedua 0. Keduanya tidak bisa 1 bersama.

6. ab OR a cin OR b cin.

7. Tidak. Tiga bit berbobot sama: 1+0+1=2, s=0, cout=1.

8. 1 HA LSB, 7 FA. Jika menerima carry-in, seluruhnya FA.

9. 1000, C=0; 5+3=8.

10. 10100 penuh, S=0100,C=1.

11. 1001,C=0, 6+2+1=9.

12. 0000,C=1.

13. 0110,C=0.

14. sum≤24 ns, carry≤26 ns.

15. sum≤66 ns, carry≤65 ns, maksimum 66 ns.

16. Carry c_i muncul dengan bobot 2^i di sisi kiri posisi i, dan bobot 2·2^(i−1)=2^i di sisi kanan posisi sebelumnya.

17. g=1,p=0; generate pasti.

18. g=0,p=1; carry diteruskan.

19. keduanya nol; carry dibunuh.

20. G=0 OR 1·1=1,P=0.

21. (1,0); untuk contoh ini kebetulan sama. Bukan bukti komutatif semua pasangan.

22. (0,0); jika H dan L dibalik hasil (1,0), membuktikan tidak komutatif.

23. 15 penggabung, 4 level; fase distribusi carry tambahan.

24. 5 stride 1,2,4,8,16. Setiap level membaca nilai dari level sebelumnya.

25. B'=1100, cin=1.

26. 0010−1001=1001 modulo16, C=0, borrow=1.

27. 0011,C=1 (no-borrow).

28. 1100+1011=10111, S=0111,C=1,V=1.

29. 0111,C=0,V=0.

30. 1000−1111=1001 (−7), V=0.

31. 1111−0111=1000 (−8), V=0.

32. 0111−1110=1001 (−7 terpotong), V=1 sebab hasil eksak +9.

33. 00100101.

34. 11100101; signed -106 floor(-106/4)=-27.

35. 10011000, tiga bit tinggi hasil penuh dibuang sesuai modulo.

36. 11000101; dua bit rendah 11 dipindah ke tinggi.

37. 1,2,4,8; 16×4=64.

38. XOR=0110 bukan nol, EQ=0.

39. 14 lebih kecil dari 3: salah; signed −2 lebih kecil dari 3: benar.

40. 1000−0001=0111, Nf=0,V=1, LT=1.

## Pembahasan evaluasi

1. HA pertama p=0,g=1. cin0 → HA kedua s=0,h=0,cout1; cin1 → s=1,h=0,cout1. Persamaan masing-masing 2 dan 3.

2. c1,c2,c3,c4=1; c5=0 karena a4=b4=0. S=10000, unsigned C=0, signed overflow.

3. Ripple sum≤68, carry≤67 ns. Model lookahead 3+12×2+2=29 ns. Batas model saja; belum fan-out/kabel.

4. Kedua parenthesization menghasilkan G3 OR P3G2 OR P3P2G1 dan P3P2P1, lewat distributivitas; urutan blok tidak boleh dibalik.

5. g=(0,0,1,0),p=(0,0,0,1). c1=0,c2=0,c3=1,c4=1. S=0000,C=1.

6. 15−31=−16 modulo32 →10000,C=0. Signed +15−(−1)=16 melebihi +15, V=1. Hasil signed terpotong −16.

7. 01111,C=1,Nf=0,V=1, LT_s=1. −16−1=−17 overflow.

8. Tahap 1 skip; 2 →00110001; 4 →00000011. Arithmetic right →11111111 (−59 floor(/64)=−1).

9. Logical semua nol. Arithmetic semua bit tanda asli. Kontrak memilih hasil ini secara eksplisit, bukan modulo 6.

10. A,B dalam 0..2^N−1. A−B dalam (−2^N,2^N), jadi hanya kelipatan 2^N yang mungkin 0. A−B+2^N melampaui atau sama 2^N iff A≥B; maka borrow iff A lebih kecil dari B.
