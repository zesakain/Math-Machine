# Bab 2.1 A — Bilangan bulat mesin, tanda dan aritmetika berlebar tetap

Sebuah penghitung paket memiliki delapan bit. Ketika bernilai 255 lalu menerima satu paket lagi, apakah isinya 256, nol, atau kesalahan?

Pertanyaan ini tidak dapat dijawab dari aturan aritmetika biasa saja. Kita harus menentukan lebar pola, cara membacanya, dan aturan ketika hasil matematika tidak muat dalam lebar tersebut. Bab ini membangun aturan itu sebelum mempelajari bahasa pemrograman.

## RDI02.01 — Integer unsigned dan aritmetika modulo

*Integer* berasal dari Latin yang bermakna utuh. Bilangan bulat tidak mempunyai bagian pecahan. *Unsigned* berarti tanpa tanda; dalam model ini semua pola mewakili bilangan nonnegatif. *Modulo*, dari Latin *modulus* (ukuran), mengelompokkan bilangan berdasarkan sisa pembagiannya.

Ambil sebuah kata (*word*, sekelompok bit dengan lebar yang disepakati) berisi $n$ bit, dengan $n\ge1$. Pola ditulis dari bit paling signifikan di kiri.

```math
U(b)=\sum_{i=0}^{n-1}b_i2^i,\qquad b_i\in\{0,1\}.
```

Ada $2^n$ pola berbeda. Nilai terkecilnya nol, sedangkan nilai terbesar didapat ketika semua bit bernilai satu:

```math
\sum_{i=0}^{n-1}2^i=2^n-1.
```

Ini bukan sekadar pengamatan beberapa pola. Identitas deret geometri membuktikan batas untuk setiap lebar. Keunikan numeral biner memastikan tidak ada dua pola yang mengodekan nilai unsigned yang sama.

Untuk aritmetika yang menyimpan hanya $n$ bit terendah, tetapkan $M=2^n$. Pembagian Euclid memberi bilangan bulat $q$ dan sisa unik $r$:

```math
x=qM+r,\qquad 0\le r<M.
```

Definisikan $[x]_M=r$. Notasi ini selalu menghasilkan sisa nonnegatif, termasuk untuk $x$ negatif. Misalnya, untuk lima bit:

```math
[39]_{32}=7,\qquad[-5]_{32}=27.
```

**Contoh bertahap.** Penjumlahan $27+12$ pada lima bit.

1. Hitung hasil matematika: 39.
2. Lebar lima bit hanya menyimpan nilai 0 sampai 31.
3. Kurangi satu kelipatan 32: $39-32=7$.
4. Simpan pola `00111`.

Apabila penghitung menggunakan kontrak kembali ke nol (*wraparound*), inilah hasil sahnya. Jika penghitung digunakan untuk menolak pengukuran berlebihan, kontraknya dapat berbeda; nol atau tujuh tidak boleh dianggap selalu benar secara semantik.

**Epistemologi.** Kita dapat membuktikan hasil ini dari definisi representasi dan pembagian Euclid. Untuk mengetahui apakah suatu tipe bahasa atau instruksi mesin menjalankan aturan ini, kita juga harus membaca spesifikasinya. Dua tingkat pengetahuan itu tidak saling menggantikan.

## RDI02.02 — Sign-magnitude, one's complement dan two's complement

Kata *sign* merujuk pada tanda positif atau negatif, sedangkan *magnitude* berarti besar nilai tanpa memperhatikan tanda. *Complement* berarti pelengkap terhadap suatu keseluruhan. Kita akan membandingkan tiga konvensi, bukan beranggapan pola negatif selalu sama sepanjang sejarah komputer.

Ambil empat bit. Pola terdiri atas bit paling kiri $s$ dan tiga bit rendah bernilai $m$.

### Tanda dan besar nilai

Dalam *sign-magnitude* (tanda dan besar nilai), definisikan:

```math
D_{\mathrm{SM}}(s,m)=(-1)^s m.
```

Tiga bit rendah menyimpan besar nilai antara 0 dan 7. Pola `0011` berarti 3; `1011` berarti -3. Pola `0000` dan `1000` keduanya berarti nol. Karena dua pola dipakai untuk nol, rentang nilai berbeda hanya -7 sampai 7.

### Komplemen satu

Dalam *one's complement* (komplemen satu), bit pola positif dibalik untuk mendapatkan pola negatif. Jika empat bit menyimpan 3 sebagai `0011`, pola -3 adalah `1100`.

Bila bit tanda satu, nilai dapat dihitung dari unsigned $U$:

```math
D_{\mathrm{OC}}(U)=U-(2^n-1).
```

Untuk `1100`, unsigned-nya 12, sehingga $12-15=-3$. Pola semua satu adalah nol negatif. Rentang tetap simetris.

### Komplemen dua

Dalam *two's complement* (komplemen dua), pola setiap bilangan adalah sisa pembagian dengan $2^n$.

```math
E_n(x)=[x]_{2^n}.
```

Untuk -3 pada empat bit:

```math
[-3]_{16}=13.
```

Pola 13 ialah `1101`, berbeda satu dari komplemen satu. Tidak ada dua pola nol. Rentangnya -8 sampai 7.

| Pola empat bit | Unsigned | Tanda-besar | Komplemen satu | Komplemen dua |
|---|---:|---:|---:|---:|
| 0000 | 0 | 0 | 0 | 0 |
| 0111 | 7 | 7 | 7 | 7 |
| 1000 | 8 | 0 | -7 | -8 |
| 1011 | 11 | -3 | -4 | -5 |
| 1101 | 13 | -5 | -2 | -3 |
| 1111 | 15 | -7 | 0 | -1 |

Tabel ini membedakan pola dari interpretasi. Pada protokol yang menerima empat bit, nama format adalah bagian penting dari kontrak.

**Epistemologi.** Ketiga konvensi merupakan definisi kode, bukan hukum seluruh bilangan. Kebenaran pengodean dapat diuji dengan substitusi pada definisi. WG14 N3096 (draf C tanggal 1 April 2023) §6.2.6.2 mendefinisikan representasi nilai bertanda berdasarkan komplemen dua dan mencatat perubahan dibanding revisi lama. Jangan menyimpulkan bahwa semua format bersejarah, ukuran objek C atau nilai padding identik.

## RDI02.03 — Bobot tanda, rentang dan invers two's complement

Mengapa bit tertinggi memiliki bobot negatif? Mulai dari sisa unsigned $u$, bukan menghafal tabel.

Pilih interval representasi bertanda:

```math
I_n=[-2^{n-1},2^{n-1}-1]\cap\mathbb Z.
```

Interval ini memuat tepat $2^n$ bilangan. Dua bilangan berbeda di dalamnya mempunyai selisih mutlak kurang daripada $2^n$, sehingga tidak mungkin memiliki sisa yang sama modulo $2^n$.

Karena banyaknya nilai dan pola sama, pengodean $E_n$ dari interval ini ke pola adalah bijektif (satu-satu dan mengenai seluruh pola). Inversnya:

```math
D_n(u)=
\begin{cases}
u,&0\le u<2^{n-1},\\
u-2^n,&2^{n-1}\le u<2^n.
\end{cases}
```

**Langkah membaca pola.** Pisahkan bit teratas dari sisa bit.

```math
u=s2^{n-1}+m.
```

Jika $s=0$, hasilnya $m$. Jika $s=1$, hasilnya:

```math
2^{n-1}+m-2^n=-2^{n-1}+m.
```

Jadi bentuk bobot bit bertanda ialah:

```math
D_n(b)=-b_{n-1}2^{n-1}+\sum_{i=0}^{n-2}b_i2^i.
```

Contoh enam bit `101011`:

```math
D_6=-32+8+2+1=-21.
```

Bentuk unsigned-nya 43. Memeriksa dengan rumus invers memberi $43-64=-21$ juga.

Rentang ini asimetris: ada satu nilai negatif lebih banyak dibanding nilai positif. Nol mengambil satu tempat pada bagian nonnegatif. Untuk satu bit saja, pilihan komplemen dua menghasilkan -1 dan 0; ini bukan tipe C tertentu, hanya model matematis.

**Invers aditif.** Dalam aritmetika modulo, pola untuk lawan bilangan $u$ adalah $[-u]_M$. Balik setiap bit, lalu tambahkan satu:

```math
\operatorname{NOT}_n(u)=M-1-u.
```

```math
[\operatorname{NOT}_n(u)+1]_M=[M-u]_M=[-u]_M.
```

Pembuktian ini hanya menggunakan bobot biner dan kongruensi. Untuk lima bit, 9 adalah `01001`; membalik menjadi `10110` (22), lalu menambah satu menjadi `10111` (23). Membaca bertanda menghasilkan $23-32=-9$.

Nilai paling kecil berbeda: untuk $x=-2^{n-1}$, lawan matematikanya $2^{n-1}$ tidak muat. Polanya tetap, sebab $[-2^{n-1}]_M=[2^{n-1}]_M$. Ini bukan bukti bahwa $x=-x$ sebagai bilangan bulat biasa.

## RDI02.04 — Penjumlahan, pengurangan dan negasi berlebar tetap

*Aritmetika* berakar dari Yunani mengenai bilangan. Aritmetika berlebar tetap adalah model yang memilih sisa hasil sesuai jumlah bit, bukan sistem yang menambahkan bit otomatis.

Bukti mengapa pengolahan pola komplemen dua dapat memanfaatkan penjumlahan unsigned:

```math
E_n(a)=a+kM,\qquad E_n(b)=b+lM
```

untuk beberapa bilangan bulat $k,l$. Oleh karena itu,

```math
[E_n(a)+E_n(b)]_M=[a+b]_M.
```

Pengurangan berlaku dengan argumen sejenis:

```math
[E_n(a)-E_n(b)]_M=[a-b]_M.
```

Jika hasil asli masih di interval $I_n$, pembacaan signed terhadap pola keluaran memulihkan hasil asli. Jika hasil berada di luar interval, pola modulo tidak menjamin nilai matematika asli.

**Contoh 1: hasil masih muat.** Lima bit, $-9+12$.

1. Kodekan -9 sebagai 23, dan 12 sebagai 12.
2. Jumlah pola unsigned adalah 35.
3. Simpan $[35]_{32}=3$.
4. Baca 3 sebagai signed. Hasil 3 sama dengan aritmetika biasa.

**Contoh 2: hasil tidak muat.** Lima bit, $13+8$.

```math
[13+8]_{32}=21.
```

Pola 21 dibaca bertanda sebagai $21-32=-11$, bukan 21. Bilangan 21 tidak berada di interval -16 sampai 15.

**Contoh 3: pengurangan.** Lima bit, $7-12$.

```math
[7-12]_{32}=27.
```

Pola 27 dibaca signed sebagai -5. Ini sah karena -5 masih muat.

Negasi dapat dipandang sebagai pengurangan dari nol. Pada 8 bit, lawan pola `10000000` tetap `10000000`. Dalam aritmetika signed biasa, negasi -128 tidak menghasilkan -128; hasil 128 tidak dapat disimpan pada signed delapan bit.

**Catatan implementasi.** RISC-V RV32I versi 2.1 dalam kumpulan spesifikasi 20240411 §1.4.2 menyimpan bagian rendah XLEN bit untuk ADD/SUB. Hal itu menentukan perilaku instruksi, bukan perilaku setiap ekspresi bahasa C. Bab berikutnya memisahkan dua kontrak tersebut.

## RDI02.05 — Carry, borrow dan signed overflow

*Carry* berarti membawa angka ke posisi berikutnya. *Borrow* berarti meminjam satu dari posisi yang lebih tinggi saat mengurang. *Overflow* mempunyai arti hasil melampaui rentang; selalu sebutkan rentang yang dimaksud.

Untuk penjumlahan unsigned dua kata $u,v$ dengan lebar $n$, hitung hasil penuh $t=u+v$. Ada dua bagian:

```math
r=[t]_M,\qquad c=\left\lfloor\frac{t}{M}\right\rfloor.
```

Karena $0\le t\le2M-2$, carry keluar $c$ hanya 0 atau 1. Carry satu persis ketika hasil tidak muat sebagai unsigned.

Untuk pengurangan, tetapkan indikator borrow $b=1$ jika $u<v$ dan 0 jika tidak. Maka:

```math
u-v=r-bM,\qquad r=[u-v]_M.
```

Sebagian arsitektur mendefinisikan flag pengurangan dengan arti kebalikan borrow; simbol matematika $b$ di sini bukan nama flag suatu CPU.

### Overflow bertanda pada penjumlahan

Misalkan $x,y$ adalah hasil decode signed operand, dan $z$ hasil decode signed pola jumlah. Bila tanda $x,y$ berlawanan, jumlah matematikanya selalu berada di dalam interval signed. Bila keduanya nonnegatif, overflow mungkin melampaui batas atas. Bila keduanya negatif, overflow mungkin melewati batas bawah.

Dengan bit tanda $s_x,s_y,s_z$, kriteria overflow penjumlahan adalah:

```math
(s_x=s_y)\land(s_z\ne s_x).
```

**Bukti.** Jumlah dua nilai nonnegatif tidak dapat negatif. Jika jumlah tidak muat di sisi positif, hasil sisa memasuki bagian pola bertanda negatif. Untuk dua nilai negatif, jumlah yang masih muat tetap negatif. Jumlah di bawah batas bawah kembali ke bagian nonnegatif setelah menambahkan $M$. Untuk tanda berlawanan, jumlah berada di antara kedua operand, sehingga muat. Ini mencakup semua kasus.

Dalam pengurangan $x-y$, aturan overflow berbeda:

```math
(s_x\ne s_y)\land(s_z\ne s_x).
```

Bila tanda sama, selisih tidak melampaui interval. Bila tanda berbeda, selisih mungkin terlalu positif atau terlalu negatif. Argumen batas interval seperti di atas membuktikan arah sebaliknya. Aturan ini tidak mengandalkan negasi operand yang mungkin sudah overflow.

### Empat contoh carry dan overflow

Gunakan empat bit.

| Operasi pola unsigned | Sisa | Carry | Interpretasi signed | Overflow signed |
|---|---:|---:|---|---|
| 3+4 | 7 | 0 | 3+4=7 | tidak |
| 7+3 | 10 | 0 | 7+3 tidak muat | ya |
| 15+1 | 0 | 1 | -1+1=0 | tidak |
| 8+8 | 0 | 1 | -8-8 tidak muat | ya |

Carry tidak sama dengan overflow signed: tabel menyediakan kedua arah contoh pembeda. Tidak adanya carry tidak membuktikan penjumlahan signed aman.

**Epistemologi.** Kita mengetahui kondisi overflow dari rentang yang dapat direpresentasikan dan pembuktian kasus, bukan dari tebakan atas bit keluaran. N3096 §6.2.5 dan §6.5 paragraf 5 membedakan kontrak unsigned dari hasil signed yang di luar rentang. Kita belum mengeksekusi kode C atau instruksi RISC-V; kasus di bab ini adalah model matematika eksak.

## Ringkasan istilah

- *Word*: kelompok bit dengan lebar yang ditetapkan dalam model atau arsitektur.
- *Residue* (sisa): wakil nonnegatif satu kelas kongruensi.
- *Wraparound*: hasil kembali mengikuti lingkaran modulo karena hanya bagian rendah disimpan.
- *Decode*: membaca sebuah pola menjadi nilai menurut kontrak.
- *Carry*: keluaran dari posisi tertinggi saat menjumlah.
- *Borrow*: indikator peminjaman pada pengurangan unsigned.
- *Overflow*: hasil matematika berada di luar rentang yang dipilih.

## Latihan bertingkat

Kerjakan sebelum membuka pembahasan. Nyatakan lebar dan interpretasi pada setiap jawaban.

1. Baca pola `110` sebagai unsigned; tentukan batas atas.
2. Baca pola `10001` sebagai unsigned; tentukan batas atas.
3. Baca pola `1101010` sebagai unsigned; tentukan batas atas.
4. Baca pola `110000101` sebagai unsigned; tentukan batas atas.
5. Baca pola `110000100001` sebagai unsigned; tentukan batas atas.
6. Hitung sisa dan pola 4 bit untuk 37.
7. Hitung sisa dan pola 5 bit untuk -41.
8. Hitung sisa dan pola 6 bit untuk 126.
9. Hitung sisa dan pola 7 bit untuk -133.
10. Hitung sisa dan pola 8 bit untuk 769.
11. Baca `1001` menggunakan tanda-besar, komplemen satu dan komplemen dua.
12. Baca `10000` menggunakan tanda-besar, komplemen satu dan komplemen dua.
13. Baca `110111` menggunakan tanda-besar, komplemen satu dan komplemen dua.
14. Baca `1111000` menggunakan tanda-besar, komplemen satu dan komplemen dua.
15. Baca `11111111` menggunakan tanda-besar, komplemen satu dan komplemen dua.
16. Kodekan -6 menjadi komplemen dua 4 bit, kemudian decode balik.
17. Kodekan -13 menjadi komplemen dua 5 bit, kemudian decode balik.
18. Kodekan -30 menjadi komplemen dua 6 bit, kemudian decode balik.
19. Kodekan -42 menjadi komplemen dua 7 bit, kemudian decode balik.
20. Kodekan -111 menjadi komplemen dua 8 bit, kemudian decode balik.
21. Negasikan pola signed dari 5 pada 4 bit. Apakah lawan matematika muat?
22. Negasikan pola signed dari -16 pada 5 bit. Apakah lawan matematika muat?
23. Negasikan pola signed dari 0 pada 6 bit. Apakah lawan matematika muat?
24. Negasikan pola signed dari -35 pada 7 bit. Apakah lawan matematika muat?
25. Negasikan pola signed dari 127 pada 8 bit. Apakah lawan matematika muat?
26. Pada signed 4 bit, hitung $6+(4)$. Beri pola keluaran dan status overflow.
27. Pada signed 4 bit, hitung $-7+(-3)$. Beri pola keluaran dan status overflow.
28. Pada signed 5 bit, hitung $-14+(7)$. Beri pola keluaran dan status overflow.
29. Pada signed 5 bit, hitung $11-(-7)$. Beri pola keluaran dan status overflow.
30. Pada signed 5 bit, hitung $-16-(2)$. Beri pola keluaran dan status overflow.
31. Pada signed 6 bit, hitung $28+(17)$. Beri pola keluaran dan status overflow.
32. Pada signed 6 bit, hitung $-31+(-2)$. Beri pola keluaran dan status overflow.
33. Pada signed 7 bit, hitung $32-(-40)$. Beri pola keluaran dan status overflow.
34. Pada signed 7 bit, hitung $-48+(-19)$. Beri pola keluaran dan status overflow.
35. Pada signed 8 bit, hitung $99-(23)$. Beri pola keluaran dan status overflow.
36. Dua pola 4 bit memiliki nilai unsigned 12, 9. Untuk operasi +, beri sisa, carry, dan overflow signed.
37. Dua pola 4 bit memiliki nilai unsigned 7, 2. Untuk operasi +, beri sisa, carry, dan overflow signed.
38. Dua pola 5 bit memiliki nilai unsigned 19, 13. Untuk operasi +, beri sisa, carry, dan overflow signed.
39. Dua pola 5 bit memiliki nilai unsigned 3, 25. Untuk operasi -, beri sisa, borrow, dan overflow signed.
40. Dua pola 6 bit memiliki nilai unsigned 47, 16. Untuk operasi -, beri sisa, borrow, dan overflow signed.
41. Dua pola 7 bit memiliki nilai unsigned 63, 1. Untuk operasi +, beri sisa, carry, dan overflow signed.
42. Dua pola 7 bit memiliki nilai unsigned 110, 76. Untuk operasi +, beri sisa, carry, dan overflow signed.
43. Dua pola 8 bit memiliki nilai unsigned 2, 255. Untuk operasi -, beri sisa, borrow, dan overflow signed.
44. Dua pola 8 bit memiliki nilai unsigned 128, 128. Untuk operasi +, beri sisa, carry, dan overflow signed.
45. Dua pola 8 bit memiliki nilai unsigned 254, 1. Untuk operasi +, beri sisa, carry, dan overflow signed.
46. Mengapa pola komplemen dua tidak mempunyai nol negatif?
47. Apakah bit paling kiri selalu berarti negatif?
48. Buktikan penjumlahan representasi modulo tidak bergantung pada wakil kelas.
49. Pada signed satu bit, adakah nilai positif?
50. Mengapa flag carry berbeda dari overflow signed?
51. Beri contoh borrow tanpa overflow signed pada empat bit.
52. Beri contoh overflow signed pada pengurangan tanpa borrow.
53. Mengapa membalik bit saja tidak menghasilkan negasi komplemen dua?
54. Apakah ADD/SUB RV32I membuktikan ekspresi signed C selalu wrap?
55. Bagaimana membedakan pola yang salah dari pola yang benar tetapi secara semantik tidak berguna?

## Pembahasan latihan

1. Nilai 6, batas $2^{3}-1=7$. Jumlah bobot bit satu memulihkan 6.
2. Nilai 17, batas $2^{5}-1=31$. Jumlah bobot bit satu memulihkan 17.
3. Nilai 106, batas $2^{7}-1=127$. Jumlah bobot bit satu memulihkan 106.
4. Nilai 389, batas $2^{9}-1=511$. Jumlah bobot bit satu memulihkan 389.
5. Nilai 3105, batas $2^{12}-1=4095$. Jumlah bobot bit satu memulihkan 3105.
6. Bagi dengan 16: $37=(2)\cdot16+5$. Pola `0101`.
7. Bagi dengan 32: $-41=(-2)\cdot32+23$. Pola `10111`.
8. Bagi dengan 64: $126=(1)\cdot64+62$. Pola `111110`.
9. Bagi dengan 128: $-133=(-2)\cdot128+123$. Pola `1111011`.
10. Bagi dengan 256: $769=(3)\cdot256+1$. Pola `00000001`.
11. Tanda-besar -1, komplemen satu -6, komplemen dua -7. Periksa bit teratas: 1. Untuk komplemen dua, kurangi 16 jika tanda satu.
12. Tanda-besar 0, komplemen satu -15, komplemen dua -16. Periksa bit teratas: 1. Untuk komplemen dua, kurangi 32 jika tanda satu.
13. Tanda-besar -23, komplemen satu -8, komplemen dua -9. Periksa bit teratas: 1. Untuk komplemen dua, kurangi 64 jika tanda satu.
14. Tanda-besar -56, komplemen satu -7, komplemen dua -8. Periksa bit teratas: 1. Untuk komplemen dua, kurangi 128 jika tanda satu.
15. Tanda-besar -127, komplemen satu 0, komplemen dua -1. Periksa bit teratas: 1. Untuk komplemen dua, kurangi 256 jika tanda satu.
16. Sisa 10, pola `1010`; $10-16=-6$.
17. Sisa 19, pola `10011`; $19-32=-13$.
18. Sisa 34, pola `100010`; $34-64=-30$.
19. Sisa 86, pola `1010110`; $86-128=-42$.
20. Sisa 145, pola `10010001`; $145-256=-111$.
21. Pola awal `0101`, balik `1010`, tambah satu `1011`. Decode -5. Lawan matematika muat.
22. Pola awal `10000`, balik `01111`, tambah satu `10000`. Decode -16. Lawan matematika tidak muat.
23. Pola awal `000000`, balik `111111`, tambah satu `000000`. Decode 0. Lawan matematika muat.
24. Pola awal `1011101`, balik `0100010`, tambah satu `0100011`. Decode 35. Lawan matematika muat.
25. Pola awal `01111111`, balik `10000000`, tambah satu `10000001`. Decode -127. Lawan matematika muat.
26. Hasil matematika 10; pola dari sisa 10 adalah `1010`; decode -6. Overflow karena di luar rentang.
27. Hasil matematika -10; pola dari sisa 6 adalah `0110`; decode 6. Overflow karena di luar rentang.
28. Hasil matematika -7; pola dari sisa 25 adalah `11001`; decode -7. Tidak overflow.
29. Hasil matematika 18; pola dari sisa 18 adalah `10010`; decode -14. Overflow karena di luar rentang.
30. Hasil matematika -18; pola dari sisa 14 adalah `01110`; decode 14. Overflow karena di luar rentang.
31. Hasil matematika 45; pola dari sisa 45 adalah `101101`; decode -19. Overflow karena di luar rentang.
32. Hasil matematika -33; pola dari sisa 31 adalah `011111`; decode 31. Overflow karena di luar rentang.
33. Hasil matematika 72; pola dari sisa 72 adalah `1001000`; decode -56. Overflow karena di luar rentang.
34. Hasil matematika -67; pola dari sisa 61 adalah `0111101`; decode 61. Overflow karena di luar rentang.
35. Hasil matematika 76; pola dari sisa 76 adalah `01001100`; decode 76. Tidak overflow.
36. Sisa 5; carry 1. Pembacaan signed memberi $-4+(-7)=-11$; overflow ya. Decode keluaran 5.
37. Sisa 9; carry 0. Pembacaan signed memberi $7+(2)=9$; overflow ya. Decode keluaran -7.
38. Sisa 0; carry 1. Pembacaan signed memberi $-13+(13)=0$; overflow tidak. Decode keluaran 0.
39. Sisa 10; borrow 1. Pembacaan signed memberi $3-(-7)=10$; overflow tidak. Decode keluaran 10.
40. Sisa 31; borrow 0. Pembacaan signed memberi $-17-(16)=-33$; overflow ya. Decode keluaran 31.
41. Sisa 64; carry 0. Pembacaan signed memberi $63+(1)=64$; overflow ya. Decode keluaran -64.
42. Sisa 58; carry 1. Pembacaan signed memberi $-18+(-52)=-70$; overflow ya. Decode keluaran 58.
43. Sisa 3; borrow 1. Pembacaan signed memberi $2-(-1)=3$; overflow tidak. Decode keluaran 3.
44. Sisa 0; carry 1. Pembacaan signed memberi $-128+(-128)=-256$; overflow ya. Decode keluaran 0.
45. Sisa 255; carry 0. Pembacaan signed memberi $-2+(1)=-1$; overflow tidak. Decode keluaran -1.
46. Pengodean injectif pada interval n-bit: dua nilai berbeda tidak memiliki sisa sama. Nol punya hanya sisa 0.
47. Tidak. Unsigned memberi bobot positif. Komplemen dua memberi bobot negatif. Kontrak kode menentukan arti.
48. Jika $a'=a+kM$ dan $b'=b+lM$, maka $a'+b'=a+b+(k+l)M$ sehingga sisanya sama.
49. Tidak. Rentang $[-1,0]$. Pola 0 berarti nol dan pola 1 berarti -1.
50. Carry membandingkan jumlah unsigned dengan $M$. Overflow signed membandingkan jumlah decode dengan interval signed. Contoh 7+3 empat bit memiliki carry 0 dan overflow signed.
51. Pola unsigned 3 dikurangi 15 menghasilkan -12 dan sisa 4; decode operand 3 dan -1, hasil matematika signed 4 muat.
52. Pola unsigned 8 dikurangi 1 adalah 7 dan tidak borrow; decode -8-1=-9 tidak muat empat bit.
53. Balik bit menghasilkan $M-1-u$, satu kurang daripada wakil $M-u$. Harus tambah satu modulo.
54. Tidak. ISA dan bahasa punya kontrak berbeda. N3096 §6.5 paragraf 5 menyatakan hasil operasi yang tidak dapat direpresentasikan menimbulkan perilaku tak terdefinisi; aturan unsigned didefinisikan tersendiri.
55. Tentukan kontrak representasi dan operasi. Pola wrap yang valid bisa gagal memenuhi tujuan aplikasi, misalnya penghitung paket harus menolak apabila batas kapasitas terlampaui.

## Evaluasi mandiri

1. Empat bit memiliki pola 1000. Berikan empat interpretasi dan jelaskan mengapa tidak ada kontradiksi.
2. Buktikan dengan cacah dan selisih bahwa $E_n$ bijeksi pada interval signed.
3. Sebuah penghitung lima bit berisi 30. Dua batch masing-masing 5 dan 10 masuk. Beri hasil bertahap dan total sisa.
4. Bandingkan 63+1 sebagai unsigned dan signed enam bit.
5. Hitung 31-(-3) pada signed enam bit, termasuk borrow pola.
6. Hitung negasi nilai minimum signed 10 bit.
7. Buktikan carry keluar paling banyak satu pada penjumlahan dua kata, tanpa carry masuk.
8. Dua operand bertanda berbeda dijumlah. Buktikan overflow signed mustahil.
9. Buat contoh kedua operand negatif, carry satu, tetapi tanpa overflow signed.
10. Pilih format untuk sensor signed delapan bit dan kebijakan jika hasil penjumlahan melebihi rentang. Jelaskan pilihan.

## Pembahasan evaluasi

1. Unsigned 8, tanda-besar 0, komplemen satu -7, komplemen dua -8. Fungsi decode berbeda.
2. Ada $2^n$ nilai. Selisih dua nilai berbeda berada antara 1 dan $2^n-1$ secara mutlak, sehingga tidak kongruen modulo $2^n$. Injeksi antar himpunan sama besar adalah bijeksi.
3. Pertama $[30+5]_{32}=3$, kemudian $[3+10]_{32}=13$. Total $[45]_{32}=13$. Informasi berapa kali wrap tidak tersimpan dalam nilai akhir.
4. Unsigned carry satu, sisa 0. Signed operand -1 dan 1, hasil nol dan tidak overflow.
5. Pola unsigned 31 dan 61. Sisa $[31-61]_{64}=34$, borrow 1. Decode -30; hasil asli 34 di luar batas atas 31, overflow.
6. Minimum -512, pola 512. Balik menjadi 511, tambah satu 512. Decode -512, tetapi lawan matematika 512 tidak muat.
7. Jumlah maksimum $2(M-1)<2M$. Pembagian Euclid memberi hasil bagi nol atau satu.
8. Jika $x<0\le y$, maka $x\le x+y\le y$. Kedua ujung di interval representasi, sehingga jumlah juga di dalamnya. Pertukaran operand memberi kasus kedua.
9. Empat bit -2 dan -3 memiliki kode 14 dan 13. Jumlah unsigned 27, carry 1, sisa 11. Decode -5 muat.
10. Contoh: komplemen dua untuk -128..127, reject apabila hasil di luar rentang agar tidak membungkus besaran fisik menjadi tanda berlawanan. Saturasi juga dapat dipilih dengan kontrak jelas. Tidak ada kebijakan universal.

Nilai tiap evaluasi 0–3: satu poin untuk kontrak/rentang, satu untuk perhitungan atau pembuktian, satu untuk interpretasi yang benar. Target 24/30; ulangi soal representasi atau overflow yang belum benar.

## Kredit dan batas sumber

- K6, Lehman, Leighton dan Meyer, *Mathematics for Computer Science* (2015), Bab 8 §§8.1.2 dan 8.6–8.7, pp245–246 dan 263–268, dasar pembagian dan kongruensi. [PDF MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).
- K19, RISC-V Unprivileged ISA, rilis 20240411, RV32I §§1.4.1–2, semantik instruksi ADD/SUB. [Dokumen resmi](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html).
- K23, WG14 N3096, draf 1 April 2023, §§6.2.5, 6.2.6.2, 6.5, representasi dan batas hasil; bukan teks berlisensi standar final. [Draf resmi](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf).

Derivasi, tabel dan soal dibuat baru dari prinsip representasi. Pemeriksaan aritmetika memakai enumerasi eksak model lebar kecil, bukan pengujian compiler, perangkat keras atau konformansi C/RISC-V. Buku Petzold 2000 tidak diklaim terbaca penuh.
