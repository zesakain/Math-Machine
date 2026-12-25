# Bab 4.1 B — ALU, perkalian, pembagian dan trade-off

Rangkaian satu operasi sudah dapat dibangun. Sekarang kita menggabungkan beberapa operasi, membuktikan algoritma multi-langkah, dan mengukur biaya dengan model yang jelas.

## TCA04.06 — ALU berlebar N dan dekode kontrol

ALU adalah *arithmetic logic unit*, unit aritmetika-logika. Ia menerima operand dan kode operasi, lalu menyediakan hasil. Jangan samakan ALU dengan CPU lengkap: pemilihan instruksi, penyimpanan operand dan pengendali urutan ada di luar rangkaian kombinasi yang sedang kita bahas.

Rancang ALU pengajaran 8 operasi, untuk $N=2^k$ bit dengan $N\ge2$. Dua operand A dan B, kode op tiga bit. Ambil k bit rendah B sebagai jumlah shift. Ini pilihan kontrak, bukan aturan universal.

| op | operasi | hasil |
|---|---|---|
| 000 | ADD | A+B modulo $2^N$ |
| 001 | SUB | A−B modulo $2^N$ |
| 010 | AND | AND per bit |
| 011 | XOR | XOR per bit |
| 100 | SHL | geser kiri, isi 0 |
| 101 | SRL | geser kanan, isi 0 |
| 110 | SRA | geser kanan, isi tanda |
| 111 | SLT | 1 jika A signed lebih kecil dari B, selain itu 0 sebagai kata N bit |

Pisahkan unit aritmetika (adder/subtractor), unit Boolean, unit shifter dan unit compare. Dekoder op mengatur mode aritmetika:

```math
m=[op=001]\lor[op=111].
```

Ini penting: SLT berbagi hasil subtraction, bukan addition. Unit compare menggunakan $Nf\oplus V$ dari hasil internal subtraction, bukan bit tanda hasil ALU akhir.

Op menjadi select MUX hasil. Kita dapat memakai pohon 8 arah, dengan beberapa cabang berasal dari unit yang sama tetapi operasi internal dipilih kontrol. Z dan Nf untuk hasil akhir dihitung setelah MUX. Tentukan C dan V sebagai nilai aritmetika hanya pada ADD/SUB dan nol untuk operasi lain dalam desain pengajaran ini. Flag aritmetika internal untuk SLT tetap dipakai, tetapi tidak diterbitkan sebagai flag luar. Jika butuh C dan V tidak berlaku, desain alternatif menambahkan flag valid.

Contoh N=4, A=0111,B=1110. Pada ADD, hasil 0101 (5), C=1, V=0, Z=0,Nf=0. Pada SLT, A=7,B=−2; keluaran 0000, Z=1,Nf=0,C=V=0 sesuai kontrak. Compare internal memakai subtraction 1001, dengan tanda 1 dan V=1, sehingga 1 XOR 1=0.

### Kebijakan kontrol beda arsitektur

Hack dari Nand2Tetris memakai enam bit kontrol untuk rangkaian yang antara lain dapat meniadakan operand menjadi nol, membalik bit operand, memilih ADD atau AND, dan membalik hasil. Urutan transformasi menentukan fungsinya. ALU Hack dasar memberi $zr$ (zero) dan $ng$ (negative), bukan detektor overflow C/V yang kita desain.

Guna memahami ide, tulis $X$ sebagai operand yang telah melalui tahap nol dan NOT sesuai kontrol, demikian juga $Y$. Lalu hasil internal $R$ dipilih dari $X+Y$ atau $X\land Y$; jika diminta, balik semua bit R. Dari ide ini ternyata OR dapat dihitung hanya dengan AND dan tiga complement melalui hukum De Morgan, dan pengurangan menggunakan manipulasi complement penjumlah. Tidak semua 64 pola kontrol merupakan fungsi berbeda.

Contoh 5 bit A=10011 dan B=00101, untuk OR atur kedua operand dibalik, pilih AND, kemudian balik hasilnya:

```math
\neg(\neg A\land\neg B)=A\lor B=10111_2.
```

Ini bukan opcode tabel desain delapan operasi tadi, melainkan contoh bagaimana kontrol mikrorangkaian dapat berbeda dari kode instruksi ISA. CPU nanti menerjemahkan opcode menjadi sinyal kontrol yang sesuai.

Rancangan Beta dari lab MIT menggabungkan blok aritmetika, Boolean, shifter, comparator. Contoh ide tambahan: per bit, MUX empat arah dengan select $2a_i+b_i$ dan empat data konstanta kontrol dapat merealisasikan salah satu fungsi Boolean dua input. Dengan satu pola kontrol untuk semua bit, N MUX tersebut menjadi unit Boolean fleksibel.

Jika suatu unit tidak dipilih, bukan berarti unit itu tidak melakukan transisi internal. Semua input bisa tetap berubah. Isolasi operand atau strategi penghematan daya dapat menekan switching, tetapi memerlukan kontrak timing baru dan kadang biaya tambahan.

### Model yang dapat diulang

Berikut model Boolean orisinal. Ia memeriksa rangkaian aritmetika bit-per-bit, jaringan prefix stride, dan barrel shifter tahap demi tahap menggunakan acuan integer yang berbeda. Lebar dibatasi 2 dan 4 supaya semua pola ALU dapat dienumerasi tanpa batas konversi bitwise JavaScript.

```javascript
function assert(ok,label) { if(!ok) throw Error(label); }
function ripple(a,b,n,m) {
  let c=m, into=0, s=0;
  for(let i=0;i<n;i++) {
    const x=(a>>i)&1, y=((b>>i)&1)^m;
    const p=x^y, g=x&y;
    into=c; s|=(p^c)<<i; c=g|(p&c);
  }
  return {s,C:c,V:into^c,N:(s>>(n-1))&1};
}
function prefix(a,b,n,cin) {
  const p=Array.from({length:n},(_,i)=>((a^b)>>i)&1);
  let P=p.slice();
  let G=Array.from({length:n},(_,i)=>((a&b)>>i)&1);
  for(let d=1;d<n;d*=2) {
    const oldG=G.slice(),oldP=P.slice();
    for(let i=d;i<n;i++) {
      G[i]=oldG[i]|(oldP[i]&oldG[i-d]);
      P[i]=oldP[i]&oldP[i-d];
    }
  }
  const carry=[cin,...G.map((g,i)=>g|(P[i]&cin))];
  const sum=p.reduce((s,x,i)=>s|((x^carry[i])<<i),0);
  return {s:sum,C:carry[n],V:carry[n-1]^carry[n]};
}
function barrel(a,count,n,mode) {
  const mask=(1<<n)-1, sign=(a>>(n-1))&1;
  let x=a;
  for(let d=1;d<n;d*=2) if(count&d) {
    if(mode===4) x=(x<<d)&mask;
    else {
      x>>>=d;
      if(mode===6 && sign) x|=mask^((1<<(n-d))-1);
    }
  }
  return x;
}
function alu(a,b,n,op) {
  const m=Number(op===1||op===7);
  const r=ripple(a,b,n,m);
  const s=op<=1?r.s:op===2?a&b:op===3?a^b:
    op===7?r.N^r.V:barrel(a,b&(n-1),n,op);
  return {s,Z:Number(s===0),N:(s>>(n-1))&1,
      C:op<=1?r.C:0,V:op<=1?r.V:0};
}
let checked=0,prefixChecked=0;
for(const n of [2,4]) {
  const M=1<<n,mask=M-1,signed=x=>x>=M/2?x-M:x;
  for(let a=0;a<M;a++) for(let b=0;b<M;b++) {
    for(let cin=0;cin<2;cin++) {
      const p=prefix(a,b,n,cin), exact=a+b+cin;
      assert(p.s===(exact&mask)&&p.C===(exact>=M?1:0),"prefix");
      const sx=signed(a)+signed(b)+cin;
      assert(p.V===Number(sx< -M/2||sx>=M/2),"prefix V");
      prefixChecked++;
    }
    for(let op=0;op<8;op++) {
      const k=b&(n-1), sx=signed(a), sy=signed(b);
      const xs=[a+b,a-b,a&b,a^b,a*2**k,
                Math.floor(a/2**k),Math.floor(sx/2**k),Number(sx<sy)];
      const expected=xs[op]&mask, r=alu(a,b,n,op);
      assert(r.s===expected&&r.Z===Number(expected===0)
        &&r.N===Number(expected>=M/2),"output");
      const c=op===0?Number(a+b>=M):op===1?Number(a>=b):0;
      const t=op===1?sx-sy:sx+sy;
      const v=op<=1?Number(t< -M/2||t>=M/2):0;
      assert(r.C===c&&r.V===v,"flags");
      checked++;
    }
  }
}
console.log(checked,prefixChecked); // 2176, 544
```

Jumlah tersebut adalah kasus input lengkap ALU dan prefix yang terpisah. Jika satu assertion gagal, jangan melanjutkan ke klaim lulus. Verifikasi matematis model tidak menggantikan HDL, simulasi timing atau uji papan nyata.

## TCA04.07 — Perkalian shift-and-add dan signed hasil penuh

*Partial product* adalah hasil kali parsial, kontribusi satu digit operand. Untuk unsigned A N bit dan B M bit:

```math
AB=\sum_{j=0}^{M-1}b_j A2^j.
```

Setiap $b_j$ hanya 0/1, jadi menghasilkan baris sesungguhnya dapat dilakukan dengan AND per bit A. Ada $NM$ AND sebelum penjumlahan kontribusi. Lebar penuh $N+M$ bit cukup karena $0\le AB<2^{N+M}$.

Contoh 4×4 bit, 9×11:

| j | bj | kontribusi desimal | kontribusi 8 bit |
|---:|---:|---:|---|
| 0 | 1 | 9 | 00001001 |
| 1 | 1 | 18 | 00010010 |
| 2 | 0 | 0 | 00000000 |
| 3 | 1 | 72 | 01001000 |

Jumlah 99=01100011. Jika hanya mengambil 4 bit rendah, hasil 0011; 99 modulo16=3. Jangan menyebut hasil terpotong sebagai hasil penuh.

Versi berulang shift-and-add menggunakan akumulator P dengan $N+M$ bit, register X yang mula-mula A diperluas, Q berisi B.

```text
P = 0; X = zeroExtend(A); Q = B
ulang M kali:
    jika bit rendah Q = 1: P = P + X
    X = X digeser kiri 1
    Q = Q digeser kanan logis 1
keluarkan P
```

Invarian tepat sebelum iterasi j:

```math
P=A(B\bmod2^j),\quad X=A2^j,\quad Q=\lfloor B/2^j\rfloor.
```

Langkah menambahkan X jika bit j pada B satu, sehingga P menjadi $A(B\bmod2^{j+1})$. Pergeseran X dan Q menghasilkan bentuk untuk iterasi berikutnya. Pada j=M, seluruh bit B sudah diproses; P=AB. Untuk lebar register X tetap, nilai setelah shift terakhir mungkin dibuang bila melebihi lebar, tetapi tidak dipakai lagi. Lebar N+M yang dipilih cukup sebelum semua penambahan.

Versi kombinasi membuka M langkah sebagai jaringan tanpa register, sedangkan versi iteratif menggunakan unit penjumlah yang sama berkali-kali dan memerlukan register serta pengendali (dibahas TCA kemudian). Tidak sama latency per hasil.

Carry-save adder (CSA) mengurangi beberapa baris menjadi dua tanpa carry panjang pada setiap baris. Pada tiap posisi, FA menerima tiga bit baris. Output sum di kolom yang sama; carry merupakan bit kolom berikutnya. Jika vektor hasil sum U dan hasil carry tak tergeser W:

```math
A+B+C=U+2W.
```

Jika membuat W yang sudah digeser, bentuknya U+W, jangan menggeser lagi. Kompresi kolom ini memelihara jumlah matematis dan dapat diulang hingga tinggal dua baris. Satu adder final menyelesaikan carry propagation. Struktur array yang terorganisasi atau pohon reduksi berbeda latency.

### Signed penuh

Untuk B komplemen dua M bit:

```math
B=\sum_{j=0}^{M-2}b_j2^j-b_{M-1}2^{M-1}.
```

Maka kontribusi bit tanda B dikurangkan, bukan ditambahkan. A harus sign-extended ke lebar N+M sebelum membuat partial product. Lebar N+M cukup untuk produk dua komplemen dua, termasuk pasangan minimum kali minimum: produk terbesar positif $2^{N+M-2}$ masih muat.

Contoh A=1101 (−3, 4 bit), B=1011 (−5, 4 bit). Sign-extended A=11111101 (8 bit −3).

- j0=1: −3.
- j1=1: −6.
- j2=0: 0.
- j3=1 (tanda): kurangi $A2^3=-24$, sehingga kontribusi +24.

Hasil 15=00001111. Jika A dan B keliru dianggap unsigned, 13×11=143=10001111. Empat bit rendah tetap 1111 karena perkalian modulo, tetapi bit tinggi berbeda.

Implementasi array signed yang lebih rapat dapat memakai transformasi bobot negatif. Untuk setiap monomial bit $t$ berbobot $-2^k$, tulis:

```math
-2^kt=2^k(1-t)-2^k.
```

Jadi produk dengan bobot negatif dapat memakai komplemen bit dan konstanta koreksi. Contoh signed 4×4: semua suku yang melibatkan tepat satu bit tanda berbobot negatif; suku yang melibatkan dua bit tanda berbobot positif. Ganti monomial negatif dengan komplemennya serta tambahkan konstanta negatif yang ditentukan. Setelah semua suku diperluas modulo $2^8$, konstanta koreksi adalah pola tetap. Teknik ini mengurangi sign-extension per baris; tidak perlu menghafal tabel susunan sebelum memahami identitas.

Untuk fit dalam N bit signed, periksa apakah seluruh N bit tinggi sama dengan sign extension dari bit tanda N bit rendah. Jika tidak, overflow signed pada truncation. Untuk unsigned, fit jika bagian tinggi nol.

## TCA04.08 — Pembagian restoring dan batas

*Restoring* berarti memulihkan. Pembagian bulat unsigned meminta Q quotient (hasil bagi) dan R remainder (sisa) untuk dividend U dan divisor D:

```math
U=DQ+R,\qquad 0\le R<D,\qquad D>0.
```

Rangkaian dapat memproses bit U dari MSB ke LSB. Mula-mula Q=R=0. Saat memperoleh bit berikutnya b, bentuk $T=2R+b$. Coba pengurangan $S=T-D$.

- Jika $S\ge0$, output bit quotient berikut 1 dan R menjadi S.
- Jika S negatif, output bit quotient 0 dan R dikembalikan ke T (dengan tambah D atau memilih T yang telah disimpan).
- Geser quotient sebelumnya lalu masukkan bit quotient baru.

Mengapa pengurangan satu kali cukup? Sebelum iterasi $0\le R<D$, maka $0\le T=2R+b\le2D-1$. Jadi T lebih kecil dari 2D. Jika T≥D, sisa T−D berada pada rentang 0..D−1. Jika T lebih kecil dari D, sisa T sudah legal.

Bukti invarian terhadap prefix U yang telah dikonsumsi, sebut $U_j$. Asumsikan $U_j=DQ_j+R_j$ dengan sisa legal. Prefix berikut $U_{j+1}=2U_j+b=D(2Q_j)+T$. Setelah tentukan $q$ sebagai indikator $T\ge D$, maka $U_{j+1}=D(2Q_j+q)+(T-qD)$. Sisa baru legal dari argumen di atas. Induksi membuktikan kontrak setelah seluruh bit diproses.

Contoh U=11011 (27), D=5, N=5:

| bit U | R sebelumnya | T | S=T−5 | q | R baru | Q prefix |
|---|---:|---:|---:|---:|---:|---|
| 1 | 0 | 1 | −4 | 0 | 1 | 0 |
| 1 | 1 | 3 | −2 | 0 | 3 | 0 |
| 0 | 3 | 6 | 1 | 1 | 1 | 1 |
| 1 | 1 | 3 | −2 | 0 | 3 | 10 |
| 1 | 3 | 7 | 2 | 1 | 2 | 101 |

Q=5, R=2, dan $27=5\cdot5+2$. Pada T=D, S=0 sah dan q=1. Kondisi harus nonnegatif, bukan positif ketat.

### Lebar perangkat

Jika D M bit, R lama dapat memerlukan M bit. T memerlukan M+1 bit karena hampir 2D. Lakukan subtractor lebar M+1. S dapat negatif sampai −(2^M−1) atau positif sampai $D-1 \le2^M-2$; rentang ini muat komplemen dua M+1 bit. Maka bit tanda S atau no-borrow unsigned pada lebar M+1 dapat dipakai sebagai keputusan. Memotong T ke M bit sebelum pengurangan dapat kehilangan informasi.

U N bit menghasilkan paling banyak N bit quotient. Register D tetap, register Q dan R diperbarui tiap langkah. N iterasi, ditambah waktu loading dan penyelesaian sesuai pengendali. Setiap iterasi membutuhkan subtractor, pemilihan/restore, dan wiring shift. Membuka N tahap kombinasi mengubah jumlah hardware dan lintasan kritis.

### Kasus yang harus diputuskan

D=0 tidak memiliki Q,R yang memenuhi kontrak sisa. Model kita mengeluarkan status invalid, tanpa menjalankan pembagian. Arsitektur nyata dapat mendefinisikan hasil khusus atau trap; keputusan itu milik ISA, bukan teorema pembagian.

Untuk signed, salah satu metode secara konseptual mengambil magnitudo, menjalankan unsigned, lalu memberi tanda Q menurut XOR tanda operand dan R menurut tanda dividend. Ini pembulatan menuju nol, bukan floor division ketika tanda berbeda. Misalnya −13/5 menghasilkan Q=−2,R=−3 dan persamaan −13=5(−2)−3.

Magnitudo nilai signed terkecil $-2^{N-1}$ tidak muat sebagai signed positif N bit; simpan sebagai unsigned N bit atau perluas. Pembagian minimum signed oleh −1 menghasilkan $2^{N-1}$ yang tidak muat signed N bit. Tetapkan overflow eksplisit. Untuk kasus biasa, $\lvert R\rvert<\lvert D\rvert$ dan sisa 0 atau bertanda dividend.

Sumber materi restoring kadang menulis q=1 jika hasil trial subtraction positif; kasus nol juga diperlukan, seperti dibuktikan. Algoritma non-restoring berbeda karena dapat membawa sisa negatif antar-langkah; kita tidak mengimplementasikannya di sini.

### Uji model perkalian dan pembagian

Kode berikut memakai BigInt agar pergeseran tidak terkena aturan truncation 32-bit JavaScript. Operand input dibatasi lebar kecil untuk enumerasi, tetapi aritmetika model sendiri exact.

```javascript
function mulShift(a,b,m,signedB) {
  let p=0n,x=a;
  for(let j=0;j<m;j++) {
    if (((b>>BigInt(j))&1n)!==0n)
      p+=(signedB&&j===m-1)?-x:x;
    x<<=1n;
  }
  return p;
}
function divide(U,D,n) {
  if(D===0n) return {valid:false};
  let Q=0n,R=0n;
  for(let i=n-1;i>=0;i--) {
    let T=(R<<1n)|((U>>BigInt(i))&1n), S=T-D;
    const q=S>=0n?1n:0n;
    R=q===1n?S:T;
    Q=(Q<<1n)|q;
    if(R<0n||R>=D) throw Error("invariant");
  }
  return {valid:true,Q,R};
}
let mulCases=0,divCases=0;
for(let n=1;n<=5;n++) {
  const M=1n<<BigInt(n), sign=x=>x>=M/2n?x-M:x;
  for(let a=0n;a<M;a++) for(let b=0n;b<M;b++) {
    if(mulShift(a,b,n,false)!==a*b) throw Error("unsigned mul");
    if(mulShift(sign(a),b,n,true)!==sign(a)*sign(b))
      throw Error("signed mul");
    mulCases+=2;
    let d=divide(a,b,n);
    if(b===0n) {
      if(d.valid) throw Error("divide zero");
    } else if(!d.valid||d.Q!==a/b||d.R!==a%b)
      throw Error("divide");
    divCases++;
  }
}
console.log(mulCases,divCases); // 2728,1364
```

Seluruh kasus di atas telah diperiksa pada eksekusi model. Ini bukan simulasi hardware aktual dan bukan benchmark. Model pembagian menyatakan invalid untuk D=0; ia tidak mengimplementasikan signed divide, yang dibahas sebagai kontrak dan pembuktian tanda.

## TCA04.09 — Trade-off area, latency, throughput dan pipeline

*Area* mengacu luas perangkat atau model jumlah sel. *Latency* adalah waktu satu transaksi dari masukan diterima sampai hasil tersedia. *Throughput* adalah laju transaksi selesai per satuan waktu pada aliran yang ditentukan. *Pipeline* berasal dari gagasan jalur pipa bertahap, sehingga transaksi berbeda dapat berada pada tahap berbeda secara bersamaan.

Rangkaian tanpa register penengah menerima data baru setelah proses yang diperlukan. Dalam model satu operasi per siklus tanpa overlap, laju ideal $1/T$. Rangkaian pipeline berisi register antartahap dan harus menangani data serta control bits yang sejalan.

Contoh tiga tahap kombinasi berurutan dengan delay 5,8,3 ns. Abaikan clock-to-Q dan setup sementara, versi satu tahap mempunyai T=16 ns, latency satu siklus 16 ns, throughput ideal 62,5 juta hasil/s.

Jika tiap batas diberi register, T harus sekurangnya max(5,8,3)=8 ns. Latency tiga siklus 24 ns; throughput setelah pengisian tiga tahap ideal 125 juta hasil/s. Latency justru bertambah.

Bila overhead register/clock =2 ns per tahap, model perbandingan menjadi:

| rancangan | T min model | latency | throughput ideal |
|---|---:|---:|---:|
| satu tahap | 18 ns | 18 ns | 55,56 juta/s |
| tiga tahap | 10 ns | 30 ns | 100 juta/s |

Jika M transaksi dapat diterima berturut-turut dan pipeline K tahap mengeluarkan satu hasil per siklus tanpa stall, waktu batch dari awal siklus input pertama ke akhir siklus hasil terakhir adalah $(K+M-1)T$. Dengan M=4,K=3,T=10ns, hasil terakhir pada 60 ns. Rangkaian satu tahap T=18ns selesai keempat pada 72 ns.

Namun bila ALU berikutnya perlu hasil operasi pertama sebelum bisa menerima operand, *data dependency* membatasi keuntungan throughput. Kita belum membahas hazard pipeline CPU dan bypass; itu topik arsitektur berikut. Tidak ada jaminan throughput 1/T untuk semua workload.

### Perbandingan arsitektur perkalian

- Array kombinasi penjumlah parsial persegi N×N memakai $\Theta(N^2)$ sel sederhana. Dengan jalur grid yang melintasi paling banyak O(N) baris/kolom, batas latency dalam model lokal dapat O(N); array berbeda bisa memakai jalur lebih panjang.
- Kompresi carry-save bertingkat bisa mengurangi jumlah baris secara paralel. Jika mengelompokkan tiga baris menjadi dua, jumlah baris turun geometris hingga dua, membutuhkan O(log N) level kompresi, lalu satu adder final.
- Desain berulang menggunakan satu penjumlah lebar O(N) dan register lebar O(N). Ia memerlukan N iterasi. Dengan ripple penjumlah per iterasi, delay siklus juga dapat tumbuh O(N), memberi latency total O(N²) pada model tersebut; carry-save/penjumlah lain mengubah biaya. Biaya area O(N) tidak sama dengan waktu O(N).
- Pipeline di dalam array dapat menaikkan throughput, tetapi memperbanyak register dan tetap membutuhkan propagasi serta penempatan jalur kontrol yang tepat.

Biaya energi pada model CMOS kapasitor: mengisi lalu membuang muatan $C$ dengan tegangan V menggunakan energi $CV^2$ per siklus penuh. Daya switching rata-rata $\alpha C V^2 f$ jika $\alpha$ jumlah pengisian per siklus rata-rata, f siklus/s. Jangan menulis $fCV^2$ sebagai energi per kejadian: dimensinya watt. Ada pula leakage dan konsumsi lain.

Jika dua kandidat ALU berbeda area dan latency, pilih sesuai target. Misalnya perangkat A area 100 unit, latency 15ns; B area 160 unit, latency 9ns. Tanpa data daya, harga, dan target throughput, tidak ada pemenang universal. Jika budget area 120, hanya A memenuhi constraint; jika latency wajib paling banyak 10ns, hanya B. Jika kedua constraint berlaku sekaligus, tidak ada solusi dari dua desain itu. Pilihan yang dapat dipertanggungjawabkan berarti menyebut asumsi, metrik, dan batas.

### Kredit sumber

K29 MIT 6.004 S17 [L08 Design Tradeoffs](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c8/c8s1/), slide 1–6,16–22 aktual; koreksi dimensional pada narasi setelah slide 3: $CV^2$ joule per siklus pengisian/pengosongan, $fCV^2$ watt bila satu siklus per periode. K30 Nand2Tetris [Chapter 2](https://www.nand2tetris.org/_files/ugd/44046b_89c60703ebfc4bf39acef13bdc050f5d.pdf), §2.2.2, §§2.3–2.5, halaman 35–40, serta [Project 2](https://www.nand2tetris.org/project02). Hack di sana tidak menyediakan multiplication/division hardware; algoritma di atas merupakan perluasan. Tambahan [MIT 6.004 S09 Lab 3](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2009/3c6bca5f331b2a89e120e8ca0b2c48d9_MIT6_004s09_lab03.pdf), bagian B–F pp6–10; [UCSD CSE140 Multiplication/Division notes, Spring 2003](https://cseweb.ucsd.edu/classes/sp03/cse140/MultDiv.pdf), §2.1 restoring division (p4); catatan kasus nol dan prefix integer diberi bukti asli. Seluruh kode dan tabel contoh di sini merupakan karya asli dengan acuan independen. Tidak mengklaim simulasi HDL atau eksekusi di perangkat fisik.

## Latihan bertahap

1. ALU N=4 op000 A=1111,B=0001. S,Z,Nf,C,V?
2. op001 A=0011,B=0101, N=4. S,Z,Nf,C,V?
3. op010 A=1010,B=0110, N=4. Hasil dan flag?
4. op011 A=1001,B=1001. Hasil?
5. op100 A=0011,B=0010, N=4. Hasil?
6. op101 A=1101,B=0110, N=4. Hasil?
7. op110 A=1101,B=0010. Hasil?
8. op111 A=1000,B=0111. Hasil?
9. Mengapa mode subtract aktif pada op111?
10. Rancang operasi OR menggunakan complement dan AND.
11. Unsigned 4×4, A=0110,B=1010. Tulis kontribusi nonnol dan hasil penuh.
12. Unsigned 3×5, A=7,B=31. Lebar penuh dan hasil?
13. A=5,B=6. Shift-add tiga iterasi j0,j1,j2 menghasilkan P berturut?
14. A=9,B=13, akumulator sesudah dua iterasi (j0,j1 selesai)?
15. Unsigned 4×4 15×15. Hasil penuh dan rendah4?
16. Signed 4×4 1111×1000. Interpretasi dan hasil penuh?
17. Signed 4×4 1000×1000. Hasil dan fit signed 4 bit?
18. Signed 4 bit 1101×0010. Hasil penuh dan fit rendah4?
19. Kompresi tiga bit 1,1,0 pada suatu kolom CSA. S dan carry?
20. Jika kompresi menghasilkan U=0101 dan W=0011 (belum digeser), total?
21. U=19,D=4. Q dan R?
22. U=12,D=3. Q,R?
23. U=0,D=7. Q,R?
24. U=5,D=9. Q,R?
25. U=13,D=0. Status?
26. Pada iterasi R=3,D=5,b=1, tentukan T,S,q,R baru.
27. R=2,D=5,b=0. T,S,q,R baru?
28. R=2,D=5,b=1. T,S,q,R baru?
29. D 4 bit=15,R=14,b=1. Berapa T dan lebar yang dibutuhkan?
30. Signed −19/4 menuju nol. Q,R?
31. Signed 19/(−4) menuju nol. Q,R?
32. Signed 5 bit minimum dibagi −1. Apakah muat?
33. Dua tahap delay 4 dan 7 ns tanpa overhead. Satu tahap vs pipeline dua tahap T dan latency?
34. Pipeline K=4,T=5ns, batch M=10 tanpa stall. Waktu terakhir?
35. Pipeline 3 tahap T=6 ns. Laju steady ideal?
36. Stage delay 2,9,3 ns, overhead 1 ns. T min?
37. Area A=70,B=120; budget90. Kandidat mana memenuhi area?
38. Area dua kandidat sama, latency 20 dan 25 ns. Boleh mengklaim desain pertama lebih hemat energi?
39. Jika C dan α tetap, V naik dua kali, f tetap. Daya switching model berubah berapa?
40. Apakah operasi tidak terpilih pada MUX akhir pasti mengonsumsi daya switching nol?

## Evaluasi mandiri

1. ALU N=4 A=0111,B=0001. Hitung ADD, SUB dan SLT termasuk flag akhir.
2. ALU N=8 A=10010110,B=00000101. Hasil op100,101,110 dan Z,Nf masing-masing.
3. Mengapa prefix code membaca oldG/oldP tiap level? Jelaskan risiko jika in-place.
4. A=10,B=13, unsigned 4×4. Tulis partial products, akumulator P dan hasil biner penuh.
5. A=1011 (−5), B=1110 (−2) signed 4×4. Tulis kontribusi dan hasil penuh.
6. Buktikan alasan bit tinggi signed product perlu dicek dengan sign extension, bukan selalu nol.
7. Lakukan restoring U=10101 (21), D=6. Tulis (T,q,R) tiap iterasi dan hasil.
8. Buktikan S=T−D muat signed M+1 bit jika D unsigned M bit positif dan R legal.
9. Pipeline 3 tahap delay 4,10,6 ns, overhead 2. Bandingkan batch 8 transaksi dengan satu tahap tanpa overlap.
10. Usulkan validasi ALU setelah model JS lulus. Bedakan bukti source, model dan hardware.

## Pembahasan latihan

1. S=0000,Z=1,Nf=0,C=1,V=0.

2. S=1110,Z=0,Nf=1,C=0,V=0.

3. S=0010,Z=0,Nf=0,C=V=0.

4. S=0000,Z=1,Nf=C=V=0.

5. Shift kiri 2 →1100, Z=0,Nf=1,C=V=0.

6. Dua bit rendah B=10, jadi 1101 shift kanan logis 2 →0011.

7. 1111 (signed −3 floor(/4)=−1).

8. Signed −8 lebih kecil dari 7, keluaran 0001, Z=0,Nf=0,C=V=0.

9. Pembanding signed memakai tanda dan overflow selisih A−B, bukan A+B.

10. NOT(NOT A AND NOT B). Ini cara yang dipakai contoh keluarga kontrol Hack.

11. B=10, j1 dan j3 aktif. 6·2+6·8=60=00111100.

12. 8 bit, 217=11011001.

13. 0, 10, 30.

14. B mod4=1, P=9. Kontribusi bit j1 nol.

15. 225=11100001, rendah4=0001.

16. −1×−8=8=00001000.

17. 64=01000000; tidak fit rentang −8..7.

18. −3×2=−6=11111010, tinggi 1111 sesuai tanda rendah1010, fit.

19. 0 dan 1; total 2, carry menuju kolom bobot dua kali.

20. 5+2·3=11; bukan 8.

21. 4 dan 3, 19=4·4+3.

22. 4,0; trial T=D harus diterima.

23. 0,0.

24. 0,5; D lebih besar dari U legal.

25. Invalid menurut kontrak; tidak ada R dengan $0\le R<0$.

26. T=7,S=2,q=1,R=2.

27. T=4,S=−1,q=0,R=4 (restored).

28. T=5,S=0,q=1,R=0.

29. T=29, perlu 5 bit. Pemotongan 4 bit memberi 13 dan salah membandingkan dengan 15.

30. −4,−3; −19=4(−4)−3.

31. −4,3; 19=(−4)(−4)+3.

32. −16/−1=16 tidak muat signed 5 bit; overflow harus ditangani.

33. T satu=11, latency11; pipeline T=7, latency14 ns. Throughput 1/7 ns lebih tinggi.

34. (4+10−1)·5=65 ns.

35. 1/(6ns)≈166,7 juta hasil/s.

36. max(2,9,3)+1=10 ns; latency tiga siklus=30 ns.

37. A saja; belum tentang metrik lain.

38. Tidak; latency tidak menentukan energi tanpa switching, arus, tegangan dan aktivitas.

39. 4 kali karena kuadrat tegangan.

40. Tidak. Input dan net internal mungkin berubah. Perlu isolation/gating yang dirancang untuk mencegah transisi.

## Pembahasan evaluasi

1. ADD=1000 Z0 Nf1 C0 V1; SUB=0110 Z0 Nf0 C1 V0; SLT=0000 Z1 Nf0 C0 V0. Signed 7 lebih kecil dari 1: salah.

2. SHL5=11000000 Z0 Nf1; SRL5=00000100 Z0 Nf0; SRA5=11111100 (−106 floor(/32)=−4) Z0 Nf1. C,V nol seluruhnya.

3. Seluruh sel level baru seharusnya menggabungkan dua blok dari level sebelumnya; pembaruan in-place dapat memakai blok yang sudah diperluas pada level yang sama, merusak cakupan prefix dan model dependensi paralel.

4. Kontribusi j0=10,j1=0,j2=40,j3=80. P=10,10,50,130. Hasil 10000010.

5. j0=0,j1=−10,j2=−20,j3=+40, total10=00001010. Tidak muat signed 4 bit karena +10 melebihi 7.

6. Pola rendah menentukan wakil signed N bit. Nilai penuh mewakili nilai sama iff pola tinggi persis perluasan tanda wakil tersebut; contoh −2 penuh tinggi semua satu sah.

7. (1,0,1),(2,0,2),(5,0,5),(10,1,4),(9,1,3). Q=00011=3, R=3; 21=6·3+3.

8. $0\le T\le 2D-1$, sehingga $-D\le S\le D-1$. Karena $D\le 2^M-1$, rentang S terkandung $[-2^M,2^M-1]$. Jadi tanda S valid pada lebar M+1.

9. Satu tahap T=22 ns, batch176ns. Pipeline T=12 ns, latency36ns, batch(3+8−1)·12=120ns. Model tanpa stall.

10. Catat kontrak opcode/flags, kasus exhaustive kecil (2176 ALU dan 544 prefix), 2728 multiply dan 1364 divide di model, batas aritmetika lebih luas dibuktikan aljabar. HDL elaborasi/simulasi, timing berdasarkan target, dan uji hardware harus dilaksanakan terpisah sebelum klaim real hardware.
