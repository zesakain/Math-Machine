# Bab 3.1 B — Komposisi modul, waktu tunda dan pengujian

Pada bagian A kita menentukan nilai yang benar. Bagian ini mengajarkan kapan nilai tersebut benar dan bagaimana menyusun serta menguji rangkaian.

## TCA03.05 — Hierarki modul dan fan-out

*Hierarchy* berasal dari gagasan tingkatan. Sebuah modul memiliki antarmuka, implementasi, dan instans. Modul seperti MUX2 didefinisikan satu kali, tetapi boleh dipasang beberapa kali. Setiap instans mewakili rangkaian berbeda.

Misalnya modul AND4 dibentuk dari tiga AND2:

```text
left  = AND2(a,b)
right = AND2(c,d)
out   = AND2(left,right)
```

AND8 dapat dibuat dari dua AND4 dan satu AND2. Jika kita membuka semua kotak, jumlah AND2 akhirnya tujuh. Jika ternyata ada pustaka AND4 fisik tersendiri, pemetaan dapat berbeda. Nama modul bukan biaya fisik.

Komposisi menghasilkan kontrak baru yang dapat dibuktikan dari kontrak anak. AND4 memang bernilai 1 hanya jika kedua AND2 pertama bernilai 1, dan keduanya hanya bernilai 1 jika keempat input bernilai 1. Hierarki memungkinkan bukti kecil menggantikan 16 baris manual.

Perbedaan topologi:

- Rantai AND8 memiliki tujuh gerbang sepanjang lintasan dari input paling awal.
- Pohon AND8 berimbang mempunyai tiga gerbang sepanjang setiap lintasan data.
- Jumlah gerbang sama, tetapi panjang dependensi berbeda.

Untuk $n=2^k$ masukan, pohon AND2 mempunyai $n-1$ gerbang dan kedalaman $k$. Bukti dengan induksi: dua pohon $n/2$ masukan masing-masing memakai $n/2-1$ gerbang dan kedalaman $k-1$. Gabungkan dengan satu gerbang; jumlah $n-1$, kedalaman $k$.

Untuk $n$ bukan pangkat dua, kita dapat membangun pohon yang membagi kelompok hampir sama. Kedalamannya paling banyak $\lceil\log_2 n\rceil$ untuk $n\ge1$. Kasus $n=1$ tidak membutuhkan AND. Untuk fungsi AND nol input, identitas matematika 1 dapat dipakai melalui konstanta jika kontrak demikian.

### Fan-in dan fan-out

*Fan-in* adalah jumlah input yang diterima gerbang. *Fan-out* adalah jumlah input konsumen yang digerakkan satu net/driver; istilah fan menggambarkan cabang yang menyebar. Keduanya berbeda dari jumlah fungsi logika.

Jika q masuk ke dua pin AND, satu pin XOR, dan satu pin NOT, fan-out terhadap pin adalah 4. Fan-out terhadap instans berbeda bisa 3. Untuk estimasi beban, pin dan kapasitansinya lebih relevan.

Model kasar kapasitansi:

```math
C_L=C_{\text{wire}}+\sum_{j=1}^m C_{\text{in},j}.
```

Jika driver disederhanakan sebagai resistor efektif $R$, sebuah transisi RC orde pertama dari 0 mendekati $V_{\rm DD}$:

```math
v(t)=V_{\rm DD}(1-e^{-t/(RC_L)}).
```

Waktu mencapai setengah tegangan adalah $RC_L\ln2$. Model ini hanya ilustrasi; gerbang MOS nyata nonlinear, ambang dan slew tidak simetris. Namun hasil menjelaskan mengapa menambah beban dapat memperbesar waktu tunda.

Misal $R=2\,{\rm k}\Omega$, $C_L=20\,{\rm fF}$, maka $RC_L=40$ ps; setengah tegangan tercapai sekitar 27,7 ps. Menggandakan $C_L$ pada asumsi R tetap menggandakan angka tersebut. Tidak ada klaim pengukuran perangkat.

**Buffer** adalah penggerak yang menjaga nilai Boolean tetapi dapat memperbaiki kemampuan menggerakkan beban. Pohon buffer menambah gerbang, tetapi dapat membagi beban. Tidak otomatis lebih cepat: hitung timing dari pustaka nyata termasuk jalur buffer.

Cara membaca diagram bus: satu garis tebal berlabel w melambangkan w sinyal. MUX bus selebar w membuat satu select menggerakkan banyak masukan select. Distribusi select sering layak diberi buffer. Membuat select terduplikasi secara logika dengan ekspresi yang sama tidak berarti secara fisik bebas biaya.

## TCA03.06 — Jalur kritis, propagation dan contamination delay

*Propagation* adalah perambatan. $t_{\rm pd}$ merupakan batas atas waktu setelah masukan menjadi valid dan stabil sampai keluaran dijamin valid dengan nilai baru. *Contamination* menunjukkan saat hasil lama dapat mulai tercemar. $t_{\rm cd}$ merupakan batas bawah waktu selama hasil lama masih valid setelah masukan mulai keluar dari nilai valid lama.

Kedua acuan tegangan/waktu dapat berbeda pada transisi kontinu: permulaan invalid lama untuk $t_{\rm cd}$, dan saat valid baru tercapai untuk $t_{\rm pd}$. Dalam latihan transisi ideal tiba tiba, keduanya memakai waktu masukan sama. Jika spesifikasi $t_{\rm cd}$ tidak tersedia, gunakan 0 sebagai batas konservatif.

```text
waktu   0        cd                 pd
        |---------|------------------|
input   perubahan ideal; tetap stabil
output  lama sah    mungkin berubah    baru sah
```

Antara batas, keluaran tidak dijamin stabil, digital, atau berubah sekali saja. Dua angka ini bukan catatan delay tepat suatu transisi.

Untuk DAG dengan delay konservatif per gerbang $p_v$ dan $d_v$, tetapkan waktu masukan primer siap $P_i$ dan waktu paling awal dapat terganggu $D_i$. Anggap jalur kabel ideal dulu.

```math
\begin{aligned}
P_v&=\max_{u\in\operatorname{pred}(v)}P_u+p_v,\\
D_v&=\min_{u\in\operatorname{pred}(v)}D_u+d_v.
\end{aligned}
```

Jika masukan primer stabil pada waktu 0, batas atas di keluaran adalah maksimum jumlah delay propagasi sepanjang semua lintasan relevan. Batas bawah kontaminasi adalah minimum jumlah delay kontaminasi. Pembuktian dilakukan dengan induksi urutan topologis: gerbang harus memperoleh seluruh masukan baru sebelum memulai jaminan settling; gangguannya tidak dapat muncul sebelum setidaknya satu pendahulu terganggu ditambah batas minimum lokal.

Untuk kabel dengan delay, sertakan biaya sisi. Untuk port yang memiliki delay berbeda bergantung pasangan pin dan transisi, gunakan batas konservatif atau arc timing spesifik.

Contoh netlist:

```text
u = XOR(a,b)   pd=5, cd=2 ns
v = AND(b,c)   pd=3, cd=1 ns
w = NOT(u)    pd=2, cd=1 ns
y = OR(w,v)   pd=4, cd=1 ns
```

Untuk masukan primer serempak:

| net | P (ns) | D (ns) |
|---|---:|---:|
| u | 5 | 2 |
| v | 3 | 1 |
| w | 7 | 3 |
| y | 11 | 2 |

Jalur kritis (lintasan dengan batas propagasi terbesar) melalui XOR, NOT, OR. Jalur dengan kontaminasi terpendek melalui AND, OR.

Jika XOR menjadi 4 ns, $P_y$ menjadi 10 ns. Jika AND menjadi 1 ns, $P_y$ tetap 11 ns; jalur itu semula bukan penentu maksimum. Namun perubahan AND mungkin memengaruhi kontaminasi dan hazard.

Bila c baru stabil pada 10 ns, sedangkan a,b pada 0, waktu siap $v$ menjadi 13 ns dan $y$ menjadi 17 ns. Jalur kritis dipengaruhi waktu kedatangan, bukan jumlah gerbang saja.

Tidak semua lintasan struktural dapat disensitisasi (dibuat memengaruhi output) pada suatu masukan. Misalnya $y=x\land0$ tidak berubah secara logika. Analisis maksimum struktural tetap berguna sebagai batas konservatif; untuk menyatakan delay terukur atau terpendek yang aktual dibutuhkan informasi tambahan. Jangan mengurangi batas secara optimistis hanya karena menguji beberapa vektor tanpa glitch.

## TCA03.07 — Hazard, glitch dan batas timing

*Hazard* berarti potensi bahaya: sebuah mekanisme yang dapat menghasilkan transisi tidak diinginkan. *Glitch* adalah kejadian pulsa/perubahan sementara yang muncul. Truth table stabil dapat benar tetapi rangkaian masih memiliki hazard.

Contoh dua jalur yang bergabung kembali:

```math
f=(a\land s)\lor(b\land\neg s).
```

Set $a=b=1$. Nilai ideal harus tetap 1 ketika s berubah dari 1 ke 0. Dalam implementasi tertentu, jalur $as$ menjadi 0 sebelum jalur $b\neg s$ menjadi 1.

Asumsikan delay NOT 3 ns, AND 2 ns dan OR 1 ns, semuanya delay transport ideal (setiap transisi diteruskan). Pada t=0, s turun.

- $as$ turun pada t=2.
- $\neg s$ naik pada t=3.
- $b\neg s$ naik pada t=5.
- f turun pada t=3 dan naik pada t=6.

Pulsa rendah panjang 3 ns muncul meskipun fungsi stabil tidak berubah. Model *inertial delay* dapat menyaring pulsa pendek sesuai parameter; dari batas pd/cd saja kita tidak dapat memastikan bentuk pulsa tepat.

Hazard **static-1** berarti keluaran seharusnya tetap 1, tetapi berpotensi turun. **Static-0** sebaliknya. Hazard **dinamis** berarti keluaran yang semestinya berubah sekali berpotensi berubah berulang kali. Lintasan reconvergent dan perbedaan waktu adalah sumber umum.

### Konsensus menghilangkan hazard tertentu

Tambah suku konsensus:

```math
f'=(as)\lor(b\neg s)\lor(ab).
```

Secara Boolean $ab=ab(s\lor\neg s)=abs\lor ab\neg s$. Kedua suku diserap f, sehingga $f'=f$. Namun pada a=b=1 yang stabil, suku $ab$ tetap 1. Gerbang OR yang mempunyai kontrak lenient (keluaran dijamin setelah input penentu cukup lama stabil) dapat mempertahankan 1 walau jalur lain berubah.

Dual untuk static-0, misalnya $f=(a\lor s)\land(b\lor\neg s)$ dengan a=b=0. Tambah faktor $(a\lor b)$ yang redundan sehingga suatu faktor tetap 0.

Karnaugh map mengelompokkan sel 1 yang bersebelahan dalam urutan Gray. Daerah valid group harus berukuran pangkat dua dan berbentuk subkubus, termasuk wrap kiri/kanan dan atas/bawah. Implikannya adalah suku produk yang tidak bernilai 1 pada sel 0. Prime implicant tidak dapat diperluas sambil mempertahankan sifat tersebut.

Contoh f di atas, susun baris a,b dan kolom s:

| ab | s=0 | s=1 |
|---|---:|---:|
| 00 | 0 | 0 |
| 01 | 1 | 0 |
| 11 | 1 | 1 |
| 10 | 0 | 1 |

Grup vertikal di kolom s=0 (baris 01,11) ialah $b\neg s$. Kolom s=1 (baris 11,10) ialah $as$. Kedua grup diperlukan. Tetapi transisi horizontal melintasi baris 11 tidak ditutup oleh grup yang sama. Tambahkan grup horizontal $ab$. Itu menutup kedua sel transisi dengan satu produk tetap aktif.

Dalam SOP dua-level dengan gerbang lenient, satu input berubah saja, semua yang lain stabil, dan setiap pasangan sel 1 bertetangga tertutup oleh produk bersama, hasil tetap 1 sepanjang transisi yang berawal dan berakhir pada 1. Sebab produk bersama tidak memakai variabel yang berubah. Jangan memperluas klaim menjadi bebas seluruh hazard untuk transisi banyak input, logika multi-level atau keterlambatan arbitrer. Kode Gray membantu satu-perubahan pada urutan tertentu, bukan jaminan untuk semua pasangan.

Jika dua input berpindah bersamaan dari 00 ke 11, fungsi XNOR bernilai 1 pada kedua ujung, tetapi keadaan sementara 01 atau 10 memang bernilai 0. Menambah suku konsensus tidak dapat mengubah baris sah tanpa mengubah fungsi. Gunakan protokol data-valid, timing register atau mekanisme sinkron yang sesuai. Register dapat mencegah sampling glitch asal syarat setup/hold terpenuhi; register tidak meniadakan glitch pada kawat sebelum sampling.

## TCA03.08 — HDL struktural dan verifikasi truth table

*HDL*, hardware description language, adalah bahasa untuk mendeskripsikan perangkat keras. HDL struktural menyatakan instans dan koneksi, bukan urutan eksekusi instruksi CPU.

Contoh orisinal menggunakan gaya struktural Verilog (port eksplisit, wire, primitive gate):

```verilog
module Choose3(
    input wire a, b, c,
    output wire out
);
    wire x, y, z;
    and (x, a, b);
    and (y, a, c);
    and (z, b, c);
    or (out, x, y, z);
endmodule
```

Setiap baris instans memperluas netlist. Semua gerbang beroperasi sebagai jaringan serempak, bukan and pertama berakhir kemudian and kedua dipanggil seperti fungsi perangkat lunak. Nama port dan urutan pin primitive penting.

Versi MUX:

```verilog
module ChooseBit(
    input wire d0, d1, s,
    output wire y
);
    wire n, p, q;
    not (n, s);
    and (p, d0, n);
    and (q, d1, s);
    or (y, p, q);
endmodule
```

Untuk Nand2Tetris, kontrak proyek memakai file HDL chip, skrip tes dan file keluaran pembanding. Contoh chip orisinal dengan style HDL Nand2Tetris (bukan file proyek resmi):

```text
CHIP AllThree {
    IN a, b, c;
    OUT out;
    PARTS:
    And(a=a,b=b,out=ab);
    And(a=ab,b=c,out=out);
}
```

Simbol di sebelah kiri koneksi adalah nama pin modul anak; simbol kanan adalah nama net modul induk. Deklarasi port tidak identik dengan penulisan variabel umum.

### Verifikasi sebagai dua model independen

*Testbench* adalah lingkungan pengujian yang memberi input dan memeriksa output. Model acuan sebaiknya dirumuskan berbeda dari implementasi: jika keduanya menyalin rumus keliru yang sama, pengujian dapat lulus tanpa memenuhi tujuan.

Kode JavaScript berikut dapat dijalankan di lingkungan Node.js atau konsol modern. Ini model Boolean, bukan simulator HDL dan bukan simulasi transistor. Pilihan d0/d1 dirumuskan berbeda dari jaringan AND/NOT/OR.

```javascript
function muxNet(d0,d1,s) {
  const n = 1-s;
  return (d0 & n) | (d1 & s);
}
function decode2(index,e) {
  const a = (index >> 1) & 1, b = index & 1;
  return [e & (1-a) & (1-b), e & (1-a) & b,
          e & a & (1-b), e & a & b];
}
function priority(req) {
  const g = req.map((r,i) =>
    r & Number(req.slice(i+1).every(v => v===0)));
  return {
    index: (g[3] | g[2])*2 + (g[3] | g[1]),
    v: Number(g.some(Boolean)), g
  };
}
function assert(ok, label) {
  if (!ok) throw Error(label);
}
let checked=0;
for(let d0=0;d0<2;d0++)
 for(let d1=0;d1<2;d1++)
  for(let s=0;s<2;s++) {
   assert(muxNet(d0,d1,s)===[d0,d1][s], "mux");
   checked++;
  }
for(let e=0;e<2;e++)
 for(let i=0;i<4;i++) {
   assert(decode2(i,e).every((x,j)=>x===Number(e===1&&i===j)), "decode");
   checked++;
 }
for(let m=0;m<16;m++) {
  let r=Array.from({length:4},(_,i)=>(m>>i)&1);
  let p=priority(r), winner=r.lastIndexOf(1);
  assert(p.v===Number(winner!==-1), "valid");
  assert(p.index===Math.max(winner,0), "index");
  assert(p.g.every((x,i)=>x===Number(i===winner)), "grant");
  checked++;
}
console.log(checked); // 32
```

Dengan definisi di atas semua 32 kasus enumerasi lulus saat model dieksekusi. Tidak ada klaim bahwa kode Verilog dan Nand2Tetris sebelumnya telah dijalankan di simulator. Model Boolean di atas tidak memeriksa crossing tegangan, gate delay maupun konflik elektrik. Untuk HDL nyata, gunakan simulator sesuai dialek, cek juga elaborasi lebar dan driver; untuk hardware target, timing dan desain fisik memerlukan alat lain.

Uji negatif paling sederhana adalah membalik select secara keliru, $d_0s\lor d_1\neg s$. Saat $d_0=0,d_1=1,s=0$, model benar memberi 0, model salah memberi 1. Tes seharusnya mendeteksi kesalahan tersebut, bukan hanya sekadar mencetak "lulus".

Praktik yang disarankan: mulai dari kontrak, gambar/daftar net, evaluasi input kecil, verifikasi semua pola legal, uji pola ilegal sesuai kontrak, dan baru analisis timing. Jangan menyimpulkan keberhasilan langkah terakhir dari hasil langkah sebelumnya.

### Kredit sumber

K29 MIT 6.004 S17 [L02](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c2/c2s1/), static discipline; [L03](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c3/c3s1/), slide 13–19; [L04](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c4/c4s1/), slide 5,8–20; [L08](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c8/c8s1/), slide 10 mengenai beban select. Tambahan tutorial S09 [tutor04](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2009/1c5bd09b163f46ce16b929a3413c4892_MIT6_004s09_tutor04.pdf), Problem 4–5. K30 [Project 1](https://www.nand2tetris.org/project01), kontrak HDL dan tes; PDF Chapter 1 dan HDL Guide tidak terbaca penuh sehingga tidak mengklaim cakupan penuh. Contoh RC, netlist, waveform dan program pengecekan adalah karya asli. Batas static-1 dinyatakan lebih sempit dari klaim bebas semua hazard, dan biaya implementasi tidak disamakan dengan jumlah operasi semata.

## Latihan bertahap

Gunakan model delay yang dinyatakan; seluruh masukan primer serempak pada t=0 kecuali disebut lain.

1. AND 16 input pohon AND2. Gerbang dan kedalaman?
2. AND 16 input rantai AND2. Gerbang dan jalur terpanjang?
3. AND 7 input. Beri pembagian pohon yang kedalamannya paling banyak 3.
4. Output q memasok tiga pin pada satu instans dan dua pada lainnya. Fan-out terhadap pin?
5. Cwire=4 fF, empat pin masing-masing 3 fF. Hitung CL.
6. R=1 kΩ, CL=30 fF. Hitung RC dan waktu 50%.
7. R tetap, CL naik 3 kali pada model RC. Waktu 50%?
8. Jika dua modul MUX4 memakai masing-masing tiga MUX2, berapa instans MUX2 ketika keduanya dipasang?
9. Apakah buffer selalu memperkecil delay?
10. Mengapa menghitung transistor dari jumlah simbol modul saja tidak sah?
11. Gerbang tunggal pd 8 ns cd 2 ns, input berubah ideal t=0. Kapan lama terjamin?
12. Rantai tiga gerbang pd 2,4,3 dan cd 1,2,1 ns. Total bound?
13. Dua lintasan ke output: pd 5 dan 9, cd 3 dan 2 ns. Bound keseluruhan?
14. Dua jalur menuju OR pd 3 dengan masing-masing input tiba t=4 dan t=9. Kapan output terjamin?
15. NOT pd2; AND pd5 mengambil NOT dan b primer; XOR pd4 mengambil AND dan c primer. PD seluruh?
16. Pada rangkaian soal 15, cd NOT1, AND2, XOR1 ns. CD keseluruhan?
17. CD sebuah sel tidak disediakan. Nilai konservatif?
18. Jalur pd 15 dan 8 ns. Jalur 8 dipercepat 4 ns. Bound keseluruhan?
19. Jalur pd 15 dan 8 ns. Jalur 15 dipercepat 10 ns. Bound baru?
20. Apakah batas pd 12 ns membuktikan perubahan tepat t=12?
21. f=a s OR b NOT s, a=b=1. s beralih. Nilai Boolean sebelum/sesudah?
22. Pada f di atas, NOT=4 ns, AND=2 ns, OR=1 ns, s turun t=0, model transport. Kapan f turun/naik?
23. Suku tambahan untuk f=a s OR b NOT s agar konsensus?
24. Buktikan suku konsensus redundan secara stabil.
25. f=(a OR t) AND (b OR NOT t), a=b=0. Hazard potensial?
26. K-map kolom Gray 00,01,11,10. Apakah 00 dan 10 bertetangga?
27. Dua sel 1 pada K-map berbeda dua bit. Bolehkah langsung membuat grup dua?
28. Fungsi XNOR berubah masukan dari 00 ke 11 dengan satu bit tiba lebih dahulu. Hasil sementara?
29. Apakah semua hazard hilang dengan konsensus dua-level?
30. Apakah register menghilangkan glitch di semua net sebelumnya?
31. Port output o mempunyai dua instans and yang masing-masing menggerakkan o. Masalah apa?
32. Tuliskan Verilog struktural NOT 1 bit dengan port a,y.
33. Netlist x=and(a,b); y=or(x,c). a=1,b=0,c=1. Output?
34. Tes exhaustive untuk 5 input bit: jumlah pola?
35. Mengapa acuan tes sebaiknya berbeda rumus dari implementasi?
36. MUX salah membalik s. Pilih satu vektor pembeda.
37. Tes MUX hanya d0=d1. Dapatkah mendeteksi pembalikan select?
38. Pada Nand2Tetris, peran .tst dan .cmp?
39. Apakah lulus seluruh truth table membuktikan timing 1 ns?
40. Apakah JavaScript model gerbang dapat mengukur arus CMOS?

## Evaluasi mandiri

1. Bandingkan pohon 32 input dan rantai 32 input dengan AND2 pd3 cd1 ns. Jumlah gate, pd konservatif dan cd?
2. Satu select menggerakkan 24 pin C=2 fF, Cwire=12 fF, R=1 kΩ. Hitung RC. Apakah angka ini hasil hardware?
3. u=and(a,b) pd4 cd1; v=not(c) pd3 cd1; w=xor(u,v) pd6 cd2; y=or(w,b) pd2 cd1. Hitung pd, cd.
4. Pada soal E3, c stabil t=11 ns, a,b pada 0. Kapan output dijamin?
5. Jalur f=as OR b NOT s, a=b=1, s turun, NOT=6, AND=3, OR=2 ns model transport. Tentukan pulsa dan solusi.
6. Dual f=(a OR s) AND (b OR NOT s), b=a=0, bukti stabil bahwa faktor a OR b redundan.
7. Untuk mux dua arah, masukan d0,d1,s, uji seluruh 8 kombinasi; buat acuan independen dan sebutkan tes salah yang lolos jika hanya d0=d1.
8. Dekoder 3 bit enable, uji exhaustive jumlah pola dan invariant.
9. Modul majority 3 input diaudit dengan uji semua pola. Buat acuan yang beda dari SOP.
10. Sebutkan laporan validasi yang jujur setelah JavaScript berhasil dan sebelum simulator HDL dijalankan.

## Pembahasan latihan

1. 15 gerbang, 4 level.

2. 15 gerbang, 15 level.

3. Bagi 4 dan 3, kelompok 4 dua level, kelompok 3 dua level, gabungkan tingkat ketiga. Total 6 AND.

4. 5. Jumlah instans penerima hanya 2.

5. 16 fF.

6. 30 ps dan 30 ln2≈20,8 ps.

7. Naik 3 kali.

8. 6, bukan 3; definisi modul dipakai ulang, perangkat terpisah.

9. Tidak; ia menambah delay sendiri sekaligus mungkin mengurangi beban driver sebelumnya.

10. Pemetaan pustaka, lebar, jenis sel, distribusi dan implementasi tiap modul menentukan jumlah perangkat.

11. Sebelum 2 ns; baru dijamin setelah 8 ns jika input stabil.

12. pd=9 ns, cd=4 ns.

13. pd=9, cd=2 ns.

14. max(4,9)+3=12 ns.

15. 2+5+4=11 ns.

16. 1 ns melalui c langsung ke XOR.

17. 0 ns; tidak mengarang batas positif.

18. Tetap 15 ns bila tidak ada perubahan lintasan lain.

19. max(5,8)=8 ns; jalur kritis berpindah.

20. Tidak; ia batas atas setelah input stabil.

21. Selalu 1, tetapi implementasi dapat glitch static-1.

22. Turun t=3, naik t=7, pulsa rendah 4 ns.

23. ab. Ketika a=b=1 suku itu tidak berubah.

24. ab=abs OR ab NOT s; bagian pertama terserap as, bagian kedua b NOT s.

25. Static-0; dua faktor dapat sama-sama 1 sesaat. Tambah faktor a OR b.

26. Ya melalui wrap; beda tepat satu bit.

27. Tidak; pasangan grup dua berbeda satu bit. Dua beda bit perlu grup empat yang sah bila seluruh sel tercakup.

28. 0 pada 10 atau 01. Ini baris legal, bukan kesalahan fungsi stabil.

29. Tidak: jaminan yang dibahas hanya transisi satu input dan asumsi lenient yang sesuai.

30. Tidak. Ia dapat mengambil nilai benar saat syarat waktu dipenuhi; glitch masih bisa terjadi pada jaringan.

31. Multiple driver, bukan netlist satu-driver sah.

32. module Inv(input wire a, output wire y); not (y,a); endmodule.

33. x=0,y=1.

34. 32.

35. Agar kesalahan yang sama tidak tersalin ke keduanya. Misalnya MUX acuan indeks array, implementasi gerbang.

36. d0=1,d1=0,s=0; benar 1, salah 0.

37. Tidak; kedua input identik, kedua desain selalu sama.

38. Skrip input/tindakan tes dan keluaran acuan pembanding; keduanya berbeda dari implementasi .hdl.

39. Tidak; tabel hanya nilai stabil. Perlu analisis delay spesifik.

40. Tidak. Ia hanya mengoperasikan bit tanpa model tegangan atau transistor.

## Pembahasan evaluasi

1. Keduanya 31 gate. Pohon seimbang pd15, cd5 ns. Rantai pd93, cd1 ns melalui input terakhir.

2. CL=60 fF, RC=60 ps, waktu 50%≈41,6 ps. Hanya model analitis, bukan hasil pengukuran.

3. P(u)=4,P(v)=3,P(w)=10,P(y)=12 ns. D(u)=1,D(v)=1,D(w)=3,D(y)=min(3,0)+1=1 ns.

4. P(v)=14,P(w)=20,P(y)=22 ns.

5. as turun t3; b NOT s naik t9; f turun t5 dan naik t11, panjang 6 ns. Tambah ab untuk satu transisi s dengan gerbang lenient.

6. Jika f=1, salah satu s atau NOT s nol, sehingga pada masing-masing kasus a=1 atau b=1. Maka f mengimplikasikan a OR b; perkalian faktor tidak mengubah f.

7. Acuan y=d_s. Loop 0..7 lalu bandingkan. Implementasi salah select terbalik selalu lolos pada d0=d1, tetapi gagal pada empat pola d0≠d1.

8. 16 pola untuk 4 bit input; ketika e=0 jumlah output 1 adalah 0, ketika e=1 jumlah tepat satu dan indeksnya s.

9. Hitung integer a+b+c dan bandingkan dengan ambang 2 (minimal 2). Delapan pola. SOP memakai tiga AND dan OR; acuan hitung ambang tidak menyalin netlist.

10. Model Boolean MUX/dekoder/prioritas telah lulus 32 pola; elaborasi Verilog/Nand2Tetris, delay, slew, fan-out, net contention fisik belum diuji. Tidak menyebutnya hardware tervalidasi.
